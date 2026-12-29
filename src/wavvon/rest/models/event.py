from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Event")


@_attrs_define
class Event:
    """
    Attributes:
        id (str):
        channel_id (str):
        creator_pubkey (str):
        title (str):
        description (str):
        starts_at (int):
        ends_at (int | None):
        location (None | str):
        created_at (int):
        reminder_minutes (int | None):
        reminder_sent_at (int | None):
        hub_wide (bool | Unset):
        propagate_to_children (bool | Unset):
    """

    id: str
    channel_id: str
    creator_pubkey: str
    title: str
    description: str
    starts_at: int
    ends_at: int | None
    location: None | str
    created_at: int
    reminder_minutes: int | None
    reminder_sent_at: int | None
    hub_wide: bool | Unset = UNSET
    propagate_to_children: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        channel_id = self.channel_id

        creator_pubkey = self.creator_pubkey

        title = self.title

        description = self.description

        starts_at = self.starts_at

        ends_at: int | None
        ends_at = self.ends_at

        location: None | str
        location = self.location

        created_at = self.created_at

        reminder_minutes: int | None
        reminder_minutes = self.reminder_minutes

        reminder_sent_at: int | None
        reminder_sent_at = self.reminder_sent_at

        hub_wide = self.hub_wide

        propagate_to_children = self.propagate_to_children

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel_id": channel_id,
                "creator_pubkey": creator_pubkey,
                "title": title,
                "description": description,
                "starts_at": starts_at,
                "ends_at": ends_at,
                "location": location,
                "created_at": created_at,
                "reminder_minutes": reminder_minutes,
                "reminder_sent_at": reminder_sent_at,
            }
        )
        if hub_wide is not UNSET:
            field_dict["hub_wide"] = hub_wide
        if propagate_to_children is not UNSET:
            field_dict["propagate_to_children"] = propagate_to_children

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        channel_id = d.pop("channel_id")

        creator_pubkey = d.pop("creator_pubkey")

        title = d.pop("title")

        description = d.pop("description")

        starts_at = d.pop("starts_at")

        def _parse_ends_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        ends_at = _parse_ends_at(d.pop("ends_at"))

        def _parse_location(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        location = _parse_location(d.pop("location"))

        created_at = d.pop("created_at")

        def _parse_reminder_minutes(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        reminder_minutes = _parse_reminder_minutes(d.pop("reminder_minutes"))

        def _parse_reminder_sent_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        reminder_sent_at = _parse_reminder_sent_at(d.pop("reminder_sent_at"))

        hub_wide = d.pop("hub_wide", UNSET)

        propagate_to_children = d.pop("propagate_to_children", UNSET)

        event = cls(
            id=id,
            channel_id=channel_id,
            creator_pubkey=creator_pubkey,
            title=title,
            description=description,
            starts_at=starts_at,
            ends_at=ends_at,
            location=location,
            created_at=created_at,
            reminder_minutes=reminder_minutes,
            reminder_sent_at=reminder_sent_at,
            hub_wide=hub_wide,
            propagate_to_children=propagate_to_children,
        )

        event.additional_properties = d
        return event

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
