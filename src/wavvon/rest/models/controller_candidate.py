from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ControllerCandidate")


@_attrs_define
class ControllerCandidate:
    """A linked device's offer of a new controller key (transfer). Signed by the candidate key and bound to the chain head
    it was made against.

        Attributes:
            identity_id (str):
            head_hash (str):
            candidate_pubkey (str):
            subkey (str): The offering device's subkey.
            signature (str):
    """

    identity_id: str
    head_hash: str
    candidate_pubkey: str
    subkey: str
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        head_hash = self.head_hash

        candidate_pubkey = self.candidate_pubkey

        subkey = self.subkey

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "head_hash": head_hash,
                "candidate_pubkey": candidate_pubkey,
                "subkey": subkey,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        head_hash = d.pop("head_hash")

        candidate_pubkey = d.pop("candidate_pubkey")

        subkey = d.pop("subkey")

        signature = d.pop("signature")

        controller_candidate = cls(
            identity_id=identity_id,
            head_hash=head_hash,
            candidate_pubkey=candidate_pubkey,
            subkey=subkey,
            signature=signature,
        )

        controller_candidate.additional_properties = d
        return controller_candidate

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
