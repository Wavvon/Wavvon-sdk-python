from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recovery_earlier import RecoveryEarlier
from ...types import Response


def _get_kwargs(
    pubkey: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/identity/{pubkey}/recovery/earlier".format(
            pubkey=quote(str(pubkey), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[RecoveryEarlier] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RecoveryEarlier.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[RecoveryEarlier]]:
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
) -> Response[list[RecoveryEarlier]]:
    """Policies a recovery may still start from after a change

     For 30 days after a transfer, a new policy, a new home hub list or the end of the membership, a
    recovery can start from what was set before it, with **every** guardian of that policy proven
    (identity-recovery-flow.md §4). Newest first, empty when there is none. Public like the policy
    itself. Capability `recovery.anchored`.

    Args:
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[RecoveryEarlier]]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[RecoveryEarlier] | None:
    """Policies a recovery may still start from after a change

     For 30 days after a transfer, a new policy, a new home hub list or the end of the membership, a
    recovery can start from what was set before it, with **every** guardian of that policy proven
    (identity-recovery-flow.md §4). Newest first, empty when there is none. Public like the policy
    itself. Capability `recovery.anchored`.

    Args:
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[RecoveryEarlier]
    """

    return sync_detailed(
        pubkey=pubkey,
        client=client,
    ).parsed


async def asyncio_detailed(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[list[RecoveryEarlier]]:
    """Policies a recovery may still start from after a change

     For 30 days after a transfer, a new policy, a new home hub list or the end of the membership, a
    recovery can start from what was set before it, with **every** guardian of that policy proven
    (identity-recovery-flow.md §4). Newest first, empty when there is none. Public like the policy
    itself. Capability `recovery.anchored`.

    Args:
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[RecoveryEarlier]]
    """

    kwargs = _get_kwargs(
        pubkey=pubkey,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pubkey: str,
    *,
    client: AuthenticatedClient | Client,
) -> list[RecoveryEarlier] | None:
    """Policies a recovery may still start from after a change

     For 30 days after a transfer, a new policy, a new home hub list or the end of the membership, a
    recovery can start from what was set before it, with **every** guardian of that policy proven
    (identity-recovery-flow.md §4). Newest first, empty when there is none. Public like the policy
    itself. Capability `recovery.anchored`.

    Args:
        pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[RecoveryEarlier]
    """

    return (
        await asyncio_detailed(
            pubkey=pubkey,
            client=client,
        )
    ).parsed
