from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AlliancePerson")


@_attrs_define
class AlliancePerson:
    """
    Attributes:
        public_key (str): Roster pubkey on the owning hub
        master_pubkey (str): Master key, for DM routing
        display_name (None | str):
        avatar (None | str):
    """

    public_key: str
    master_pubkey: str
    display_name: None | str
    avatar: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_key = self.public_key

        master_pubkey = self.master_pubkey

        display_name: None | str
        display_name = self.display_name

        avatar: None | str
        avatar = self.avatar

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "public_key": public_key,
                "master_pubkey": master_pubkey,
                "display_name": display_name,
                "avatar": avatar,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        public_key = d.pop("public_key")

        master_pubkey = d.pop("master_pubkey")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        def _parse_avatar(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        avatar = _parse_avatar(d.pop("avatar"))

        alliance_person = cls(
            public_key=public_key,
            master_pubkey=master_pubkey,
            display_name=display_name,
            avatar=avatar,
        )

        alliance_person.additional_properties = d
        return alliance_person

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
