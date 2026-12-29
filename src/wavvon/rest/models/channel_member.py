from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.worn_crest import WornCrest


T = TypeVar("T", bound="ChannelMember")


@_attrs_define
class ChannelMember:
    """
    Attributes:
        public_key (str):
        display_name (None | str):
        avatar (None | str):
        online (bool): False for someone invisible, like for someone offline.
        group_role (None | str): The role they are listed under: a role of the alliance in a shared channel, a
            separately displayed role of the hub in any other.
        hub_public_key (str): The hub they are a member of.
        hub_name (str):
        status (str | Unset): Known values: `online`, `away`, `dnd`. Read an unknown one as `online`.
        status_custom (str | Unset):
        name_color (str | Unset): The color of their name, `#RRGGBB`: their alliance role's in a shared channel, else
            the one their own hub shows. Omitted when they have none or the hub shows none.
        crest (WornCrest | Unset): A crest worn on this hub, from another hub, with the look this hub cached. Absent
            when none, or when the hub's crest policy hides it.
        group_role_priority (int | Unset):
        hub_url (str | Unset): Where that hub is: the address to give when writing to them or befriending them from
            another hub. Omitted when the hub does not know its own.
    """

    public_key: str
    display_name: None | str
    avatar: None | str
    online: bool
    group_role: None | str
    hub_public_key: str
    hub_name: str
    status: str | Unset = UNSET
    status_custom: str | Unset = UNSET
    name_color: str | Unset = UNSET
    crest: WornCrest | Unset = UNSET
    group_role_priority: int | Unset = UNSET
    hub_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_key = self.public_key

        display_name: None | str
        display_name = self.display_name

        avatar: None | str
        avatar = self.avatar

        online = self.online

        group_role: None | str
        group_role = self.group_role

        hub_public_key = self.hub_public_key

        hub_name = self.hub_name

        status = self.status

        status_custom = self.status_custom

        name_color = self.name_color

        crest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.crest, Unset):
            crest = self.crest.to_dict()

        group_role_priority = self.group_role_priority

        hub_url = self.hub_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "public_key": public_key,
                "display_name": display_name,
                "avatar": avatar,
                "online": online,
                "group_role": group_role,
                "hub_public_key": hub_public_key,
                "hub_name": hub_name,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if status_custom is not UNSET:
            field_dict["status_custom"] = status_custom
        if name_color is not UNSET:
            field_dict["name_color"] = name_color
        if crest is not UNSET:
            field_dict["crest"] = crest
        if group_role_priority is not UNSET:
            field_dict["group_role_priority"] = group_role_priority
        if hub_url is not UNSET:
            field_dict["hub_url"] = hub_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.worn_crest import WornCrest

        d = dict(src_dict)
        public_key = d.pop("public_key")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        def _parse_avatar(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        avatar = _parse_avatar(d.pop("avatar"))

        online = d.pop("online")

        def _parse_group_role(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        group_role = _parse_group_role(d.pop("group_role"))

        hub_public_key = d.pop("hub_public_key")

        hub_name = d.pop("hub_name")

        status = d.pop("status", UNSET)

        status_custom = d.pop("status_custom", UNSET)

        name_color = d.pop("name_color", UNSET)

        _crest = d.pop("crest", UNSET)
        crest: WornCrest | Unset
        if isinstance(_crest, Unset):
            crest = UNSET
        else:
            crest = WornCrest.from_dict(_crest)

        group_role_priority = d.pop("group_role_priority", UNSET)

        hub_url = d.pop("hub_url", UNSET)

        channel_member = cls(
            public_key=public_key,
            display_name=display_name,
            avatar=avatar,
            online=online,
            group_role=group_role,
            hub_public_key=hub_public_key,
            hub_name=hub_name,
            status=status,
            status_custom=status_custom,
            name_color=name_color,
            crest=crest,
            group_role_priority=group_role_priority,
            hub_url=hub_url,
        )

        channel_member.additional_properties = d
        return channel_member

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
