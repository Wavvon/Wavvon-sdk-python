"""Smoke test against a real hub, through the public API only. Not collected
by pytest: it needs a hub. scripts/smoke_local.py boots one and runs this.

    WAVVON_SMOKE_HUB            hub URL, e.g. http://localhost:3600
    WAVVON_SMOKE_INVITE         an invite whose role grants apps.register
    WAVVON_SMOKE_CHANNEL        optional channel id; default: the first text channel
    WAVVON_SMOKE_WEBHOOK_HOST   host the hub can reach this process at (default localhost)

Authenticates as a fresh program identity (with its cert and control chain, so
the hub seats the identity id), names this hub as its home hub, posts a message, registers a slash command,
invokes it, checks that the verified invocation's reply lands in the channel,
polls the message back from GET /me/events, and (on a hub with apps.needs)
declares permission needs and reads them back.
"""

from __future__ import annotations

import asyncio
import os
import secrets
import socket
import sys
import time
from collections.abc import Callable
from typing import Any

import uvicorn

from wavvon import (
    AppNeedStatus,
    AppResponse,
    HubError,
    MessageEvent,
    NoHomeHubError,
    RetryInfo,
    RetryOptions,
    SlashInvocation,
    UnknownEvent,
    WavvonClient,
    create_dispatch_handler,
    create_program_identity,
    ok,
    to_asgi,
)
from wavvon.rest.api.channels import list_channels
from wavvon.rest.api.messages import create_channel_message
from wavvon.rest.models.create_channel_message_body import CreateChannelMessageBody
from wavvon.rest.types import UNSET


def step(s: str) -> None:
    print(f"smoke: {s}", flush=True)


def report_retry(i: RetryInfo) -> None:
    step(f"retrying after {i.status or 'network error'} (attempt {i.attempt})")


async def wait_until(pred: Callable[[], Any], what: str) -> Any:
    deadline = time.monotonic() + 10.0
    while time.monotonic() < deadline:
        hit = pred()
        if hit:
            return hit
        await asyncio.sleep(0.05)
    raise TimeoutError(f"timed out waiting for {what}")


async def main() -> None:
    hub_url = os.environ.get("WAVVON_SMOKE_HUB")
    invite = os.environ.get("WAVVON_SMOKE_INVITE")
    if not hub_url or not invite:
        print("set WAVVON_SMOKE_HUB and WAVVON_SMOKE_INVITE", file=sys.stderr)
        sys.exit(2)

    ident = create_program_identity("sdk smoke")
    async with WavvonClient(
        hub_url, identity=ident, invite_code=invite, retry=RetryOptions(on_retry=report_retry)
    ) as client:
        session = await client.login()
        step(f"authenticated as {session.canonical_pubkey} ({session.scope})")
        assert session.canonical_pubkey == ident.identity_id, "the hub did not seat the identity id"
        await client.require_capability("identity.control")
        try:
            await client.devices().home_hubs()
        except NoHomeHubError:
            pass
        else:
            raise AssertionError("a home hub the program never named")
        await client.devices().publish_home_hubs([hub_url])
        assert await client.devices().home_hubs() == [hub_url.rstrip("/")]
        step("home hub named explicitly, read back under the control chain")
        await client.require_capability("apps.register")
        await client.require_capability("webhooks.signedtimestamp")
        info = await client.info()

        invocations: list[SlashInvocation] = []

        def on_slash(inv: SlashInvocation) -> AppResponse:
            invocations.append(inv)
            return {"reply": {"body": f"pong: {inv['args_raw']}"}}

        app = to_asgi(create_dispatch_handler(hub_public_key=info["public_key"], on_slash_command=on_slash))
        sock = socket.socket()
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        server = uvicorn.Server(uvicorn.Config(app, log_level="warning"))
        serving = asyncio.create_task(server.serve(sockets=[sock]))
        webhook_url = f"http://{os.environ.get('WAVVON_SMOKE_WEBHOOK_HOST', 'localhost')}:{port}/hook"

        await client.set_app_profile(
            {"name": "SDK smoke", "description": "wavvon-sdk smoke test", "webhook_url": webhook_url}
        )
        # A command name belongs to one app per hub, so a fixed one collides with
        # an earlier run's identity on a hub that is reused between runs.
        command = f"sdksmoke{secrets.token_hex(3)}"
        await client.set_app_commands([{"name": command, "description": "Answers pong", "cooldown_seconds": 0}])
        step(f"registered /{command} -> {webhook_url}")

        # After the profile, so the hub treats this socket as an app's.
        stream = client.connect()
        seen: list[dict[str, Any]] = []
        unknown: set[str] = set()

        def on_message(e: MessageEvent) -> None:
            seen.append(dict(e["message"]))

        def on_unknown(e: UnknownEvent) -> None:
            unknown.add(e["raw_type"])

        stream.on("message", on_message)
        stream.on("unknown", on_unknown)
        await wait_until(lambda: stream.state == "open", "the socket")
        step("socket open")

        channel_id = os.environ.get("WAVVON_SMOKE_CHANNEL")
        if not channel_id:
            channels = ok(await list_channels.asyncio_detailed(client=client.rest))
            channel_id = next(
                (
                    c.id
                    for c in channels
                    if not c.is_category and isinstance(c.id, str) and c.channel_type in (UNSET, "text")
                ),
                None,
            )
            if not channel_id:
                raise AssertionError("no text channel to post in")
        await client.set_app_subscriptions([{"event": "message.created", "channels": [channel_id]}])

        text = f"hello from wavvon-sdk {time.time()}"
        body = CreateChannelMessageBody(content=text)
        ok(await create_channel_message.asyncio_detailed(channel_id, client=client.rest, body=body))
        await wait_until(lambda: any(m.get("content") == text for m in seen), "our own message over the socket")
        step("posted a message and saw it come back")

        body = CreateChannelMessageBody(content=f"/{command} ping")
        ok(await create_channel_message.asyncio_detailed(channel_id, client=client.rest, body=body))
        reply = await wait_until(
            lambda: next((m for m in seen if m.get("content") == "pong: ping"), None), "the slash command reply"
        )
        inv = invocations[0] if invocations else None
        if not inv or inv["command"] != command or inv["args_raw"] != "ping":
            raise AssertionError(f"odd invocation {inv}")
        if reply.get("sender") != session.canonical_pubkey:
            raise AssertionError(f"reply sent by {reply.get('sender')}")
        step("verified the invocation and the reply landed")

        polled = await client.poll_events()
        ours = next(
            (e for e in polled if e["event"] == "message.created" and e["payload"].get("content") == text), None
        )
        if not ours:
            raise AssertionError(f"polling did not return our message: {[e['event'] for e in polled]}")
        last = polled[-1]["seq"]
        if any(e["seq"] <= last for e in await client.poll_events(cursor=last)):
            raise AssertionError("the cursor did not page forward")
        step(f"polled {len(polled)} events, ours at seq {ours['seq']}")

        if await client.has_capability("apps.needs"):
            profile = {"name": "SDK smoke", "description": "wavvon-sdk smoke test", "webhook_url": webhook_url}
            needs = [{"permission": "messages.send"}, {"permission": "messages.manage", "channel_id": channel_id}]
            await client.set_app_profile({**profile, "needs": needs})

            async def read_needs() -> list[AppNeedStatus]:
                registration = await client.get_app_registration()
                if registration is None or "needs" not in registration:
                    raise AssertionError(f"GET /me/app returned no needs: {registration}")
                return registration["needs"]

            declared = await read_needs()
            if not declared:
                raise AssertionError("GET /me/app returned an empty needs list")
            shape = [(n["permission"], n.get("channel_id")) for n in declared]
            if shape != [("messages.send", None), ("messages.manage", channel_id)]:
                raise AssertionError(f"needs read back as {declared}")
            if any(not isinstance(n.get("held"), bool) for n in declared):
                raise AssertionError(f"held missing in {declared}")
            if declared[1]["held"]:
                raise AssertionError("messages.manage reported held: the declaration must grant nothing")
            await client.set_app_profile(profile)
            if len(await read_needs()) != 2:
                raise AssertionError("omitting needs did not keep them")
            try:
                await client.set_app_profile({**profile, "needs": [{"permission": "no.such.permission"}]})
                raise AssertionError("an unknown permission was accepted")
            except HubError as e:
                if e.status != 400:
                    raise AssertionError(f"unknown permission answered {e.status}") from e
            await client.set_app_profile({**profile, "needs": []})
            if await read_needs():
                raise AssertionError("needs: [] did not clear them")
            held = ", ".join(f"{n['permission']} held={n['held']}" for n in declared)
            step(f"declared needs and read them back ({held})")
        else:
            step("hub lacks apps.needs: needs not declared")

        if unknown:
            step(f"frames this SDK does not model (delivered as unknown): {', '.join(sorted(unknown))}")
        await stream.close()
        server.should_exit = True
        await serving
    step("PASSED")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"smoke: FAILED: {e!r}", file=sys.stderr)
        raise
