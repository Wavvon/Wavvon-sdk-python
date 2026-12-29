from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.poll_detail import PollDetail
from ...types import UNSET, Response, Unset


def _get_kwargs(
    poll_id: str,
    *,
    channel_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["channel_id"] = channel_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/polls/{poll_id}".format(
            poll_id=quote(str(poll_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PollDetail | None:
    if response.status_code == 200:
        response_200 = PollDetail.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PollDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    poll_id: str,
    *,
    client: AuthenticatedClient | Client,
    channel_id: str | Unset = UNSET,
) -> Response[PollDetail]:
    """Get a poll with vote totals and the caller's vote

    Args:
        poll_id (str):
        channel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PollDetail]
    """

    kwargs = _get_kwargs(
        poll_id=poll_id,
        channel_id=channel_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    poll_id: str,
    *,
    client: AuthenticatedClient | Client,
    channel_id: str | Unset = UNSET,
) -> PollDetail | None:
    """Get a poll with vote totals and the caller's vote

    Args:
        poll_id (str):
        channel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PollDetail
    """

    return sync_detailed(
        poll_id=poll_id,
        client=client,
        channel_id=channel_id,
    ).parsed


async def asyncio_detailed(
    poll_id: str,
    *,
    client: AuthenticatedClient | Client,
    channel_id: str | Unset = UNSET,
) -> Response[PollDetail]:
    """Get a poll with vote totals and the caller's vote

    Args:
        poll_id (str):
        channel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PollDetail]
    """

    kwargs = _get_kwargs(
        poll_id=poll_id,
        channel_id=channel_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    poll_id: str,
    *,
    client: AuthenticatedClient | Client,
    channel_id: str | Unset = UNSET,
) -> PollDetail | None:
    """Get a poll with vote totals and the caller's vote

    Args:
        poll_id (str):
        channel_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PollDetail
    """

    return (
        await asyncio_detailed(
            poll_id=poll_id,
            client=client,
            channel_id=channel_id,
        )
    ).parsed
