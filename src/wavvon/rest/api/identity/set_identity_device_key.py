from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.set_identity_device_key_body import SetIdentityDeviceKeyBody
from ...types import Response


def _get_kwargs(
    pubkey: str,
    *,
    body: SetIdentityDeviceKeyBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/identity/{pubkey}/device-keys".format(
            pubkey=quote(str(pubkey), safe=""),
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
    *,
    client: AuthenticatedClient | Client,
    body: SetIdentityDeviceKeyBody,
) -> Response[Any]:
    """Publish a device DM key

     Unauthenticated, like the home-hub designation: the signature chain is the proof, and a client
    publishes to every home hub. 409 `device_retired`, `device_key_changed`, `device_signer_changed` or
    `device_detached` when the record contradicts what is stored.

    Args:
        pubkey (str):
        body (SetIdentityDeviceKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetIdentityDeviceKeyBody,
) -> Response[Any]:
    """Publish a device DM key

     Unauthenticated, like the home-hub designation: the signature chain is the proof, and a client
    publishes to every home hub. 409 `device_retired`, `device_key_changed`, `device_signer_changed` or
    `device_detached` when the record contradicts what is stored.

    Args:
        pubkey (str):
        body (SetIdentityDeviceKeyBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
