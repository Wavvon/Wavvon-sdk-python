from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RsvpCounts")


@_attrs_define
class RsvpCounts:
    """
    Attributes:
        going (int):
        maybe (int):
        not_going (int):
    """

    going: int
    maybe: int
    not_going: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        going = self.going

        maybe = self.maybe

        not_going = self.not_going

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "going": going,
                "maybe": maybe,
                "not_going": not_going,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        going = d.pop("going")

        maybe = d.pop("maybe")

        not_going = d.pop("not_going")

        rsvp_counts = cls(
            going=going,
            maybe=maybe,
            not_going=not_going,
        )

        rsvp_counts.additional_properties = d
        return rsvp_counts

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
