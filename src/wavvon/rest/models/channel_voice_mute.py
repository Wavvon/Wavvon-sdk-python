from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ChannelVoiceMute")


@_attrs_define
class ChannelVoiceMute:
    """
    Attributes:
        channel_id (str):
        pubkey (str):
        muted_by (str):
        muted_at (int):
    """

    channel_id: str
    pubkey: str
    muted_by: str
    muted_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        pubkey = self.pubkey

        muted_by = self.muted_by

        muted_at = self.muted_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_id": channel_id,
                "pubkey": pubkey,
                "muted_by": muted_by,
                "muted_at": muted_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        channel_id = d.pop("channel_id")

        pubkey = d.pop("pubkey")

        muted_by = d.pop("muted_by")

        muted_at = d.pop("muted_at")

        channel_voice_mute = cls(
            channel_id=channel_id,
            pubkey=pubkey,
            muted_by=muted_by,
            muted_at=muted_at,
        )

        channel_voice_mute.additional_properties = d
        return channel_voice_mute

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
