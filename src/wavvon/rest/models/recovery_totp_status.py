from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.recovery_totp_status_state import RecoveryTotpStatusState
from ..types import UNSET, Unset

T = TypeVar("T", bound="RecoveryTotpStatus")


@_attrs_define
class RecoveryTotpStatus:
    """
    Attributes:
        factor_id (str | Unset):
        state (RecoveryTotpStatusState | Unset):
        shared_with_every_home_hub (bool | Unset):
        holders (list[str] | Unset):
        every_home_hub_holds_secret (bool | Unset):
    """

    factor_id: str | Unset = UNSET
    state: RecoveryTotpStatusState | Unset = UNSET
    shared_with_every_home_hub: bool | Unset = UNSET
    holders: list[str] | Unset = UNSET
    every_home_hub_holds_secret: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        factor_id = self.factor_id

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        shared_with_every_home_hub = self.shared_with_every_home_hub

        holders: list[str] | Unset = UNSET
        if not isinstance(self.holders, Unset):
            holders = self.holders

        every_home_hub_holds_secret = self.every_home_hub_holds_secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if factor_id is not UNSET:
            field_dict["factor_id"] = factor_id
        if state is not UNSET:
            field_dict["state"] = state
        if shared_with_every_home_hub is not UNSET:
            field_dict["shared_with_every_home_hub"] = shared_with_every_home_hub
        if holders is not UNSET:
            field_dict["holders"] = holders
        if every_home_hub_holds_secret is not UNSET:
            field_dict["every_home_hub_holds_secret"] = every_home_hub_holds_secret

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        factor_id = d.pop("factor_id", UNSET)

        _state = d.pop("state", UNSET)
        state: RecoveryTotpStatusState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = RecoveryTotpStatusState(_state)

        shared_with_every_home_hub = d.pop("shared_with_every_home_hub", UNSET)

        holders = cast(list[str], d.pop("holders", UNSET))

        every_home_hub_holds_secret = d.pop("every_home_hub_holds_secret", UNSET)

        recovery_totp_status = cls(
            factor_id=factor_id,
            state=state,
            shared_with_every_home_hub=shared_with_every_home_hub,
            holders=holders,
            every_home_hub_holds_secret=every_home_hub_holds_secret,
        )

        recovery_totp_status.additional_properties = d
        return recovery_totp_status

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
