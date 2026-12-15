from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.get_user_profile_response_200_exit_kind import (
    GetUserProfileResponse200ExitKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="GetUserProfileResponse200Exit")


@_attrs_define
class GetUserProfileResponse200Exit:
    """How the membership ended. Present only for a former member, and only to a caller who may kick or ban.

    Attributes:
        kind (GetUserProfileResponse200ExitKind | Unset):
        at (int | Unset):
        by (None | str | Unset):
        reason (None | str | Unset): The ban reason, while the ban stands
    """

    kind: GetUserProfileResponse200ExitKind | Unset = UNSET
    at: int | Unset = UNSET
    by: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        at = self.at

        by: None | str | Unset
        if isinstance(self.by, Unset):
            by = UNSET
        else:
            by = self.by

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if at is not UNSET:
            field_dict["at"] = at
        if by is not UNSET:
            field_dict["by"] = by
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: GetUserProfileResponse200ExitKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = GetUserProfileResponse200ExitKind(_kind)

        at = d.pop("at", UNSET)

        def _parse_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        by = _parse_by(d.pop("by", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        get_user_profile_response_200_exit = cls(
            kind=kind,
            at=at,
            by=by,
            reason=reason,
        )

        get_user_profile_response_200_exit.additional_properties = d
        return get_user_profile_response_200_exit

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
