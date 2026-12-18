from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.event_rsvp_status import EventRsvpStatus

T = TypeVar("T", bound="EventRsvp")


@_attrs_define
class EventRsvp:
    """
    Attributes:
        user_pubkey (str):
        status (EventRsvpStatus):
    """

    user_pubkey: str
    status: EventRsvpStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_pubkey = self.user_pubkey

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_pubkey": user_pubkey,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        user_pubkey = d.pop("user_pubkey")

        status = EventRsvpStatus(d.pop("status"))

        event_rsvp = cls(
            user_pubkey=user_pubkey,
            status=status,
        )

        event_rsvp.additional_properties = d
        return event_rsvp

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
