from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.control_record_kind import ControlRecordKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.control_record_evidence_type_0 import ControlRecordEvidenceType0


T = TypeVar("T", bound="ControlRecord")


@_attrs_define
class ControlRecord:
    """One record of an identity's control chain (wire-format.md, `wavvon/identity-control/v1`). Genesis is signed by the
    one-time genesis key, a transfer by the outgoing controller, a recovery by the incoming controller with guardian
    evidence. `evidence` is not signed; `evidence_hash` binds it.

        Attributes:
            identity_id (str):
            sequence (int):
            prev_hash (str): Empty for genesis.
            kind (ControlRecordKind):
            controller_pubkey (str):
            controller_subkey (str): The master device's own subkey.
            issued_at (int):
            signature (str):
            carried_subkeys (list[str] | Unset):
            carried_records (list[str] | Unset):
            evidence_hash (str | Unset):
            evidence (ControlRecordEvidenceType0 | None | Unset): Recovery evidence, present on a recovery record.
    """

    identity_id: str
    sequence: int
    prev_hash: str
    kind: ControlRecordKind
    controller_pubkey: str
    controller_subkey: str
    issued_at: int
    signature: str
    carried_subkeys: list[str] | Unset = UNSET
    carried_records: list[str] | Unset = UNSET
    evidence_hash: str | Unset = UNSET
    evidence: ControlRecordEvidenceType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.control_record_evidence_type_0 import ControlRecordEvidenceType0

        identity_id = self.identity_id

        sequence = self.sequence

        prev_hash = self.prev_hash

        kind = self.kind.value

        controller_pubkey = self.controller_pubkey

        controller_subkey = self.controller_subkey

        issued_at = self.issued_at

        signature = self.signature

        carried_subkeys: list[str] | Unset = UNSET
        if not isinstance(self.carried_subkeys, Unset):
            carried_subkeys = self.carried_subkeys

        carried_records: list[str] | Unset = UNSET
        if not isinstance(self.carried_records, Unset):
            carried_records = self.carried_records

        evidence_hash = self.evidence_hash

        evidence: dict[str, Any] | None | Unset
        if isinstance(self.evidence, Unset):
            evidence = UNSET
        elif isinstance(self.evidence, ControlRecordEvidenceType0):
            evidence = self.evidence.to_dict()
        else:
            evidence = self.evidence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "sequence": sequence,
                "prev_hash": prev_hash,
                "kind": kind,
                "controller_pubkey": controller_pubkey,
                "controller_subkey": controller_subkey,
                "issued_at": issued_at,
                "signature": signature,
            }
        )
        if carried_subkeys is not UNSET:
            field_dict["carried_subkeys"] = carried_subkeys
        if carried_records is not UNSET:
            field_dict["carried_records"] = carried_records
        if evidence_hash is not UNSET:
            field_dict["evidence_hash"] = evidence_hash
        if evidence is not UNSET:
            field_dict["evidence"] = evidence

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.control_record_evidence_type_0 import ControlRecordEvidenceType0

        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        sequence = d.pop("sequence")

        prev_hash = d.pop("prev_hash")

        kind = ControlRecordKind(d.pop("kind"))

        controller_pubkey = d.pop("controller_pubkey")

        controller_subkey = d.pop("controller_subkey")

        issued_at = d.pop("issued_at")

        signature = d.pop("signature")

        carried_subkeys = cast(list[str], d.pop("carried_subkeys", UNSET))

        carried_records = cast(list[str], d.pop("carried_records", UNSET))

        evidence_hash = d.pop("evidence_hash", UNSET)

        def _parse_evidence(data: object) -> ControlRecordEvidenceType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                evidence_type_0 = ControlRecordEvidenceType0.from_dict(data)

                return evidence_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ControlRecordEvidenceType0 | None | Unset, data)

        evidence = _parse_evidence(d.pop("evidence", UNSET))

        control_record = cls(
            identity_id=identity_id,
            sequence=sequence,
            prev_hash=prev_hash,
            kind=kind,
            controller_pubkey=controller_pubkey,
            controller_subkey=controller_subkey,
            issued_at=issued_at,
            signature=signature,
            carried_subkeys=carried_subkeys,
            carried_records=carried_records,
            evidence_hash=evidence_hash,
            evidence=evidence,
        )

        control_record.additional_properties = d
        return control_record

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
