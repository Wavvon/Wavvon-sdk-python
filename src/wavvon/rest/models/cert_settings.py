from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cert_settings_cert_others import CertSettingsCertOthers
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cert_settings_cert_issuer_urls import CertSettingsCertIssuerUrls
    from ..models.trusted_cert_type import TrustedCertType


T = TypeVar("T", bound="CertSettings")


@_attrs_define
class CertSettings:
    """
    Attributes:
        cert_auto_issue (bool):
        cert_min_age_days (int):
        cert_validity_days (int):
        cert_trusted_issuers (list[str]):
        cert_trusted_types (list[TrustedCertType] | Unset):
        cert_others (CertSettingsCertOthers | Unset):
        cert_replaces_invite (bool | Unset):
        cert_issuer_urls (CertSettingsCertIssuerUrls | Unset): Issuer pubkey to base URL, for the issuers this hub can
            pull a portfolio from during admission. Sparse: trust does not require an address, and an issuer without one
            still has its pushed certs honoured.
    """

    cert_auto_issue: bool
    cert_min_age_days: int
    cert_validity_days: int
    cert_trusted_issuers: list[str]
    cert_trusted_types: list[TrustedCertType] | Unset = UNSET
    cert_others: CertSettingsCertOthers | Unset = UNSET
    cert_replaces_invite: bool | Unset = UNSET
    cert_issuer_urls: CertSettingsCertIssuerUrls | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cert_auto_issue = self.cert_auto_issue

        cert_min_age_days = self.cert_min_age_days

        cert_validity_days = self.cert_validity_days

        cert_trusted_issuers = self.cert_trusted_issuers

        cert_trusted_types: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cert_trusted_types, Unset):
            cert_trusted_types = []
            for cert_trusted_types_item_data in self.cert_trusted_types:
                cert_trusted_types_item = cert_trusted_types_item_data.to_dict()
                cert_trusted_types.append(cert_trusted_types_item)

        cert_others: str | Unset = UNSET
        if not isinstance(self.cert_others, Unset):
            cert_others = self.cert_others.value

        cert_replaces_invite = self.cert_replaces_invite

        cert_issuer_urls: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cert_issuer_urls, Unset):
            cert_issuer_urls = self.cert_issuer_urls.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cert_auto_issue": cert_auto_issue,
                "cert_min_age_days": cert_min_age_days,
                "cert_validity_days": cert_validity_days,
                "cert_trusted_issuers": cert_trusted_issuers,
            }
        )
        if cert_trusted_types is not UNSET:
            field_dict["cert_trusted_types"] = cert_trusted_types
        if cert_others is not UNSET:
            field_dict["cert_others"] = cert_others
        if cert_replaces_invite is not UNSET:
            field_dict["cert_replaces_invite"] = cert_replaces_invite
        if cert_issuer_urls is not UNSET:
            field_dict["cert_issuer_urls"] = cert_issuer_urls

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cert_settings_cert_issuer_urls import CertSettingsCertIssuerUrls
        from ..models.trusted_cert_type import TrustedCertType

        d = dict(src_dict)
        cert_auto_issue = d.pop("cert_auto_issue")

        cert_min_age_days = d.pop("cert_min_age_days")

        cert_validity_days = d.pop("cert_validity_days")

        cert_trusted_issuers = cast(list[str], d.pop("cert_trusted_issuers"))

        _cert_trusted_types = d.pop("cert_trusted_types", UNSET)
        cert_trusted_types: list[TrustedCertType] | Unset = UNSET
        if _cert_trusted_types is not UNSET:
            cert_trusted_types = []
            for cert_trusted_types_item_data in _cert_trusted_types:
                cert_trusted_types_item = TrustedCertType.from_dict(
                    cert_trusted_types_item_data
                )

                cert_trusted_types.append(cert_trusted_types_item)

        _cert_others = d.pop("cert_others", UNSET)
        cert_others: CertSettingsCertOthers | Unset
        if isinstance(_cert_others, Unset):
            cert_others = UNSET
        else:
            cert_others = CertSettingsCertOthers(_cert_others)

        cert_replaces_invite = d.pop("cert_replaces_invite", UNSET)

        _cert_issuer_urls = d.pop("cert_issuer_urls", UNSET)
        cert_issuer_urls: CertSettingsCertIssuerUrls | Unset
        if isinstance(_cert_issuer_urls, Unset):
            cert_issuer_urls = UNSET
        else:
            cert_issuer_urls = CertSettingsCertIssuerUrls.from_dict(_cert_issuer_urls)

        cert_settings = cls(
            cert_auto_issue=cert_auto_issue,
            cert_min_age_days=cert_min_age_days,
            cert_validity_days=cert_validity_days,
            cert_trusted_issuers=cert_trusted_issuers,
            cert_trusted_types=cert_trusted_types,
            cert_others=cert_others,
            cert_replaces_invite=cert_replaces_invite,
            cert_issuer_urls=cert_issuer_urls,
        )

        cert_settings.additional_properties = d
        return cert_settings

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
