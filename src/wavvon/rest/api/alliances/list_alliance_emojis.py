from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alliance_emoji import AllianceEmoji
from ...types import Response


def _get_kwargs(
    alliance_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/alliances/{alliance_id}/emojis".format(
            alliance_id=quote(str(alliance_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[AllianceEmoji] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AllianceEmoji.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | list[AllianceEmoji]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | list[AllianceEmoji]]:
    """The custom emojis of the other hubs of an alliance

     What the other member hubs call `:name:`, asked of each of them now, so a message written there
    reads here as it does there. A hub that does not answer is left out. The caller's own hub is not in
    it: see `GET /emojis`.

    Args:
        alliance_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AllianceEmoji]]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | list[AllianceEmoji] | None:
    """The custom emojis of the other hubs of an alliance

     What the other member hubs call `:name:`, asked of each of them now, so a message written there
    reads here as it does there. A hub that does not answer is left out. The caller's own hub is not in
    it: see `GET /emojis`.

    Args:
        alliance_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AllianceEmoji]
    """

    return sync_detailed(
        alliance_id=alliance_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | list[AllianceEmoji]]:
    """The custom emojis of the other hubs of an alliance

     What the other member hubs call `:name:`, asked of each of them now, so a message written there
    reads here as it does there. A hub that does not answer is left out. The caller's own hub is not in
    it: see `GET /emojis`.

    Args:
        alliance_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AllianceEmoji]]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | list[AllianceEmoji] | None:
    """The custom emojis of the other hubs of an alliance

     What the other member hubs call `:name:`, asked of each of them now, so a message written there
    reads here as it does there. A hub that does not answer is left out. The caller's own hub is not in
    it: see `GET /emojis`.

    Args:
        alliance_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AllianceEmoji]
    """

    return (
        await asyncio_detailed(
            alliance_id=alliance_id,
            client=client,
        )
    ).parsed
