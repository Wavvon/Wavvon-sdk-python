from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PasskeyCredential")


@_attrs_define
class PasskeyCredential:
    """A passkey registered as a recovery guardian at one home hub.

    Attributes:
        hub_pubkey (str): The home hub it is registered at (its hub key).
        rp_id (str):
        credential_id_hex (str):
        alg (int): COSE algorithm: -7 (ES256), -8 (EdDSA) or -257 (RS256).
        public_key_hex (str): SubjectPublicKeyInfo DER, hex.
    """

    hub_pubkey: str
    rp_id: str
    credential_id_hex: str
    alg: int
    public_key_hex: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hub_pubkey = self.hub_pubkey

        rp_id = self.rp_id

        credential_id_hex = self.credential_id_hex

        alg = self.alg

        public_key_hex = self.public_key_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hub_pubkey": hub_pubkey,
                "rp_id": rp_id,
                "credential_id_hex": credential_id_hex,
                "alg": alg,
                "public_key_hex": public_key_hex,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        hub_pubkey = d.pop("hub_pubkey")

        rp_id = d.pop("rp_id")

        credential_id_hex = d.pop("credential_id_hex")

        alg = d.pop("alg")

        public_key_hex = d.pop("public_key_hex")

        passkey_credential = cls(
            hub_pubkey=hub_pubkey,
            rp_id=rp_id,
            credential_id_hex=credential_id_hex,
            alg=alg,
            public_key_hex=public_key_hex,
        )

        passkey_credential.additional_properties = d
        return passkey_credential

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
