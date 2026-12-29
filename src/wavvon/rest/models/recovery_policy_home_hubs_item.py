from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RecoveryPolicyHomeHubsItem")


@_attrs_define
class RecoveryPolicyHomeHubsItem:
    """
    Attributes:
        url (str):
        hub_pubkey (str):
    """

    url: str
    hub_pubkey: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        hub_pubkey = self.hub_pubkey

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "hub_pubkey": hub_pubkey,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        url = d.pop("url")

        hub_pubkey = d.pop("hub_pubkey")

        recovery_policy_home_hubs_item = cls(
            url=url,
            hub_pubkey=hub_pubkey,
        )

        recovery_policy_home_hubs_item.additional_properties = d
        return recovery_policy_home_hubs_item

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
