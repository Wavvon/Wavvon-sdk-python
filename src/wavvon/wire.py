"""Signing bytes of the DM envelopes, the multi-device records and the
controller-signed identity records (wire-format.md, multi-device-dms.md,
identity-control.md section 8), each pinned by a vector in Wavvon-server's
wire-vectors.json. Records travel as dicts in the hub's JSON shape; `build_*`
(with an Ed25519 key) signs one, `verify_*` checks one against the identity's
control chain: nothing signed for an identity is trusted without it."""

from __future__ import annotations

import hashlib
import struct
from collections.abc import Iterable, Mapping
from typing import TYPE_CHECKING, Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

if TYPE_CHECKING:
    from .control import ControlChain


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


def _sorted_strs(v: Iterable[str]) -> bytes:
    return _strs(sorted(v))


def federated_plaintext_dm_signing_bytes(conv_id: str, conv_type: str, content: str) -> bytes:
    """The v1 signing input of a plaintext DM (verification of old rows only)."""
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


def verify_signature(pubkey_hex: str, message: bytes, signature: bytes) -> bool:
    """Ed25519 verification by a hex public key; False for any malformed input."""
    try:
        pub = bytes.fromhex(pubkey_hex)
        if len(pub) != 32:
            return False
        Ed25519PublicKey.from_public_bytes(pub).verify(signature, message)
    except (ValueError, TypeError, InvalidSignature):
        return False
    return True


def verify_signature_hex(pubkey_hex: str, message: bytes, signature_hex: Any) -> bool:
    """verify_signature with the signature as hex."""
    try:
        sig = bytes.fromhex(signature_hex)
    except (ValueError, TypeError):
        return False
    return verify_signature(pubkey_hex, message, sig)


_sig = verify_signature_hex


def signed_record_hash(signing_bytes: bytes, signature_hex: str) -> str:
    """How chained and carried records are named: lowercase hex SHA-256 of the
    signing bytes followed by the 64 signature bytes."""
    try:
        sig = bytes.fromhex(signature_hex)
    except (ValueError, TypeError) as e:
        raise ValueError("signature is not hex") from e
    return hashlib.sha256(signing_bytes + sig).hexdigest()


def is_pubkey_hex(s: Any) -> bool:
    """64 lowercase hex characters."""
    return isinstance(s, str) and len(s) == 64 and all(ch in "0123456789abcdef" for ch in s)


def _v(d: Mapping[str, Any], k: str) -> Any:
    v = d[k]
    if v is None:
        raise KeyError(k)
    return v


# ---- the device cert ----


def subkey_cert_signing_bytes(
    identity_id: str,
    control_seq: int,
    subkey: str,
    label: str,
    issued_at: int,
    not_after: int | None,
    fallback_hubs: Iterable[str],
) -> bytes:
    """What the controller of era `control_seq` signs to link a device subkey
    to an identity (subkey-cert/v2)."""
    out = (
        b"wavvon/subkey-cert/v2\0"
        + _str(identity_id)
        + _u64(control_seq)
        + _str(subkey)
        + _str(label)
        + _u64(issued_at)
    )
    out += b"\x00" if not_after is None else b"\x01" + _u64(not_after)
    return out + _strs(fallback_hubs)


def cert_signing_bytes(cert: Mapping[str, Any]) -> bytes:
    """subkey_cert_signing_bytes of a cert dict."""
    return subkey_cert_signing_bytes(
        cert["identity_id"],
        cert["control_seq"],
        cert["subkey_pubkey"],
        cert["device_label"],
        cert["issued_at"],
        cert.get("not_after"),
        cert.get("fallback_hubs") or [],
    )


def cert_expired_at(cert: Mapping[str, Any], now: int | None) -> bool:
    """Whether the cert's not_after has passed at `now` (None skips the clock)."""
    not_after = cert.get("not_after")
    return now is not None and not_after is not None and now >= not_after


# ---- multi-device records ----

_MAX_LABEL = 256


def is_valid_device_id(s: Any) -> bool:
    """A device id is 16 random bytes as 32 lowercase hex characters."""
    return isinstance(s, str) and len(s) == 32 and all(ch in "0123456789abcdef" for ch in s)


def device_key_record_signing_bytes(
    identity_id: str, device_id: str, signer: str, dh_pubkey_hex: str, label: str, issued_at: int
) -> bytes:
    """What a device's subkey signs to publish its X25519 DM key (device-dh-key/v1)."""
    return (
        b"wavvon/device-dh-key/v1\0"
        + _str(identity_id)
        + _str(device_id)
        + _str(signer)
        + _str(dh_pubkey_hex)
        + _str(label)
        + _u64(issued_at)
    )


def device_retirement_signing_bytes(identity_id: str, control_seq: int, device_id: str, retired_at: int) -> bytes:
    return b"wavvon/device-retire/v2\0" + _str(identity_id) + _u64(control_seq) + _str(device_id) + _u64(retired_at)


def device_idle_policy_signing_bytes(
    identity_id: str, control_seq: int, device_id: str, max_idle_days: int, sequence: int, issued_at: int
) -> bytes:
    return (
        b"wavvon/device-idle/v2\0"
        + _str(identity_id)
        + _u64(control_seq)
        + _str(device_id)
        + _u32(max_idle_days)
        + _u64(sequence)
        + _u64(issued_at)
    )


def idle_policy_signing_bytes(policy: Mapping[str, Any]) -> bytes:
    """device_idle_policy_signing_bytes of a policy dict."""
    return device_idle_policy_signing_bytes(
        policy["identity_id"],
        policy["control_seq"],
        policy["device_id"],
        policy["max_idle_days"],
        policy["sequence"],
        policy["issued_at"],
    )


def home_hub_list_signing_bytes(
    identity_id: str, control_seq: int, hubs: Iterable[str], issued_at: int, sequence: int
) -> bytes:
    return (
        b"wavvon/home-hub-list/v2\0"
        + _str(identity_id)
        + _u64(control_seq)
        + _strs(hubs)
        + _u64(issued_at)
        + _u64(sequence)
    )


def hub_list_signing_bytes(lst: Mapping[str, Any]) -> bytes:
    """home_hub_list_signing_bytes of a list dict."""
    return home_hub_list_signing_bytes(
        lst["identity_id"], lst["control_seq"], lst["hubs"], lst["issued_at"], lst["sequence"]
    )


def revocation_signing_bytes(identity_id: str, control_seq: int, subkey: str, revoked_at: int) -> bytes:
    return b"wavvon/revocation/v2\0" + _str(identity_id) + _u64(control_seq) + _str(subkey) + _u64(revoked_at)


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


_ERRORS = (KeyError, TypeError, ValueError, AttributeError, struct.error)


def verify_device_key_record(record: Mapping[str, Any], chain: ControlChain | None, now: int | None = None) -> bool:
    """The record's shape, its cert against the control chain (signature and
    era) and the record against the cert's subkey; with `now`, also the cert's
    expiry. A revocation of the subkey is the caller's to apply."""
    try:
        dh = str(_v(record, "dh_pubkey_hex"))
        cert = _v(record, "signer_cert")
        if not is_valid_device_id(record["device_id"]) or len(dh) != 64 or dh != dh.lower():
            return False
        bytes.fromhex(dh)
        if len(str(record["label"]).encode()) > _MAX_LABEL:
            return False
        if cert.get("identity_id") != record["identity_id"] or cert.get("subkey_pubkey") != record["signer_pubkey"]:
            return False
        if chain is None or chain.identity_id != record["identity_id"] or not chain.cert_is_live(cert):
            return False
        if cert_expired_at(cert, now):
            return False
        msg = device_key_record_signing_bytes(
            record["identity_id"],
            record["device_id"],
            record["signer_pubkey"],
            dh,
            record["label"],
            record["issued_at"],
        )
        return _sig(record["signer_pubkey"], msg, record["signature"])
    except _ERRORS:
        return False


def verify_device_retirement(
    ret: Mapping[str, Any], chain: ControlChain | None, record: Mapping[str, Any] | None
) -> bool:
    """Signed by the controller of the head's era, or by `record`'s signer (the
    retired device's record, itself checked against the chain)."""
    try:
        if not is_valid_device_id(ret["device_id"]) or chain is None or ret["identity_id"] != chain.identity_id:
            return False
        msg = device_retirement_signing_bytes(
            ret["identity_id"], ret["control_seq"], ret["device_id"], ret["retired_at"]
        )
        seq = ret["control_seq"]
        if seq == chain.sequence and chain.controller_at(seq) == ret["signer_pubkey"]:
            return _sig(ret["signer_pubkey"], msg, ret["signature"])
        if (
            record is None
            or record.get("identity_id") != ret["identity_id"]
            or record.get("device_id") != ret["device_id"]
        ):
            return False
        if record.get("signer_pubkey") != ret["signer_pubkey"] or not verify_device_key_record(record, chain):
            return False
        return _sig(ret["signer_pubkey"], msg, ret["signature"])
    except _ERRORS:
        return False


def verify_device_idle_policy(policy: Mapping[str, Any], chain: ControlChain | None) -> bool:
    """Signed by the controller of its era and live at the chain's head
    (signed in the head's era, or carried by it)."""
    try:
        if not is_valid_device_id(policy["device_id"]) or chain is None or policy["identity_id"] != chain.identity_id:
            return False
        return chain.signed_record_is_live(
            policy["control_seq"], idle_policy_signing_bytes(policy), policy["signature"]
        )
    except _ERRORS:
        return False


def verify_home_hub_list(lst: Mapping[str, Any], chain: ControlChain | None) -> bool:
    """Signed by the controller of its era and live at the chain's head."""
    try:
        if chain is None or lst["identity_id"] != chain.identity_id:
            return False
        return chain.signed_record_is_live(lst["control_seq"], hub_list_signing_bytes(lst), lst["signature"])
    except _ERRORS:
        return False


def verify_revocation(entry: Mapping[str, Any], chain: ControlChain | None) -> bool:
    """An unlink is only good in the era it was signed in: the head's."""
    try:
        if chain is None or entry["identity_id"] != chain.identity_id or entry["control_seq"] != chain.sequence:
            return False
        msg = revocation_signing_bytes(
            entry["identity_id"], entry["control_seq"], entry["subkey_pubkey"], entry["revoked_at"]
        )
        return chain.controller_signed(entry["control_seq"], msg, entry["signature"])
    except _ERRORS:
        return False


def idle_policy_hash(policy: Mapping[str, Any]) -> str:
    """The hash a transfer carries to keep an idle policy alive."""
    return signed_record_hash(idle_policy_signing_bytes(policy), policy["signature"])


def home_hub_list_hash(lst: Mapping[str, Any]) -> str:
    """The hash a control record carries to keep a home hub list alive."""
    return signed_record_hash(hub_list_signing_bytes(lst), lst["signature"])


def public_hex(key: Ed25519PrivateKey) -> str:
    return key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw).hex()


def build_subkey_cert(
    controller: Ed25519PrivateKey,
    identity_id: str,
    control_seq: int,
    subkey: str,
    label: str,
    issued_at: int,
    fallback_hubs: list[str] | None = None,
) -> dict[str, Any]:
    hubs = list(fallback_hubs or [])
    sig = controller.sign(subkey_cert_signing_bytes(identity_id, control_seq, subkey, label, issued_at, None, hubs))
    return {
        "identity_id": identity_id,
        "control_seq": control_seq,
        "subkey_pubkey": subkey,
        "device_label": label,
        "issued_at": issued_at,
        "not_after": None,
        "fallback_hubs": hubs,
        "signature": sig.hex(),
    }


def build_device_key_record(
    device: Ed25519PrivateKey, cert: Mapping[str, Any], device_id: str, dh_pubkey_hex: str, label: str, issued_at: int
) -> dict[str, Any]:
    identity_id, me = cert["identity_id"], public_hex(device)
    msg = device_key_record_signing_bytes(identity_id, device_id, me, dh_pubkey_hex, label, issued_at)
    return {
        "identity_id": identity_id,
        "device_id": device_id,
        "signer_pubkey": me,
        "dh_pubkey_hex": dh_pubkey_hex,
        "label": label,
        "issued_at": issued_at,
        "signer_cert": dict(cert),
        "signature": device.sign(msg).hex(),
    }


def build_device_retirement(
    by: Ed25519PrivateKey, identity_id: str, control_seq: int, device_id: str, retired_at: int
) -> dict[str, Any]:
    msg = device_retirement_signing_bytes(identity_id, control_seq, device_id, retired_at)
    return {
        "identity_id": identity_id,
        "control_seq": control_seq,
        "device_id": device_id,
        "retired_at": retired_at,
        "signer_pubkey": public_hex(by),
        "signature": by.sign(msg).hex(),
    }


def build_device_idle_policy(
    controller: Ed25519PrivateKey,
    identity_id: str,
    control_seq: int,
    device_id: str,
    days: int,
    sequence: int,
    issued_at: int,
) -> dict[str, Any]:
    msg = device_idle_policy_signing_bytes(identity_id, control_seq, device_id, days, sequence, issued_at)
    return {
        "identity_id": identity_id,
        "control_seq": control_seq,
        "device_id": device_id,
        "max_idle_days": days,
        "sequence": sequence,
        "issued_at": issued_at,
        "signature": controller.sign(msg).hex(),
    }


def build_home_hub_list(
    controller: Ed25519PrivateKey, identity_id: str, control_seq: int, hubs: list[str], issued_at: int, sequence: int
) -> dict[str, Any]:
    msg = home_hub_list_signing_bytes(identity_id, control_seq, hubs, issued_at, sequence)
    return {
        "identity_id": identity_id,
        "control_seq": control_seq,
        "hubs": hubs,
        "issued_at": issued_at,
        "sequence": sequence,
        "signature": controller.sign(msg).hex(),
    }


def build_revocation(
    controller: Ed25519PrivateKey, identity_id: str, control_seq: int, subkey: str, revoked_at: int
) -> dict[str, Any]:
    msg = revocation_signing_bytes(identity_id, control_seq, subkey, revoked_at)
    return {
        "identity_id": identity_id,
        "control_seq": control_seq,
        "subkey_pubkey": subkey,
        "revoked_at": revoked_at,
        "signature": controller.sign(msg).hex(),
    }
