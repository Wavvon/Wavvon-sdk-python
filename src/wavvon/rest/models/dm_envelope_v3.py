from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.dm_envelope_v3v import DmEnvelopeV3V
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dm_slot import DmSlot
    from ..models.subkey_cert import SubkeyCert


T = TypeVar("T", bound="DmEnvelopeV3")


@_attrs_define
class DmEnvelopeV3:
    """One body sealed once, its key wrapped per device. `message_id` is a fresh UUID chosen by the sender and becomes the
    message id. The hub stores it verbatim and checks only its shape, the signature and the device set.

        Attributes:
            v (DmEnvelopeV3V):
            conv_id (str):
            message_id (UUID):
            sender_pubkey (str):
            sender_device_id (str):
            body_nonce_hex (str):
            body_ct_hex (str):
            slots (list[DmSlot]):
            signature_hex (str):
            signer_cert (SubkeyCert | Unset): Signed by the controller key of the identity's control chain (wire-format.md).
                Live when signed in the head's era or carried by the head.
    """

    v: DmEnvelopeV3V
    conv_id: str
    message_id: UUID
    sender_pubkey: str
    sender_device_id: str
    body_nonce_hex: str
    body_ct_hex: str
    slots: list[DmSlot]
    signature_hex: str
    signer_cert: SubkeyCert | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        v = self.v.value

        conv_id = self.conv_id

        message_id = str(self.message_id)

        sender_pubkey = self.sender_pubkey

        sender_device_id = self.sender_device_id

        body_nonce_hex = self.body_nonce_hex

        body_ct_hex = self.body_ct_hex

        slots = []
        for slots_item_data in self.slots:
            slots_item = slots_item_data.to_dict()
            slots.append(slots_item)

        signature_hex = self.signature_hex

        signer_cert: dict[str, Any] | Unset = UNSET
        if not isinstance(self.signer_cert, Unset):
            signer_cert = self.signer_cert.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "v": v,
                "conv_id": conv_id,
                "message_id": message_id,
                "sender_pubkey": sender_pubkey,
                "sender_device_id": sender_device_id,
                "body_nonce_hex": body_nonce_hex,
                "body_ct_hex": body_ct_hex,
                "slots": slots,
                "signature_hex": signature_hex,
            }
        )
        if signer_cert is not UNSET:
            field_dict["signer_cert"] = signer_cert

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dm_slot import DmSlot
        from ..models.subkey_cert import SubkeyCert

        d = dict(src_dict)
        v = DmEnvelopeV3V(d.pop("v"))

        conv_id = d.pop("conv_id")

        message_id = UUID(d.pop("message_id"))

        sender_pubkey = d.pop("sender_pubkey")

        sender_device_id = d.pop("sender_device_id")

        body_nonce_hex = d.pop("body_nonce_hex")

        body_ct_hex = d.pop("body_ct_hex")

        slots = []
        _slots = d.pop("slots")
        for slots_item_data in _slots:
            slots_item = DmSlot.from_dict(slots_item_data)

            slots.append(slots_item)

        signature_hex = d.pop("signature_hex")

        _signer_cert = d.pop("signer_cert", UNSET)
        signer_cert: SubkeyCert | Unset
        if isinstance(_signer_cert, Unset):
            signer_cert = UNSET
        else:
            signer_cert = SubkeyCert.from_dict(_signer_cert)

        dm_envelope_v3 = cls(
            v=v,
            conv_id=conv_id,
            message_id=message_id,
            sender_pubkey=sender_pubkey,
            sender_device_id=sender_device_id,
            body_nonce_hex=body_nonce_hex,
            body_ct_hex=body_ct_hex,
            slots=slots,
            signature_hex=signature_hex,
            signer_cert=signer_cert,
        )

        dm_envelope_v3.additional_properties = d
        return dm_envelope_v3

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
