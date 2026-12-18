"""Key derivations and AEADs behind E2E DMs and voice, byte for byte as in
Wavvon-server crates/identity/src/{device,dm,voice}.rs, pinned by the
master_from_entropy, dr_session_v3, dm_envelope_v3, voice_key_wrap_v2 and
voice_packet_* vectors. Secrets and public keys are raw 32-byte X25519 values; every
ciphertext is AES-256-GCM with the tag appended. The functions are pure:
nonces and ephemeral scalars are arguments."""

from __future__ import annotations

import struct
from dataclasses import dataclass

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat


class DecryptionError(Exception):
    """An AEAD did not open."""


def x25519(secret: bytes, pub: bytes) -> bytes:
    return X25519PrivateKey.from_private_bytes(secret).exchange(X25519PublicKey.from_public_bytes(pub))


def x25519_pub(secret: bytes) -> bytes:
    return X25519PrivateKey.from_private_bytes(secret).public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)


def hkdf(ikm: bytes, salt: bytes | None, info: str, length: int = 32) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=salt, info=info.encode()).derive(ikm)


def aead_seal(key: bytes, nonce: bytes, plaintext: bytes, aad: bytes | None = None) -> bytes:
    return AESGCM(key).encrypt(nonce, plaintext, aad)


def aead_open(key: bytes, nonce: bytes, ciphertext: bytes, aad: bytes | None = None) -> bytes:
    if len(nonce) != 12:
        raise DecryptionError("nonce must be 12 bytes")
    try:
        return AESGCM(key).decrypt(nonce, ciphertext, aad)
    except InvalidTag as e:
        raise DecryptionError("decryption failed") from e


def be32(v: int) -> bytes:
    return struct.pack(">I", v)


def master_seed_from_entropy(entropy: bytes) -> bytes:
    """The master's Ed25519 seed: HKDF-SHA256(entropy, no salt,
    wavvon/master/v1) (vector master_from_entropy)."""
    return hkdf(entropy, None, "wavvon/master/v1")


# ---- the double ratchet between two device keys ----


def dr_root_key(my_static: bytes, their_static: bytes, conv_id: str) -> bytes:
    return hkdf(x25519(my_static, their_static), conv_id.encode(), "wavvon/dr-init/v3")


def dr_kdf_rk(rk: bytes, dh_out: bytes) -> tuple[bytes, bytes]:
    out = hkdf(dh_out, rk, "wavvon/dr-rk/v2", 64)
    return out[:32], out[32:]


def dr_kdf_ck(ck: bytes) -> tuple[bytes, bytes]:
    out = hkdf(ck, None, "wavvon/dr-ck-step/v2", 64)
    return out[:32], out[32:]


def dr_nonce(msg_key: bytes) -> bytes:
    return hkdf(msg_key, None, "wavvon/dr-nonce/v2", 12)


def dr_message_seal(msg_key: bytes, plaintext: bytes) -> bytes:
    return aead_seal(msg_key, dr_nonce(msg_key), plaintext)


def dr_message_open(msg_key: bytes, ciphertext: bytes) -> bytes:
    return aead_open(msg_key, dr_nonce(msg_key), ciphertext)


@dataclass
class DrInit:
    rk: bytes
    cks: bytes
    ckr: bytes | None
    eph_pub: bytes


def dr_initiator_init(my_static: bytes, their_static: bytes, conv_id: str, eph: bytes) -> DrInit:
    rk0 = dr_root_key(my_static, their_static, conv_id)
    rk, cks = dr_kdf_rk(rk0, x25519(eph, their_static))
    return DrInit(rk, cks, None, x25519_pub(eph))


def dr_responder_init(my_static: bytes, their_static: bytes, conv_id: str, incoming_dhr: bytes, eph: bytes) -> DrInit:
    rk0 = dr_root_key(my_static, their_static, conv_id)
    rk1, ckr = dr_kdf_rk(rk0, x25519(my_static, incoming_dhr))
    rk, cks = dr_kdf_rk(rk1, x25519(eph, incoming_dhr))
    return DrInit(rk, cks, ckr, x25519_pub(eph))


# ---- envelope v3 body ----


def dm_body_aad(conv_id: str, message_id: str) -> bytes:
    return conv_id.encode() + message_id.encode()


def dm_v3_body_seal(k: bytes, nonce: bytes, conv_id: str, message_id: str, plaintext: bytes) -> bytes:
    """The body of an envelope v3: AES-256-GCM under K, AAD conv_id || message_id."""
    return aead_seal(k, nonce, plaintext, dm_body_aad(conv_id, message_id))


def dm_v3_body_open(k: bytes, nonce: bytes, conv_id: str, message_id: str, ciphertext: bytes) -> bytes:
    return aead_open(k, nonce, ciphertext, dm_body_aad(conv_id, message_id))


# ---- voice ----

VOICE_HEADER_LEN = 16


def _voice_wrap_key(my_secret: bytes, peer_pub: bytes, channel_id: str) -> bytes:
    return hkdf(x25519(my_secret, peer_pub), channel_id.encode(), "wavvon/voice-key/v2")


def voice_key_wrap(
    my_secret: bytes,
    recipient_pub: bytes,
    channel_id: str,
    sender_key: bytes,
    salt: bytes,
    key_id: int,
    nonce: bytes,
) -> bytes:
    """Wraps a voice sender key (key, salt, key_id) from this device's DM
    secret to one recipient device's DM public key."""
    plain = sender_key + salt + be32(key_id)
    return aead_seal(_voice_wrap_key(my_secret, recipient_pub, channel_id), nonce, plain)


def voice_key_unwrap(
    my_secret: bytes, sender_pub: bytes, channel_id: str, ciphertext: bytes, nonce: bytes
) -> tuple[bytes, bytes, int]:
    plain = aead_open(_voice_wrap_key(my_secret, sender_pub, channel_id), nonce, ciphertext)
    if len(plain) != 40:
        raise DecryptionError("wrapped voice key must be 40 bytes")
    return plain[:32], plain[32:36], int(struct.unpack(">I", plain[36:])[0])


def _voice_nonce(salt: bytes, ctr: int) -> bytes:
    return salt + struct.pack(">Q", ctr)


def voice_packet_seal(sender_key: bytes, salt: bytes, key_id: int, ctr: int, ts: int, opus: bytes) -> bytes:
    """An uplink datagram: key_id(4) || ctr(8) || ts(4), big-endian, which is
    also the AEAD's associated data, then the ciphertext of the Opus packet."""
    header = struct.pack(">IQI", key_id, ctr, ts)
    return header + aead_seal(sender_key, _voice_nonce(salt, ctr), opus, header)


def voice_packet_open(sender_key: bytes, salt: bytes, packet: bytes) -> tuple[int, int, int, bytes]:
    """Returns (key_id, ctr, ts, opus). Raises DecryptionError for a packet that does not open."""
    if len(packet) < VOICE_HEADER_LEN + 16:
        raise DecryptionError("voice packet too short")
    key_id, ctr, ts = struct.unpack(">IQI", packet[:VOICE_HEADER_LEN])
    opus = aead_open(sender_key, _voice_nonce(salt, ctr), packet[VOICE_HEADER_LEN:], packet[:VOICE_HEADER_LEN])
    return key_id, ctr, ts, opus
