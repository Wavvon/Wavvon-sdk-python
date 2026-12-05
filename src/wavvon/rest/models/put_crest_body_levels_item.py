from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.put_crest_body_levels_item_kind import PutCrestBodyLevelsItemKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="PutCrestBodyLevelsItem")


@_attrs_define
class PutCrestBodyLevelsItem:
    """
    Attributes:
        level (int):
        kind (PutCrestBodyLevelsItemKind):
        icon (str | Unset):
        text (str | Unset):
        colors (list[str] | Unset):
        image (str | Unset): base64 data: URL; 72 px high, at most 288 px wide, 64 KB
        alt (str | Unset):
    """

    level: int
    kind: PutCrestBodyLevelsItemKind
    icon: str | Unset = UNSET
    text: str | Unset = UNSET
    colors: list[str] | Unset = UNSET
    image: str | Unset = UNSET
    alt: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level = self.level

        kind = self.kind.value

        icon = self.icon

        text = self.text

        colors: list[str] | Unset = UNSET
        if not isinstance(self.colors, Unset):
            colors = self.colors

        image = self.image

        alt = self.alt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "kind": kind,
            }
        )
        if icon is not UNSET:
            field_dict["icon"] = icon
        if text is not UNSET:
            field_dict["text"] = text
        if colors is not UNSET:
            field_dict["colors"] = colors
        if image is not UNSET:
            field_dict["image"] = image
        if alt is not UNSET:
            field_dict["alt"] = alt

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        level = d.pop("level")

        kind = PutCrestBodyLevelsItemKind(d.pop("kind"))

        icon = d.pop("icon", UNSET)

        text = d.pop("text", UNSET)

        colors = cast(list[str], d.pop("colors", UNSET))

        image = d.pop("image", UNSET)

        alt = d.pop("alt", UNSET)

        put_crest_body_levels_item = cls(
            level=level,
            kind=kind,
            icon=icon,
            text=text,
            colors=colors,
            image=image,
            alt=alt,
        )

        put_crest_body_levels_item.additional_properties = d
        return put_crest_body_levels_item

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
