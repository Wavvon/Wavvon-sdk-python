from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LobbyWelcome")


@_attrs_define
class LobbyWelcome:
    """
    Attributes:
        welcome_md (str):
        hub_name (str):
        required_level (int):
    """

    welcome_md: str
    hub_name: str
    required_level: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        welcome_md = self.welcome_md

        hub_name = self.hub_name

        required_level = self.required_level

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "welcome_md": welcome_md,
                "hub_name": hub_name,
                "required_level": required_level,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        welcome_md = d.pop("welcome_md")

        hub_name = d.pop("hub_name")

        required_level = d.pop("required_level")

        lobby_welcome = cls(
            welcome_md=welcome_md,
            hub_name=hub_name,
            required_level=required_level,
        )

        lobby_welcome.additional_properties = d
        return lobby_welcome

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
