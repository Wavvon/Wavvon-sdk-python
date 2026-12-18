from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol

import httpx
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

from ._crypto import master_seed_from_entropy
from .errors import AuthSchemeError, HubError
from .retry import RetryOptions, fetch_with_retry, is_transient_status

AUTH_CHALLENGE_SCHEME = "tagged-v1"
BOUND_AUTH_CHALLENGE_SCHEME = "tagged-v2"
_AUTH_TAG = b"wavvon/auth-challenge/v1\0"
_BOUND_AUTH_TAG = b"wavvon/auth-challenge/v2\0"
_AUTH_CHALLENGE_LEN = 32


class Identity(Protocol):
    """A keypair the program holds. The seed never leaves this object."""

    @property
    def public_key(self) -> str:
        """Ed25519 public key, lowercase hex."""
        ...

    def sign(self, message: bytes) -> bytes: ...


class _SeedIdentity:
    """The seed is the account entropy: the signing key is subkey 0 (the
    canonical key hubs know) and the master, which certifies it and signs the
    home hub list, is derived from it (wavvon/master/v1)."""

    def __init__(self, key: Ed25519PrivateKey, seed: bytes) -> None:
        self._key = key
        self._master = Ed25519PrivateKey.from_private_bytes(master_seed_from_entropy(seed))
        self._public_key = key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw).hex()
        self._master_public_key = self._master.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw).hex()

    @property
    def public_key(self) -> str:
        return self._public_key

    def sign(self, message: bytes) -> bytes:
        return self._key.sign(message)

    @property
    def master_public_key(self) -> str:
        """The master this identity belongs to, lowercase hex."""
        return self._master_public_key

    def signing_keys(self) -> tuple[Ed25519PrivateKey, Ed25519PrivateKey]:
        """(signing key, master key), for the device records. Local use only."""
        return self._key, self._master

    def __repr__(self) -> str:
        return f"Identity({self._public_key})"


def identity_from_seed(seed: str | bytes) -> Identity:
    """Builds an Identity from a 32-byte Ed25519 seed (hex or bytes) that the
    operator keeps in a file or environment variable. The SDK never sends the
    seed anywhere; only signatures leave the process."""
    secret = bytes.fromhex(seed.strip()) if isinstance(seed, str) else bytes(seed)
    if len(secret) != 32:
        raise ValueError("an Ed25519 seed is 32 bytes")
    return _SeedIdentity(Ed25519PrivateKey.from_private_bytes(secret), secret)


def auth_challenge_signing_bytes(challenge: bytes, scheme: str | None, server_pubkey: str | None = None) -> bytes:
    """The bytes a client signs to answer a challenge (wire-format.md, "Auth
    challenge answer"). `tagged-v2` binds the answer to the server signed in
    to: the v2 tag, the server public key (u32 LE length, lowercase hex), then
    the challenge. `server_pubkey` must come from that server's own `/info`,
    never from the challenge response, or a hostile hub could relay another
    hub's challenge and sign in there. `tagged-v1` (older hubs) is the v1 tag
    plus the challenge. Any other scheme, or none, is refused rather than
    signed raw, so this can never be used to sign arbitrary bytes."""
    if scheme not in (BOUND_AUTH_CHALLENGE_SCHEME, AUTH_CHALLENGE_SCHEME):
        raise AuthSchemeError(f"unsupported auth challenge scheme {scheme!r}")
    if len(challenge) != _AUTH_CHALLENGE_LEN:
        raise AuthSchemeError(f"auth challenge is {len(challenge)} bytes, expected {_AUTH_CHALLENGE_LEN}")
    if scheme == AUTH_CHALLENGE_SCHEME:
        return _AUTH_TAG + challenge
    if not server_pubkey:
        raise ValueError("tagged-v2 needs the server public key")
    key = server_pubkey.encode()
    return _BOUND_AUTH_TAG + len(key).to_bytes(4, "little") + key + challenge


@dataclass(frozen=True)
class Session:
    token: str
    scope: str
    """"member", or "lobby" on a hub that holds newcomers back."""
    canonical_pubkey: str
    """The identity the hub attributes this session's actions to."""


async def authenticate(
    hub_url: str,
    identity: Identity,
    *,
    invite_code: str | None = None,
    certifications: list[Any] | None = None,
    retry: RetryOptions | None = None,
    http: httpx.AsyncClient | None = None,
) -> Session:
    """Challenge, sign, verify. A transient failure at either step restarts from
    a fresh challenge, because the hub drops a pending challenge as soon as
    verify reads it. `invite_code` is needed once, on an invite_only hub.
    `certifications` are certificates from issuers the hub trusts, for its fast
    lane past the lobby and approval; the hub confirms each with its issuer.
    `http` is used as given and left open; without it one is made and closed."""
    if http is None:
        async with httpx.AsyncClient(timeout=None) as own:
            return await authenticate(
                hub_url, identity, invite_code=invite_code, certifications=certifications, retry=retry, http=own
            )
    base = hub_url.rstrip("/")
    server_pubkey: str | None = None

    async def attempt() -> httpx.Response:
        nonlocal server_pubkey
        ch = await http.post(f"{base}/auth/challenge", json={"public_key": identity.public_key})
        if ch.status_code >= 300:
            return ch
        body: dict[str, Any] = ch.json()
        challenge: str = body["challenge"]
        scheme = body.get("scheme")
        if scheme == BOUND_AUTH_CHALLENGE_SCHEME and server_pubkey is None:
            info = await http.get(f"{base}/info")
            if info.status_code >= 300:
                return info
            server_pubkey = info.json()["public_key"]
        signature = identity.sign(auth_challenge_signing_bytes(bytes.fromhex(challenge), scheme, server_pubkey))
        verify: dict[str, Any] = {
            "public_key": identity.public_key,
            "challenge": challenge,
            "signature": signature.hex(),
        }
        if invite_code is not None:
            verify["invite_code"] = invite_code
        if certifications:
            verify["certifications"] = certifications
        return await http.post(f"{base}/auth/verify", json=verify)

    res = await fetch_with_retry(attempt, retry)
    if res.status_code >= 300 or is_transient_status(res.status_code):
        raise HubError(res.status_code, res.text)
    out: dict[str, Any] = res.json()
    return Session(
        token=out["token"],
        scope=out.get("scope") or "member",
        canonical_pubkey=out.get("canonical_pubkey") or identity.public_key,
    )
