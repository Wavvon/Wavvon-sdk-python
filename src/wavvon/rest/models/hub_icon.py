from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="HubIcon")


@_attrs_define
class HubIcon:
    """
    Attributes:
        id (str):
        name (str):
        svg_content (str):
        uploaded_by (str):
        created_at (int):
    """

    id: str
    name: str
    svg_content: str
    uploaded_by: str
    created_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        svg_content = self.svg_content

        uploaded_by = self.uploaded_by

        created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "svg_content": svg_content,
                "uploaded_by": uploaded_by,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        svg_content = d.pop("svg_content")

        uploaded_by = d.pop("uploaded_by")

        created_at = d.pop("created_at")

        hub_icon = cls(
            id=id,
            name=name,
            svg_content=svg_content,
            uploaded_by=uploaded_by,
            created_at=created_at,
        )

        hub_icon.additional_properties = d
        return hub_icon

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
