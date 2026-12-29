from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.submit_survey_body import SubmitSurveyBody
from ...models.survey_submit_result import SurveySubmitResult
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
) -> SurveySubmitResult | None:
    if response.status_code == 200:
        response_200 = SurveySubmitResult.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SurveySubmitResult]:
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
) -> Response[SurveySubmitResult]:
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
        Response[SurveySubmitResult]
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
    body: SubmitSurveyBody,
) -> SurveySubmitResult | None:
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
        SurveySubmitResult
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SubmitSurveyBody,
) -> Response[SurveySubmitResult]:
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
        Response[SurveySubmitResult]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SubmitSurveyBody,
) -> SurveySubmitResult | None:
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
        SurveySubmitResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
