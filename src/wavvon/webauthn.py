"""WebAuthn assertion verification (identity-recovery-guardians.md section 2):
ES256, RS256 and EdDSA over the public key a browser reports as a
SubjectPublicKeyInfo DER. A passkey guardian's proof is re-checked by every
peer that walks a recovery. A port of Wavvon-server
crates/identity/src/webauthn.rs, pinned by the webauthn_es256, webauthn_rs256
and webauthn_eddsa vectors."""

from __future__ import annotations

import base64
import hashlib
import json
from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from cryptography.exceptions import InvalidSignature, UnsupportedAlgorithm
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, padding
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicKey
from cryptography.hazmat.primitives.serialization import load_der_public_key

from .errors import ControlChainError

COSE_ES256 = -7
COSE_EDDSA = -8
COSE_RS256 = -257


@dataclass(frozen=True)
class PasskeyCredential:
    """One passkey registered at one home hub."""

    hub_pubkey: str
    rp_id: str
    credential_id_hex: str
    alg: int
    """The COSE algorithm: COSE_ES256, COSE_EDDSA or COSE_RS256."""
    public_key_hex: str
    """The SubjectPublicKeyInfo DER, hex."""

    def datum(self) -> str:
        """The policy's public_data entry: hub_pubkey|rp_id|credential_id_hex|alg|public_key_hex."""
        return "|".join([self.hub_pubkey, self.rp_id, self.credential_id_hex, str(self.alg), self.public_key_hex])


def parse_passkey_datum(datum: str) -> PasskeyCredential:
    """The inverse of PasskeyCredential.datum."""
    parts = datum.split("|")
    if len(parts) != 5:
        raise ControlChainError("a passkey datum has five parts")
    try:
        alg = int(parts[3])
    except ValueError as e:
        raise ControlChainError("alg is not an integer") from e
    return PasskeyCredential(parts[0], parts[1], parts[2], alg, parts[4])


def _origin_matches_rp(origin: str, rp_id: str) -> bool:
    """The page that ran the ceremony was served from rp_id or one of its
    subdomains, over https (or plain http on localhost)."""
    scheme, sep, rest = origin.partition("://")
    if not sep:
        return False
    host = rest.split("/", 1)[0].split(":", 1)[0]
    scheme_ok = scheme == "https" or (scheme == "http" and host == "localhost")
    return scheme_ok and rp_id != "" and (host == rp_id or host.endswith("." + rp_id))


def verify_webauthn_assertion(cred: PasskeyCredential, challenge: bytes, assertion: Mapping[str, Any] | None) -> None:
    """Checks an assertion (credential_id_hex, authenticator_data_hex,
    client_data_json, signature_hex) against one registered credential: the
    client data names this challenge and a page served from the relying party,
    the authenticator data is for the relying party and says the user was
    present, and the signature over authenticatorData ||
    SHA-256(clientDataJSON) verifies under the credential's key. Raises
    ControlChainError."""
    if not isinstance(assertion, Mapping) or assertion.get("credential_id_hex") != cred.credential_id_hex:
        raise ControlChainError("assertion is for another credential")
    client_json = assertion.get("client_data_json")
    if not isinstance(client_json, str):
        raise ControlChainError("clientDataJSON is not valid JSON")
    try:
        client = json.loads(client_json)
    except ValueError as e:
        raise ControlChainError("clientDataJSON is not valid JSON") from e
    if not isinstance(client, dict) or client.get("type") != "webauthn.get":
        raise ControlChainError("clientData type is not webauthn.get")
    raw = str(client.get("challenge") or "").rstrip("=")
    try:
        got = base64.urlsafe_b64decode(raw + "=" * (-len(raw) % 4))
    except ValueError as e:
        raise ControlChainError("challenge is not base64url") from e
    if got != challenge:
        raise ControlChainError("challenge does not match the request")
    if not _origin_matches_rp(str(client.get("origin") or ""), cred.rp_id):
        raise ControlChainError("origin is not the relying party")
    try:
        auth_data = bytes.fromhex(str(assertion.get("authenticator_data_hex")))
        sig = bytes.fromhex(str(assertion.get("signature_hex")))
        spki = bytes.fromhex(cred.public_key_hex)
    except ValueError as e:
        raise ControlChainError("assertion fields are not hex") from e
    if len(auth_data) < 37:
        raise ControlChainError("authenticator data is too short")
    if auth_data[:32] != hashlib.sha256(cred.rp_id.encode()).digest():
        raise ControlChainError("rpIdHash is not the relying party's")
    if auth_data[32] & 0x01 == 0:
        raise ControlChainError("user presence flag not set")
    signed = auth_data + hashlib.sha256(client_json.encode()).digest()
    try:
        pub = load_der_public_key(spki)
    except (ValueError, UnsupportedAlgorithm) as e:
        raise ControlChainError("public key is not a SubjectPublicKeyInfo") from e
    try:
        if cred.alg == COSE_ES256:
            if not isinstance(pub, ec.EllipticCurvePublicKey) or pub.curve.name != "secp256r1":
                raise ControlChainError("ES256 signature does not verify")
            pub.verify(sig, signed, ec.ECDSA(hashes.SHA256()))
        elif cred.alg == COSE_RS256:
            if not isinstance(pub, RSAPublicKey):
                raise ControlChainError("RS256 signature does not verify")
            pub.verify(sig, signed, padding.PKCS1v15(), hashes.SHA256())
        elif cred.alg == COSE_EDDSA:
            if not isinstance(pub, Ed25519PublicKey):
                raise ControlChainError("EdDSA signature does not verify")
            pub.verify(sig, signed)
        else:
            raise ControlChainError(f"unsupported algorithm {cred.alg}")
    except InvalidSignature as e:
        raise ControlChainError("the assertion's signature does not verify") from e
