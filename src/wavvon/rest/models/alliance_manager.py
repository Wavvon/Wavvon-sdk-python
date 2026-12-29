from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AllianceManager")


@_attrs_define
class AllianceManager:
    """
    Attributes:
        alliance_id (str):
        role_id (str):
        role_name (str):
        granted_by (str):
        granted_at (int):
    """

    alliance_id: str
    role_id: str
    role_name: str
    granted_by: str
    granted_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alliance_id = self.alliance_id

        role_id = self.role_id

        role_name = self.role_name

        granted_by = self.granted_by

        granted_at = self.granted_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alliance_id": alliance_id,
                "role_id": role_id,
                "role_name": role_name,
                "granted_by": granted_by,
                "granted_at": granted_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        alliance_id = d.pop("alliance_id")

        role_id = d.pop("role_id")

        role_name = d.pop("role_name")

        granted_by = d.pop("granted_by")

        granted_at = d.pop("granted_at")

        alliance_manager = cls(
            alliance_id=alliance_id,
            role_id=role_id,
            role_name=role_name,
            granted_by=granted_by,
            granted_at=granted_at,
        )

        alliance_manager.additional_properties = d
        return alliance_manager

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
