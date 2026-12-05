from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alliance_role import AllianceRole
from ...types import UNSET, Response, Unset


def _get_kwargs(
    alliance_id: str,
    *,
    local_only: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["local_only"] = local_only

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/alliances/{alliance_id}/roles".format(
            alliance_id=quote(str(alliance_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[AllianceRole] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AllianceRole.from_dict(response_200_item_data)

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
) -> Response[Any | list[AllianceRole]]:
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
    local_only: bool | Unset = UNSET,
) -> Response[Any | list[AllianceRole]]:
    """The alliance's shared role list, with holder counts

     One list for every member hub, "Alleati" first. `holders_here` counts this hub's members holding the
    role; `holders_total` adds every member hub that answered. A partner hub's holders are never listed,
    only counted.

    Args:
        alliance_id (str):
        local_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AllianceRole]]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        local_only=local_only,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
    local_only: bool | Unset = UNSET,
) -> Any | list[AllianceRole] | None:
    """The alliance's shared role list, with holder counts

     One list for every member hub, "Alleati" first. `holders_here` counts this hub's members holding the
    role; `holders_total` adds every member hub that answered. A partner hub's holders are never listed,
    only counted.

    Args:
        alliance_id (str):
        local_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AllianceRole]
    """

    return sync_detailed(
        alliance_id=alliance_id,
        client=client,
        local_only=local_only,
    ).parsed


async def asyncio_detailed(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
    local_only: bool | Unset = UNSET,
) -> Response[Any | list[AllianceRole]]:
    """The alliance's shared role list, with holder counts

     One list for every member hub, "Alleati" first. `holders_here` counts this hub's members holding the
    role; `holders_total` adds every member hub that answered. A partner hub's holders are never listed,
    only counted.

    Args:
        alliance_id (str):
        local_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[AllianceRole]]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        local_only=local_only,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alliance_id: str,
    *,
    client: AuthenticatedClient | Client,
    local_only: bool | Unset = UNSET,
) -> Any | list[AllianceRole] | None:
    """The alliance's shared role list, with holder counts

     One list for every member hub, "Alleati" first. `holders_here` counts this hub's members holding the
    role; `holders_total` adds every member hub that answered. A partner hub's holders are never listed,
    only counted.

    Args:
        alliance_id (str):
        local_only (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[AllianceRole]
    """

    return (
        await asyncio_detailed(
            alliance_id=alliance_id,
            client=client,
            local_only=local_only,
        )
    ).parsed
