"""The evidence a recovery control record carries, so that any peer can
re-check it (identity-recovery-flow.md section 1, identity-control.md section
6): the policy, the request, the guardian proofs and the hub's vouch. A port
of Wavvon-server crates/identity/src/recovery.rs, verifying only: a program
never sets up or runs a recovery. Pinned by the recovery_policy,
recovery_request, factor_attestation, recovery_phrase, recovery_vouch,
guardian_approval and control_recovery vectors. Everything is a dict in the
hub's JSON shape."""

from __future__ import annotations

import hashlib
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any

from .errors import ControlChainError
from .webauthn import parse_passkey_datum, verify_webauthn_assertion
from .wire import _sorted_strs, _str, _u32, _u64, is_pubkey_hex, signed_record_hash, verify_signature_hex

if TYPE_CHECKING:
    from .control import ControlChain

MIN_RECOVERY_WAIT_SECONDS = 86400
"""The shortest waiting period a policy may carry."""

_U64_MAX = (1 << 64) - 1


def _hash(signing: bytes, signature: Any) -> str:
    try:
        return signed_record_hash(signing, signature)
    except ValueError as e:
        raise ControlChainError("signature is not hex") from e


def recovery_policy_signing_bytes(p: Mapping[str, Any]) -> bytes:
    """The policy's signing input (recovery-policy/v1): home hubs sorted by
    key, factors sorted by id, each factor's public data sorted."""
    out = (
        b"wavvon/recovery-policy/v1\0"
        + _str(p["identity_id"])
        + _u64(p["control_seq"])
        + _u64(p["sequence"])
        + _u32(p["threshold"])
        + _u64(p["wait_seconds"])
    )
    hubs = sorted(p.get("home_hubs") or [], key=lambda h: str(h["hub_pubkey"]))
    out += _u32(len(hubs))
    for h in hubs:
        out += _str(h["url"]) + _str(h["hub_pubkey"])
    factors = sorted(p.get("factors") or [], key=lambda f: str(f["factor_id"]))
    out += _u32(len(factors))
    for f in factors:
        out += _str(f["factor_id"]) + _str(f["kind"])
        admin = f.get("admin_hub")
        out += b"\x00" if admin is None else b"\x01" + _str(admin)
        out += _sorted_strs(f.get("public_data") or [])
    return out + _u64(p["issued_at"])


def recovery_policy_hash(p: Mapping[str, Any]) -> str:
    """The hash a control record carries to keep the policy alive."""
    return _hash(recovery_policy_signing_bytes(p), p["signature"])


def _hubs(p: Mapping[str, Any]) -> list[str]:
    return [str(h.get("hub_pubkey")) for h in p.get("home_hubs") or []]


def validate_recovery_policy(p: Mapping[str, Any]) -> None:
    """The rules every hub applies: at least 2 guardians, a threshold in
    2..guardians, a wait of at least a day, well-formed guardian data, and no
    single home hub able to reach the threshold alone."""
    factors = list(p.get("factors") or [])
    threshold = p.get("threshold")
    if len(factors) < 2:
        raise ControlChainError("a policy needs at least 2 guardians")
    if not isinstance(threshold, int) or threshold < 2 or threshold > len(factors):
        raise ControlChainError("the threshold must be between 2 and the number of guardians")
    if not isinstance(p.get("wait_seconds"), int) or p["wait_seconds"] < MIN_RECOVERY_WAIT_SECONDS:
        raise ControlChainError("the waiting period is at least one day")
    hubs = _hubs(p)
    if not hubs:
        raise ControlChainError("a policy names at least one home hub")
    if len(set(hubs)) != len(hubs) or not all(is_pubkey_hex(h) for h in hubs):
        raise ControlChainError("home hub keys must be distinct 64 hex strings")
    ids: set[str] = set()
    totp = 0
    for f in factors:
        fid = f.get("factor_id")
        if not fid or fid in ids:
            raise ControlChainError("factor ids must be distinct and non-empty")
        ids.add(fid)
        _validate_factor(f, hubs)
        if f.get("kind") == "totp":
            totp += 1
    for h in p.get("home_hubs") or []:
        own = sum(1 for f in factors if f.get("kind") == "admin" and f.get("admin_hub") == h.get("hub_pubkey"))
        if totp + own >= threshold:
            raise ControlChainError(f"home hub {h.get('url')} could reach the threshold alone")


def _validate_factor(f: Mapping[str, Any], hubs: list[str]) -> None:
    kind, data, admin = f.get("kind"), list(f.get("public_data") or []), f.get("admin_hub")
    if kind != "admin" and admin is not None:
        raise ControlChainError("only an admin guardian names a hub")
    if kind == "phrase":
        if len(data) != 2 or not all(is_pubkey_hex(x) for x in data):
            raise ControlChainError("a phrase guardian carries its two public keys")
    elif kind == "totp":
        if data:
            raise ControlChainError("a TOTP guardian carries no public data")
    elif kind == "passkey":
        if not data:
            raise ControlChainError("a passkey guardian carries at least one credential")
        at: set[str] = set()
        for d in data:
            c = parse_passkey_datum(str(d))
            if c.hub_pubkey not in hubs or c.hub_pubkey in at:
                raise ControlChainError("a passkey has one credential per home hub")
            at.add(c.hub_pubkey)
    elif kind == "friend":
        if len(data) != 1 or not is_pubkey_hex(data[0]):
            raise ControlChainError("a friend guardian carries one commitment")
    elif kind == "admin":
        if admin is None:
            raise ControlChainError("an admin guardian names a home hub")
        if admin not in hubs or data:
            raise ControlChainError("an admin guardian is the admin of one of the home hubs")
    else:
        raise ControlChainError(f"unknown guardian kind {kind!r}")


def recovery_request_signing_bytes(r: Mapping[str, Any]) -> bytes:
    """The request's signing input (recovery-request/v2), signed by the new controller."""
    return (
        b"wavvon/recovery-request/v2\0"
        + _str(r["identity_id"])
        + _str(r["request_id"])
        + _str(r["running_hub"])
        + _u64(r["based_on_seq"])
        + _str(r["policy_hash"])
        + _str(r["home_hubs_hash"])
        + _str(r["new_controller"])
        + _str(r["new_subkey"])
        + _str(r["device_label"])
        + _u64(r["opened_at"])
    )


def recovery_request_hash(r: Mapping[str, Any]) -> str:
    """What every proof and vouch refers to."""
    return _hash(recovery_request_signing_bytes(r), r["signature"])


def webauthn_challenge(r: Mapping[str, Any]) -> bytes:
    """The challenge a passkey guardian signs: SHA-256 of the request's signing bytes."""
    return hashlib.sha256(recovery_request_signing_bytes(r)).digest()


def factor_attestation_signing_bytes(a: Mapping[str, Any]) -> bytes:
    """A hub's signed word that a TOTP code or an admin decision was good (factor-attestation/v1)."""
    return (
        b"wavvon/factor-attestation/v1\0"
        + _str(a["identity_id"])
        + _str(a["request_hash"])
        + _str(a["factor_id"])
        + _str(a["kind"])
        + _str(a["hub_pubkey"])
        + _u64(a["attested_at"])
    )


def guardian_approval_signing_bytes(a: Mapping[str, Any]) -> bytes:
    """A friend's approval of one request (guardian-approval/v1)."""
    return (
        b"wavvon/guardian-approval/v1\0"
        + _str(a["identity_id"])
        + _str(a["request_hash"])
        + _str(a["factor_id"])
        + _str(a["salt"])
        + _u64(a["approved_at"])
    )


def friend_commitment(salt_hex: str, friend_id_hex: str) -> str:
    """SHA-256(salt || friend id) as lowercase hex, both decoded from hex."""
    try:
        return hashlib.sha256(bytes.fromhex(salt_hex) + bytes.fromhex(friend_id_hex)).hexdigest()
    except (ValueError, TypeError) as e:
        raise ControlChainError("salt or friend id is not hex") from e


def recovery_vouch_signing_bytes(v: Mapping[str, Any]) -> bytes:
    """A home hub's vouch: the threshold proven, the wait over (recovery-vouch/v1)."""
    return (
        b"wavvon/recovery-vouch/v1\0"
        + _str(v["hub_pubkey"])
        + _str(v["request_hash"])
        + _sorted_strs(v.get("factor_ids") or [])
        + _u64(v["opened_at"])
        + _u64(v["vouched_at"])
    )


def phrase_proof_signing_bytes(request_hash: str, factor_id: str) -> bytes:
    """What a recovery phrase key signs for a request (recovery-phrase-proof/v1)."""
    return b"wavvon/recovery-phrase-proof/v1\0" + _str(request_hash) + _str(factor_id)


def _proof_factor_id(p: Mapping[str, Any]) -> str:
    if p.get("kind") in ("totp", "admin") and isinstance(p.get("attestation"), Mapping):
        return str(p["attestation"].get("factor_id"))
    return str(p.get("factor_id"))


def factor_proof_digest(p: Mapping[str, Any]) -> str:
    """The stable digest the evidence hash binds, lowercase hex."""
    kind = p.get("kind")
    if kind == "phrase":
        b = b"\x01" + _str(p["factor_id"]) + _str(p["signature"])
    elif kind in ("totp", "admin"):
        a = p.get("attestation")
        if not isinstance(a, Mapping):
            raise ControlChainError(f"a {kind} proof needs its attestation")
        b = (b"\x02" if kind == "totp" else b"\x03") + _str(_hash(factor_attestation_signing_bytes(a), a["signature"]))
    elif kind == "passkey":
        a = p.get("assertion")
        if not isinstance(a, Mapping):
            raise ControlChainError("a passkey proof needs its assertion")
        b = (
            b"\x04"
            + _str(p["factor_id"])
            + _str(p["hub_pubkey"])
            + _str(a["credential_id_hex"])
            + _str(a["authenticator_data_hex"])
            + _str(a["client_data_json"])
            + _str(a["signature_hex"])
        )
    elif kind == "friend":
        a = p.get("approval")
        if not isinstance(a, Mapping):
            raise ControlChainError("a friend proof needs its approval")
        b = b"\x05" + _str(p["factor_id"]) + _str(_hash(guardian_approval_signing_bytes(a), a["signature"]))
    else:
        raise ControlChainError(f"unknown proof kind {kind!r}")
    return hashlib.sha256(b).hexdigest()


def recovery_evidence_hash(e: Mapping[str, Any]) -> str:
    """SHA-256 over the tag recovery-evidence/v1, the hashes of the request,
    the policy and the vouch, and the sorted proof digests."""
    try:
        rh = recovery_request_hash(e["request"])
        ph = recovery_policy_hash(e["policy"])
        vh = _hash(recovery_vouch_signing_bytes(e["vouch"]), e["vouch"]["signature"])
        digests = [factor_proof_digest(p) for p in e.get("proofs") or []]
    except (KeyError, TypeError, AttributeError) as err:
        raise ControlChainError("malformed recovery evidence") from err
    b = b"wavvon/recovery-evidence/v1\0" + _str(rh) + _str(ph) + _str(vh) + _sorted_strs(digests)
    return hashlib.sha256(b).hexdigest()


def _factor(policy: Mapping[str, Any], fid: str) -> Mapping[str, Any] | None:
    return next((f for f in policy.get("factors") or [] if f.get("factor_id") == fid), None)


def _verify_approval(a: Mapping[str, Any], commitment: str) -> None:
    from .control import verify_control_chain

    cert = a.get("signer_cert")
    if not isinstance(cert, Mapping):
        raise ControlChainError("the approval carries no cert")
    friend = str(cert.get("identity_id"))
    if friend_commitment(str(a.get("salt")), friend) != commitment:
        raise ControlChainError("the approval does not match the guardian commitment")
    if cert.get("subkey_pubkey") != a.get("signer_pubkey"):
        raise ControlChainError("the cert is not the signer's")
    verify_control_chain(friend, a.get("signer_chain") or []).verify_cert(cert)
    if not verify_signature_hex(str(a["signer_pubkey"]), guardian_approval_signing_bytes(a), a.get("signature")):
        raise ControlChainError("the approval is not signed by the friend's device")


def _verify_proof(
    p: Mapping[str, Any], req: Mapping[str, Any], request_hash: str, policy: Mapping[str, Any], vouching_hub: str
) -> None:
    f = _factor(policy, _proof_factor_id(p))
    if f is None:
        raise ControlChainError("proof for a factor not in the policy")
    kind = p.get("kind")
    if f.get("kind") != kind:
        raise ControlChainError("proof kind does not match the factor")
    if kind == "phrase":
        if not verify_signature_hex(
            str(f["public_data"][0]), phrase_proof_signing_bytes(request_hash, str(p["factor_id"])), p.get("signature")
        ):
            raise ControlChainError("the phrase proof does not verify")
    elif kind in ("totp", "admin"):
        a = p["attestation"]
        hub = vouching_hub if kind == "totp" else str(f.get("admin_hub") or "")
        if (
            a.get("kind") != kind
            or a.get("request_hash") != request_hash
            or a.get("identity_id") != req["identity_id"]
            or a.get("hub_pubkey") != hub
        ):
            raise ControlChainError("attestation is for another request or another hub")
        if not verify_signature_hex(str(a["hub_pubkey"]), factor_attestation_signing_bytes(a), a.get("signature")):
            raise ControlChainError("the attestation is not signed by its hub")
    elif kind == "passkey":
        for d in f.get("public_data") or []:
            try:
                c = parse_passkey_datum(str(d))
            except ControlChainError:
                continue
            if c.hub_pubkey != p.get("hub_pubkey"):
                continue
            verify_webauthn_assertion(c, webauthn_challenge(req), p.get("assertion"))
            return
        raise ControlChainError("no credential registered at that hub")
    elif kind == "friend":
        a = p["approval"]
        if (
            a.get("identity_id") != req["identity_id"]
            or a.get("request_hash") != request_hash
            or a.get("factor_id") != f.get("factor_id")
        ):
            raise ControlChainError("approval is for another request")
        _verify_approval(a, str(f["public_data"][0]))
    else:
        raise ControlChainError(f"unknown proof kind {kind!r}")


def verify_recovery_evidence(evidence: Mapping[str, Any], record: Mapping[str, Any], prev: ControlChain) -> None:
    """Checks a recovery record's evidence against the chain it extends:
    the request signed by the new controller and matching the record, the
    policy live in the previous era and valid, the vouch from the hub the
    request ran at after the wait, and a proof for every vouched factor.
    Raises ControlChainError."""
    try:
        _verify_evidence(evidence, record, prev)
    except (KeyError, TypeError, AttributeError, IndexError, ValueError) as e:
        raise ControlChainError("malformed recovery evidence") from e


def _verify_evidence(e: Mapping[str, Any], record: Mapping[str, Any], prev: ControlChain) -> None:
    if recovery_evidence_hash(e) != record["evidence_hash"]:
        raise ControlChainError("evidence does not match the record's evidence_hash")
    req, policy, v = e["request"], e["policy"], e["vouch"]
    if not verify_signature_hex(str(req["new_controller"]), recovery_request_signing_bytes(req), req["signature"]):
        raise ControlChainError("the request is not signed by its new controller")
    if (
        req["identity_id"] != record["identity_id"]
        or req["new_controller"] != record["controller_pubkey"]
        or req["new_subkey"] != record["controller_subkey"]
        or req["based_on_seq"] != prev.sequence
    ):
        raise ControlChainError("request does not match the record")
    policy_hash = recovery_policy_hash(policy)
    if policy["identity_id"] != record["identity_id"] or req["policy_hash"] != policy_hash:
        raise ControlChainError("policy is not the one the request was made against")
    if sorted(record["carried_records"]) != sorted([req["home_hubs_hash"], policy_hash]):
        raise ControlChainError("a recovery carries exactly the home hub list and the policy it used")
    validate_recovery_policy(policy)
    if not prev.anchors_policy(policy_hash):
        raise ControlChainError("the record it extends does not carry that policy")
    if not prev.signed_record_is_live(
        policy["control_seq"], recovery_policy_signing_bytes(policy), policy["signature"]
    ):
        raise ControlChainError("the recovery policy is not live in the previous era")
    request_hash = recovery_request_hash(req)
    if v["hub_pubkey"] not in _hubs(policy) or v["hub_pubkey"] != req["running_hub"]:
        raise ControlChainError("the vouch is not from the hub the request ran at")
    if not verify_signature_hex(str(v["hub_pubkey"]), recovery_vouch_signing_bytes(v), v["signature"]):
        raise ControlChainError("the vouch is not signed by its hub")
    if v["request_hash"] != request_hash or v["opened_at"] != req["opened_at"]:
        raise ControlChainError("vouch is for another request")
    wait_ends = min(v["opened_at"] + policy["wait_seconds"], _U64_MAX)
    if v["vouched_at"] < wait_ends or record["issued_at"] < v["vouched_at"]:
        raise ControlChainError("the waiting period had not elapsed")
    vouched = list(v.get("factor_ids") or [])
    if len(set(vouched)) != len(vouched) or len(set(vouched)) < policy["threshold"]:
        raise ControlChainError("the vouch names fewer than K distinct factors")
    proven: set[str] = set()
    for p in e.get("proofs") or []:
        fid = _proof_factor_id(p)
        if fid in proven:
            raise ControlChainError("two proofs for one factor")
        proven.add(fid)
        _verify_proof(p, req, request_hash, policy, str(v["hub_pubkey"]))
    if not set(vouched) <= proven:
        raise ControlChainError("a vouched factor has no proof")
