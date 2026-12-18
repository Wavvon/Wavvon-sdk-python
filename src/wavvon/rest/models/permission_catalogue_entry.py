from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.permission_catalogue_entry_scope import PermissionCatalogueEntryScope
from ..types import UNSET, Unset

T = TypeVar("T", bound="PermissionCatalogueEntry")


@_attrs_define
class PermissionCatalogueEntry:
    """
    Attributes:
        id (str):  Example: moderation.ban.permanent.
        scope (PermissionCatalogueEntryScope): `hub_and_channel` may also be set as a channel overwrite. Offering a
            `hub` entry there is a 400.
        group (str): Dotted prefix, for grouping without re-splitting the id. Example: moderation.
        category (str | Unset): The section a roles screen shows it under: messages, voice, moderation, members,
            channels, events, hub, integrations, federation. Hubs advertising `permissions.categories`. Example: moderation.
    """

    id: str
    scope: PermissionCatalogueEntryScope
    group: str
    category: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        scope = self.scope.value

        group = self.group

        category = self.category

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "scope": scope,
                "group": group,
            }
        )
        if category is not UNSET:
            field_dict["category"] = category

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        scope = PermissionCatalogueEntryScope(d.pop("scope"))

        group = d.pop("group")

        category = d.pop("category", UNSET)

        permission_catalogue_entry = cls(
            id=id,
            scope=scope,
            group=group,
            category=category,
        )

        permission_catalogue_entry.additional_properties = d
        return permission_catalogue_entry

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
