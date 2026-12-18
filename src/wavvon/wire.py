"""Signing bytes of the DM envelopes and the multi-device records
(wire-format.md, multi-device-dms.md), each pinned by a vector in
Wavvon-server's wire-vectors.json. Records travel as dicts in the hub's JSON
shape; `verify_*` checks one, `build_*` (with an Ed25519 key) signs one."""

from __future__ import annotations

import struct
from collections.abc import Iterable, Mapping
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat


def _u32(v: int) -> bytes:
    return struct.pack("<I", v)


def _u64(v: int) -> bytes:
    return struct.pack("<Q", v)


def _str(s: str) -> bytes:
    raw = s.encode("utf-8")
    return _u32(len(raw)) + raw


def _strs(v: Iterable[str]) -> bytes:
    items = list(v)
    return _u32(len(items)) + b"".join(_str(s) for s in items)


def federated_plaintext_dm_signing_bytes(conv_id: str, conv_type: str, content: str) -> bytes:
    """The v1 signing input of a plaintext DM."""
    return b"wavvon/federated-dm/v1\0" + _str(conv_id) + _str(conv_type) + _str(content)


def federated_plaintext_dm_v2_signing_bytes(
    conv_id: str, conv_type: str, content: str, message_id: str, created_at: int, members: Iterable[str]
) -> bytes:
    """The v2 signing input of a plaintext DM: it also covers the message id,
    the timestamp and the member set (sorted, de-duplicated)."""
    return (
        b"wavvon/federated-dm/v2\0"
        + _str(conv_id)
        + _str(conv_type)
        + _str(content)
        + _str(message_id)
        + _u64(created_at)
        + _strs(sorted(set(members)))
    )


def subkey_cert_signing_bytes(
    master: str,
    subkey: str,
    label: str,
    issued_at: int,
    not_after: int | None,
    fallback_hubs: Iterable[str],
) -> bytes:
    out = b"wavvon/subkey-cert/v1\0" + _str(master) + _str(subkey) + _str(label) + _u64(issued_at)
    out += b"\x00" if not_after is None else b"\x01" + _u64(not_after)
    return out + _strs(fallback_hubs)


def verify_signature(pubkey_hex: str, message: bytes, signature: bytes) -> bool:
    """Ed25519 verification by a hex public key; False for any malformed input."""
    try:
        pub = bytes.fromhex(pubkey_hex)
        if len(pub) != 32:
            return False
        Ed25519PublicKey.from_public_bytes(pub).verify(signature, message)
    except (ValueError, InvalidSignature):
        return False
    return True


def verify_subkey_cert(cert: Mapping[str, Any]) -> bool:
    """Whether the master key signed this SubkeyCert (the hub's JSON shape)."""
    try:
        msg = subkey_cert_signing_bytes(
            cert["master_pubkey"],
            cert["subkey_pubkey"],
            cert["device_label"],
            cert["issued_at"],
            cert.get("not_after"),
            cert.get("fallback_hubs") or [],
        )
        return verify_signature(cert["master_pubkey"], msg, bytes.fromhex(cert["signature"]))
    except (KeyError, TypeError, ValueError, struct.error):
        return False


def _v(d: Mapping[str, Any], k: str) -> Any:
    v = d[k]
    if v is None:
        raise KeyError(k)
    return v


# ---- multi-device records ----

_MAX_LABEL = 256


def is_valid_device_id(s: Any) -> bool:
    """A device id is 16 random bytes as 32 lowercase hex characters."""
    return isinstance(s, str) and len(s) == 32 and all(ch in "0123456789abcdef" for ch in s)


def device_key_record_signing_bytes(
    master: str, device_id: str, signer: str, dh_pubkey_hex: str, label: str, issued_at: int
) -> bytes:
    """What a device's subkey signs to publish its X25519 DM key (device-dh-key/v1)."""
    return (
        b"wavvon/device-dh-key/v1\0"
        + _str(master)
        + _str(device_id)
        + _str(signer)
        + _str(dh_pubkey_hex)
        + _str(label)
        + _u64(issued_at)
    )


def device_retirement_signing_bytes(master: str, device_id: str, retired_at: int) -> bytes:
    return b"wavvon/device-retire/v1\0" + _str(master) + _str(device_id) + _u64(retired_at)


def device_idle_policy_signing_bytes(
    master: str, device_id: str, max_idle_days: int, sequence: int, issued_at: int
) -> bytes:
    return (
        b"wavvon/device-idle/v1\0"
        + _str(master)
        + _str(device_id)
        + _u32(max_idle_days)
        + _u64(sequence)
        + _u64(issued_at)
    )


def home_hub_list_signing_bytes(master: str, hubs: Iterable[str], issued_at: int, sequence: int) -> bytes:
    return b"wavvon/home-hub-list/v1\0" + _str(master) + _strs(hubs) + _u64(issued_at) + _u64(sequence)


def revocation_signing_bytes(master: str, subkey: str, revoked_at: int) -> bytes:
    return b"wavvon/revocation/v1\0" + _str(master) + _str(subkey) + _u64(revoked_at)


def dm_v3_signing_bytes(
    conv_id: str,
    message_id: str,
    sender_device_id: str,
    body_nonce_hex: str,
    body_ct_hex: str,
    slots: Iterable[Mapping[str, Any]],
) -> bytes:
    """Signing input of an envelope v3 (dm-ciphertext/v3): the slots are
    signed sorted by device id, whatever order they are listed in."""
    ordered = sorted(slots, key=lambda x: str(x["device_id"]))
    out = (
        b"wavvon/dm-ciphertext/v3\0"
        + _str(conv_id)
        + _str(message_id)
        + _str(sender_device_id)
        + _str(body_nonce_hex)
        + _str(body_ct_hex)
        + _u32(len(ordered))
    )
    for x in ordered:
        out += (
            _str(x["device_id"])
            + _str(x["dh_pubkey_hex"])
            + _u32(x["message_index"])
            + _u32(x["prev_count"])
            + _str(x["key_ct_hex"])
        )
    return out


def envelope_signing_bytes(env: Mapping[str, Any]) -> bytes:
    """dm_v3_signing_bytes of an envelope v3 dict."""
    return dm_v3_signing_bytes(
        env["conv_id"],
        env["message_id"],
        env["sender_device_id"],
        env["body_nonce_hex"],
        env["body_ct_hex"],
        env["slots"],
    )


def _sig(pubkey: str, msg: bytes, sig_hex: Any) -> bool:
    try:
        sig = bytes.fromhex(sig_hex)
    except (ValueError, TypeError):
        return False
    return verify_signature(pubkey, msg, sig)


def verify_device_key_record(record: Mapping[str, Any], now: int | None = None) -> bool:
    """The record's shape, its cert against the master and the record against
    the cert's subkey; with `now`, also the cert's expiry. A revocation of the
    subkey is the caller's to apply."""
    try:
        dh = str(_v(record, "dh_pubkey_hex"))
        cert = _v(record, "signer_cert")
        if not is_valid_device_id(record["device_id"]) or len(dh) != 64 or dh != dh.lower():
            return False
        bytes.fromhex(dh)
        if len(str(record["label"]).encode()) > _MAX_LABEL:
            return False
        if cert.get("master_pubkey") != record["master_pubkey"] or cert.get("subkey_pubkey") != record["signer_pubkey"]:
            return False
        if not verify_subkey_cert(cert):
            return False
        not_after = cert.get("not_after")
        if now is not None and not_after is not None and not_after <= now:
            return False
        msg = device_key_record_signing_bytes(
            record["master_pubkey"],
            record["device_id"],
            record["signer_pubkey"],
            dh,
            record["label"],
            record["issued_at"],
        )
        return _sig(record["signer_pubkey"], msg, record["signature"])
    except (KeyError, TypeError, ValueError, AttributeError, struct.error):
        return False


def _master_or_device(
    master: str, device_id: str, signer: str, record: Mapping[str, Any] | None, msg: bytes, sig: Any
) -> bool:
    if signer != master:
        if record is None or record.get("master_pubkey") != master or record.get("device_id") != device_id:
            return False
        if record.get("signer_pubkey") != signer or not verify_device_key_record(record):
            return False
    return _sig(signer, msg, sig)


def verify_device_retirement(ret: Mapping[str, Any], record: Mapping[str, Any] | None) -> bool:
    """Signed by the master, or by `record`'s signer (the retired device's record)."""
    try:
        msg = device_retirement_signing_bytes(ret["master_pubkey"], ret["device_id"], ret["retired_at"])
        return _master_or_device(
            ret["master_pubkey"], ret["device_id"], ret["signer_pubkey"], record, msg, ret["signature"]
        )
    except (KeyError, TypeError, ValueError, struct.error):
        return False


def verify_device_idle_policy(policy: Mapping[str, Any], record: Mapping[str, Any] | None) -> bool:
    """As verify_device_retirement."""
    try:
        msg = device_idle_policy_signing_bytes(
            policy["master_pubkey"],
            policy["device_id"],
            policy["max_idle_days"],
            policy["sequence"],
            policy["issued_at"],
        )
        return _master_or_device(
            policy["master_pubkey"], policy["device_id"], policy["signer_pubkey"], record, msg, policy["signature"]
        )
    except (KeyError, TypeError, ValueError, struct.error):
        return False


def verify_home_hub_list(lst: Mapping[str, Any]) -> bool:
    try:
        msg = home_hub_list_signing_bytes(lst["master_pubkey"], lst["hubs"], lst["issued_at"], lst["sequence"])
        return _sig(lst["master_pubkey"], msg, lst["signature"])
    except (KeyError, TypeError, ValueError, struct.error):
        return False


def public_hex(key: Ed25519PrivateKey) -> str:
    return key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw).hex()


def build_subkey_cert(
    master: Ed25519PrivateKey, subkey: str, label: str, issued_at: int, fallback_hubs: list[str]
) -> dict[str, Any]:
    m = public_hex(master)
    sig = master.sign(subkey_cert_signing_bytes(m, subkey, label, issued_at, None, fallback_hubs))
    return {
        "master_pubkey": m,
        "subkey_pubkey": subkey,
        "device_label": label,
        "issued_at": issued_at,
        "not_after": None,
        "fallback_hubs": fallback_hubs,
        "signature": sig.hex(),
    }


def build_device_key_record(
    signer: Ed25519PrivateKey, cert: Mapping[str, Any], device_id: str, dh_pubkey_hex: str, label: str, issued_at: int
) -> dict[str, Any]:
    master, me = cert["master_pubkey"], public_hex(signer)
    msg = device_key_record_signing_bytes(master, device_id, me, dh_pubkey_hex, label, issued_at)
    return {
        "master_pubkey": master,
        "device_id": device_id,
        "signer_pubkey": me,
        "dh_pubkey_hex": dh_pubkey_hex,
        "label": label,
        "issued_at": issued_at,
        "signer_cert": dict(cert),
        "signature": signer.sign(msg).hex(),
    }


def build_device_retirement(signer: Ed25519PrivateKey, master: str, device_id: str, retired_at: int) -> dict[str, Any]:
    return {
        "master_pubkey": master,
        "device_id": device_id,
        "retired_at": retired_at,
        "signer_pubkey": public_hex(signer),
        "signature": signer.sign(device_retirement_signing_bytes(master, device_id, retired_at)).hex(),
    }


def build_device_idle_policy(
    signer: Ed25519PrivateKey, master: str, device_id: str, days: int, sequence: int, issued_at: int
) -> dict[str, Any]:
    msg = device_idle_policy_signing_bytes(master, device_id, days, sequence, issued_at)
    return {
        "master_pubkey": master,
        "device_id": device_id,
        "max_idle_days": days,
        "sequence": sequence,
        "issued_at": issued_at,
        "signer_pubkey": public_hex(signer),
        "signature": signer.sign(msg).hex(),
    }


def build_home_hub_list(master: Ed25519PrivateKey, hubs: list[str], issued_at: int, sequence: int) -> dict[str, Any]:
    m = public_hex(master)
    return {
        "master_pubkey": m,
        "hubs": hubs,
        "issued_at": issued_at,
        "sequence": sequence,
        "signature": master.sign(home_hub_list_signing_bytes(m, hubs, issued_at, sequence)).hex(),
    }


def build_revocation(master: Ed25519PrivateKey, subkey: str, revoked_at: int) -> dict[str, Any]:
    m = public_hex(master)
    return {
        "master_pubkey": m,
        "subkey_pubkey": subkey,
        "revoked_at": revoked_at,
        "signature": master.sign(revocation_signing_bytes(m, subkey, revoked_at)).hex(),
    }
