from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.sticker_budget import StickerBudget


T = TypeVar("T", bound="StickerUsage")


@_attrs_define
class StickerUsage:
    """
    Attributes:
        packs (StickerBudget):
        packs_warning (bool): Packs are at or past `stickers_packs_warn_percent` of their cap
        copies (StickerBudget):
        evictions (int): Copies whose bytes were dropped for space and have not come back
    """

    packs: StickerBudget
    packs_warning: bool
    copies: StickerBudget
    evictions: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        packs = self.packs.to_dict()

        packs_warning = self.packs_warning

        copies = self.copies.to_dict()

        evictions = self.evictions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "packs": packs,
                "packs_warning": packs_warning,
                "copies": copies,
                "evictions": evictions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sticker_budget import StickerBudget

        d = dict(src_dict)
        packs = StickerBudget.from_dict(d.pop("packs"))

        packs_warning = d.pop("packs_warning")

        copies = StickerBudget.from_dict(d.pop("copies"))

        evictions = d.pop("evictions")

        sticker_usage = cls(
            packs=packs,
            packs_warning=packs_warning,
            copies=copies,
            evictions=evictions,
        )

        sticker_usage.additional_properties = d
        return sticker_usage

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
