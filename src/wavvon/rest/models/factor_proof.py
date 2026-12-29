from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.factor_proof_kind import FactorProofKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.factor_proof_approval import FactorProofApproval
    from ..models.factor_proof_assertion import FactorProofAssertion
    from ..models.factor_proof_attestation import FactorProofAttestation


T = TypeVar("T", bound="FactorProof")


@_attrs_define
class FactorProof:
    """One proof of one factor, tagged by `kind`. `phrase`: `{factor_id, signature}`. `totp` and `admin`: `{attestation}`,
    a hub-signed `FactorAttestation`. `passkey`: `{factor_id, hub_pubkey, assertion}` with the WebAuthn assertion.
    `friend`: `{factor_id, approval}`, a `GuardianApproval` with the friend's cert and chain (wire-format.md).

        Attributes:
            kind (FactorProofKind):
            factor_id (str | Unset):
            signature (str | Unset):
            attestation (FactorProofAttestation | Unset):
            hub_pubkey (str | Unset):
            assertion (FactorProofAssertion | Unset):
            approval (FactorProofApproval | Unset):
    """

    kind: FactorProofKind
    factor_id: str | Unset = UNSET
    signature: str | Unset = UNSET
    attestation: FactorProofAttestation | Unset = UNSET
    hub_pubkey: str | Unset = UNSET
    assertion: FactorProofAssertion | Unset = UNSET
    approval: FactorProofApproval | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        factor_id = self.factor_id

        signature = self.signature

        attestation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attestation, Unset):
            attestation = self.attestation.to_dict()

        hub_pubkey = self.hub_pubkey

        assertion: dict[str, Any] | Unset = UNSET
        if not isinstance(self.assertion, Unset):
            assertion = self.assertion.to_dict()

        approval: dict[str, Any] | Unset = UNSET
        if not isinstance(self.approval, Unset):
            approval = self.approval.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
            }
        )
        if factor_id is not UNSET:
            field_dict["factor_id"] = factor_id
        if signature is not UNSET:
            field_dict["signature"] = signature
        if attestation is not UNSET:
            field_dict["attestation"] = attestation
        if hub_pubkey is not UNSET:
            field_dict["hub_pubkey"] = hub_pubkey
        if assertion is not UNSET:
            field_dict["assertion"] = assertion
        if approval is not UNSET:
            field_dict["approval"] = approval

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.factor_proof_approval import FactorProofApproval
        from ..models.factor_proof_assertion import FactorProofAssertion
        from ..models.factor_proof_attestation import FactorProofAttestation

        d = dict(src_dict)
        kind = FactorProofKind(d.pop("kind"))

        factor_id = d.pop("factor_id", UNSET)

        signature = d.pop("signature", UNSET)

        _attestation = d.pop("attestation", UNSET)
        attestation: FactorProofAttestation | Unset
        if isinstance(_attestation, Unset):
            attestation = UNSET
        else:
            attestation = FactorProofAttestation.from_dict(_attestation)

        hub_pubkey = d.pop("hub_pubkey", UNSET)

        _assertion = d.pop("assertion", UNSET)
        assertion: FactorProofAssertion | Unset
        if isinstance(_assertion, Unset):
            assertion = UNSET
        else:
            assertion = FactorProofAssertion.from_dict(_assertion)

        _approval = d.pop("approval", UNSET)
        approval: FactorProofApproval | Unset
        if isinstance(_approval, Unset):
            approval = UNSET
        else:
            approval = FactorProofApproval.from_dict(_approval)

        factor_proof = cls(
            kind=kind,
            factor_id=factor_id,
            signature=signature,
            attestation=attestation,
            hub_pubkey=hub_pubkey,
            assertion=assertion,
            approval=approval,
        )

        factor_proof.additional_properties = d
        return factor_proof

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
