from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recovery_totp_status import RecoveryTotpStatus
from ...types import Response


def _get_kwargs(
    pubkey: str,
    factor_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity/{pubkey}/recovery/totp/{factor_id}/replicate".format(
            pubkey=quote(str(pubkey), safe=""),
            factor_id=quote(str(factor_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RecoveryTotpStatus | None:
    if response.status_code == 200:
        response_200 = RecoveryTotpStatus.from_dict(response.json())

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
) -> Response[Any | RecoveryTotpStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pubkey: str,
    factor_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | RecoveryTotpStatus]:
    """Copy the secret again to home hubs that lack it

     Master device only: for a hub that was down, or a home hub added later.

    Args:
        pubkey (str):
        factor_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryTotpStatus]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        factor_id=factor_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    factor_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | RecoveryTotpStatus | None:
    """Copy the secret again to home hubs that lack it

     Master device only: for a hub that was down, or a home hub added later.

    Args:
        pubkey (str):
        factor_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryTotpStatus
    """

    return sync_detailed(
        pubkey=pubkey,
        factor_id=factor_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    factor_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | RecoveryTotpStatus]:
    """Copy the secret again to home hubs that lack it

     Master device only: for a hub that was down, or a home hub added later.

    Args:
        pubkey (str):
        factor_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryTotpStatus]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        factor_id=factor_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    factor_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | RecoveryTotpStatus | None:
    """Copy the secret again to home hubs that lack it

     Master device only: for a hub that was down, or a home hub added later.

    Args:
        pubkey (str):
        factor_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryTotpStatus
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            factor_id=factor_id,
            client=client,
        )
    ).parsed
