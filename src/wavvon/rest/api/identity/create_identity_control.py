from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.control_answer import ControlAnswer
from ...models.control_record import ControlRecord
from ...types import Response


def _get_kwargs(
    pubkey: str,
    *,
    body: list[ControlRecord],
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity/{pubkey}/control".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = body_item_data.to_dict()
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ControlAnswer | None:
    if response.status_code == 200:
        response_200 = ControlAnswer.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ControlAnswer]:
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
    body: list[ControlRecord],
) -> Response[Any | ControlAnswer]:
    """Publish a control chain, or the records after what this hub holds

     Unauthenticated, like every personal-axis write: the signatures are the proof. A run that starts at
    sequence 0 is a whole chain; otherwise it extends the stored chain. A fork is settled by the fork
    rule (a recovery beats a transfer, the lower record hash beats the other recovery); two transfers
    are a `conflict`. **403** when this hub has never met the identity. **400** when a record does not
    verify. The hub forwards an advance to the other home hubs in the stored designation and tells the
    identity's sockets with the `identity_control_changed` WebSocket event.

    Args:
        pubkey (str):
        body (list[ControlRecord]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ControlAnswer]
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
    body: list[ControlRecord],
) -> Any | ControlAnswer | None:
    """Publish a control chain, or the records after what this hub holds

     Unauthenticated, like every personal-axis write: the signatures are the proof. A run that starts at
    sequence 0 is a whole chain; otherwise it extends the stored chain. A fork is settled by the fork
    rule (a recovery beats a transfer, the lower record hash beats the other recovery); two transfers
    are a `conflict`. **403** when this hub has never met the identity. **400** when a record does not
    verify. The hub forwards an advance to the other home hubs in the stored designation and tells the
    identity's sockets with the `identity_control_changed` WebSocket event.

    Args:
        pubkey (str):
        body (list[ControlRecord]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ControlAnswer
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
    body: list[ControlRecord],
) -> Response[Any | ControlAnswer]:
    """Publish a control chain, or the records after what this hub holds

     Unauthenticated, like every personal-axis write: the signatures are the proof. A run that starts at
    sequence 0 is a whole chain; otherwise it extends the stored chain. A fork is settled by the fork
    rule (a recovery beats a transfer, the lower record hash beats the other recovery); two transfers
    are a `conflict`. **403** when this hub has never met the identity. **400** when a record does not
    verify. The hub forwards an advance to the other home hubs in the stored designation and tells the
    identity's sockets with the `identity_control_changed` WebSocket event.

    Args:
        pubkey (str):
        body (list[ControlRecord]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ControlAnswer]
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
    body: list[ControlRecord],
) -> Any | ControlAnswer | None:
    """Publish a control chain, or the records after what this hub holds

     Unauthenticated, like every personal-axis write: the signatures are the proof. A run that starts at
    sequence 0 is a whole chain; otherwise it extends the stored chain. A fork is settled by the fork
    rule (a recovery beats a transfer, the lower record hash beats the other recovery); two transfers
    are a `conflict`. **403** when this hub has never met the identity. **400** when a record does not
    verify. The hub forwards an advance to the other home hubs in the stored designation and tells the
    identity's sockets with the `identity_control_changed` WebSocket event.

    Args:
        pubkey (str):
        body (list[ControlRecord]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ControlAnswer
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            client=client,
            body=body,
        )
    ).parsed
