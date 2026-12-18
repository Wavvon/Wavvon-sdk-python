from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.moderation_history_entry_policy import ModerationHistoryEntryPolicy
from ..types import UNSET, Unset

T = TypeVar("T", bound="ModerationHistoryEntry")


@_attrs_define
class ModerationHistoryEntry:
    """
    Attributes:
        source_hub_pubkey (str):
        policy (ModerationHistoryEntryPolicy):
        added_at (int):
        reason (str | Unset):
    """

    source_hub_pubkey: str
    policy: ModerationHistoryEntryPolicy
    added_at: int
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source_hub_pubkey = self.source_hub_pubkey

        policy = self.policy.value

        added_at = self.added_at

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source_hub_pubkey": source_hub_pubkey,
                "policy": policy,
                "added_at": added_at,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        source_hub_pubkey = d.pop("source_hub_pubkey")

        policy = ModerationHistoryEntryPolicy(d.pop("policy"))

        added_at = d.pop("added_at")

        reason = d.pop("reason", UNSET)

        moderation_history_entry = cls(
            source_hub_pubkey=source_hub_pubkey,
            policy=policy,
            added_at=added_at,
            reason=reason,
        )

        moderation_history_entry.additional_properties = d
        return moderation_history_entry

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
