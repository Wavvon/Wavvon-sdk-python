from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecoveryTotpEnrolment")


@_attrs_define
class RecoveryTotpEnrolment:
    """
    Attributes:
        factor_id (str | Unset):
        secret_base32 (str | Unset): Shown once.
        otpauth_uri (str | Unset):
        shared_with_every_home_hub (bool | Unset):
        home_hubs (list[str] | Unset):
    """

    factor_id: str | Unset = UNSET
    secret_base32: str | Unset = UNSET
    otpauth_uri: str | Unset = UNSET
    shared_with_every_home_hub: bool | Unset = UNSET
    home_hubs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        factor_id = self.factor_id

        secret_base32 = self.secret_base32

        otpauth_uri = self.otpauth_uri

        shared_with_every_home_hub = self.shared_with_every_home_hub

        home_hubs: list[str] | Unset = UNSET
        if not isinstance(self.home_hubs, Unset):
            home_hubs = self.home_hubs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if factor_id is not UNSET:
            field_dict["factor_id"] = factor_id
        if secret_base32 is not UNSET:
            field_dict["secret_base32"] = secret_base32
        if otpauth_uri is not UNSET:
            field_dict["otpauth_uri"] = otpauth_uri
        if shared_with_every_home_hub is not UNSET:
            field_dict["shared_with_every_home_hub"] = shared_with_every_home_hub
        if home_hubs is not UNSET:
            field_dict["home_hubs"] = home_hubs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        factor_id = d.pop("factor_id", UNSET)

        secret_base32 = d.pop("secret_base32", UNSET)

        otpauth_uri = d.pop("otpauth_uri", UNSET)

        shared_with_every_home_hub = d.pop("shared_with_every_home_hub", UNSET)

        home_hubs = cast(list[str], d.pop("home_hubs", UNSET))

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
