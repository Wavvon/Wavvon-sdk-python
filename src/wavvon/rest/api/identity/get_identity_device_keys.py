from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_keys import DeviceKeys
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pubkey: str,
    *,
    hub: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["hub"] = hub

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/identity/{pubkey}/device-keys".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DeviceKeys | None:
    if response.status_code == 200:
        response_200 = DeviceKeys.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DeviceKeys]:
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
    hub: str | Unset = UNSET,
) -> Response[Any | DeviceKeys]:
    """List a master's device DM keys

     `pubkey` is an identity id, which is also the roster pubkey of any user who presented a device cert;
    a raw key with no chain has no devices. Local when this hub is a home hub of the identity. Otherwise
    `hub` names a hub this one already knows; the hub reads the identity's designation and control chain
    from it and the union of its home hubs' lists (cached for ten minutes; the last list, however old,
    when no home hub answers). `control` carries the chain, so a client verifies every record and cert
    itself. `last_seen_at` is given only to the owner's own session.

    Args:
        pubkey (str):
        hub (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeviceKeys]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        hub=hub,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    hub: str | Unset = UNSET,
) -> Any | DeviceKeys | None:
    """List a master's device DM keys

     `pubkey` is an identity id, which is also the roster pubkey of any user who presented a device cert;
    a raw key with no chain has no devices. Local when this hub is a home hub of the identity. Otherwise
    `hub` names a hub this one already knows; the hub reads the identity's designation and control chain
    from it and the union of its home hubs' lists (cached for ten minutes; the last list, however old,
    when no home hub answers). `control` carries the chain, so a client verifies every record and cert
    itself. `last_seen_at` is given only to the owner's own session.

    Args:
        pubkey (str):
        hub (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeviceKeys
    """

    return sync_detailed(
        pubkey=pubkey,
        client=client,
        hub=hub,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    hub: str | Unset = UNSET,
) -> Response[Any | DeviceKeys]:
    """List a master's device DM keys

     `pubkey` is an identity id, which is also the roster pubkey of any user who presented a device cert;
    a raw key with no chain has no devices. Local when this hub is a home hub of the identity. Otherwise
    `hub` names a hub this one already knows; the hub reads the identity's designation and control chain
    from it and the union of its home hubs' lists (cached for ten minutes; the last list, however old,
    when no home hub answers). `control` carries the chain, so a client verifies every record and cert
    itself. `last_seen_at` is given only to the owner's own session.

    Args:
        pubkey (str):
        hub (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DeviceKeys]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        hub=hub,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    hub: str | Unset = UNSET,
) -> Any | DeviceKeys | None:
    """List a master's device DM keys

     `pubkey` is an identity id, which is also the roster pubkey of any user who presented a device cert;
    a raw key with no chain has no devices. Local when this hub is a home hub of the identity. Otherwise
    `hub` names a hub this one already knows; the hub reads the identity's designation and control chain
    from it and the union of its home hubs' lists (cached for ten minutes; the last list, however old,
    when no home hub answers). `control` carries the chain, so a client verifies every record and cert
    itself. `last_seen_at` is given only to the owner's own session.

    Args:
        pubkey (str):
        hub (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DeviceKeys
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            client=client,
            hub=hub,
        )
    ).parsed
