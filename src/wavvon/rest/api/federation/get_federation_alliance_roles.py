from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alliance_role_entry import AllianceRoleEntry
from ...types import UNSET, Response


def _get_kwargs(
    *,
    alliance_id: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["alliance_id"] = alliance_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/federation/alliance-roles",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[AllianceRoleEntry] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AllianceRoleEntry.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | list[AllianceRoleEntry]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    alliance_id: str,
) -> Response[Any | list[AllianceRoleEntry]]:
    """A member hub asks for this hub's copy of an alliance's role list

     Tombstones included, so a hub that missed a removal does not bring the role back.

    Args:
        alliance_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AllianceRoleEntry]]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    alliance_id: str,
) -> Any | list[AllianceRoleEntry] | None:
    """A member hub asks for this hub's copy of an alliance's role list

     Tombstones included, so a hub that missed a removal does not bring the role back.

    Args:
        alliance_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AllianceRoleEntry]
    """

    return sync_detailed(
        client=client,
        alliance_id=alliance_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    alliance_id: str,
) -> Response[Any | list[AllianceRoleEntry]]:
    """A member hub asks for this hub's copy of an alliance's role list

     Tombstones included, so a hub that missed a removal does not bring the role back.

    Args:
        alliance_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AllianceRoleEntry]]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    alliance_id: str,
) -> Any | list[AllianceRoleEntry] | None:
    """A member hub asks for this hub's copy of an alliance's role list

     Tombstones included, so a hub that missed a removal does not bring the role back.

    Args:
        alliance_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AllianceRoleEntry]
    """

    return (
        await asyncio_detailed(
            client=client,
            alliance_id=alliance_id,
        )
    ).parsed
