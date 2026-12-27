from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.subkey_cert import SubkeyCert


T = TypeVar("T", bound="PairingStatus")


@_attrs_define
class PairingStatus:
    """`claimed` carries `subkey_pubkey` and `device_label`; `complete` carries `cert`, `wrapped_blob_key_hex` and, when
    the enrolling device sent its history, `wrapped_history_key_hex` and `history_sha256`.

        Attributes:
            state (str): Known values: `pending`, `claimed`, `complete`, `refused`, `expired`. A newer hub may add a value:
                read an unknown one as not complete.
            subkey_pubkey (str | Unset):
            device_label (str | Unset):
            cert (SubkeyCert | Unset): Signed by the controller key of the identity's control chain (wire-format.md). Live
                when signed in the head's era or carried by the head.
            wrapped_blob_key_hex (str | Unset):
            wrapped_history_key_hex (None | str | Unset): The key of the history bundle, ECIES-wrapped to the new subkey.
            history_sha256 (None | str | Unset): Lowercase hex SHA-256 of the uploaded bundle ciphertext.
    """

    state: str
    subkey_pubkey: str | Unset = UNSET
    device_label: str | Unset = UNSET
    cert: SubkeyCert | Unset = UNSET
    wrapped_blob_key_hex: str | Unset = UNSET
    wrapped_history_key_hex: None | str | Unset = UNSET
    history_sha256: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state = self.state

        subkey_pubkey = self.subkey_pubkey

        device_label = self.device_label

        cert: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cert, Unset):
            cert = self.cert.to_dict()

        wrapped_blob_key_hex = self.wrapped_blob_key_hex

        wrapped_history_key_hex: None | str | Unset
        if isinstance(self.wrapped_history_key_hex, Unset):
            wrapped_history_key_hex = UNSET
        else:
            wrapped_history_key_hex = self.wrapped_history_key_hex

        history_sha256: None | str | Unset
        if isinstance(self.history_sha256, Unset):
            history_sha256 = UNSET
        else:
            history_sha256 = self.history_sha256

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
            }
        )
        if subkey_pubkey is not UNSET:
            field_dict["subkey_pubkey"] = subkey_pubkey
        if device_label is not UNSET:
            field_dict["device_label"] = device_label
        if cert is not UNSET:
            field_dict["cert"] = cert
        if wrapped_blob_key_hex is not UNSET:
            field_dict["wrapped_blob_key_hex"] = wrapped_blob_key_hex
        if wrapped_history_key_hex is not UNSET:
            field_dict["wrapped_history_key_hex"] = wrapped_history_key_hex
        if history_sha256 is not UNSET:
            field_dict["history_sha256"] = history_sha256

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.subkey_cert import SubkeyCert

        d = dict(src_dict)
        state = d.pop("state")

        subkey_pubkey = d.pop("subkey_pubkey", UNSET)

        device_label = d.pop("device_label", UNSET)

        _cert = d.pop("cert", UNSET)
        cert: SubkeyCert | Unset
        if isinstance(_cert, Unset):
            cert = UNSET
        else:
            cert = SubkeyCert.from_dict(_cert)

        wrapped_blob_key_hex = d.pop("wrapped_blob_key_hex", UNSET)

        def _parse_wrapped_history_key_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        wrapped_history_key_hex = _parse_wrapped_history_key_hex(
            d.pop("wrapped_history_key_hex", UNSET)
        )

        def _parse_history_sha256(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        history_sha256 = _parse_history_sha256(d.pop("history_sha256", UNSET))

        pairing_status = cls(
            state=state,
            subkey_pubkey=subkey_pubkey,
            device_label=device_label,
            cert=cert,
            wrapped_blob_key_hex=wrapped_blob_key_hex,
            wrapped_history_key_hex=wrapped_history_key_hex,
            history_sha256=history_sha256,
        )

        pairing_status.additional_properties = d
        return pairing_status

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
