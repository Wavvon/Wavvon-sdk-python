from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.admin_app_added_by import AdminAppAddedBy
    from ..models.admin_app_commands_item import AdminAppCommandsItem
    from ..models.admin_app_role import AdminAppRole
    from ..models.admin_app_roles_item import AdminAppRolesItem
    from ..models.app_need_status import AppNeedStatus


T = TypeVar("T", bound="AdminApp")


@_attrs_define
class AdminApp:
    """One program as the admin page shows it (GET /admin/apps).

    Attributes:
        pubkey (str):
        name (str):
        commands (list[AdminAppCommandsItem]):
        roles (list[AdminAppRolesItem]): Every role the program holds, its own included.
        added_at (int): When the program first appeared on the hub.
        needs (list[AppNeedStatus]):
        avatar_url (str | Unset):
        description (str | Unset):
        role (AdminAppRole | Unset): The role the grant action made for this program; absent until the first grant.
        added_by (AdminAppAddedBy | Unset): The identity that made the invite bound to this program's key, when there is
            one.
    """

    pubkey: str
    name: str
    commands: list[AdminAppCommandsItem]
    roles: list[AdminAppRolesItem]
    added_at: int
    needs: list[AppNeedStatus]
    avatar_url: str | Unset = UNSET
    description: str | Unset = UNSET
    role: AdminAppRole | Unset = UNSET
    added_by: AdminAppAddedBy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pubkey = self.pubkey

        name = self.name

        commands = []
        for commands_item_data in self.commands:
            commands_item = commands_item_data.to_dict()
            commands.append(commands_item)

        roles = []
        for roles_item_data in self.roles:
            roles_item = roles_item_data.to_dict()
            roles.append(roles_item)

        added_at = self.added_at

        needs = []
        for needs_item_data in self.needs:
            needs_item = needs_item_data.to_dict()
            needs.append(needs_item)

        avatar_url = self.avatar_url

        description = self.description

        role: dict[str, Any] | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.to_dict()

        added_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.added_by, Unset):
            added_by = self.added_by.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pubkey": pubkey,
                "name": name,
                "commands": commands,
                "roles": roles,
                "added_at": added_at,
                "needs": needs,
            }
        )
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if description is not UNSET:
            field_dict["description"] = description
        if role is not UNSET:
            field_dict["role"] = role
        if added_by is not UNSET:
            field_dict["added_by"] = added_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.admin_app_added_by import AdminAppAddedBy
        from ..models.admin_app_commands_item import AdminAppCommandsItem
        from ..models.admin_app_role import AdminAppRole
        from ..models.admin_app_roles_item import AdminAppRolesItem
        from ..models.app_need_status import AppNeedStatus

        d = dict(src_dict)
        pubkey = d.pop("pubkey")

        name = d.pop("name")

        commands = []
        _commands = d.pop("commands")
        for commands_item_data in _commands:
            commands_item = AdminAppCommandsItem.from_dict(commands_item_data)

            commands.append(commands_item)

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = AdminAppRolesItem.from_dict(roles_item_data)

            roles.append(roles_item)

        added_at = d.pop("added_at")

        needs = []
        _needs = d.pop("needs")
        for needs_item_data in _needs:
            needs_item = AppNeedStatus.from_dict(needs_item_data)

            needs.append(needs_item)

        avatar_url = d.pop("avatar_url", UNSET)

        description = d.pop("description", UNSET)

        _role = d.pop("role", UNSET)
        role: AdminAppRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = AdminAppRole.from_dict(_role)

        _added_by = d.pop("added_by", UNSET)
        added_by: AdminAppAddedBy | Unset
        if isinstance(_added_by, Unset):
            added_by = UNSET
        else:
            added_by = AdminAppAddedBy.from_dict(_added_by)

        admin_app = cls(
            pubkey=pubkey,
            name=name,
            commands=commands,
            roles=roles,
            added_at=added_at,
            needs=needs,
            avatar_url=avatar_url,
            description=description,
            role=role,
            added_by=added_by,
        )

        admin_app.additional_properties = d
        return admin_app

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
