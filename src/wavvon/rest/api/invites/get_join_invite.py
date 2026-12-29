from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.invite_preview import InvitePreview
from ...types import Response


def _get_kwargs(
    code: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/join/{code}".format(
            code=quote(str(code), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | InvitePreview | None:
    if response.status_code == 200:
        response_200 = InvitePreview.from_dict(response.json())

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 410:
        response_410 = cast(Any, None)
        return response_410

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | InvitePreview]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    code: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | InvitePreview]:
    """Preview an invite (public)

     A caller that does not accept HTML gets the preview below. A browser gets the hub's own page
    instead: the hosted web client straight away when the hub hosts one and the admin lists no other
    client (or with `?client=hosted`), otherwise an "Open with..." page listing the hosted client and
    the entries of `GET /invite-clients`, or the hub's address when there is nothing to list. A retired
    code is 404 either way.

    Args:
        code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvitePreview]
    """

    kwargs = _get_kwargs(
        code=code,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    code: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | InvitePreview | None:
    """Preview an invite (public)

     A caller that does not accept HTML gets the preview below. A browser gets the hub's own page
    instead: the hosted web client straight away when the hub hosts one and the admin lists no other
    client (or with `?client=hosted`), otherwise an "Open with..." page listing the hosted client and
    the entries of `GET /invite-clients`, or the hub's address when there is nothing to list. A retired
    code is 404 either way.

    Args:
        code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvitePreview
    """

    return sync_detailed(
        code=code,
        client=client,
    ).parsed


async def asyncio_detailed(
    code: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | InvitePreview]:
    """Preview an invite (public)

     A caller that does not accept HTML gets the preview below. A browser gets the hub's own page
    instead: the hosted web client straight away when the hub hosts one and the admin lists no other
    client (or with `?client=hosted`), otherwise an "Open with..." page listing the hosted client and
    the entries of `GET /invite-clients`, or the hub's address when there is nothing to list. A retired
    code is 404 either way.

    Args:
        code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | InvitePreview]
    """

    kwargs = _get_kwargs(
        code=code,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    code: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | InvitePreview | None:
    """Preview an invite (public)

     A caller that does not accept HTML gets the preview below. A browser gets the hub's own page
    instead: the hosted web client straight away when the hub hosts one and the admin lists no other
    client (or with `?client=hosted`), otherwise an "Open with..." page listing the hosted client and
    the entries of `GET /invite-clients`, or the hub's address when there is nothing to list. A retired
    code is 404 either way.

    Args:
        code (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | InvitePreview
    """

    return (
        await asyncio_detailed(
            code=code,
            client=client,
        )
    ).parsed
