from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ForumTag")


@_attrs_define
class ForumTag:
    """
    Attributes:
        id (str):
        channel_id (str):
        label (str):
        color (None | str):
        position (int):
        created_at (int):
    """

    id: str
    channel_id: str
    label: str
    color: None | str
    position: int
    created_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        channel_id = self.channel_id

        label = self.label

        color: None | str
        color = self.color

        position = self.position

        created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel_id": channel_id,
                "label": label,
                "color": color,
                "position": position,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        channel_id = d.pop("channel_id")

        label = d.pop("label")

        def _parse_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        color = _parse_color(d.pop("color"))

        position = d.pop("position")

        created_at = d.pop("created_at")

        forum_tag = cls(
            id=id,
            channel_id=channel_id,
            label=label,
            color=color,
            position=position,
            created_at=created_at,
        )

        forum_tag.additional_properties = d
        return forum_tag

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
