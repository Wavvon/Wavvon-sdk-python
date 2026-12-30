from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recovery_policy import RecoveryPolicy
from ...types import Response


def _get_kwargs(
    pubkey: str,
    *,
    body: RecoveryPolicy,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/identity/{pubkey}/recovery-policy".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 400:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 409:
        return None

    if response.status_code == 422:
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
    *,
    client: AuthenticatedClient | Client,
    body: RecoveryPolicy,
) -> Response[Any]:
    """Store a controller-signed recovery policy

     Unauthenticated like every personal-axis write: the signature is the proof. The head of the control
    chain must carry the policy's hash (capability `recovery.anchored`), so a client first posts a
    transfer to a new controller key that carries it. A higher `sequence` replaces the stored policy;
    open requests go on against the policy they name and then need every guardian. **422** when the
    policy breaks the rules (no guardians, K outside 1..guardians, a wait under a day or over 90) or the
    chain does not carry it. A hub without the capability `recovery.simple` also answers it to fewer
    than 2 guardians, K = 1 and a policy a single home hub could complete. **400** when the signature is
    not a live controller's. **409** when the home hubs are not the stored home hub list, the sequence
    does not exceed the stored one, or a locked request is running. **403** when this hub is not a home
    hub in the policy.

    Args:
        pubkey (str):
        body (RecoveryPolicy): What the user chose and signed (wire-format.md, `wavvon/recovery-
            policy/v1`). Highest `sequence` wins.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    body: RecoveryPolicy,
) -> Response[Any]:
    """Store a controller-signed recovery policy

     Unauthenticated like every personal-axis write: the signature is the proof. The head of the control
    chain must carry the policy's hash (capability `recovery.anchored`), so a client first posts a
    transfer to a new controller key that carries it. A higher `sequence` replaces the stored policy;
    open requests go on against the policy they name and then need every guardian. **422** when the
    policy breaks the rules (no guardians, K outside 1..guardians, a wait under a day or over 90) or the
    chain does not carry it. A hub without the capability `recovery.simple` also answers it to fewer
    than 2 guardians, K = 1 and a policy a single home hub could complete. **400** when the signature is
    not a live controller's. **409** when the home hubs are not the stored home hub list, the sequence
    does not exceed the stored one, or a locked request is running. **403** when this hub is not a home
    hub in the policy.

    Args:
        pubkey (str):
        body (RecoveryPolicy): What the user chose and signed (wire-format.md, `wavvon/recovery-
            policy/v1`). Highest `sequence` wins.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
