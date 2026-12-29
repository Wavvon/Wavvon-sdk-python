from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cert_issuance_standing import CertIssuanceStanding

if TYPE_CHECKING:
    from ..models.cert_payload import CertPayload


T = TypeVar("T", bound="CertIssuance")


@_attrs_define
class CertIssuance:
    """
    Attributes:
        id (str):
        subject_pubkey (str):
        pow_level (int | None):
        member_since (int):
        issued_at (int):
        expires_at (int):
        revoked_at (int | None):
        standing (CertIssuanceStanding):
        payload (CertPayload): Canonical certification payload signed by the issuing hub.
    """

    id: str
    subject_pubkey: str
    pow_level: int | None
    member_since: int
    issued_at: int
    expires_at: int
    revoked_at: int | None
    standing: CertIssuanceStanding
    payload: CertPayload
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        subject_pubkey = self.subject_pubkey

        pow_level: int | None
        pow_level = self.pow_level

        member_since = self.member_since

        issued_at = self.issued_at

        expires_at = self.expires_at

        revoked_at: int | None
        revoked_at = self.revoked_at

        standing = self.standing.value

        payload = self.payload.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "subject_pubkey": subject_pubkey,
                "pow_level": pow_level,
                "member_since": member_since,
                "issued_at": issued_at,
                "expires_at": expires_at,
                "revoked_at": revoked_at,
                "standing": standing,
                "payload": payload,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cert_payload import CertPayload

        d = dict(src_dict)
        id = d.pop("id")

        subject_pubkey = d.pop("subject_pubkey")

        def _parse_pow_level(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        pow_level = _parse_pow_level(d.pop("pow_level"))

        member_since = d.pop("member_since")

        issued_at = d.pop("issued_at")

        expires_at = d.pop("expires_at")

        def _parse_revoked_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at"))

        standing = CertIssuanceStanding(d.pop("standing"))

        payload = CertPayload.from_dict(d.pop("payload"))

        cert_issuance = cls(
            id=id,
            subject_pubkey=subject_pubkey,
            pow_level=pow_level,
            member_since=member_since,
            issued_at=issued_at,
            expires_at=expires_at,
            revoked_at=revoked_at,
            standing=standing,
            payload=payload,
        )

        cert_issuance.additional_properties = d
        return cert_issuance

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
