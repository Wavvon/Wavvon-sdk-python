from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RecoveryPasskeyLookupStart")


@_attrs_define
class RecoveryPasskeyLookupStart:
    """
    Attributes:
        lookup_id (str):
        page_url (str): The page to open in a browser to run the ceremony.
        rp_id (str):
        expires_at (int):
    """

    lookup_id: str
    page_url: str
    rp_id: str
    expires_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lookup_id = self.lookup_id

        page_url = self.page_url

        rp_id = self.rp_id

        expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "lookup_id": lookup_id,
                "page_url": page_url,
                "rp_id": rp_id,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        lookup_id = d.pop("lookup_id")

        page_url = d.pop("page_url")

        rp_id = d.pop("rp_id")

        expires_at = d.pop("expires_at")

        recovery_passkey_lookup_start = cls(
            lookup_id=lookup_id,
            page_url=page_url,
            rp_id=rp_id,
            expires_at=expires_at,
        )

        recovery_passkey_lookup_start.additional_properties = d
        return recovery_passkey_lookup_start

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
