from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetSoundboardSettingsResponse200")


@_attrs_define
class GetSoundboardSettingsResponse200:
    """
    Attributes:
        max_clip_secs (int | Unset): Longest clip, in seconds; default 10
        max_clip_bytes (int | Unset): Largest clip file, following max_clip_secs at 512 KB per 10 s
    """

    max_clip_secs: int | Unset = UNSET
    max_clip_bytes: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_clip_secs = self.max_clip_secs

        max_clip_bytes = self.max_clip_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_clip_secs is not UNSET:
            field_dict["max_clip_secs"] = max_clip_secs
        if max_clip_bytes is not UNSET:
            field_dict["max_clip_bytes"] = max_clip_bytes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        max_clip_secs = d.pop("max_clip_secs", UNSET)

        max_clip_bytes = d.pop("max_clip_bytes", UNSET)

        get_soundboard_settings_response_200 = cls(
            max_clip_secs=max_clip_secs,
            max_clip_bytes=max_clip_bytes,
        )

        get_soundboard_settings_response_200.additional_properties = d
        return get_soundboard_settings_response_200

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
