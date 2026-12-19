from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeviceKeyRetirement")


@_attrs_define
class DeviceKeyRetirement:
    """Signed by the controller (valid in the current era only) or by the retiring device's own subkey. Final: the
    device_id is never listed again.

        Attributes:
            identity_id (str):
            control_seq (int):
            device_id (str):
            retired_at (int):
            signer_pubkey (str):
            signature (str):
    """

    identity_id: str
    control_seq: int
    device_id: str
    retired_at: int
    signer_pubkey: str
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        control_seq = self.control_seq

        device_id = self.device_id

        retired_at = self.retired_at

        signer_pubkey = self.signer_pubkey

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "control_seq": control_seq,
                "device_id": device_id,
                "retired_at": retired_at,
                "signer_pubkey": signer_pubkey,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        control_seq = d.pop("control_seq")

        device_id = d.pop("device_id")

        retired_at = d.pop("retired_at")

        signer_pubkey = d.pop("signer_pubkey")

        signature = d.pop("signature")

        device_key_retirement = cls(
            identity_id=identity_id,
            control_seq=control_seq,
            device_id=device_id,
            retired_at=retired_at,
            signer_pubkey=signer_pubkey,
            signature=signature,
        )

        device_key_retirement.additional_properties = d
        return device_key_retirement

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
