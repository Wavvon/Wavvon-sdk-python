from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.recovery_lookup_hit import RecoveryLookupHit
from ...types import UNSET, Response


def _get_kwargs(
    *,
    phrase_pubkey: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["phrase_pubkey"] = phrase_pubkey

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/identity/recovery-lookup",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[RecoveryLookupHit] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RecoveryLookupHit.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | list[RecoveryLookupHit]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    phrase_pubkey: str,
) -> Response[Any | list[RecoveryLookupHit]]:
    """Find identities by the public key of their recovery phrase

     For a device that holds only the words (identity-recovery-flow.md §1, step 1). The policy is public
    already. It also finds an identity by a policy a recovery may still start from (`GET
    /identity/{pubkey}/recovery/earlier`). Capability `recovery.guardians`.

    Args:
        phrase_pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[RecoveryLookupHit]]
    """

    kwargs = _get_kwargs(
        phrase_pubkey=phrase_pubkey,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    phrase_pubkey: str,
) -> Any | list[RecoveryLookupHit] | None:
    """Find identities by the public key of their recovery phrase

     For a device that holds only the words (identity-recovery-flow.md §1, step 1). The policy is public
    already. It also finds an identity by a policy a recovery may still start from (`GET
    /identity/{pubkey}/recovery/earlier`). Capability `recovery.guardians`.

    Args:
        phrase_pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[RecoveryLookupHit]
    """

    return sync_detailed(
        client=client,
        phrase_pubkey=phrase_pubkey,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    phrase_pubkey: str,
) -> Response[Any | list[RecoveryLookupHit]]:
    """Find identities by the public key of their recovery phrase

     For a device that holds only the words (identity-recovery-flow.md §1, step 1). The policy is public
    already. It also finds an identity by a policy a recovery may still start from (`GET
    /identity/{pubkey}/recovery/earlier`). Capability `recovery.guardians`.

    Args:
        phrase_pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[RecoveryLookupHit]]
    """

    kwargs = _get_kwargs(
        phrase_pubkey=phrase_pubkey,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    phrase_pubkey: str,
) -> Any | list[RecoveryLookupHit] | None:
    """Find identities by the public key of their recovery phrase

     For a device that holds only the words (identity-recovery-flow.md §1, step 1). The policy is public
    already. It also finds an identity by a policy a recovery may still start from (`GET
    /identity/{pubkey}/recovery/earlier`). Capability `recovery.guardians`.

    Args:
        phrase_pubkey (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[RecoveryLookupHit]
    """

    return (
        await asyncio_detailed(
            client=client,
            phrase_pubkey=phrase_pubkey,
        )
    ).parsed
