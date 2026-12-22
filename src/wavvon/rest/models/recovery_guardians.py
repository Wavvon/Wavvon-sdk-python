from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recovery_friend_row import RecoveryFriendRow
    from ..models.recovery_passkey_here import RecoveryPasskeyHere
    from ..models.recovery_policy import RecoveryPolicy
    from ..models.recovery_totp_status import RecoveryTotpStatus


T = TypeVar("T", bound="RecoveryGuardians")


@_attrs_define
class RecoveryGuardians:
    """
    Attributes:
        policy (None | RecoveryPolicy):
        totp (list[RecoveryTotpStatus]):
        passkeys (list[RecoveryPasskeyHere]):
        friends (list[RecoveryFriendRow]):
        offers_admin_guardian (bool): This hub offers the admin guardian (capability `recovery.admin.guardian`).
        hub_pubkey (str):
        admin_guardian_text (None | str | Unset): The admins' own words on how they decide as a guardian
            (`recovery_admin_text`); null when unset. Capability `recovery.admin.guardiantext`.
    """

    policy: None | RecoveryPolicy
    totp: list[RecoveryTotpStatus]
    passkeys: list[RecoveryPasskeyHere]
    friends: list[RecoveryFriendRow]
    offers_admin_guardian: bool
    hub_pubkey: str
    admin_guardian_text: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.recovery_policy import RecoveryPolicy

        policy: dict[str, Any] | None
        if isinstance(self.policy, RecoveryPolicy):
            policy = self.policy.to_dict()
        else:
            policy = self.policy

        totp = []
        for totp_item_data in self.totp:
            totp_item = totp_item_data.to_dict()
            totp.append(totp_item)

        passkeys = []
        for passkeys_item_data in self.passkeys:
            passkeys_item = passkeys_item_data.to_dict()
            passkeys.append(passkeys_item)

        friends = []
        for friends_item_data in self.friends:
            friends_item = friends_item_data.to_dict()
            friends.append(friends_item)

        offers_admin_guardian = self.offers_admin_guardian

        hub_pubkey = self.hub_pubkey

        admin_guardian_text: None | str | Unset
        if isinstance(self.admin_guardian_text, Unset):
            admin_guardian_text = UNSET
        else:
            admin_guardian_text = self.admin_guardian_text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "policy": policy,
                "totp": totp,
                "passkeys": passkeys,
                "friends": friends,
                "offers_admin_guardian": offers_admin_guardian,
                "hub_pubkey": hub_pubkey,
            }
        )
        if admin_guardian_text is not UNSET:
            field_dict["admin_guardian_text"] = admin_guardian_text

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recovery_friend_row import RecoveryFriendRow
        from ..models.recovery_passkey_here import RecoveryPasskeyHere
        from ..models.recovery_policy import RecoveryPolicy
        from ..models.recovery_totp_status import RecoveryTotpStatus

        d = dict(src_dict)

        def _parse_policy(data: object) -> None | RecoveryPolicy:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                policy_type_1 = RecoveryPolicy.from_dict(data)

                return policy_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecoveryPolicy, data)

        policy = _parse_policy(d.pop("policy"))

        totp = []
        _totp = d.pop("totp")
        for totp_item_data in _totp:
            totp_item = RecoveryTotpStatus.from_dict(totp_item_data)

            totp.append(totp_item)

        passkeys = []
        _passkeys = d.pop("passkeys")
        for passkeys_item_data in _passkeys:
            passkeys_item = RecoveryPasskeyHere.from_dict(passkeys_item_data)

            passkeys.append(passkeys_item)

        friends = []
        _friends = d.pop("friends")
        for friends_item_data in _friends:
            friends_item = RecoveryFriendRow.from_dict(friends_item_data)

            friends.append(friends_item)

        offers_admin_guardian = d.pop("offers_admin_guardian")

        hub_pubkey = d.pop("hub_pubkey")

        def _parse_admin_guardian_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        admin_guardian_text = _parse_admin_guardian_text(
            d.pop("admin_guardian_text", UNSET)
        )

        recovery_guardians = cls(
            policy=policy,
            totp=totp,
            passkeys=passkeys,
            friends=friends,
            offers_admin_guardian=offers_admin_guardian,
            hub_pubkey=hub_pubkey,
            admin_guardian_text=admin_guardian_text,
        )

        recovery_guardians.additional_properties = d
        return recovery_guardians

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
