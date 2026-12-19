from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.subkey_cert import SubkeyCert


T = TypeVar("T", bound="SignedPrefsBlob")


@_attrs_define
class SignedPrefsBlob:
    """Signed by a linked device's subkey, which presents its cert (wire-format.md).

    Attributes:
        identity_id (str):
        blob_version (int):
        ciphertext_hex (str):
        signer_pubkey (str):
        signer_cert (SubkeyCert): Signed by the controller key of the identity's control chain (wire-format.md). Live
            when signed in the head's era or carried by the head.
        signature (str):
    """

    identity_id: str
    blob_version: int
    ciphertext_hex: str
    signer_pubkey: str
    signer_cert: SubkeyCert
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        blob_version = self.blob_version

        ciphertext_hex = self.ciphertext_hex

        signer_pubkey = self.signer_pubkey

        signer_cert = self.signer_cert.to_dict()

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "blob_version": blob_version,
                "ciphertext_hex": ciphertext_hex,
                "signer_pubkey": signer_pubkey,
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

        blob_version = d.pop("blob_version")

        ciphertext_hex = d.pop("ciphertext_hex")

        signer_pubkey = d.pop("signer_pubkey")

        signer_cert = SubkeyCert.from_dict(d.pop("signer_cert"))

        signature = d.pop("signature")

        signed_prefs_blob = cls(
            identity_id=identity_id,
            blob_version=blob_version,
            ciphertext_hex=ciphertext_hex,
            signer_pubkey=signer_pubkey,
            signer_cert=signer_cert,
            signature=signature,
        )

        signed_prefs_blob.additional_properties = d
        return signed_prefs_blob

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
