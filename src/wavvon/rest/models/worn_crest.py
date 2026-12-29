from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.worn_crest_kind import WornCrestKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="WornCrest")


@_attrs_define
class WornCrest:
    """A crest worn on this hub, from another hub, with the look this hub cached. Absent when none, or when the hub's crest
    policy hides it.

        Attributes:
            hub_url (str):
            hub_name (str):
            level (int):
            level_name (str):
            kind (WornCrestKind):
            colors (list[str]):
            verified (bool): False while the crest's hub could not be asked.
            icon (str | Unset):
            text (str | Unset):
            image_url (str | Unset): The copy on the hub that answers: /crests/image/{hash}?from={key}, where the key is the
                hub that made the copy. Ask the address as it is.
            alt (str | Unset):
    """

    hub_url: str
    hub_name: str
    level: int
    level_name: str
    kind: WornCrestKind
    colors: list[str]
    verified: bool
    icon: str | Unset = UNSET
    text: str | Unset = UNSET
    image_url: str | Unset = UNSET
    alt: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hub_url = self.hub_url

        hub_name = self.hub_name

        level = self.level

        level_name = self.level_name

        kind = self.kind.value

        colors = self.colors

        verified = self.verified

        icon = self.icon

        text = self.text

        image_url = self.image_url

        alt = self.alt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hub_url": hub_url,
                "hub_name": hub_name,
                "level": level,
                "level_name": level_name,
                "kind": kind,
                "colors": colors,
                "verified": verified,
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
        hub_url = d.pop("hub_url")

        hub_name = d.pop("hub_name")

        level = d.pop("level")

        level_name = d.pop("level_name")

        kind = WornCrestKind(d.pop("kind"))

        colors = cast(list[str], d.pop("colors"))

        verified = d.pop("verified")

        icon = d.pop("icon", UNSET)

        text = d.pop("text", UNSET)

        image_url = d.pop("image_url", UNSET)

        alt = d.pop("alt", UNSET)

        worn_crest = cls(
            hub_url=hub_url,
            hub_name=hub_name,
            level=level,
            level_name=level_name,
            kind=kind,
            colors=colors,
            verified=verified,
            icon=icon,
            text=text,
            image_url=image_url,
            alt=alt,
        )

        worn_crest.additional_properties = d
        return worn_crest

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
