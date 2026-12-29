from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.sticker import Sticker


T = TypeVar("T", bound="StickerPack")


@_attrs_define
class StickerPack:
    """
    Attributes:
        id (str):
        name (str):
        created_by (str):
        created_at (int):
        stickers (list[Sticker]):
    """

    id: str
    name: str
    created_by: str
    created_at: int
    stickers: list[Sticker]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        created_by = self.created_by

        created_at = self.created_at

        stickers = []
        for stickers_item_data in self.stickers:
            stickers_item = stickers_item_data.to_dict()
            stickers.append(stickers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "created_by": created_by,
                "created_at": created_at,
                "stickers": stickers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sticker import Sticker

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        created_by = d.pop("created_by")

        created_at = d.pop("created_at")

        stickers = []
        _stickers = d.pop("stickers")
        for stickers_item_data in _stickers:
            stickers_item = Sticker.from_dict(stickers_item_data)

            stickers.append(stickers_item)

        sticker_pack = cls(
            id=id,
            name=name,
            created_by=created_by,
            created_at=created_at,
            stickers=stickers,
        )

        sticker_pack.additional_properties = d
        return sticker_pack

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
