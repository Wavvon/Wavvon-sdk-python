from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreateIdentityRevocationBody")


@_attrs_define
class CreateIdentityRevocationBody:
    """
    Attributes:
        identity_id (str):
        control_seq (int):
        subkey_pubkey (str): The revoked device key: 64 lowercase hex. Any other shape is refused (400). A key no cert
            here names is accepted: a device unlinked everywhere must be refused by every home hub, including those that
            never saw its cert.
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

        create_identity_revocation_body = cls(
            identity_id=identity_id,
            control_seq=control_seq,
            subkey_pubkey=subkey_pubkey,
            revoked_at=revoked_at,
            signature=signature,
        )

        create_identity_revocation_body.additional_properties = d
        return create_identity_revocation_body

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
