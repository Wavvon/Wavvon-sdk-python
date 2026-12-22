from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RevocationEntry")


@_attrs_define
class RevocationEntry:
    """Signed by the controller key (wire-format.md).

    Attributes:
        identity_id (str):
        control_seq (int):
        subkey_pubkey (str): The revoked device key, 64 lowercase hex.
        revoked_at (int):
        signature (str):
    """

    identity_id: str
    control_seq: int
    subkey_pubkey: str
    revoked_at: int
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        control_seq = self.control_seq

        subkey_pubkey = self.subkey_pubkey

        revoked_at = self.revoked_at

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "control_seq": control_seq,
                "subkey_pubkey": subkey_pubkey,
                "revoked_at": revoked_at,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        control_seq = d.pop("control_seq")

        subkey_pubkey = d.pop("subkey_pubkey")

        revoked_at = d.pop("revoked_at")

        signature = d.pop("signature")

        revocation_entry = cls(
            identity_id=identity_id,
            control_seq=control_seq,
            subkey_pubkey=subkey_pubkey,
            revoked_at=revoked_at,
            signature=signature,
        )

        revocation_entry.additional_properties = d
        return revocation_entry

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
