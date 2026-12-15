from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.crest_level_kind import CrestLevelKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="CrestLevel")


@_attrs_define
class CrestLevel:
    """One level's look (hub-crest.md). Level 0 is every member's; levels 1..n follow the linked badge.

    Attributes:
        level (int):
        name (str): The badge level's name; empty for level 0.
        kind (CrestLevelKind):
        colors (list[str]): #rrggbb: a fill, or a gradient.
        icon (None | str | Unset): One emoji.
        text (None | str | Unset):
        image_url (None | str | Unset): Path relative to the hub's URL.
        alt (None | str | Unset):
    """

    level: int
    name: str
    kind: CrestLevelKind
    colors: list[str]
    icon: None | str | Unset = UNSET
    text: None | str | Unset = UNSET
    image_url: None | str | Unset = UNSET
    alt: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        level = self.level

        name = self.name

        kind = self.kind.value

        colors = self.colors

        icon: None | str | Unset
        if isinstance(self.icon, Unset):
            icon = UNSET
        else:
            icon = self.icon

        text: None | str | Unset
        if isinstance(self.text, Unset):
            text = UNSET
        else:
            text = self.text

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        alt: None | str | Unset
        if isinstance(self.alt, Unset):
            alt = UNSET
        else:
            alt = self.alt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "level": level,
                "name": name,
                "kind": kind,
                "colors": colors,
            }
        )
        if icon is not UNSET:
            field_dict["icon"] = icon
        if text is not UNSET:
            field_dict["text"] = text
        if image_url is not UNSET:
            field_dict["image_url"] = image_url
        if alt is not UNSET:
            field_dict["alt"] = alt

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        level = d.pop("level")

        name = d.pop("name")

        kind = CrestLevelKind(d.pop("kind"))

        colors = cast(list[str], d.pop("colors"))

        def _parse_icon(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        icon = _parse_icon(d.pop("icon", UNSET))

        def _parse_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text = _parse_text(d.pop("text", UNSET))

        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("image_url", UNSET))

        def _parse_alt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt = _parse_alt(d.pop("alt", UNSET))

        crest_level = cls(
            level=level,
            name=name,
            kind=kind,
            colors=colors,
            icon=icon,
            text=text,
            image_url=image_url,
            alt=alt,
        )

        crest_level.additional_properties = d
        return crest_level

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
