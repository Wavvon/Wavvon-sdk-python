from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_slot_request import CreateSlotRequest


T = TypeVar("T", bound="CreateAllianceChannelEventBody")


@_attrs_define
class CreateAllianceChannelEventBody:
    """
    Attributes:
        title (str):
        starts_at (int): Unix timestamp
        id (UUID | Unset): Made by the client and adopted by the hub, which makes one when it is absent. The same
            request sent again answers with what is stored; an id used by someone else or somewhere else is 409 `id_taken`.
        description (None | str | Unset):
        ends_at (int | None | Unset):
        location (None | str | Unset):
        reminder_minutes (int | None | Unset):
        slots (list[CreateSlotRequest] | Unset):
    """

    title: str
    starts_at: int
    id: UUID | Unset = UNSET
    description: None | str | Unset = UNSET
    ends_at: int | None | Unset = UNSET
    location: None | str | Unset = UNSET
    reminder_minutes: int | None | Unset = UNSET
    slots: list[CreateSlotRequest] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        starts_at = self.starts_at

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        ends_at: int | None | Unset
        if isinstance(self.ends_at, Unset):
            ends_at = UNSET
        else:
            ends_at = self.ends_at

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        reminder_minutes: int | None | Unset
        if isinstance(self.reminder_minutes, Unset):
            reminder_minutes = UNSET
        else:
            reminder_minutes = self.reminder_minutes

        slots: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.slots, Unset):
            slots = []
            for slots_item_data in self.slots:
                slots_item = slots_item_data.to_dict()
                slots.append(slots_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
                "starts_at": starts_at,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if description is not UNSET:
            field_dict["description"] = description
        if ends_at is not UNSET:
            field_dict["ends_at"] = ends_at
        if location is not UNSET:
            field_dict["location"] = location
        if reminder_minutes is not UNSET:
            field_dict["reminder_minutes"] = reminder_minutes
        if slots is not UNSET:
            field_dict["slots"] = slots

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_slot_request import CreateSlotRequest

        d = dict(src_dict)
        title = d.pop("title")

        starts_at = d.pop("starts_at")

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_ends_at(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ends_at = _parse_ends_at(d.pop("ends_at", UNSET))

        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))

        def _parse_reminder_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reminder_minutes = _parse_reminder_minutes(d.pop("reminder_minutes", UNSET))

        _slots = d.pop("slots", UNSET)
        slots: list[CreateSlotRequest] | Unset = UNSET
        if _slots is not UNSET:
            slots = []
            for slots_item_data in _slots:
                slots_item = CreateSlotRequest.from_dict(slots_item_data)

                slots.append(slots_item)

        create_alliance_channel_event_body = cls(
            title=title,
            starts_at=starts_at,
            id=id,
            description=description,
            ends_at=ends_at,
            location=location,
            reminder_minutes=reminder_minutes,
            slots=slots,
        )

        create_alliance_channel_event_body.additional_properties = d
        return create_alliance_channel_event_body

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
