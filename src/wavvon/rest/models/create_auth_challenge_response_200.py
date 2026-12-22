from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAuthChallengeResponse200")


@_attrs_define
class CreateAuthChallengeResponse200:
    """
    Attributes:
        challenge (str): 32 random bytes, lowercase hex (64 chars)
        scheme (str | Unset): tagged-v2 from a current hub or farm: the answer must be bound to the server's public key
            (wire-format.md), and no other answer is accepted. tagged-v1 from an older one.
            Known values: `tagged-v2`, `tagged-v1`. A newer hub may add a value: read an unknown one as a scheme this client
            cannot sign (refuse, never send a raw signature).
    """

    challenge: str
    scheme: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        challenge = self.challenge

        scheme = self.scheme

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "challenge": challenge,
            }
        )
        if scheme is not UNSET:
            field_dict["scheme"] = scheme

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        challenge = d.pop("challenge")

        scheme = d.pop("scheme", UNSET)

        create_auth_challenge_response_200 = cls(
            challenge=challenge,
            scheme=scheme,
        )

        create_auth_challenge_response_200.additional_properties = d
        return create_auth_challenge_response_200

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
