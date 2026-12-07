from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppNeedStatus")


@_attrs_define
class AppNeedStatus:
    """
    Attributes:
        permission (str):
        held (bool): True when the program's roles already give it this permission (in that channel, when one is named).
        channel_id (str | Unset):
        channel_name (str | Unset):
    """

    permission: str
    held: bool
    channel_id: str | Unset = UNSET
    channel_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        permission = self.permission

        held = self.held

        channel_id = self.channel_id

        channel_name = self.channel_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "permission": permission,
                "held": held,
            }
        )
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if channel_name is not UNSET:
            field_dict["channel_name"] = channel_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        permission = d.pop("permission")

        held = d.pop("held")

        channel_id = d.pop("channel_id", UNSET)

        channel_name = d.pop("channel_name", UNSET)

        app_need_status = cls(
            permission=permission,
            held=held,
            channel_id=channel_id,
            channel_name=channel_name,
        )

        app_need_status.additional_properties = d
        return app_need_status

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
