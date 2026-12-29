from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.passkey_credential import PasskeyCredential


T = TypeVar("T", bound="RecoveryPasskeyHere")


@_attrs_define
class RecoveryPasskeyHere:
    """
    Attributes:
        credential (PasskeyCredential): A passkey registered as a recovery guardian at one home hub.
        datum (str): What goes in the policy factor's `public_data`.
    """

    credential: PasskeyCredential
    datum: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential.to_dict()

        datum = self.datum

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credential": credential,
                "datum": datum,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.passkey_credential import PasskeyCredential

        d = dict(src_dict)
        credential = PasskeyCredential.from_dict(d.pop("credential"))

        datum = d.pop("datum")

        recovery_passkey_here = cls(
            credential=credential,
            datum=datum,
        )

        recovery_passkey_here.additional_properties = d
        return recovery_passkey_here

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
