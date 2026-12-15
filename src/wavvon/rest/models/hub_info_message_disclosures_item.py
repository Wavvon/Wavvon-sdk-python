from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.hub_info_message_disclosures_item_channels_item import (
        HubInfoMessageDisclosuresItemChannelsItem,
    )


T = TypeVar("T", bound="HubInfoMessageDisclosuresItem")


@_attrs_define
class HubInfoMessageDisclosuresItem:
    """
    Attributes:
        host (str): Host of the webhook URL only; never the path or query, which may carry a token.
        channels (list[HubInfoMessageDisclosuresItemChannelsItem]):
        private_channels (int | Unset): Covered channels `@everyone` cannot view. Counted, never named, because this
            endpoint is unauthenticated. Omitted when zero.
        all_channels (bool | Unset): True when a message subscription is hub-scope, so no channel list narrows it.
    """

    host: str
    channels: list[HubInfoMessageDisclosuresItemChannelsItem]
    private_channels: int | Unset = UNSET
    all_channels: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host = self.host

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)

        private_channels = self.private_channels

        all_channels = self.all_channels

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "host": host,
                "channels": channels,
            }
        )
        if private_channels is not UNSET:
            field_dict["private_channels"] = private_channels
        if all_channels is not UNSET:
            field_dict["all_channels"] = all_channels

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.hub_info_message_disclosures_item_channels_item import (
            HubInfoMessageDisclosuresItemChannelsItem,
        )

        d = dict(src_dict)
        host = d.pop("host")

        channels = []
        _channels = d.pop("channels")
        for channels_item_data in _channels:
            channels_item = HubInfoMessageDisclosuresItemChannelsItem.from_dict(
                channels_item_data
            )

            channels.append(channels_item)

        private_channels = d.pop("private_channels", UNSET)

        all_channels = d.pop("all_channels", UNSET)

        hub_info_message_disclosures_item = cls(
            host=host,
            channels=channels,
            private_channels=private_channels,
            all_channels=all_channels,
        )

        hub_info_message_disclosures_item.additional_properties = d
        return hub_info_message_disclosures_item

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
