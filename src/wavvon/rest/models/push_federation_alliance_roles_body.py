from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.alliance_role_entry import AllianceRoleEntry


T = TypeVar("T", bound="PushFederationAllianceRolesBody")


@_attrs_define
class PushFederationAllianceRolesBody:
    """
    Attributes:
        alliance_id (str):
        roles (list[AllianceRoleEntry]):
    """

    alliance_id: str
    roles: list[AllianceRoleEntry]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alliance_id = self.alliance_id

        roles = []
        for roles_item_data in self.roles:
            roles_item = roles_item_data.to_dict()
            roles.append(roles_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alliance_id": alliance_id,
                "roles": roles,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.alliance_role_entry import AllianceRoleEntry

        d = dict(src_dict)
        alliance_id = d.pop("alliance_id")

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = AllianceRoleEntry.from_dict(roles_item_data)

            roles.append(roles_item)

        push_federation_alliance_roles_body = cls(
            alliance_id=alliance_id,
            roles=roles,
        )

        push_federation_alliance_roles_body.additional_properties = d
        return push_federation_alliance_roles_body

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
