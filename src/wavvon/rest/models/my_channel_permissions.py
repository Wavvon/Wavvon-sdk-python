from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MyChannelPermissions")


@_attrs_define
class MyChannelPermissions:
    """
    Attributes:
        channel_id (str):
        permissions (list[str]):
        is_owner (bool | Unset): The hub's owner: every check passes.
        member_of_owner (bool | Unset): Asked through an allied hub by a member of the hub that owns the channel. They
            write there as themselves, so the list holds only reading and voice. Absent when false.
    """

    channel_id: str
    permissions: list[str]
    is_owner: bool | Unset = UNSET
    member_of_owner: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        permissions = self.permissions

        is_owner = self.is_owner

        member_of_owner = self.member_of_owner

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_id": channel_id,
                "permissions": permissions,
            }
        )
        if is_owner is not UNSET:
            field_dict["is_owner"] = is_owner
        if member_of_owner is not UNSET:
            field_dict["member_of_owner"] = member_of_owner

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        channel_id = d.pop("channel_id")

        permissions = cast(list[str], d.pop("permissions"))

        is_owner = d.pop("is_owner", UNSET)

        member_of_owner = d.pop("member_of_owner", UNSET)

        my_channel_permissions = cls(
            channel_id=channel_id,
            permissions=permissions,
            is_owner=is_owner,
            member_of_owner=member_of_owner,
        )

        my_channel_permissions.additional_properties = d
        return my_channel_permissions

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
