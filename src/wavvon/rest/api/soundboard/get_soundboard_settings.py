from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_soundboard_settings_response_200 import (
    GetSoundboardSettingsResponse200,
)
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/soundboard/settings",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetSoundboardSettingsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetSoundboardSettingsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetSoundboardSettingsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetSoundboardSettingsResponse200]:
    """The limits an uploaded clip is held to

     Any authenticated member may read. A client that trims a clip to fit reads the maximum here.
    Advertised by the `soundboard.cliplimit` capability.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSoundboardSettingsResponse200]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> GetSoundboardSettingsResponse200 | None:
    """The limits an uploaded clip is held to

     Any authenticated member may read. A client that trims a clip to fit reads the maximum here.
    Advertised by the `soundboard.cliplimit` capability.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSoundboardSettingsResponse200
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[GetSoundboardSettingsResponse200]:
    """The limits an uploaded clip is held to

     Any authenticated member may read. A client that trims a clip to fit reads the maximum here.
    Advertised by the `soundboard.cliplimit` capability.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSoundboardSettingsResponse200]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> GetSoundboardSettingsResponse200 | None:
    """The limits an uploaded clip is held to

     Any authenticated member may read. A client that trims a clip to fit reads the maximum here.
    Advertised by the `soundboard.cliplimit` capability.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSoundboardSettingsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
