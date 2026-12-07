from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.update_soundboard_sound_body import UpdateSoundboardSoundBody
from ...models.update_soundboard_sound_response_200 import (
    UpdateSoundboardSoundResponse200,
)
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: UpdateSoundboardSoundBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/soundboard/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | UpdateSoundboardSoundResponse200 | None:
    if response.status_code == 200:
        response_200 = UpdateSoundboardSoundResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | UpdateSoundboardSoundResponse200]:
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
    body: UpdateSoundboardSoundBody,
) -> Response[Any | UpdateSoundboardSoundResponse200]:
    """Change a clip's icon (voice.soundboard.manage)

     Edits in place, so the id and audio stay. `emoji` null or empty clears the icon, as an upload
    without one. Publishes the hub event `soundboard.clip_updated`. Advertised by the `content.edit`
    capability.

    Args:
        id (str):
        body (UpdateSoundboardSoundBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UpdateSoundboardSoundResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSoundboardSoundBody,
) -> Any | UpdateSoundboardSoundResponse200 | None:
    """Change a clip's icon (voice.soundboard.manage)

     Edits in place, so the id and audio stay. `emoji` null or empty clears the icon, as an upload
    without one. Publishes the hub event `soundboard.clip_updated`. Advertised by the `content.edit`
    capability.

    Args:
        id (str):
        body (UpdateSoundboardSoundBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UpdateSoundboardSoundResponse200
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSoundboardSoundBody,
) -> Response[Any | UpdateSoundboardSoundResponse200]:
    """Change a clip's icon (voice.soundboard.manage)

     Edits in place, so the id and audio stay. `emoji` null or empty clears the icon, as an upload
    without one. Publishes the hub event `soundboard.clip_updated`. Advertised by the `content.edit`
    capability.

    Args:
        id (str):
        body (UpdateSoundboardSoundBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UpdateSoundboardSoundResponse200]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSoundboardSoundBody,
) -> Any | UpdateSoundboardSoundResponse200 | None:
    """Change a clip's icon (voice.soundboard.manage)

     Edits in place, so the id and audio stay. `emoji` null or empty clears the icon, as an upload
    without one. Publishes the hub event `soundboard.clip_updated`. Advertised by the `content.edit`
    capability.

    Args:
        id (str):
        body (UpdateSoundboardSoundBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UpdateSoundboardSoundResponse200
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
