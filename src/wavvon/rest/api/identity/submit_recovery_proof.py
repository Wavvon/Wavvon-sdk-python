from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.factor_proof import FactorProof
from ...models.recovery_request_view import RecoveryRequestView
from ...types import Response


def _get_kwargs(
    pubkey: str,
    request_id: str,
    *,
    body: FactorProof,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity/{pubkey}/recovery/requests/{request_id}/proofs".format(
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
    body: FactorProof,
) -> Response[Any | RecoveryRequestView]:
    """Prove one guardian factor of an open request

     Verified against the policy: a phrase signature, a WebAuthn assertion, a friend's approval, or a hub
    attestation (TOTP, admin) signed by the right hub. The hub forwards a new proof to the other home
    hubs. When every factor of the policy is proven the request is locked (unless there is only one, or
    a single home hub could prove them all): no cancel, transfer or new policy until it completes or
    expires. **409** when the request is not open (cancelled, void, completed, expired) or its head or
    policy changed; **400** when the proof does not verify.

    Args:
        pubkey (str):
        request_id (str):
        body (FactorProof): One proof of one factor, tagged by `kind`. `phrase`: `{factor_id,
            signature}`. `totp` and `admin`: `{attestation}`, a hub-signed `FactorAttestation`.
            `passkey`: `{factor_id, hub_pubkey, assertion}` with the WebAuthn assertion. `friend`:
            `{factor_id, approval}`, a `GuardianApproval` with the friend's cert and chain (wire-
            format.md).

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
    body: FactorProof,
) -> Any | RecoveryRequestView | None:
    """Prove one guardian factor of an open request

     Verified against the policy: a phrase signature, a WebAuthn assertion, a friend's approval, or a hub
    attestation (TOTP, admin) signed by the right hub. The hub forwards a new proof to the other home
    hubs. When every factor of the policy is proven the request is locked (unless there is only one, or
    a single home hub could prove them all): no cancel, transfer or new policy until it completes or
    expires. **409** when the request is not open (cancelled, void, completed, expired) or its head or
    policy changed; **400** when the proof does not verify.

    Args:
        pubkey (str):
        request_id (str):
        body (FactorProof): One proof of one factor, tagged by `kind`. `phrase`: `{factor_id,
            signature}`. `totp` and `admin`: `{attestation}`, a hub-signed `FactorAttestation`.
            `passkey`: `{factor_id, hub_pubkey, assertion}` with the WebAuthn assertion. `friend`:
            `{factor_id, approval}`, a `GuardianApproval` with the friend's cert and chain (wire-
            format.md).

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
    body: FactorProof,
) -> Response[Any | RecoveryRequestView]:
    """Prove one guardian factor of an open request

     Verified against the policy: a phrase signature, a WebAuthn assertion, a friend's approval, or a hub
    attestation (TOTP, admin) signed by the right hub. The hub forwards a new proof to the other home
    hubs. When every factor of the policy is proven the request is locked (unless there is only one, or
    a single home hub could prove them all): no cancel, transfer or new policy until it completes or
    expires. **409** when the request is not open (cancelled, void, completed, expired) or its head or
    policy changed; **400** when the proof does not verify.

    Args:
        pubkey (str):
        request_id (str):
        body (FactorProof): One proof of one factor, tagged by `kind`. `phrase`: `{factor_id,
            signature}`. `totp` and `admin`: `{attestation}`, a hub-signed `FactorAttestation`.
            `passkey`: `{factor_id, hub_pubkey, assertion}` with the WebAuthn assertion. `friend`:
            `{factor_id, approval}`, a `GuardianApproval` with the friend's cert and chain (wire-
            format.md).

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
    body: FactorProof,
) -> Any | RecoveryRequestView | None:
    """Prove one guardian factor of an open request

     Verified against the policy: a phrase signature, a WebAuthn assertion, a friend's approval, or a hub
    attestation (TOTP, admin) signed by the right hub. The hub forwards a new proof to the other home
    hubs. When every factor of the policy is proven the request is locked (unless there is only one, or
    a single home hub could prove them all): no cancel, transfer or new policy until it completes or
    expires. **409** when the request is not open (cancelled, void, completed, expired) or its head or
    policy changed; **400** when the proof does not verify.

    Args:
        pubkey (str):
        request_id (str):
        body (FactorProof): One proof of one factor, tagged by `kind`. `phrase`: `{factor_id,
            signature}`. `totp` and `admin`: `{attestation}`, a hub-signed `FactorAttestation`.
            `passkey`: `{factor_id, hub_pubkey, assertion}` with the WebAuthn assertion. `friend`:
            `{factor_id, approval}`, a `GuardianApproval` with the friend's cert and chain (wire-
            format.md).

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
