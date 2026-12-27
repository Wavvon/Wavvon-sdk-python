from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.guardian_acceptance import GuardianAcceptance


T = TypeVar("T", bound="RecoveryFriendRow")


@_attrs_define
class RecoveryFriendRow:
    """`acceptance` is what the PUT asks for, so a device with no other copy can write the table back; absent on hubs
    before 0.13.

        Attributes:
            friend_id (str):
            salt (str):
            commitment (str): SHA-256(salt || friend_id), what the policy carries.
            friend_hubs (list[str]):
            accepted_at (int):
            acceptance (GuardianAcceptance | Unset): A friend's consent to be a recovery guardian, signed by one of their
                devices (wire-format.md, `wavvon/guardian-acceptance/v1`), with the cert and chain a peer checks.
    """

    friend_id: str
    salt: str
    commitment: str
    friend_hubs: list[str]
    accepted_at: int
    acceptance: GuardianAcceptance | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        friend_id = self.friend_id

        salt = self.salt

        commitment = self.commitment

        friend_hubs = self.friend_hubs

        accepted_at = self.accepted_at

        acceptance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acceptance, Unset):
            acceptance = self.acceptance.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "friend_id": friend_id,
                "salt": salt,
                "commitment": commitment,
                "friend_hubs": friend_hubs,
                "accepted_at": accepted_at,
            }
        )
        if acceptance is not UNSET:
            field_dict["acceptance"] = acceptance

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.guardian_acceptance import GuardianAcceptance

        d = dict(src_dict)
        friend_id = d.pop("friend_id")

        salt = d.pop("salt")

        commitment = d.pop("commitment")

        friend_hubs = cast(list[str], d.pop("friend_hubs"))

        accepted_at = d.pop("accepted_at")

        _acceptance = d.pop("acceptance", UNSET)
        acceptance: GuardianAcceptance | Unset
        if isinstance(_acceptance, Unset):
            acceptance = UNSET
        else:
            acceptance = GuardianAcceptance.from_dict(_acceptance)

        recovery_friend_row = cls(
            friend_id=friend_id,
            salt=salt,
            commitment=commitment,
            friend_hubs=friend_hubs,
            accepted_at=accepted_at,
            acceptance=acceptance,
        )

        recovery_friend_row.additional_properties = d
        return recovery_friend_row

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
