from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SubmitRecoveryTotpCodeBody")


@_attrs_define
class SubmitRecoveryTotpCodeBody:
    """
    Attributes:
        factor_id (str):
        code (str):
        signature (str): Hex Ed25519 signature by the request's new controller key.
    """

    factor_id: str
    code: str
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        factor_id = self.factor_id

        code = self.code

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "factor_id": factor_id,
                "code": code,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        factor_id = d.pop("factor_id")

        code = d.pop("code")

        signature = d.pop("signature")

        submit_recovery_totp_code_body = cls(
            factor_id=factor_id,
            code=code,
            signature=signature,
        )

        submit_recovery_totp_code_body.additional_properties = d
        return submit_recovery_totp_code_body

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
