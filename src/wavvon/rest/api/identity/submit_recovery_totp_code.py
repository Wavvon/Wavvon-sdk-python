from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recovery_request_view import RecoveryRequestView
from ...models.submit_recovery_totp_code_body import SubmitRecoveryTotpCodeBody
from ...types import Response


def _get_kwargs(
    pubkey: str,
    request_id: str,
    *,
    body: SubmitRecoveryTotpCodeBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity/{pubkey}/recovery/requests/{request_id}/totp".format(
            pubkey=quote(str(pubkey), safe=""),
            request_id=quote(str(request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RecoveryRequestView | None:
    if response.status_code == 200:
        response_200 = RecoveryRequestView.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RecoveryRequestView]:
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
    body: SubmitRecoveryTotpCodeBody,
) -> Response[Any | RecoveryRequestView]:
    """Prove an authenticator factor with a code

     Sent to the hub running the request, signed by the request's new controller key (wire-format.md,
    "Authenticator code"). A good code becomes an attestation signed with the hub key, stored and
    forwarded like any proof. A time step that was used is refused; five wrong codes for one request and
    factor close it (**429**).

    Args:
        pubkey (str):
        request_id (str):
        body (SubmitRecoveryTotpCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryRequestView]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        request_id=request_id,
        body=body,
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
    body: SubmitRecoveryTotpCodeBody,
) -> Any | RecoveryRequestView | None:
    """Prove an authenticator factor with a code

     Sent to the hub running the request, signed by the request's new controller key (wire-format.md,
    "Authenticator code"). A good code becomes an attestation signed with the hub key, stored and
    forwarded like any proof. A time step that was used is refused; five wrong codes for one request and
    factor close it (**429**).

    Args:
        pubkey (str):
        request_id (str):
        body (SubmitRecoveryTotpCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryRequestView
    """

    return sync_detailed(
        pubkey=pubkey,
        request_id=request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitRecoveryTotpCodeBody,
) -> Response[Any | RecoveryRequestView]:
    """Prove an authenticator factor with a code

     Sent to the hub running the request, signed by the request's new controller key (wire-format.md,
    "Authenticator code"). A good code becomes an attestation signed with the hub key, stored and
    forwarded like any proof. A time step that was used is refused; five wrong codes for one request and
    factor close it (**429**).

    Args:
        pubkey (str):
        request_id (str):
        body (SubmitRecoveryTotpCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryRequestView]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        request_id=request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SubmitRecoveryTotpCodeBody,
) -> Any | RecoveryRequestView | None:
    """Prove an authenticator factor with a code

     Sent to the hub running the request, signed by the request's new controller key (wire-format.md,
    "Authenticator code"). A good code becomes an attestation signed with the hub key, stored and
    forwarded like any proof. A time step that was used is refused; five wrong codes for one request and
    factor close it (**429**).

    Args:
        pubkey (str):
        request_id (str):
        body (SubmitRecoveryTotpCodeBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryRequestView
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            request_id=request_id,
            client=client,
            body=body,
        )
    ).parsed
