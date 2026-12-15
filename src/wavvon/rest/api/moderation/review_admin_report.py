from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.review_admin_report_body import ReviewAdminReportBody
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: ReviewAdminReportBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/admin/reports/{id}/review".format(
            id=quote(str(id), safe=""),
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

    if response.status_code == 403:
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
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReviewAdminReportBody,
) -> Response[Any]:
    """Review a report — dismiss, delete the message, or ban the sender (admin)

     `delete_message` publishes `message.deleted_by_moderator` (with `report_id` in the payload).
    `ban_user` is a permanent ban on the same terms as `POST /moderation/bans`: it needs
    `moderation.ban.permanent` and a rank above the author's, ends the membership, and publishes
    `member.banned` (with `report_id`). Capability `moderation.pages`.

    Args:
        id (str):
        body (ReviewAdminReportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReviewAdminReportBody,
) -> Response[Any]:
    """Review a report — dismiss, delete the message, or ban the sender (admin)

     `delete_message` publishes `message.deleted_by_moderator` (with `report_id` in the payload).
    `ban_user` is a permanent ban on the same terms as `POST /moderation/bans`: it needs
    `moderation.ban.permanent` and a rank above the author's, ends the membership, and publishes
    `member.banned` (with `report_id`). Capability `moderation.pages`.

    Args:
        id (str):
        body (ReviewAdminReportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
