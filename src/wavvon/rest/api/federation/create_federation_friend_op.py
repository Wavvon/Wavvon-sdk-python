from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_federation_friend_op_body import CreateFederationFriendOpBody
from ...types import Response


def _get_kwargs(
    *,
    body: CreateFederationFriendOpBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/federation/friends",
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

    if response.status_code == 403:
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
    *,
    client: AuthenticatedClient | Client,
    body: CreateFederationFriendOpBody,
) -> Response[Any]:
    """Receive a friend operation from a peer hub

     Called hub-to-hub with a peer token. `kind` is `request` (the requester asked the target), `accept`
    (the target accepted) or `remove` (the requester removed the friendship). Applied only when this hub
    holds the home hub list of one of the two people (404 otherwise), and only when `actor_hub_url` is
    on the acting person's signed home hub list and is the calling hub (403 otherwise; 502 when that hub
    cannot be reached to check). The sending hub queues it until it gets an answer (Wavvon-server#733).

    Args:
        body (CreateFederationFriendOpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFederationFriendOpBody,
) -> Response[Any]:
    """Receive a friend operation from a peer hub

     Called hub-to-hub with a peer token. `kind` is `request` (the requester asked the target), `accept`
    (the target accepted) or `remove` (the requester removed the friendship). Applied only when this hub
    holds the home hub list of one of the two people (404 otherwise), and only when `actor_hub_url` is
    on the acting person's signed home hub list and is the calling hub (403 otherwise; 502 when that hub
    cannot be reached to check). The sending hub queues it until it gets an answer (Wavvon-server#733).

    Args:
        body (CreateFederationFriendOpBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
