from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.alliance_member import AllianceMember


T = TypeVar("T", bound="AllianceDetail")


@_attrs_define
class AllianceDetail:
    """
    Attributes:
        id (str):
        name (str):
        created_by (str):
        created_at (int):
        members (list[AllianceMember]):
        people_visible (bool | Unset): Whether this hub shows its people to the alliance.
    """

    id: str
    name: str
    created_by: str
    created_at: int
    members: list[AllianceMember]
    people_visible: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        created_by = self.created_by

        created_at = self.created_at

        members = []
        for members_item_data in self.members:
            members_item = members_item_data.to_dict()
            members.append(members_item)

        people_visible = self.people_visible

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "created_by": created_by,
                "created_at": created_at,
                "members": members,
            }
        )
        if people_visible is not UNSET:
            field_dict["people_visible"] = people_visible

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.alliance_member import AllianceMember

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        created_by = d.pop("created_by")

        created_at = d.pop("created_at")

        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = AllianceMember.from_dict(members_item_data)

            members.append(members_item)

        people_visible = d.pop("people_visible", UNSET)

        alliance_detail = cls(
            id=id,
            name=name,
            created_by=created_by,
            created_at=created_at,
            members=members,
            people_visible=people_visible,
        )

        alliance_detail.additional_properties = d
        return alliance_detail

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
