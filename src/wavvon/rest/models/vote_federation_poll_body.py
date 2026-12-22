from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="VoteFederationPollBody")


@_attrs_define
class VoteFederationPollBody:
    """
    Attributes:
        voter_pubkey (str): The remote user the calling hub asserts
        option_ids (list[str]):
    """

    voter_pubkey: str
    option_ids: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        voter_pubkey = self.voter_pubkey

        option_ids = self.option_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "voter_pubkey": voter_pubkey,
                "option_ids": option_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        voter_pubkey = d.pop("voter_pubkey")

        option_ids = cast(list[str], d.pop("option_ids"))

        vote_federation_poll_body = cls(
            voter_pubkey=voter_pubkey,
            option_ids=option_ids,
        )

        vote_federation_poll_body.additional_properties = d
        return vote_federation_poll_body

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
