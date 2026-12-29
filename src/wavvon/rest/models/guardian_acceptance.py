from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.control_record import ControlRecord
    from ..models.subkey_cert import SubkeyCert


T = TypeVar("T", bound="GuardianAcceptance")


@_attrs_define
class GuardianAcceptance:
    """A friend's consent to be a recovery guardian, signed by one of their devices (wire-format.md, `wavvon/guardian-
    acceptance/v1`), with the cert and chain a peer checks.

        Attributes:
            identity_id (str): The identity that wants the friend as a guardian.
            friend_id (str):
            accepted_at (int):
            signer_pubkey (str):
            signer_cert (SubkeyCert): Signed by the controller key of the identity's control chain (wire-format.md). Live
                when signed in the head's era or carried by the head.
            signer_chain (list[ControlRecord]):
            signature (str):
    """

    identity_id: str
    friend_id: str
    accepted_at: int
    signer_pubkey: str
    signer_cert: SubkeyCert
    signer_chain: list[ControlRecord]
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        friend_id = self.friend_id

        accepted_at = self.accepted_at

        signer_pubkey = self.signer_pubkey

        signer_cert = self.signer_cert.to_dict()

        signer_chain = []
        for signer_chain_item_data in self.signer_chain:
            signer_chain_item = signer_chain_item_data.to_dict()
            signer_chain.append(signer_chain_item)

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "friend_id": friend_id,
                "accepted_at": accepted_at,
                "signer_pubkey": signer_pubkey,
                "signer_cert": signer_cert,
                "signer_chain": signer_chain,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.control_record import ControlRecord
        from ..models.subkey_cert import SubkeyCert

        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        friend_id = d.pop("friend_id")

        accepted_at = d.pop("accepted_at")

        signer_pubkey = d.pop("signer_pubkey")

        signer_cert = SubkeyCert.from_dict(d.pop("signer_cert"))

        signer_chain = []
        _signer_chain = d.pop("signer_chain")
        for signer_chain_item_data in _signer_chain:
            signer_chain_item = ControlRecord.from_dict(signer_chain_item_data)

            signer_chain.append(signer_chain_item)

        signature = d.pop("signature")

        guardian_acceptance = cls(
            identity_id=identity_id,
            friend_id=friend_id,
            accepted_at=accepted_at,
            signer_pubkey=signer_pubkey,
            signer_cert=signer_cert,
            signer_chain=signer_chain,
            signature=signature,
        )

        guardian_acceptance.additional_properties = d
        return guardian_acceptance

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
