from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAllianceChannelBody")


@_attrs_define
class CreateAllianceChannelBody:
    """
    Attributes:
        channel_id (str):
        include_descendants (bool | Unset): Share the whole subtree beneath this channel, resolved live at read time
            rather than snapshotted. Default: False.
    """

    channel_id: str
    include_descendants: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        channel_id = self.channel_id

        include_descendants = self.include_descendants

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "channel_id": channel_id,
            }
        )
        if include_descendants is not UNSET:
            field_dict["include_descendants"] = include_descendants

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        channel_id = d.pop("channel_id")

        include_descendants = d.pop("include_descendants", UNSET)

        create_alliance_channel_body = cls(
            channel_id=channel_id,
            include_descendants=include_descendants,
        )

        create_alliance_channel_body.additional_properties = d
        return create_alliance_channel_body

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
