from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetStickerPackLimitsResponse200")


@_attrs_define
class GetStickerPackLimitsResponse200:
    """
    Attributes:
        stickers_max_file_bytes (int):
    """

    stickers_max_file_bytes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stickers_max_file_bytes = self.stickers_max_file_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stickers_max_file_bytes": stickers_max_file_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        stickers_max_file_bytes = d.pop("stickers_max_file_bytes")

        get_sticker_pack_limits_response_200 = cls(
            stickers_max_file_bytes=stickers_max_file_bytes,
        )

        get_sticker_pack_limits_response_200.additional_properties = d
        return get_sticker_pack_limits_response_200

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
