from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.attachment_ref import AttachmentRef
from ...models.upload_alliance_channel_file_body import UploadAllianceChannelFileBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    alliance_id: str,
    channel_id: str,
    *,
    body: UploadAllianceChannelFileBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/alliances/{alliance_id}/channels/{channel_id}/attachments".format(
            alliance_id=quote(str(alliance_id), safe=""),
            channel_id=quote(str(channel_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["files"] = body.to_multipart()

    headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | AttachmentRef | None:
    if response.status_code == 201:
        response_201 = AttachmentRef.from_dict(response.json())

        return response_201

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 413:
        response_413 = cast(Any, None)
        return response_413

    if response.status_code == 502:
        response_502 = cast(Any, None)
        return response_502

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | AttachmentRef]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    alliance_id: str,
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadAllianceChannelFileBody | Unset = UNSET,
) -> Response[Any | AttachmentRef]:
    """Upload a file to a shared channel, for a message about to be sent there

     The alliance counterpart of `POST /channels/{channel_id}/upload`, with the same multipart body and
    answer. In a channel this hub owns, the file is stored like any upload: a member's under the
    channel's `messages.send`, an allied hub's (relaying for its member) under what the alliance share
    lets visitors do. In a channel another member hub owns, the file goes straight on to that hub, which
    keeps it until the relayed message claims it; nothing stays on the caller's hub, and the answer's
    `url` is this hub's `/alliances/{alliance_id}/uploads/{id}`, so the client never contacts the other
    hub. Send the returned `id` in `attachment_ids` of `POST
    /alliances/{alliance_id}/channels/{channel_id}/messages`. Advertised by `alliance.attachments`,
    which both the caller's hub and the owning hub need.

    Args:
        alliance_id (str):
        channel_id (str):
        body (UploadAllianceChannelFileBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | AttachmentRef]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        channel_id=channel_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    alliance_id: str,
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadAllianceChannelFileBody | Unset = UNSET,
) -> Any | AttachmentRef | None:
    """Upload a file to a shared channel, for a message about to be sent there

     The alliance counterpart of `POST /channels/{channel_id}/upload`, with the same multipart body and
    answer. In a channel this hub owns, the file is stored like any upload: a member's under the
    channel's `messages.send`, an allied hub's (relaying for its member) under what the alliance share
    lets visitors do. In a channel another member hub owns, the file goes straight on to that hub, which
    keeps it until the relayed message claims it; nothing stays on the caller's hub, and the answer's
    `url` is this hub's `/alliances/{alliance_id}/uploads/{id}`, so the client never contacts the other
    hub. Send the returned `id` in `attachment_ids` of `POST
    /alliances/{alliance_id}/channels/{channel_id}/messages`. Advertised by `alliance.attachments`,
    which both the caller's hub and the owning hub need.

    Args:
        alliance_id (str):
        channel_id (str):
        body (UploadAllianceChannelFileBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | AttachmentRef
    """

    return sync_detailed(
        alliance_id=alliance_id,
        channel_id=channel_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    alliance_id: str,
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadAllianceChannelFileBody | Unset = UNSET,
) -> Response[Any | AttachmentRef]:
    """Upload a file to a shared channel, for a message about to be sent there

     The alliance counterpart of `POST /channels/{channel_id}/upload`, with the same multipart body and
    answer. In a channel this hub owns, the file is stored like any upload: a member's under the
    channel's `messages.send`, an allied hub's (relaying for its member) under what the alliance share
    lets visitors do. In a channel another member hub owns, the file goes straight on to that hub, which
    keeps it until the relayed message claims it; nothing stays on the caller's hub, and the answer's
    `url` is this hub's `/alliances/{alliance_id}/uploads/{id}`, so the client never contacts the other
    hub. Send the returned `id` in `attachment_ids` of `POST
    /alliances/{alliance_id}/channels/{channel_id}/messages`. Advertised by `alliance.attachments`,
    which both the caller's hub and the owning hub need.

    Args:
        alliance_id (str):
        channel_id (str):
        body (UploadAllianceChannelFileBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | AttachmentRef]
    """

    kwargs = _get_kwargs(
        alliance_id=alliance_id,
        channel_id=channel_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    alliance_id: str,
    channel_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UploadAllianceChannelFileBody | Unset = UNSET,
) -> Any | AttachmentRef | None:
    """Upload a file to a shared channel, for a message about to be sent there

     The alliance counterpart of `POST /channels/{channel_id}/upload`, with the same multipart body and
    answer. In a channel this hub owns, the file is stored like any upload: a member's under the
    channel's `messages.send`, an allied hub's (relaying for its member) under what the alliance share
    lets visitors do. In a channel another member hub owns, the file goes straight on to that hub, which
    keeps it until the relayed message claims it; nothing stays on the caller's hub, and the answer's
    `url` is this hub's `/alliances/{alliance_id}/uploads/{id}`, so the client never contacts the other
    hub. Send the returned `id` in `attachment_ids` of `POST
    /alliances/{alliance_id}/channels/{channel_id}/messages`. Advertised by `alliance.attachments`,
    which both the caller's hub and the owning hub need.

    Args:
        alliance_id (str):
        channel_id (str):
        body (UploadAllianceChannelFileBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | AttachmentRef
    """

    return (
        await asyncio_detailed(
            alliance_id=alliance_id,
            channel_id=channel_id,
            client=client,
            body=body,
        )
    ).parsed
