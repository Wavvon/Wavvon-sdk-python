from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.admin_app import AdminApp
from ...models.app_need import AppNeed
from ...types import Response


def _get_kwargs(
    pubkey: str,
    *,
    body: AppNeed,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/admin/apps/{pubkey}/needs/grant".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AdminApp | Any | None:
    if response.status_code == 200:
        response_200 = AdminApp.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AdminApp | Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    body: AppNeed,
) -> Response[AdminApp | Any]:
    """Grant one of a program's declared needs (roles.manage)

     The first grant creates a role named after the program and assigns it; later grants add the
    permission to that role, as a channel overwrite when the need names a channel. The role is an
    ordinary role afterwards. Only a declared need can be granted, and only a permission the caller
    holds themselves (here or in the channel). Granting a need already held changes nothing.

    Args:
        pubkey (str):
        body (AppNeed): One permission a program says it needs. A declaration only: it grants
            nothing. `channel_id` is allowed only on a permission with a channel dimension (`scope:
            hub_and_channel` in GET /permissions).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdminApp | Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    body: AppNeed,
) -> AdminApp | Any | None:
    """Grant one of a program's declared needs (roles.manage)

     The first grant creates a role named after the program and assigns it; later grants add the
    permission to that role, as a channel overwrite when the need names a channel. The role is an
    ordinary role afterwards. Only a declared need can be granted, and only a permission the caller
    holds themselves (here or in the channel). Granting a need already held changes nothing.

    Args:
        pubkey (str):
        body (AppNeed): One permission a program says it needs. A declaration only: it grants
            nothing. `channel_id` is allowed only on a permission with a channel dimension (`scope:
            hub_and_channel` in GET /permissions).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdminApp | Any
    """

    return sync_detailed(
        pubkey=pubkey,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    body: AppNeed,
) -> Response[AdminApp | Any]:
    """Grant one of a program's declared needs (roles.manage)

     The first grant creates a role named after the program and assigns it; later grants add the
    permission to that role, as a channel overwrite when the need names a channel. The role is an
    ordinary role afterwards. Only a declared need can be granted, and only a permission the caller
    holds themselves (here or in the channel). Granting a need already held changes nothing.

    Args:
        pubkey (str):
        body (AppNeed): One permission a program says it needs. A declaration only: it grants
            nothing. `channel_id` is allowed only on a permission with a channel dimension (`scope:
            hub_and_channel` in GET /permissions).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AdminApp | Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    body: AppNeed,
) -> AdminApp | Any | None:
    """Grant one of a program's declared needs (roles.manage)

     The first grant creates a role named after the program and assigns it; later grants add the
    permission to that role, as a channel overwrite when the need names a channel. The role is an
    ordinary role afterwards. Only a declared need can be granted, and only a permission the caller
    holds themselves (here or in the channel). Granting a need already held changes nothing.

    Args:
        pubkey (str):
        body (AppNeed): One permission a program says it needs. A declaration only: it grants
            nothing. `channel_id` is allowed only on a permission with a channel dimension (`scope:
            hub_and_channel` in GET /permissions).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AdminApp | Any
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            client=client,
            body=body,
        )
    ).parsed
