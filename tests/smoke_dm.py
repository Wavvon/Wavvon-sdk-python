"""Smoke test of E2E DMs against ONE real hub with fresh program identities
(identity-control.md): login with a cert and a control chain (the hub seats
the identity id), the home hub named explicitly (and nothing published
without one), device publication, envelope v3 (round trip, reply, ratchet
step, history re-read), the peer's chain pinned, a second install from the
same key file that reads and writes the conversation, a refused send to a
peer with no device, and an explicit plaintext DM signed by the device subkey
with its cert. Not collected by pytest.

    WAVVON_SMOKE_HUB     hub URL
    WAVVON_SMOKE_SEED    seed (64 hex) of a hub owner, a bare key that mints the invites (default 5a repeated)

Every assertion needs a decrypted message, never a roster row.
"""

from __future__ import annotations

import asyncio
import os
import sys

from wavvon import (
    ControlledIdentity,
    DmMessage,
    NoHomeHubError,
    RecipientHasNoDevicesError,
    WavvonClient,
    create_program_identity,
    load_identity,
)


def step(s: str) -> None:
    print(f"smoke-dm: {s}", flush=True)


async def joined(hub: str, owner: WavvonClient, label: str, home_hub: bool) -> WavvonClient:
    """A fresh program identity admitted by an invite bound to its identity
    id. With `home_hub` it then names this hub as its home hub, as a program
    does before its first DM; nothing names one otherwise."""
    ident = create_program_identity(label)
    invite = await owner.json_call("POST", "/invites", json={"bound_pubkey": ident.identity_id})
    client = WavvonClient(hub, identity=ident, invite_code=invite["code"])
    session = await client.login()
    assert session.canonical_pubkey == ident.identity_id, f"the hub seated {session.canonical_pubkey}"
    if home_hub:
        await client.devices().publish_home_hubs([hub])
    return client


def texts(msgs: list[DmMessage], sender: str = "") -> list[str]:
    out = []
    for m in msgs:
        if sender and m.sender != sender:
            continue
        if m.error is not None:
            raise AssertionError(f"could not read {m.id}: {m.error!r}")
        out.append(m.content.content)
    return out


def expect(what: str, got: list[str], *want: str) -> None:
    for w in want:
        assert w in got, f"{what}: {w!r} not in {got!r}"


async def main() -> int:
    hub = os.environ["WAVVON_SMOKE_HUB"]
    owner = WavvonClient(hub, seed=os.environ.get("WAVVON_SMOKE_SEED", "5a" * 32))
    a = await joined(hub, owner, "A", True)
    b = await joined(hub, owner, "B", True)
    # C names no home hub: it can publish nothing, and nothing names one for it.
    c = await joined(hub, owner, "C", False)
    a_id, b_id, c_id = (x.devices().own_identity() for x in (a, b, c))
    step(f"joined A {a_id[:8]}, B {b_id[:8]}, C {c_id[:8]}")
    try:
        for probe in (c.devices().ensure_published(), c.devices().home_hubs()):
            try:
                await probe
            except NoHomeHubError:
                continue
            raise AssertionError("C has a home hub it never named")
        step("no home hub named: nothing published, nothing chosen")

        for x in (a, b):
            await x.devices().start()
        da, db = a.dms(), b.dms()

        # C has published no device: encrypting to it is refused, never downgraded.
        to_c = await da.create_conversation(c_id)
        try:
            await da.send_text(to_c.id, "secret")
        except RecipientHasNoDevicesError:
            pass
        else:
            raise AssertionError("a send to an identity with no device went out")
        assert not await da.messages(to_c.id), "a refused send left a message"
        step("no device: refused, nothing sent")

        conv = (await da.create_conversation(b_id)).id
        await da.send_text(conv, "hello B")
        await da.send_text(conv, "second")
        got = await db.poll(conv)
        expect("B reads A", texts(got), "hello B", "second")
        assert all(m.encrypted for m in got), "a DM arrived in the clear"
        await db.send_text(conv, "hi A")
        expect("A reads B", texts(await da.poll(conv), b_id), "hi A")
        await da.send_text(conv, "third, after the reply")
        expect("B reads A after the ratchet step", texts(await db.poll(conv), a_id), "third, after the reply")
        readable = sum(m.error is None for m in await db.messages(conv))
        assert readable >= 3, f"history re-read lost messages: {readable} readable"
        step("1:1 double ratchet: round trip, reply, ratchet step, re-read")

        # B pinned A's control chain while reading A's devices.
        pinned = b.devices().pinned_chain(a_id)
        assert pinned is not None and pinned.sequence == 0
        assert pinned.head_hash == a.devices().own_chain().head_hash
        step("A's control chain pinned by B at sequence 0")

        # A second install of A from the same key file, with a state store of
        # its own: another device of the same identity.
        assert isinstance(a.identity, ControlledIdentity)
        a2 = WavvonClient(hub, identity=load_identity(a.identity.key_file()), device_label="second")
        try:
            await a2.devices().start()
            da2 = a2.dms()
            await da2.skip_existing(conv)
            # The hub refuses B's stale list (409 devices_changed); B seals again.
            sent = await db.send_text(conv, "to both of A")
            assert sent.devices == 2, f"sealed by B to {sent.devices} devices, want the two of A"
            for d in (da, da2):
                expect("each device of A reads B", texts(await d.poll(conv), b_id), "to both of A")
            await da2.send_text(conv, "from A's second device")
            a.devices().invalidate(a_id)
            for d in (db, da):
                expect(
                    "B and A's first device read A's second", texts(await d.poll(conv), a_id), "from A's second device"
                )
            step("multi-device: a second install reads and writes, the stale list is refreshed")
        finally:
            a2.devices().stop()
            await a2.aclose()

        clear = await da.send_plaintext(conv, "explicit plaintext")
        row = next((m for m in await db.messages(conv) if m.id == clear.id), None)
        assert row is not None, "the plaintext row is missing"
        assert not row.encrypted and row.error is None and row.content.content == "explicit plaintext", row
        step("explicit plaintext is a separate call, signed by the device with its cert")
        print("DM SMOKE OK")
        return 0
    finally:
        for x in (a, b, c):
            x.devices().stop()
        for x in (a, b, c, owner):
            await x.aclose()


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
