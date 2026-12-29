from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Channel")


@_attrs_define
class Channel:
    """
    Attributes:
        id (str):
        name (str):
        created_by (str):
        parent_id (None | str):
        is_category (bool):
        display_order (int):
        description (None | str):
        icon (None | str):
        color (None | str):
        custom_icon_svg (None | str):
        created_at (int): Unix timestamp
        channel_type (str): `text`, `voice`, `forum`, `banner` or `spawner`. Always `text` for categories. On hubs with
            the `channels.voice` capability only a `voice` channel can be joined for voice; it has a chat as well, and a
            spawner's rooms are `voice`.
        is_temporary (bool): True for a join-to-create room spawned from a spawner channel.
        banner_url (str | Unset): Omitted unless set
        banner_file_id (str | Unset): Omitted unless set
        owner_pubkey (str | Unset): Temp channels only (omitted otherwise) — the joiner who owns the room.
        spawner_name_template (str | Unset): Spawner channels only (omitted otherwise) — the name template for spawned
            rooms.
        event_id (str | Unset): Auto-spawned squad rooms only (omitted otherwise) — the event the room was made for.
        forum_require_tag (bool | Unset): Forum channels — posts must carry at least one tag. Always false elsewhere.
        nsfw (bool | Unset): NSFW flag for this channel specifically
        slowmode_secs (int | Unset): Seconds a member must wait between messages here; 0 is off (capability
            channels.slowmode)
        can_move_members (bool | Unset): The caller's own `voice.move_members` on this channel, resolved channel-scoped,
            so a move-destination picker can offer only the channels that will accept the move (events.md §7.1).
        default_shown (bool | None | Unset): Shown on arrival, as set on this row (channel-browse.md, capability
            `channels.browse`). Null on a channel that inherits its category's; a category always has a value.
        shown (bool | Unset): Whether the caller shows this channel in the sidebar: their own choice, else the resolved
            default. Every readable channel is listed either way; hiding is the client's rendering (capability
            `channels.browse`).
    """

    id: str
    name: str
    created_by: str
    parent_id: None | str
    is_category: bool
    display_order: int
    description: None | str
    icon: None | str
    color: None | str
    custom_icon_svg: None | str
    created_at: int
    channel_type: str
    is_temporary: bool
    banner_url: str | Unset = UNSET
    banner_file_id: str | Unset = UNSET
    owner_pubkey: str | Unset = UNSET
    spawner_name_template: str | Unset = UNSET
    event_id: str | Unset = UNSET
    forum_require_tag: bool | Unset = UNSET
    nsfw: bool | Unset = UNSET
    slowmode_secs: int | Unset = UNSET
    can_move_members: bool | Unset = UNSET
    default_shown: bool | None | Unset = UNSET
    shown: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        created_by = self.created_by

        parent_id: None | str
        parent_id = self.parent_id

        is_category = self.is_category

        display_order = self.display_order

        description: None | str
        description = self.description

        icon: None | str
        icon = self.icon

        color: None | str
        color = self.color

        custom_icon_svg: None | str
        custom_icon_svg = self.custom_icon_svg

        created_at = self.created_at

        channel_type = self.channel_type

        is_temporary = self.is_temporary

        banner_url = self.banner_url

        banner_file_id = self.banner_file_id

        owner_pubkey = self.owner_pubkey

        spawner_name_template = self.spawner_name_template

        event_id = self.event_id

        forum_require_tag = self.forum_require_tag

        nsfw = self.nsfw

        slowmode_secs = self.slowmode_secs

        can_move_members = self.can_move_members

        default_shown: bool | None | Unset
        if isinstance(self.default_shown, Unset):
            default_shown = UNSET
        else:
            default_shown = self.default_shown

        shown = self.shown

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "created_by": created_by,
                "parent_id": parent_id,
                "is_category": is_category,
                "display_order": display_order,
                "description": description,
                "icon": icon,
                "color": color,
                "custom_icon_svg": custom_icon_svg,
                "created_at": created_at,
                "channel_type": channel_type,
                "is_temporary": is_temporary,
            }
        )
        if banner_url is not UNSET:
            field_dict["banner_url"] = banner_url
        if banner_file_id is not UNSET:
            field_dict["banner_file_id"] = banner_file_id
        if owner_pubkey is not UNSET:
            field_dict["owner_pubkey"] = owner_pubkey
        if spawner_name_template is not UNSET:
            field_dict["spawner_name_template"] = spawner_name_template
        if event_id is not UNSET:
            field_dict["event_id"] = event_id
        if forum_require_tag is not UNSET:
            field_dict["forum_require_tag"] = forum_require_tag
        if nsfw is not UNSET:
            field_dict["nsfw"] = nsfw
        if slowmode_secs is not UNSET:
            field_dict["slowmode_secs"] = slowmode_secs
        if can_move_members is not UNSET:
            field_dict["can_move_members"] = can_move_members
        if default_shown is not UNSET:
            field_dict["default_shown"] = default_shown
        if shown is not UNSET:
            field_dict["shown"] = shown

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        created_by = d.pop("created_by")

        def _parse_parent_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent_id = _parse_parent_id(d.pop("parent_id"))

        is_category = d.pop("is_category")

        display_order = d.pop("display_order")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_icon(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon = _parse_icon(d.pop("icon"))

        def _parse_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        color = _parse_color(d.pop("color"))

        def _parse_custom_icon_svg(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        custom_icon_svg = _parse_custom_icon_svg(d.pop("custom_icon_svg"))

        created_at = d.pop("created_at")

        channel_type = d.pop("channel_type")

        is_temporary = d.pop("is_temporary")

        banner_url = d.pop("banner_url", UNSET)

        banner_file_id = d.pop("banner_file_id", UNSET)

        owner_pubkey = d.pop("owner_pubkey", UNSET)

        spawner_name_template = d.pop("spawner_name_template", UNSET)

        event_id = d.pop("event_id", UNSET)

        forum_require_tag = d.pop("forum_require_tag", UNSET)

        nsfw = d.pop("nsfw", UNSET)

        slowmode_secs = d.pop("slowmode_secs", UNSET)

        can_move_members = d.pop("can_move_members", UNSET)

        def _parse_default_shown(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        default_shown = _parse_default_shown(d.pop("default_shown", UNSET))

        shown = d.pop("shown", UNSET)

        channel = cls(
            id=id,
            name=name,
            created_by=created_by,
            parent_id=parent_id,
            is_category=is_category,
            display_order=display_order,
            description=description,
            icon=icon,
            color=color,
            custom_icon_svg=custom_icon_svg,
            created_at=created_at,
            channel_type=channel_type,
            is_temporary=is_temporary,
            banner_url=banner_url,
            banner_file_id=banner_file_id,
            owner_pubkey=owner_pubkey,
            spawner_name_template=spawner_name_template,
            event_id=event_id,
            forum_require_tag=forum_require_tag,
            nsfw=nsfw,
            slowmode_secs=slowmode_secs,
            can_move_members=can_move_members,
            default_shown=default_shown,
            shown=shown,
        )

        channel.additional_properties = d
        return channel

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
