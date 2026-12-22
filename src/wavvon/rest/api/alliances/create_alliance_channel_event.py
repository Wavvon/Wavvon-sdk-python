from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_alliance_channel_event_body import CreateAllianceChannelEventBody
from ...models.event import Event
from ...types import Response


def _get_kwargs(
    alliance_id: str,
    channel_id: str,
    *,
    body: CreateAllianceChannelEventBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/alliances/{alliance_id}/channels/{channel_id}/events".format(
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
) -> Any | Event | None:
    if response.status_code == 201:
        response_201 = Event.from_dict(response.json())

        return response_201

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
) -> Response[Any | Event]:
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
    body: CreateAllianceChannelEventBody,
) -> Response[Any | Event]:
    """Create an event in an alliance-shared channel

     Hub capability `alliance.events`. For a partner's channel, needs `events.create` for the visitor on
    that channel. The event is anchored on the path's channel and stays there: `hub_wide` and
    `propagate_to_children` are ignored.

    Args:
        alliance_id (str):
        channel_id (str):
        body (CreateAllianceChannelEventBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Event]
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
    body: CreateAllianceChannelEventBody,
) -> Any | Event | None:
    """Create an event in an alliance-shared channel

     Hub capability `alliance.events`. For a partner's channel, needs `events.create` for the visitor on
    that channel. The event is anchored on the path's channel and stays there: `hub_wide` and
    `propagate_to_children` are ignored.

    Args:
        alliance_id (str):
        channel_id (str):
        body (CreateAllianceChannelEventBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Event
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
    body: CreateAllianceChannelEventBody,
) -> Response[Any | Event]:
    """Create an event in an alliance-shared channel

     Hub capability `alliance.events`. For a partner's channel, needs `events.create` for the visitor on
    that channel. The event is anchored on the path's channel and stays there: `hub_wide` and
    `propagate_to_children` are ignored.

    Args:
        alliance_id (str):
        channel_id (str):
        body (CreateAllianceChannelEventBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Event]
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
    body: CreateAllianceChannelEventBody,
) -> Any | Event | None:
    """Create an event in an alliance-shared channel

     Hub capability `alliance.events`. For a partner's channel, needs `events.create` for the visitor on
    that channel. The event is anchored on the path's channel and stays there: `hub_wide` and
    `propagate_to_children` are ignored.

    Args:
        alliance_id (str):
        channel_id (str):
        body (CreateAllianceChannelEventBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Event
    """

    return (
        await asyncio_detailed(
            alliance_id=alliance_id,
            channel_id=channel_id,
            client=client,
            body=body,
        )
    ).parsed
