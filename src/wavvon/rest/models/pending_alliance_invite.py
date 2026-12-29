from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PendingAllianceInvite")


@_attrs_define
class PendingAllianceInvite:
    """An alliance invite another hub pushed here, waiting for an admin. `member_hub_names` and `shared_channel_count` are
    what the inviter stated when it sent the invite (this hub is not a member yet, so it cannot ask the alliance); null
    when the inviter did not send them. Capability `links.names`.

        Attributes:
            id (str):
            alliance_id (str):
            alliance_name (str):
            from_hub_url (str):
            from_hub_name (str):
            from_hub_public_key (str):
            invite_token (str):
            created_at (int):
            message (None | str):
            member_hub_names (list[str] | None | Unset): Every member hub of the alliance when the invite was sent, oldest
                first; the inviter is one of them.
            shared_channel_count (int | None | Unset): Channels the members share into the alliance (categories not
                counted), summed over every member the inviter could reach.
    """

    id: str
    alliance_id: str
    alliance_name: str
    from_hub_url: str
    from_hub_name: str
    from_hub_public_key: str
    invite_token: str
    created_at: int
    message: None | str
    member_hub_names: list[str] | None | Unset = UNSET
    shared_channel_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        alliance_id = self.alliance_id

        alliance_name = self.alliance_name

        from_hub_url = self.from_hub_url

        from_hub_name = self.from_hub_name

        from_hub_public_key = self.from_hub_public_key

        invite_token = self.invite_token

        created_at = self.created_at

        message: None | str
        message = self.message

        member_hub_names: list[str] | None | Unset
        if isinstance(self.member_hub_names, Unset):
            member_hub_names = UNSET
        elif isinstance(self.member_hub_names, list):
            member_hub_names = self.member_hub_names

        else:
            member_hub_names = self.member_hub_names

        shared_channel_count: int | None | Unset
        if isinstance(self.shared_channel_count, Unset):
            shared_channel_count = UNSET
        else:
            shared_channel_count = self.shared_channel_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "alliance_id": alliance_id,
                "alliance_name": alliance_name,
                "from_hub_url": from_hub_url,
                "from_hub_name": from_hub_name,
                "from_hub_public_key": from_hub_public_key,
                "invite_token": invite_token,
                "created_at": created_at,
                "message": message,
            }
        )
        if member_hub_names is not UNSET:
            field_dict["member_hub_names"] = member_hub_names
        if shared_channel_count is not UNSET:
            field_dict["shared_channel_count"] = shared_channel_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        alliance_id = d.pop("alliance_id")

        alliance_name = d.pop("alliance_name")

        from_hub_url = d.pop("from_hub_url")

        from_hub_name = d.pop("from_hub_name")

        from_hub_public_key = d.pop("from_hub_public_key")

        invite_token = d.pop("invite_token")

        created_at = d.pop("created_at")

        def _parse_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message = _parse_message(d.pop("message"))

        def _parse_member_hub_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                member_hub_names_type_0 = cast(list[str], data)

                return member_hub_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        member_hub_names = _parse_member_hub_names(d.pop("member_hub_names", UNSET))

        def _parse_shared_channel_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        shared_channel_count = _parse_shared_channel_count(
            d.pop("shared_channel_count", UNSET)
        )

        pending_alliance_invite = cls(
            id=id,
            alliance_id=alliance_id,
            alliance_name=alliance_name,
            from_hub_url=from_hub_url,
            from_hub_name=from_hub_name,
            from_hub_public_key=from_hub_public_key,
            invite_token=invite_token,
            created_at=created_at,
            message=message,
            member_hub_names=member_hub_names,
            shared_channel_count=shared_channel_count,
        )

        pending_alliance_invite.additional_properties = d
        return pending_alliance_invite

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
