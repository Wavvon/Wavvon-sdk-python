from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AllianceInvite")


@_attrs_define
class AllianceInvite:
    """
    Attributes:
        token (str):
        alliance_id (str):
        alliance_name (str):
        hub_url (str):
    """

    token: str
    alliance_id: str
    alliance_name: str
    hub_url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        alliance_id = self.alliance_id

        alliance_name = self.alliance_name

        hub_url = self.hub_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token": token,
                "alliance_id": alliance_id,
                "alliance_name": alliance_name,
                "hub_url": hub_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        token = d.pop("token")

        alliance_id = d.pop("alliance_id")

        alliance_name = d.pop("alliance_name")

        hub_url = d.pop("hub_url")

        alliance_invite = cls(
            token=token,
            alliance_id=alliance_id,
            alliance_name=alliance_name,
            hub_url=hub_url,
        )

        alliance_invite.additional_properties = d
        return alliance_invite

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
