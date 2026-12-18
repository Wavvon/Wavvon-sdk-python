from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.permission_source_kind import PermissionSourceKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="PermissionSource")


@_attrs_define
class PermissionSource:
    """
    Attributes:
        role_id (str):
        role_name (str):
        kind (PermissionSourceKind):
        channel_id (str | Unset):
    """

    role_id: str
    role_name: str
    kind: PermissionSourceKind
    channel_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role_id = self.role_id

        role_name = self.role_name

        kind = self.kind.value

        channel_id = self.channel_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "role_id": role_id,
                "role_name": role_name,
                "kind": kind,
            }
        )
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        role_id = d.pop("role_id")

        role_name = d.pop("role_name")

        kind = PermissionSourceKind(d.pop("kind"))

        channel_id = d.pop("channel_id", UNSET)

        permission_source = cls(
            role_id=role_id,
            role_name=role_name,
            kind=kind,
            channel_id=channel_id,
        )

        permission_source.additional_properties = d
        return permission_source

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
