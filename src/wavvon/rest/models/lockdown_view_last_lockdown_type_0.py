from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LockdownViewLastLockdownType0")


@_attrs_define
class LockdownViewLastLockdownType0:
    """The most recent lockdown, read from the `hub.lockdown` events (by hand or automatic); null if there never was one.
    Capability `moderation.pages`.

        Attributes:
            started_at (int):
            ended_at (int | None): Null while the lockdown still holds
    """

    started_at: int
    ended_at: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        started_at = self.started_at

        ended_at: int | None
        ended_at = self.ended_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "started_at": started_at,
                "ended_at": ended_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        started_at = d.pop("started_at")

        def _parse_ended_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        ended_at = _parse_ended_at(d.pop("ended_at"))

        lockdown_view_last_lockdown_type_0 = cls(
            started_at=started_at,
            ended_at=ended_at,
        )

        lockdown_view_last_lockdown_type_0.additional_properties = d
        return lockdown_view_last_lockdown_type_0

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
