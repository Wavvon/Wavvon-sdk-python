from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.recovery_passkey_options_allow_credentials_item import (
        RecoveryPasskeyOptionsAllowCredentialsItem,
    )


T = TypeVar("T", bound="RecoveryPasskeyOptions")


@_attrs_define
class RecoveryPasskeyOptions:
    """
    Attributes:
        rp_id (str):
        hub_pubkey (str):
        challenge (str): base64url of the request's WebAuthn challenge.
        allow_credentials (list[RecoveryPasskeyOptionsAllowCredentialsItem]):
    """

    rp_id: str
    hub_pubkey: str
    challenge: str
    allow_credentials: list[RecoveryPasskeyOptionsAllowCredentialsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rp_id = self.rp_id

        hub_pubkey = self.hub_pubkey

        challenge = self.challenge

        allow_credentials = []
        for allow_credentials_item_data in self.allow_credentials:
            allow_credentials_item = allow_credentials_item_data.to_dict()
            allow_credentials.append(allow_credentials_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rp_id": rp_id,
                "hub_pubkey": hub_pubkey,
                "challenge": challenge,
                "allow_credentials": allow_credentials,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recovery_passkey_options_allow_credentials_item import (
            RecoveryPasskeyOptionsAllowCredentialsItem,
        )

        d = dict(src_dict)
        rp_id = d.pop("rp_id")

        hub_pubkey = d.pop("hub_pubkey")

        challenge = d.pop("challenge")

        allow_credentials = []
        _allow_credentials = d.pop("allow_credentials")
        for allow_credentials_item_data in _allow_credentials:
            allow_credentials_item = (
                RecoveryPasskeyOptionsAllowCredentialsItem.from_dict(
                    allow_credentials_item_data
                )
            )

            allow_credentials.append(allow_credentials_item)

        recovery_passkey_options = cls(
            rp_id=rp_id,
            hub_pubkey=hub_pubkey,
            challenge=challenge,
            allow_credentials=allow_credentials,
        )

        recovery_passkey_options.additional_properties = d
        return recovery_passkey_options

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
