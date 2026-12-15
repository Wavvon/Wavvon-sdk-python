from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alliance_role_entry import AllianceRoleEntry
from ...models.create_alliance_role_body import CreateAllianceRoleBody
from ...types import Response


def _get_kwargs(
    alliance_id: str,
    *,
    body: CreateAllianceRoleBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/alliances/{alliance_id}/roles".format(
            alliance_id=quote(str(alliance_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AllianceRoleEntry | Any | None:
    if response.status_code == 201:
        response_201 = AllianceRoleEntry.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AllianceRoleEntry | Any]:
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
    body: CreateAllianceRoleBody,
) -> Response[AllianceRoleEntry | Any]:
    """Add an alliance role (alliance manager)

     Needs `alliances.manage` or the alliance's grant list, on any member hub; the new role is pushed to
    every member hub. Names are unique within the alliance, case-insensitively, and "Alleati" is taken.

    Args:
        alliance_id (str):
        body (CreateAllianceRoleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AllianceRoleEntry | Any]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateAllianceRoleBody,
) -> AllianceRoleEntry | Any | None:
    """Add an alliance role (alliance manager)

     Needs `alliances.manage` or the alliance's grant list, on any member hub; the new role is pushed to
    every member hub. Names are unique within the alliance, case-insensitively, and "Alleati" is taken.

    Args:
        alliance_id (str):
        body (CreateAllianceRoleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AllianceRoleEntry | Any
    """

    return sync_detailed(
        alliance_id=alliance_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateAllianceRoleBody,
) -> Response[AllianceRoleEntry | Any]:
    """Add an alliance role (alliance manager)

     Needs `alliances.manage` or the alliance's grant list, on any member hub; the new role is pushed to
    every member hub. Names are unique within the alliance, case-insensitively, and "Alleati" is taken.

    Args:
        alliance_id (str):
        body (CreateAllianceRoleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AllianceRoleEntry | Any]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateAllianceRoleBody,
) -> AllianceRoleEntry | Any | None:
    """Add an alliance role (alliance manager)

     Needs `alliances.manage` or the alliance's grant list, on any member hub; the new role is pushed to
    every member hub. Names are unique within the alliance, case-insensitively, and "Alleati" is taken.

    Args:
        alliance_id (str):
        body (CreateAllianceRoleBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AllianceRoleEntry | Any
    """

    return (
        await asyncio_detailed(
            alliance_id=alliance_id,
            client=client,
            body=body,
        )
    ).parsed
