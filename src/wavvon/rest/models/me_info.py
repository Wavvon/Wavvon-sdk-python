from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.me_info_approval_status import MeInfoApprovalStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.me_info_favorite_hubs_item import MeInfoFavoriteHubsItem
    from ..models.role import Role


T = TypeVar("T", bound="MeInfo")


@_attrs_define
class MeInfo:
    """`GET /me`. Required lists only what v0.2.0 already sent; the profile fields added since
    (pronouns, status, activities, colours, cover, favourite hubs and the privacy switches,
    birthday) are absent on an older hub, which a client reads as unset.

        Attributes:
            public_key (str):
            display_name (None | str):
            avatar (None | str):
            bio (None | str):
            approval_status (MeInfoApprovalStatus):
            roles (list[Role]):
            pronouns (None | str | Unset):
            status_message (None | str | Unset):
            activities (None | str | Unset):
            accent_color (None | str | Unset):
            cover (None | str | Unset):
            favorite_hubs (list[MeInfoFavoriteHubsItem] | Unset):
            show_hubs (bool | Unset):
            hidden_badges (list[str] | Unset): Badge ids hidden from other members on this card. Hubs advertising
                `badges.hide`.
            findable_by_allies (bool | Unset):
            widget_hidden (bool | Unset): Left out of the hub's public online widget. Hubs advertising `hub.widget`.
            birthday (None | str | Unset):
            name_color (None | str | Unset):
    """

    public_key: str
    display_name: None | str
    avatar: None | str
    bio: None | str
    approval_status: MeInfoApprovalStatus
    roles: list[Role]
    pronouns: None | str | Unset = UNSET
    status_message: None | str | Unset = UNSET
    activities: None | str | Unset = UNSET
    accent_color: None | str | Unset = UNSET
    cover: None | str | Unset = UNSET
    favorite_hubs: list[MeInfoFavoriteHubsItem] | Unset = UNSET
    show_hubs: bool | Unset = UNSET
    hidden_badges: list[str] | Unset = UNSET
    findable_by_allies: bool | Unset = UNSET
    widget_hidden: bool | Unset = UNSET
    birthday: None | str | Unset = UNSET
    name_color: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_key = self.public_key

        display_name: None | str
        display_name = self.display_name

        avatar: None | str
        avatar = self.avatar

        bio: None | str
        bio = self.bio

        approval_status = self.approval_status.value

        roles = []
        for roles_item_data in self.roles:
            roles_item = roles_item_data.to_dict()
            roles.append(roles_item)

        pronouns: None | str | Unset
        if isinstance(self.pronouns, Unset):
            pronouns = UNSET
        else:
            pronouns = self.pronouns

        status_message: None | str | Unset
        if isinstance(self.status_message, Unset):
            status_message = UNSET
        else:
            status_message = self.status_message

        activities: None | str | Unset
        if isinstance(self.activities, Unset):
            activities = UNSET
        else:
            activities = self.activities

        accent_color: None | str | Unset
        if isinstance(self.accent_color, Unset):
            accent_color = UNSET
        else:
            accent_color = self.accent_color

        cover: None | str | Unset
        if isinstance(self.cover, Unset):
            cover = UNSET
        else:
            cover = self.cover

        favorite_hubs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.favorite_hubs, Unset):
            favorite_hubs = []
            for favorite_hubs_item_data in self.favorite_hubs:
                favorite_hubs_item = favorite_hubs_item_data.to_dict()
                favorite_hubs.append(favorite_hubs_item)

        show_hubs = self.show_hubs

        hidden_badges: list[str] | Unset = UNSET
        if not isinstance(self.hidden_badges, Unset):
            hidden_badges = self.hidden_badges

        findable_by_allies = self.findable_by_allies

        widget_hidden = self.widget_hidden

        birthday: None | str | Unset
        if isinstance(self.birthday, Unset):
            birthday = UNSET
        else:
            birthday = self.birthday

        name_color: None | str | Unset
        if isinstance(self.name_color, Unset):
            name_color = UNSET
        else:
            name_color = self.name_color

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "public_key": public_key,
                "display_name": display_name,
                "avatar": avatar,
                "bio": bio,
                "approval_status": approval_status,
                "roles": roles,
            }
        )
        if pronouns is not UNSET:
            field_dict["pronouns"] = pronouns
        if status_message is not UNSET:
            field_dict["status_message"] = status_message
        if activities is not UNSET:
            field_dict["activities"] = activities
        if accent_color is not UNSET:
            field_dict["accent_color"] = accent_color
        if cover is not UNSET:
            field_dict["cover"] = cover
        if favorite_hubs is not UNSET:
            field_dict["favorite_hubs"] = favorite_hubs
        if show_hubs is not UNSET:
            field_dict["show_hubs"] = show_hubs
        if hidden_badges is not UNSET:
            field_dict["hidden_badges"] = hidden_badges
        if findable_by_allies is not UNSET:
            field_dict["findable_by_allies"] = findable_by_allies
        if widget_hidden is not UNSET:
            field_dict["widget_hidden"] = widget_hidden
        if birthday is not UNSET:
            field_dict["birthday"] = birthday
        if name_color is not UNSET:
            field_dict["name_color"] = name_color

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.me_info_favorite_hubs_item import MeInfoFavoriteHubsItem
        from ..models.role import Role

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

        def _parse_bio(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        bio = _parse_bio(d.pop("bio"))

        approval_status = MeInfoApprovalStatus(d.pop("approval_status"))

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = Role.from_dict(roles_item_data)

            roles.append(roles_item)

        def _parse_pronouns(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pronouns = _parse_pronouns(d.pop("pronouns", UNSET))

        def _parse_status_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_message = _parse_status_message(d.pop("status_message", UNSET))

        def _parse_activities(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activities = _parse_activities(d.pop("activities", UNSET))

        def _parse_accent_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accent_color = _parse_accent_color(d.pop("accent_color", UNSET))

        def _parse_cover(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cover = _parse_cover(d.pop("cover", UNSET))

        _favorite_hubs = d.pop("favorite_hubs", UNSET)
        favorite_hubs: list[MeInfoFavoriteHubsItem] | Unset = UNSET
        if _favorite_hubs is not UNSET:
            favorite_hubs = []
            for favorite_hubs_item_data in _favorite_hubs:
                favorite_hubs_item = MeInfoFavoriteHubsItem.from_dict(
                    favorite_hubs_item_data
                )

                favorite_hubs.append(favorite_hubs_item)

        show_hubs = d.pop("show_hubs", UNSET)

        hidden_badges = cast(list[str], d.pop("hidden_badges", UNSET))

        findable_by_allies = d.pop("findable_by_allies", UNSET)

        widget_hidden = d.pop("widget_hidden", UNSET)

        def _parse_birthday(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        birthday = _parse_birthday(d.pop("birthday", UNSET))

        def _parse_name_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_color = _parse_name_color(d.pop("name_color", UNSET))

        me_info = cls(
            public_key=public_key,
            display_name=display_name,
            avatar=avatar,
            bio=bio,
            approval_status=approval_status,
            roles=roles,
            pronouns=pronouns,
            status_message=status_message,
            activities=activities,
            accent_color=accent_color,
            cover=cover,
            favorite_hubs=favorite_hubs,
            show_hubs=show_hubs,
            hidden_badges=hidden_badges,
            findable_by_allies=findable_by_allies,
            widget_hidden=widget_hidden,
            birthday=birthday,
            name_color=name_color,
        )

        me_info.additional_properties = d
        return me_info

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
