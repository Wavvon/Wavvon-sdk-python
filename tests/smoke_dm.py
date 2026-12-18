"""Smoke test of E2E DMs against ONE real hub and the Rust SDK's `dm_echo`
example as the peer, plus a second install of the Python account (envelope
v3 to every device of both sides). Not collected by pytest.

    WAVVON_SMOKE_HUB     hub URL
    WAVVON_SMOKE_SEED    seed (64 hex) of a hub owner, which mints the invites (default 5a repeated)
    WAVVON_RUST_DM_ECHO  path to the built `dm_echo` example of Wavvon-sdk-rust

Every assertion needs a decrypted message, never a roster row.
"""

from __future__ import annotations

import asyncio
import os
import secrets
import subprocess
import sys
import time
from collections.abc import Awaitable, Callable
from typing import Any

from wavvon import RecipientHasNoDevicesError, WavvonClient, identity_from_seed


def step(s: str) -> None:
    print(f"smoke-dm: {s}", flush=True)


async def joined(hub: str, owner: WavvonClient, seed: str | None = None) -> tuple[WavvonClient, str]:
    seed = seed or secrets.token_hex(32)
    pub = identity_from_seed(seed).public_key
    invite = await owner.json_call("POST", "/invites", json={"bound_pubkey": pub})
    client = WavvonClient(hub, seed=seed, invite_code=invite["code"])
    await client.login()
    await client.devices().start()
    return client, invite["code"]


async def until(what: str, probe: Callable[[], Awaitable[Any]], seconds: float = 30.0) -> Any:
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        hit = await probe()
        if hit:
            return hit
        await asyncio.sleep(0.3)
    raise TimeoutError(f"timed out waiting for {what}")


READ: dict[tuple[int, str], list[str]] = {}


def poller(client: WavvonClient, conv: str, want: str) -> Callable[[], Awaitable[bool]]:
    """Poll hands each message out once, so what was read is kept per client and conversation."""
    seen = READ.setdefault((id(client), conv), [])

    async def probe() -> bool:
        for m in await client.dms().poll(conv):
            if m.sender == client.canonical_pubkey:
                continue
            if m.error is not None:
                raise AssertionError(f"could not read {m.id}: {m.error!r}")
            seen.append(m.content.content)
        return want in seen

    return probe


async def main() -> int:
    hub = os.environ["WAVVON_SMOKE_HUB"]
    echo_bin = os.environ["WAVVON_RUST_DM_ECHO"]
    owner = WavvonClient(hub, seed=os.environ.get("WAVVON_SMOKE_SEED", "5a" * 32))
    me_seed = secrets.token_hex(32)
    me, _ = await joined(hub, owner, me_seed)
    echo_seed = secrets.token_hex(32)
    echo_pub = identity_from_seed(echo_seed).public_key
    invite = await owner.json_call("POST", "/invites", json={"bound_pubkey": echo_pub})
    echo = subprocess.Popen(  # noqa: ASYNC220
        [echo_bin],
        env={**os.environ, "WAVVON_HUB": hub, "WAVVON_SEED": echo_seed, "WAVVON_INVITE": invite["code"]},
    )
    try:
        step(f"python {me.identity.public_key[:8]}, rust echo {echo_pub[:8]}")
        await until("the Rust program's device", lambda: _has_devices(me, echo_pub))

        dms = me.dms()
        conv = (await dms.create_conversation(echo_pub)).id
        for i in range(3):
            sent = await dms.send_text(conv, f"hello {i}")
            await until(f"echo of hello {i}", poller(me, conv, f"echo: hello {i}"))
            assert sent.id
        step("1:1: three messages out, three echoes decrypted (ratchet stepped both ways)")

        # A second install of the same account: the echo's cached list lacks it,
        # so the hub refuses the echo (409 devices_changed) until it seals again.
        second = WavvonClient(hub, seed=me_seed, device_label="second")
        await second.login()
        await second.devices().start()
        await second.dms().skip_existing(conv)
        await dms.send_text(conv, "to both")
        await until("echo of to both on the first install", poller(me, conv, "echo: to both"))
        await until("echo of to both on the second install", poller(second, conv, "echo: to both"))
        sent = await second.dms().send_text(conv, "from the second install")
        assert sent.devices == 2, sent
        await until("echo of the second install", poller(me, conv, "echo: from the second install"))
        await second.aclose()
        step("multi-device: a second install of the account reads and writes the conversation")

        refused = await dms.send_plaintext(conv, "explicit plaintext")
        assert refused.id
        step("explicit plaintext is a separate call and was accepted")
        print("DM SMOKE OK")
        return 0
    finally:
        echo.kill()
        echo.wait()
        for c in (me, owner):
            await c.aclose()


async def _has_devices(client: WavvonClient, pub: str) -> bool:
    try:
        await client.devices().list(pub, fresh=True)
    except RecipientHasNoDevicesError:
        return False
    return True


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
