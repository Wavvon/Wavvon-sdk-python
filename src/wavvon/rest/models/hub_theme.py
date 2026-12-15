from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="HubTheme")


@_attrs_define
class HubTheme:
    """
    Attributes:
        id (str): Short URL-safe random id
        name (str): The package manifest's name
        sha256 (str): Hex SHA-256 of the package bytes
        has_preview (bool):
        in_use (bool): At most one theme is
        uploaded_at (datetime.datetime):
        updated_at (datetime.datetime): Moves when the package is replaced
    """

    id: str
    name: str
    sha256: str
    has_preview: bool
    in_use: bool
    uploaded_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        sha256 = self.sha256

        has_preview = self.has_preview

        in_use = self.in_use

        uploaded_at = self.uploaded_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "sha256": sha256,
                "has_preview": has_preview,
                "in_use": in_use,
                "uploaded_at": uploaded_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        sha256 = d.pop("sha256")

        has_preview = d.pop("has_preview")

        in_use = d.pop("in_use")

        uploaded_at = datetime.datetime.fromisoformat(d.pop("uploaded_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        hub_theme = cls(
            id=id,
            name=name,
            sha256=sha256,
            has_preview=has_preview,
            in_use=in_use,
            uploaded_at=uploaded_at,
            updated_at=updated_at,
        )

        hub_theme.additional_properties = d
        return hub_theme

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
