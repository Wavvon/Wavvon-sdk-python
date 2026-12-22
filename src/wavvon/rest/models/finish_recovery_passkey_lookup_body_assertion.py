from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="FinishRecoveryPasskeyLookupBodyAssertion")


@_attrs_define
class FinishRecoveryPasskeyLookupBodyAssertion:
    """
    Attributes:
        credential_id_hex (str):
        authenticator_data_hex (str):
        client_data_json (str):
        signature_hex (str):
    """

    credential_id_hex: str
    authenticator_data_hex: str
    client_data_json: str
    signature_hex: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credential_id_hex = self.credential_id_hex

        authenticator_data_hex = self.authenticator_data_hex

        client_data_json = self.client_data_json

        signature_hex = self.signature_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credential_id_hex": credential_id_hex,
                "authenticator_data_hex": authenticator_data_hex,
                "client_data_json": client_data_json,
                "signature_hex": signature_hex,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        credential_id_hex = d.pop("credential_id_hex")

        authenticator_data_hex = d.pop("authenticator_data_hex")

        client_data_json = d.pop("client_data_json")

        signature_hex = d.pop("signature_hex")

        finish_recovery_passkey_lookup_body_assertion = cls(
            credential_id_hex=credential_id_hex,
            authenticator_data_hex=authenticator_data_hex,
            client_data_json=client_data_json,
            signature_hex=signature_hex,
        )

        finish_recovery_passkey_lookup_body_assertion.additional_properties = d
        return finish_recovery_passkey_lookup_body_assertion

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
