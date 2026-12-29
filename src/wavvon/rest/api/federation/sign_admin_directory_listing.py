from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.directory_signature import DirectorySignature
from ...models.sign_admin_directory_listing_body import SignAdminDirectoryListingBody
from ...types import Response


def _get_kwargs(
    *,
    body: SignAdminDirectoryListingBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/admin/directory-sign",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DirectorySignature | None:
    if response.status_code == 200:
        response_200 = DirectorySignature.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DirectorySignature]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SignAdminDirectoryListingBody,
) -> Response[DirectorySignature]:
    """Sign a directory entry for the hub discovery service

     Returns `canonical_payload` (sorted keys: bio, hub_url, invite_code when given, languages, nonce,
    tags, and `theme_preview_url` when the hub has a default theme with a preview), the hub key and its
    signature.

    Args:
        body (SignAdminDirectoryListingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectorySignature]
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
    body: SignAdminDirectoryListingBody,
) -> DirectorySignature | None:
    """Sign a directory entry for the hub discovery service

     Returns `canonical_payload` (sorted keys: bio, hub_url, invite_code when given, languages, nonce,
    tags, and `theme_preview_url` when the hub has a default theme with a preview), the hub key and its
    signature.

    Args:
        body (SignAdminDirectoryListingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectorySignature
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SignAdminDirectoryListingBody,
) -> Response[DirectorySignature]:
    """Sign a directory entry for the hub discovery service

     Returns `canonical_payload` (sorted keys: bio, hub_url, invite_code when given, languages, nonce,
    tags, and `theme_preview_url` when the hub has a default theme with a preview), the hub key and its
    signature.

    Args:
        body (SignAdminDirectoryListingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectorySignature]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: SignAdminDirectoryListingBody,
) -> DirectorySignature | None:
    """Sign a directory entry for the hub discovery service

     Returns `canonical_payload` (sorted keys: bio, hub_url, invite_code when given, languages, nonce,
    tags, and `theme_preview_url` when the hub has a default theme with a preview), the hub key and its
    signature.

    Args:
        body (SignAdminDirectoryListingBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectorySignature
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
