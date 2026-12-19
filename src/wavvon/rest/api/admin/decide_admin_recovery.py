from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.decide_admin_recovery_body import DecideAdminRecoveryBody
from ...models.decide_admin_recovery_response_200 import DecideAdminRecoveryResponse200
from ...types import Response


def _get_kwargs(
    request_hash: str,
    *,
    body: DecideAdminRecoveryBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/admin/identity-recovery/{request_hash}/decision".format(
            request_hash=quote(str(request_hash), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | DecideAdminRecoveryResponse200 | None:
    if response.status_code == 200:
        response_200 = DecideAdminRecoveryResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | DecideAdminRecoveryResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    request_hash: str,
    *,
    client: AuthenticatedClient | Client,
    body: DecideAdminRecoveryBody,
) -> Response[Any | DecideAdminRecoveryResponse200]:
    """Approve or decline as an admin guardian

     Needs `identity.recovery.approve`. An approval is a hub-signed attestation kept here and forwarded
    to the other home hubs; a decline is only recorded.

    Args:
        request_hash (str):
        body (DecideAdminRecoveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DecideAdminRecoveryResponse200]
    """

    kwargs = _get_kwargs(
        request_hash=request_hash,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    request_hash: str,
    *,
    client: AuthenticatedClient | Client,
    body: DecideAdminRecoveryBody,
) -> Any | DecideAdminRecoveryResponse200 | None:
    """Approve or decline as an admin guardian

     Needs `identity.recovery.approve`. An approval is a hub-signed attestation kept here and forwarded
    to the other home hubs; a decline is only recorded.

    Args:
        request_hash (str):
        body (DecideAdminRecoveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DecideAdminRecoveryResponse200
    """

    return sync_detailed(
        request_hash=request_hash,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    request_hash: str,
    *,
    client: AuthenticatedClient | Client,
    body: DecideAdminRecoveryBody,
) -> Response[Any | DecideAdminRecoveryResponse200]:
    """Approve or decline as an admin guardian

     Needs `identity.recovery.approve`. An approval is a hub-signed attestation kept here and forwarded
    to the other home hubs; a decline is only recorded.

    Args:
        request_hash (str):
        body (DecideAdminRecoveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | DecideAdminRecoveryResponse200]
    """

    kwargs = _get_kwargs(
        request_hash=request_hash,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    request_hash: str,
    *,
    client: AuthenticatedClient | Client,
    body: DecideAdminRecoveryBody,
) -> Any | DecideAdminRecoveryResponse200 | None:
    """Approve or decline as an admin guardian

     Needs `identity.recovery.approve`. An approval is a hub-signed attestation kept here and forwarded
    to the other home hubs; a decline is only recorded.

    Args:
        request_hash (str):
        body (DecideAdminRecoveryBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | DecideAdminRecoveryResponse200
    """

    return (
        await asyncio_detailed(
            request_hash=request_hash,
            client=client,
            body=body,
        )
    ).parsed
