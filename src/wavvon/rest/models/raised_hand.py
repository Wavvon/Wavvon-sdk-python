from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RaisedHand")


@_attrs_define
class RaisedHand:
    """
    Attributes:
        id (str):
        channel_id (str):
        pubkey (str):
        requested_at (int):
    """

    id: str
    channel_id: str
    pubkey: str
    requested_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        channel_id = self.channel_id

        pubkey = self.pubkey

        requested_at = self.requested_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel_id": channel_id,
                "pubkey": pubkey,
                "requested_at": requested_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        channel_id = d.pop("channel_id")

        pubkey = d.pop("pubkey")

        requested_at = d.pop("requested_at")

        raised_hand = cls(
            id=id,
            channel_id=channel_id,
            pubkey=pubkey,
            requested_at=requested_at,
        )

        raised_hand.additional_properties = d
        return raised_hand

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
