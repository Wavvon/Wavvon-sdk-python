from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeviceIdlePolicy")


@_attrs_define
class DeviceIdlePolicy:
    """How long one device may go unused before its home hubs detach it. `max_idle_days` 0 is never; the highest `sequence`
    wins. Signed by the controller only.

        Attributes:
            identity_id (str):
            control_seq (int):
            device_id (str):
            max_idle_days (int):
            sequence (int):
            issued_at (int):
            signature (str):
            signer_pubkey (str | Unset):
    """

    identity_id: str
    control_seq: int
    device_id: str
    max_idle_days: int
    sequence: int
    issued_at: int
    signature: str
    signer_pubkey: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        control_seq = self.control_seq

        device_id = self.device_id

        max_idle_days = self.max_idle_days

        sequence = self.sequence

        issued_at = self.issued_at

        signature = self.signature

        signer_pubkey = self.signer_pubkey

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "control_seq": control_seq,
                "device_id": device_id,
                "max_idle_days": max_idle_days,
                "sequence": sequence,
                "issued_at": issued_at,
                "signature": signature,
            }
        )
        if signer_pubkey is not UNSET:
            field_dict["signer_pubkey"] = signer_pubkey

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        control_seq = d.pop("control_seq")

        device_id = d.pop("device_id")

        max_idle_days = d.pop("max_idle_days")

        sequence = d.pop("sequence")

        issued_at = d.pop("issued_at")

        signature = d.pop("signature")

        signer_pubkey = d.pop("signer_pubkey", UNSET)

        device_idle_policy = cls(
            identity_id=identity_id,
            control_seq=control_seq,
            device_id=device_id,
            max_idle_days=max_idle_days,
            sequence=sequence,
            issued_at=issued_at,
            signature=signature,
            signer_pubkey=signer_pubkey,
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
