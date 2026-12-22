from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RecoveryTotpStatus")


@_attrs_define
class RecoveryTotpStatus:
    """
    Attributes:
        factor_id (str):
        state (str): Known values: `pending`, `active`. A newer hub may add a value: read an unknown one as not active.
        shared_with_every_home_hub (bool):
        holders (list[str]):
        every_home_hub_holds_secret (bool):
    """

    factor_id: str
    state: str
    shared_with_every_home_hub: bool
    holders: list[str]
    every_home_hub_holds_secret: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        factor_id = self.factor_id

        state = self.state

        shared_with_every_home_hub = self.shared_with_every_home_hub

        holders = self.holders

        every_home_hub_holds_secret = self.every_home_hub_holds_secret

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "factor_id": factor_id,
                "state": state,
                "shared_with_every_home_hub": shared_with_every_home_hub,
                "holders": holders,
                "every_home_hub_holds_secret": every_home_hub_holds_secret,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        factor_id = d.pop("factor_id")

        state = d.pop("state")

        shared_with_every_home_hub = d.pop("shared_with_every_home_hub")

        holders = cast(list[str], d.pop("holders"))

        every_home_hub_holds_secret = d.pop("every_home_hub_holds_secret")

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
