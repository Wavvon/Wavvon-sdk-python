from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_recovery_passkey_options_response_200 import (
    GetRecoveryPasskeyOptionsResponse200,
)
from ...types import Response


def _get_kwargs(
    pubkey: str,
    request_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/identity/{pubkey}/recovery/requests/{request_id}/passkey-options".format(
            pubkey=quote(str(pubkey), safe=""),
            request_id=quote(str(request_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetRecoveryPasskeyOptionsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetRecoveryPasskeyOptionsResponse200.from_dict(response.json())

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
) -> Response[Any | GetRecoveryPasskeyOptionsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pubkey: str,
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | GetRecoveryPasskeyOptionsResponse200]:
    """What the browser needs to prove a passkey for a request

     The credentials the policy registers at this hub and the request's challenge (base64url).

    Args:
        pubkey (str):
        request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetRecoveryPasskeyOptionsResponse200]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        request_id=request_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | GetRecoveryPasskeyOptionsResponse200 | None:
    """What the browser needs to prove a passkey for a request

     The credentials the policy registers at this hub and the request's challenge (base64url).

    Args:
        pubkey (str):
        request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetRecoveryPasskeyOptionsResponse200
    """

    return sync_detailed(
        pubkey=pubkey,
        request_id=request_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | GetRecoveryPasskeyOptionsResponse200]:
    """What the browser needs to prove a passkey for a request

     The credentials the policy registers at this hub and the request's challenge (base64url).

    Args:
        pubkey (str):
        request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetRecoveryPasskeyOptionsResponse200]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        request_id=request_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | GetRecoveryPasskeyOptionsResponse200 | None:
    """What the browser needs to prove a passkey for a request

     The credentials the policy registers at this hub and the request's challenge (base64url).

    Args:
        pubkey (str):
        request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetRecoveryPasskeyOptionsResponse200
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            request_id=request_id,
            client=client,
        )
    ).parsed
