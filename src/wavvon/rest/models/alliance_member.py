from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AllianceMember")


@_attrs_define
class AllianceMember:
    """
    Attributes:
        hub_public_key (str):
        hub_name (str):
        hub_url (str):
        joined_at (int):
    """

    hub_public_key: str
    hub_name: str
    hub_url: str
    joined_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hub_public_key = self.hub_public_key

        hub_name = self.hub_name

        hub_url = self.hub_url

        joined_at = self.joined_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hub_public_key": hub_public_key,
                "hub_name": hub_name,
                "hub_url": hub_url,
                "joined_at": joined_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        hub_public_key = d.pop("hub_public_key")

        hub_name = d.pop("hub_name")

        hub_url = d.pop("hub_url")

        joined_at = d.pop("joined_at")

        alliance_member = cls(
            hub_public_key=hub_public_key,
            hub_name=hub_name,
            hub_url=hub_url,
            joined_at=joined_at,
        )

        alliance_member.additional_properties = d
        return alliance_member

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
