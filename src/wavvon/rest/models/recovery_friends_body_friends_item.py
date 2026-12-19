from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recovery_friends_body_friends_item_acceptance import (
        RecoveryFriendsBodyFriendsItemAcceptance,
    )


T = TypeVar("T", bound="RecoveryFriendsBodyFriendsItem")


@_attrs_define
class RecoveryFriendsBodyFriendsItem:
    """
    Attributes:
        friend_id (str):
        salt (str):
        acceptance (RecoveryFriendsBodyFriendsItemAcceptance):
        friend_hubs (list[str] | Unset):
    """

    friend_id: str
    salt: str
    acceptance: RecoveryFriendsBodyFriendsItemAcceptance
    friend_hubs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        friend_id = self.friend_id

        salt = self.salt

        acceptance = self.acceptance.to_dict()

        friend_hubs: list[str] | Unset = UNSET
        if not isinstance(self.friend_hubs, Unset):
            friend_hubs = self.friend_hubs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "friend_id": friend_id,
                "salt": salt,
                "acceptance": acceptance,
            }
        )
        if friend_hubs is not UNSET:
            field_dict["friend_hubs"] = friend_hubs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recovery_friends_body_friends_item_acceptance import (
            RecoveryFriendsBodyFriendsItemAcceptance,
        )

        d = dict(src_dict)
        friend_id = d.pop("friend_id")

        salt = d.pop("salt")

        acceptance = RecoveryFriendsBodyFriendsItemAcceptance.from_dict(
            d.pop("acceptance")
        )

        friend_hubs = cast(list[str], d.pop("friend_hubs", UNSET))

        recovery_friends_body_friends_item = cls(
            friend_id=friend_id,
            salt=salt,
            acceptance=acceptance,
            friend_hubs=friend_hubs,
        )

        recovery_friends_body_friends_item.additional_properties = d
        return recovery_friends_body_friends_item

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
