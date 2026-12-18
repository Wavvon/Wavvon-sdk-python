from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SearchResult")


@_attrs_define
class SearchResult:
    """
    Attributes:
        message_id (str):
        channel_id (str):
        channel_name (str):
        sender (str):
        sender_name (None | str):
        content_preview (str):
        created_at (int):
    """

    message_id: str
    channel_id: str
    channel_name: str
    sender: str
    sender_name: None | str
    content_preview: str
    created_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message_id = self.message_id

        channel_id = self.channel_id

        channel_name = self.channel_name

        sender = self.sender

        sender_name: None | str
        sender_name = self.sender_name

        content_preview = self.content_preview

        created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message_id": message_id,
                "channel_id": channel_id,
                "channel_name": channel_name,
                "sender": sender,
                "sender_name": sender_name,
                "content_preview": content_preview,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        message_id = d.pop("message_id")

        channel_id = d.pop("channel_id")

        channel_name = d.pop("channel_name")

        sender = d.pop("sender")

        def _parse_sender_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sender_name = _parse_sender_name(d.pop("sender_name"))

        content_preview = d.pop("content_preview")

        created_at = d.pop("created_at")

        search_result = cls(
            message_id=message_id,
            channel_id=channel_id,
            channel_name=channel_name,
            sender=sender,
            sender_name=sender_name,
            content_preview=content_preview,
            created_at=created_at,
        )

        search_result.additional_properties = d
        return search_result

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
