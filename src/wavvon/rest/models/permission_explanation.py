from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permission_source import PermissionSource


T = TypeVar("T", bound="PermissionExplanation")


@_attrs_define
class PermissionExplanation:
    """
    Attributes:
        public_key (str):
        permission (str):
        allowed (bool):
        is_owner (bool):
        sources (list[PermissionSource]):
        channel_id (str | Unset):
    """

    public_key: str
    permission: str
    allowed: bool
    is_owner: bool
    sources: list[PermissionSource]
    channel_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_key = self.public_key

        permission = self.permission

        allowed = self.allowed

        is_owner = self.is_owner

        sources = []
        for sources_item_data in self.sources:
            sources_item = sources_item_data.to_dict()
            sources.append(sources_item)

        channel_id = self.channel_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "public_key": public_key,
                "permission": permission,
                "allowed": allowed,
                "is_owner": is_owner,
                "sources": sources,
            }
        )
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.permission_source import PermissionSource

        d = dict(src_dict)
        public_key = d.pop("public_key")

        permission = d.pop("permission")

        allowed = d.pop("allowed")

        is_owner = d.pop("is_owner")

        sources = []
        _sources = d.pop("sources")
        for sources_item_data in _sources:
            sources_item = PermissionSource.from_dict(sources_item_data)

            sources.append(sources_item)

        channel_id = d.pop("channel_id", UNSET)

        permission_explanation = cls(
            public_key=public_key,
            permission=permission,
            allowed=allowed,
            is_owner=is_owner,
            sources=sources,
            channel_id=channel_id,
        )

        permission_explanation.additional_properties = d
        return permission_explanation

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
