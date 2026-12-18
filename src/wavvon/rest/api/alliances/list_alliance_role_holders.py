from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alliance_role_holder import AllianceRoleHolder
from ...types import Response


def _get_kwargs(
    alliance_id: str,
    role_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/alliances/{alliance_id}/roles/{role_id}/holders".format(
            alliance_id=quote(str(alliance_id), safe=""),
            role_id=quote(str(role_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[AllianceRoleHolder] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AllianceRoleHolder.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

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
) -> Response[Any | list[AllianceRoleHolder]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    alliance_id: str,
    role_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | list[AllianceRoleHolder]]:
    """This hub's members who hold an alliance role

     Needs `members.read` or the alliance's grant list. Never answered to a partner hub.

    Args:
        alliance_id (str):
        role_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AllianceRoleHolder]]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        role_id=role_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    alliance_id: str,
    role_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | list[AllianceRoleHolder] | None:
    """This hub's members who hold an alliance role

     Needs `members.read` or the alliance's grant list. Never answered to a partner hub.

    Args:
        alliance_id (str):
        role_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AllianceRoleHolder]
    """

    return sync_detailed(
        alliance_id=alliance_id,
        role_id=role_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    alliance_id: str,
    role_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | list[AllianceRoleHolder]]:
    """This hub's members who hold an alliance role

     Needs `members.read` or the alliance's grant list. Never answered to a partner hub.

    Args:
        alliance_id (str):
        role_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AllianceRoleHolder]]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        role_id=role_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alliance_id: str,
    role_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | list[AllianceRoleHolder] | None:
    """This hub's members who hold an alliance role

     Needs `members.read` or the alliance's grant list. Never answered to a partner hub.

    Args:
        alliance_id (str):
        role_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AllianceRoleHolder]
    """

    return (
        await asyncio_detailed(
            alliance_id=alliance_id,
            role_id=role_id,
            client=client,
        )
    ).parsed
