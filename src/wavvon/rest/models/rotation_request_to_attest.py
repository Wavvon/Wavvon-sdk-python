from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RotationRequestToAttest")


@_attrs_define
class RotationRequestToAttest:
    """
    Attributes:
        id (str):
        old_pubkey (str):
        new_pubkey (str):
        reason (None | str):
        created_at (int):
        attestation_count (int):
        threshold (int):
    """

    id: str
    old_pubkey: str
    new_pubkey: str
    reason: None | str
    created_at: int
    attestation_count: int
    threshold: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        old_pubkey = self.old_pubkey

        new_pubkey = self.new_pubkey

        reason: None | str
        reason = self.reason

        created_at = self.created_at

        attestation_count = self.attestation_count

        threshold = self.threshold

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "old_pubkey": old_pubkey,
                "new_pubkey": new_pubkey,
                "reason": reason,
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

        old_pubkey = d.pop("old_pubkey")

        new_pubkey = d.pop("new_pubkey")

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        created_at = d.pop("created_at")

        attestation_count = d.pop("attestation_count")

        threshold = d.pop("threshold")

        rotation_request_to_attest = cls(
            id=id,
            old_pubkey=old_pubkey,
            new_pubkey=new_pubkey,
            reason=reason,
            created_at=created_at,
            attestation_count=attestation_count,
            threshold=threshold,
        )

        rotation_request_to_attest.additional_properties = d
        return rotation_request_to_attest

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
