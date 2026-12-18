from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rotation_request_bundle_status import RotationRequestBundleStatus

T = TypeVar("T", bound="RotationRequestBundle")


@_attrs_define
class RotationRequestBundle:
    """
    Attributes:
        id (str):
        hub_pubkey (str):
        old_pubkey (str):
        new_pubkey (str):
        nonce (str):
        status (RotationRequestBundleStatus):
        attestation_count (int):
        threshold (int):
    """

    id: str
    hub_pubkey: str
    old_pubkey: str
    new_pubkey: str
    nonce: str
    status: RotationRequestBundleStatus
    attestation_count: int
    threshold: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        hub_pubkey = self.hub_pubkey

        old_pubkey = self.old_pubkey

        new_pubkey = self.new_pubkey

        nonce = self.nonce

        status = self.status.value

        attestation_count = self.attestation_count

        threshold = self.threshold

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "hub_pubkey": hub_pubkey,
                "old_pubkey": old_pubkey,
                "new_pubkey": new_pubkey,
                "nonce": nonce,
                "status": status,
                "attestation_count": attestation_count,
                "threshold": threshold,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        hub_pubkey = d.pop("hub_pubkey")

        old_pubkey = d.pop("old_pubkey")

        new_pubkey = d.pop("new_pubkey")

        nonce = d.pop("nonce")

        status = RotationRequestBundleStatus(d.pop("status"))

        attestation_count = d.pop("attestation_count")

        threshold = d.pop("threshold")

        rotation_request_bundle = cls(
            id=id,
            hub_pubkey=hub_pubkey,
            old_pubkey=old_pubkey,
            new_pubkey=new_pubkey,
            nonce=nonce,
            status=status,
            attestation_count=attestation_count,
            threshold=threshold,
        )

        rotation_request_bundle.additional_properties = d
        return rotation_request_bundle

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
