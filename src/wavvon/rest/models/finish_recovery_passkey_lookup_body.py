from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.finish_recovery_passkey_lookup_body_assertion import (
        FinishRecoveryPasskeyLookupBodyAssertion,
    )


T = TypeVar("T", bound="FinishRecoveryPasskeyLookupBody")


@_attrs_define
class FinishRecoveryPasskeyLookupBody:
    """
    Attributes:
        assertion (FinishRecoveryPasskeyLookupBodyAssertion):
    """

    assertion: FinishRecoveryPasskeyLookupBodyAssertion
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assertion = self.assertion.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assertion": assertion,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.finish_recovery_passkey_lookup_body_assertion import (
            FinishRecoveryPasskeyLookupBodyAssertion,
        )

        d = dict(src_dict)
        assertion = FinishRecoveryPasskeyLookupBodyAssertion.from_dict(
            d.pop("assertion")
        )

        finish_recovery_passkey_lookup_body = cls(
            assertion=assertion,
        )

        finish_recovery_passkey_lookup_body.additional_properties = d
        return finish_recovery_passkey_lookup_body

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
