from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AllianceSharedChannel")


@_attrs_define
class AllianceSharedChannel:
    """
    Attributes:
        channel_id (str):
        channel_name (str):
        hub_public_key (str): The hub that owns the channel.
        hub_name (str):
        channel_type (str): `text`, `voice`, `forum`, `banner` or `spawner`.
        parent_id (None | str):
        is_category (bool):
        description (str | Unset):
        icon (str | Unset):
        color (str | Unset):
        custom_icon_svg (str | Unset):
        banner_url (str | Unset):
        banner_file_id (str | Unset): An uploaded banner image, at `/uploads/{id}` on this hub for its own channel and
            `/alliances/{alliance_id}/uploads/{id}` for an ally's.
        forum_require_tag (bool | Unset):
        nsfw (bool | Unset):
        slowmode_secs (int | Unset): As on the channel itself, like the description, icon, colour and banner above; each
            is omitted unless set. Hubs advertising `alliance.channels` send them.
        unreachable (bool | Unset): True while the hub that owns the channel cannot be reached: the entry is the last
            list it gave, and a request about the channel answers 503 `allied_hub_unreachable` until the link is back.
            Absent means false; hubs before 0.13 never send it.
        accessible (bool | Unset): Whether the caller may enter it: read it, or join it for a voice room. Absent means
            true; hubs advertising `alliance.channels` send it.
        banned (bool | Unset): True when `accessible` is false because the hub that owns the channel has banned the
            caller. Absent means false.
        shown (bool | Unset): Whether the caller keeps it in their channel list (`PUT
            /channels/{channel_id}/visibility`). Absent means true; hubs advertising `alliance.channels` send it.
    """

    channel_id: str
    channel_name: str
    hub_public_key: str
    hub_name: str
    channel_type: str
    parent_id: None | str
    is_category: bool
    description: str | Unset = UNSET
    icon: str | Unset = UNSET
    color: str | Unset = UNSET
    custom_icon_svg: str | Unset = UNSET
    banner_url: str | Unset = UNSET
    banner_file_id: str | Unset = UNSET
    forum_require_tag: bool | Unset = UNSET
    nsfw: bool | Unset = UNSET
    slowmode_secs: int | Unset = UNSET
    unreachable: bool | Unset = UNSET
    accessible: bool | Unset = UNSET
    banned: bool | Unset = UNSET
    shown: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        channel_name = self.channel_name

        hub_public_key = self.hub_public_key

        hub_name = self.hub_name

        channel_type = self.channel_type

        parent_id: None | str
        parent_id = self.parent_id

        is_category = self.is_category

        description = self.description

        icon = self.icon

        color = self.color

        custom_icon_svg = self.custom_icon_svg

        banner_url = self.banner_url

        banner_file_id = self.banner_file_id

        forum_require_tag = self.forum_require_tag

        nsfw = self.nsfw

        slowmode_secs = self.slowmode_secs

        unreachable = self.unreachable

        accessible = self.accessible

        banned = self.banned

        shown = self.shown

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_id": channel_id,
                "channel_name": channel_name,
                "hub_public_key": hub_public_key,
                "hub_name": hub_name,
                "channel_type": channel_type,
                "parent_id": parent_id,
                "is_category": is_category,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if icon is not UNSET:
            field_dict["icon"] = icon
        if color is not UNSET:
            field_dict["color"] = color
        if custom_icon_svg is not UNSET:
            field_dict["custom_icon_svg"] = custom_icon_svg
        if banner_url is not UNSET:
            field_dict["banner_url"] = banner_url
        if banner_file_id is not UNSET:
            field_dict["banner_file_id"] = banner_file_id
        if forum_require_tag is not UNSET:
            field_dict["forum_require_tag"] = forum_require_tag
        if nsfw is not UNSET:
            field_dict["nsfw"] = nsfw
        if slowmode_secs is not UNSET:
            field_dict["slowmode_secs"] = slowmode_secs
        if unreachable is not UNSET:
            field_dict["unreachable"] = unreachable
        if accessible is not UNSET:
            field_dict["accessible"] = accessible
        if banned is not UNSET:
            field_dict["banned"] = banned
        if shown is not UNSET:
            field_dict["shown"] = shown

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        channel_id = d.pop("channel_id")

        channel_name = d.pop("channel_name")

        hub_public_key = d.pop("hub_public_key")

        hub_name = d.pop("hub_name")

        channel_type = d.pop("channel_type")

        def _parse_parent_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent_id = _parse_parent_id(d.pop("parent_id"))

        is_category = d.pop("is_category")

        description = d.pop("description", UNSET)

        icon = d.pop("icon", UNSET)

        color = d.pop("color", UNSET)

        custom_icon_svg = d.pop("custom_icon_svg", UNSET)

        banner_url = d.pop("banner_url", UNSET)

        banner_file_id = d.pop("banner_file_id", UNSET)

        forum_require_tag = d.pop("forum_require_tag", UNSET)

        nsfw = d.pop("nsfw", UNSET)

        slowmode_secs = d.pop("slowmode_secs", UNSET)

        unreachable = d.pop("unreachable", UNSET)

        accessible = d.pop("accessible", UNSET)

        banned = d.pop("banned", UNSET)

        shown = d.pop("shown", UNSET)

        alliance_shared_channel = cls(
            channel_id=channel_id,
            channel_name=channel_name,
            hub_public_key=hub_public_key,
            hub_name=hub_name,
            channel_type=channel_type,
            parent_id=parent_id,
            is_category=is_category,
            description=description,
            icon=icon,
            color=color,
            custom_icon_svg=custom_icon_svg,
            banner_url=banner_url,
            banner_file_id=banner_file_id,
            forum_require_tag=forum_require_tag,
            nsfw=nsfw,
            slowmode_secs=slowmode_secs,
            unreachable=unreachable,
            accessible=accessible,
            banned=banned,
            shown=shown,
        )

        alliance_shared_channel.additional_properties = d
        return alliance_shared_channel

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
