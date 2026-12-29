from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.device_key_retirement import DeviceKeyRetirement
from ...types import Response


def _get_kwargs(
    pubkey: str,
    device_id: str,
    *,
    body: DeviceKeyRetirement,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/identity/{pubkey}/device-keys/{device_id}/retire".format(
            pubkey=quote(str(pubkey), safe=""),
            device_id=quote(str(device_id), safe=""),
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
    pubkey: str,
    device_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeviceKeyRetirement,
) -> Response[Any]:
    """Retire a device DM key

    Args:
        pubkey (str):
        device_id (str):
        body (DeviceKeyRetirement): Signed by the controller (valid in the current era only) or by
            the retiring device's own subkey. Final: the device_id is never listed again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        device_id=device_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    pubkey: str,
    device_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DeviceKeyRetirement,
) -> Response[Any]:
    """Retire a device DM key

    Args:
        pubkey (str):
        device_id (str):
        body (DeviceKeyRetirement): Signed by the controller (valid in the current era only) or by
            the retiring device's own subkey. Final: the device_id is never listed again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        device_id=device_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
