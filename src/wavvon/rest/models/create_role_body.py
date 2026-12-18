from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateRoleBody")


@_attrs_define
class CreateRoleBody:
    """
    Attributes:
        name (str):
        permissions (list[str]):
        priority (int):
        display_separately (bool | Unset):
        mentionable (bool | Unset):  Default: False.
        talk_power (int | Unset): Refused with 400 outside 0 to 1,000,000. Capability `roles.talkpower`. Default: 0.
        color (None | str | Unset):
        icon (None | str | Unset):
        category_id (None | str | Unset):
    """

    name: str
    permissions: list[str]
    priority: int
    display_separately: bool | Unset = UNSET
    mentionable: bool | Unset = False
    talk_power: int | Unset = 0
    color: None | str | Unset = UNSET
    icon: None | str | Unset = UNSET
    category_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        permissions = self.permissions

        priority = self.priority

        display_separately = self.display_separately

        mentionable = self.mentionable

        talk_power = self.talk_power

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        icon: None | str | Unset
        if isinstance(self.icon, Unset):
            icon = UNSET
        else:
            icon = self.icon

        category_id: None | str | Unset
        if isinstance(self.category_id, Unset):
            category_id = UNSET
        else:
            category_id = self.category_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "permissions": permissions,
                "priority": priority,
            }
        )
        if display_separately is not UNSET:
            field_dict["display_separately"] = display_separately
        if mentionable is not UNSET:
            field_dict["mentionable"] = mentionable
        if talk_power is not UNSET:
            field_dict["talk_power"] = talk_power
        if color is not UNSET:
            field_dict["color"] = color
        if icon is not UNSET:
            field_dict["icon"] = icon
        if category_id is not UNSET:
            field_dict["category_id"] = category_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        permissions = cast(list[str], d.pop("permissions"))

        priority = d.pop("priority")

        display_separately = d.pop("display_separately", UNSET)

        mentionable = d.pop("mentionable", UNSET)

        talk_power = d.pop("talk_power", UNSET)

        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))

        def _parse_icon(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        icon = _parse_icon(d.pop("icon", UNSET))

        def _parse_category_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_id = _parse_category_id(d.pop("category_id", UNSET))

        create_role_body = cls(
            name=name,
            permissions=permissions,
            priority=priority,
            display_separately=display_separately,
            mentionable=mentionable,
            talk_power=talk_power,
            color=color,
            icon=icon,
            category_id=category_id,
        )

        create_role_body.additional_properties = d
        return create_role_body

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
