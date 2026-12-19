"""The DM, multi-device and voice vectors of Wavvon-server's wire-vectors.json:
signing bytes, signatures and the encryption itself (sdk-dm.md section 5,
sdk-voice.md section 2, multi-device-dms.md)."""

from __future__ import annotations

from typing import Any

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from test_conformance import file, vector  # noqa: F401
from test_conformance_control import vector_chains

from wavvon import _crypto as c
from wavvon import wire
from wavvon.auth import identity_from_seed
from wavvon.dm import _Session


def sign_check(v: dict[str, Any], signing: bytes, key: str = "signature") -> None:
    assert signing.hex() == v["signing_bytes"]
    assert identity_from_seed(v["inputs"]["signer_seed"]).sign(signing).hex() == v[key]


def key_of(seed: str) -> Ed25519PrivateKey:
    return Ed25519PrivateKey.from_private_bytes(bytes.fromhex(seed))


def cert_of(file: dict[str, Any]) -> dict[str, Any]:  # noqa: F811
    v = vector(file, "subkey_cert")
    i = v["inputs"]
    assert i["not_after"] is None
    return {**{k: i[k] for k in i if k != "signer_seed"}, "signature": v["signature"]}


def test_federated_plaintext_dm_v2(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "federated_plaintext_dm_v2")
    i = v["inputs"]
    sign_check(
        v,
        wire.federated_plaintext_dm_v2_signing_bytes(
            i["conversation_id"], i["kind"], i["content"], i["message_id"], i["created_at"], i["members"]
        ),
    )


def test_federated_plaintext_dm_v1(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "federated_plaintext_dm")
    i = v["inputs"]
    sign_check(v, wire.federated_plaintext_dm_signing_bytes(i["conversation_id"], i["kind"], i["content"]))


def test_subkey_cert(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "subkey_cert")
    i = v["inputs"]
    signing = wire.subkey_cert_signing_bytes(
        i["identity_id"],
        i["control_seq"],
        i["subkey_pubkey"],
        i["device_label"],
        i["issued_at"],
        i["not_after"],
        i["fallback_hubs"],
    )
    sign_check(v, signing)
    cert = cert_of(file)
    chains = vector_chains(file)
    chains[0].verify_cert(cert)
    # The transfer carries the subkey; the recovery unlinks it.
    chains[1].verify_cert(cert)
    assert not chains[2].cert_is_live(cert)
    assert not chains[0].cert_is_live({**cert, "device_label": "phone"})
    built = wire.build_subkey_cert(
        key_of(i["signer_seed"]),
        i["identity_id"],
        i["control_seq"],
        i["subkey_pubkey"],
        i["device_label"],
        i["issued_at"],
    )
    assert built == cert


def test_home_hub_list(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "home_hub_list")
    i = v["inputs"]
    sign_check(
        v,
        wire.home_hub_list_signing_bytes(i["identity_id"], i["control_seq"], i["hubs"], i["issued_at"], i["sequence"]),
    )
    built = wire.build_home_hub_list(
        key_of(i["signer_seed"]), i["identity_id"], i["control_seq"], i["hubs"], i["issued_at"], i["sequence"]
    )
    assert built["signature"] == v["signature"]
    chains = vector_chains(file)
    assert wire.verify_home_hub_list(built, chains[1])
    # Carried by the recovery.
    assert wire.verify_home_hub_list(built, chains[2])
    assert not wire.verify_home_hub_list(built, chains[0])
    assert not wire.verify_home_hub_list({**built, "sequence": i["sequence"] + 1}, chains[1])


def test_revocation(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "revocation")
    i = v["inputs"]
    sign_check(
        v, wire.revocation_signing_bytes(i["identity_id"], i["control_seq"], i["subkey_pubkey"], i["revoked_at"])
    )
    built = wire.build_revocation(
        key_of(i["signer_seed"]), i["identity_id"], i["control_seq"], i["subkey_pubkey"], i["revoked_at"]
    )
    assert built["signature"] == v["signature"]
    chains = vector_chains(file)
    assert wire.verify_revocation(built, chains[1])
    # A revocation is only good in the era it was signed in.
    assert not wire.verify_revocation(built, chains[2])


def record_of(file: dict[str, Any]) -> dict[str, Any]:  # noqa: F811
    v = vector(file, "device_dh_key")
    i = v["inputs"]
    assert i["signer_cert"] == "subkey_cert", "the record's cert is no longer the subkey_cert vector"
    return wire.build_device_key_record(
        key_of(i["signer_seed"]), cert_of(file), i["device_id"], i["dh_pubkey"], i["label"], i["issued_at"]
    )


def test_device_dh_key(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "device_dh_key")
    i = v["inputs"]
    sign_check(
        v,
        wire.device_key_record_signing_bytes(
            i["identity_id"], i["device_id"], i["signer_pubkey"], i["dh_pubkey"], i["label"], i["issued_at"]
        ),
    )
    record = record_of(file)
    chains = vector_chains(file)
    assert record["signature"] == v["signature"]
    assert record["signer_pubkey"] == i["signer_pubkey"]
    assert wire.verify_device_key_record(record, chains[0])
    assert wire.verify_device_key_record(record, chains[1])
    assert not wire.verify_device_key_record(record, chains[2])
    assert not wire.verify_device_key_record(record, None)
    assert not wire.verify_device_key_record({**record, "dh_pubkey_hex": "ab" * 32}, chains[0])
    other_cert = {**record["signer_cert"], "subkey_pubkey": i["identity_id"]}
    assert not wire.verify_device_key_record({**record, "signer_cert": other_cert}, chains[0])
    expiring = {**record, "signer_cert": {**record["signer_cert"], "not_after": 10}}
    assert not wire.verify_device_key_record(expiring, chains[0], 20)


def test_device_retire(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "device_retire")
    i = v["inputs"]
    ident, seq, did, at = i["identity_id"], i["control_seq"], i["device_id"], i["retired_at"]
    sign_check(v, wire.device_retirement_signing_bytes(ident, seq, did, at))
    by_controller = wire.build_device_retirement(key_of(i["signer_seed"]), ident, seq, did, at)
    by_device = wire.build_device_retirement(key_of(i["device_signer_seed"]), ident, seq, did, at)
    assert by_controller["signature"] == v["signature"]
    assert by_device["signature"] == v["signature_by_device"]
    record = record_of(file)
    chain = vector_chains(file)[1]
    assert wire.verify_device_retirement(by_controller, chain, None)
    assert wire.verify_device_retirement(by_device, chain, record)
    assert not wire.verify_device_retirement(by_device, chain, None)


def test_device_idle(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "device_idle")
    i = v["inputs"]
    ident, seq, did = i["identity_id"], i["control_seq"], i["device_id"]
    days, n, at = i["max_idle_days"], i["sequence"], i["issued_at"]
    sign_check(v, wire.device_idle_policy_signing_bytes(ident, seq, did, days, n, at))
    policy = wire.build_device_idle_policy(key_of(i["signer_seed"]), ident, seq, did, days, n, at)
    assert policy["signature"] == v["signature"]
    chains = vector_chains(file)
    assert wire.verify_device_idle_policy(policy, chains[0])
    # The transfer carries it; the recovery does not.
    assert wire.verify_device_idle_policy(policy, chains[1])
    assert not wire.verify_device_idle_policy(policy, chains[2])
    assert not wire.verify_device_idle_policy({**policy, "max_idle_days": 0}, chains[0])


def test_dr_session_v3(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "dr_session_v3")
    i = v["inputs"]
    conv = i["conversation_id"]
    a, b = bytes.fromhex(i["alice_device_scalar"]), bytes.fromhex(i["bob_device_scalar"])
    a_pub, b_pub = c.x25519_pub(a), c.x25519_pub(b)
    a_eph, b_eph = bytes.fromhex(i["alice_eph_secret"]), bytes.fromhex(i["bob_eph_secret"])

    assert c.dr_root_key(a, b_pub, conv).hex() == v["rk0"]
    init = c.dr_initiator_init(a, b_pub, conv, a_eph)
    assert init.eph_pub.hex() == v["alice_eph_pub"]
    assert (init.rk.hex(), init.cks.hex()) == (v["alice_rk"], v["alice_cks"])
    mk, nxt = c.dr_kdf_ck(init.cks)
    assert (mk.hex(), nxt.hex()) == (v["message_key"], v["next_cks"])
    assert c.dr_nonce(mk).hex() == v["nonce"]
    ct = c.dr_message_seal(mk, i["plaintext"].encode())
    assert ct.hex() == v["ciphertext"]

    resp = c.dr_responder_init(b, a_pub, conv, init.eph_pub, b_eph)
    assert resp.ckr is not None
    assert (resp.rk.hex(), resp.ckr.hex(), resp.cks.hex()) == (v["bob_rk"], v["bob_ckr"], v["bob_cks"])
    assert resp.eph_pub.hex() == v["bob_eph_pub"]
    reply_key, _ = c.dr_kdf_ck(resp.cks)
    assert reply_key.hex() == v["reply_message_key"]
    reply = c.dr_message_seal(reply_key, i["reply_plaintext"].encode())
    assert reply.hex() == v["reply_ciphertext"]

    step_rk, step_ckr = c.dr_kdf_rk(init.rk, c.x25519(a_eph, resp.eph_pub))
    assert (step_rk.hex(), step_ckr.hex()) == (v["reply_step_rk"], v["reply_step_ckr"])

    # The same exchange through the session state machine, both sides.
    bob = _Session.responder(b, a_pub, conv, v["alice_eph_pub"], b_eph)
    alice = _Session.initiator(a, b_pub, conv, a_eph)
    assert bob.open(v["alice_eph_pub"], 0, 0, ct) == i["plaintext"].encode()
    assert alice.open(v["bob_eph_pub"], 0, 0, reply) == i["reply_plaintext"].encode()


def test_dm_envelope_v3(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "dm_envelope_v3")
    i = v["inputs"]
    conv, mid = i["conversation_id"], i["message_id"]
    k, nonce = bytes.fromhex(i["message_key"]), bytes.fromhex(i["body_nonce"])
    body = c.dm_v3_body_seal(k, nonce, conv, mid, i["plaintext"].encode())
    assert body.hex() == v["body_ciphertext"]
    assert c.dm_v3_body_open(k, nonce, conv, mid, body) == i["plaintext"].encode()
    with pytest.raises(c.DecryptionError):
        c.dm_v3_body_open(k, nonce, conv, "another-id", body)
    slots = []
    for s, want in zip(i["slots"], v["slot_key_ciphertexts"], strict=True):
        mk = bytes.fromhex(s["message_key"])
        key_ct = c.dr_message_seal(mk, k)
        assert key_ct.hex() == want
        assert c.dr_message_open(mk, key_ct) == k
        slots.append(
            {
                "device_id": s["device_id"],
                "dh_pubkey_hex": s["dh_pubkey"],
                "message_index": s["message_index"],
                "prev_count": s["prev_count"],
                "key_ct_hex": key_ct.hex(),
            }
        )
    env = {
        "v": 3,
        "conv_id": conv,
        "message_id": mid,
        "sender_device_id": i["sender_device_id"],
        "body_nonce_hex": nonce.hex(),
        "body_ct_hex": body.hex(),
        "slots": slots,
    }
    sign_check(v, wire.envelope_signing_bytes(env))
    assert wire.envelope_signing_bytes({**env, "slots": slots[::-1]}).hex() == v["signing_bytes"]


def test_voice_key_wrap_v2(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "voice_key_wrap_v2")
    i = v["inputs"]
    s, r = bytes.fromhex(i["sender_device_scalar"]), bytes.fromhex(i["recipient_device_scalar"])
    key, salt = bytes.fromhex(i["sender_key"]), bytes.fromhex(i["nonce_salt"])
    nonce = bytes.fromhex(i["wrap_nonce"])
    wrapped = c.voice_key_wrap(s, c.x25519_pub(r), i["channel_id"], key, salt, i["key_id"], nonce)
    assert wrapped.hex() == v["ciphertext"]
    assert c.voice_key_unwrap(r, c.x25519_pub(s), i["channel_id"], wrapped, nonce) == (key, salt, i["key_id"])
    with pytest.raises(c.DecryptionError):
        c.voice_key_unwrap(r, c.x25519_pub(s), "another-channel", wrapped, nonce)


@pytest.mark.parametrize("name", ["voice_packet_ctr0", "voice_packet_ctr7"])
def test_voice_packet(file: dict[str, Any], name: str) -> None:  # noqa: F811
    v = vector(file, name)
    i = v["inputs"]
    key, salt, opus = bytes.fromhex(i["sender_key"]), bytes.fromhex(i["nonce_salt"]), bytes.fromhex(i["opus"])
    packet = c.voice_packet_seal(key, salt, i["key_id"], i["counter"], i["timestamp"], opus)
    assert packet.hex() == v["packet"]
    assert c.voice_packet_open(key, salt, packet) == (i["key_id"], i["counter"], i["timestamp"], opus)


def test_voice_packet_header_is_authenticated(file: dict[str, Any]) -> None:  # noqa: F811
    v = vector(file, "voice_packet_ctr0")
    i = v["inputs"]
    packet = bytearray.fromhex(v["packet"])
    packet[15] ^= 1  # ts is in the AAD
    with pytest.raises(c.DecryptionError):
        c.voice_packet_open(bytes.fromhex(i["sender_key"]), bytes.fromhex(i["nonce_salt"]), bytes(packet))
