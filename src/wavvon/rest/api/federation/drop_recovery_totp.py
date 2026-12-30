from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.drop_recovery_totp_body import DropRecoveryTotpBody
from ...types import Response


def _get_kwargs(
    pubkey: str,
    factor_id: str,
    *,
    body: DropRecoveryTotpBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/federation/recovery-totp/{pubkey}/{factor_id}/drop".format(
            pubkey=quote(str(pubkey), safe=""),
            factor_id=quote(str(factor_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | None:
    if response.status_code == 204:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 409:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any]:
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
    body: DropRecoveryTotpBody,
) -> Response[Any]:
    """A home hub says the master took back an authenticator

     Hub-to-hub, with the same checks on the sender as the copy.

    Args:
        pubkey (str):
        factor_id (str):
        body (DropRecoveryTotpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        factor_id=factor_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    pubkey: str,
    factor_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DropRecoveryTotpBody,
) -> Response[Any]:
    """A home hub says the master took back an authenticator

     Hub-to-hub, with the same checks on the sender as the copy.

    Args:
        pubkey (str):
        factor_id (str):
        body (DropRecoveryTotpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        factor_id=factor_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
