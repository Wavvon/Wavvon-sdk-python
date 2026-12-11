from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_notifications_response_200_item_kind import (
    ListNotificationsResponse200ItemKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListNotificationsResponse200Item")


@_attrs_define
class ListNotificationsResponse200Item:
    """
    Attributes:
        id (str):
        kind (ListNotificationsResponse200ItemKind): Why it is addressed to the caller; one per message,
            the most personal reason. `role` and `everyone` need
            the capability `mentions.roles`.
        channel_id (str):
        channel_name (str):
        message_id (str):
        sender (str):
        excerpt (str): The first 200 characters of the message
        created_at (int): Unix milliseconds
        read (bool):
        sender_name (None | str | Unset):
        reply_excerpt (None | str | Unset): The first 200 characters of the message this one answers; null when it is
            not a reply or that message is gone
        role_name (None | str | Unset): For kind `role`, the name of the caller's role the message mentions, while the
            caller still holds it
    """

    id: str
    kind: ListNotificationsResponse200ItemKind
    channel_id: str
    channel_name: str
    message_id: str
    sender: str
    excerpt: str
    created_at: int
    read: bool
    sender_name: None | str | Unset = UNSET
    reply_excerpt: None | str | Unset = UNSET
    role_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind.value

        channel_id = self.channel_id

        channel_name = self.channel_name

        message_id = self.message_id

        sender = self.sender

        excerpt = self.excerpt

        created_at = self.created_at

        read = self.read

        sender_name: None | str | Unset
        if isinstance(self.sender_name, Unset):
            sender_name = UNSET
        else:
            sender_name = self.sender_name

        reply_excerpt: None | str | Unset
        if isinstance(self.reply_excerpt, Unset):
            reply_excerpt = UNSET
        else:
            reply_excerpt = self.reply_excerpt

        role_name: None | str | Unset
        if isinstance(self.role_name, Unset):
            role_name = UNSET
        else:
            role_name = self.role_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "channel_id": channel_id,
                "channel_name": channel_name,
                "message_id": message_id,
                "sender": sender,
                "excerpt": excerpt,
                "created_at": created_at,
                "read": read,
            }
        )
        if sender_name is not UNSET:
            field_dict["sender_name"] = sender_name
        if reply_excerpt is not UNSET:
            field_dict["reply_excerpt"] = reply_excerpt
        if role_name is not UNSET:
            field_dict["role_name"] = role_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        kind = ListNotificationsResponse200ItemKind(d.pop("kind"))

        channel_id = d.pop("channel_id")

        channel_name = d.pop("channel_name")

        message_id = d.pop("message_id")

        sender = d.pop("sender")

        excerpt = d.pop("excerpt")

        created_at = d.pop("created_at")

        read = d.pop("read")

        def _parse_sender_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sender_name = _parse_sender_name(d.pop("sender_name", UNSET))

        def _parse_reply_excerpt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reply_excerpt = _parse_reply_excerpt(d.pop("reply_excerpt", UNSET))

        def _parse_role_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role_name = _parse_role_name(d.pop("role_name", UNSET))

        list_notifications_response_200_item = cls(
            id=id,
            kind=kind,
            channel_id=channel_id,
            channel_name=channel_name,
            message_id=message_id,
            sender=sender,
            excerpt=excerpt,
            created_at=created_at,
            read=read,
            sender_name=sender_name,
            reply_excerpt=reply_excerpt,
            role_name=role_name,
        )

        list_notifications_response_200_item.additional_properties = d
        return list_notifications_response_200_item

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
