from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invite_client import InviteClient
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/invite-clients",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[InviteClient] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = InviteClient.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[InviteClient]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[InviteClient]]:
    """The clients an invite offers (public)

     The "Open with..." list the hub admin keeps, in the order they gave. The hosted web client
    (`WAVVON_WEB_CLIENT`), if any, is not in it: it is the hub's own address. At most 20 entries, so the
    list is not paged. A client opens an entry as described on `InviteClient.kind`. Capability
    `invite.clients`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[InviteClient]]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> list[InviteClient] | None:
    """The clients an invite offers (public)

     The "Open with..." list the hub admin keeps, in the order they gave. The hosted web client
    (`WAVVON_WEB_CLIENT`), if any, is not in it: it is the hub's own address. At most 20 entries, so the
    list is not paged. A client opens an entry as described on `InviteClient.kind`. Capability
    `invite.clients`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[InviteClient]
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[InviteClient]]:
    """The clients an invite offers (public)

     The "Open with..." list the hub admin keeps, in the order they gave. The hosted web client
    (`WAVVON_WEB_CLIENT`), if any, is not in it: it is the hub's own address. At most 20 entries, so the
    list is not paged. A client opens an entry as described on `InviteClient.kind`. Capability
    `invite.clients`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[InviteClient]]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> list[InviteClient] | None:
    """The clients an invite offers (public)

     The "Open with..." list the hub admin keeps, in the order they gave. The hosted web client
    (`WAVVON_WEB_CLIENT`), if any, is not in it: it is the hub's own address. At most 20 entries, so the
    list is not paged. A client opens an entry as described on `InviteClient.kind`. Capability
    `invite.clients`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[InviteClient]
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
