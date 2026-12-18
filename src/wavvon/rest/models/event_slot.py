from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EventSlot")


@_attrs_define
class EventSlot:
    """
    Attributes:
        id (str):
        name (str):
        capacity (int | None):
        position (int):
        claimed (int):
        claimants (list[str]):
    """

    id: str
    name: str
    capacity: int | None
    position: int
    claimed: int
    claimants: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        capacity: int | None
        capacity = self.capacity

        position = self.position

        claimed = self.claimed

        claimants = self.claimants

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "capacity": capacity,
                "position": position,
                "claimed": claimed,
                "claimants": claimants,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_capacity(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        capacity = _parse_capacity(d.pop("capacity"))

        position = d.pop("position")

        claimed = d.pop("claimed")

        claimants = cast(list[str], d.pop("claimants"))

        event_slot = cls(
            id=id,
            name=name,
            capacity=capacity,
            position=position,
            claimed=claimed,
            claimants=claimants,
        )

        event_slot.additional_properties = d
        return event_slot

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
