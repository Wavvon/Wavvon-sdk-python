from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recovery_guardians_friends_item import RecoveryGuardiansFriendsItem
    from ..models.recovery_guardians_passkeys_item import RecoveryGuardiansPasskeysItem
    from ..models.recovery_guardians_policy_type_0 import RecoveryGuardiansPolicyType0
    from ..models.recovery_totp_status import RecoveryTotpStatus


T = TypeVar("T", bound="RecoveryGuardians")


@_attrs_define
class RecoveryGuardians:
    """
    Attributes:
        policy (None | RecoveryGuardiansPolicyType0 | Unset):
        totp (list[RecoveryTotpStatus] | Unset):
        passkeys (list[RecoveryGuardiansPasskeysItem] | Unset):
        friends (list[RecoveryGuardiansFriendsItem] | Unset):
        offers_admin_guardian (bool | Unset):
        hub_pubkey (str | Unset):
    """

    policy: None | RecoveryGuardiansPolicyType0 | Unset = UNSET
    totp: list[RecoveryTotpStatus] | Unset = UNSET
    passkeys: list[RecoveryGuardiansPasskeysItem] | Unset = UNSET
    friends: list[RecoveryGuardiansFriendsItem] | Unset = UNSET
    offers_admin_guardian: bool | Unset = UNSET
    hub_pubkey: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.recovery_guardians_policy_type_0 import (
            RecoveryGuardiansPolicyType0,
        )

        policy: dict[str, Any] | None | Unset
        if isinstance(self.policy, Unset):
            policy = UNSET
        elif isinstance(self.policy, RecoveryGuardiansPolicyType0):
            policy = self.policy.to_dict()
        else:
            policy = self.policy

        totp: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.totp, Unset):
            totp = []
            for totp_item_data in self.totp:
                totp_item = totp_item_data.to_dict()
                totp.append(totp_item)

        passkeys: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.passkeys, Unset):
            passkeys = []
            for passkeys_item_data in self.passkeys:
                passkeys_item = passkeys_item_data.to_dict()
                passkeys.append(passkeys_item)

        friends: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.friends, Unset):
            friends = []
            for friends_item_data in self.friends:
                friends_item = friends_item_data.to_dict()
                friends.append(friends_item)

        offers_admin_guardian = self.offers_admin_guardian

        hub_pubkey = self.hub_pubkey

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy is not UNSET:
            field_dict["policy"] = policy
        if totp is not UNSET:
            field_dict["totp"] = totp
        if passkeys is not UNSET:
            field_dict["passkeys"] = passkeys
        if friends is not UNSET:
            field_dict["friends"] = friends
        if offers_admin_guardian is not UNSET:
            field_dict["offers_admin_guardian"] = offers_admin_guardian
        if hub_pubkey is not UNSET:
            field_dict["hub_pubkey"] = hub_pubkey

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recovery_guardians_friends_item import (
            RecoveryGuardiansFriendsItem,
        )
        from ..models.recovery_guardians_passkeys_item import (
            RecoveryGuardiansPasskeysItem,
        )
        from ..models.recovery_guardians_policy_type_0 import (
            RecoveryGuardiansPolicyType0,
        )
        from ..models.recovery_totp_status import RecoveryTotpStatus

        d = dict(src_dict)

        def _parse_policy(data: object) -> None | RecoveryGuardiansPolicyType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                policy_type_0 = RecoveryGuardiansPolicyType0.from_dict(data)

                return policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecoveryGuardiansPolicyType0 | Unset, data)

        policy = _parse_policy(d.pop("policy", UNSET))

        _totp = d.pop("totp", UNSET)
        totp: list[RecoveryTotpStatus] | Unset = UNSET
        if _totp is not UNSET:
            totp = []
            for totp_item_data in _totp:
                totp_item = RecoveryTotpStatus.from_dict(totp_item_data)

                totp.append(totp_item)

        _passkeys = d.pop("passkeys", UNSET)
        passkeys: list[RecoveryGuardiansPasskeysItem] | Unset = UNSET
        if _passkeys is not UNSET:
            passkeys = []
            for passkeys_item_data in _passkeys:
                passkeys_item = RecoveryGuardiansPasskeysItem.from_dict(
                    passkeys_item_data
                )

                passkeys.append(passkeys_item)

        _friends = d.pop("friends", UNSET)
        friends: list[RecoveryGuardiansFriendsItem] | Unset = UNSET
        if _friends is not UNSET:
            friends = []
            for friends_item_data in _friends:
                friends_item = RecoveryGuardiansFriendsItem.from_dict(friends_item_data)

                friends.append(friends_item)

        offers_admin_guardian = d.pop("offers_admin_guardian", UNSET)

        hub_pubkey = d.pop("hub_pubkey", UNSET)

        recovery_guardians = cls(
            policy=policy,
            totp=totp,
            passkeys=passkeys,
            friends=friends,
            offers_admin_guardian=offers_admin_guardian,
            hub_pubkey=hub_pubkey,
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
