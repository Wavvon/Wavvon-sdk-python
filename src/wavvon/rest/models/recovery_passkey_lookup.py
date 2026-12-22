from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RecoveryPasskeyLookup")


@_attrs_define
class RecoveryPasskeyLookup:
    """
    Attributes:
        rp_id (str):
        challenge (str): base64url, what navigator.credentials.get takes.
        expires_at (int):
        identity_ids (list[str] | None): Null until the page has reported; then the identities whose passkey guardian
            here is that credential.
    """

    rp_id: str
    challenge: str
    expires_at: int
    identity_ids: list[str] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rp_id = self.rp_id

        challenge = self.challenge

        expires_at = self.expires_at

        identity_ids: list[str] | None
        if isinstance(self.identity_ids, list):
            identity_ids = self.identity_ids

        else:
            identity_ids = self.identity_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rp_id": rp_id,
                "challenge": challenge,
                "expires_at": expires_at,
                "identity_ids": identity_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rp_id = d.pop("rp_id")

        challenge = d.pop("challenge")

        expires_at = d.pop("expires_at")

        def _parse_identity_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                identity_ids_type_0 = cast(list[str], data)

                return identity_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        identity_ids = _parse_identity_ids(d.pop("identity_ids"))

        recovery_passkey_lookup = cls(
            rp_id=rp_id,
            challenge=challenge,
            expires_at=expires_at,
            identity_ids=identity_ids,
        )

        recovery_passkey_lookup.additional_properties = d
        return recovery_passkey_lookup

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
