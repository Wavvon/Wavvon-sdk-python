from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sticker_state import StickerState

T = TypeVar("T", bound="Sticker")


@_attrs_define
class Sticker:
    """A sticker this hub holds (stickers.md). `url` is relative to the hub that holds it, which is the only hub a reader
    fetches from.

        Attributes:
            id (str):
            name (str):
            url (str): `/stickers/{sha256}`
            sha256 (str): Hash of the stored WebP, computed by this hub
            width (int):
            height (int):
            origin_hub_url (None | str): The hub whose pack it came from; null for this hub's own pack stickers. Verified:
                this hub fetched the hash from there.
            origin_hub_name (None | str):
            state (StickerState): `removed`: a moderator deleted it. `evicted`: space was needed; sending it again re-
                fetches it from its origin.
    """

    id: str
    name: str
    url: str
    sha256: str
    width: int
    height: int
    origin_hub_url: None | str
    origin_hub_name: None | str
    state: StickerState
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        url = self.url

        sha256 = self.sha256

        width = self.width

        height = self.height

        origin_hub_url: None | str
        origin_hub_url = self.origin_hub_url

        origin_hub_name: None | str
        origin_hub_name = self.origin_hub_name

        state = self.state.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "url": url,
                "sha256": sha256,
                "width": width,
                "height": height,
                "origin_hub_url": origin_hub_url,
                "origin_hub_name": origin_hub_name,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        url = d.pop("url")

        sha256 = d.pop("sha256")

        width = d.pop("width")

        height = d.pop("height")

        def _parse_origin_hub_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        origin_hub_url = _parse_origin_hub_url(d.pop("origin_hub_url"))

        def _parse_origin_hub_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        origin_hub_name = _parse_origin_hub_name(d.pop("origin_hub_name"))

        state = StickerState(d.pop("state"))

        sticker = cls(
            id=id,
            name=name,
            url=url,
            sha256=sha256,
            width=width,
            height=height,
            origin_hub_url=origin_hub_url,
            origin_hub_name=origin_hub_name,
            state=state,
        )

        sticker.additional_properties = d
        return sticker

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
