from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.finish_recovery_passkey_lookup_body import (
    FinishRecoveryPasskeyLookupBody,
)
from ...models.recovery_passkey_lookup import RecoveryPasskeyLookup
from ...types import Response


def _get_kwargs(
    token: str,
    *,
    body: FinishRecoveryPasskeyLookupBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/recovery/passkey/lookups/{token}".format(
            token=quote(str(token), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RecoveryPasskeyLookup | None:
    if response.status_code == 200:
        response_200 = RecoveryPasskeyLookup.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 422:
        response_422 = cast(Any, None)
        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RecoveryPasskeyLookup]:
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
    body: FinishRecoveryPasskeyLookupBody,
) -> Response[Any | RecoveryPasskeyLookup]:
    """Report the passkey assertion

     The page reports the assertion over the lookup's challenge. Every identity that registered this
    credential at this hub counts only when the assertion verifies under the public key it registered.
    An assertion that names nobody answers an empty list and leaves the lookup open (the browser may
    have offered the wrong passkey first); one that names an identity is kept, and a later report is
    **409**.

    Args:
        token (str):
        body (FinishRecoveryPasskeyLookupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryPasskeyLookup]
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
    body: FinishRecoveryPasskeyLookupBody,
) -> Any | RecoveryPasskeyLookup | None:
    """Report the passkey assertion

     The page reports the assertion over the lookup's challenge. Every identity that registered this
    credential at this hub counts only when the assertion verifies under the public key it registered.
    An assertion that names nobody answers an empty list and leaves the lookup open (the browser may
    have offered the wrong passkey first); one that names an identity is kept, and a later report is
    **409**.

    Args:
        token (str):
        body (FinishRecoveryPasskeyLookupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryPasskeyLookup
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
    body: FinishRecoveryPasskeyLookupBody,
) -> Response[Any | RecoveryPasskeyLookup]:
    """Report the passkey assertion

     The page reports the assertion over the lookup's challenge. Every identity that registered this
    credential at this hub counts only when the assertion verifies under the public key it registered.
    An assertion that names nobody answers an empty list and leaves the lookup open (the browser may
    have offered the wrong passkey first); one that names an identity is kept, and a later report is
    **409**.

    Args:
        token (str):
        body (FinishRecoveryPasskeyLookupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryPasskeyLookup]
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
    body: FinishRecoveryPasskeyLookupBody,
) -> Any | RecoveryPasskeyLookup | None:
    """Report the passkey assertion

     The page reports the assertion over the lookup's challenge. Every identity that registered this
    credential at this hub counts only when the assertion verifies under the public key it registered.
    An assertion that names nobody answers an empty list and leaves the lookup open (the browser may
    have offered the wrong passkey first); one that names an identity is kept, and a later report is
    **409**.

    Args:
        token (str):
        body (FinishRecoveryPasskeyLookupBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryPasskeyLookup
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            body=body,
        )
    ).parsed
