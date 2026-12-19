from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.finish_recovery_passkey_registration_body import (
    FinishRecoveryPasskeyRegistrationBody,
)
from ...models.finish_recovery_passkey_registration_response_200 import (
    FinishRecoveryPasskeyRegistrationResponse200,
)
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: FinishRecoveryPasskeyRegistrationBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/recovery/passkey/registrations/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | FinishRecoveryPasskeyRegistrationResponse200 | None:
    if response.status_code == 200:
        response_200 = FinishRecoveryPasskeyRegistrationResponse200.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | FinishRecoveryPasskeyRegistrationResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: FinishRecoveryPasskeyRegistrationBody,
) -> Response[Any | FinishRecoveryPasskeyRegistrationResponse200]:
    """Report a created passkey

     The page reports the credential, the create clientDataJSON and an assertion over the same challenge,
    which proves the key is held. One use. **400** when the ceremony was not run for this registration.

    Args:
        token (str):
        body (FinishRecoveryPasskeyRegistrationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FinishRecoveryPasskeyRegistrationResponse200]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: FinishRecoveryPasskeyRegistrationBody,
) -> Any | FinishRecoveryPasskeyRegistrationResponse200 | None:
    """Report a created passkey

     The page reports the credential, the create clientDataJSON and an assertion over the same challenge,
    which proves the key is held. One use. **400** when the ceremony was not run for this registration.

    Args:
        token (str):
        body (FinishRecoveryPasskeyRegistrationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FinishRecoveryPasskeyRegistrationResponse200
    """

    return sync_detailed(
        token=token,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: FinishRecoveryPasskeyRegistrationBody,
) -> Response[Any | FinishRecoveryPasskeyRegistrationResponse200]:
    """Report a created passkey

     The page reports the credential, the create clientDataJSON and an assertion over the same challenge,
    which proves the key is held. One use. **400** when the ceremony was not run for this registration.

    Args:
        token (str):
        body (FinishRecoveryPasskeyRegistrationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FinishRecoveryPasskeyRegistrationResponse200]
    """

    kwargs = _get_kwargs(
        token=token,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    body: FinishRecoveryPasskeyRegistrationBody,
) -> Any | FinishRecoveryPasskeyRegistrationResponse200 | None:
    """Report a created passkey

     The page reports the credential, the create clientDataJSON and an assertion over the same challenge,
    which proves the key is held. One use. **400** when the ceremony was not run for this registration.

    Args:
        token (str):
        body (FinishRecoveryPasskeyRegistrationBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FinishRecoveryPasskeyRegistrationResponse200
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
