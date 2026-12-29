from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SoundboardSettings")


@_attrs_define
class SoundboardSettings:
    """
    Attributes:
        max_clip_secs (int): Longest clip, in seconds; default 10
        max_clip_bytes (int): Largest clip file, following max_clip_secs at 512 KB per 10 s
    """

    max_clip_secs: int
    max_clip_bytes: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_clip_secs = self.max_clip_secs

        max_clip_bytes = self.max_clip_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "max_clip_secs": max_clip_secs,
                "max_clip_bytes": max_clip_bytes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        max_clip_secs = d.pop("max_clip_secs")

        max_clip_bytes = d.pop("max_clip_bytes")

        soundboard_settings = cls(
            max_clip_secs=max_clip_secs,
            max_clip_bytes=max_clip_bytes,
        )

        soundboard_settings.additional_properties = d
        return soundboard_settings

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
