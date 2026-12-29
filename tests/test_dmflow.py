"""Multi-device DMs against an in-process hub: the explicit home hub, device
publication checked against the control chain, envelope v3 to every device of
both identities, the 409 devices_changed retry, the changed-key rules, peer
chain pins (advance, rollback, conflict) and a detached device. The hub keeps
just enough of the identity and DM routes; each bearer token is the caller's
signing key, seated as the identity id its cert and chain name."""

from __future__ import annotations

import asyncio
import json
import os
import time
from typing import Any

import httpx
import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from wavvon import (
    ControlBehind,
    ControlledIdentity,
    DeviceAdded,
    DeviceDetached,
    DeviceDetachedError,
    DeviceEvent,
    DeviceKeyChanged,
    DeviceRemoved,
    DmErrorReason,
    HubError,
    HubUnavailableError,
    IdentityChanged,
    IdentityConflict,
    IdentityConflictError,
    NoHomeHubError,
    NoIdentityControlError,
    NotMasterError,
    WavvonClient,
    WavvonError,
    create_program_identity,
)
from wavvon import _crypto as c
from wavvon.control import ControlChain, control_record_signing_bytes, verify_control_chain
from wavvon.dm import verify_envelope
from wavvon.errors import ControlChainError
from wavvon.retry import RetryOptions
from wavvon.wire import (
    build_device_key_record,
    build_subkey_cert,
    public_hex,
    verify_device_idle_policy,
    verify_device_key_record,
    verify_home_hub_list,
    verify_revocation,
)

HUB = "http://hub.test"


class Device:
    def __init__(self, record: dict[str, Any]) -> None:
        self.record = record
        self.policy: dict[str, Any] | None = None
        self.retired: dict[str, Any] | None = None
        self.detached = False
        self.seen = 0


class DmHub:
    def __init__(self) -> None:
        self.canon: dict[str, str] = {}
        self.chains: dict[str, list[dict[str, Any]]] = {}
        self.desig: dict[str, Any] = {}
        self.devices: dict[str, dict[str, Device]] = {}
        self.revoked: list[str] = []
        self.convs: dict[str, list[str]] = {}
        self.msgs: dict[str, list[dict[str, Any]]] = {}
        self.next = 0
        self.left_out: list[str] = []
        self.transport = httpx.MockTransport(self.handle)

    def chain_of(self, identity_id: str) -> ControlChain | None:
        try:
            return verify_control_chain(identity_id, self.chains.get(identity_id) or [])
        except ControlChainError:
            return None

    def list_of(self, identity_id: str) -> dict[str, Any]:
        out: dict[str, Any] = {
            "devices": [],
            "retirements": [],
            "detached": [],
            "control": self.chains.get(identity_id) or [],
        }
        for d in self.devices.get(identity_id, {}).values():
            if d.retired is not None:
                out["retirements"].append(d.retired)
            elif d.detached:
                out["detached"].append({"record": d.record, "idle_policy": d.policy, "detached_at": 1})
            else:
                out["devices"].append({"record": d.record, "idle_policy": d.policy, "last_seen_at": d.seen})
        return out

    def live(self, identity_id: str) -> list[str]:
        return sorted(i for i, d in self.devices.get(identity_id, {}).items() if d.retired is None and not d.detached)

    def handle(self, req: httpx.Request) -> httpx.Response:
        path, method = req.url.path, req.method
        body: Any = json.loads(req.content) if req.content else None
        parts = path.strip("/").split("/")
        me = self.canon.get(req.headers.get("authorization", "").removeprefix("Bearer "), "")
        if path == "/info":
            caps = [
                "identity.control",
                "dms.devices",
                "voice.devicekeys",
                "dms.plaintext.v2",
                "dms.plaintext.signercert",
            ]
            return httpx.Response(200, json={"public_key": "aa", "capabilities": caps, "now": 5_000})
        if path == "/auth/challenge":
            return httpx.Response(200, json={"challenge": "00" * 32, "scheme": "tagged-v2"})
        if path == "/auth/verify":
            pk, canonical = body["public_key"], body["public_key"]
            cert = body.get("subkey_cert")
            if cert is not None:
                try:
                    chain = verify_control_chain(cert["identity_id"], body.get("control_chain") or [])
                    chain.verify_cert(cert)
                except ControlChainError:
                    return httpx.Response(401, json={"error": "bad cert"})
                if cert["subkey_pubkey"] != pk:
                    return httpx.Response(401, json={"error": "bad cert"})
                canonical = cert["identity_id"]
                if len(body["control_chain"]) > len(self.chains.get(canonical) or []):
                    self.chains[canonical] = body["control_chain"]
            self.canon[pk] = canonical
            return httpx.Response(200, json={"token": pk, "scope": "member", "canonical_pubkey": canonical})
        if parts[0] == "identity" and len(parts) == 3 and parts[2] == "control":
            try:
                verify_control_chain(parts[1], body)
            except ControlChainError as e:
                return httpx.Response(400, json={"error": str(e)})
            self.chains[parts[1]] = body
            return httpx.Response(200, json={})
        if parts[0] == "identity" and len(parts) == 3 and parts[2] == "designation":
            if method == "POST":
                held = self.chain_of(parts[1])
                if held is None:
                    return httpx.Response(409, json={"error": "no chain"})
                if not verify_home_hub_list(body, held):
                    return httpx.Response(400, json={"error": "bad list"})
                self.desig[parts[1]] = body
                return httpx.Response(200, json={})
            if parts[1] in self.desig:
                return httpx.Response(200, json=self.desig[parts[1]])
            return httpx.Response(404, json={"error": "not_found"})
        if parts[0] == "identity" and len(parts) == 3 and parts[2] == "revocations":
            if not verify_revocation(body, self.chain_of(parts[1])):
                return httpx.Response(400, json={"error": "bad revocation"})
            self.revoked.append(body["subkey_pubkey"])
            return httpx.Response(200, json={})
        if parts[0] == "identity" and len(parts) == 3 and parts[2] == "device-keys" and method == "PUT":
            rec = body["record"]
            if rec["identity_id"] != parts[1] or not verify_device_key_record(rec, self.chain_of(parts[1])):
                return httpx.Response(400, json={"error": "bad_record"})
            devs = self.devices.setdefault(rec["identity_id"], {})
            d = devs.get(rec["device_id"])
            if d is None:
                devs[rec["device_id"]] = Device(rec)
            elif d.retired is not None:
                return httpx.Response(409, json={"error": "device_retired"})
            elif d.detached:
                return httpx.Response(409, json={"error": "device_detached"})
            return httpx.Response(200, json={})
        if parts[0] == "identity" and len(parts) == 3 and parts[2] == "device-keys":
            if parts[1] not in self.devices:
                return httpx.Response(404, json={"error": "not_found"})
            return httpx.Response(200, json=self.list_of(parts[1]))
        if parts[0] == "identity" and len(parts) == 5 and parts[4] == "seen":
            dev = self.devices.get(parts[1], {}).get(parts[3])
            if dev is None:
                return httpx.Response(404, json={"error": "not_found"})
            if dev.detached:
                return httpx.Response(409, json={"error": "device_detached"})
            dev.seen = 100
            return httpx.Response(200, json={})
        if parts[0] == "identity" and len(parts) == 5 and parts[4] == "idle-policy":
            dev = self.devices.get(parts[1], {}).get(parts[3])
            if dev is None or not verify_device_idle_policy(body, self.chain_of(parts[1])):
                return httpx.Response(400, json={"error": "bad policy"})
            dev.policy = body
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
                verify_envelope(parts[1], env, me, self.chain_of(me))
            except Exception as e:
                return httpx.Response(400, json={"error": str(e)})
            slotted = [s["device_id"] for s in env["slots"]]
            left_out: list[str] = body.get("left_out_devices") or []
            want: list[str] = []
            live: list[str] = []
            lists: dict[str, Any] = {}
            for member in self.convs[parts[1]]:
                lists[member] = self.list_of(member)
                live += self.live(member)
                want += [i for i in self.live(member) if i != env["sender_device_id"]]
            if any(i not in live or i in slotted for i in left_out):
                return httpx.Response(400, json={"error": "left_out_devices"})
            self.left_out = left_out
            if sorted(slotted + left_out) != sorted(want):
                return httpx.Response(409, json={"error": "devices_changed", "masters": lists})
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


def linked_device(master: ControlledIdentity, label: str) -> ControlledIdentity:
    """Another device of master's identity, certified by its controller: what a
    person's second install looks like to a program."""
    ctrl, chain = master.master("link a device")
    k = Ed25519PrivateKey.generate()
    cert = build_subkey_cert(ctrl, chain.identity_id, chain.sequence, public_hex(k), label, int(time.time()))
    return ControlledIdentity(
        subkey=k, identity_id=chain.identity_id, device_label=label, cert=cert, chain=chain, controller=None
    )


def new_client(hub: DmHub, ident: ControlledIdentity) -> WavvonClient:
    return WavvonClient(HUB, identity=ident, transport=hub.transport, retry=RetryOptions(max_attempts=1))


async def client(hub: DmHub, ident: ControlledIdentity) -> WavvonClient:
    cl = new_client(hub, ident)
    if ident.is_master:
        await cl.devices().publish_home_hubs([HUB])
    else:
        await cl.login()
    await cl.devices().start()
    return cl


async def read(cl: WavvonClient, conv: str) -> dict[str, Any]:
    return {m.id: m for m in await cl.dms().messages(conv)}


async def test_nothing_names_a_home_hub_by_itself() -> None:
    hub = DmHub()
    ident = create_program_identity("bot")
    cl = new_client(hub, ident)
    with pytest.raises(NoHomeHubError):
        await cl.devices().ensure_published()
    with pytest.raises(NoHomeHubError):
        await cl.dms().send_text("conv-1", "hi")
    assert not hub.desig, "a home hub was designated without the program asking"
    # Voice needs no home hub: its record is signed and checked, never published.
    rec = await cl.devices().voice_record()
    assert rec["identity_id"] == ident.identity_id
    assert not hub.desig and not hub.devices, "the voice record published or designated something"
    lst, out = await cl.devices().publish_home_hubs([HUB + "/"])
    assert out.accepted == [HUB] and lst["sequence"] == 1 and lst["control_seq"] == 0
    assert await cl.devices().home_hubs() == [HUB]
    lst, _ = await cl.devices().publish_home_hubs([HUB])
    assert lst["sequence"] == 2
    # A device that is not the master cannot name home hubs.
    other = await client(hub, linked_device(ident, "phone"))
    with pytest.raises(NotMasterError):
        await other.devices().publish_home_hubs([HUB])
    # A bare key has no identity to name hubs for.
    bare = WavvonClient(HUB, seed=bytes(32), transport=hub.transport)
    with pytest.raises(NoIdentityControlError):
        await bare.devices().publish_home_hubs([HUB])
    with pytest.raises(ValueError):
        await cl.devices().publish_home_hubs([" "[:0]])
    for x in (cl, other, bare):
        x.devices().stop()
        await x.aclose()


async def test_login_seats_the_identity_id() -> None:
    hub = DmHub()
    ident = create_program_identity("bot")
    cl = new_client(hub, ident)
    session = await cl.login()
    assert session.canonical_pubkey == ident.identity_id
    assert hub.chains[ident.identity_id] == ident.control_chain
    await cl.aclose()


async def test_a_message_read_twice_at_the_same_moment_opens_both_times() -> None:
    """Both reads need the same message key, which is good for one."""
    hub = DmHub()

    async def answer_later(req: httpx.Request) -> httpx.Response:
        await asyncio.sleep(0)
        return hub.handle(req)

    hub.transport = httpx.MockTransport(answer_later)
    alice = await client(hub, create_program_identity("a"))
    bob_id = create_program_identity("b")
    bob = await client(hub, bob_id)
    conv = await alice.dms().create_conversation(bob_id.identity_id)
    await alice.dms().send_text(conv.id, "one")
    await alice.dms().send_text(conv.id, "two")
    for got in await asyncio.gather(*(bob.dms().messages(conv.id) for _ in range(3))):
        assert [m.content and m.content.content for m in got] == ["one", "two"], [m.error for m in got]


async def test_an_empty_device_list_is_not_kept() -> None:
    hub = DmHub()
    alice = await client(hub, create_program_identity("a"))
    bob_id = create_program_identity("b")
    await new_client(hub, bob_id).login()
    hub.devices[bob_id.identity_id] = {}
    assert (await alice.devices().list(bob_id.identity_id)).devices == []
    await client(hub, bob_id)
    assert len((await alice.devices().list(bob_id.identity_id)).devices) == 1


async def test_every_device_reads_and_writes_every_dm() -> None:
    hub = DmHub()
    alice_id = create_program_identity("alice-1")
    alice = await client(hub, alice_id)
    bob = await client(hub, create_program_identity("bob"))
    bob_id = bob.identity
    assert isinstance(bob_id, ControlledIdentity)

    conv = await alice.dms().create_conversation(bob_id.identity_id)
    first = await alice.dms().send_text(conv.id, "hello bob")
    assert (first.devices, first.stashed) == (1, True)
    assert (await read(bob, conv.id))[first.id].content.content == "hello bob"
    assert (await read(alice, conv.id))[first.id].content.content == "hello bob"

    # A second device of alice's identity, certified by her controller.
    bob_events: list[DeviceEvent] = []
    alice_events: list[DeviceEvent] = []
    bob.devices().on_event(bob_events.append)
    alice.devices().on_event(alice_events.append)
    alice2 = await client(hub, linked_device(alice_id, "alice-2"))
    early = (await read(alice2, conv.id))[first.id]
    assert early.error is not None and getattr(early.error, "reason", None) is DmErrorReason.NOT_FOR_THIS_DEVICE

    # Bob's cached list lacks alice-2: the hub refuses, Bob refreshes and seals again.
    reply = await bob.dms().send_text(conv.id, "hi both")
    assert reply.devices == 2
    assert any(isinstance(e, DeviceAdded) and e.record["label"] == "alice-2" and not e.own for e in bob_events)
    for cl in (alice, alice2):
        m = (await read(cl, conv.id))[reply.id]
        assert m.error is None and m.content.content == "hi both"

    # What one of alice's devices sends, the other reads.
    from_two = await alice2.dms().send_text(conv.id, "from my phone")
    assert from_two.devices == 2
    # The hub tells alice's master her list changed: reading it signs nothing.
    await alice.devices().handle_event({"type": "dm_devices_changed", "master": alice_id.identity_id})
    for cl in (alice, bob, alice2):
        m = (await read(cl, conv.id))[from_two.id]
        assert m.error is None and m.content.content == "from my phone"
    k2 = alice2.devices().own_key()
    alice2.devices().invalidate(alice_id.identity_id)
    assert await alice2.devices().idle_days() == 0, "an idle limit nobody asked for"
    await alice.devices().set_idle_days(k2.device_id, 90)
    alice2.devices().invalidate(alice_id.identity_id)
    assert await alice2.devices().idle_days() == 90
    await alice.devices().set_idle_days(k2.device_id, 30)
    own = alice.devices().own_key()
    with pytest.raises(Exception, match="never detached"):
        await alice.devices().set_idle_days(own.device_id, 30)
    with pytest.raises(NotMasterError):
        await alice2.devices().set_idle_days(own.device_id, 30)
    with pytest.raises(WavvonError, match="idle limit is 0"):
        await alice.devices().set_idle_days(k2.device_id, -1)
    # Read again: the ratchet key is spent, the kept copy answers.
    alice.dms()._plain.clear()
    assert (await read(alice, conv.id))[from_two.id].error is None

    # Alice-2 retires itself: senders stop wrapping for it.
    await alice2.devices().retire()
    await bob.devices().handle_event({"type": "dm_devices_changed", "master": alice_id.identity_id})
    last = await bob.dms().send_text(conv.id, "just you")
    assert last.devices == 1
    assert any(isinstance(e, DeviceRemoved) and e.label == "alice-2" for e in bob_events)
    for x in (alice, alice2, bob):
        x.devices().stop()
        await x.aclose()


async def test_a_plaintext_dm_carries_the_signer_cert() -> None:
    hub = DmHub()
    alice = await client(hub, create_program_identity("alice"))
    bob = await client(hub, create_program_identity("bob"))
    assert isinstance(bob.identity, ControlledIdentity)
    conv = await alice.dms().create_conversation(bob.identity.identity_id)
    sent: list[dict[str, Any]] = []
    inner = hub.handle

    def spy(req: httpx.Request) -> httpx.Response:
        if req.method == "POST" and req.url.path.endswith("/messages"):
            sent.append(json.loads(req.content))
            return httpx.Response(201, json={"id": sent[-1]["message_id"], "created_at": 1})
        return inner(req)

    hub.transport.handler = spy
    await alice.dms().send_plaintext(conv.id, "in the clear")
    assert alice.identity.cert == sent[0]["plaintext_signer_cert"]  # type: ignore[attr-defined]
    assert sent[0]["message_id"]
    # The hub's clock, not this machine's.
    assert sent[0]["created_at"] == 5_000
    for x in (alice, bob):
        x.devices().stop()
        await x.aclose()


async def test_the_callers_message_id_is_kept_and_its_refusal_reaches_the_caller() -> None:
    hub = DmHub()
    alice = await client(hub, create_program_identity("alice"))
    bob = await client(hub, create_program_identity("bob"))
    assert isinstance(bob.identity, ControlledIdentity)
    conv = await alice.dms().create_conversation(bob.identity.identity_id)
    mine = "0b9f3f0e-6d5c-4f0e-9a53-0d2f2f6f4a11"
    ids: list[str] = []
    inner = hub.handle

    def taken_once(req: httpx.Request) -> httpx.Response:
        if req.method == "POST" and req.url.path.endswith("/messages"):
            ids.append(json.loads(req.content)["encrypted_envelope"]["message_id"])
            if len(ids) in (2, 3):
                return httpx.Response(409, text="id_taken")
        return inner(req)

    hub.transport.handler = taken_once
    assert (await alice.dms().send_text(conv.id, "hi", id=mine)).id == mine
    with pytest.raises(HubError):
        await alice.dms().send_text(conv.id, "hi", id=mine)
    # Made here: another one is made and the message goes.
    await alice.dms().send_text(conv.id, "hello")
    assert ids[:2] == [mine, mine]
    assert len({*ids}) == 3
    for x in (alice, bob):
        x.devices().stop()
        await x.aclose()


async def test_a_message_whose_answer_was_lost_is_still_readable() -> None:
    hub = DmHub()
    alice = await client(hub, create_program_identity("alice"))
    bob = await client(hub, create_program_identity("bob"))
    assert isinstance(bob.identity, ControlledIdentity)
    conv = await alice.dms().create_conversation(bob.identity.identity_id)
    inner = hub.handle
    answer: list[tuple[int, str]] = [(502, "")]

    def lose(req: httpx.Request) -> httpx.Response:
        if req.method == "POST" and req.url.path.endswith("/messages") and answer:
            status, text = answer[0]
            if status == 502:
                inner(req)
            return httpx.Response(status, text=text)
        return inner(req)

    hub.transport.handler = lose
    with pytest.raises(HubUnavailableError):
        await alice.dms().send_text(conv.id, "did it go?")
    answer.clear()
    theirs = await bob.dms().send_text(conv.id, "from bob")
    # An id that belongs to somebody else's message does not show ours there.
    answer.append((409, "id_taken"))
    with pytest.raises(HubError):
        await alice.dms().send_text(conv.id, "mine", id=theirs.id)
    answer.clear()
    got = [m.content.content if m.content else None for m in await alice.dms().messages(conv.id)]
    assert got == ["did it go?", "from bob"]
    for x in (alice, bob):
        x.devices().stop()
        await x.aclose()


async def test_a_changed_key_blocks_only_that_device() -> None:
    hub = DmHub()
    alice_id = create_program_identity("alice-1")
    alice = await client(hub, alice_id)
    alice2_id = linked_device(alice_id, "alice-2")
    alice2 = await client(hub, alice2_id)
    bob = await client(hub, create_program_identity("bob"))
    ident = alice_id.identity_id
    conv = await bob.dms().create_conversation(ident)
    assert (await bob.dms().send_text(conv.id, "one")).devices == 2
    events: list[DeviceEvent] = []
    bob.devices().on_event(events.append)

    # The hub now serves alice-2's device id under another key, validly signed.
    k2 = alice2.devices().own_key()
    other = c.x25519_pub(os.urandom(32)).hex()
    hub.devices[ident][k2.device_id].record = build_device_key_record(
        alice2_id.device_key(), alice2_id.cert, k2.device_id, other, "alice-2", 9
    )

    lst = await bob.devices().list(ident, fresh=True)
    assert sum(d.blocked for d in lst.devices) == 1
    assert any(isinstance(e, DeviceKeyChanged) and e.device_id == k2.device_id for e in events)
    # Only that device is left out: the send still reaches alice-1, and the
    # blocked one is named so the hub accepts it (Wavvon-server#656).
    two = await bob.dms().send_text(conv.id, "two")
    assert two.devices == 1
    assert hub.left_out == [k2.device_id]
    m = (await read(alice, conv.id))[two.id]
    assert m.error is None and m.content.content == "two"
    bob.devices().accept_device_key(ident, k2.device_id)
    lst = await bob.devices().list(ident)
    assert not any(d.blocked for d in lst.devices)
    for x in (alice, alice2, bob):
        x.devices().stop()
        await x.aclose()


def transfer_of(ctrl: Ed25519PrivateKey, chain: ControlChain, issued_at: int, *carried: str) -> dict[str, Any]:
    """A transfer extending chain to a fresh controller, signed by the head's
    controller, carrying every subkey given."""
    head = chain.head
    r: dict[str, Any] = {
        "identity_id": chain.identity_id,
        "sequence": head["sequence"] + 1,
        "prev_hash": chain.head_hash,
        "kind": "transfer",
        "controller_pubkey": public_hex(Ed25519PrivateKey.generate()),
        "controller_subkey": head["controller_subkey"],
        "carried_subkeys": list(carried),
        "carried_records": [],
        "issued_at": issued_at,
        "evidence_hash": "",
        "signature": "",
    }
    r["signature"] = ctrl.sign(control_record_signing_bytes(r)).hex()
    return r


async def test_a_peer_chain_is_pinned_and_never_goes_back() -> None:
    hub = DmHub()
    alice_id = create_program_identity("alice")
    alice = await client(hub, alice_id)
    bob = await client(hub, create_program_identity("bob"))
    ident = alice_id.identity_id
    conv = await bob.dms().create_conversation(ident)
    await bob.dms().send_text(conv.id, "one")
    events: list[DeviceEvent] = []
    bob.devices().on_event(events.append)

    ctrl, chain = alice_id.master("test")
    genesis = chain.records
    subkey = alice_id.public_key

    # The chain advances by a transfer that keeps alice's device: a notice, no block.
    t1 = transfer_of(ctrl, chain, 1700000100, subkey)
    hub.chains[ident] = [*genesis, t1]
    await bob.devices().handle_event({"type": "identity_control_changed", "identity_id": ident, "sequence": 1})
    assert any(
        isinstance(e, IdentityChanged) and e.identity_id == ident and e.kind == "transfer" and e.sequence == 1
        for e in events
    )
    assert (await bob.dms().send_text(conv.id, "after the transfer")).devices == 1

    # A hub serving the old chain is behind: the pin holds.
    hub.chains[ident] = list(genesis)
    bob.devices().invalidate(ident)
    lst = await bob.devices().list(ident, fresh=True)
    assert lst.chain.sequence == 1
    assert any(
        isinstance(e, ControlBehind) and e.identity_id == ident and (e.pinned_sequence, e.served_sequence) == (1, 0)
        for e in events
    )

    # A second transfer off the same head: an identity conflict blocks the conversation.
    t2 = transfer_of(ctrl, chain, 1700000200, subkey)
    hub.chains[ident] = [*genesis, t2]
    bob.devices().invalidate(ident)
    with pytest.raises(IdentityConflictError) as e:
        await bob.dms().send_text(conv.id, "two")
    assert e.value.identity_id == ident
    assert any(isinstance(x, IdentityConflict) and x.identity_id == ident for x in events)
    assert isinstance(await bob.dms().peer_identity_conflict(conv), IdentityConflictError)
    # It stays blocked until the user accepts the head served now.
    with pytest.raises(IdentityConflictError):
        await bob.devices().list(ident, fresh=True)
    await bob.dms().accept_identity_head(ident)
    assert await bob.dms().peer_identity_conflict(conv) is None
    assert (await bob.dms().send_text(conv.id, "three")).devices == 1
    for x in (alice, bob):
        x.devices().stop()
        await x.aclose()


async def test_a_detached_master_device_publishes_again() -> None:
    hub = DmHub()
    bob_id = create_program_identity("bob")
    bob = await client(hub, bob_id)
    events: list[DeviceEvent] = []
    bob.devices().on_event(events.append)
    own = bob.devices().own_key()
    hub.devices[bob_id.identity_id][own.device_id].detached = True
    with pytest.raises(DeviceDetachedError) as e:
        await bob.devices().seen()
    assert e.value.device_id == own.device_id and not e.value.must_relink
    assert any(isinstance(x, DeviceDetached) for x in events)
    assert hub.devices[bob_id.identity_id][own.device_id].retired is None, "retired without being asked"
    assert bob.devices().own_key().device_id == own.device_id, "key deleted without being asked"
    await bob.devices().retire()
    # It publishes a fresh device on its next use.
    again = await bob.devices().start()
    assert again["device_id"] != own.device_id
    bob.devices().stop()
    await bob.aclose()


async def test_the_master_revokes_nothing_on_its_own() -> None:
    hub = DmHub()
    alice_id = create_program_identity("alice")
    alice = await client(hub, alice_id)
    phone_id = linked_device(alice_id, "phone")
    phone = await client(hub, phone_id)
    events: list[DeviceEvent] = []
    alice.devices().on_event(events.append)
    k = phone.devices().own_key()
    hub.devices[alice_id.identity_id][k.device_id].detached = True
    lst = await alice.devices().list(alice_id.identity_id, fresh=True)
    assert any(d.record["device_id"] == k.device_id for d in lst.detached)
    assert hub.revoked == [], "revoked on its own"
    await alice.devices().unlink(phone_id.public_key)
    assert hub.revoked == [phone_id.public_key]
    with pytest.raises(NotMasterError):
        await phone.devices().unlink(alice_id.public_key)
    # A linked device that is detached must be linked again.
    with pytest.raises(DeviceDetachedError) as e:
        await phone.devices().seen()
    assert e.value.must_relink
    for x in (alice, phone):
        x.devices().stop()
        await x.aclose()
