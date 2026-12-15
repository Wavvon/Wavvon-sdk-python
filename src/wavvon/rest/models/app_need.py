from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppNeed")


@_attrs_define
class AppNeed:
    """One permission a program says it needs. A declaration only: it grants nothing. `channel_id` is allowed only on a
    permission with a channel dimension (`scope: hub_and_channel` in GET /permissions).

        Attributes:
            permission (str): An id from GET /permissions.
            channel_id (str | Unset): Optional; the need is in that channel only.
    """

    permission: str
    channel_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        permission = self.permission

        channel_id = self.channel_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "permission": permission,
            }
        )
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        permission = d.pop("permission")

        channel_id = d.pop("channel_id", UNSET)

        app_need = cls(
            permission=permission,
            channel_id=channel_id,
        )

        app_need.additional_properties = d
        return app_need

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
