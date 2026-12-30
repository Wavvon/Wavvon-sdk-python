"""The control chain, recovery and WebAuthn vectors of Wavvon-server's
wire-vectors.json (identity-control.md, identity-recovery-flow.md,
identity-recovery-guardians.md): signing bytes, signatures and record hashes,
a whole genesis -> transfer -> recovery chain verified with its evidence, and
the chain rules (era, rollback, fork)."""

from __future__ import annotations

import copy
import json
from typing import Any

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from test_conformance import file, vector  # noqa: F401

from wavvon import recovery as rc
from wavvon import wire
from wavvon.auth import identity_from_seed
from wavvon.control import (
    ChainVerdict,
    ControlChain,
    ControlPin,
    ForkOutcome,
    PinVerdict,
    compare_chains,
    control_record_hash,
    control_record_signing_bytes,
    fork_winner,
    preferred_chain,
    verify_control_chain,
)
from wavvon.errors import ControlChainError, ControlRollbackError, IdentityConflictError
from wavvon.webauthn import PasskeyCredential, verify_webauthn_assertion


def sign_check(v: dict[str, Any], signing: bytes) -> None:
    assert signing.hex() == v["signing_bytes"]
    assert identity_from_seed(v["inputs"]["signer_seed"]).sign(signing).hex() == v["signature"]


def vector_policy(f: dict[str, Any]) -> dict[str, Any]:
    v = vector(f, "recovery_policy")
    i = v["inputs"]
    factors = []
    for x in i["factors"]:
        factor = {"factor_id": x["factor_id"], "kind": x["kind"], "public_data": list(x.get("public_data") or [])}
        for pk in x.get("passkeys") or []:
            factor["public_data"].append(
                PasskeyCredential(
                    pk["hub_pubkey"], pk["rp_id"], pk["credential_id"], pk["alg"], pk["public_key"]
                ).datum()
            )
        factors.append(factor)
    return {
        "identity_id": i["identity_id"],
        "control_seq": i["control_seq"],
        "sequence": i["sequence"],
        "threshold": i["threshold"],
        "wait_seconds": i["wait_seconds"],
        "home_hubs": i["home_hubs"],
        "factors": factors,
        "issued_at": i["issued_at"],
        "signature": v["signature"],
    }


def vector_home_hubs(f: dict[str, Any]) -> dict[str, Any]:
    v = vector(f, "home_hub_list")
    i = v["inputs"]
    return {**{k: i[k] for k in i if k != "signer_seed"}, "signature": v["signature"]}


def vector_idle(f: dict[str, Any]) -> dict[str, Any]:
    v = vector(f, "device_idle")
    i = v["inputs"]
    return {**{k: i[k] for k in i if k != "signer_seed"}, "signature": v["signature"]}


def vector_request(f: dict[str, Any]) -> dict[str, Any]:
    v = vector(f, "recovery_request")
    i = v["inputs"]
    return {
        "identity_id": i["identity_id"],
        "request_id": i["request_id"],
        "running_hub": i["running_hub"],
        "based_on_seq": i["based_on_seq"],
        "policy_hash": rc.recovery_policy_hash(vector_policy(f)),
        "home_hubs_hash": wire.home_hub_list_hash(vector_home_hubs(f)),
        "new_controller": i["new_controller"],
        "new_subkey": i["new_subkey"],
        "device_label": i["device_label"],
        "opened_at": i["opened_at"],
        "signature": v["signature"],
    }


def vector_attestation(f: dict[str, Any], request_hash: str) -> dict[str, Any]:
    v = vector(f, "factor_attestation")
    i = v["inputs"]
    return {
        "identity_id": i["identity_id"],
        "request_hash": request_hash,
        "factor_id": i["factor_id"],
        "kind": i["kind"],
        "hub_pubkey": i["hub_pubkey"],
        "attested_at": i["attested_at"],
        "signature": v["signature"],
    }


def vector_vouch(f: dict[str, Any], request_hash: str) -> dict[str, Any]:
    v = vector(f, "recovery_vouch")
    i = v["inputs"]
    return {
        "hub_pubkey": i["hub_pubkey"],
        "request_hash": request_hash,
        "factor_ids": i["factor_ids"],
        "opened_at": i["opened_at"],
        "vouched_at": i["vouched_at"],
        "signature": v["signature"],
    }


def vector_evidence(f: dict[str, Any]) -> dict[str, Any]:
    req = vector_request(f)
    rh = rc.recovery_request_hash(req)
    phrase = vector(f, "recovery_phrase")
    return {
        "request": req,
        "policy": vector_policy(f),
        "proofs": [
            {"kind": "phrase", "factor_id": phrase["inputs"]["factor_id"], "signature": phrase["proof_signature"]},
            {"kind": "totp", "attestation": vector_attestation(f, rh)},
        ],
        "vouch": vector_vouch(f, rh),
    }


def vector_record(f: dict[str, Any], name: str) -> dict[str, Any]:
    v = vector(f, name)
    i = v["inputs"]
    carried = []
    for n in i["carried_record_vectors"]:
        if n == "device_idle":
            carried.append(wire.idle_policy_hash(vector_idle(f)))
        elif n == "home_hub_list":
            carried.append(wire.home_hub_list_hash(vector_home_hubs(f)))
        elif n == "recovery_policy":
            carried.append(rc.recovery_policy_hash(vector_policy(f)))
        else:
            pytest.fail(f"carried record vector {n} is not modelled here")
    r: dict[str, Any] = {
        "identity_id": i["identity_id"],
        "sequence": i["sequence"],
        "prev_hash": vector(f, i["prev"])["record_hash"] if i["prev"] else "",
        "kind": i["kind"],
        "controller_pubkey": i["controller_pubkey"],
        "controller_subkey": i["controller_subkey"],
        "carried_subkeys": i["carried_subkeys"],
        "carried_records": carried,
        "issued_at": i["issued_at"],
        "evidence_hash": "",
        "signature": v["signature"],
    }
    if i["kind"] == "recovery":
        r["evidence"] = vector_evidence(f)
        r["evidence_hash"] = v["evidence_hash"]
    return r


def vector_chains(f: dict[str, Any]) -> list[ControlChain]:
    """The vector chain at each length: genesis; + transfer; + recovery."""
    records = [vector_record(f, n) for n in ("control_genesis", "control_transfer", "control_recovery")]
    return [verify_control_chain(records[0]["identity_id"], records[:n]) for n in range(1, 4)]


@pytest.mark.parametrize("name", ["control_genesis", "control_transfer", "control_transfer_fork", "control_recovery"])
def test_control_records(file: dict[str, Any], name: str) -> None:  # noqa: F811
    v = vector(file, name)
    r = vector_record(file, name)
    sign_check(v, control_record_signing_bytes(r))
    assert control_record_hash(r) == v["record_hash"]
    if r["kind"] == "recovery":
        assert rc.recovery_evidence_hash(r["evidence"]) == v["evidence_hash"]


def test_pubkeys(file: dict[str, Any]) -> None:  # noqa: F811
    for name in ("controller_pubkey", "genesis_pubkey", "new_key_pubkey"):
        v = vector(file, name)
        assert identity_from_seed(v["inputs"]["seed"]).public_key == v["public_key"]


def test_recovery_policy(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "recovery_policy")
    p = vector_policy(file)
    sign_check(v, rc.recovery_policy_signing_bytes(p))
    assert rc.recovery_policy_hash(p) == v["record_hash"]
    rc.validate_recovery_policy(p)
    reordered = {**p, "factors": [p["factors"][2], p["factors"][0], p["factors"][1]]}
    assert rc.recovery_policy_signing_bytes(reordered).hex() == v["signing_bytes"]


def test_recovery_policy_rules(file: dict[str, Any]) -> None:  # noqa: F811
    cases = vector(file, "recovery_policy_rules")["cases"]
    assert cases
    for case in cases:
        p = {**vector_policy(file), "threshold": case["threshold"], "factors": case["factors"]}
        if case["valid"]:
            rc.validate_recovery_policy(p)
        else:
            with pytest.raises(ControlChainError):
                rc.validate_recovery_policy(p)


def test_recovery_request(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "recovery_request")
    r = vector_request(file)
    sign_check(v, rc.recovery_request_signing_bytes(r))
    assert rc.recovery_request_hash(r) == v["request_hash"]
    assert rc.webauthn_challenge(r).hex() == v["webauthn_challenge"]


def test_recovery_proofs(file: dict[str, Any]) -> None:  # noqa: F811
    rh = vector(file, "recovery_request")["request_hash"]
    v = vector(file, "factor_attestation")
    sign_check(v, rc.factor_attestation_signing_bytes(vector_attestation(file, rh)))
    v = vector(file, "recovery_vouch")
    sign_check(v, rc.recovery_vouch_signing_bytes(vector_vouch(file, rh)))
    v = vector(file, "recovery_phrase")
    signing = rc.phrase_proof_signing_bytes(rh, v["inputs"]["factor_id"])
    assert signing.hex() == v["proof_signing_bytes"]
    assert wire.verify_signature_hex(v["ed_public_key"], signing, v["proof_signature"])
    v = vector(file, "guardian_approval")
    i = v["inputs"]
    approval = {
        "identity_id": i["identity_id"],
        "request_hash": rh,
        "factor_id": i["factor_id"],
        "salt": i["salt"],
        "approved_at": i["approved_at"],
    }
    sign_check(v, rc.guardian_approval_signing_bytes(approval))
    assert rc.friend_commitment(i["salt"], i["friend_id"]) == v["commitment"]


@pytest.mark.parametrize("name", ["webauthn_es256", "webauthn_rs256", "webauthn_eddsa"])
def test_webauthn(file: dict[str, Any], name: str) -> None:  # noqa: F811
    i = vector(file, name)["inputs"]
    cred = PasskeyCredential("", i["rp_id"], i["credential_id"], i["alg"], i["public_key"])
    challenge = bytes.fromhex(i["challenge"])
    a = {
        "credential_id_hex": i["credential_id"],
        "authenticator_data_hex": i["authenticator_data"],
        "client_data_json": i["client_data_json"],
        "signature_hex": i["signature"],
    }
    verify_webauthn_assertion(cred, challenge, a)
    with pytest.raises(ControlChainError):
        verify_webauthn_assertion(cred, bytes([challenge[0] ^ 1]) + challenge[1:], a)
    with pytest.raises(ControlChainError):
        verify_webauthn_assertion(
            PasskeyCredential("", "hub-b.example", i["credential_id"], i["alg"], i["public_key"]), challenge, a
        )
    sig = bytearray.fromhex(i["signature"])
    sig[-1] ^= 1
    with pytest.raises(ControlChainError):
        verify_webauthn_assertion(cred, challenge, {**a, "signature_hex": sig.hex()})


def test_chain(file: dict[str, Any]) -> None:  # noqa: F811
    chains = vector_chains(file)
    full = chains[2]
    rec = vector(file, "control_recovery")
    assert full.sequence == 2 and full.head_hash == rec["record_hash"]
    assert full.last_recovery == 2 and full.master_subkey == rec["inputs"]["controller_subkey"]

    assert compare_chains(chains[0], full).verdict is ChainVerdict.ADVANCES
    with pytest.raises(ControlRollbackError) as e:
        compare_chains(full, chains[1], "https://behind.example")
    assert (e.value.pinned_sequence, e.value.served_sequence) == (2, 1)
    with pytest.raises(ControlRollbackError):
        ControlPin.of(full).check(chains[1])
    assert ControlPin.of(chains[0]).check(full) is PinVerdict.ADVANCES

    # Tampered evidence: the record still names the vector's hash.
    records = full.records
    tampered = copy.deepcopy(records)
    tampered[2]["evidence"]["vouch"]["vouched_at"] -= 1
    with pytest.raises(ControlChainError):
        verify_control_chain(full.identity_id, tampered)
    # A recovery without its evidence.
    bare = copy.deepcopy(records)
    del bare[2]["evidence"]
    with pytest.raises(ControlChainError):
        verify_control_chain(full.identity_id, bare)
    # Another identity.
    with pytest.raises(ControlChainError):
        verify_control_chain("ab" * 32, records)

    # Round trip through JSON, as the hubs serve it.
    back = json.loads(json.dumps(records))
    assert verify_control_chain(full.identity_id, back).head_hash == full.head_hash


def test_fork(file: dict[str, Any]) -> None:  # noqa: F811
    chains = vector_chains(file)
    base = chains[1]
    genesis = base.records[0]
    # A second transfer off genesis, by the genesis controller: a conflict.
    controller = Ed25519PrivateKey.from_private_bytes(
        bytes.fromhex(vector(file, "controller_pubkey")["inputs"]["seed"])
    )
    subkey3 = vector(file, "control_recovery")["inputs"]["controller_subkey"]
    other = {
        "identity_id": genesis["identity_id"],
        "sequence": 1,
        "prev_hash": control_record_hash(genesis),
        "kind": "transfer",
        "controller_pubkey": vector(file, "new_key_pubkey")["public_key"],
        "controller_subkey": subkey3,
        "carried_subkeys": [subkey3, genesis["controller_subkey"]],
        "carried_records": [],
        "issued_at": 1700001001,
        "evidence_hash": "",
        "signature": "",
    }
    other["signature"] = controller.sign(control_record_signing_bytes(other)).hex()
    forked = verify_control_chain(genesis["identity_id"], [genesis, other])
    with pytest.raises(IdentityConflictError):
        compare_chains(base, forked)
    assert fork_winner(base.records[1], other) is ForkOutcome.CONFLICT
    assert ControlPin.of(base).check(forked) is PinVerdict.FORK


def test_a_recovery_wins_over_a_transfer_with_a_lower_hash(file: dict[str, Any]) -> None:  # noqa: F811
    chains = vector_chains(file)
    full = chains[2]
    recovery = full.records[2]
    fork = vector_record(file, "control_transfer_fork")
    assert control_record_hash(fork) < full.head_hash
    assert vector(file, "control_transfer_fork")["winner"] == "control_recovery"
    assert fork_winner(recovery, fork) is ForkOutcome.KEEP_FIRST
    assert fork_winner(fork, recovery) is ForkOutcome.KEEP_SECOND
    transferred = verify_control_chain(full.identity_id, [*chains[1].records, fork])
    assert preferred_chain([transferred, full]) is full
    assert preferred_chain([full, transferred]) is full
    assert ControlPin(full.identity_id, 3, control_record_hash(fork)).check(full) is PinVerdict.FORK


def test_a_recovery_needs_a_policy_the_chain_carries(file: dict[str, Any]) -> None:  # noqa: F811
    def sign(record: dict[str, Any], key: str) -> None:
        seed = bytes.fromhex(vector(file, key)["inputs"]["seed"])
        record["signature"] = (
            Ed25519PrivateKey.from_private_bytes(seed).sign(control_record_signing_bytes(record)).hex()
        )

    genesis, bare, recovery = copy.deepcopy(vector_chains(file)[2].records)
    bare["carried_records"] = []
    sign(bare, "controller_pubkey")
    recovery["prev_hash"] = control_record_hash(bare)
    sign(recovery, "new_key_pubkey")
    with pytest.raises(ControlChainError, match="does not carry that policy"):
        verify_control_chain(genesis["identity_id"], [genesis, bare, recovery])
