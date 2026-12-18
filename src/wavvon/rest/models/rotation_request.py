from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rotation_request_status import RotationRequestStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="RotationRequest")


@_attrs_define
class RotationRequest:
    """
    Attributes:
        id (str):
        old_pubkey (str):
        new_pubkey (str):
        status (RotationRequestStatus):
        created_at (int):
        attestation_count (int):
        nonce (str | Unset): What a contact signs to attest.
    """

    id: str
    old_pubkey: str
    new_pubkey: str
    status: RotationRequestStatus
    created_at: int
    attestation_count: int
    nonce: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        old_pubkey = self.old_pubkey

        new_pubkey = self.new_pubkey

        status = self.status.value

        created_at = self.created_at

        attestation_count = self.attestation_count

        nonce = self.nonce

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "old_pubkey": old_pubkey,
                "new_pubkey": new_pubkey,
                "status": status,
                "created_at": created_at,
                "attestation_count": attestation_count,
            }
        )
        if nonce is not UNSET:
            field_dict["nonce"] = nonce

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        old_pubkey = d.pop("old_pubkey")

        new_pubkey = d.pop("new_pubkey")

        status = RotationRequestStatus(d.pop("status"))

        created_at = d.pop("created_at")

        attestation_count = d.pop("attestation_count")

        nonce = d.pop("nonce", UNSET)

        rotation_request = cls(
            id=id,
            old_pubkey=old_pubkey,
            new_pubkey=new_pubkey,
            status=status,
            created_at=created_at,
            attestation_count=attestation_count,
            nonce=nonce,
        )

        rotation_request.additional_properties = d
        return rotation_request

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
