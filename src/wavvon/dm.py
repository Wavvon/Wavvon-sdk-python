"""End-to-end encrypted DMs for a program (sdk-dm.md, multi-device-dms.md):
every linked device reads and writes every conversation. A message is sealed
once under a fresh key K (envelope v3), and K is wrapped in one slot per device
of the peer and of this program's own other devices, each through a double
ratchet between the two device keys. Direct messages are 1:1 only. Nothing
here ever falls back to plaintext: that is the separate, explicit
`send_plaintext`."""

from __future__ import annotations

import asyncio
import json
import os
import time
import uuid
from collections import OrderedDict
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any
from urllib.parse import quote

from . import _crypto as c
from ._kept import forget_sent, has_sent, keep_received, keep_sent, kept_plaintext
from .control import ControlChain
from .devices import DeviceList, LiveDevice, get_json, put_json
from .errors import (
    ControlRollbackError,
    DmError,
    DmErrorReason,
    HubError,
    IdentityConflictError,
    RecipientHasNoDevicesError,
)
from .identity import ControlledIdentity
from .wire import (
    envelope_signing_bytes,
    federated_plaintext_dm_v2_signing_bytes,
    verify_signature,
)

if TYPE_CHECKING:
    from .client import WavvonClient
    from .devices import Devices

MAX_SKIP = 1000
_PLAIN_CACHE = 2048
_SEEN_CAP = 4096
_SEND_ATTEMPTS = 4

_PER_MESSAGE = (DmError, RecipientHasNoDevicesError, IdentityConflictError, ControlRollbackError)

Envelope = dict[str, Any]


@dataclass
class DmPlaintext:
    """What a DM carries inside its ciphertext."""

    content: str = ""
    attachments: list[Any] = field(default_factory=list)
    """Descriptors as the clients write them. Omitted from the wire when empty."""

    def to_json(self) -> bytes:
        body: dict[str, Any] = {"content": self.content}
        if self.attachments:
            body["attachments"] = self.attachments
        return json.dumps(body, separators=(",", ":")).encode()


@dataclass
class Conversation:
    id: str
    conv_type: str
    """"dm": direct messages are 1:1 only."""
    members: list[str]

    @staticmethod
    def from_json(v: dict[str, Any]) -> Conversation:
        return Conversation(id=v["id"], conv_type=v.get("conv_type", ""), members=list(v.get("members") or []))


@dataclass
class DmMessage:
    """One message of a conversation as read. `error` is per message: a program
    keeps going past one it cannot read (NOT_FOR_THIS_DEVICE for one sealed
    before this device was linked). A row the hub stored in the clear has
    `encrypted` False; what to do about that is the program's call."""

    id: str
    conversation_id: str
    sender: str
    sender_name: str | None
    created_at: int
    encrypted: bool
    sender_device_id: str = ""
    """The device that sent an encrypted message."""
    delivery_failed: bool = False
    content: DmPlaintext = field(default_factory=DmPlaintext)
    """Valid when `error` is None."""
    error: Exception | None = None
    """Why it could not be read: a DmError, or RecipientHasNoDevicesError,
    IdentityConflictError or ControlRollbackError for the sender."""


@dataclass
class Sent:
    """A message the hub accepted."""

    id: str
    created_at: int
    stashed: bool = False
    """False when the message went out but this device's readable copy could
    not be stored (always False for a plaintext send)."""
    devices: int = 0
    """How many devices it was sealed to: the peer's and this program's other ones."""


def _err(reason: DmErrorReason, detail: str = "") -> DmError:
    return DmError(reason, detail)


def _h32(s: Any) -> bytes:
    try:
        b = bytes.fromhex(s)
    except (ValueError, TypeError):
        b = b""
    if len(b) != 32:
        raise _err(DmErrorReason.MALFORMED, "expected 32 bytes of hex")
    return b


def _crypto_err(e: Exception) -> DmError:
    return _err(DmErrorReason.MALFORMED, str(e))


def _random32() -> bytes:
    return os.urandom(32)


class _Session:
    """A double ratchet between two device keys, persisted as JSON in the
    desktop client's shape."""

    def __init__(self, d: dict[str, Any]) -> None:
        self.rk: str = d["rk"]
        self.cks: str | None = d.get("cks")
        self.ckr: str | None = d.get("ckr")
        self.ns: int = d.get("ns", 0)
        self.nr: int = d.get("nr", 0)
        self.pn: int = d.get("pn", 0)
        self.dhs_priv: str = d["dhs_priv"]
        self.dhs_pub: str = d["dhs_pub"]
        self.dhr: str | None = d.get("dhr")
        self.mkskipped: dict[str, str] = dict(d.get("mkskipped") or {})

    @staticmethod
    def initiator(my_static: bytes, their_static: bytes, conv: str, eph: bytes) -> _Session:
        try:
            i = c.dr_initiator_init(my_static, their_static, conv, eph)
        except ValueError as e:
            raise _crypto_err(e) from e
        return _Session({"rk": i.rk.hex(), "cks": i.cks.hex(), "dhs_priv": eph.hex(), "dhs_pub": i.eph_pub.hex()})

    @staticmethod
    def responder(my_static: bytes, their_static: bytes, conv: str, incoming_dhr: str, eph: bytes) -> _Session:
        inc = _h32(incoming_dhr)
        try:
            i = c.dr_responder_init(my_static, their_static, conv, inc, eph)
        except ValueError as e:
            raise _crypto_err(e) from e
        assert i.ckr is not None
        return _Session(
            {
                "rk": i.rk.hex(),
                "cks": i.cks.hex(),
                "ckr": i.ckr.hex(),
                "dhs_priv": eph.hex(),
                "dhs_pub": i.eph_pub.hex(),
                "dhr": incoming_dhr,
            }
        )

    def seal(self, plaintext: bytes) -> tuple[bytes, int, int]:
        """Seals, advancing the sending chain; returns ciphertext, message_index, prev_count."""
        if self.cks is None:
            raise _err(DmErrorReason.NO_SESSION)
        mk, nxt = c.dr_kdf_ck(_h32(self.cks))
        ct = c.dr_message_seal(mk, plaintext)
        index, prev = self.ns, self.pn
        self.cks = nxt.hex()
        self.ns += 1
        return ct, index, prev

    def open(self, dh_pub: str, index: int, prev: int, ct: bytes) -> bytes:
        """The receive algorithm of e2e-encryption.md "1:1 DM Encryption - v2":
        skipped-key cache, DH-ratchet step on a new remote key, chain advance.
        The caller works on a fresh copy and keeps it only on success."""

        def opened(mk: bytes) -> bytes:
            try:
                return c.dr_message_open(mk, ct)
            except c.DecryptionError as e:
                raise _err(DmErrorReason.DECRYPTION_FAILED) from e

        slot = f"{dh_pub}:{index}"
        if slot in self.mkskipped:
            return opened(_h32(self.mkskipped.pop(slot)))
        if self.dhr != dh_pub:
            if self.ckr is not None:
                self._skip(self.dhr or "", _h32(self.ckr), self.nr, prev)
            their = _h32(dh_pub)
            try:
                rk, ckr = c.dr_kdf_rk(_h32(self.rk), c.x25519(_h32(self.dhs_priv), their))
                new_priv = _random32()
                rk, cks = c.dr_kdf_rk(rk, c.x25519(new_priv, their))
                pub = c.x25519_pub(new_priv)
            except ValueError as e:
                raise _crypto_err(e) from e
            self.rk, self.cks = rk.hex(), cks.hex()
            self.pn, self.ns, self.nr = self.ns, 0, 0
            self.dhr, self.ckr = dh_pub, ckr.hex()
            self.dhs_priv, self.dhs_pub = new_priv.hex(), pub.hex()
        if self.ckr is None:
            raise _err(DmErrorReason.NO_SESSION)
        ckr = self._skip(dh_pub, _h32(self.ckr), self.nr, index)
        mk, nxt = c.dr_kdf_ck(ckr)
        plain = opened(mk)
        self.ckr = nxt.hex()
        self.nr = index + 1
        return plain

    def _skip(self, dh: str, ck: bytes, frm: int, to: int) -> bytes:
        """Caches the message keys of chain `dh` from `frm` up to (not including)
        `to`; returns the chain key at `to`."""
        if len(self.mkskipped) + max(to - frm, 0) > MAX_SKIP:
            raise _err(DmErrorReason.TOO_MANY_SKIPPED)
        for n in range(frm, to):
            mk, ck = c.dr_kdf_ck(ck)
            self.mkskipped[f"{dh}:{n}"] = mk.hex()
        return ck


def _is_direct(cv: Conversation) -> bool:
    return cv.conv_type == "dm" and len(cv.members) == 2


def verify_envelope(conv: str, env: Envelope, sender: str, chain: ControlChain | None = None) -> str:
    """Checks that `sender` (the member the hub names) signed an envelope v3:
    directly, or through a cert for that identity live under `chain` (its
    control chain, as pinned) whose subkey signed. Returns the signing key.
    The hub checked too; a program does not rely on that."""
    bad = _err(DmErrorReason.NOT_SIGNED_BY_SENDER)
    if env.get("v") != 3:
        raise _err(DmErrorReason.MALFORMED, "not an envelope v3")
    if env.get("sender_pubkey") != sender or env.get("conv_id") != conv:
        raise bad
    signer = sender
    cert = env.get("signer_cert")
    if cert is not None:
        if not isinstance(cert, dict) or chain is None or cert.get("identity_id") != sender:
            raise bad
        if not chain.cert_is_live(cert):
            raise bad
        signer = str(cert["subkey_pubkey"])
    try:
        signed = envelope_signing_bytes(env)
        sig = bytes.fromhex(str(env.get("signature_hex") or ""))
    except (KeyError, TypeError, ValueError) as e:
        raise _err(DmErrorReason.MALFORMED, "envelope fields") from e
    if not verify_signature(signer, signed, sig):
        raise bad
    return signer


def _parse_plaintext(raw: bytes) -> DmPlaintext:
    try:
        v = json.loads(raw)
        return DmPlaintext(content=str(v.get("content", "")), attachments=list(v.get("attachments") or []))
    except (ValueError, AttributeError, TypeError) as e:
        raise _err(DmErrorReason.MALFORMED, f"plaintext JSON: {e}") from e


def _session_key(conv: str, mine: str, theirs: str) -> str:
    return f"dr3/{conv}/{mine}/{theirs}"


def _prev_key(conv: str, mine: str, theirs: str) -> str:
    return f"dr3prev/{conv}/{mine}/{theirs}"


class Dms:
    """A program's DMs. Obtain it with `WavvonClient.dms()`."""

    def __init__(self, client: WavvonClient) -> None:
        self._c = client
        self.devices: Devices = client.devices()
        """The device layer these DMs seal with."""
        self._lock = asyncio.Lock()  # one ratchet is never advanced by two tasks at once
        self._plain: OrderedDict[str, DmPlaintext] = OrderedDict()
        self._seen: OrderedDict[str, None] = OrderedDict()

    def _me(self) -> str:
        ident = self._c.identity
        if isinstance(ident, ControlledIdentity):
            return ident.identity_id
        return self._c.canonical_pubkey or ident.public_key

    def _identity_of(self, sender: str, me: str) -> str:
        if sender == me:
            return self.devices.own_identity() or sender
        return sender

    @property
    def _store(self) -> Any:
        return self._c.store

    # ---- conversations ----

    async def conversation(self, conv: str) -> Conversation:
        return Conversation.from_json(await self._c.json_call("GET", f"/conversations/{quote(conv, safe='')}"))

    async def conversations(self) -> list[Conversation]:
        """Every direct conversation, paged to exhaustion where the hub pages
        (capability list.cursor.lists)."""
        paged = await self._c.has_capability("list.cursor.lists")
        out: list[Conversation] = []
        while True:
            params: dict[str, Any] = {}
            if paged:
                params["limit"] = 500
                if out:
                    params["cursor"] = out[-1].id
            page = await self._c.json_call("GET", "/conversations", params=params)
            out += [Conversation.from_json(v) for v in page]
            if not paged or len(page) < 500:
                return [cv for cv in out if _is_direct(cv)]

    async def create_conversation(self, member: str, *, hub_url: str | None = None) -> Conversation:
        """Creates a direct conversation with `member`, an identity id (the hub
        adds the caller). One with a member you already talk to is returned,
        not duplicated. For a person on another hub, `hub_url` says where they
        are reached."""
        body: dict[str, Any] = {"members": [member]}
        if hub_url:
            body["member_hubs"] = {member: hub_url}
        cv = Conversation.from_json(await self._c.json_call("POST", "/conversations", json=body))
        if hub_url:
            self.devices.remember_peer(member, hub_url)
        return cv

    def _peer_of(self, cv: Conversation, me: str) -> str:
        """The other member of a direct conversation, held to the one first seen."""
        others = {m for m in cv.members if m != me}
        if len(others) != 1:
            raise _err(DmErrorReason.NO_PEER)
        peer = others.pop()
        key = "peer/" + cv.id
        pinned = self._store.get(key)
        if pinned is None:
            self._store.put(key, peer.encode())
        elif pinned.decode() != peer:
            raise _err(DmErrorReason.PEER_CHANGED)
        return peer

    async def peer_identity_conflict(self, cv: Conversation) -> IdentityConflictError | None:
        """The IdentityConflictError that blocks the conversation because two
        transfers extend the peer's control chain, or None. A failed lookup is
        not a conflict: sending checks again and refuses then."""
        me = self._me()
        for m in cv.members:
            if m == me:
                continue
            try:
                await self.devices.list(m)
            except IdentityConflictError as e:
                return e
            except Exception:
                return None
            return None
        return None

    async def accept_identity_head(self, identity_id: str) -> None:
        """After an identity conflict, records that the user checked with the
        peer and accepts the chain its hubs serve now."""
        await self.devices.accept_identity_head(identity_id)

    def accept_device_key(self, identity_id: str, device_id: str) -> None:
        """Records that the user checked and accepts the new key of one known device."""
        self.devices.accept_device_key(identity_id, device_id)

    # ---- sending ----

    async def send_text(self, conv: str, text: str, *, id: str | None = None) -> Sent:
        return await self.send(conv, DmPlaintext(content=text), id=id)

    async def send(self, conv: str, message: DmPlaintext, *, id: str | None = None) -> Sent:
        """Seals the message once and wraps its key for every live device of the
        peer and of this program's other devices, then sends. A devices_changed
        answer refreshes the lists and seals again. Raises
        RecipientHasNoDevicesError, IdentityConflictError, NoHomeHubError or a hub error (a
        transient lookup failure included) rather than ever sending in the clear.

        `id` is the message's UUID. After a send whose answer was lost, the same
        id again stores nothing twice; without one, each call is a new message."""
        await self._c.require_capability("dms.devices")
        await self.devices.ensure_published()
        me = self._me()
        cv = await self.conversation(conv)
        if not _is_direct(cv):
            raise _err(DmErrorReason.MALFORMED, "not a direct conversation")
        peer = self._peer_of(cv, me)
        # A session of the shared-key model can never be read again.
        self._store.delete("dr/" + conv)
        plaintext = message.to_json()
        cert = self.devices.own_cert()
        own_identity = self.devices.own_identity()
        message_id = id or str(uuid.uuid4())
        fresh = False
        for _ in range(_SEND_ATTEMPTS):
            mine = await self.devices.list(own_identity, fresh=fresh)
            theirs = await self.devices.list(peer, fresh=fresh)
            async with self._lock:
                env = self._seal(cv.id, me, message_id, peer, mine, theirs, plaintext)
            env["signer_cert"] = cert
            env["signature_hex"] = self._c.identity.sign(envelope_signing_bytes(env)).hex()
            # A blocked device has no slot; naming it lets the hub accept the
            # send for the others instead of answering devices_changed.
            own_id = self.devices.own_key().device_id
            left_out = [
                t.record["device_id"]
                for t in [*theirs.devices, *mine.devices]
                if t.blocked and t.record["device_id"] != own_id
            ]
            # Kept before the hub is asked: the answer may be what gets lost.
            is_new = not has_sent(self._store, message_id)
            stashed = keep_sent(self._store, message_id, message.content, message.attachments)
            try:
                v = await self._c.json_call(
                    "POST",
                    f"/conversations/{quote(conv, safe='')}/messages",
                    json={"encrypted_envelope": env, "left_out_devices": left_out},
                )
            except HubError as e:
                if e.status != 409:
                    raise
                # `message_id_taken` on an older hub.
                if "id_taken" in e.body:
                    # The id is another message's: ours must not be read in its place.
                    if is_new:
                        forget_sent(self._store, message_id)
                    if id is not None:
                        raise
                    message_id = str(uuid.uuid4())
                    continue
                try:
                    body = json.loads(e.body)
                except ValueError:
                    raise e from None
                if isinstance(body, dict) and body.get("error") == "devices_changed":
                    # The hub still names the map `masters`; it is keyed by identity id.
                    await self.devices.ingest_from_conflict(body.get("masters") or {})
                    fresh = True
                    continue
                raise
            mid = v["id"]
            return Sent(id=mid, created_at=v.get("created_at", 0), stashed=stashed, devices=len(env["slots"]))
        raise _err(DmErrorReason.DEVICES_CHANGED)

    def _seal(
        self, conv: str, me: str, message_id: str, peer: str, mine: DeviceList, theirs: DeviceList, plaintext: bytes
    ) -> Envelope:
        """The envelope, unsigned. The caller holds the lock."""
        own = self.devices.own_key()
        secret = self.devices._secret()
        targets: list[LiveDevice] = [t for t in theirs.devices if not t.blocked]
        if not targets:
            raise RecipientHasNoDevicesError(peer)
        targets += [t for t in mine.devices if not t.blocked and t.record["device_id"] != own.device_id]
        k = os.urandom(32)
        nonce = os.urandom(12)
        body = c.dm_v3_body_seal(k, nonce, conv, message_id, plaintext)
        slots = []
        for t in targets:
            theirs_id = t.record["device_id"]
            sk = _session_key(conv, own.device_id, theirs_id)
            stored = get_json(self._store, sk)
            if stored is None:
                session = _Session.initiator(secret, _h32(t.record["dh_pubkey_hex"]), conv, _random32())
            else:
                session = _Session(stored)
            dh_pub = session.dhs_pub
            key_ct, index, prev = session.seal(k)
            # Persisted before the POST: a key is never used twice, and a failed
            # send leaves a gap the receiver skips over.
            put_json(self._store, sk, session.__dict__)
            slots.append(
                {
                    "device_id": theirs_id,
                    "dh_pubkey_hex": dh_pub,
                    "message_index": index,
                    "prev_count": prev,
                    "key_ct_hex": key_ct.hex(),
                }
            )
        return {
            "v": 3,
            "conv_id": conv,
            "message_id": message_id,
            "sender_pubkey": me,
            "sender_device_id": own.device_id,
            "body_nonce_hex": nonce.hex(),
            "body_ct_hex": body.hex(),
            "slots": slots,
        }

    async def send_plaintext(self, conv: str, content: str, *, id: str | None = None) -> Sent:
        """The explicit, signed plaintext DM. Whether to ever call it is the
        program's decision; `send` never does. A program identity signs it with
        its device subkey and sends the cert beside it. `id` is as for `send`."""
        cv = await self.conversation(conv)
        await self._c.require_capability("dms.plaintext.v2")
        ident = self._c.identity
        cert = ident.cert if isinstance(ident, ControlledIdentity) else None
        if cert is not None:
            await self._c.require_capability("dms.plaintext.signercert")
        message_id = id or str(uuid.uuid4())
        # The hub refuses a time far from its own clock, and this machine's may be off.
        created_at = int((await self._c.info(refresh=True)).get("now") or time.time())
        signing = federated_plaintext_dm_v2_signing_bytes(
            conv, cv.conv_type, content, message_id, created_at, cv.members
        )
        body: dict[str, Any] = {
            "content": content,
            "attachments": [],
            "plaintext_signature": ident.sign(signing).hex(),
            "message_id": message_id,
            "created_at": created_at,
        }
        if cert is not None:
            body["plaintext_signer_cert"] = cert
        v = await self._c.json_call("POST", f"/conversations/{quote(conv, safe='')}/messages", json=body)
        return Sent(id=v["id"], created_at=v.get("created_at", 0))

    # ---- receiving ----

    async def messages(self, conv: str, *, limit: int | None = None, cursor: str | None = None) -> list[DmMessage]:
        """A page of a conversation, each message decrypted. Transient hub
        failures raise; a message that cannot be read is that message's `error`."""
        params: dict[str, Any] = {}
        if limit:
            params["limit"] = limit
        if cursor:
            params["cursor"] = cursor
        return [await self._read_row(conv, row) for row in await self._rows(conv, params)]

    async def poll(self, conv: str) -> list[DmMessage]:
        """The messages this handle has not returned yet. The first call for a
        conversation returns its newest page, so a program that only wants what
        arrives from now on calls `skip_existing` first. The hub's `dm` event
        says a message arrived; `poll` fetches it."""
        out: list[DmMessage] = []
        for row in await self._rows(conv, {"limit": 100}):
            if row["id"] in self._seen:
                continue
            out.append(await self._read_row(conv, row))
            self._mark_seen(row["id"])
        return out

    async def skip_existing(self, conv: str) -> None:
        """Marks what is in the conversation now as delivered, without decrypting it."""
        for row in await self._rows(conv, {"limit": 100}):
            self._mark_seen(row["id"])

    async def _rows(self, conv: str, params: dict[str, Any]) -> list[dict[str, Any]]:
        rows = await self._c.json_call("GET", f"/conversations/{quote(conv, safe='')}/messages", params=params)
        return list(rows or [])

    def _mark_seen(self, mid: str) -> None:
        self._seen[mid] = None
        while len(self._seen) > _SEEN_CAP:
            self._seen.popitem(last=False)

    async def _read_row(self, conv: str, row: dict[str, Any]) -> DmMessage:
        env = row.get("encrypted_envelope")
        m = DmMessage(
            id=row["id"],
            conversation_id=row.get("conversation_id", conv),
            sender=row["sender"],
            sender_name=row.get("sender_name"),
            created_at=row.get("created_at", 0),
            encrypted=bool(row.get("is_encrypted")) or env is not None,
            sender_device_id=str(env.get("sender_device_id") or "") if isinstance(env, dict) else "",
            delivery_failed=bool(row.get("delivery_failed")),
        )
        try:
            m.content = await self._open_row(conv, row, m.encrypted)
        except _PER_MESSAGE as e:
            m.error = e
        return m

    async def _open_row(self, conv: str, row: dict[str, Any], encrypted: bool) -> DmPlaintext:
        if not encrypted:
            return DmPlaintext(content=row.get("content") or "", attachments=list(row.get("attachments") or []))
        return self._already_read(row["id"]) or await self._decrypt(conv, row)

    def _already_read(self, message_id: str) -> DmPlaintext | None:
        hit = self._plain.get(message_id)
        if hit is not None:
            return hit
        kept = kept_plaintext(self._store, message_id)
        return None if kept is None else _parse_plaintext(kept)

    def _keep_read(self, message_id: str, plain: DmPlaintext) -> None:
        self._plain[message_id] = plain
        while len(self._plain) > _PLAIN_CACHE:
            self._plain.popitem(last=False)
        keep_received(self._store, message_id, plain.content, plain.attachments)

    async def _decrypt(self, conv: str, row: dict[str, Any]) -> DmPlaintext:
        env = row.get("encrypted_envelope")
        if not isinstance(env, dict):
            raise _err(DmErrorReason.MALFORMED, "the hub sent an encrypted message without its envelope")
        if env.get("message_id") != row["id"]:
            raise _err(DmErrorReason.NOT_SIGNED_BY_SENDER)
        me = self._me()
        chain = await self._sender_chain(row["sender"], me) if env.get("signer_cert") is not None else None
        signer = verify_envelope(conv, env, row["sender"], chain)
        own = self.devices.own_key()
        if row["sender"] == me and env.get("sender_device_id") == own.device_id:
            raise _err(DmErrorReason.NOT_FOR_THIS_DEVICE)
        sender_dh = await self._sender_device(row["sender"], me, env, signer)
        slot = next((x for x in env.get("slots") or [] if x.get("device_id") == own.device_id), None)
        if slot is None:
            raise _err(DmErrorReason.NOT_FOR_THIS_DEVICE)
        try:
            nonce = bytes.fromhex(env["body_nonce_hex"])
            ct = bytes.fromhex(env["body_ct_hex"])
        except (KeyError, TypeError, ValueError) as e:
            raise _err(DmErrorReason.MALFORMED, "body is not hex") from e
        # A ratchet message key is spent by its first read, so the plaintext is
        # kept before the lock goes: a second read at the same moment finds it.
        async with self._lock:
            read = self._already_read(row["id"])
            if read is not None:
                return read
            k = self._open_slot(conv, own.device_id, str(env["sender_device_id"]), sender_dh, slot)
            try:
                raw = c.dm_v3_body_open(k, nonce, conv, str(env["message_id"]), ct)
            except c.DecryptionError as e:
                raise _err(DmErrorReason.DECRYPTION_FAILED) from e
            plain = _parse_plaintext(raw)
            self._keep_read(row["id"], plain)
            return plain

    async def _sender_chain(self, sender: str, me: str) -> ControlChain:
        """The sender's control chain as pinned (refreshed through its device
        list), to check an envelope's cert against."""
        identity_id = self._identity_of(sender, me)
        try:
            return (await self.devices.list(identity_id)).chain
        except IdentityConflictError as e:
            raise _err(DmErrorReason.IDENTITY_CONFLICT, str(e)) from e
        except (RecipientHasNoDevicesError, ControlRollbackError):
            pass
        pinned = self.devices.pinned_chain(identity_id)
        if pinned is None:
            raise _err(DmErrorReason.UNKNOWN_DEVICE)
        return pinned

    async def _sender_device(self, sender: str, me: str, env: Envelope, signer: str) -> str:
        """The sending device's DM key: a device of the sender's identity, whose
        record is signed by the key that signed the envelope, and not one whose
        key changed. One that has left the list since is read from its pin."""
        identity_id = self._identity_of(sender, me)
        device_id = env.get("sender_device_id")
        lst: DeviceList | None
        try:
            lst = await self.devices.list(identity_id)
        except IdentityConflictError as e:
            raise _err(DmErrorReason.IDENTITY_CONFLICT, str(e)) from e
        except RecipientHasNoDevicesError:
            lst = None
        cert = env.get("signer_cert")
        if isinstance(cert, dict) and cert.get("identity_id") != identity_id:
            raise _err(DmErrorReason.NOT_SIGNED_BY_SENDER, "the envelope is certified for another identity")
        gone = None
        if lst is not None:
            for live in lst.devices:
                if live.record["device_id"] != device_id:
                    continue
                if live.blocked:
                    raise _err(DmErrorReason.DEVICE_BLOCKED)
                if live.record["signer_pubkey"] != signer:
                    raise _err(DmErrorReason.NOT_SIGNED_BY_SENDER)
                return str(live.record["dh_pubkey_hex"])
            for x in lst.detached:
                if x.record["device_id"] == device_id:
                    gone = x.record
        pin = self.devices.pinned_device(identity_id, str(device_id))
        if gone is not None and (pin is None or pin.dh == gone["dh_pubkey_hex"]) and gone["signer_pubkey"] == signer:
            return str(gone["dh_pubkey_hex"])
        if pin is not None and not pin.blocked and (not pin.signer or pin.signer == signer):
            return pin.dh
        raise _err(DmErrorReason.UNKNOWN_DEVICE)

    def _open_slot(self, conv: str, mine: str, theirs: str, their_dh: str, slot: dict[str, Any]) -> bytes:
        """Opens this device's slot to K. The caller holds the lock."""
        secret = self.devices._secret()
        try:
            key_ct = bytes.fromhex(slot["key_ct_hex"])
            dh_pub = str(slot["dh_pubkey_hex"])
            index = int(slot["message_index"])
            prev = int(slot.get("prev_count") or 0)
        except (KeyError, TypeError, ValueError) as e:
            raise _err(DmErrorReason.MALFORMED, "slot fields") from e
        sk, pk = _session_key(conv, mine, theirs), _prev_key(conv, mine, theirs)
        current = get_json(self._store, sk)
        previous = get_json(self._store, pk)
        failure: Exception | None = None

        def attempt(d: dict[str, Any] | _Session) -> tuple[_Session, bytes] | None:
            nonlocal failure
            s = _Session(json.loads(json.dumps(d if isinstance(d, dict) else d.__dict__)))
            try:
                out = s.open(dh_pub, index, prev, key_ct)
                if len(out) != 32:
                    raise _err(DmErrorReason.MALFORMED, "slot key is not 32 bytes")
            except DmError as e:
                failure = failure or e
                return None
            return s, out

        if current is not None and (r := attempt(current)) is not None:
            put_json(self._store, sk, r[0].__dict__)
            return r[1]
        if previous is not None and (r := attempt(previous)) is not None:
            put_json(self._store, pk, r[0].__dict__)
            return r[1]
        # A chain that never took a DH-ratchet step is a fresh start from the two
        # device keys: the first message of this pair, or both sides starting at
        # once, where the incoming session is adopted and ours kept for what is
        # in flight.
        known = any(s is not None and s.get("dhr") == dh_pub for s in (current, previous))
        if prev == 0 and not known:
            try:
                fresh = _Session.responder(secret, _h32(their_dh), conv, dh_pub, _random32())
            except DmError as e:
                failure = failure or e
            else:
                if (r := attempt(fresh)) is not None:
                    if current is not None:
                        put_json(self._store, pk, current)
                    put_json(self._store, sk, r[0].__dict__)
                    return r[1]
        raise failure or _err(DmErrorReason.DECRYPTION_FAILED)
