from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recovery_request import RecoveryRequest
from ...models.recovery_request_view import RecoveryRequestView
from ...types import Response


def _get_kwargs(
    pubkey: str,
    *,
    body: RecoveryRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity/{pubkey}/recovery/requests".format(
            pubkey=quote(str(pubkey), safe=""),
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
    *,
    client: AuthenticatedClient | Client,
    body: RecoveryRequest,
) -> Response[Any | RecoveryRequestView]:
    """Open a recovery request; this hub becomes the running hub

     Called by the recovering device, which has no session: the request is signed by its new controller
    key. The hub announces the request to the other home hubs before it starts its clock. It names the
    live policy, or one from `GET /identity/{pubkey}/recovery/earlier`. **404** without a policy,
    **409** when the request was made against another head, policy or home hub list, **400** for a bad
    signature, an `opened_at` more than ten minutes from this hub's clock (sign with `now` from `GET
    /info`), a controller key the identity already used, or `running_hub` not this hub, **409** when
    three requests that passed a proof are open (unproven requests hold no place), **429** from the per-
    IP limiter. A cancel that arrived first makes the request `cancelled` from the start.

    Args:
        pubkey (str):
        body (RecoveryRequest): Signed by the new controller key (wire-format.md,
            `wavvon/recovery-request/v2`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryRequestView]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    body: RecoveryRequest,
) -> Any | RecoveryRequestView | None:
    """Open a recovery request; this hub becomes the running hub

     Called by the recovering device, which has no session: the request is signed by its new controller
    key. The hub announces the request to the other home hubs before it starts its clock. It names the
    live policy, or one from `GET /identity/{pubkey}/recovery/earlier`. **404** without a policy,
    **409** when the request was made against another head, policy or home hub list, **400** for a bad
    signature, an `opened_at` more than ten minutes from this hub's clock (sign with `now` from `GET
    /info`), a controller key the identity already used, or `running_hub` not this hub, **409** when
    three requests that passed a proof are open (unproven requests hold no place), **429** from the per-
    IP limiter. A cancel that arrived first makes the request `cancelled` from the start.

    Args:
        pubkey (str):
        body (RecoveryRequest): Signed by the new controller key (wire-format.md,
            `wavvon/recovery-request/v2`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryRequestView
    """

    return sync_detailed(
        pubkey=pubkey,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    body: RecoveryRequest,
) -> Response[Any | RecoveryRequestView]:
    """Open a recovery request; this hub becomes the running hub

     Called by the recovering device, which has no session: the request is signed by its new controller
    key. The hub announces the request to the other home hubs before it starts its clock. It names the
    live policy, or one from `GET /identity/{pubkey}/recovery/earlier`. **404** without a policy,
    **409** when the request was made against another head, policy or home hub list, **400** for a bad
    signature, an `opened_at` more than ten minutes from this hub's clock (sign with `now` from `GET
    /info`), a controller key the identity already used, or `running_hub` not this hub, **409** when
    three requests that passed a proof are open (unproven requests hold no place), **429** from the per-
    IP limiter. A cancel that arrived first makes the request `cancelled` from the start.

    Args:
        pubkey (str):
        body (RecoveryRequest): Signed by the new controller key (wire-format.md,
            `wavvon/recovery-request/v2`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryRequestView]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    body: RecoveryRequest,
) -> Any | RecoveryRequestView | None:
    """Open a recovery request; this hub becomes the running hub

     Called by the recovering device, which has no session: the request is signed by its new controller
    key. The hub announces the request to the other home hubs before it starts its clock. It names the
    live policy, or one from `GET /identity/{pubkey}/recovery/earlier`. **404** without a policy,
    **409** when the request was made against another head, policy or home hub list, **400** for a bad
    signature, an `opened_at` more than ten minutes from this hub's clock (sign with `now` from `GET
    /info`), a controller key the identity already used, or `running_hub` not this hub, **409** when
    three requests that passed a proof are open (unproven requests hold no place), **429** from the per-
    IP limiter. A cancel that arrived first makes the request `cancelled` from the start.

    Args:
        pubkey (str):
        body (RecoveryRequest): Signed by the new controller key (wire-format.md,
            `wavvon/recovery-request/v2`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryRequestView
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            client=client,
            body=body,
        )
    ).parsed
