from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import Response


def _get_kwargs(
    channel_id: str,
    pubkey: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/channels/{channel_id}/voice-kick/{pubkey}".format(
            channel_id=quote(str(channel_id), safe=""),
            pubkey=quote(str(pubkey), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | None:
    if response.status_code == 204:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 409:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    channel_id: str,
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any]:
    """Take a member out of this voice room (voice.kick)

     The member leaves the room (WebRTC transport and screen share end) and their sockets get
    `voice_kicked`. Membership is untouched: they stay on the hub and may rejoin at once. Needs
    `voice.kick` in this channel and a higher role than the member. Publishes `voice.kicked`. Behind the
    `voice.kick` capability.

    Args:
        channel_id (str):
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        channel_id=channel_id,
        pubkey=pubkey,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    channel_id: str,
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any]:
    """Take a member out of this voice room (voice.kick)

     The member leaves the room (WebRTC transport and screen share end) and their sockets get
    `voice_kicked`. Membership is untouched: they stay on the hub and may rejoin at once. Needs
    `voice.kick` in this channel and a higher role than the member. Publishes `voice.kicked`. Behind the
    `voice.kick` capability.

    Args:
        channel_id (str):
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        channel_id=channel_id,
        pubkey=pubkey,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
