from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_admin_settings_tags_body_emoji_type_0 import (
        UpdateAdminSettingsTagsBodyEmojiType0,
    )


T = TypeVar("T", bound="UpdateAdminSettingsTagsBody")


@_attrs_define
class UpdateAdminSettingsTagsBody:
    """
    Attributes:
        tags (list[str]):
        nsfw (bool | Unset):
        emoji (None | Unset | UpdateAdminSettingsTagsBodyEmojiType0):
    """

    tags: list[str]
    nsfw: bool | Unset = UNSET
    emoji: None | Unset | UpdateAdminSettingsTagsBodyEmojiType0 = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_admin_settings_tags_body_emoji_type_0 import (
            UpdateAdminSettingsTagsBodyEmojiType0,
        )

        tags = self.tags

        nsfw = self.nsfw

        emoji: dict[str, Any] | None | Unset
        if isinstance(self.emoji, Unset):
            emoji = UNSET
        elif isinstance(self.emoji, UpdateAdminSettingsTagsBodyEmojiType0):
            emoji = self.emoji.to_dict()
        else:
            emoji = self.emoji

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tags": tags,
            }
        )
        if nsfw is not UNSET:
            field_dict["nsfw"] = nsfw
        if emoji is not UNSET:
            field_dict["emoji"] = emoji

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.update_admin_settings_tags_body_emoji_type_0 import (
            UpdateAdminSettingsTagsBodyEmojiType0,
        )

        d = dict(src_dict)
        tags = cast(list[str], d.pop("tags"))

        nsfw = d.pop("nsfw", UNSET)

        def _parse_emoji(
            data: object,
        ) -> None | Unset | UpdateAdminSettingsTagsBodyEmojiType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                emoji_type_0 = UpdateAdminSettingsTagsBodyEmojiType0.from_dict(data)

                return emoji_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAdminSettingsTagsBodyEmojiType0, data)

        emoji = _parse_emoji(d.pop("emoji", UNSET))

        update_admin_settings_tags_body = cls(
            tags=tags,
            nsfw=nsfw,
            emoji=emoji,
        )

        update_admin_settings_tags_body.additional_properties = d
        return update_admin_settings_tags_body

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
