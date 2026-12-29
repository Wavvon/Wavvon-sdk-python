from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.badge_summary import BadgeSummary
    from ..models.favorite_hub import FavoriteHub
    from ..models.member_exit import MemberExit
    from ..models.role_summary import RoleSummary
    from ..models.worn_crest import WornCrest


T = TypeVar("T", bound="UserProfile")


@_attrs_define
class UserProfile:
    """
    Attributes:
        public_key (str):
        display_name (None | str):
        avatar (None | str):
        joined_at (int):
        roles (list[RoleSummary]):
        badges (list[BadgeSummary]): The member's active catalogue badges on this hub (an award whose certificate is
            neither revoked nor expired, of a badge an admin has not hidden), oldest award first. Behind the `badges.earned`
            capability; an older hub listed hub-to-hub badges here, which never matched a member.
        bio (None | str | Unset):
        pronouns (None | str | Unset):
        status_message (None | str | Unset):
        activities (None | str | Unset):
        accent_color (None | str | Unset):
        cover (None | str | Unset):
        name_color (None | str | Unset):
        birthday (None | str | Unset):
        show_hubs (bool | Unset):
        favorite_hubs (list[FavoriteHub] | Unset):
        former_member (bool | Unset): Left, kicked or banned. Every field but the name is then empty. Behind the
            `members.former` capability.
        exit_ (MemberExit | Unset): How the membership ended. Present only for a former member, and only to a caller who
            may kick or ban.
        crest (WornCrest | Unset): A crest worn on this hub, from another hub, with the look this hub cached. Absent
            when none, or when the hub's crest policy hides it.
        unreachable_hub (str | Unset): The name of the allied hub this person is a member of, present while that hub
            does not answer: only the name, the picture, the name color and the crest are filled in. The hub answers so
            within a few seconds instead of refusing.
    """

    public_key: str
    display_name: None | str
    avatar: None | str
    joined_at: int
    roles: list[RoleSummary]
    badges: list[BadgeSummary]
    bio: None | str | Unset = UNSET
    pronouns: None | str | Unset = UNSET
    status_message: None | str | Unset = UNSET
    activities: None | str | Unset = UNSET
    accent_color: None | str | Unset = UNSET
    cover: None | str | Unset = UNSET
    name_color: None | str | Unset = UNSET
    birthday: None | str | Unset = UNSET
    show_hubs: bool | Unset = UNSET
    favorite_hubs: list[FavoriteHub] | Unset = UNSET
    former_member: bool | Unset = UNSET
    exit_: MemberExit | Unset = UNSET
    crest: WornCrest | Unset = UNSET
    unreachable_hub: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_key = self.public_key

        display_name: None | str
        display_name = self.display_name

        avatar: None | str
        avatar = self.avatar

        joined_at = self.joined_at

        roles = []
        for roles_item_data in self.roles:
            roles_item = roles_item_data.to_dict()
            roles.append(roles_item)

        badges = []
        for badges_item_data in self.badges:
            badges_item = badges_item_data.to_dict()
            badges.append(badges_item)

        bio: None | str | Unset
        if isinstance(self.bio, Unset):
            bio = UNSET
        else:
            bio = self.bio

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

        name_color: None | str | Unset
        if isinstance(self.name_color, Unset):
            name_color = UNSET
        else:
            name_color = self.name_color

        birthday: None | str | Unset
        if isinstance(self.birthday, Unset):
            birthday = UNSET
        else:
            birthday = self.birthday

        show_hubs = self.show_hubs

        favorite_hubs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.favorite_hubs, Unset):
            favorite_hubs = []
            for favorite_hubs_item_data in self.favorite_hubs:
                favorite_hubs_item = favorite_hubs_item_data.to_dict()
                favorite_hubs.append(favorite_hubs_item)

        former_member = self.former_member

        exit_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.exit_, Unset):
            exit_ = self.exit_.to_dict()

        crest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.crest, Unset):
            crest = self.crest.to_dict()

        unreachable_hub = self.unreachable_hub

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "public_key": public_key,
                "display_name": display_name,
                "avatar": avatar,
                "joined_at": joined_at,
                "roles": roles,
                "badges": badges,
            }
        )
        if bio is not UNSET:
            field_dict["bio"] = bio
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
        if name_color is not UNSET:
            field_dict["name_color"] = name_color
        if birthday is not UNSET:
            field_dict["birthday"] = birthday
        if show_hubs is not UNSET:
            field_dict["show_hubs"] = show_hubs
        if favorite_hubs is not UNSET:
            field_dict["favorite_hubs"] = favorite_hubs
        if former_member is not UNSET:
            field_dict["former_member"] = former_member
        if exit_ is not UNSET:
            field_dict["exit"] = exit_
        if crest is not UNSET:
            field_dict["crest"] = crest
        if unreachable_hub is not UNSET:
            field_dict["unreachable_hub"] = unreachable_hub

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.badge_summary import BadgeSummary
        from ..models.favorite_hub import FavoriteHub
        from ..models.member_exit import MemberExit
        from ..models.role_summary import RoleSummary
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

        joined_at = d.pop("joined_at")

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = RoleSummary.from_dict(roles_item_data)

            roles.append(roles_item)

        badges = []
        _badges = d.pop("badges")
        for badges_item_data in _badges:
            badges_item = BadgeSummary.from_dict(badges_item_data)

            badges.append(badges_item)

        def _parse_bio(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bio = _parse_bio(d.pop("bio", UNSET))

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

        def _parse_name_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name_color = _parse_name_color(d.pop("name_color", UNSET))

        def _parse_birthday(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        birthday = _parse_birthday(d.pop("birthday", UNSET))

        show_hubs = d.pop("show_hubs", UNSET)

        _favorite_hubs = d.pop("favorite_hubs", UNSET)
        favorite_hubs: list[FavoriteHub] | Unset = UNSET
        if _favorite_hubs is not UNSET:
            favorite_hubs = []
            for favorite_hubs_item_data in _favorite_hubs:
                favorite_hubs_item = FavoriteHub.from_dict(favorite_hubs_item_data)

                favorite_hubs.append(favorite_hubs_item)

        former_member = d.pop("former_member", UNSET)

        _exit_ = d.pop("exit", UNSET)
        exit_: MemberExit | Unset
        if isinstance(_exit_, Unset):
            exit_ = UNSET
        else:
            exit_ = MemberExit.from_dict(_exit_)

        _crest = d.pop("crest", UNSET)
        crest: WornCrest | Unset
        if isinstance(_crest, Unset):
            crest = UNSET
        else:
            crest = WornCrest.from_dict(_crest)

        unreachable_hub = d.pop("unreachable_hub", UNSET)

        user_profile = cls(
            public_key=public_key,
            display_name=display_name,
            avatar=avatar,
            joined_at=joined_at,
            roles=roles,
            badges=badges,
            bio=bio,
            pronouns=pronouns,
            status_message=status_message,
            activities=activities,
            accent_color=accent_color,
            cover=cover,
            name_color=name_color,
            birthday=birthday,
            show_hubs=show_hubs,
            favorite_hubs=favorite_hubs,
            former_member=former_member,
            exit_=exit_,
            crest=crest,
            unreachable_hub=unreachable_hub,
        )

        user_profile.additional_properties = d
        return user_profile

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
