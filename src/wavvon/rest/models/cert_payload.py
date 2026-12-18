from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cert_payload_standing import CertPayloadStanding
from ..types import UNSET, Unset

T = TypeVar("T", bound="CertPayload")


@_attrs_define
class CertPayload:
    """Canonical certification payload signed by the issuing hub.

    Attributes:
        subject_kind (str): Always 'user'
        issuer_pubkey (str):
        issuer_url (str):
        subject_pubkey (str):
        member_since (int):
        standing (CertPayloadStanding):
        pow_level (int | None):
        issued_at (int):
        expires_at (int):
        capabilities (list[str]):
        label (str | Unset): Badge display name; present means this cert is an achievement badge. Omitted unless set.
        description (str | Unset): Omitted unless set.
        icon (str | Unset): Emoji or short icon for the badge. Omitted unless set.
        cert_type (str | Unset): A type from the issuer's catalogue. Absent on a plain standing cert and on every badge.
    """

    subject_kind: str
    issuer_pubkey: str
    issuer_url: str
    subject_pubkey: str
    member_since: int
    standing: CertPayloadStanding
    pow_level: int | None
    issued_at: int
    expires_at: int
    capabilities: list[str]
    label: str | Unset = UNSET
    description: str | Unset = UNSET
    icon: str | Unset = UNSET
    cert_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subject_kind = self.subject_kind

        issuer_pubkey = self.issuer_pubkey

        issuer_url = self.issuer_url

        subject_pubkey = self.subject_pubkey

        member_since = self.member_since

        standing = self.standing.value

        pow_level: int | None
        pow_level = self.pow_level

        issued_at = self.issued_at

        expires_at = self.expires_at

        capabilities = self.capabilities

        label = self.label

        description = self.description

        icon = self.icon

        cert_type = self.cert_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subject_kind": subject_kind,
                "issuer_pubkey": issuer_pubkey,
                "issuer_url": issuer_url,
                "subject_pubkey": subject_pubkey,
                "member_since": member_since,
                "standing": standing,
                "pow_level": pow_level,
                "issued_at": issued_at,
                "expires_at": expires_at,
                "capabilities": capabilities,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label
        if description is not UNSET:
            field_dict["description"] = description
        if icon is not UNSET:
            field_dict["icon"] = icon
        if cert_type is not UNSET:
            field_dict["cert_type"] = cert_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        subject_kind = d.pop("subject_kind")

        issuer_pubkey = d.pop("issuer_pubkey")

        issuer_url = d.pop("issuer_url")

        subject_pubkey = d.pop("subject_pubkey")

        member_since = d.pop("member_since")

        standing = CertPayloadStanding(d.pop("standing"))

        def _parse_pow_level(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        pow_level = _parse_pow_level(d.pop("pow_level"))

        issued_at = d.pop("issued_at")

        expires_at = d.pop("expires_at")

        capabilities = cast(list[str], d.pop("capabilities"))

        label = d.pop("label", UNSET)

        description = d.pop("description", UNSET)

        icon = d.pop("icon", UNSET)

        cert_type = d.pop("cert_type", UNSET)

        cert_payload = cls(
            subject_kind=subject_kind,
            issuer_pubkey=issuer_pubkey,
            issuer_url=issuer_url,
            subject_pubkey=subject_pubkey,
            member_since=member_since,
            standing=standing,
            pow_level=pow_level,
            issued_at=issued_at,
            expires_at=expires_at,
            capabilities=capabilities,
            label=label,
            description=description,
            icon=icon,
            cert_type=cert_type,
        )

        cert_payload.additional_properties = d
        return cert_payload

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
