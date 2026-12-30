from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recovery_cancel import RecoveryCancel
from ...models.recovery_cancel_answer import RecoveryCancelAnswer
from ...types import Response


def _get_kwargs(
    pubkey: str,
    *,
    body: RecoveryCancel,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity/{pubkey}/recovery/cancel".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RecoveryCancelAnswer | None:
    if response.status_code == 200:
        response_200 = RecoveryCancelAnswer.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RecoveryCancelAnswer]:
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
    body: RecoveryCancel,
) -> Response[Any | RecoveryCancelAnswer]:
    """The master stops a recovery request

     Signed by the head's controller key: only the master cancels. Any home hub takes it and forwards it
    to the others, the running hub included. A cancel for a request this hub has not heard of yet is
    kept, so the request is born cancelled. **409** when the request is locked (every guardian proven):
    "This recovery used all your guardians and cannot be cancelled." Also **409** for a request that
    starts from a policy replaced since, which needs every guardian, unless that policy never locks.

    Args:
        pubkey (str):
        body (RecoveryCancel): Signed by the head's controller key (`wavvon/recovery-cancel/v1`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryCancelAnswer]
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
    body: RecoveryCancel,
) -> Any | RecoveryCancelAnswer | None:
    """The master stops a recovery request

     Signed by the head's controller key: only the master cancels. Any home hub takes it and forwards it
    to the others, the running hub included. A cancel for a request this hub has not heard of yet is
    kept, so the request is born cancelled. **409** when the request is locked (every guardian proven):
    "This recovery used all your guardians and cannot be cancelled." Also **409** for a request that
    starts from a policy replaced since, which needs every guardian, unless that policy never locks.

    Args:
        pubkey (str):
        body (RecoveryCancel): Signed by the head's controller key (`wavvon/recovery-cancel/v1`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryCancelAnswer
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
    body: RecoveryCancel,
) -> Response[Any | RecoveryCancelAnswer]:
    """The master stops a recovery request

     Signed by the head's controller key: only the master cancels. Any home hub takes it and forwards it
    to the others, the running hub included. A cancel for a request this hub has not heard of yet is
    kept, so the request is born cancelled. **409** when the request is locked (every guardian proven):
    "This recovery used all your guardians and cannot be cancelled." Also **409** for a request that
    starts from a policy replaced since, which needs every guardian, unless that policy never locks.

    Args:
        pubkey (str):
        body (RecoveryCancel): Signed by the head's controller key (`wavvon/recovery-cancel/v1`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RecoveryCancelAnswer]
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
    body: RecoveryCancel,
) -> Any | RecoveryCancelAnswer | None:
    """The master stops a recovery request

     Signed by the head's controller key: only the master cancels. Any home hub takes it and forwards it
    to the others, the running hub included. A cancel for a request this hub has not heard of yet is
    kept, so the request is born cancelled. **409** when the request is locked (every guardian proven):
    "This recovery used all your guardians and cannot be cancelled." Also **409** for a request that
    starts from a policy replaced since, which needs every guardian, unless that policy never locks.

    Args:
        pubkey (str):
        body (RecoveryCancel): Signed by the head's controller key (`wavvon/recovery-cancel/v1`).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RecoveryCancelAnswer
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            client=client,
            body=body,
        )
    ).parsed
