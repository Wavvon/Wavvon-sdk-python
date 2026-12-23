from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AllianceSharedChannel")


@_attrs_define
class AllianceSharedChannel:
    """
    Attributes:
        channel_id (str):
        channel_name (str):
        hub_public_key (str): The hub that owns the channel.
        hub_name (str):
        channel_type (str): `text`, `voice`, `forum`, `banner` or `spawner`.
        parent_id (None | str):
        is_category (bool):
        unreachable (bool | Unset): True when the owning hub did not answer: the entry is the last list it gave, and the
            channel cannot be used until it answers again (a relayed call for it answers 502 `alliance_owner_unreachable`).
            Absent means false; hubs before 0.13 never send it (Wavvon-server#729).
    """

    channel_id: str
    channel_name: str
    hub_public_key: str
    hub_name: str
    channel_type: str
    parent_id: None | str
    is_category: bool
    unreachable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        channel_name = self.channel_name

        hub_public_key = self.hub_public_key

        hub_name = self.hub_name

        channel_type = self.channel_type

        parent_id: None | str
        parent_id = self.parent_id

        is_category = self.is_category

        unreachable = self.unreachable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_id": channel_id,
                "channel_name": channel_name,
                "hub_public_key": hub_public_key,
                "hub_name": hub_name,
                "channel_type": channel_type,
                "parent_id": parent_id,
                "is_category": is_category,
            }
        )
        if unreachable is not UNSET:
            field_dict["unreachable"] = unreachable

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        channel_id = d.pop("channel_id")

        channel_name = d.pop("channel_name")

        hub_public_key = d.pop("hub_public_key")

        hub_name = d.pop("hub_name")

        channel_type = d.pop("channel_type")

        def _parse_parent_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent_id = _parse_parent_id(d.pop("parent_id"))

        is_category = d.pop("is_category")

        unreachable = d.pop("unreachable", UNSET)

        alliance_shared_channel = cls(
            channel_id=channel_id,
            channel_name=channel_name,
            hub_public_key=hub_public_key,
            hub_name=hub_name,
            channel_type=channel_type,
            parent_id=parent_id,
            is_category=is_category,
            unreachable=unreachable,
        )

        alliance_shared_channel.additional_properties = d
        return alliance_shared_channel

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
