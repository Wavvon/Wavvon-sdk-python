from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.public_hub_entry import PublicHubEntry


T = TypeVar("T", bound="PublicHubProfile")


@_attrs_define
class PublicHubProfile:
    """Signed by its owner (wire-format.md).

    Attributes:
        pubkey (str):
        display_name (str):
        avatar (None | str):
        public_hubs (list[PublicHubEntry]):
        issued_at (int):
        signature (str):
    """

    pubkey: str
    display_name: str
    avatar: None | str
    public_hubs: list[PublicHubEntry]
    issued_at: int
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pubkey = self.pubkey

        display_name = self.display_name

        avatar: None | str
        avatar = self.avatar

        public_hubs = []
        for public_hubs_item_data in self.public_hubs:
            public_hubs_item = public_hubs_item_data.to_dict()
            public_hubs.append(public_hubs_item)

        issued_at = self.issued_at

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pubkey": pubkey,
                "display_name": display_name,
                "avatar": avatar,
                "public_hubs": public_hubs,
                "issued_at": issued_at,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.public_hub_entry import PublicHubEntry

        d = dict(src_dict)
        pubkey = d.pop("pubkey")

        display_name = d.pop("display_name")

        def _parse_avatar(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        avatar = _parse_avatar(d.pop("avatar"))

        public_hubs = []
        _public_hubs = d.pop("public_hubs")
        for public_hubs_item_data in _public_hubs:
            public_hubs_item = PublicHubEntry.from_dict(public_hubs_item_data)

            public_hubs.append(public_hubs_item)

        issued_at = d.pop("issued_at")

        signature = d.pop("signature")

        public_hub_profile = cls(
            pubkey=pubkey,
            display_name=display_name,
            avatar=avatar,
            public_hubs=public_hubs,
            issued_at=issued_at,
            signature=signature,
        )

        public_hub_profile.additional_properties = d
        return public_hub_profile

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
