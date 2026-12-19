from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.subkey_cert import SubkeyCert


T = TypeVar("T", bound="DeviceKeyRecord")


@_attrs_define
class DeviceKeyRecord:
    """A device's own DM and voice key, signed by the device's subkey and chained to the master by `signer_cert` (wire-
    format.md, DeviceKeyRecord). A client verifies it; a hub only stores it.

        Attributes:
            identity_id (str):
            device_id (str): 16 random bytes as 32 lowercase hex characters.
            signer_pubkey (str):
            dh_pubkey_hex (str): The device's X25519 public key. It never changes for a device_id.
            label (str):
            issued_at (int):
            signer_cert (SubkeyCert): Signed by the controller key of the identity's control chain (wire-format.md). Live
                when signed in the head's era or carried by the head.
            signature (str):
    """

    identity_id: str
    device_id: str
    signer_pubkey: str
    dh_pubkey_hex: str
    label: str
    issued_at: int
    signer_cert: SubkeyCert
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        device_id = self.device_id

        signer_pubkey = self.signer_pubkey

        dh_pubkey_hex = self.dh_pubkey_hex

        label = self.label

        issued_at = self.issued_at

        signer_cert = self.signer_cert.to_dict()

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "device_id": device_id,
                "signer_pubkey": signer_pubkey,
                "dh_pubkey_hex": dh_pubkey_hex,
                "label": label,
                "issued_at": issued_at,
                "signer_cert": signer_cert,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subkey_cert import SubkeyCert

        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        device_id = d.pop("device_id")

        signer_pubkey = d.pop("signer_pubkey")

        dh_pubkey_hex = d.pop("dh_pubkey_hex")

        label = d.pop("label")

        issued_at = d.pop("issued_at")

        signer_cert = SubkeyCert.from_dict(d.pop("signer_cert"))

        signature = d.pop("signature")

        device_key_record = cls(
            identity_id=identity_id,
            device_id=device_id,
            signer_pubkey=signer_pubkey,
            dh_pubkey_hex=dh_pubkey_hex,
            label=label,
            issued_at=issued_at,
            signer_cert=signer_cert,
            signature=signature,
        )

        device_key_record.additional_properties = d
        return device_key_record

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
