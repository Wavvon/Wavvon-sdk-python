from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.permission_overwrites import PermissionOverwrites


T = TypeVar("T", bound="RolePermissions")


@_attrs_define
class RolePermissions:
    """A role's permissions on one channel.

    Attributes:
        role_id (str):
        role_name (str):
        overwrites (PermissionOverwrites):
        inherited (list[str]):
        effective (list[str]):
    """

    role_id: str
    role_name: str
    overwrites: PermissionOverwrites
    inherited: list[str]
    effective: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role_id = self.role_id

        role_name = self.role_name

        overwrites = self.overwrites.to_dict()

        inherited = self.inherited

        effective = self.effective

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "role_id": role_id,
                "role_name": role_name,
                "overwrites": overwrites,
                "inherited": inherited,
                "effective": effective,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.permission_overwrites import PermissionOverwrites

        d = dict(src_dict)
        role_id = d.pop("role_id")

        role_name = d.pop("role_name")

        overwrites = PermissionOverwrites.from_dict(d.pop("overwrites"))

        inherited = cast(list[str], d.pop("inherited"))

        effective = cast(list[str], d.pop("effective"))

        role_permissions = cls(
            role_id=role_id,
            role_name=role_name,
            overwrites=overwrites,
            inherited=inherited,
            effective=effective,
        )

        role_permissions.additional_properties = d
        return role_permissions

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
