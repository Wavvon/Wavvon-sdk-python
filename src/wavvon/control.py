"""The control chain (identity-control.md sections 4-6): signed,
sequence-numbered, hash-linked records that say which controller key acts for
an identity id. The id is the public half of a one-time genesis key that signs
record 0 and is then destroyed. A port of Wavvon-server
crates/identity/src/control.rs, pinned by the control_genesis,
control_transfer and control_recovery vectors. Records are dicts in the hub's
JSON shape."""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from enum import Enum, StrEnum
from typing import Any

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from .errors import ControlChainError, ControlRollbackError, IdentityConflictError
from .wire import (
    _sorted_strs,
    _str,
    _u64,
    cert_signing_bytes,
    is_pubkey_hex,
    public_hex,
    signed_record_hash,
    verify_signature_hex,
)

ControlRecord = dict[str, Any]


class ControlKind(StrEnum):
    GENESIS = "genesis"
    TRANSFER = "transfer"
    RECOVERY = "recovery"


def control_record_signing_bytes(r: Mapping[str, Any]) -> bytes:
    """The signing input of a control record (identity-control/v1). The
    evidence rides beside a recovery record and is not signed: its hash is."""
    return (
        b"wavvon/identity-control/v1\0"
        + _str(r["identity_id"])
        + _u64(r["sequence"])
        + _str(r.get("prev_hash") or "")
        + _str(r["kind"])
        + _str(r["controller_pubkey"])
        + _str(r["controller_subkey"])
        + _sorted_strs(r.get("carried_subkeys") or [])
        + _sorted_strs(r.get("carried_records") or [])
        + _u64(r["issued_at"])
        + _str(r.get("evidence_hash") or "")
    )


def control_record_hash(r: Mapping[str, Any]) -> str:
    """SHA-256(signing bytes || signature), lowercase hex: the next record's prev_hash."""
    return signed_record_hash(control_record_signing_bytes(r), r["signature"])


def _int(v: Any) -> int:
    if isinstance(v, bool) or not isinstance(v, int) or v < 0:
        raise ControlChainError("expected a non-negative integer")
    return v


def _text(v: Any) -> str:
    if not isinstance(v, str):
        raise ControlChainError("expected a string")
    return v


def _texts(v: Any) -> list[str]:
    if v is None:
        return []
    if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
        raise ControlChainError("expected a list of strings")
    return list(v)


def normalize_record(r: Any) -> ControlRecord:
    """A control record in the hub's JSON shape with every field typed: a copy,
    missing optional fields filled in, a malformed one a ControlChainError."""
    if not isinstance(r, Mapping):
        raise ControlChainError("a control record is an object")
    try:
        out: ControlRecord = {
            "identity_id": _text(r["identity_id"]),
            "sequence": _int(r["sequence"]),
            "prev_hash": _text(r.get("prev_hash") or ""),
            "kind": _text(r["kind"]),
            "controller_pubkey": _text(r["controller_pubkey"]),
            "controller_subkey": _text(r["controller_subkey"]),
            "carried_subkeys": _texts(r.get("carried_subkeys")),
            "carried_records": _texts(r.get("carried_records")),
            "issued_at": _int(r["issued_at"]),
            "evidence_hash": _text(r.get("evidence_hash") or ""),
            "signature": _text(r["signature"]),
        }
    except KeyError as e:
        raise ControlChainError(f"a control record misses {e.args[0]}") from e
    evidence = r.get("evidence")
    if evidence is not None:
        if not isinstance(evidence, Mapping):
            raise ControlChainError("evidence is an object")
        out["evidence"] = dict(evidence)
    return out


def _hash(r: Mapping[str, Any]) -> str:
    try:
        return control_record_hash(r)
    except ValueError as e:
        raise ControlChainError("signature is not hex") from e


class ForkOutcome(Enum):
    SAME = "same"
    """The same record."""
    KEEP_FIRST = "keep_first"
    KEEP_SECOND = "keep_second"
    CONFLICT = "conflict"
    """Two transfers: an identity conflict."""


def fork_winner(a: Mapping[str, Any], b: Mapping[str, Any]) -> ForkOutcome:
    """The fork rule (identity-control.md section 6): a recovery wins over a
    transfer, the lower record hash decides between two recoveries, and two
    transfers are an identity conflict. Both must extend the same head."""
    if (a["identity_id"], a["sequence"], a.get("prev_hash") or "") != (
        b["identity_id"],
        b["sequence"],
        b.get("prev_hash") or "",
    ):
        raise ControlChainError("records do not extend the same head")
    ha, hb = _hash(a), _hash(b)
    if ha == hb:
        return ForkOutcome.SAME
    if a["kind"] != ControlKind.RECOVERY and b["kind"] != ControlKind.RECOVERY:
        return ForkOutcome.CONFLICT
    if a["kind"] != b["kind"]:
        return ForkOutcome.KEEP_FIRST if a["kind"] == ControlKind.RECOVERY else ForkOutcome.KEEP_SECOND
    return ForkOutcome.KEEP_FIRST if ha < hb else ForkOutcome.KEEP_SECOND


class ControlChain:
    """A verified chain: `records[i]["sequence"] == i`. Build one with
    `verify_control_chain`; it is never changed afterwards."""

    def __init__(self, identity_id: str, records: list[ControlRecord]) -> None:
        self._id = identity_id
        self._records = records
        self._hashes = [_hash(r) for r in records]

    @property
    def identity_id(self) -> str:
        return self._id

    @property
    def records(self) -> list[ControlRecord]:
        """A copy of the chain, genesis first, in the hub's JSON shape."""
        return [dict(r) for r in self._records]

    @property
    def head(self) -> ControlRecord:
        return dict(self._records[-1])

    @property
    def sequence(self) -> int:
        """The identity's control sequence: the head's."""
        return len(self._records) - 1

    @property
    def head_hash(self) -> str:
        return self._hashes[-1]

    def hash_at(self, seq: int) -> str:
        return self._hashes[seq]

    def controller_at(self, seq: int) -> str | None:
        """The controller key of the era that began at record `seq`."""
        if isinstance(seq, bool) or not isinstance(seq, int) or not 0 <= seq < len(self._records):
            return None
        return str(self._records[seq]["controller_pubkey"])

    @property
    def head_controller(self) -> str:
        return str(self._records[-1]["controller_pubkey"])

    @property
    def master_subkey(self) -> str:
        """The master device's subkey at the head."""
        return str(self._records[-1]["controller_subkey"])

    @property
    def last_recovery(self) -> int:
        """The sequence of the last recovery record, 0 when none."""
        n = 0
        for r in self._records:
            if r["kind"] == ControlKind.RECOVERY:
                n = r["sequence"]
        return n

    def controller_signed(self, control_seq: int, signing_bytes: bytes, signature_hex: Any) -> bool:
        """A signature by the controller of era `control_seq`, with no liveness check."""
        controller = self.controller_at(control_seq)
        return controller is not None and verify_signature_hex(controller, signing_bytes, signature_hex)

    def is_live_record(self, control_seq: int, record_hash: str) -> bool:
        """The era rule for a signed record that is not a subkey: signed in the
        head's era, or carried by the head."""
        return control_seq == self.sequence or record_hash in self._records[-1]["carried_records"]

    def is_live_subkey(self, control_seq: int, subkey: str) -> bool:
        """The era rule for a device subkey."""
        return control_seq == self.sequence or subkey in self._records[-1]["carried_subkeys"]

    def anchors_policy(self, policy_hash: str) -> bool:
        """Whether the head carries this recovery policy: only then can a
        recovery that extends it use it."""
        return policy_hash in self._records[-1]["carried_records"]

    def signed_record_is_live(self, control_seq: int, signing_bytes: bytes, signature_hex: Any) -> bool:
        """A record signed by the controller of `control_seq` that is live at the head."""
        if not self.controller_signed(control_seq, signing_bytes, signature_hex):
            return False
        try:
            h = signed_record_hash(signing_bytes, signature_hex)
        except ValueError:
            return False
        return self.is_live_record(control_seq, h)

    def verify_cert(self, cert: Mapping[str, Any] | None) -> None:
        """Checks a device cert: for this identity, signed by the controller of
        its era, and live at the head. Its not_after is the caller's (it needs
        the clock). Raises ControlChainError."""
        if not isinstance(cert, Mapping) or cert.get("identity_id") != self._id:
            raise ControlChainError("cert is for another identity")
        try:
            ok = self.controller_signed(cert["control_seq"], cert_signing_bytes(cert), cert["signature"])
            live = self.is_live_subkey(cert["control_seq"], cert["subkey_pubkey"])
        except (KeyError, TypeError, ValueError, AttributeError) as e:
            raise ControlChainError("malformed cert") from e
        if not ok:
            raise ControlChainError("cert is not signed by its era's controller")
        if not live:
            raise ControlChainError("cert is from an older era and the head does not carry it")

    def cert_is_live(self, cert: Mapping[str, Any] | None) -> bool:
        """verify_cert as a bool."""
        try:
            self.verify_cert(cert)
        except ControlChainError:
            return False
        return True

    def _push(self, r: ControlRecord) -> None:
        head = self._records[-1]
        if r["identity_id"] != self._id:
            raise ControlChainError("record is for another identity")
        if r["sequence"] != head["sequence"] + 1:
            raise ControlChainError(f"record {r['sequence']} does not follow {head['sequence']}")
        if r["prev_hash"] != self._hashes[-1]:
            raise ControlChainError("prev_hash does not match the head")
        if not is_pubkey_hex(r["controller_pubkey"]) or not is_pubkey_hex(r["controller_subkey"]):
            raise ControlChainError("keys must be 64 lowercase hex characters")
        if any(x["controller_pubkey"] == r["controller_pubkey"] for x in self._records):
            raise ControlChainError("a controller key is never reused")
        sb = control_record_signing_bytes(r)
        kind = r["kind"]
        if kind == ControlKind.GENESIS:
            raise ControlChainError("genesis is only record 0")
        if kind == ControlKind.TRANSFER:
            if r["evidence_hash"] or "evidence" in r:
                raise ControlChainError("a transfer carries no evidence")
            if not verify_signature_hex(head["controller_pubkey"], sb, r["signature"]):
                raise ControlChainError("transfer is not signed by the outgoing controller")
            carried = r["carried_subkeys"]
            if r["controller_subkey"] not in carried or head["controller_subkey"] not in carried:
                raise ControlChainError("a transfer keeps the new and the old master device linked")
        elif kind == ControlKind.RECOVERY:
            if r["carried_subkeys"]:
                raise ControlChainError("a recovery carries no subkeys")
            if not verify_signature_hex(r["controller_pubkey"], sb, r["signature"]):
                raise ControlChainError("recovery is not signed by the incoming controller")
            if "evidence" not in r:
                raise ControlChainError("a recovery needs its evidence")
            from .recovery import verify_recovery_evidence

            verify_recovery_evidence(r["evidence"], r, self)
        else:
            raise ControlChainError(f"unknown record kind {kind!r}")
        self._records.append(r)
        self._hashes.append(_hash(r))


def verify_control_chain(identity_id: str, records: Iterable[Any]) -> ControlChain:
    """Verifies a whole chain: genesis against the id, each prev_hash, each
    transfer against the previous controller, each recovery against its
    evidence. Raises ControlChainError."""
    rs = [normalize_record(r) for r in records]
    if not rs:
        raise ControlChainError("an empty chain")
    g = rs[0]
    if (
        g["kind"] != ControlKind.GENESIS
        or g["sequence"] != 0
        or g["prev_hash"]
        or g["carried_subkeys"]
        or g["carried_records"]
        or g["evidence_hash"]
        or "evidence" in g
    ):
        raise ControlChainError("malformed genesis record")
    if not all(is_pubkey_hex(g[k]) for k in ("identity_id", "controller_pubkey", "controller_subkey")):
        raise ControlChainError("genesis keys must be 64 lowercase hex characters")
    if g["controller_pubkey"] == g["identity_id"]:
        raise ControlChainError("the controller key must not be the genesis key")
    if not verify_signature_hex(g["identity_id"], control_record_signing_bytes(g), g["signature"]):
        raise ControlChainError("genesis is not signed by the identity id")
    if g["identity_id"] != identity_id:
        raise ControlChainError("chain is for another identity")
    chain = ControlChain(identity_id, [g])
    for r in rs[1:]:
        chain._push(r)
    return chain


@dataclass(frozen=True)
class ControlPin:
    """What a peer remembers of an identity: the highest control sequence seen
    and the head hash there."""

    identity_id: str
    sequence: int
    head_hash: str

    @staticmethod
    def of(chain: ControlChain) -> ControlPin:
        return ControlPin(chain.identity_id, chain.sequence, chain.head_hash)

    def check(self, chain: ControlChain, hub_url: str = "") -> PinVerdict:
        """How a verified chain relates to the pin. A chain below it is a
        ControlRollbackError, unless it holds a recovery: that one may have
        replaced a longer branch, so it is a FORK."""
        if chain.identity_id != self.identity_id:
            raise ControlChainError("chain is for another identity")
        if chain.sequence < self.sequence:
            if chain.last_recovery:
                return PinVerdict.FORK
            raise ControlRollbackError(self.identity_id, self.sequence, chain.sequence, hub_url)
        if chain.hash_at(self.sequence) != self.head_hash:
            return PinVerdict.FORK
        return PinVerdict.ADVANCES if chain.sequence > self.sequence else PinVerdict.SAME


class PinVerdict(Enum):
    SAME = "same"
    ADVANCES = "advances"
    FORK = "fork"
    """The chain does not hold the pinned head at the pinned sequence; settle
    it with compare_chains against the pinned chain."""


class ChainVerdict(StrEnum):
    SAME = "same"
    ADVANCES = "advances"
    """The fetched chain extends the known one."""
    REPLACED = "replaced"
    """The fetched chain forks off and wins (it is a recovery), whatever its length."""
    LOSES = "loses"
    """The fetched chain forks off and loses; the known one stays."""


@dataclass(frozen=True)
class ChainComparison:
    verdict: ChainVerdict
    at: int = 0
    """Where the two chains fork, for REPLACED and LOSES."""


def compare_chains(known: ControlChain, fetched: ControlChain, hub_url: str = "") -> ChainComparison:
    """Compares two verified chains of one identity (identity-control.md
    section 6). A fetched chain that is a strict prefix of the known one is a
    ControlRollbackError; two transfers extending the same record are an
    IdentityConflictError."""
    if known.identity_id != fetched.identity_id:
        raise ControlChainError("chain is for another identity")
    for i in range(min(known.sequence, fetched.sequence) + 1):
        ha, hb = known.hash_at(i), fetched.hash_at(i)
        if ha == hb:
            continue
        out = fork_winner(known._records[i], fetched._records[i])
        if out is ForkOutcome.CONFLICT:
            raise IdentityConflictError(known.identity_id, ha, hb)
        if out is ForkOutcome.KEEP_SECOND:
            return ChainComparison(ChainVerdict.REPLACED, i)
        return ChainComparison(ChainVerdict.LOSES, i)
    if fetched.sequence < known.sequence:
        raise ControlRollbackError(known.identity_id, known.sequence, fetched.sequence, hub_url)
    if fetched.sequence > known.sequence:
        return ChainComparison(ChainVerdict.ADVANCES)
    return ChainComparison(ChainVerdict.SAME)


def preferred_chain(chains: Sequence[ControlChain]) -> ControlChain | None:
    """Which of several verified chains of one identity to act under: the
    longest where none forks, else what fork_winner says where two part,
    whatever their length. On a conflict the first stays."""
    best: ControlChain | None = None
    for c in chains:
        if best is None:
            best = c
            continue
        try:
            verdict = compare_chains(best, c).verdict
        except (ControlRollbackError, IdentityConflictError):
            continue
        if verdict in (ChainVerdict.ADVANCES, ChainVerdict.REPLACED):
            best = c
    return best


def build_genesis_record(
    genesis: Ed25519PrivateKey, controller_pubkey: str, controller_subkey: str, issued_at: int
) -> ControlRecord:
    r: ControlRecord = {
        "identity_id": public_hex(genesis),
        "sequence": 0,
        "prev_hash": "",
        "kind": ControlKind.GENESIS.value,
        "controller_pubkey": controller_pubkey,
        "controller_subkey": controller_subkey,
        "carried_subkeys": [],
        "carried_records": [],
        "issued_at": issued_at,
        "evidence_hash": "",
        "signature": "",
    }
    r["signature"] = genesis.sign(control_record_signing_bytes(r)).hex()
    return r
