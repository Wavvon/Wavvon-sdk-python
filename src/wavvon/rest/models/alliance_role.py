from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AllianceRole")


@_attrs_define
class AllianceRole:
    """
    Attributes:
        id (str):
        name (str):
        builtin (bool): True for "Alleati" only
        holders_here (int):
        holders_total (int):
        colour (None | str | Unset):
    """

    id: str
    name: str
    builtin: bool
    holders_here: int
    holders_total: int
    colour: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        builtin = self.builtin

        holders_here = self.holders_here

        holders_total = self.holders_total

        colour: None | str | Unset
        if isinstance(self.colour, Unset):
            colour = UNSET
        else:
            colour = self.colour

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "builtin": builtin,
                "holders_here": holders_here,
                "holders_total": holders_total,
            }
        )
        if colour is not UNSET:
            field_dict["colour"] = colour

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        builtin = d.pop("builtin")

        holders_here = d.pop("holders_here")

        holders_total = d.pop("holders_total")

        def _parse_colour(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        colour = _parse_colour(d.pop("colour", UNSET))

        alliance_role = cls(
            id=id,
            name=name,
            builtin=builtin,
            holders_here=holders_here,
            holders_total=holders_total,
            colour=colour,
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
