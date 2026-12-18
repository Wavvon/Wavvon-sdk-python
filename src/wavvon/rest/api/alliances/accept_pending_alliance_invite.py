from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.accept_pending_alliance_invite_body import (
    AcceptPendingAllianceInviteBody,
)
from ...models.alliance_detail import AllianceDetail
from ...types import Response


def _get_kwargs(
    invite_id: str,
    *,
    body: AcceptPendingAllianceInviteBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/alliances/pending-invites/{invite_id}/accept".format(
            invite_id=quote(str(invite_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AllianceDetail | None:
    if response.status_code == 200:
        response_200 = AllianceDetail.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AllianceDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptPendingAllianceInviteBody,
) -> Response[AllianceDetail]:
    """Accept a pending alliance invite (manage_hub)

    Args:
        invite_id (str):
        body (AcceptPendingAllianceInviteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AllianceDetail]
    """

    kwargs = _get_kwargs(
        invite_id=invite_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptPendingAllianceInviteBody,
) -> AllianceDetail | None:
    """Accept a pending alliance invite (manage_hub)

    Args:
        invite_id (str):
        body (AcceptPendingAllianceInviteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AllianceDetail
    """

    return sync_detailed(
        invite_id=invite_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptPendingAllianceInviteBody,
) -> Response[AllianceDetail]:
    """Accept a pending alliance invite (manage_hub)

    Args:
        invite_id (str):
        body (AcceptPendingAllianceInviteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AllianceDetail]
    """

    kwargs = _get_kwargs(
        invite_id=invite_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invite_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AcceptPendingAllianceInviteBody,
) -> AllianceDetail | None:
    """Accept a pending alliance invite (manage_hub)

    Args:
        invite_id (str):
        body (AcceptPendingAllianceInviteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AllianceDetail
    """

    return (
        await asyncio_detailed(
            invite_id=invite_id,
            client=client,
            body=body,
        )
    ).parsed
