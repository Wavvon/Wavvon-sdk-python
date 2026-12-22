from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ensure_alliance_channel_sticker_body import (
    EnsureAllianceChannelStickerBody,
)
from ...models.sticker import Sticker
from ...types import Response


def _get_kwargs(
    alliance_id: str,
    channel_id: str,
    *,
    body: EnsureAllianceChannelStickerBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/alliances/{alliance_id}/channels/{channel_id}/stickers".format(
            alliance_id=quote(str(alliance_id), safe=""),
            channel_id=quote(str(channel_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | Sticker | None:
    if response.status_code == 200:
        response_200 = Sticker.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = Sticker.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 413:
        response_413 = cast(Any, None)
        return response_413

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | Sticker]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    alliance_id: str,
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: EnsureAllianceChannelStickerBody,
) -> Response[Any | Sticker]:
    """Make the hub that owns a shared channel hold a sticker

     The alliance counterpart of `POST /channels/{channel_id}/stickers`, with the same body. In a channel
    this hub owns, it is that route with the caller's permissions there (a peer relaying for a member:
    the visitor's, from the share and the vouched roles). In a channel another member hub owns, this hub
    checks `messages.send` and the caller's mutes, then relays the call to the owning hub, which fetches
    the sticker from its origin; the answer's `url` is rewritten to
    `/alliances/{alliance_id}/stickers/{sha256}`. Then send the alliance message with `sticker_id`.
    Capability `alliance.stickers` (Wavvon-server#719), on both hubs.

    Args:
        alliance_id (str):
        channel_id (str):
        body (EnsureAllianceChannelStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Sticker]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        channel_id=channel_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    alliance_id: str,
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: EnsureAllianceChannelStickerBody,
) -> Any | Sticker | None:
    """Make the hub that owns a shared channel hold a sticker

     The alliance counterpart of `POST /channels/{channel_id}/stickers`, with the same body. In a channel
    this hub owns, it is that route with the caller's permissions there (a peer relaying for a member:
    the visitor's, from the share and the vouched roles). In a channel another member hub owns, this hub
    checks `messages.send` and the caller's mutes, then relays the call to the owning hub, which fetches
    the sticker from its origin; the answer's `url` is rewritten to
    `/alliances/{alliance_id}/stickers/{sha256}`. Then send the alliance message with `sticker_id`.
    Capability `alliance.stickers` (Wavvon-server#719), on both hubs.

    Args:
        alliance_id (str):
        channel_id (str):
        body (EnsureAllianceChannelStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Sticker
    """

    return sync_detailed(
        alliance_id=alliance_id,
        channel_id=channel_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    alliance_id: str,
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: EnsureAllianceChannelStickerBody,
) -> Response[Any | Sticker]:
    """Make the hub that owns a shared channel hold a sticker

     The alliance counterpart of `POST /channels/{channel_id}/stickers`, with the same body. In a channel
    this hub owns, it is that route with the caller's permissions there (a peer relaying for a member:
    the visitor's, from the share and the vouched roles). In a channel another member hub owns, this hub
    checks `messages.send` and the caller's mutes, then relays the call to the owning hub, which fetches
    the sticker from its origin; the answer's `url` is rewritten to
    `/alliances/{alliance_id}/stickers/{sha256}`. Then send the alliance message with `sticker_id`.
    Capability `alliance.stickers` (Wavvon-server#719), on both hubs.

    Args:
        alliance_id (str):
        channel_id (str):
        body (EnsureAllianceChannelStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Sticker]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        channel_id=channel_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alliance_id: str,
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: EnsureAllianceChannelStickerBody,
) -> Any | Sticker | None:
    """Make the hub that owns a shared channel hold a sticker

     The alliance counterpart of `POST /channels/{channel_id}/stickers`, with the same body. In a channel
    this hub owns, it is that route with the caller's permissions there (a peer relaying for a member:
    the visitor's, from the share and the vouched roles). In a channel another member hub owns, this hub
    checks `messages.send` and the caller's mutes, then relays the call to the owning hub, which fetches
    the sticker from its origin; the answer's `url` is rewritten to
    `/alliances/{alliance_id}/stickers/{sha256}`. Then send the alliance message with `sticker_id`.
    Capability `alliance.stickers` (Wavvon-server#719), on both hubs.

    Args:
        alliance_id (str):
        channel_id (str):
        body (EnsureAllianceChannelStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Sticker
    """

    return (
        await asyncio_detailed(
            alliance_id=alliance_id,
            channel_id=channel_id,
            client=client,
            body=body,
        )
    ).parsed
