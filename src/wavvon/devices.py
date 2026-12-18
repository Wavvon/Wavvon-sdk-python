"""Multi-device DM keys (multi-device-dms.md): this install's own random X25519
device key, its publication on every home hub, use reports, the idle setting,
and everyone's device lists, verified here so a hub can hide a device but never
add one. The pins and the notices they raise live here too; `Dms` and voice
seal to what this hands them."""

from __future__ import annotations

import asyncio
import builtins
import contextlib
import json
import os
import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from enum import StrEnum
from typing import TYPE_CHECKING, Any, cast
from urllib.parse import quote

from . import _crypto as c
from .errors import (
    DeviceDetachedError,
    HubError,
    HubUnavailableError,
    MasterChangedError,
    RecipientHasNoDevicesError,
    WavvonError,
)
from .wire import (
    build_device_idle_policy,
    build_device_key_record,
    build_device_retirement,
    build_home_hub_list,
    build_revocation,
    build_subkey_cert,
    verify_device_idle_policy,
    verify_device_key_record,
    verify_device_retirement,
    verify_home_hub_list,
)

if TYPE_CHECKING:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

    from .client import WavvonClient

IDLE_DAY_CHOICES = (7, 30, 90, 180, 365, 0)
"""The idle settings a user picks from, in days; 0 is never."""
DEFAULT_IDLE_DAYS = 90
"""The idle setting a newly published device carries."""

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


def _status(e: BaseException) -> int | None:
    return e.status if isinstance(e, HubError) else None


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
    """Shown only to the user's own devices."""
    blocked: bool = False
    """Its key differs from the one pinned: left out until `accept_device_key`."""


@dataclass
class DetachedDevice:
    """A device its home hubs unlinked for going unused."""

    record: Record
    idle_policy: Record | None
    detached_at: int


@dataclass
class DeviceList:
    """A verified device list."""

    master: str
    devices: list[LiveDevice] = field(default_factory=list)
    detached: list[DetachedDevice] = field(default_factory=list)
    retired: list[str] = field(default_factory=list)
    """The ids of retired devices."""

    def copy(self) -> DeviceList:
        return DeviceList(self.master, list(self.devices), list(self.detached), list(self.retired))


class RemovedReason(StrEnum):
    RETIRED = "retired"
    DETACHED = "detached"
    GONE = "gone"


@dataclass(frozen=True)
class DeviceAdded:
    """A device appeared under a master already pinned. A notice, not a block."""

    master: str
    own: bool
    record: Record


@dataclass(frozen=True)
class DeviceRemoved:
    """A device stopped being live."""

    master: str
    own: bool
    device_id: str
    label: str
    reason: RemovedReason
    idle_days: int | None = None


@dataclass(frozen=True)
class DeviceKeyChanged:
    """A known device id now carries another key. Only that device is left out
    until `accept_device_key`."""

    master: str
    own: bool
    device_id: str
    label: str
    pinned: str
    fetched: str


@dataclass(frozen=True)
class MasterChanged:
    """The devices of `public_key` belong to another master. The conversation
    is blocked until `accept_master`."""

    public_key: str
    pinned: str
    fetched: str


@dataclass(frozen=True)
class DeviceDetached:
    """This device was unlinked; its DM key is deleted."""

    device_id: str
    must_relink: bool = False
    idle_days: int | None = None


@dataclass(frozen=True)
class DeviceIdleWarning:
    """One of the user's own devices will be detached at `detaches_at` (unix
    seconds) unless it is used."""

    device_id: str
    label: str
    detaches_at: int


@dataclass(frozen=True)
class DeviceRevoked:
    """This program, which holds the phrase, revoked the subkey of a detached
    paired device."""

    device_id: str
    label: str
    subkey_pubkey: str


@dataclass(frozen=True)
class DevicesChanged:
    """A list changed (dm_devices_changed, or a send the hub refused)."""

    master: str


DeviceEvent = (
    DeviceAdded
    | DeviceRemoved
    | DeviceKeyChanged
    | MasterChanged
    | DeviceDetached
    | DeviceIdleWarning
    | DeviceRevoked
    | DevicesChanged
)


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


class Devices:
    """A program's device layer. Obtain it with `WavvonClient.devices()`."""

    def __init__(self, client: WavvonClient) -> None:
        self._c = client
        self._handlers: list[Callable[[DeviceEvent], None]] = []
        self._cache: dict[str, tuple[float, DeviceList]] = {}
        self._master_of_key: dict[str, str] = {}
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

    def _keys(self) -> tuple[Ed25519PrivateKey, Ed25519PrivateKey]:
        fn = getattr(self._c.identity, "signing_keys", None)
        if fn is None:
            raise WavvonError("DMs and voice need an identity built from a seed (identity_from_seed)")
        return cast("tuple[Ed25519PrivateKey, Ed25519PrivateKey]", fn())

    def own_master(self) -> str:
        """The master this program belongs to."""
        m = getattr(self._c.identity, "master_public_key", None)
        if not isinstance(m, str):
            raise WavvonError("DMs and voice need an identity built from a seed (identity_from_seed)")
        return m

    async def own_cert(self) -> Record:
        """The cert that chains the signing key to the master: the self-cert of
        subkey 0, made and registered once."""
        me = self._c.identity.public_key
        stored = get_json(self._store, "device/cert")
        if stored and stored.get("subkey_pubkey") == me and stored.get("master_pubkey") == self.own_master():
            return cast(Record, stored)
        _, master = self._keys()
        cert = build_subkey_cert(master, me, self._c.device_label, _now(), [self._own_hub()])
        # The hub accepts a cert only from a session of its subkey.
        await self._c.json_call("POST", _p("/identity/", cert["master_pubkey"], "/devices"), json=cert)
        put_json(self._store, "device/cert", cert)
        return cert

    async def _designation(self, hub: str, master: str, quick: bool) -> Record | None:
        try:
            lst = await self._c.hub_call(hub, "GET", _p("/identity/", master, "/designation"), quick=quick)
        except HubError as e:
            if e.status == 404:
                return None
            raise
        if not isinstance(lst, dict) or lst.get("master_pubkey") != master or not verify_home_hub_list(lst):
            raise HubError(200, "the designation is not signed by the master it was asked for")
        return lst

    async def home_hubs(self) -> list[str]:
        """The hubs the master designated. The program's own hub becomes the
        first one when none is designated yet."""
        master, own = self.own_master(), self._own_hub()
        lst = await self._designation(own, master, False)
        if lst is not None and lst.get("hubs"):
            return [_trim(h) for h in lst["hubs"]]
        if lst is None:
            _, mk = self._keys()
            fresh = build_home_hub_list(mk, [own], _now(), 1)
            await self._c.hub_call(own, "POST", _p("/identity/", master, "/designation"), json=fresh)
        return [own]

    def _with_own_hub(self, hubs: list[str]) -> list[str]:
        own = self._own_hub()
        return [own, *[h for h in hubs if h != own]]

    def _stored_key(self) -> dict[str, Any]:
        k = get_json(self._store, "device/self")
        if k is not None:
            return cast("dict[str, Any]", k)
        k = {
            "device_id": os.urandom(16).hex(),
            "secret_hex": os.urandom(32).hex(),
            "label": self._c.device_label,
            "issued_at": _now(),
        }
        put_json(self._store, "device/self", k)
        return k

    def own_key(self) -> OwnDeviceKey:
        """This install's device id and DM public key, made on first use."""
        k = self._stored_key()
        return OwnDeviceKey(k["device_id"], c.x25519_pub(bytes.fromhex(k["secret_hex"])).hex(), k["label"])

    def _secret(self) -> bytes:
        s = bytes.fromhex(self._stored_key()["secret_hex"])
        if len(s) != 32:
            raise WavvonError("the stored device key is not 32 bytes")
        return s

    async def own_record(self) -> Record:
        """This device's signed record."""
        k = self._stored_key()
        cert = await self.own_cert()
        key, _ = self._keys()
        dh = c.x25519_pub(bytes.fromhex(k["secret_hex"])).hex()
        return build_device_key_record(key, cert, k["device_id"], dh, k["label"], k["issued_at"])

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
        """Makes sure the device can seal and be sealed to: the self-cert and the
        home hub designation, the record (with the default idle setting the
        first time) on every home hub, and a use report. Done once; `start`
        forces it again. Raises DeviceDetachedError when the hubs say this
        device was unlinked."""
        return await self._publish(False)

    async def _publish(self, refresh: bool) -> Record:
        async with self._pub_lock:
            if not refresh and self._published is not None:
                return self._published
            await self._c.require_capability("dms.devices")
            record = await self.own_record()
            homes = await self.home_hubs()
            idle = get_json(self._store, "device/idle")
            policy: Record | None = None
            if idle is None or not idle.get("published"):
                days, seq = self._c.idle_days, 1
                if idle is not None:
                    days, seq = int(idle["days"]), max(int(idle["sequence"]), 1)
                key, _ = self._keys()
                policy = build_device_idle_policy(key, record["master_pubkey"], record["device_id"], days, seq, _now())
            body: dict[str, Any] = {"record": record}
            if policy is not None:
                body["idle_policy"] = policy
            own = self._own_hub()
            path = _p("/identity/", record["master_pubkey"], "/device-keys")
            for hub in self._with_own_hub(homes):
                try:
                    await self._c.hub_call(hub, "PUT", path, json=body)
                except HubError as e:
                    if _conflict(e, "device_detached") or _conflict(e, "device_retired"):
                        self._published = None
                        raise await self._detached(record, None) from e
                    if hub == own:
                        raise
                except HubUnavailableError:
                    if hub == own:
                        raise
            if policy is not None:
                put_json(
                    self._store,
                    "device/idle",
                    {"days": policy["max_idle_days"], "sequence": policy["sequence"], "published": True},
                )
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
        path = _p("/identity/", record["master_pubkey"], "/device-keys/", record["device_id"], "/seen")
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
        """Follows a dm_devices_changed frame: the list is fetched again and its
        notices emitted. Other events are ignored."""
        if ev.get("type") != "dm_devices_changed":
            return
        master = str(ev.get("master") or "")
        self.invalidate(master)
        self._emit(DevicesChanged(master))
        with contextlib.suppress(WavvonError):
            await self.list(master)

    def invalidate(self, master: str) -> None:
        """Forgets the cached list of `master`, so the next use fetches it."""
        self._cache.pop(master, None)

    async def _detached(self, record: Record, idle_days: int | None) -> DeviceDetachedError:
        """This device was unlinked: it gives itself up with its own signature,
        deletes its DM key and says so. Returns the error to raise."""
        key, _ = self._keys()
        ret = build_device_retirement(key, record["master_pubkey"], record["device_id"], _now())
        try:
            homes = await self.home_hubs()
        except WavvonError:
            homes = []
        path = _p("/identity/", ret["master_pubkey"], "/device-keys/", ret["device_id"], "/retire")
        for hub in self._with_own_hub(homes):
            with contextlib.suppress(WavvonError):
                await self._c.hub_call(hub, "POST", path, json=ret, quick=True)
        self._store.delete("device/self")
        self._store.delete("device/idle")
        self._emit(DeviceDetached(record["device_id"], False, idle_days))
        return DeviceDetachedError(record["device_id"], idle_days)

    # ---- settings of the user's own devices ----

    async def _to_home_hubs(self, method: str, path: str, body: Any) -> None:
        own = self._own_hub()
        for hub in self._with_own_hub(await self.home_hubs()):
            try:
                await self._c.hub_call(hub, method, path, json=body)
            except WavvonError:
                if hub == own:
                    raise

    async def set_idle_days(self, days: int, device_id: str | None = None) -> Record:
        """Sets how long a device may go unused before its home hubs detach it
        (0 = never; see IDLE_DAY_CHOICES). `device_id` None is this device; this
        program holds the phrase, so it may set another device's too."""
        own = self.own_key()
        target = device_id or own.device_id
        master = self.own_master()
        lst = await self.list(master, fresh=True)
        current = max(
            (int(d.idle_policy["sequence"]) for d in lst.devices if d.record["device_id"] == target and d.idle_policy),
            default=0,
        )
        is_own = target == own.device_id
        key, mk = self._keys()
        if is_own:
            idle = get_json(self._store, "device/idle")
            if idle is not None:
                current = max(current, int(idle["sequence"]))
        policy = build_device_idle_policy(key if is_own else mk, master, target, days, current + 1, _now())
        await self._to_home_hubs("PUT", _p("/identity/", master, "/device-keys/", target, "/idle-policy"), policy)
        if is_own:
            put_json(self._store, "device/idle", {"days": days, "sequence": policy["sequence"], "published": True})
        self.invalidate(master)
        return policy

    async def idle_days(self, device_id: str | None = None) -> int:
        """The idle setting of a device in days (0 = never: a device without a
        policy is never detached). None is this device."""
        target = device_id or self.own_key().device_id
        lst = await self.list(self.own_master())
        for d in lst.devices:
            if d.record["device_id"] == target and d.idle_policy:
                return int(d.idle_policy["max_idle_days"])
        return 0

    async def retire(self, device_id: str | None = None) -> Record:
        """Retires a device for good. None is this device, whose DM key is then
        deleted; this program holds the phrase, so it may retire another device
        of its master too."""
        own = self.own_key()
        target = device_id or own.device_id
        is_own = target == own.device_id
        key, mk = self._keys()
        master = self.own_master()
        ret = build_device_retirement(key if is_own else mk, master, target, _now())
        await self._to_home_hubs("POST", _p("/identity/", master, "/device-keys/", target, "/retire"), ret)
        if is_own:
            self._store.delete("device/self")
            self._store.delete("device/idle")
            self._published = None
        self.invalidate(master)
        return ret

    async def _revoke_subkey(self, subkey: str) -> None:
        _, mk = self._keys()
        entry = build_revocation(mk, subkey, _now())
        await self._to_home_hubs("POST", _p("/identity/", entry["master_pubkey"], "/revocations"), entry)

    # ---- lists ----

    async def list(self, pubkey: str, *, hub: str | None = None, fresh: bool = False) -> DeviceList:
        """The verified device list of `pubkey`: a master, or a member's roster
        key, which the hub resolves to its master. Every record chain is checked
        here, so a hub can hide a device but never add one; retirements and
        detachments are the union of every home hub that answers. `hub` is
        where a member of another hub lives (default: what `remember_peer`
        stored); `fresh` skips the ten-minute cache. Raises
        RecipientHasNoDevicesError when the hub knows no device for it, and
        MasterChangedError when the master differs from the one pinned."""
        known = self._master_of_key.get(pubkey, pubkey)
        hit = self._cache.get(known)
        if hit is not None and not fresh and time.monotonic() - hit[0] < _CACHE_FOR:
            self._check_master_pin(pubkey, hit[1].master)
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
        return await self._ingest(pubkey, wire or {}, hub)

    async def ingest_from_conflict(self, masters: Mapping[str, Any]) -> None:
        """Takes the lists a hub sent with a 409 devices_changed, keyed by master."""
        for master, wire in masters.items():
            self.invalidate(master)
            self._emit(DevicesChanged(master))
            await self._ingest(master, wire if isinstance(wire, dict) else {}, None)

    def _is_master_key(self, pubkey: str) -> bool:
        return pubkey in self._cache or pubkey in self._master_of_key.values()

    async def _ingest(self, pubkey: str, primary: Mapping[str, Any], hint: str | None) -> DeviceList:
        own = self.own_master()
        fetched = None
        for x in [*(primary.get("devices") or []), *(primary.get("detached") or [])]:
            r = x.get("record") if isinstance(x, dict) else None
            if isinstance(r, dict) and verify_device_key_record(r):
                fetched = str(r["master_pubkey"])
                break
        if pubkey == own:
            master = pubkey
        elif fetched is not None:
            master = fetched
        else:
            raw = self._store.get("master/" + pubkey)
            if raw is not None:
                master = raw.decode()
            elif self._is_master_key(pubkey):
                master = pubkey
            else:
                raise RecipientHasNoDevicesError(pubkey)
        if pubkey != master:
            self._check_master_pin(pubkey, master)

        sources = [primary]
        for h in await self._other_home_hubs(master, hint):
            with contextlib.suppress(WavvonError):
                lst = await self._c.hub_call(h, "GET", _p("/identity/", master, "/device-keys"), quick=True)
                if isinstance(lst, dict):
                    sources.append(lst)

        now = _now()
        records: dict[str, Record] = {}
        out = DeviceList(master)
        live: dict[str, LiveDevice] = {}
        detached: dict[str, DetachedDevice] = {}
        for src in sources:
            for dev in src.get("devices") or []:
                r = dev.get("record") if isinstance(dev, dict) else None
                if not isinstance(r, dict) or r.get("master_pubkey") != master or not verify_device_key_record(r, now):
                    continue
                policy = dev.get("idle_policy")
                if not isinstance(policy, dict) or not verify_device_idle_policy(policy, r):
                    policy = None
                seen = dev.get("last_seen_at")
                records[r["device_id"]] = r
                prev = live.get(r["device_id"])
                if prev is None:
                    live[r["device_id"]] = LiveDevice(r, policy, seen if isinstance(seen, int) else None)
                    continue
                if policy is not None and (
                    prev.idle_policy is None or policy["sequence"] > prev.idle_policy["sequence"]
                ):
                    prev.idle_policy = policy
                if isinstance(seen, int):
                    prev.last_seen_at = max(seen, prev.last_seen_at or 0)
            for dev in src.get("detached") or []:
                r = dev.get("record") if isinstance(dev, dict) else None
                if not isinstance(r, dict) or r.get("master_pubkey") != master or not verify_device_key_record(r):
                    continue
                records[r["device_id"]] = r
                if r["device_id"] not in detached:
                    policy = dev.get("idle_policy")
                    detached[r["device_id"]] = DetachedDevice(
                        r, policy if isinstance(policy, dict) else None, int(dev.get("detached_at") or 0)
                    )
        for src in sources:
            for ret in src.get("retirements") or []:
                if not isinstance(ret, dict) or ret.get("master_pubkey") != master:
                    continue
                did = ret.get("device_id")
                if did in out.retired:
                    continue
                if verify_device_retirement(ret, records.get(str(did))):
                    out.retired.append(str(did))
        out.devices = [d for i, d in live.items() if i not in out.retired and i not in detached]
        out.detached = [d for i, d in detached.items() if i not in out.retired]

        if pubkey != master:
            self._master_of_key[pubkey] = master
        self._pin_devices(out)
        self._cache[master] = (time.monotonic(), out.copy())
        if master == own:
            await self._own_housekeeping(out)
        return out

    async def _other_home_hubs(self, master: str, hint: str | None) -> builtins.list[str]:
        own = self._own_hub()
        hubs: builtins.list[str] = []
        if master == self.own_master():
            with contextlib.suppress(WavvonError):
                hubs = await self.home_hubs()
        else:
            for h in (own, hint):
                if not h:
                    continue
                try:
                    lst = await self._designation(h, master, True)
                except WavvonError:
                    continue
                if lst is not None:
                    hubs = list(lst.get("hubs") or [])
                    break
        return [t for t in (_trim(h) for h in hubs) if t != own]

    def _check_master_pin(self, pubkey: str, master: str) -> None:
        own = self.own_master()
        if pubkey in (master, own):
            return
        if pubkey in (self._c.identity.public_key, self._c.canonical_pubkey):
            if master != own:
                raise MasterChangedError(pubkey, own, master)
            return
        key = "master/" + pubkey
        raw = self._store.get(key)
        if raw is None:
            self._store.put(key, master.encode())
            return
        if raw.decode() != master:
            self._emit(MasterChanged(pubkey, raw.decode(), master))
            raise MasterChangedError(pubkey, raw.decode(), master)

    def _pins(self, master: str) -> dict[str, PinnedDevice] | None:
        v = get_json(self._store, "devs/" + master)
        if v is None:
            return None
        return {k: PinnedDevice.from_json(x) for k, x in v.items()}

    def _put_pins(self, master: str, pins: dict[str, PinnedDevice]) -> None:
        put_json(self._store, "devs/" + master, {k: p.to_json() for k, p in pins.items()})

    def _pin_devices(self, lst: DeviceList) -> None:
        own = lst.master == self.own_master()
        own_id = ""
        if own:
            k = get_json(self._store, "device/self")
            own_id = k["device_id"] if k else ""
        current = self._pins(lst.master)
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
                    events.append(DeviceAdded(lst.master, own, r))
            elif pin.dh != r["dh_pubkey_hex"]:
                dev.blocked = True
                if pin.blocked != r["dh_pubkey_hex"]:
                    events.append(DeviceKeyChanged(lst.master, own, did, pin.label, pin.dh, r["dh_pubkey_hex"]))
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
                events.append(DeviceRemoved(lst.master, own, did, pin.label, reason, idle))
        self._put_pins(lst.master, pins)
        for e in events:
            self._emit(e)

    async def _own_housekeeping(self, lst: DeviceList) -> None:
        """Reads the program's own list: is this device still in it, should a
        detached paired subkey be revoked, is any device about to go."""
        me = get_json(self._store, "device/self")
        if me is not None:
            det = next((d for d in lst.detached if d.record["device_id"] == me["device_id"]), None)
            if det is not None or me["device_id"] in lst.retired:
                if det is not None:
                    record = det.record
                    idle = int(det.idle_policy["max_idle_days"]) if det.idle_policy else None
                else:
                    record, idle = await self.own_record(), None
                self._published = None
                await self._detached(record, idle)
        for d in lst.detached:
            subkey = d.record["signer_pubkey"]
            key = "revoked/" + subkey
            if subkey == self._c.identity.public_key or self._store.get(key) is not None:
                continue
            try:
                await self._revoke_subkey(subkey)
            except (HubError, HubUnavailableError):
                continue
            self._store.put(key, b"1")
            self._emit(DeviceRevoked(d.record["device_id"], d.record["label"], subkey))
        now = _now()
        for dev in lst.devices:
            p = dev.idle_policy
            if p is None or not p["max_idle_days"] or dev.last_seen_at is None:
                continue
            if me is not None and me["device_id"] == dev.record["device_id"]:
                continue
            detaches_at = dev.last_seen_at + int(p["max_idle_days"]) * 86400
            if detaches_at > now and detaches_at - now > _WARN_BEFORE:
                continue
            tag = f"{dev.record['device_id']}/{detaches_at}"
            if tag not in self._warned:
                self._warned.add(tag)
                self._emit(DeviceIdleWarning(dev.record["device_id"], dev.record["label"], detaches_at))

    # ---- decisions the user makes ----

    async def accept_master(self, pubkey: str) -> None:
        """Records that the user checked and accepts the master now served for `pubkey`."""
        self._store.delete("master/" + pubkey)
        self._master_of_key.pop(pubkey, None)
        await self.list(pubkey, fresh=True)

    def accept_device_key(self, master: str, device_id: str) -> None:
        """Records that the user checked and accepts the new key of a known device."""
        pins = self._pins(master) or {}
        pin = pins.get(device_id)
        if pin is not None and pin.blocked:
            pins[device_id] = PinnedDevice(pin.blocked, pin.label, "", pin.gone)
        self._put_pins(master, pins)
        self.invalidate(master)

    def remember_peer(self, pubkey: str, hub_url: str | None = None, master_pubkey: str | None = None) -> None:
        """Records where a member of another hub is reached and, when the
        program knows it, the master it belongs to (pinned if none is)."""
        if hub_url:
            self._store.put("hub/" + pubkey, _trim(hub_url).encode())
        if master_pubkey and self._store.get("master/" + pubkey) is None:
            self._store.put("master/" + pubkey, master_pubkey.encode())

    def pinned_device(self, master: str, device_id: str) -> PinnedDevice | None:
        """The pinned key of a known device, for reading what it sent after it
        left the list; None when the device was never seen."""
        return (self._pins(master) or {}).get(device_id)

    def check_presented(self, pubkey: str, record: Record) -> bool:
        """Checks a record a peer presented inline (a voice roster): verified,
        and checked against the pins. True to use it, False when the device's
        key changed since it was pinned. Raises InvalidDeviceRecordError for a
        record that does not verify and MasterChangedError for another master."""
        if not verify_device_key_record(record, _now()):
            raise InvalidDeviceRecordError(pubkey)
        self._check_master_pin(pubkey, record["master_pubkey"])
        pins = self._pins(record["master_pubkey"]) or {}
        pin = pins.get(record["device_id"])
        if pin is not None:
            return bool(pin.dh == record["dh_pubkey_hex"])
        pins[record["device_id"]] = PinnedDevice(record["dh_pubkey_hex"], record["label"], record["signer_pubkey"])
        self._put_pins(record["master_pubkey"], pins)
        return True


class InvalidDeviceRecordError(WavvonError):
    """A device record presented inline does not verify (its chain, its
    signature or its cert's expiry)."""

    def __init__(self, public_key: str) -> None:
        super().__init__(f"the device record presented by {public_key} does not verify")
        self.public_key = public_key
