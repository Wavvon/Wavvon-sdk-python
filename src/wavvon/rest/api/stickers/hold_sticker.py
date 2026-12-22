from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.hold_sticker_body import HoldStickerBody
from ...models.sticker import Sticker
from ...types import Response


def _get_kwargs(
    *,
    body: HoldStickerBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/stickers/hold",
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
    *,
    client: AuthenticatedClient | Client,
    body: HoldStickerBody,
) -> Response[Any | Sticker]:
    """Make this hub hold another hub's sticker for a saved collection

     `POST /channels/{channel_id}/stickers` without a channel: the same fetch, checks and answers, on the
    caller's hub-wide permissions. A client reads a saved sticker's image from the active hub unless its
    user joined the origin, so it asks this hub to hold one saved from elsewhere (an alliance channel, a
    DM). Nothing pins the copy: it ages out like any orphan, and the client asks again when the image is
    missing. Capability `stickers.hold` (Wavvon-clients#1092).

    Args:
        body (HoldStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Sticker]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: HoldStickerBody,
) -> Any | Sticker | None:
    """Make this hub hold another hub's sticker for a saved collection

     `POST /channels/{channel_id}/stickers` without a channel: the same fetch, checks and answers, on the
    caller's hub-wide permissions. A client reads a saved sticker's image from the active hub unless its
    user joined the origin, so it asks this hub to hold one saved from elsewhere (an alliance channel, a
    DM). Nothing pins the copy: it ages out like any orphan, and the client asks again when the image is
    missing. Capability `stickers.hold` (Wavvon-clients#1092).

    Args:
        body (HoldStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Sticker
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: HoldStickerBody,
) -> Response[Any | Sticker]:
    """Make this hub hold another hub's sticker for a saved collection

     `POST /channels/{channel_id}/stickers` without a channel: the same fetch, checks and answers, on the
    caller's hub-wide permissions. A client reads a saved sticker's image from the active hub unless its
    user joined the origin, so it asks this hub to hold one saved from elsewhere (an alliance channel, a
    DM). Nothing pins the copy: it ages out like any orphan, and the client asks again when the image is
    missing. Capability `stickers.hold` (Wavvon-clients#1092).

    Args:
        body (HoldStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Sticker]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: HoldStickerBody,
) -> Any | Sticker | None:
    """Make this hub hold another hub's sticker for a saved collection

     `POST /channels/{channel_id}/stickers` without a channel: the same fetch, checks and answers, on the
    caller's hub-wide permissions. A client reads a saved sticker's image from the active hub unless its
    user joined the origin, so it asks this hub to hold one saved from elsewhere (an alliance channel, a
    DM). Nothing pins the copy: it ages out like any orphan, and the client asks again when the image is
    missing. Capability `stickers.hold` (Wavvon-clients#1092).

    Args:
        body (HoldStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Sticker
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
