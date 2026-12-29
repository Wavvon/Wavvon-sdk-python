from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AllianceRole")


@_attrs_define
class AllianceRole:
    """
    Attributes:
        id (str):
        name (str):
        colour (None | str):
        builtin (bool): True for "Alleati" only
        holders_here (int):
        holders_total (int):
    """

    id: str
    name: str
    colour: None | str
    builtin: bool
    holders_here: int
    holders_total: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        colour: None | str
        colour = self.colour

        builtin = self.builtin

        holders_here = self.holders_here

        holders_total = self.holders_total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "colour": colour,
                "builtin": builtin,
                "holders_here": holders_here,
                "holders_total": holders_total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_colour(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        colour = _parse_colour(d.pop("colour"))

        builtin = d.pop("builtin")

        holders_here = d.pop("holders_here")

        holders_total = d.pop("holders_total")

        alliance_role = cls(
            id=id,
            name=name,
            colour=colour,
            builtin=builtin,
            holders_here=holders_here,
            holders_total=holders_total,
        )

        alliance_role.additional_properties = d
        return alliance_role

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
