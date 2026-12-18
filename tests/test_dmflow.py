"""Multi-device DMs against an in-process hub: device publication, envelope v3
to every device of both users, the 409 devices_changed retry, the changed-key
rules and a detached device. The hub keeps just enough of the device-key and
DM routes; each bearer token is the caller's public key."""

from __future__ import annotations

import json
from typing import Any

import httpx
import pytest

from wavvon import (
    DEFAULT_IDLE_DAYS,
    DeviceAdded,
    DeviceDetached,
    DeviceDetachedError,
    DeviceEvent,
    DeviceKeyChanged,
    DeviceRemoved,
    DmErrorReason,
    MasterChangedError,
    WavvonClient,
)
from wavvon import _crypto as c
from wavvon.dm import verify_envelope
from wavvon.wire import build_device_key_record, verify_device_key_record, verify_subkey_cert


class Device:
    def __init__(self, record: dict[str, Any]) -> None:
        self.record = record
        self.policy: dict[str, Any] | None = None
        self.retired: dict[str, Any] | None = None
        self.detached = False
        self.seen = 0


class DmHub:
    def __init__(self) -> None:
        self.certs: dict[str, str] = {}
        self.desig: dict[str, Any] = {}
        self.devices: dict[str, dict[str, Device]] = {}
        self.convs: dict[str, list[str]] = {}
        self.msgs: dict[str, list[dict[str, Any]]] = {}
        self.next = 0
        self.left_out: list[str] = []
        self.transport = httpx.MockTransport(self.handle)

    def master_of(self, pubkey: str) -> str:
        return self.certs.get(pubkey, pubkey)

    def list_of(self, master: str) -> dict[str, Any]:
        out: dict[str, Any] = {"devices": [], "retirements": [], "detached": []}
        for d in self.devices.get(master, {}).values():
            if d.retired is not None:
                out["retirements"].append(d.retired)
            elif d.detached:
                out["detached"].append({"record": d.record, "idle_policy": d.policy, "detached_at": 1})
            else:
                out["devices"].append({"record": d.record, "idle_policy": d.policy, "last_seen_at": d.seen})
        return out

    def live(self, master: str) -> list[str]:
        return sorted(i for i, d in self.devices.get(master, {}).items() if d.retired is None and not d.detached)

    def handle(self, req: httpx.Request) -> httpx.Response:
        path, method = req.url.path, req.method
        body: Any = json.loads(req.content) if req.content else None
        parts = path.strip("/").split("/")
        me = req.headers.get("authorization", "").removeprefix("Bearer ")
        if path == "/info":
            return httpx.Response(200, json={"public_key": "aa", "capabilities": ["dms.devices", "voice.devicekeys"]})
        if path == "/auth/challenge":
            return httpx.Response(200, json={"challenge": "00" * 32, "scheme": "tagged-v2"})
        if path == "/auth/verify":
            pk = body["public_key"]
            return httpx.Response(200, json={"token": pk, "scope": "member", "canonical_pubkey": pk})
        if parts[0] == "identity" and len(parts) == 3 and parts[2] == "devices":
            if body["subkey_pubkey"] != me or not verify_subkey_cert(body):
                return httpx.Response(403, json={"error": "forbidden"})
            self.certs[body["subkey_pubkey"]] = body["master_pubkey"]
            return httpx.Response(200, json={})
        if parts[0] == "identity" and len(parts) == 3 and parts[2] == "designation":
            if method == "POST":
                self.desig[parts[1]] = body
                return httpx.Response(200, json={})
            if parts[1] in self.desig:
                return httpx.Response(200, json=self.desig[parts[1]])
            return httpx.Response(404, json={"error": "not_found"})
        if parts[0] == "identity" and len(parts) == 3 and parts[2] == "device-keys" and method == "PUT":
            rec = body["record"]
            if not verify_device_key_record(rec) or rec["master_pubkey"] != parts[1]:
                return httpx.Response(400, json={"error": "bad_record"})
            devs = self.devices.setdefault(rec["master_pubkey"], {})
            d = devs.get(rec["device_id"])
            if d is None:
                d = devs[rec["device_id"]] = Device(rec)
            elif d.retired is not None:
                return httpx.Response(409, json={"error": "device_retired"})
            elif d.detached:
                return httpx.Response(409, json={"error": "device_detached"})
            if body.get("idle_policy"):
                d.policy = body["idle_policy"]
            return httpx.Response(200, json={})
        if parts[0] == "identity" and len(parts) == 3 and parts[2] == "device-keys":
            master = self.master_of(parts[1])
            if not self.devices.get(master):
                return httpx.Response(404, json={"error": "not_found"})
            return httpx.Response(200, json=self.list_of(master))
        if parts[0] == "identity" and len(parts) == 5 and parts[4] == "seen":
            dev = self.devices.get(parts[1], {}).get(parts[3])
            if dev is None:
                return httpx.Response(404, json={"error": "not_found"})
            if dev.detached:
                return httpx.Response(409, json={"error": "device_detached"})
            dev.seen = 100
            return httpx.Response(200, json={})
        if parts[0] == "identity" and len(parts) == 5 and parts[4] == "retire":
            dev = self.devices.get(parts[1], {}).get(parts[3])
            if dev is not None:
                dev.retired = body
            return httpx.Response(200, json={})
        if path == "/conversations" and method == "POST":
            members = [me, body["members"][0]]
            for cid, m in self.convs.items():
                if sorted(m) == sorted(members):
                    return httpx.Response(200, json={"id": cid, "conv_type": "dm", "members": m})
            cid = f"conv-{len(self.convs) + 1}"
            self.convs[cid] = members
            return httpx.Response(201, json={"id": cid, "conv_type": "dm", "members": members})
        if parts[0] == "conversations" and len(parts) == 2:
            return httpx.Response(200, json={"id": parts[1], "conv_type": "dm", "members": self.convs[parts[1]]})
        if parts[0] == "conversations" and len(parts) == 3 and method == "GET":
            return httpx.Response(200, json=self.msgs.get(parts[1], []))
        if parts[0] == "conversations" and len(parts) == 3:
            env = body["encrypted_envelope"]
            try:
                verify_envelope(parts[1], env, me)
            except Exception as e:
                return httpx.Response(400, json={"error": str(e)})
            slotted = [s["device_id"] for s in env["slots"]]
            left_out: list[str] = body.get("left_out_devices") or []
            want: list[str] = []
            live: list[str] = []
            masters: dict[str, Any] = {}
            for member in self.convs[parts[1]]:
                mk = self.master_of(member)
                masters[mk] = self.list_of(mk)
                live += self.live(mk)
                want += [i for i in self.live(mk) if i != env["sender_device_id"]]
            if any(i not in live or i in slotted for i in left_out):
                return httpx.Response(400, json={"error": "left_out_devices"})
            self.left_out = left_out
            if sorted(slotted + left_out) != sorted(want):
                return httpx.Response(409, json={"error": "devices_changed", "masters": masters})
            self.next += 1
            self.msgs.setdefault(parts[1], []).append(
                {
                    "id": env["message_id"],
                    "conversation_id": parts[1],
                    "sender": me,
                    "created_at": self.next,
                    "is_encrypted": True,
                    "content": "[encrypted]",
                    "encrypted_envelope": env,
                }
            )
            return httpx.Response(201, json={"id": env["message_id"], "created_at": self.next})
        return httpx.Response(404, json={"error": f"no route {path}"})


async def client(hub: DmHub, seed: int, label: str) -> WavvonClient:
    cl = WavvonClient("http://hub.test", seed=bytes([seed]) * 32, transport=hub.transport, device_label=label)
    await cl.devices().start()
    return cl


async def read(cl: WavvonClient, conv: str) -> dict[str, Any]:
    return {m.id: m for m in await cl.dms().messages(conv)}


def master(cl: WavvonClient) -> str:
    return cl.devices().own_master()


async def test_every_device_reads_and_writes_every_dm() -> None:
    hub = DmHub()
    alice, bob = await client(hub, 1, "alice-1"), await client(hub, 2, "bob")
    own = alice.devices().own_key()
    policy = hub.devices[master(alice)][own.device_id].policy
    assert policy is not None and policy["max_idle_days"] == DEFAULT_IDLE_DAYS
    assert master(alice) in hub.desig

    conv = await alice.dms().create_conversation(bob.identity.public_key)
    first = await alice.dms().send_text(conv.id, "hello bob")
    assert (first.devices, first.stashed) == (1, True)
    assert (await read(bob, conv.id))[first.id].content.content == "hello bob"
    assert (await read(alice, conv.id))[first.id].content.content == "hello bob"

    events: list[DeviceEvent] = []
    bob.devices().on_event(events.append)
    alice2 = await client(hub, 1, "alice-2")
    early = (await read(alice2, conv.id))[first.id]
    assert early.error is not None and getattr(early.error, "reason", None) is DmErrorReason.NOT_FOR_THIS_DEVICE

    # Bob's cached list lacks alice-2: the hub refuses, Bob refreshes and seals again.
    reply = await bob.dms().send_text(conv.id, "hi both")
    assert reply.devices == 2
    assert any(isinstance(e, DeviceAdded) and e.record["label"] == "alice-2" and not e.own for e in events)
    for cl in (alice, alice2):
        m = (await read(cl, conv.id))[reply.id]
        assert m.error is None and m.content.content == "hi both"

    from_two = await alice2.dms().send_text(conv.id, "from my phone")
    assert from_two.devices == 2
    await alice.devices().handle_event({"type": "dm_devices_changed", "master": master(alice)})
    for cl in (alice, bob, alice2):
        m = (await read(cl, conv.id))[from_two.id]
        assert m.error is None and m.content.content == "from my phone"
    # Read again: the ratchet key is spent, the kept copy answers.
    alice.dms()._plain.clear()
    assert (await read(alice, conv.id))[from_two.id].error is None

    await alice2.devices().retire()
    await bob.devices().handle_event({"type": "dm_devices_changed", "master": master(alice)})
    last = await bob.dms().send_text(conv.id, "just you")
    assert last.devices == 1
    # A retirement signed by the device itself cannot be checked once the hub
    # stops listing its record, so it reads as gone, as in the reference SDKs.
    assert any(isinstance(e, DeviceRemoved) and e.label == "alice-2" for e in events)


async def test_a_changed_key_blocks_only_that_device() -> None:
    hub = DmHub()
    alice, alice2, bob = await client(hub, 1, "alice-1"), await client(hub, 1, "alice-2"), await client(hub, 2, "bob")
    conv = await bob.dms().create_conversation(alice.identity.public_key)
    assert (await bob.dms().send_text(conv.id, "one")).devices == 2
    events: list[DeviceEvent] = []
    bob.devices().on_event(events.append)

    k2 = alice2.devices().own_key()
    cert = await alice2.devices().own_cert()
    other = c.x25519_pub(bytes([9]) * 32).hex()
    key, _ = alice2.identity.signing_keys()  # type: ignore[attr-defined]
    hub.devices[master(alice)][k2.device_id].record = build_device_key_record(
        key, cert, k2.device_id, other, "alice-2", 9
    )

    lst = await bob.devices().list(alice.identity.public_key, fresh=True)
    assert sum(d.blocked for d in lst.devices) == 1
    assert any(isinstance(e, DeviceKeyChanged) and e.device_id == k2.device_id for e in events)
    # Only that device is left out: the send still reaches alice-1, and the
    # blocked one is named so the hub accepts it (Wavvon-server#656).
    two = await bob.dms().send_text(conv.id, "two")
    assert two.devices == 1
    assert hub.left_out == [k2.device_id]
    m = (await read(alice, conv.id))[two.id]
    assert m.error is None and m.content.content == "two"
    bob.devices().accept_device_key(master(alice), k2.device_id)
    lst = await bob.devices().list(master(alice))
    assert not any(d.blocked for d in lst.devices)


async def test_another_master_blocks_the_conversation() -> None:
    hub = DmHub()
    alice, bob = await client(hub, 1, "alice"), await client(hub, 2, "bob")
    conv = await bob.dms().create_conversation(alice.identity.public_key)
    await bob.dms().send_text(conv.id, "one")
    mallory = await client(hub, 3, "mallory")
    hub.certs[alice.identity.public_key] = master(mallory)
    bob.devices().invalidate(master(alice))
    bob.devices()._master_of_key.pop(alice.identity.public_key, None)
    with pytest.raises(MasterChangedError) as e:
        await bob.dms().send_text(conv.id, "two")
    assert e.value.pinned == master(alice)
    assert isinstance(await bob.dms().peer_master_changed(conv), MasterChangedError)


async def test_a_detached_device_gives_itself_up() -> None:
    hub = DmHub()
    bob = await client(hub, 2, "bob")
    events: list[DeviceEvent] = []
    bob.devices().on_event(events.append)
    own = bob.devices().own_key()
    hub.devices[master(bob)][own.device_id].detached = True
    with pytest.raises(DeviceDetachedError) as e:
        await bob.devices().seen()
    assert e.value.device_id == own.device_id and not e.value.must_relink
    assert any(isinstance(x, DeviceDetached) for x in events)
    assert hub.devices[master(bob)][own.device_id].retired is not None
    again = await bob.devices().start()
    assert again["device_id"] != own.device_id
    bob.devices().stop()
