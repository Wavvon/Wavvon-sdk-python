from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DmSlot")


@_attrs_define
class DmSlot:
    """One wrap of the message key for one device.

    Attributes:
        device_id (str):
        dh_pubkey_hex (str): The ratchet public key of the pair session the slot was sealed in.
        message_index (int):
        prev_count (int):
        key_ct_hex (str): 48 bytes, lowercase hex.
    """

    device_id: str
    dh_pubkey_hex: str
    message_index: int
    prev_count: int
    key_ct_hex: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        device_id = self.device_id

        dh_pubkey_hex = self.dh_pubkey_hex

        message_index = self.message_index

        prev_count = self.prev_count

        key_ct_hex = self.key_ct_hex

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "device_id": device_id,
                "dh_pubkey_hex": dh_pubkey_hex,
                "message_index": message_index,
                "prev_count": prev_count,
                "key_ct_hex": key_ct_hex,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        device_id = d.pop("device_id")

        dh_pubkey_hex = d.pop("dh_pubkey_hex")

        message_index = d.pop("message_index")

        prev_count = d.pop("prev_count")

        key_ct_hex = d.pop("key_ct_hex")

        dm_slot = cls(
            device_id=device_id,
            dh_pubkey_hex=dh_pubkey_hex,
            message_index=message_index,
            prev_count=prev_count,
            key_ct_hex=key_ct_hex,
        )

        dm_slot.additional_properties = d
        return dm_slot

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
