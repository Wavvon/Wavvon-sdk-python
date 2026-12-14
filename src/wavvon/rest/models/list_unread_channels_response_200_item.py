from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ListUnreadChannelsResponse200Item")


@_attrs_define
class ListUnreadChannelsResponse200Item:
    """
    Attributes:
        channel_id (str | Unset):
        unread_count (int | Unset):
        mention_count (int | Unset): Of the unread, those addressed to the caller (mentions
            and replies). Capability `notifications.inbox`.
        shown (bool | Unset): Whether the caller shows the channel (capability
            `channels.browse`). A hidden channel is reported so
            Browse channels can mark new activity, but adds
            nothing to the hub's total.
    """

    channel_id: str | Unset = UNSET
    unread_count: int | Unset = UNSET
    mention_count: int | Unset = UNSET
    shown: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        unread_count = self.unread_count

        mention_count = self.mention_count

        shown = self.shown

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if unread_count is not UNSET:
            field_dict["unread_count"] = unread_count
        if mention_count is not UNSET:
            field_dict["mention_count"] = mention_count
        if shown is not UNSET:
            field_dict["shown"] = shown

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        channel_id = d.pop("channel_id", UNSET)

        unread_count = d.pop("unread_count", UNSET)

        mention_count = d.pop("mention_count", UNSET)

        shown = d.pop("shown", UNSET)

        list_unread_channels_response_200_item = cls(
            channel_id=channel_id,
            unread_count=unread_count,
            mention_count=mention_count,
            shown=shown,
        )

        list_unread_channels_response_200_item.additional_properties = d
        return list_unread_channels_response_200_item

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
