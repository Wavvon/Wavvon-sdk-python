from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LobbyStatus")


@_attrs_define
class LobbyStatus:
    """
    Attributes:
        status (str): `lobby` while the session is confined to the lobby and the level is unmet; `member` otherwise. It
            follows the session's scope: asking with the level met (or the floor lowered) releases a confined session, so a
            client never sees `member` while member routes still answer 403 `lobby_scope_confined`. Known values: `lobby`,
            `member`. A newer hub may add a value: read an unknown one as not yet a member.
        required_level (int):
        current_level (int):
        entered_at (int | None):
        welcome_md (None | str):
    """

    status: str
    required_level: int
    current_level: int
    entered_at: int | None
    welcome_md: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        required_level = self.required_level

        current_level = self.current_level

        entered_at: int | None
        entered_at = self.entered_at

        welcome_md: None | str
        welcome_md = self.welcome_md

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "required_level": required_level,
                "current_level": current_level,
                "entered_at": entered_at,
                "welcome_md": welcome_md,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        status = d.pop("status")

        required_level = d.pop("required_level")

        current_level = d.pop("current_level")

        def _parse_entered_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        entered_at = _parse_entered_at(d.pop("entered_at"))

        def _parse_welcome_md(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        welcome_md = _parse_welcome_md(d.pop("welcome_md"))

        lobby_status = cls(
            status=status,
            required_level=required_level,
            current_level=current_level,
            entered_at=entered_at,
            welcome_md=welcome_md,
        )

        lobby_status.additional_properties = d
        return lobby_status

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
