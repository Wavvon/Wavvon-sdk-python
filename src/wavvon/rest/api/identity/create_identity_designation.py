from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_identity_designation_body import CreateIdentityDesignationBody
from ...types import Response


def _get_kwargs(
    pubkey: str,
    *,
    body: CreateIdentityDesignationBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity/{pubkey}/designation".format(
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
    body: CreateIdentityDesignationBody,
) -> Response[Any]:
    """Publish a controller-signed home-hub list

     Unauthenticated on purpose: a client publishes the same designation to every hub in the list it just
    signed, and holds a session with at most one of them. The list has at most 16 hubs. The signature is
    what makes it safe — you can only write your own designation, one row per identity, and only forward
    (`sequence` must exceed the stored one). It is verified against the control chain this hub holds
    (**409** when it holds none). A hub never lists itself: every entry is the user's own choice.

    **403** when this hub has never met the identity: no member carries it. Such a row could never be
    read — the lookup starts from a member — so it was only ever a way for a stranger to leave rows
    behind.

    Args:
        pubkey (str):
        body (CreateIdentityDesignationBody):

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
    body: CreateIdentityDesignationBody,
) -> Response[Any]:
    """Publish a controller-signed home-hub list

     Unauthenticated on purpose: a client publishes the same designation to every hub in the list it just
    signed, and holds a session with at most one of them. The list has at most 16 hubs. The signature is
    what makes it safe — you can only write your own designation, one row per identity, and only forward
    (`sequence` must exceed the stored one). It is verified against the control chain this hub holds
    (**409** when it holds none). A hub never lists itself: every entry is the user's own choice.

    **403** when this hub has never met the identity: no member carries it. Such a row could never be
    read — the lookup starts from a member — so it was only ever a way for a stranger to leave rows
    behind.

    Args:
        pubkey (str):
        body (CreateIdentityDesignationBody):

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
