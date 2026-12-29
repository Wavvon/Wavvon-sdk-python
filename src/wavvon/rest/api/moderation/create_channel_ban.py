from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.channel_ban import ChannelBan
from ...models.create_channel_ban_body import CreateChannelBanBody
from ...types import Response


def _get_kwargs(
    channel_id: str,
    *,
    body: CreateChannelBanBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/channels/{channel_id}/bans".format(
            channel_id=quote(str(channel_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChannelBan | None:
    if response.status_code == 201:
        response_201 = ChannelBan.from_dict(response.json())

        return response_201

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ChannelBan]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateChannelBanBody,
) -> Response[ChannelBan]:
    """Ban a user from a channel (ban_members)

     The only channel-ban write path. A duplicate family under /moderation/channels/{id}/bans was folded
    in on 2026-08-08; this route used to hardcode `reason` to null on insert, silently erasing a reason
    written through the other one.

    Args:
        channel_id (str):
        body (CreateChannelBanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelBan]
    """

    kwargs = _get_kwargs(
        channel_id=channel_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateChannelBanBody,
) -> ChannelBan | None:
    """Ban a user from a channel (ban_members)

     The only channel-ban write path. A duplicate family under /moderation/channels/{id}/bans was folded
    in on 2026-08-08; this route used to hardcode `reason` to null on insert, silently erasing a reason
    written through the other one.

    Args:
        channel_id (str):
        body (CreateChannelBanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelBan
    """

    return sync_detailed(
        channel_id=channel_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateChannelBanBody,
) -> Response[ChannelBan]:
    """Ban a user from a channel (ban_members)

     The only channel-ban write path. A duplicate family under /moderation/channels/{id}/bans was folded
    in on 2026-08-08; this route used to hardcode `reason` to null on insert, silently erasing a reason
    written through the other one.

    Args:
        channel_id (str):
        body (CreateChannelBanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelBan]
    """

    kwargs = _get_kwargs(
        channel_id=channel_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateChannelBanBody,
) -> ChannelBan | None:
    """Ban a user from a channel (ban_members)

     The only channel-ban write path. A duplicate family under /moderation/channels/{id}/bans was folded
    in on 2026-08-08; this route used to hardcode `reason` to null on insert, silently erasing a reason
    written through the other one.

    Args:
        channel_id (str):
        body (CreateChannelBanBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelBan
    """

    return (
        await asyncio_detailed(
            channel_id=channel_id,
            client=client,
            body=body,
        )
    ).parsed
