from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.submit_survey_body import SubmitSurveyBody
from ...types import Response


def _get_kwargs(
    *,
    body: SubmitSurveyBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/survey/submit",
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
    *,
    client: AuthenticatedClient | Client,
    body: SubmitSurveyBody,
) -> Response[Any]:
    """Submit survey answers

     The survey runs after joining and decides nothing about admission:
    `approval_status` never changes and `next_state` is always
    `approved` (older hubs answered `pending` when free text was given).
    Chosen answers give their roles and show their channels; free text is
    stored for moderators and earns nothing.

    Answering again (capability `channels.browse`) replaces the previous
    answers: their channels give way to the new ones (the member's own
    choices stay), and roles the previous answers granted and these do not
    are removed (never a role given by hand).

    Args:
        body (SubmitSurveyBody):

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
    body: SubmitSurveyBody,
) -> Response[Any]:
    """Submit survey answers

     The survey runs after joining and decides nothing about admission:
    `approval_status` never changes and `next_state` is always
    `approved` (older hubs answered `pending` when free text was given).
    Chosen answers give their roles and show their channels; free text is
    stored for moderators and earns nothing.

    Answering again (capability `channels.browse`) replaces the previous
    answers: their channels give way to the new ones (the member's own
    choices stay), and roles the previous answers granted and these do not
    are removed (never a role given by hand).

    Args:
        body (SubmitSurveyBody):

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
