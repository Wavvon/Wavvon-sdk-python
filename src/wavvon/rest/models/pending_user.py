from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PendingUser")


@_attrs_define
class PendingUser:
    """Someone waiting for a moderator's approval.

    Attributes:
        public_key (str):
        display_name (None | str):
        first_seen_at (int):
        has_application (bool | Unset): Whether they filled the join application.
        ban_evasion_match (None | str | Unset): The banned identity whose last address this joiner arrived from, when
            that is why they wait. Approving clears it. Present on hubs advertising `admission.banevasion`.
    """

    public_key: str
    display_name: None | str
    first_seen_at: int
    has_application: bool | Unset = UNSET
    ban_evasion_match: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_key = self.public_key

        display_name: None | str
        display_name = self.display_name

        first_seen_at = self.first_seen_at

        has_application = self.has_application

        ban_evasion_match: None | str | Unset
        if isinstance(self.ban_evasion_match, Unset):
            ban_evasion_match = UNSET
        else:
            ban_evasion_match = self.ban_evasion_match

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "public_key": public_key,
                "display_name": display_name,
                "first_seen_at": first_seen_at,
            }
        )
        if has_application is not UNSET:
            field_dict["has_application"] = has_application
        if ban_evasion_match is not UNSET:
            field_dict["ban_evasion_match"] = ban_evasion_match

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        public_key = d.pop("public_key")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        first_seen_at = d.pop("first_seen_at")

        has_application = d.pop("has_application", UNSET)

        def _parse_ban_evasion_match(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ban_evasion_match = _parse_ban_evasion_match(d.pop("ban_evasion_match", UNSET))

        pending_user = cls(
            public_key=public_key,
            display_name=display_name,
            first_seen_at=first_seen_at,
            has_application=has_application,
            ban_evasion_match=ban_evasion_match,
        )

        pending_user.additional_properties = d
        return pending_user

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
