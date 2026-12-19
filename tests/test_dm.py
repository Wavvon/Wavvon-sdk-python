from __future__ import annotations

import os

import pytest

from wavvon import DmError, DmErrorReason, MemoryStore
from wavvon import _crypto as c
from wavvon.dm import MAX_SKIP, _Session, verify_envelope
from wavvon.identity import create_program_identity
from wavvon.wire import envelope_signing_bytes


def pair() -> tuple[_Session, _Session]:
    a, b = os.urandom(32), os.urandom(32)
    a_pub, b_pub = c.x25519_pub(a), c.x25519_pub(b)
    alice = _Session.initiator(a, b_pub, "conv", os.urandom(32))
    # Bob learns Alice's ratchet key from her first message.
    bob = _Session.responder(b, a_pub, "conv", alice.dhs_pub, os.urandom(32))
    return alice, bob


def test_out_of_order_uses_the_skip_cache() -> None:
    alice, bob = pair()
    first_pub = alice.dhs_pub
    sealed = [(alice.seal(f"m{i}".encode()), first_pub) for i in range(3)]
    for i in (2, 0, 1):
        (ct, index, prev), pub = sealed[i]
        assert bob.open(pub, index, prev, ct) == f"m{i}".encode()


def test_reply_steps_the_ratchet_both_ways() -> None:
    alice, bob = pair()
    ct, i, p = alice.seal(b"ping")
    assert bob.open(alice.dhs_pub, i, p, ct) == b"ping"
    pub = bob.dhs_pub
    ct, i, p = bob.seal(b"pong")
    assert alice.open(pub, i, p, ct) == b"pong"
    ct, i, p = alice.seal(b"again")
    assert bob.open(alice.dhs_pub, i, p, ct) == b"again"


def test_too_many_skipped() -> None:
    alice, bob = pair()
    pub = alice.dhs_pub
    for _ in range(MAX_SKIP + 2):
        alice.seal(b"x")
    ct, i, p = alice.seal(b"late")
    with pytest.raises(DmError) as e:
        bob.open(pub, i, p, ct)
    assert e.value.reason is DmErrorReason.TOO_MANY_SKIPPED


def test_tampered_ciphertext_fails_closed() -> None:
    alice, bob = pair()
    ct, i, p = alice.seal(b"hi")
    with pytest.raises(DmError) as e:
        bob.open(alice.dhs_pub, i, p, ct[:-1] + bytes([ct[-1] ^ 1]))
    assert e.value.reason is DmErrorReason.DECRYPTION_FAILED


def test_envelope_must_be_signed_by_its_sender() -> None:
    from wavvon import identity_from_seed

    me, other = identity_from_seed(os.urandom(32)), identity_from_seed(os.urandom(32))
    env = {
        "v": 3,
        "conv_id": "conv",
        "message_id": "m1",
        "sender_pubkey": me.public_key,
        "sender_device_id": "a" * 32,
        "body_nonce_hex": "00" * 12,
        "body_ct_hex": "aa",
        "slots": [
            {"device_id": "b" * 32, "dh_pubkey_hex": "cc", "message_index": 0, "prev_count": 0, "key_ct_hex": "dd"}
        ],
    }
    signed = {**env, "signature_hex": me.sign(envelope_signing_bytes(env)).hex()}
    assert verify_envelope("conv", signed, me.public_key) == me.public_key
    bad_cases = (
        (signed, other.public_key),
        ({**signed, "body_ct_hex": "ab"}, me.public_key),
        ({**signed, "conv_id": "other"}, me.public_key),
    )
    for bad_env, sender in bad_cases:
        with pytest.raises(DmError) as e:
            verify_envelope("conv", bad_env, sender)
        assert e.value.reason is DmErrorReason.NOT_SIGNED_BY_SENDER

    # Signed by a device subkey whose cert is live under the sender's chain.
    ident = create_program_identity("phone")
    cert, sender = ident.cert, ident.identity_id
    from_device = {**env, "sender_pubkey": sender}
    by_device = {
        **from_device,
        "signer_cert": cert,
        "signature_hex": ident.sign(envelope_signing_bytes(from_device)).hex(),
    }
    assert verify_envelope("conv", by_device, sender, ident.chain) == ident.public_key
    rejected = (
        (by_device, None),
        ({**by_device, "signer_cert": {**cert, "device_label": "laptop"}}, ident.chain),
        (by_device, create_program_identity().chain),
    )
    for bad_env, chain in rejected:
        with pytest.raises(DmError):
            verify_envelope("conv", bad_env, sender, chain)


def test_memory_store_roundtrip() -> None:
    s = MemoryStore()
    assert s.get("k") is None
    s.put("k", b"v")
    assert s.get("k") == b"v"
    s.delete("k")
    assert s.get("k") is None
