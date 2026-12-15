from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.update_admin_settings_tags_body import UpdateAdminSettingsTagsBody
from ...models.update_admin_settings_tags_response_200 import (
    UpdateAdminSettingsTagsResponse200,
)
from ...types import Response


def _get_kwargs(
    *,
    body: UpdateAdminSettingsTagsBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/admin/settings/tags",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> UpdateAdminSettingsTagsResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateAdminSettingsTagsResponse200.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[UpdateAdminSettingsTagsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAdminSettingsTagsBody,
) -> Response[UpdateAdminSettingsTagsResponse200]:
    """Replace hub self-tags (admin)

     Max 12 tags, each 1–32 chars of `a-z0-9-` after normalisation. Reserved words (verified, certified,
    official, partner, admin) are rejected. Returns the normalised tag list. `emoji` (`hub.tagemoji`),
    when present, replaces the per-tag emoji map: each key must be one of `tags`, each value a single
    emoji, and an empty value clears it; when absent, the emoji of every tag that stays is kept. The
    emoji is presentation only and never part of the tag.

    Args:
        body (UpdateAdminSettingsTagsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateAdminSettingsTagsResponse200]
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
    body: UpdateAdminSettingsTagsBody,
) -> UpdateAdminSettingsTagsResponse200 | None:
    """Replace hub self-tags (admin)

     Max 12 tags, each 1–32 chars of `a-z0-9-` after normalisation. Reserved words (verified, certified,
    official, partner, admin) are rejected. Returns the normalised tag list. `emoji` (`hub.tagemoji`),
    when present, replaces the per-tag emoji map: each key must be one of `tags`, each value a single
    emoji, and an empty value clears it; when absent, the emoji of every tag that stays is kept. The
    emoji is presentation only and never part of the tag.

    Args:
        body (UpdateAdminSettingsTagsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateAdminSettingsTagsResponse200
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAdminSettingsTagsBody,
) -> Response[UpdateAdminSettingsTagsResponse200]:
    """Replace hub self-tags (admin)

     Max 12 tags, each 1–32 chars of `a-z0-9-` after normalisation. Reserved words (verified, certified,
    official, partner, admin) are rejected. Returns the normalised tag list. `emoji` (`hub.tagemoji`),
    when present, replaces the per-tag emoji map: each key must be one of `tags`, each value a single
    emoji, and an empty value clears it; when absent, the emoji of every tag that stays is kept. The
    emoji is presentation only and never part of the tag.

    Args:
        body (UpdateAdminSettingsTagsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UpdateAdminSettingsTagsResponse200]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: UpdateAdminSettingsTagsBody,
) -> UpdateAdminSettingsTagsResponse200 | None:
    """Replace hub self-tags (admin)

     Max 12 tags, each 1–32 chars of `a-z0-9-` after normalisation. Reserved words (verified, certified,
    official, partner, admin) are rejected. Returns the normalised tag list. `emoji` (`hub.tagemoji`),
    when present, replaces the per-tag emoji map: each key must be one of `tags`, each value a single
    emoji, and an empty value clears it; when absent, the emoji of every tag that stays is kept. The
    emoji is presentation only and never part of the tag.

    Args:
        body (UpdateAdminSettingsTagsBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UpdateAdminSettingsTagsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
