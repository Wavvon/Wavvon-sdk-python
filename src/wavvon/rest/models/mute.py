from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Mute")


@_attrs_define
class Mute:
    """A mute when `expires_at` is null, a timeout otherwise.

    Attributes:
        target_public_key (str):
        muted_by (str):
        reason (None | str):
        expires_at (int | None):
        created_at (int):
    """

    target_public_key: str
    muted_by: str
    reason: None | str
    expires_at: int | None
    created_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target_public_key = self.target_public_key

        muted_by = self.muted_by

        reason: None | str
        reason = self.reason

        expires_at: int | None
        expires_at = self.expires_at

        created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "target_public_key": target_public_key,
                "muted_by": muted_by,
                "reason": reason,
                "expires_at": expires_at,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        target_public_key = d.pop("target_public_key")

        muted_by = d.pop("muted_by")

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        def _parse_expires_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        created_at = d.pop("created_at")

        mute = cls(
            target_public_key=target_public_key,
            muted_by=muted_by,
            reason=reason,
            expires_at=expires_at,
            created_at=created_at,
        )

        mute.additional_properties = d
        return mute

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
