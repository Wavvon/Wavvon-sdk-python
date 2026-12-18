from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.minted_voice_grant_grant import MintedVoiceGrantGrant


T = TypeVar("T", bound="MintedVoiceGrant")


@_attrs_define
class MintedVoiceGrant:
    """
    Attributes:
        grant (MintedVoiceGrantGrant): Present verbatim as auth/verify's alliance_voice_grant
        owner_hub_url (str):
        owner_hub_pubkey (str):
        channel_name (str):
    """

    grant: MintedVoiceGrantGrant
    owner_hub_url: str
    owner_hub_pubkey: str
    channel_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grant = self.grant.to_dict()

        owner_hub_url = self.owner_hub_url

        owner_hub_pubkey = self.owner_hub_pubkey

        channel_name = self.channel_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "grant": grant,
                "owner_hub_url": owner_hub_url,
                "owner_hub_pubkey": owner_hub_pubkey,
                "channel_name": channel_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.minted_voice_grant_grant import MintedVoiceGrantGrant

        d = dict(src_dict)
        grant = MintedVoiceGrantGrant.from_dict(d.pop("grant"))

        owner_hub_url = d.pop("owner_hub_url")

        owner_hub_pubkey = d.pop("owner_hub_pubkey")

        channel_name = d.pop("channel_name")

        minted_voice_grant = cls(
            grant=grant,
            owner_hub_url=owner_hub_url,
            owner_hub_pubkey=owner_hub_pubkey,
            channel_name=channel_name,
        )

        minted_voice_grant.additional_properties = d
        return minted_voice_grant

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
