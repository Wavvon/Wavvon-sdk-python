from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EventMoveAssignment")


@_attrs_define
class EventMoveAssignment:
    """
    Attributes:
        user_pubkey (str):
        target_channel_id (str):
        assigned_by (str):
        created_at (int):
        voice_only (bool): Computed per row, not stored: the member lacks `read_messages` on the target, so a move would
            land them in voice-only presence. The client cannot see another member's permissions, so the hub resolves it.
    """

    user_pubkey: str
    target_channel_id: str
    assigned_by: str
    created_at: int
    voice_only: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_pubkey = self.user_pubkey

        target_channel_id = self.target_channel_id

        assigned_by = self.assigned_by

        created_at = self.created_at

        voice_only = self.voice_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_pubkey": user_pubkey,
                "target_channel_id": target_channel_id,
                "assigned_by": assigned_by,
                "created_at": created_at,
                "voice_only": voice_only,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        user_pubkey = d.pop("user_pubkey")

        target_channel_id = d.pop("target_channel_id")

        assigned_by = d.pop("assigned_by")

        created_at = d.pop("created_at")

        voice_only = d.pop("voice_only")

        event_move_assignment = cls(
            user_pubkey=user_pubkey,
            target_channel_id=target_channel_id,
            assigned_by=assigned_by,
            created_at=created_at,
            voice_only=voice_only,
        )

        event_move_assignment.additional_properties = d
        return event_move_assignment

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
