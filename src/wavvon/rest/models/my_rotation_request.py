from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MyRotationRequest")


@_attrs_define
class MyRotationRequest:
    """
    Attributes:
        id (str):
        new_pubkey (str):
        status (str):
        created_at (int):
        attestation_count (int):
        threshold (int):
    """

    id: str
    new_pubkey: str
    status: str
    created_at: int
    attestation_count: int
    threshold: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        new_pubkey = self.new_pubkey

        status = self.status

        created_at = self.created_at

        attestation_count = self.attestation_count

        threshold = self.threshold

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "new_pubkey": new_pubkey,
                "status": status,
                "created_at": created_at,
                "attestation_count": attestation_count,
                "threshold": threshold,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        new_pubkey = d.pop("new_pubkey")

        status = d.pop("status")

        created_at = d.pop("created_at")

        attestation_count = d.pop("attestation_count")

        threshold = d.pop("threshold")

        my_rotation_request = cls(
            id=id,
            new_pubkey=new_pubkey,
            status=status,
            created_at=created_at,
            attestation_count=attestation_count,
            threshold=threshold,
        )

        my_rotation_request.additional_properties = d
        return my_rotation_request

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
