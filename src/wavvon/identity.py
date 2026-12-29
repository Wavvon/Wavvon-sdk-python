"""Program identities (identity-control.md, identity-control-rollout.md
section 2): a stable identity id under a control chain, a controller key that
signs everything the identity says, and this device's subkey, certified by
the controller. A program is a one-device identity: it is its own master, it
links no other device and it has no recovery. The key file is the same
`wavvon.identity-keys` v1 file the TypeScript and Go SDKs read and write."""

from __future__ import annotations

import json
import os
import threading
import time
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from typing import Any

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, NoEncryption, PrivateFormat

from .control import (
    ChainVerdict,
    ControlChain,
    ControlKind,
    build_genesis_record,
    compare_chains,
    verify_control_chain,
)
from .errors import ControlChainError, NotMasterError
from .wire import build_subkey_cert, public_hex

IDENTITY_KEYS_FORMAT = "wavvon.identity-keys"
"""The key file format (the same file the TypeScript and Go SDKs read and write)."""


def _seed_of(key: Ed25519PrivateKey) -> bytes:
    return key.private_bytes(Encoding.Raw, PrivateFormat.Raw, NoEncryption())


def _key_of(seed_hex: Any, what: str) -> Ed25519PrivateKey:
    try:
        seed = bytes.fromhex(seed_hex)
    except (ValueError, TypeError):
        seed = b""
    if len(seed) != 32:
        raise ValueError(f"the key file's {what} is not 32 bytes of hex")
    return Ed25519PrivateKey.from_private_bytes(seed)


@dataclass(frozen=True)
class ChainChange:
    """What changed when a newer chain was adopted."""

    verdict: ChainVerdict
    transfer: bool = False
    """The master device changed."""
    recovery: bool = False
    """The identity was recovered: every device of the old era is unlinked."""
    became_master: bool = False
    """This device's controller candidate was taken."""
    lost_master: bool = False
    """This device handed the master role over or lost it to a recovery; its controller key is dropped."""
    unlinked: bool = False
    """This device's cert is dead at the new head."""


class ControlledIdentity:
    """An identity under a control chain, as one device holds it. Implements
    `Identity`: the device subkey signs in, and its cert and the chain ride
    along at every login, so the hub seats the identity id. Build one with
    `create_program_identity` or `load_identity`; persist `key_file()`. Its
    private keys never leave it: only signatures do."""

    def __init__(
        self,
        *,
        subkey: Ed25519PrivateKey,
        identity_id: str,
        device_label: str,
        cert: dict[str, Any],
        chain: ControlChain,
        controller: Ed25519PrivateKey | None,
        candidate: Ed25519PrivateKey | None = None,
        blob_key_hex: str = "",
        program: bool = False,
    ) -> None:
        self._key = subkey
        self._public_key = public_hex(subkey)
        self._identity_id = identity_id
        self._label = device_label
        self._cert = dict(cert)
        self._chain = chain
        self._controller = controller
        self._candidate = candidate
        # Kept for a key file a client made: a program has no synced
        # preferences, but must not drop what it loaded.
        self._blob_key_hex = blob_key_hex
        self._program = program
        self._lock = threading.Lock()

    @property
    def public_key(self) -> str:
        """The key that signs in: this device's subkey, lowercase hex."""
        return self._public_key

    def sign(self, message: bytes) -> bytes:
        return self._key.sign(message)

    @property
    def identity_id(self) -> str:
        """The stable identity id: what contacts pin and hubs seat."""
        return self._identity_id

    @property
    def cert(self) -> dict[str, Any]:
        """This device's cert."""
        return dict(self._cert)

    @property
    def chain(self) -> ControlChain:
        """The control chain as this device last saw it: its own pin."""
        with self._lock:
            return self._chain

    @property
    def control_chain(self) -> list[dict[str, Any]]:
        """The chain's records, genesis first, as sent at login and voice join."""
        return self.chain.records

    @property
    def device_label(self) -> str:
        return self._label

    @property
    def is_program(self) -> bool:
        """A program identity: one device, never linked, never recovered."""
        return self._program

    @property
    def is_master(self) -> bool:
        """Whether this device holds the head's controller key."""
        with self._lock:
            return self._controller is not None

    def login_proof(self) -> tuple[dict[str, Any], list[dict[str, Any]]]:
        """What /auth/verify needs beside the signature: the cert and the chain."""
        with self._lock:
            return dict(self._cert), self._chain.records

    def master(self, what: str) -> tuple[Ed25519PrivateKey, ControlChain]:
        """The controller key and the chain it signs at, or NotMasterError.
        Local use only: the key never leaves the process."""
        with self._lock:
            if self._controller is None:
                raise NotMasterError(what)
            return self._controller, self._chain

    def device_key(self) -> Ed25519PrivateKey:
        """The subkey, for the records this device signs. Local use only."""
        return self._key

    def key_file(self) -> dict[str, Any]:
        """The key file to persist (JSON-serialisable). It holds secrets: keep
        it as private as any private key, and never send it anywhere. Losing it
        loses the identity for good."""
        with self._lock:
            f: dict[str, Any] = {
                "format": IDENTITY_KEYS_FORMAT,
                "v": 1,
                "identity_id": self._identity_id,
                "device_label": self._label,
                "subkey_seed_hex": _seed_of(self._key).hex(),
                "cert": dict(self._cert),
                "control": self._chain.records,
            }
            if self._controller is not None:
                f["controller_seed_hex"] = _seed_of(self._controller).hex()
            if self._candidate is not None:
                f["candidate_seed_hex"] = _seed_of(self._candidate).hex()
            if self._blob_key_hex:
                f["blob_key_hex"] = self._blob_key_hex
            if self._program:
                f["program"] = True
            return f

    def key_file_json(self) -> str:
        """`key_file()` as indented JSON text."""
        return json.dumps(self.key_file(), indent=2)

    def adopt_chain(self, records: Iterable[Any], hub_url: str = "") -> ChainChange:
        """Takes a chain read from the home hubs (or announced by
        identity_control_changed). It is verified here; one below what this
        device holds is a ControlRollbackError, two transfers an
        IdentityConflictError, and a losing fork changes nothing. A controller
        key that is no longer the head's is dropped. Persist `key_file()`
        afterwards."""
        fetched = verify_control_chain(self._identity_id, records)
        with self._lock:
            cmp = compare_chains(self._chain, fetched, hub_url)
            if cmp.verdict in (ChainVerdict.SAME, ChainVerdict.LOSES):
                return ChainChange(ChainVerdict.SAME)
            start = cmp.at if cmp.verdict is ChainVerdict.REPLACED else self._chain.sequence + 1
            new = fetched.records[start:]
            transfer = any(r["kind"] == ControlKind.TRANSFER for r in new)
            recovery = any(r["kind"] == ControlKind.RECOVERY for r in new)
            self._chain = fetched
            head = fetched.head_controller
            became = lost = False
            if self._candidate is not None and public_hex(self._candidate) == head:
                self._controller, self._candidate = self._candidate, None
                became = True
            else:
                if self._controller is not None and public_hex(self._controller) != head:
                    self._controller = None
                    lost = True
                self._candidate = None
            unlinked = not fetched.cert_is_live(self._cert)
            return ChainChange(cmp.verdict, transfer, recovery, became, lost, unlinked)

    def __repr__(self) -> str:
        return f"ControlledIdentity({self._identity_id})"


def create_program_identity(device_label: str = "", issued_at: int | None = None) -> ControlledIdentity:
    """Makes a new program identity: a genesis key that signs record 0 and is
    then dropped, a controller key and this device's subkey, both random, and
    the subkey's cert in era 0. No home hub and no recovery: the program names
    its home hub with `Devices.publish_home_hubs`. Persist `key_file()`:
    losing it loses the identity for good."""
    at = int(time.time()) if issued_at is None else issued_at
    genesis = Ed25519PrivateKey.from_private_bytes(os.urandom(32))
    controller = Ed25519PrivateKey.from_private_bytes(os.urandom(32))
    subkey = Ed25519PrivateKey.from_private_bytes(os.urandom(32))
    record = build_genesis_record(genesis, public_hex(controller), public_hex(subkey), at)
    del genesis
    chain = verify_control_chain(record["identity_id"], [record])
    cert = build_subkey_cert(controller, chain.identity_id, 0, public_hex(subkey), device_label, at)
    return ControlledIdentity(
        subkey=subkey,
        identity_id=chain.identity_id,
        device_label=device_label,
        cert=cert,
        chain=chain,
        controller=controller,
        program=True,
    )


def load_identity(data: str | bytes | Mapping[str, Any]) -> ControlledIdentity:
    """Reads a key file (`key_file()`'s output, or one another SDK wrote). The
    chain is verified, the cert must name the subkey and be live at the head,
    and a controller key that is not the head's is dropped."""
    if isinstance(data, Mapping):
        f: Any = dict(data)
    else:
        try:
            f = json.loads(data)
        except ValueError as e:
            raise ValueError(f"not a key file: {e}") from e
    if not isinstance(f, dict) or f.get("format") != IDENTITY_KEYS_FORMAT or f.get("v") != 1:
        raise ValueError("not a Wavvon identity key file")
    identity_id = str(f.get("identity_id") or "")
    chain = verify_control_chain(identity_id, f.get("control") or [])
    subkey = _key_of(f.get("subkey_seed_hex"), "subkey seed")
    cert = f.get("cert")
    if not isinstance(cert, dict) or cert.get("subkey_pubkey") != public_hex(subkey) or not chain.cert_is_live(cert):
        raise ControlChainError("the cert does not link this device's subkey under the chain's head")
    controller = None
    if f.get("controller_seed_hex"):
        controller = _key_of(f["controller_seed_hex"], "controller seed")
        if public_hex(controller) != chain.head_controller:
            controller = None
    candidate = _key_of(f["candidate_seed_hex"], "candidate seed") if f.get("candidate_seed_hex") else None
    return ControlledIdentity(
        subkey=subkey,
        identity_id=identity_id,
        device_label=str(f.get("device_label") or ""),
        cert=cert,
        chain=chain,
        controller=controller,
        candidate=candidate,
        blob_key_hex=str(f.get("blob_key_hex") or ""),
        program=bool(f.get("program")),
    )
