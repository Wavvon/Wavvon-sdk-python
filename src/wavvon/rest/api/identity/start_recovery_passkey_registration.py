from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.start_recovery_passkey_registration_response_200 import (
    StartRecoveryPasskeyRegistrationResponse200,
)
from ...types import Response


def _get_kwargs(
    pubkey: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity/{pubkey}/recovery/passkeys/registrations".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | StartRecoveryPasskeyRegistrationResponse200 | None:
    if response.status_code == 200:
        response_200 = StartRecoveryPasskeyRegistrationResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | StartRecoveryPasskeyRegistrationResponse200]:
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
) -> Response[Any | StartRecoveryPasskeyRegistrationResponse200]:
    """Begin a passkey registration

     Master device only. Returns a token and the page of this hub to open in a browser
    (`/recovery/passkey?registration=<token>`), valid ten minutes. The relying party id is the host of
    the hub's public address.

    Args:
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | StartRecoveryPasskeyRegistrationResponse200]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | StartRecoveryPasskeyRegistrationResponse200 | None:
    """Begin a passkey registration

     Master device only. Returns a token and the page of this hub to open in a browser
    (`/recovery/passkey?registration=<token>`), valid ten minutes. The relying party id is the host of
    the hub's public address.

    Args:
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | StartRecoveryPasskeyRegistrationResponse200
    """

    return sync_detailed(
        pubkey=pubkey,
        client=client,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | StartRecoveryPasskeyRegistrationResponse200]:
    """Begin a passkey registration

     Master device only. Returns a token and the page of this hub to open in a browser
    (`/recovery/passkey?registration=<token>`), valid ten minutes. The relying party id is the host of
    the hub's public address.

    Args:
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | StartRecoveryPasskeyRegistrationResponse200]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | StartRecoveryPasskeyRegistrationResponse200 | None:
    """Begin a passkey registration

     Master device only. Returns a token and the page of this hub to open in a browser
    (`/recovery/passkey?registration=<token>`), valid ten minutes. The relying party id is the host of
    the hub's public address.

    Args:
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | StartRecoveryPasskeyRegistrationResponse200
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            client=client,
        )
    ).parsed
