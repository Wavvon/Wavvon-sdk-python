from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.reorder_roles_body import ReorderRolesBody
from ...models.role import Role
from ...types import Response


def _get_kwargs(
    *,
    body: ReorderRolesBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/roles/order",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[Role] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = Role.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | list[Role]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ReorderRolesBody,
) -> Response[Any | list[Role]]:
    """Reorder every role below the caller in one call (roles.manage)

     `role_ids` must name exactly the roles the caller may move: every role except `builtin-owner` whose
    priority is below the caller's highest. `builtin-everyone` is movable too (capability
    `roles.order.everyone`), so a role can rank below it; a request that leaves it out keeps it where it
    is. They keep the priorities they held between them, handed out in the new order (equal ones nudged
    apart), in one transaction. Capability `roles.order`.

    Args:
        body (ReorderRolesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[Role]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ReorderRolesBody,
) -> Any | list[Role] | None:
    """Reorder every role below the caller in one call (roles.manage)

     `role_ids` must name exactly the roles the caller may move: every role except `builtin-owner` whose
    priority is below the caller's highest. `builtin-everyone` is movable too (capability
    `roles.order.everyone`), so a role can rank below it; a request that leaves it out keeps it where it
    is. They keep the priorities they held between them, handed out in the new order (equal ones nudged
    apart), in one transaction. Capability `roles.order`.

    Args:
        body (ReorderRolesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[Role]
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ReorderRolesBody,
) -> Response[Any | list[Role]]:
    """Reorder every role below the caller in one call (roles.manage)

     `role_ids` must name exactly the roles the caller may move: every role except `builtin-owner` whose
    priority is below the caller's highest. `builtin-everyone` is movable too (capability
    `roles.order.everyone`), so a role can rank below it; a request that leaves it out keeps it where it
    is. They keep the priorities they held between them, handed out in the new order (equal ones nudged
    apart), in one transaction. Capability `roles.order`.

    Args:
        body (ReorderRolesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[Role]]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ReorderRolesBody,
) -> Any | list[Role] | None:
    """Reorder every role below the caller in one call (roles.manage)

     `role_ids` must name exactly the roles the caller may move: every role except `builtin-owner` whose
    priority is below the caller's highest. `builtin-everyone` is movable too (capability
    `roles.order.everyone`), so a role can rank below it; a request that leaves it out keeps it where it
    is. They keep the priorities they held between them, handed out in the new order (equal ones nudged
    apart), in one transaction. Capability `roles.order`.

    Args:
        body (ReorderRolesBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[Role]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
