from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BadgeSummary")


@_attrs_define
class BadgeSummary:
    """
    Attributes:
        id (str): The catalogue badge id (`GET /badges/defs`), stable across levels: the id `PATCH /me` `hidden_badges`
            names.
        label (str): The name of the level held, else the badge's name.
        icon (str | Unset): The badge's icon, when it has one.
        program_pubkey (str | Unset): The program that owns the badge, when a program made it.
        hidden (bool | Unset): Only present, and true, on the holder's own read of a badge they hid from others.
            Everyone else's read omits hidden badges. Behind the `badges.hide` capability.
    """

    id: str
    label: str
    icon: str | Unset = UNSET
    program_pubkey: str | Unset = UNSET
    hidden: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        label = self.label

        icon = self.icon

        program_pubkey = self.program_pubkey

        hidden = self.hidden

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "label": label,
            }
        )
        if icon is not UNSET:
            field_dict["icon"] = icon
        if program_pubkey is not UNSET:
            field_dict["program_pubkey"] = program_pubkey
        if hidden is not UNSET:
            field_dict["hidden"] = hidden

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        label = d.pop("label")

        icon = d.pop("icon", UNSET)

        program_pubkey = d.pop("program_pubkey", UNSET)

        hidden = d.pop("hidden", UNSET)

        badge_summary = cls(
            id=id,
            label=label,
            icon=icon,
            program_pubkey=program_pubkey,
            hidden=hidden,
        )

        badge_summary.additional_properties = d
        return badge_summary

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
