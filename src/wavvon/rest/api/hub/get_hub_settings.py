from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.hub_settings import HubSettings
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/hub/settings",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HubSettings | None:
    if response.status_code == 200:
        response_200 = HubSettings.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HubSettings]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[HubSettings]:
    """Get hub settings (admin)

     Besides the settings, `attachments_usage` is `{used_bytes, cap_bytes, warning, evictions}`: disk
    used by attachment blobs against `attachments_cap_bytes`, whether it is at
    `attachments_warn_percent`, and the blobs evicted for space since the hub started. `stream_limits`
    is the same object as on `/info`, and `landing` the one on the invite preview. `lobby_enabled`
    (boolean, default true) is the waiting-room switch set by `PATCH /admin/settings/lobby`, and
    `challenge_difficulty` (`easy` or `medium`, default `easy`) the anti-spam difficulty set by `PATCH
    /admin/settings/challenge`; both are advertised as the `settings.readback` capability. Requires
    `hub.settings`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HubSettings]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> HubSettings | None:
    """Get hub settings (admin)

     Besides the settings, `attachments_usage` is `{used_bytes, cap_bytes, warning, evictions}`: disk
    used by attachment blobs against `attachments_cap_bytes`, whether it is at
    `attachments_warn_percent`, and the blobs evicted for space since the hub started. `stream_limits`
    is the same object as on `/info`, and `landing` the one on the invite preview. `lobby_enabled`
    (boolean, default true) is the waiting-room switch set by `PATCH /admin/settings/lobby`, and
    `challenge_difficulty` (`easy` or `medium`, default `easy`) the anti-spam difficulty set by `PATCH
    /admin/settings/challenge`; both are advertised as the `settings.readback` capability. Requires
    `hub.settings`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HubSettings
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[HubSettings]:
    """Get hub settings (admin)

     Besides the settings, `attachments_usage` is `{used_bytes, cap_bytes, warning, evictions}`: disk
    used by attachment blobs against `attachments_cap_bytes`, whether it is at
    `attachments_warn_percent`, and the blobs evicted for space since the hub started. `stream_limits`
    is the same object as on `/info`, and `landing` the one on the invite preview. `lobby_enabled`
    (boolean, default true) is the waiting-room switch set by `PATCH /admin/settings/lobby`, and
    `challenge_difficulty` (`easy` or `medium`, default `easy`) the anti-spam difficulty set by `PATCH
    /admin/settings/challenge`; both are advertised as the `settings.readback` capability. Requires
    `hub.settings`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HubSettings]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> HubSettings | None:
    """Get hub settings (admin)

     Besides the settings, `attachments_usage` is `{used_bytes, cap_bytes, warning, evictions}`: disk
    used by attachment blobs against `attachments_cap_bytes`, whether it is at
    `attachments_warn_percent`, and the blobs evicted for space since the hub started. `stream_limits`
    is the same object as on `/info`, and `landing` the one on the invite preview. `lobby_enabled`
    (boolean, default true) is the waiting-room switch set by `PATCH /admin/settings/lobby`, and
    `challenge_difficulty` (`easy` or `medium`, default `easy`) the anti-spam difficulty set by `PATCH
    /admin/settings/challenge`; both are advertised as the `settings.readback` capability. Requires
    `hub.settings`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HubSettings
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
