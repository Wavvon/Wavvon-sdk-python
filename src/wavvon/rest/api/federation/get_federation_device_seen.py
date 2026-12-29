from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_federation_device_seen_response_200_item import (
    GetFederationDeviceSeenResponse200Item,
)
from ...types import Response


def _get_kwargs(
    master: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/federation/device-seen/{master}".format(
            master=quote(str(master), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[GetFederationDeviceSeenResponse200Item] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = GetFederationDeviceSeenResponse200Item.from_dict(
                response_200_item_data
            )

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[GetFederationDeviceSeenResponse200Item]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    master: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[GetFederationDeviceSeenResponse200Item]]:
    """Last-seen times of a master's devices (peer hubs only)

     What this hub holds, so the master's other home hubs keep the maximum and never detach a device that
    talks to a different one. Not served to clients.

    Args:
        master (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[GetFederationDeviceSeenResponse200Item]]
    """

    kwargs = _get_kwargs(
        master=master,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    master: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[GetFederationDeviceSeenResponse200Item] | None:
    """Last-seen times of a master's devices (peer hubs only)

     What this hub holds, so the master's other home hubs keep the maximum and never detach a device that
    talks to a different one. Not served to clients.

    Args:
        master (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[GetFederationDeviceSeenResponse200Item]
    """

    return sync_detailed(
        master=master,
        client=client,
    ).parsed


async def asyncio_detailed(
    master: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[GetFederationDeviceSeenResponse200Item]]:
    """Last-seen times of a master's devices (peer hubs only)

     What this hub holds, so the master's other home hubs keep the maximum and never detach a device that
    talks to a different one. Not served to clients.

    Args:
        master (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[GetFederationDeviceSeenResponse200Item]]
    """

    kwargs = _get_kwargs(
        master=master,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    master: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[GetFederationDeviceSeenResponse200Item] | None:
    """Last-seen times of a master's devices (peer hubs only)

     What this hub holds, so the master's other home hubs keep the maximum and never detach a device that
    talks to a different one. Not served to clients.

    Args:
        master (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[GetFederationDeviceSeenResponse200Item]
    """

    return (
        await asyncio_detailed(
            master=master,
            client=client,
        )
    ).parsed
