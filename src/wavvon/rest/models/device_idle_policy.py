from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeviceIdlePolicy")


@_attrs_define
class DeviceIdlePolicy:
    """How long one device may go unused before its home hubs detach it. `max_idle_days` 0 is never; the highest `sequence`
    wins. Signed by the master or by the device's own subkey.

        Attributes:
            master_pubkey (str):
            device_id (str):
            max_idle_days (int):
            sequence (int):
            issued_at (int):
            signer_pubkey (str):
            signature (str):
    """

    master_pubkey: str
    device_id: str
    max_idle_days: int
    sequence: int
    issued_at: int
    signer_pubkey: str
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        master_pubkey = self.master_pubkey

        device_id = self.device_id

        max_idle_days = self.max_idle_days

        sequence = self.sequence

        issued_at = self.issued_at

        signer_pubkey = self.signer_pubkey

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "master_pubkey": master_pubkey,
                "device_id": device_id,
                "max_idle_days": max_idle_days,
                "sequence": sequence,
                "issued_at": issued_at,
                "signer_pubkey": signer_pubkey,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        master_pubkey = d.pop("master_pubkey")

        device_id = d.pop("device_id")

        max_idle_days = d.pop("max_idle_days")

        sequence = d.pop("sequence")

        issued_at = d.pop("issued_at")

        signer_pubkey = d.pop("signer_pubkey")

        signature = d.pop("signature")

        device_idle_policy = cls(
            master_pubkey=master_pubkey,
            device_id=device_id,
            max_idle_days=max_idle_days,
            sequence=sequence,
            issued_at=issued_at,
            signer_pubkey=signer_pubkey,
            signature=signature,
        )

        device_idle_policy.additional_properties = d
        return device_idle_policy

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
