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
        "url": "/federation/recovery/{pubkey}/request".format(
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
    """The running hub announces a request to this hub

     Hub-to-hub. Same checks as opening one, except that `running_hub` must be another home hub of the
    policy and the clock-skew check does not apply. This hub sends `identity_recovery_requested` to
    every session of the identity and a push to every subscribed device.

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
    """The running hub announces a request to this hub

     Hub-to-hub. Same checks as opening one, except that `running_hub` must be another home hub of the
    policy and the clock-skew check does not apply. This hub sends `identity_recovery_requested` to
    every session of the identity and a push to every subscribed device.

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
    """The running hub announces a request to this hub

     Hub-to-hub. Same checks as opening one, except that `running_hub` must be another home hub of the
    policy and the clock-skew check does not apply. This hub sends `identity_recovery_requested` to
    every session of the identity and a push to every subscribed device.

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
    """The running hub announces a request to this hub

     Hub-to-hub. Same checks as opening one, except that `running_hub` must be another home hub of the
    policy and the clock-skew check does not apply. This hub sends `identity_recovery_requested` to
    every session of the identity and a push to every subscribed device.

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
