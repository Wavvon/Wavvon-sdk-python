from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.conversation_member_names import ConversationMemberNames


T = TypeVar("T", bound="Conversation")


@_attrs_define
class Conversation:
    """
    Attributes:
        id (str):
        conv_type (str):
        members (list[str]):
        created_at (int):
        last_activity_at (int):
        member_names (ConversationMemberNames | Unset): Name of each member this hub knows one for, by key: their name
            here, else the one their own hub delivered with a message. Absent on older hubs.
    """

    id: str
    conv_type: str
    members: list[str]
    created_at: int
    last_activity_at: int
    member_names: ConversationMemberNames | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        conv_type = self.conv_type

        members = self.members

        created_at = self.created_at

        last_activity_at = self.last_activity_at

        member_names: dict[str, Any] | Unset = UNSET
        if not isinstance(self.member_names, Unset):
            member_names = self.member_names.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "conv_type": conv_type,
                "members": members,
                "created_at": created_at,
                "last_activity_at": last_activity_at,
            }
        )
        if member_names is not UNSET:
            field_dict["member_names"] = member_names

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.conversation_member_names import ConversationMemberNames

        d = dict(src_dict)
        id = d.pop("id")

        conv_type = d.pop("conv_type")

        members = cast(list[str], d.pop("members"))

        created_at = d.pop("created_at")

        last_activity_at = d.pop("last_activity_at")

        _member_names = d.pop("member_names", UNSET)
        member_names: ConversationMemberNames | Unset
        if isinstance(_member_names, Unset):
            member_names = UNSET
        else:
            member_names = ConversationMemberNames.from_dict(_member_names)

        conversation = cls(
            id=id,
            conv_type=conv_type,
            members=members,
            created_at=created_at,
            last_activity_at=last_activity_at,
            member_names=member_names,
        )

        conversation.additional_properties = d
        return conversation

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
