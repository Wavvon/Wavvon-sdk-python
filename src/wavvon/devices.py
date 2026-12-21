"""Multi-device DM keys (multi-device-dms.md, identity-control.md sections 6
and 8): this install's own random X25519 device key, its publication on every
home hub, use reports, idle limits, and everyone's device lists, verified here
against the identity's control chain so a hub can hide a device but never add
one. Every chain is pinned (id, sequence, head) and never allowed to go back.
The notices those checks raise live here too; `Dms` and voice seal to what
this hands them."""

from __future__ import annotations

import asyncio
import builtins
import contextlib
import json
import os
import time
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from typing import TYPE_CHECKING, Any
from urllib.parse import quote

from . import _crypto as c
from .control import ChainVerdict, ControlChain, ControlKind, compare_chains, verify_control_chain
from .errors import (
    ControlRollbackError,
    DeviceDetachedError,
    HubError,
    HubUnavailableError,
    IdentityConflictError,
    NoHomeHubError,
    NoIdentityControlError,
    RecipientHasNoDevicesError,
    WavvonError,
)
from .identity import ControlledIdentity
from .wire import (
    build_device_idle_policy,
    build_device_key_record,
    build_device_retirement,
    build_home_hub_list,
    build_revocation,
    verify_device_idle_policy,
    verify_device_key_record,
    verify_device_retirement,
    verify_home_hub_list,
)

if TYPE_CHECKING:
    from .client import WavvonClient

IDLE_DAY_CHOICES = (7, 30, 90, 180, 365, 0)
"""The idle limits a master picks from, in days; 0 is never."""
DEFAULT_IDLE_DAYS = 90
"""The idle limit the master signs for a linked device that has none."""

_CACHE_FOR = 600.0
_SEEN_EVERY = 86400.0
_WARN_BEFORE = 7 * 86400

Record = dict[str, Any]


def _now() -> int:
    return int(time.time())


def _p(*parts: str) -> str:
    """Joins a path, escaping every odd-index part."""
    return "".join(quote(x, safe="") if i % 2 else x for i, x in enumerate(parts))


def _trim(url: str) -> str:
    return url.rstrip("/")


def _conflict(e: BaseException, what: str) -> bool:
    return isinstance(e, HubError) and e.status == 409 and what in e.body


@dataclass
class OwnDeviceKey:
    """This install's device id and DM public key."""

    device_id: str
    dh_pubkey_hex: str
    label: str


@dataclass
class LiveDevice:
    """A device that can be sealed to."""

    record: Record
    idle_policy: Record | None = None
    last_seen_at: int | None = None
    """Shown only to the identity's own devices."""
    blocked: bool = False
    """Its key differs from the one pinned: left out until `accept_device_key`."""
    is_master: bool = False
    """This device's subkey is the head's master subkey."""


@dataclass
class DetachedDevice:
    """A device its home hubs unlinked for going unused."""

    record: Record
    idle_policy: Record | None
    detached_at: int


@dataclass
class DeviceList:
    """An identity's devices as every reachable home hub reported them, each
    checked against the control chain."""

    identity_id: str
    chain: ControlChain
    """The chain the list was checked against: the pinned one, or a newer one adopted now."""
    devices: list[LiveDevice] = field(default_factory=list)
    detached: list[DetachedDevice] = field(default_factory=list)
    retired: list[str] = field(default_factory=list)
    """The ids of retired devices."""
    behind_hubs: list[str] = field(default_factory=list)
    """Hubs that served a chain below the one kept: behind, or hiding newer records."""

    def copy(self) -> DeviceList:
        return DeviceList(
            self.identity_id,
            self.chain,
            list(self.devices),
            list(self.detached),
            list(self.retired),
            list(self.behind_hubs),
        )


class RemovedReason(StrEnum):
    RETIRED = "retired"
    DETACHED = "detached"
    GONE = "gone"


@dataclass(frozen=True)
class DeviceAdded:
    """A device appeared under an identity already pinned. A notice, not a block."""

    identity_id: str
    own: bool
    record: Record


@dataclass(frozen=True)
class DeviceRemoved:
    """A device stopped being live (retired, detached for being unused,
    unlinked by a recovery, or gone from every list)."""

    identity_id: str
    own: bool
    device_id: str
    label: str
    reason: RemovedReason
    idle_days: int | None = None


@dataclass(frozen=True)
class DeviceKeyChanged:
    """A known device id now carries another key. Only that device is left out
    until `accept_device_key`."""

    identity_id: str
    own: bool
    device_id: str
    label: str
    pinned: str
    fetched: str


@dataclass(frozen=True)
class IdentityChanged:
    """An identity's control chain moved past the pin. A transfer changed its
    master device (for a contact: show nothing); a recovery, vouched by
    `vouched_by`, unlinked its old devices (a contact shows a notice in the
    conversation). `own`: persist `ControlledIdentity.key_file()` now."""

    identity_id: str
    own: bool
    kind: ControlKind
    sequence: int
    vouched_by: str = ""
    """The key of the hub that vouched for a recovery."""


@dataclass(frozen=True)
class IdentityConflict:
    """Two transfers extend the same head of an identity. The conversation is
    blocked until `accept_identity_head`."""

    identity_id: str
    pinned_head: str
    fetched_head: str


@dataclass(frozen=True)
class ControlBehind:
    """A hub served a control chain below the pin, or on a losing fork. Show it
    as behind or hiding newer records."""

    identity_id: str
    hub_url: str
    pinned_sequence: int
    served_sequence: int


@dataclass(frozen=True)
class DeviceDetached:
    """This device was unlinked; its DM key is deleted."""

    device_id: str
    must_relink: bool = False
    idle_days: int | None = None


@dataclass(frozen=True)
class DeviceIdleWarning:
    """One of the identity's own devices will be detached at `detaches_at`
    (unix seconds) unless it is used."""

    device_id: str
    label: str
    detaches_at: int


@dataclass(frozen=True)
class DeviceRevoked:
    """The master revoked the subkey of a detached device."""

    device_id: str
    label: str
    subkey_pubkey: str


@dataclass(frozen=True)
class IdleLimitSet:
    """The master signed the idle limit of a linked device that had none."""

    device_id: str
    days: int


@dataclass(frozen=True)
class DevicesChanged:
    """A list changed (dm_devices_changed, or a send the hub refused)."""

    identity_id: str


DeviceEvent = (
    DeviceAdded
    | DeviceRemoved
    | DeviceKeyChanged
    | IdentityChanged
    | IdentityConflict
    | ControlBehind
    | DeviceDetached
    | DeviceIdleWarning
    | DeviceRevoked
    | IdleLimitSet
    | DevicesChanged
)


@dataclass
class HubFanOut:
    """What a write to several hubs did on each."""

    accepted: list[str] = field(default_factory=list)
    failed: dict[str, Exception] = field(default_factory=dict)


@dataclass
class PinnedDevice:
    """What this program remembers of a device it has seen."""

    dh: str
    label: str
    signer: str = ""
    """The subkey that signed its record."""
    gone: bool = False
    blocked: str = ""
    """The key it now presents, when that differs from `dh`."""

    def to_json(self) -> dict[str, Any]:
        out: dict[str, Any] = {"dh": self.dh, "label": self.label}
        if self.signer:
            out["signer"] = self.signer
        if self.gone:
            out["gone"] = True
        if self.blocked:
            out["blocked"] = self.blocked
        return out

    @staticmethod
    def from_json(v: Mapping[str, Any]) -> PinnedDevice:
        return PinnedDevice(
            dh=str(v.get("dh", "")),
            label=str(v.get("label", "")),
            signer=str(v.get("signer", "")),
            gone=bool(v.get("gone", False)),
            blocked=str(v.get("blocked", "")),
        )


def get_json(store: Any, key: str) -> Any:
    raw = store.get(key)
    if raw is None:
        return None
    try:
        return json.loads(raw)
    except ValueError as e:
        raise WavvonError(f"state {key} is not valid: {e}") from e


def put_json(store: Any, key: str, v: Any) -> None:
    store.put(key, json.dumps(v, separators=(",", ":")).encode())


def _tolerate_hub(e: BaseException) -> bool:
    """A hub's refusal or absence that housekeeping retries on the next list."""
    return isinstance(e, (HubError, HubUnavailableError, NoHomeHubError))


def _record_of(x: Any) -> Record | None:
    r = x.get("record") if isinstance(x, dict) else None
    return r if isinstance(r, dict) else None


class Devices:
    """A program's device layer. Obtain it with `WavvonClient.devices()`."""

    def __init__(self, client: WavvonClient) -> None:
        self._c = client
        self._handlers: list[Callable[[DeviceEvent], None]] = []
        self._cache: dict[str, tuple[float, DeviceList]] = {}
        self._identity_of_key: dict[str, str] = {}
        self._warned: set[str] = set()
        self._seen_task: asyncio.Task[None] | None = None
        self._pub_lock = asyncio.Lock()
        self._published: Record | None = None

    # ---- events ----

    def on_event(self, fn: Callable[[DeviceEvent], None]) -> Callable[[], None]:
        """Registers `fn` for device notices; it runs synchronously and must not
        block. Returns the function that unsubscribes it."""
        self._handlers.append(fn)
        return lambda: self._handlers.remove(fn) if fn in self._handlers else None

    def _emit(self, e: DeviceEvent) -> None:
        for fn in list(self._handlers):
            fn(e)

    # ---- own identity ----

    @property
    def _store(self) -> Any:
        return self._c.store

    def _own_hub(self) -> str:
        return _trim(self._c.hub_url)

    def _ident(self) -> ControlledIdentity:
        ident = self._c.identity
        if not isinstance(ident, ControlledIdentity):
            raise NoIdentityControlError()
        return ident

    def own_identity(self) -> str:
        """The identity id this program belongs to, "" for a bare key."""
        ident = self._c.identity
        return ident.identity_id if isinstance(ident, ControlledIdentity) else ""

    def own_cert(self) -> Record:
        """This device's cert, as presented at login."""
        return self._ident().cert

    def own_chain(self) -> ControlChain:
        """The own control chain as this device holds it (its pin)."""
        return self._ident().chain

    @property
    def is_master(self) -> bool:
        """Whether this device holds the head's controller key."""
        ident = self._c.identity
        return isinstance(ident, ControlledIdentity) and ident.is_master

    async def _designation(self, hub: str, identity_id: str, chain: ControlChain, quick: bool) -> Record | None:
        """The home hub list `hub` holds for `identity_id`, checked against
        `chain`, or None when it holds none. A list not live under the chain
        is an error: the hub is not trusted with it."""
        try:
            lst = await self._c.hub_call(hub, "GET", _p("/identity/", identity_id, "/designation"), quick=quick)
        except HubError as e:
            if e.status == 404:
                return None
            raise
        if not isinstance(lst, dict) or lst.get("identity_id") != identity_id or not verify_home_hub_list(lst, chain):
            raise HubError(200, "the home hub list is not live under the identity's control chain")
        return lst

    async def home_hubs(self) -> builtins.list[str]:
        """The home hubs the program named, read from its hub and checked
        against its chain. Nothing is chosen here: with none named this raises
        NoHomeHubError, and the program calls `publish_home_hubs`."""
        chain = self.own_chain()
        try:
            lst = await self._designation(self._own_hub(), chain.identity_id, chain, False)
        except WavvonError:
            cached = get_json(self._store, "home/own")
            if cached:
                return [str(h) for h in cached]
            raise
        if lst is None or not lst.get("hubs"):
            raise NoHomeHubError()
        out = [_trim(str(h)) for h in lst["hubs"]]
        put_json(self._store, "home/own", out)
        return out

    async def publish_home_hubs(self, hubs: Iterable[str]) -> tuple[Record, HubFanOut]:
        """Names the identity's home hubs, in order of preference: the master
        signs the list and writes it to every hub in it, after the control
        chain each hub needs to check it. Each hub must have met the identity
        (the program signed in there once). This is the program's own
        decision, taken with the hub its operator configured: the SDK never
        names a home hub by itself. Raises only when no hub took the list."""
        urls: builtins.list[str] = []
        for h in hubs:
            t = _trim(h)
            if t and t not in urls:
                urls.append(t)
        if not urls:
            raise ValueError("name at least one home hub")
        ctrl, chain = self._ident().master("choose the home hubs")
        # A hub takes a chain only for an identity it has met: sign in here first.
        await self._c.login()
        current = 0
        for hub in [self._own_hub(), *urls]:
            with contextlib.suppress(WavvonError):
                lst = await self._designation(hub, chain.identity_id, chain, True)
                if lst is not None:
                    current = max(current, int(lst["sequence"]))
        lst = build_home_hub_list(ctrl, chain.identity_id, chain.sequence, urls, _now(), current + 1)
        records = chain.records
        out = HubFanOut()
        for hub in urls:
            try:
                await self._c.hub_call(hub, "POST", _p("/identity/", chain.identity_id, "/control"), json=records)
                await self._c.hub_call(hub, "POST", _p("/identity/", chain.identity_id, "/designation"), json=lst)
            except WavvonError as e:
                out.failed[hub] = e
                continue
            out.accepted.append(hub)
        if not out.accepted:
            raise WavvonError(f"no hub took the home hub list: {out.failed[urls[0]]}") from out.failed[urls[0]]
        put_json(self._store, "home/own", urls)
        self._published = None
        return lst, out

    def _with_own_hub(self, hubs: builtins.list[str]) -> builtins.list[str]:
        own = self._own_hub()
        return [own, *[h for h in hubs if h != own]]

    def _stored_key(self) -> dict[str, Any]:
        era = self.own_chain().last_recovery
        k = get_json(self._store, "device/self")
        # A recovery gives every device a new id.
        if k is not None and int(k.get("recovery_seq", 0)) == era:
            return dict(k)
        k = {
            "device_id": os.urandom(16).hex(),
            "secret_hex": os.urandom(32).hex(),
            "label": self._c.device_label or self._ident().device_label,
            "issued_at": _now(),
            "recovery_seq": era,
        }
        put_json(self._store, "device/self", k)
        return k

    def own_key(self) -> OwnDeviceKey:
        """This install's device id and DM public key, made on first use (and
        again after a recovery)."""
        k = self._stored_key()
        return OwnDeviceKey(k["device_id"], c.x25519_pub(bytes.fromhex(k["secret_hex"])).hex(), k["label"])

    def _secret(self) -> bytes:
        s = bytes.fromhex(self._stored_key()["secret_hex"])
        if len(s) != 32:
            raise WavvonError("the stored device key is not 32 bytes")
        return s

    def own_record(self) -> Record:
        """This device's signed record."""
        k = self._stored_key()
        ident = self._ident()
        dh = c.x25519_pub(bytes.fromhex(k["secret_hex"])).hex()
        return build_device_key_record(ident.device_key(), ident.cert, k["device_id"], dh, k["label"], k["issued_at"])

    def voice_key_wrap(
        self, recipient_device_pub: bytes, channel_id: str, sender_key: bytes, salt: bytes, key_id: int
    ) -> tuple[bytes, bytes]:
        """Wraps a voice sender key from this device to a device's DM public key
        (voice-key/v2). Returns (ciphertext, nonce)."""
        nonce = os.urandom(12)
        ct = c.voice_key_wrap(self._secret(), recipient_device_pub, channel_id, sender_key, salt, key_id, nonce)
        return ct, nonce

    def voice_key_unwrap(
        self, sender_device_pub: bytes, channel_id: str, ciphertext: bytes, nonce: bytes
    ) -> tuple[bytes, bytes, int]:
        """The inverse of `voice_key_wrap`: (key, salt, key_id)."""
        return c.voice_key_unwrap(self._secret(), sender_device_pub, channel_id, ciphertext, nonce)

    # ---- publication and use ----

    async def ensure_published(self) -> Record:
        """Makes sure the device can seal and be sealed to: its record on every
        home hub and a use report. Done once; `start` forces it again. Raises
        NoHomeHubError while the identity has none, DeviceDetachedError when
        the hubs say this device was unlinked."""
        return await self._publish(False)

    async def voice_record(self) -> Record:
        """The record a voice join carries. Voice needs no home hub: the record
        travels inline in `voice_join`, and the hub and every peer check it
        against the chain sent with it. With a home hub it is also published,
        as for DMs; without one it is only checked against the own chain."""
        try:
            return await self.ensure_published()
        except NoHomeHubError:
            pass
        if not self.own_chain().cert_is_live(self.own_cert()):
            raise await self._detached(None, None)
        return self.own_record()

    async def _publish(self, refresh: bool) -> Record:
        async with self._pub_lock:
            if not refresh and self._published is not None:
                return self._published
            await self._c.require_capability("identity.control")
            await self._c.require_capability("dms.devices")
            chain, cert = self.own_chain(), self.own_cert()
            if not chain.cert_is_live(cert):
                raise await self._detached(None, None)
            homes = await self.home_hubs()
            record = self.own_record()
            own = self._own_hub()
            path = _p("/identity/", record["identity_id"], "/device-keys")
            for hub in self._with_own_hub(homes):
                try:
                    await self._c.hub_call(hub, "PUT", path, json={"record": record})
                except HubError as e:
                    if _conflict(e, "device_detached") or _conflict(e, "device_retired"):
                        self._published = None
                        raise await self._detached(record, None) from e
                    if hub == own:
                        raise
                except HubUnavailableError:
                    if hub == own:
                        raise
            try:
                await self._report_seen(record)
            except BaseException:
                self._published = None
                raise
            self._published = record
            return record

    async def seen(self) -> None:
        """Reports that this device is in use (on connect and every 24 hours;
        see `start`)."""
        record = await self.ensure_published()
        try:
            await self._report_seen(record)
        except DeviceDetachedError:
            self._published = None
            raise

    async def _report_seen(self, record: Record) -> None:
        path = _p("/identity/", record["identity_id"], "/device-keys/", record["device_id"], "/seen")
        try:
            await self._c.json_call("POST", path)
        except HubError as e:
            if _conflict(e, "device_detached"):
                raise await self._detached(record, None) from e
            raise

    async def start(self) -> Record:
        """Publishes and reports use now, then every 24 hours in a task of its
        own until `stop`."""
        record = await self._publish(True)
        if self._seen_task is None or self._seen_task.done():
            self._seen_task = asyncio.get_running_loop().create_task(self._seen_loop())
        return record

    async def _seen_loop(self) -> None:
        while True:
            await asyncio.sleep(_SEEN_EVERY)
            try:
                await self.seen()
            except DeviceDetachedError:
                return
            except WavvonError:
                continue

    def stop(self) -> None:
        """Ends the 24-hour use reports `start` began."""
        if self._seen_task is not None:
            self._seen_task.cancel()
            self._seen_task = None

    async def handle_event(self, ev: Mapping[str, Any]) -> None:
        """Follows dm_devices_changed and identity_control_changed: the list is
        fetched again, with its chain, and its notices emitted. Other events
        are ignored."""
        t = ev.get("type")
        if t == "dm_devices_changed":
            # The hub keeps the old field name; it is the identity id.
            identity_id = str(ev.get("master") or "")
            self.invalidate(identity_id)
            self._emit(DevicesChanged(identity_id))
            with contextlib.suppress(WavvonError):
                await self.list(identity_id)
        elif t == "identity_control_changed":
            identity_id = str(ev.get("identity_id") or "")
            self.invalidate(identity_id)
            with contextlib.suppress(WavvonError):
                await self.list(identity_id, fresh=True)

    def invalidate(self, identity_id: str) -> None:
        """Forgets the cached list of `identity_id`, so the next use fetches it."""
        self._cache.pop(identity_id, None)

    async def _detached(self, record: Record | None, idle_days: int | None) -> DeviceDetachedError:
        """This device was unlinked: it gives itself up with its own signature
        (when its record still verifies), deletes its DM key and says so.
        Returns the error to raise."""
        k = get_json(self._store, "device/self")
        device_id = str(k["device_id"]) if k else ""
        if record is not None:
            device_id = str(record["device_id"])
            ident = self._ident()
            chain = ident.chain
            ret = build_device_retirement(ident.device_key(), record["identity_id"], chain.sequence, device_id, _now())
            try:
                homes = await self.home_hubs()
            except WavvonError:
                homes = []
            path = _p("/identity/", ret["identity_id"], "/device-keys/", device_id, "/retire")
            for hub in self._with_own_hub(homes):
                with contextlib.suppress(WavvonError):
                    await self._c.hub_call(hub, "POST", path, json=ret, quick=True)
        self._store.delete("device/self")
        must_relink = not self.is_master
        self._emit(DeviceDetached(device_id, must_relink, idle_days))
        return DeviceDetachedError(device_id, idle_days, must_relink)

    # ---- the master's settings of the identity's devices ----

    async def _to_home_hubs(self, method: str, path: str, body: Any) -> None:
        """Writes to every home hub; the program's own hub must take it."""
        own = self._own_hub()
        for hub in self._with_own_hub(await self.home_hubs()):
            try:
                await self._c.hub_call(hub, method, path, json=body)
            except WavvonError:
                if hub == own:
                    raise

    async def set_idle_days(self, device_id: str, days: int) -> Record:
        """Sets how long a linked device may go unused before its home hubs
        detach it (0 = never; see IDLE_DAY_CHOICES). Master only; the master
        device itself is never detached for being idle."""
        ctrl, chain = self._ident().master("set a device's idle limit")
        lst = await self.list(chain.identity_id, fresh=True)
        current = 0
        for d in lst.devices:
            if d.record["device_id"] != device_id:
                continue
            if d.is_master:
                raise WavvonError("the master device is never detached for being idle")
            if d.idle_policy:
                current = int(d.idle_policy["sequence"])
        policy = build_device_idle_policy(ctrl, chain.identity_id, chain.sequence, device_id, days, current + 1, _now())
        path = _p("/identity/", chain.identity_id, "/device-keys/", device_id, "/idle-policy")
        await self._to_home_hubs("PUT", path, policy)
        self.invalidate(chain.identity_id)
        return policy

    async def idle_days(self, device_id: str | None = None) -> int:
        """The idle limit of a device in days (0 = never: a device without a
        policy is never detached). None is this device."""
        target = device_id or self.own_key().device_id
        lst = await self.list(self.own_identity())
        for d in lst.devices:
            if d.record["device_id"] == target and d.idle_policy:
                return int(d.idle_policy["max_idle_days"])
        return 0

    async def retire(self, device_id: str | None = None) -> Record:
        """Retires a device's DM key for good. None is this device ("Remove
        this device": any device may give itself up, and its DM key is then
        deleted); another device's needs the master."""
        own = self.own_key()
        ident = self._ident()
        chain = ident.chain
        target = device_id or own.device_id
        is_own = target == own.device_id
        by = ident.device_key() if is_own else ident.master("retire another device")[0]
        ret = build_device_retirement(by, chain.identity_id, chain.sequence, target, _now())
        await self._to_home_hubs("POST", _p("/identity/", chain.identity_id, "/device-keys/", target, "/retire"), ret)
        if is_own:
            self._store.delete("device/self")
            self._published = None
        self.invalidate(chain.identity_id)
        return ret

    async def _revoke_subkey(self, subkey: str) -> None:
        ctrl, chain = self._ident().master("unlink a device")
        entry = build_revocation(ctrl, chain.identity_id, chain.sequence, subkey, _now())
        await self._to_home_hubs("POST", _p("/identity/", chain.identity_id, "/revocations"), entry)

    # ---- chains ----

    def pinned_chain(self, identity_id: str) -> ControlChain | None:
        """The pinned chain of an identity, None for one never seen."""
        if identity_id and identity_id == self.own_identity():
            return self.own_chain()
        records = get_json(self._store, "control/" + identity_id)
        if records is None:
            return None
        return verify_control_chain(identity_id, records)

    def _conflict_of(self, identity_id: str) -> IdentityConflictError | None:
        v = get_json(self._store, "conflict/" + identity_id)
        if v is None:
            return None
        return IdentityConflictError(identity_id, str(v.get("pinned", "")), str(v.get("fetched", "")))

    def check_chain(self, identity_id: str, records: Any, served_by: str = "") -> ControlChain:
        """Checks a chain served for `identity_id` (by `served_by`, "" for the
        program's hub) against the pin and adopts it when it advances or wins
        a fork. Returns the chain to trust and emits IdentityChanged,
        ControlBehind and IdentityConflict. With no records it is the pinned
        chain, or RecipientHasNoDevicesError for an identity never seen."""
        served_by = served_by or self._own_hub()
        pinned = self.pinned_chain(identity_id)
        if not records:
            if pinned is not None:
                return pinned
            raise RecipientHasNoDevicesError(identity_id)
        fetched = verify_control_chain(identity_id, records)
        if pinned is None:
            put_json(self._store, "control/" + identity_id, fetched.records)
            return fetched
        own = identity_id == self.own_identity()
        try:
            cmp = compare_chains(pinned, fetched, served_by)
        except ControlRollbackError:
            self._emit(ControlBehind(identity_id, served_by, pinned.sequence, fetched.sequence))
            return pinned
        except IdentityConflictError as e:
            put_json(self._store, "conflict/" + identity_id, {"pinned": e.pinned_head, "fetched": e.fetched_head})
            self._emit(IdentityConflict(identity_id, e.pinned_head, e.fetched_head))
            raise
        if cmp.verdict is ChainVerdict.SAME:
            return pinned
        if cmp.verdict is ChainVerdict.LOSES:
            self._emit(ControlBehind(identity_id, served_by, pinned.sequence, fetched.sequence))
            return pinned
        start = cmp.at if cmp.verdict is ChainVerdict.REPLACED else pinned.sequence + 1
        if own:
            self._ident().adopt_chain(fetched.records, served_by)
            self._published = None
        else:
            put_json(self._store, "control/" + identity_id, fetched.records)
        for r in fetched.records[start:]:
            if r["kind"] in (ControlKind.TRANSFER, ControlKind.RECOVERY):
                vouched = ""
                if r["kind"] == ControlKind.RECOVERY and isinstance(r.get("evidence"), dict):
                    vouched = str(r["evidence"].get("vouch", {}).get("hub_pubkey", ""))
                self._emit(IdentityChanged(identity_id, own, ControlKind(r["kind"]), int(r["sequence"]), vouched))
        return fetched

    # ---- lists ----

    async def list(self, pubkey: str, *, hub: str | None = None, fresh: bool = False) -> DeviceList:
        """The verified device list of `pubkey`, an identity id (the roster key
        of anyone who signed in with a cert). The chain served with it is
        verified and compared with the pin: a chain below it is ignored
        (ControlBehind), two transfers are an IdentityConflictError until
        `accept_identity_head`. Every record's cert is checked against the
        chain, so a hub can hide a device but never add one; retirements and
        detachments are the union of every home hub that answers. `hub` is
        where an identity on another hub lives (default: what `remember_peer`
        stored); `fresh` skips the ten-minute cache. Raises
        RecipientHasNoDevicesError when no hub knows a device for it."""
        known = self._identity_of_key.get(pubkey, pubkey)
        conflict = self._conflict_of(known)
        if conflict is not None:
            raise conflict
        hit = self._cache.get(known)
        if hit is not None and not fresh and time.monotonic() - hit[0] < _CACHE_FOR:
            return hit[1].copy()
        if hub is None:
            raw = self._store.get("hub/" + pubkey)
            hub = raw.decode() if raw is not None else None
        params = {"hub": hub} if hub else None
        try:
            wire = await self._c.json_call("GET", _p("/identity/", pubkey, "/device-keys"), params=params)
        except HubError as e:
            if e.status == 404:
                raise RecipientHasNoDevicesError(pubkey) from e
            raise
        return await self._ingest(pubkey, wire if isinstance(wire, dict) else {}, hub or "")

    async def ingest_from_conflict(self, lists: Mapping[str, Any]) -> None:
        """Takes the lists a hub sent with a 409 devices_changed, keyed by
        identity id (the hub still names the map `masters`)."""
        for identity_id, wire in lists.items():
            self.invalidate(identity_id)
            self._emit(DevicesChanged(identity_id))
            await self._ingest(identity_id, wire if isinstance(wire, dict) else {}, "")

    async def _ingest(self, pubkey: str, primary: Mapping[str, Any], hint: str) -> DeviceList:
        control = primary.get("control") or []
        identity_id = ""
        if control and isinstance(control[0], dict):
            identity_id = str(control[0].get("identity_id") or "")
        if not identity_id:
            for x in [*(primary.get("devices") or []), *(primary.get("detached") or [])]:
                r = _record_of(x)
                if r is not None and r.get("identity_id"):
                    identity_id = str(r["identity_id"])
                    break
        if not identity_id:
            identity_id = self._identity_of_key.get(pubkey, pubkey)
        if pubkey != identity_id:
            self._identity_of_key[pubkey] = identity_id
        chain = self.check_chain(identity_id, control, hint)
        sources: builtins.list[tuple[Mapping[str, Any], str]] = [(primary, hint)]
        for h in await self._other_home_hubs(identity_id, chain, hint):
            try:
                lst = await self._c.hub_call(h, "GET", _p("/identity/", identity_id, "/device-keys"), quick=True)
            except WavvonError:
                continue
            if not isinstance(lst, dict):
                continue
            try:
                chain = self.check_chain(identity_id, lst.get("control") or [], h)
            except IdentityConflictError:
                raise
            except WavvonError:
                continue
            sources.append((lst, h))

        out = DeviceList(identity_id, chain)
        for src, h in sources:
            n = len(src.get("control") or [])
            if n and n - 1 < chain.sequence:
                out.behind_hubs.append(h or self._own_hub())
        now = _now()
        records: dict[str, Record] = {}
        live: dict[str, LiveDevice] = {}
        detached: dict[str, DetachedDevice] = {}
        for src, _ in sources:
            for dev in src.get("devices") or []:
                r = _record_of(dev)
                if r is None or r.get("identity_id") != identity_id or not verify_device_key_record(r, chain, now):
                    continue
                policy = dev.get("idle_policy")
                if (
                    not isinstance(policy, dict)
                    or policy.get("device_id") != r["device_id"]
                    or not verify_device_idle_policy(policy, chain)
                ):
                    policy = None
                seen = dev.get("last_seen_at")
                records[r["device_id"]] = r
                prev = live.get(r["device_id"])
                if prev is None:
                    live[r["device_id"]] = LiveDevice(
                        r,
                        policy,
                        seen if isinstance(seen, int) else None,
                        is_master=r["signer_pubkey"] == chain.master_subkey,
                    )
                    continue
                if policy is not None and (
                    prev.idle_policy is None or policy["sequence"] > prev.idle_policy["sequence"]
                ):
                    prev.idle_policy = policy
                if isinstance(seen, int):
                    prev.last_seen_at = max(seen, prev.last_seen_at or 0)
            for dev in src.get("detached") or []:
                r = _record_of(dev)
                if r is None or r.get("identity_id") != identity_id or not verify_device_key_record(r, chain):
                    continue
                records[r["device_id"]] = r
                if r["device_id"] not in detached:
                    policy = dev.get("idle_policy")
                    detached[r["device_id"]] = DetachedDevice(
                        r, policy if isinstance(policy, dict) else None, int(dev.get("detached_at") or 0)
                    )
        for src, _ in sources:
            for ret in src.get("retirements") or []:
                if not isinstance(ret, dict) or ret.get("identity_id") != identity_id:
                    continue
                did = ret.get("device_id")
                if did in out.retired:
                    continue
                if verify_device_retirement(ret, chain, records.get(str(did))):
                    out.retired.append(str(did))
        out.devices = [d for i, d in live.items() if i not in out.retired and i not in detached]
        out.detached = [d for i, d in detached.items() if i not in out.retired]

        self._pin_devices(out)
        self._cache[identity_id] = (time.monotonic(), out.copy())
        if identity_id == self.own_identity():
            await self._own_housekeeping(out)
        return out

    async def _other_home_hubs(self, identity_id: str, chain: ControlChain, hint: str) -> builtins.list[str]:
        own = self._own_hub()
        hubs: builtins.list[str] = []
        if identity_id == self.own_identity():
            with contextlib.suppress(WavvonError):
                hubs = await self.home_hubs()
        else:
            for h in (own, hint):
                if not h:
                    continue
                try:
                    lst = await self._designation(h, identity_id, chain, True)
                except WavvonError:
                    continue
                if lst is not None:
                    hubs = [str(x) for x in lst.get("hubs") or []]
                    break
        return [t for t in (_trim(h) for h in hubs) if t != own and t != _trim(hint)]

    def _pins(self, identity_id: str) -> dict[str, PinnedDevice] | None:
        v = get_json(self._store, "devs/" + identity_id)
        if v is None:
            return None
        return {k: PinnedDevice.from_json(x) for k, x in v.items()}

    def _put_pins(self, identity_id: str, pins: dict[str, PinnedDevice]) -> None:
        put_json(self._store, "devs/" + identity_id, {k: p.to_json() for k, p in pins.items()})

    def _pin_devices(self, lst: DeviceList) -> None:
        own = lst.identity_id == self.own_identity()
        own_id = ""
        if own:
            k = get_json(self._store, "device/self")
            own_id = k["device_id"] if k else ""
        current = self._pins(lst.identity_id)
        had = current is not None
        pins = dict(current or {})
        events: builtins.list[DeviceEvent] = []
        live_ids = set()
        for dev in lst.devices:
            r = dev.record
            did = r["device_id"]
            live_ids.add(did)
            pin = pins.get(did)
            if pin is None:
                pins[did] = PinnedDevice(r["dh_pubkey_hex"], r["label"], r["signer_pubkey"])
                if had and did != own_id:
                    events.append(DeviceAdded(lst.identity_id, own, r))
            elif pin.dh != r["dh_pubkey_hex"]:
                dev.blocked = True
                if pin.blocked != r["dh_pubkey_hex"]:
                    events.append(DeviceKeyChanged(lst.identity_id, own, did, pin.label, pin.dh, r["dh_pubkey_hex"]))
                    pin.blocked = r["dh_pubkey_hex"]
            elif pin.gone:
                # A device that came back under the same key is the same device.
                pins[did] = PinnedDevice(pin.dh, r["label"], r["signer_pubkey"])
        detached = {d.record["device_id"]: d for d in lst.detached}
        for did, pin in pins.items():
            if pin.gone or did in live_ids:
                continue
            pin.gone = True
            reason = RemovedReason.GONE
            if did in lst.retired:
                reason = RemovedReason.RETIRED
            elif did in detached:
                reason = RemovedReason.DETACHED
            idle = None
            det = detached.get(did)
            if det is not None and det.idle_policy is not None:
                idle = int(det.idle_policy["max_idle_days"])
            if had and did != own_id:
                events.append(DeviceRemoved(lst.identity_id, own, did, pin.label, reason, idle))
        self._put_pins(lst.identity_id, pins)
        for e in events:
            self._emit(e)

    async def _own_housekeeping(self, lst: DeviceList) -> None:
        """Reads the identity's own list: is this device still in it; on the
        master, revoke detached subkeys and sign the idle limit of linked
        devices that have none; warn about devices about to go."""
        me = get_json(self._store, "device/self")
        cert = self.own_cert()
        if me is not None:
            det = next((d for d in lst.detached if d.record["device_id"] == me["device_id"]), None)
            if det is not None or me["device_id"] in lst.retired or not lst.chain.cert_is_live(cert):
                record = det.record if det is not None else None
                idle = int(det.idle_policy["max_idle_days"]) if det is not None and det.idle_policy else None
                self._published = None
                await self._detached(record, idle)
        if self.is_master:
            ident = self._ident()
            this = ident.public_key
            for d in lst.detached:
                subkey = d.record["signer_pubkey"]
                key = "revoked/" + subkey
                if subkey == this or self._store.get(key) is not None:
                    continue
                try:
                    await self._revoke_subkey(subkey)
                except WavvonError as e:
                    if _tolerate_hub(e):
                        continue
                    raise
                self._store.put(key, b"1")
                self._emit(DeviceRevoked(d.record["device_id"], d.record["label"], subkey))
            for dev in lst.devices:
                if dev.is_master or dev.idle_policy is not None or dev.record["signer_pubkey"] == this:
                    continue
                ctrl, chain = ident.master("set a device's idle limit")
                p = build_device_idle_policy(
                    ctrl, chain.identity_id, chain.sequence, dev.record["device_id"], DEFAULT_IDLE_DAYS, 1, _now()
                )
                path = _p("/identity/", chain.identity_id, "/device-keys/", p["device_id"], "/idle-policy")
                try:
                    await self._to_home_hubs("PUT", path, p)
                except WavvonError as e:
                    if _tolerate_hub(e):
                        continue
                    raise
                dev.idle_policy = p
                self._emit(IdleLimitSet(p["device_id"], p["max_idle_days"]))
        now = _now()
        for dev in lst.devices:
            pol = dev.idle_policy
            if dev.is_master or pol is None or not pol["max_idle_days"] or dev.last_seen_at is None:
                continue
            if me is not None and me["device_id"] == dev.record["device_id"]:
                continue
            detaches_at = dev.last_seen_at + int(pol["max_idle_days"]) * 86400
            if detaches_at > now and detaches_at - now > _WARN_BEFORE:
                continue
            tag = f"{dev.record['device_id']}/{detaches_at}"
            if tag not in self._warned:
                self._warned.add(tag)
                self._emit(DeviceIdleWarning(dev.record["device_id"], dev.record["label"], detaches_at))

    # ---- decisions the user makes ----

    async def accept_identity_head(self, identity_id: str) -> None:
        """After an identity conflict, the user checked with the peer out of
        band and accepts the chain the hubs serve now. The pin is replaced and
        the conversation unblocked."""
        self._store.delete("conflict/" + identity_id)
        self._store.delete("control/" + identity_id)
        self.invalidate(identity_id)
        await self.list(identity_id, fresh=True)

    def accept_device_key(self, identity_id: str, device_id: str) -> None:
        """Records that the user checked and accepts the new key of a known device."""
        pins = self._pins(identity_id) or {}
        pin = pins.get(device_id)
        if pin is not None and pin.blocked:
            pins[device_id] = PinnedDevice(pin.blocked, pin.label, "", pin.gone)
        self._put_pins(identity_id, pins)
        self.invalidate(identity_id)

    def remember_peer(self, identity_id: str, hub_url: str) -> None:
        """Records where an identity on another hub is reached."""
        if hub_url:
            self._store.put("hub/" + identity_id, _trim(hub_url).encode())

    def pinned_device(self, identity_id: str, device_id: str) -> PinnedDevice | None:
        """The pinned key of a known device, for reading what it sent after it
        left the list; None when the device was never seen."""
        return (self._pins(identity_id) or {}).get(device_id)

    def check_presented(self, record: Record, chain: Any = None) -> bool:
        """Checks a record a peer presented inline (a voice roster) with the
        chain it presented beside it (None: the pinned chain). The chain is
        checked against the pin, the record against the chain, and the device
        against its pin. True to use it, False when the device's key changed
        since it was pinned. Raises InvalidDeviceRecordError for a record that
        does not verify, IdentityConflictError, ControlChainError or
        RecipientHasNoDevicesError for a chain that cannot be trusted."""
        identity_id = str(record.get("identity_id") or "")
        conflict = self._conflict_of(identity_id)
        if conflict is not None:
            raise conflict
        trusted = self.check_chain(identity_id, chain or [])
        if not verify_device_key_record(record, trusted, _now()):
            raise InvalidDeviceRecordError(identity_id)
        pins = self._pins(identity_id) or {}
        pin = pins.get(record["device_id"])
        if pin is not None:
            return bool(pin.dh == record["dh_pubkey_hex"])
        pins[record["device_id"]] = PinnedDevice(record["dh_pubkey_hex"], record["label"], record["signer_pubkey"])
        self._put_pins(identity_id, pins)
        return True


class InvalidDeviceRecordError(WavvonError):
    """A device record presented inline does not verify (its chain, its
    signature or its cert's expiry)."""

    def __init__(self, public_key: str) -> None:
        super().__init__(f"the device record presented by {public_key} does not verify")
        self.public_key = public_key
