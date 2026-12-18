from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="HubListing")


@_attrs_define
class HubListing:
    """
    Attributes:
        name (str):
        description (None | str):
        public_key (str):
        hub_url (str):
        tags (list[str]):
        member_count_approx (int): Rounded down to the nearest 10
        listed (bool):
    """

    name: str
    description: None | str
    public_key: str
    hub_url: str
    tags: list[str]
    member_count_approx: int
    listed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str
        description = self.description

        public_key = self.public_key

        hub_url = self.hub_url

        tags = self.tags

        member_count_approx = self.member_count_approx

        listed = self.listed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "description": description,
                "public_key": public_key,
                "hub_url": hub_url,
                "tags": tags,
                "member_count_approx": member_count_approx,
                "listed": listed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        public_key = d.pop("public_key")

        hub_url = d.pop("hub_url")

        tags = cast(list[str], d.pop("tags"))

        member_count_approx = d.pop("member_count_approx")

        listed = d.pop("listed")

        hub_listing = cls(
            name=name,
            description=description,
            public_key=public_key,
            hub_url=hub_url,
            tags=tags,
            member_count_approx=member_count_approx,
            listed=listed,
        )

        hub_listing.additional_properties = d
        return hub_listing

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
