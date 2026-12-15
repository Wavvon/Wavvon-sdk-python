from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.rename_pack_sticker_body import RenamePackStickerBody
from ...models.sticker import Sticker
from ...types import Response


def _get_kwargs(
    pack_id: str,
    sticker_id: str,
    *,
    body: RenamePackStickerBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/stickers/packs/{pack_id}/stickers/{sticker_id}".format(
            pack_id=quote(str(pack_id), safe=""),
            sticker_id=quote(str(sticker_id), safe=""),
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

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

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
    pack_id: str,
    sticker_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RenamePackStickerBody,
) -> Response[Any | Sticker]:
    """Rename a sticker in a pack (stickers.packs.manage)

     Edits in place, so the id, the hash and messages that used it stay. The name is cleaned as on upload
    (control characters dropped, trimmed, at most 32 characters); a blank one is refused. Advertised by
    the `content.edit` capability.

    Args:
        pack_id (str):
        sticker_id (str):
        body (RenamePackStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Sticker]
    """

    kwargs = _get_kwargs(
        pack_id=pack_id,
        sticker_id=sticker_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pack_id: str,
    sticker_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RenamePackStickerBody,
) -> Any | Sticker | None:
    """Rename a sticker in a pack (stickers.packs.manage)

     Edits in place, so the id, the hash and messages that used it stay. The name is cleaned as on upload
    (control characters dropped, trimmed, at most 32 characters); a blank one is refused. Advertised by
    the `content.edit` capability.

    Args:
        pack_id (str):
        sticker_id (str):
        body (RenamePackStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Sticker
    """

    return sync_detailed(
        pack_id=pack_id,
        sticker_id=sticker_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    pack_id: str,
    sticker_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RenamePackStickerBody,
) -> Response[Any | Sticker]:
    """Rename a sticker in a pack (stickers.packs.manage)

     Edits in place, so the id, the hash and messages that used it stay. The name is cleaned as on upload
    (control characters dropped, trimmed, at most 32 characters); a blank one is refused. Advertised by
    the `content.edit` capability.

    Args:
        pack_id (str):
        sticker_id (str):
        body (RenamePackStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Sticker]
    """

    kwargs = _get_kwargs(
        pack_id=pack_id,
        sticker_id=sticker_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pack_id: str,
    sticker_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RenamePackStickerBody,
) -> Any | Sticker | None:
    """Rename a sticker in a pack (stickers.packs.manage)

     Edits in place, so the id, the hash and messages that used it stay. The name is cleaned as on upload
    (control characters dropped, trimmed, at most 32 characters); a blank one is refused. Advertised by
    the `content.edit` capability.

    Args:
        pack_id (str):
        sticker_id (str):
        body (RenamePackStickerBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Sticker
    """

    return (
        await asyncio_detailed(
            pack_id=pack_id,
            sticker_id=sticker_id,
            client=client,
            body=body,
        )
    ).parsed
