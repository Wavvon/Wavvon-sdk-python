from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FederatedBan")


@_attrs_define
class FederatedBan:
    """
    Attributes:
        source_hub_pubkey (str):
        target_master_pubkey (str):
        reason (None | str):
        added_at (int):
        synced_at (int):
        policy (str | Unset): The policy of the source that listed it.
    """

    source_hub_pubkey: str
    target_master_pubkey: str
    reason: None | str
    added_at: int
    synced_at: int
    policy: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_hub_pubkey = self.source_hub_pubkey

        target_master_pubkey = self.target_master_pubkey

        reason: None | str
        reason = self.reason

        added_at = self.added_at

        synced_at = self.synced_at

        policy = self.policy

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source_hub_pubkey": source_hub_pubkey,
                "target_master_pubkey": target_master_pubkey,
                "reason": reason,
                "added_at": added_at,
                "synced_at": synced_at,
            }
        )
        if policy is not UNSET:
            field_dict["policy"] = policy

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        source_hub_pubkey = d.pop("source_hub_pubkey")

        target_master_pubkey = d.pop("target_master_pubkey")

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        added_at = d.pop("added_at")

        synced_at = d.pop("synced_at")

        policy = d.pop("policy", UNSET)

        federated_ban = cls(
            source_hub_pubkey=source_hub_pubkey,
            target_master_pubkey=target_master_pubkey,
            reason=reason,
            added_at=added_at,
            synced_at=synced_at,
            policy=policy,
        )

        federated_ban.additional_properties = d
        return federated_ban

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
