from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attachment import Attachment
    from ..models.dm_envelope_v3 import DmEnvelopeV3
    from ..models.subkey_cert import SubkeyCert


T = TypeVar("T", bound="CreateConversationMessageBody")


@_attrs_define
class CreateConversationMessageBody:
    """
    Attributes:
        content (str | Unset):
        attachments (list[Attachment] | Unset):
        encrypted_envelope (DmEnvelopeV3 | Unset): One body sealed once, its key wrapped per device. `message_id` is a
            fresh UUID chosen by the sender and becomes the message id. The hub stores it verbatim and checks only its
            shape, the signature and the device set.
        left_out_devices (list[str] | Unset): With an encrypted_envelope: the device_ids the sender deliberately leaves
            out of the slots, outside the signed envelope. A device the sender blocked (a known device_id whose key changed,
            multi-device-dms.md §7) goes here, and the hub accepts the send without a slot for it. Each id must be a live
            device of a conversation member, as far as this hub knows the lists, must not also have a slot, and may appear
            once. Ignored without an encrypted_envelope.
        plaintext_signature (str | Unset): Hex Ed25519 signature over the federated plaintext DM bytes (wire-format.md,
            v2 on a hub advertising dms.plaintext.v2). A recipient on another hub refuses an unsigned plaintext DM.
        message_id (UUID | Unset): The id the client chose for a plaintext DM, covered by a v2 plaintext_signature and
            required alongside one. The hub adopts it, as it adopts the `message_id` of an encrypted_envelope: the same
            message sent again answers with what is stored, and an id used by someone else or in another conversation is 409
            `id_taken`.
        created_at (int | Unset): With a v2 plaintext_signature: the unix time the client signed, within five minutes of
            the hub's clock. The hub adopts it.
        plaintext_signer_cert (SubkeyCert | Unset): Signed by the controller key of the identity's control chain (wire-
            format.md). Live when signed in the head's era or carried by the head.
    """

    content: str | Unset = UNSET
    attachments: list[Attachment] | Unset = UNSET
    encrypted_envelope: DmEnvelopeV3 | Unset = UNSET
    left_out_devices: list[str] | Unset = UNSET
    plaintext_signature: str | Unset = UNSET
    message_id: UUID | Unset = UNSET
    created_at: int | Unset = UNSET
    plaintext_signer_cert: SubkeyCert | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        encrypted_envelope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encrypted_envelope, Unset):
            encrypted_envelope = self.encrypted_envelope.to_dict()

        left_out_devices: list[str] | Unset = UNSET
        if not isinstance(self.left_out_devices, Unset):
            left_out_devices = self.left_out_devices

        plaintext_signature = self.plaintext_signature

        message_id: str | Unset = UNSET
        if not isinstance(self.message_id, Unset):
            message_id = str(self.message_id)

        created_at = self.created_at

        plaintext_signer_cert: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plaintext_signer_cert, Unset):
            plaintext_signer_cert = self.plaintext_signer_cert.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if content is not UNSET:
            field_dict["content"] = content
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if encrypted_envelope is not UNSET:
            field_dict["encrypted_envelope"] = encrypted_envelope
        if left_out_devices is not UNSET:
            field_dict["left_out_devices"] = left_out_devices
        if plaintext_signature is not UNSET:
            field_dict["plaintext_signature"] = plaintext_signature
        if message_id is not UNSET:
            field_dict["message_id"] = message_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if plaintext_signer_cert is not UNSET:
            field_dict["plaintext_signer_cert"] = plaintext_signer_cert

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.attachment import Attachment
        from ..models.dm_envelope_v3 import DmEnvelopeV3
        from ..models.subkey_cert import SubkeyCert

        d = dict(src_dict)
        content = d.pop("content", UNSET)

        _attachments = d.pop("attachments", UNSET)
        attachments: list[Attachment] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = Attachment.from_dict(attachments_item_data)

                attachments.append(attachments_item)

        _encrypted_envelope = d.pop("encrypted_envelope", UNSET)
        encrypted_envelope: DmEnvelopeV3 | Unset
        if isinstance(_encrypted_envelope, Unset):
            encrypted_envelope = UNSET
        else:
            encrypted_envelope = DmEnvelopeV3.from_dict(_encrypted_envelope)

        left_out_devices = cast(list[str], d.pop("left_out_devices", UNSET))

        plaintext_signature = d.pop("plaintext_signature", UNSET)

        _message_id = d.pop("message_id", UNSET)
        message_id: UUID | Unset
        if isinstance(_message_id, Unset):
            message_id = UNSET
        else:
            message_id = UUID(_message_id)

        created_at = d.pop("created_at", UNSET)

        _plaintext_signer_cert = d.pop("plaintext_signer_cert", UNSET)
        plaintext_signer_cert: SubkeyCert | Unset
        if isinstance(_plaintext_signer_cert, Unset):
            plaintext_signer_cert = UNSET
        else:
            plaintext_signer_cert = SubkeyCert.from_dict(_plaintext_signer_cert)

        create_conversation_message_body = cls(
            content=content,
            attachments=attachments,
            encrypted_envelope=encrypted_envelope,
            left_out_devices=left_out_devices,
            plaintext_signature=plaintext_signature,
            message_id=message_id,
            created_at=created_at,
            plaintext_signer_cert=plaintext_signer_cert,
        )

        create_conversation_message_body.additional_properties = d
        return create_conversation_message_body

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
