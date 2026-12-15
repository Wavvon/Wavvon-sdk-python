from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.list_banlist_flags_response_200_item import (
    ListBanlistFlagsResponse200Item,
)
from ...models.list_banlist_flags_status import ListBanlistFlagsStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: ListBanlistFlagsStatus | Unset = ListBanlistFlagsStatus.PENDING,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/moderation/banlist-flags",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[ListBanlistFlagsResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ListBanlistFlagsResponse200Item.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | list[ListBanlistFlagsResponse200Item]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ListBanlistFlagsStatus | Unset = ListBanlistFlagsStatus.PENDING,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[Any | list[ListBanlistFlagsResponse200Item]]:
    """Members a soft-flag ban-list source lists (moderation items)

     Raised by the hub when someone a `soft-flag` source lists is admitted, or when a sync finds a member
    newly listed. One item per member and source; a dismissed one is not raised again. Advisory: nothing
    happens to the member. Newest first. Requires the same permission as `/moderation/history/{pubkey}`.
    Behind `moderation.banlistflags`.

    Args:
        status (ListBanlistFlagsStatus | Unset):  Default: ListBanlistFlagsStatus.PENDING.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[ListBanlistFlagsResponse200Item]]
    """

    kwargs = _get_kwargs(
        status=status,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: ListBanlistFlagsStatus | Unset = ListBanlistFlagsStatus.PENDING,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Any | list[ListBanlistFlagsResponse200Item] | None:
    """Members a soft-flag ban-list source lists (moderation items)

     Raised by the hub when someone a `soft-flag` source lists is admitted, or when a sync finds a member
    newly listed. One item per member and source; a dismissed one is not raised again. Advisory: nothing
    happens to the member. Newest first. Requires the same permission as `/moderation/history/{pubkey}`.
    Behind `moderation.banlistflags`.

    Args:
        status (ListBanlistFlagsStatus | Unset):  Default: ListBanlistFlagsStatus.PENDING.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[ListBanlistFlagsResponse200Item]
    """

    return sync_detailed(
        client=client,
        status=status,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: ListBanlistFlagsStatus | Unset = ListBanlistFlagsStatus.PENDING,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[Any | list[ListBanlistFlagsResponse200Item]]:
    """Members a soft-flag ban-list source lists (moderation items)

     Raised by the hub when someone a `soft-flag` source lists is admitted, or when a sync finds a member
    newly listed. One item per member and source; a dismissed one is not raised again. Advisory: nothing
    happens to the member. Newest first. Requires the same permission as `/moderation/history/{pubkey}`.
    Behind `moderation.banlistflags`.

    Args:
        status (ListBanlistFlagsStatus | Unset):  Default: ListBanlistFlagsStatus.PENDING.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[ListBanlistFlagsResponse200Item]]
    """

    kwargs = _get_kwargs(
        status=status,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: ListBanlistFlagsStatus | Unset = ListBanlistFlagsStatus.PENDING,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Any | list[ListBanlistFlagsResponse200Item] | None:
    """Members a soft-flag ban-list source lists (moderation items)

     Raised by the hub when someone a `soft-flag` source lists is admitted, or when a sync finds a member
    newly listed. One item per member and source; a dismissed one is not raised again. Advisory: nothing
    happens to the member. Newest first. Requires the same permission as `/moderation/history/{pubkey}`.
    Behind `moderation.banlistflags`.

    Args:
        status (ListBanlistFlagsStatus | Unset):  Default: ListBanlistFlagsStatus.PENDING.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[ListBanlistFlagsResponse200Item]
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
