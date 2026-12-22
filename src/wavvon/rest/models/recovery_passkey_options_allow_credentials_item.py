from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RecoveryPasskeyOptionsAllowCredentialsItem")


@_attrs_define
class RecoveryPasskeyOptionsAllowCredentialsItem:
    """
    Attributes:
        factor_id (str):
        credential_id_hex (str):
    """

    factor_id: str
    credential_id_hex: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        factor_id = self.factor_id

        credential_id_hex = self.credential_id_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "factor_id": factor_id,
                "credential_id_hex": credential_id_hex,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        factor_id = d.pop("factor_id")

        credential_id_hex = d.pop("credential_id_hex")

        recovery_passkey_options_allow_credentials_item = cls(
            factor_id=factor_id,
            credential_id_hex=credential_id_hex,
        )

        recovery_passkey_options_allow_credentials_item.additional_properties = d
        return recovery_passkey_options_allow_credentials_item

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
