from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Role")


@_attrs_define
class Role:
    """
    Attributes:
        id (str):
        name (str):
        permissions (list[str]):
        priority (int):
        display_separately (bool):
        created_at (int):
        color (None | str):
        icon (None | str):
        category_id (None | str):
        mentionable (bool | Unset): Members may mention it as `@Name` (the whole name,
            case-insensitive), notifying its holders who can read the
            channel. Capability `mentions.roles`.
        talk_power (int | Unset): What this role adds to its holders' talk power. A voice channel
            with a `min_talk_power` lets a member transmit when the highest
            value across their roles reaches it. Capability
            `roles.talkpower`; an older hub omits it.
    """

    id: str
    name: str
    permissions: list[str]
    priority: int
    display_separately: bool
    created_at: int
    color: None | str
    icon: None | str
    category_id: None | str
    mentionable: bool | Unset = UNSET
    talk_power: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        permissions = self.permissions

        priority = self.priority

        display_separately = self.display_separately

        created_at = self.created_at

        color: None | str
        color = self.color

        icon: None | str
        icon = self.icon

        category_id: None | str
        category_id = self.category_id

        mentionable = self.mentionable

        talk_power = self.talk_power

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "permissions": permissions,
                "priority": priority,
                "display_separately": display_separately,
                "created_at": created_at,
                "color": color,
                "icon": icon,
                "category_id": category_id,
            }
        )
        if mentionable is not UNSET:
            field_dict["mentionable"] = mentionable
        if talk_power is not UNSET:
            field_dict["talk_power"] = talk_power

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        permissions = cast(list[str], d.pop("permissions"))

        priority = d.pop("priority")

        display_separately = d.pop("display_separately")

        created_at = d.pop("created_at")

        def _parse_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        color = _parse_color(d.pop("color"))

        def _parse_icon(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon = _parse_icon(d.pop("icon"))

        def _parse_category_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        category_id = _parse_category_id(d.pop("category_id"))

        mentionable = d.pop("mentionable", UNSET)

        talk_power = d.pop("talk_power", UNSET)

        role = cls(
            id=id,
            name=name,
            permissions=permissions,
            priority=priority,
            display_separately=display_separately,
            created_at=created_at,
            color=color,
            icon=icon,
            category_id=category_id,
            mentionable=mentionable,
            talk_power=talk_power,
        )

        role.additional_properties = d
        return role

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
