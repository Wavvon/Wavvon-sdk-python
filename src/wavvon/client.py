from __future__ import annotations

import asyncio
import json
import re
from collections.abc import Callable, Mapping, Sequence
from dataclasses import replace
from typing import TYPE_CHECKING, Any, Literal, NotRequired, TypedDict, TypeVar, cast
from urllib.parse import quote

import attrs
import httpx

from .auth import Identity, Session, authenticate, identity_from_seed
from .devices import Devices
from .dm import Dms
from .errors import HubError, ReplayUnavailableError, UnsupportedByHubError
from .events import EventStream, HubEvent, WebSocketConnect
from .rest.api.apps import (
    list_me_events,
    set_me_app_commands,
    set_me_app_subscriptions,
)
from .rest.api.web_socket import create_ws_ticket
from .rest.client import Client as RestClient
from .rest.models.app_command_def import AppCommandDef
from .rest.models.app_need import AppNeed as AppNeed
from .rest.models.app_subscription import AppSubscription as AppSubscription
from .rest.models.create_ws_ticket_response_200 import CreateWsTicketResponse200
from .rest.models.set_me_app_commands_body import SetMeAppCommandsBody
from .rest.models.set_me_app_profile_body import SetMeAppProfileBody
from .rest.models.set_me_app_subscriptions_body import SetMeAppSubscriptionsBody
from .rest.types import UNSET, Response
from .retry import RetryOptions, fetch_with_retry, repeats_after_loss
from .store import MemoryStore, StateStore

if TYPE_CHECKING:
    from .voice import Voice

AppProfile = SetMeAppProfileBody
AppCommand = AppCommandDef

SessionState = Literal["signed-out", "authenticating", "ready"]

T = TypeVar("T")


class AppNeedStatus(TypedDict):
    """A declared need as the hub reports it back, with whether the program
    already holds it (in that channel, for a channel-scoped one)."""

    permission: str
    held: bool
    channel_id: NotRequired[str]
    channel_name: NotRequired[str]


class AppRegistration(TypedDict):
    """GET /me/app, kept as the hub's JSON. `needs` is absent on a hub without
    the `apps.needs` capability, which the generated model would refuse."""

    pubkey: str
    name: str
    commands: list[dict[str, Any]]
    avatar_url: NotRequired[str]
    description: NotRequired[str]
    webhook_url: NotRequired[str]
    homepage_url: NotRequired[str]
    needs: NotRequired[list[AppNeedStatus]]


class HubInfo(TypedDict, total=False):
    """GET /info. Kept as the hub's own JSON: a generated model would refuse an
    enum value this SDK does not know yet."""

    name: str
    icon: str | None
    public_key: str
    version: str
    capabilities: list[str]
    canonical_url: str
    invite_only: bool
    farm_url: str | None
    now: int


class _AuthedTransport(httpx.AsyncBaseTransport):
    """Adds the bearer, retries transient failures and re-authenticates once on 401."""

    def __init__(self, client: WavvonClient, inner: httpx.AsyncBaseTransport) -> None:
        self._client = client
        self._inner = inner

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        body = await request.aread()

        async def send(token: str) -> httpx.Response:
            async def attempt() -> httpx.Response:
                req = httpx.Request(
                    request.method, request.url, headers=request.headers, content=body, extensions=request.extensions
                )
                req.headers["Authorization"] = f"Bearer {token}"
                res = await self._inner.handle_async_request(req)
                await res.aread()
                return res

            return await fetch_with_retry(
                attempt, self._client._retry, repeat_after_loss=repeats_after_loss(request.method)
            )

        session = await self._client.login()
        res = await send(session.token)
        if res.status_code != 401:
            return res
        await res.aclose()
        return await send((await self._client._relogin(session.token)).token)

    async def aclose(self) -> None:
        pass  # the inner transport belongs to WavvonClient._plain


def ok(result: Response[T]) -> T:
    """Generated-call result -> parsed body, or a HubError carrying the hub's own
    words. Where the spec gives a response no schema, the decoded JSON body."""
    if result.status_code >= 300:
        raise HubError(int(result.status_code), result.content.decode("utf-8", "replace"))
    if result.parsed is None and result.content:
        try:
            return cast(T, json.loads(result.content))
        except ValueError:
            pass
    return cast(T, result.parsed)


class WavvonClient:
    """A program's connection to one hub: a session that renews itself, the
    generated REST client (`rest`), capability checks, app registration and
    the event stream. Use as `async with WavvonClient(...) as client:`.

    `identity` is a program identity (`create_program_identity`,
    `load_identity`): it signs in as its identity id and can hold devices,
    E2E DMs and voice keys. `seed` is a bare 32-byte Ed25519 key (hex or
    bytes) that signs in as itself and has none of those. Neither is ever
    sent anywhere. `invite_code` admits the program on an invite_only hub.
    `certifications` are presented at every login (see `authenticate`).
    `device_label` names this install's device record (default: the
    identity's device label). `transport` and `ws_connect` are seams for
    tests and custom networking."""

    def __init__(
        self,
        hub_url: str,
        *,
        seed: str | bytes | None = None,
        identity: Identity | None = None,
        invite_code: str | None = None,
        certifications: list[Any] | None = None,
        retry: RetryOptions | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
        ws_connect: WebSocketConnect | None = None,
        store: StateStore | None = None,
        device_label: str = "",
    ) -> None:
        self.hub_url = hub_url.rstrip("/")
        if identity is not None:
            self.identity = identity
        elif seed is not None:
            self.identity = identity_from_seed(seed)
        else:
            raise ValueError("WavvonClient needs a seed or an identity")
        self._invite_code = invite_code
        self._certifications = certifications
        self.store: StateStore = store or MemoryStore()
        """This install's device key, the pins, the DM ratchet sessions and the
        plaintext already read. In memory by default; pass `store` to keep them
        across restarts."""
        self.device_label = device_label
        self._devices: Devices | None = None
        self._dms: Dms | None = None
        self._retry = retry
        self._transport = transport or httpx.AsyncHTTPTransport()
        self._ws_connect = ws_connect
        self._session: Session | None = None
        self._logging_in: asyncio.Future[Session] | None = None
        self._info: HubInfo | None = None
        self._state: SessionState = "signed-out"
        self._state_handlers: list[Callable[[SessionState], None]] = []
        self._plain = httpx.AsyncClient(base_url=self.hub_url, transport=self._transport, timeout=None)
        self.rest = RestClient(base_url=self.hub_url)
        """Typed REST client generated from openapi.yaml; pass it as `client=`
        to any function under `wavvon.api`. Bearer, retry and re-auth are built in."""
        self.rest.set_async_httpx_client(
            httpx.AsyncClient(base_url=self.hub_url, transport=_AuthedTransport(self, self._transport), timeout=None)
        )

    async def __aenter__(self) -> WavvonClient:
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        await self.rest.get_async_httpx_client().aclose()
        await self._plain.aclose()

    @property
    def state(self) -> SessionState:
        return self._state

    def on_state_change(self, fn: Callable[[SessionState], None]) -> Callable[[], None]:
        """ "authenticating" after a dead session is the reconnecting state of REST."""
        self._state_handlers.append(fn)
        return lambda: self._state_handlers.remove(fn)

    @property
    def canonical_pubkey(self) -> str | None:
        """The identity the hub attributes this program's actions to."""
        return self._session.canonical_pubkey if self._session else None

    async def login(self) -> Session:
        """The current session, logging in if there is none."""
        return self._session or await self._relogin(None)

    async def _relogin(self, stale_token: str | None) -> Session:
        # Someone else already replaced the token this caller saw fail.
        if self._session and self._session.token != stale_token:
            return self._session
        if self._logging_in is None:
            self._logging_in = asyncio.ensure_future(self._do_login())
        return await asyncio.shield(self._logging_in)

    async def _do_login(self) -> Session:
        self._set_state("authenticating")
        try:
            self._session = await authenticate(
                self.hub_url,
                self.identity,
                invite_code=self._invite_code,
                certifications=self._certifications,
                retry=self._retry,
                http=self._plain,
            )
            self._set_state("ready")
            return self._session
        except BaseException:
            self._session = None
            self._set_state("signed-out")
            raise
        finally:
            self._logging_in = None

    def _set_state(self, s: SessionState) -> None:
        if s == self._state:
            return
        self._state = s
        for fn in list(self._state_handlers):
            fn(s)

    async def info(self, refresh: bool = False) -> HubInfo:
        """GET /info, cached; `refresh` re-reads it."""
        if self._info is None or refresh:
            res = await fetch_with_retry(lambda: self._plain.get("/info"), self._retry)
            if res.status_code >= 300:
                raise HubError(res.status_code, res.text)
            self._info = cast(HubInfo, res.json())
        return self._info

    async def has_capability(self, name: str) -> bool:
        """Whether the hub advertises `name`. Capabilities, never versions."""
        return name in ((await self.info()).get("capabilities") or [])

    async def require_capability(self, name: str) -> None:
        """Raises UnsupportedByHubError unless the hub advertises `name`."""
        if not await self.has_capability(name):
            raise UnsupportedByHubError(name)

    # ---- app registration (apps.md §2), gated on `apps.register` ----

    async def set_app_profile(self, profile: AppProfile | Mapping[str, Any]) -> None:
        """Register or replace this identity's app profile. Do it before `connect()`.

        `needs` declares the permissions the program needs, so an admin sees what
        is missing; it grants nothing. Omitted keeps the stored list, `[]` clears
        it. On a hub without `apps.needs` the field is left out and the rest of
        the profile is still registered."""
        await self.require_capability("apps.register")
        body = profile if isinstance(profile, AppProfile) else AppProfile.from_dict(profile)
        if body.needs is not UNSET and not await self.has_capability("apps.needs"):
            body = attrs.evolve(body, needs=UNSET)
        # Not the generated call: it parses the answer as an AppRegistration that
        # requires `needs`, which an older hub does not send.
        await self.json_call("PUT", "/me/app/profile", json=body.to_dict())

    async def get_app_registration(self) -> AppRegistration | None:
        """This identity's app profile and commands (GET /me/app), or None when
        none is registered."""
        await self.require_capability("apps.register")
        try:
            return cast(AppRegistration, await self.json_call("GET", "/me/app"))
        except HubError as e:
            if e.status == 404:
                return None
            raise

    async def set_app_commands(self, commands: Sequence[AppCommand | Mapping[str, Any]]) -> None:
        await self.require_capability("apps.register")
        items = [c if isinstance(c, AppCommand) else AppCommand.from_dict(c) for c in commands]
        ok(await set_me_app_commands.asyncio_detailed(client=self.rest, body=SetMeAppCommandsBody(commands=items)))

    async def set_app_subscriptions(self, subscriptions: Sequence[AppSubscription | Mapping[str, Any]]) -> None:
        """A `message.*` subscription must name its channels."""
        await self.require_capability("apps.register")
        items = [s if isinstance(s, AppSubscription) else AppSubscription.from_dict(s) for s in subscriptions]
        body = SetMeAppSubscriptionsBody(subscriptions=items)
        ok(await set_me_app_subscriptions.asyncio_detailed(client=self.rest, body=body))

    # ---- E2E: devices, DMs ----

    async def json_call(
        self, method: str, path: str, *, params: Mapping[str, Any] | None = None, json: Any = None
    ) -> Any:
        """One authenticated request (bearer, retry and re-login as for every call).
        A 2xx answer is returned decoded (None when empty); a 4xx other than 429
        is HubError; an exhausted retry budget is HubUnavailableError."""
        res = await self.rest.get_async_httpx_client().request(method, path, params=params, json=json)
        if res.status_code >= 300:
            raise HubError(res.status_code, res.text)
        return res.json() if res.content else None

    async def hub_call(self, hub: str, method: str, path: str, *, json: Any = None, quick: bool = False) -> Any:
        """One unauthenticated request to any hub (a home hub of this program or
        of a peer), with the same retry rules; `quick` gives up after two
        attempts. A 2xx answer is returned decoded (None when empty); a 4xx
        other than 429 is HubError."""
        retry = self._retry or RetryOptions()
        if quick:
            retry = replace(retry, max_attempts=min(retry.max_attempts, 2))
        url = hub.rstrip("/") + path

        async def attempt() -> httpx.Response:
            return await self._plain.request(method, url, json=json)

        res = await fetch_with_retry(attempt, retry)
        if res.status_code >= 300:
            raise HubError(res.status_code, res.text)
        return res.json() if res.content else None

    async def join_voice(
        self, channel_id: str, *, pcm: bool = False, music: bool = False, bitrate: int | None = None
    ) -> Voice:
        """Joins a voice channel: publishes the device key, joins the room with
        the device record and opens the audio session (see `wavvon.voice`)."""
        from .voice import Voice

        return await Voice.join(self, channel_id, pcm=pcm, music=music, bitrate=bitrate)

    def devices(self) -> Devices:
        """This install's device layer; the same object every time. Call
        `start()` on connect and hand every socket event to `handle_event`."""
        if self._devices is None:
            self._devices = Devices(self)
        return self._devices

    def dms(self) -> Dms:
        """This client's E2E DMs, sealing with `devices()`; the same object
        every time, its sessions and caches are shared."""
        if self._dms is None:
            self._dms = Dms(self)
        return self._dms

    # ---- events ----

    def connect(self, *, since_seq: int | None = None) -> EventStream:
        """Opens the hub WebSocket in the running event loop. Reconnects,
        re-authenticates and resumes on its own. `since_seq` replays hub events
        after that seq on the first connect (an app persisting its position);
        without it the stream starts from now."""

        async def url() -> str:
            token = (await self.login()).token
            base = f"{re.sub(r'^http', 'ws', self.hub_url)}/ws"
            # A single-use ticket keeps the session token out of URLs, and so
            # out of proxy logs. An older hub only takes the token, and a ticket
            # request that fails falls back to it: the socket then answers 401
            # and the stream re-authenticates as before.
            if await self.has_capability("ws.ticket"):
                got = await create_ws_ticket.asyncio(client=self.rest)
                if isinstance(got, CreateWsTicketResponse200):
                    return f"{base}?ticket={quote(got.ticket, safe='')}"
            return f"{base}?token={quote(token, safe='')}"

        async def reauthenticate() -> None:
            await self._relogin(self._session.token if self._session else None)

        return EventStream(
            url=url, reauthenticate=reauthenticate, ws_connect=self._ws_connect, retry=self._retry, since_seq=since_seq
        )

    async def poll_events(self, cursor: int | None = None, limit: int | None = None) -> list[HubEvent]:
        """GET /me/events: the polling transport, for a program that holds no socket.

        Returns the same hub_event envelopes the socket replays, oldest first.
        Nothing is acknowledged: pass the last `seq` handled as `cursor`. No
        cursor starts at the beginning of the hub's 72-hour window; a cursor
        older than it raises ReplayUnavailableError."""
        kwargs: dict[str, int] = {}
        if cursor is not None:
            kwargs["cursor"] = cursor
        if limit is not None:
            kwargs["limit"] = limit
        res = await list_me_events.asyncio_detailed(client=self.rest, **kwargs)
        if res.status_code == 410:
            gone = json.loads(res.content)
            raise ReplayUnavailableError(int(gone["earliest_seq"]), int(gone["earliest_at"]))
        if res.status_code >= 300:
            raise HubError(int(res.status_code), res.content.decode("utf-8", "replace"))
        try:
            rows = json.loads(res.content)
        except ValueError:
            rows = None
        if not isinstance(rows, list):
            raise HubError(200, "GET /me/events answered without an array")
        return cast(list[HubEvent], rows)
