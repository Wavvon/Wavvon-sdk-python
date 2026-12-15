from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.reject_hub_pending_body import RejectHubPendingBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pubkey: str,
    *,
    body: RejectHubPendingBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/hub/pending/{pubkey}/reject".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | None:
    if response.status_code == 204:
        return None

    if response.status_code == 404:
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
    body: RejectHubPendingBody | Unset = UNSET,
) -> Response[Any]:
    """Reject a pending joiner (hub.admission)

     Works for any pending joiner, with or without an application (hubs advertising
    `admission.rejectany`; older hubs answer 404 without one). The joiner stays pending, reads the
    optional reason at `GET /application/status`, and may apply again after a cooldown (seven days).
    They leave the approval queue until then; a joiner refused without an application re-enters the
    queue when the cooldown ends.

    Args:
        pubkey (str):
        body (RejectHubPendingBody | Unset):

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
    body: RejectHubPendingBody | Unset = UNSET,
) -> Response[Any]:
    """Reject a pending joiner (hub.admission)

     Works for any pending joiner, with or without an application (hubs advertising
    `admission.rejectany`; older hubs answer 404 without one). The joiner stays pending, reads the
    optional reason at `GET /application/status`, and may apply again after a cooldown (seven days).
    They leave the approval queue until then; a joiner refused without an application re-enters the
    queue when the cooldown ends.

    Args:
        pubkey (str):
        body (RejectHubPendingBody | Unset):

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
