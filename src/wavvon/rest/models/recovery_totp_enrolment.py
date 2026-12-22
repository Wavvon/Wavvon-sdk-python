from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RecoveryTotpEnrolment")


@_attrs_define
class RecoveryTotpEnrolment:
    """
    Attributes:
        factor_id (str):
        secret_base32 (str): Shown once.
        otpauth_uri (str):
        shared_with_every_home_hub (bool):
        home_hubs (list[str]):
    """

    factor_id: str
    secret_base32: str
    otpauth_uri: str
    shared_with_every_home_hub: bool
    home_hubs: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        factor_id = self.factor_id

        secret_base32 = self.secret_base32

        otpauth_uri = self.otpauth_uri

        shared_with_every_home_hub = self.shared_with_every_home_hub

        home_hubs = self.home_hubs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "factor_id": factor_id,
                "secret_base32": secret_base32,
                "otpauth_uri": otpauth_uri,
                "shared_with_every_home_hub": shared_with_every_home_hub,
                "home_hubs": home_hubs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        factor_id = d.pop("factor_id")

        secret_base32 = d.pop("secret_base32")

        otpauth_uri = d.pop("otpauth_uri")

        shared_with_every_home_hub = d.pop("shared_with_every_home_hub")

        home_hubs = cast(list[str], d.pop("home_hubs"))

        recovery_totp_enrolment = cls(
            factor_id=factor_id,
            secret_base32=secret_base32,
            otpauth_uri=otpauth_uri,
            shared_with_every_home_hub=shared_with_every_home_hub,
            home_hubs=home_hubs,
        )

        recovery_totp_enrolment.additional_properties = d
        return recovery_totp_enrolment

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
