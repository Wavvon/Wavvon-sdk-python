from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/widget/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | str | None:
    if response.status_code == 200:
        response_200 = response.text
        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | str]:
    """A saved widget as a page for an iframe, or as data with a `.json` suffix

     Public, unauthenticated, rate limited per address and cached for ten seconds per widget (dropped
    when the widget is updated or deleted). `/widget/{id}` is script-free HTML whose Content-Security-
    Policy allows any site to frame it (`default-src 'none'; style-src 'unsafe-inline'; img-src data:
    'self'; frame-ancestors *`). `/widget/{id}.json` is the same widget's data, served with `Access-
    Control-Allow-Origin: *`. A deleted or unknown id answers 404 on both. The page's own words are
    English; the widget's labels replace them. Capability `hub.widgets`.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | str | None:
    """A saved widget as a page for an iframe, or as data with a `.json` suffix

     Public, unauthenticated, rate limited per address and cached for ten seconds per widget (dropped
    when the widget is updated or deleted). `/widget/{id}` is script-free HTML whose Content-Security-
    Policy allows any site to frame it (`default-src 'none'; style-src 'unsafe-inline'; img-src data:
    'self'; frame-ancestors *`). `/widget/{id}.json` is the same widget's data, served with `Access-
    Control-Allow-Origin: *`. A deleted or unknown id answers 404 on both. The page's own words are
    English; the widget's labels replace them. Capability `hub.widgets`.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[Any | str]:
    """A saved widget as a page for an iframe, or as data with a `.json` suffix

     Public, unauthenticated, rate limited per address and cached for ten seconds per widget (dropped
    when the widget is updated or deleted). `/widget/{id}` is script-free HTML whose Content-Security-
    Policy allows any site to frame it (`default-src 'none'; style-src 'unsafe-inline'; img-src data:
    'self'; frame-ancestors *`). `/widget/{id}.json` is the same widget's data, served with `Access-
    Control-Allow-Origin: *`. A deleted or unknown id answers 404 on both. The page's own words are
    English; the widget's labels replace them. Capability `hub.widgets`.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Any | str | None:
    """A saved widget as a page for an iframe, or as data with a `.json` suffix

     Public, unauthenticated, rate limited per address and cached for ten seconds per widget (dropped
    when the widget is updated or deleted). `/widget/{id}` is script-free HTML whose Content-Security-
    Policy allows any site to frame it (`default-src 'none'; style-src 'unsafe-inline'; img-src data:
    'self'; frame-ancestors *`). `/widget/{id}.json` is the same widget's data, served with `Access-
    Control-Allow-Origin: *`. A deleted or unknown id answers 404 on both. The page's own words are
    English; the widget's labels replace them. Capability `hub.widgets`.

    Args:
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
