from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.lockdown_view_last_lockdown_type_0 import (
        LockdownViewLastLockdownType0,
    )


T = TypeVar("T", bound="LockdownView")


@_attrs_define
class LockdownView:
    """The settings, as in `LockdownSettings`, plus `last_lockdown`.

    Attributes:
        enabled (bool):
        freeze_minutes (int):
        raid_join_threshold (int): Joins per minute that raise a raid alert; 0 is off
        auto_lockdown (bool):
        last_lockdown (LockdownViewLastLockdownType0 | None): The most recent lockdown, read from the `hub.lockdown`
            events (by hand or automatic); null if there never was one. Capability `moderation.pages`.
    """

    enabled: bool
    freeze_minutes: int
    raid_join_threshold: int
    auto_lockdown: bool
    last_lockdown: LockdownViewLastLockdownType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.lockdown_view_last_lockdown_type_0 import (
            LockdownViewLastLockdownType0,
        )

        enabled = self.enabled

        freeze_minutes = self.freeze_minutes

        raid_join_threshold = self.raid_join_threshold

        auto_lockdown = self.auto_lockdown

        last_lockdown: dict[str, Any] | None
        if isinstance(self.last_lockdown, LockdownViewLastLockdownType0):
            last_lockdown = self.last_lockdown.to_dict()
        else:
            last_lockdown = self.last_lockdown

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "freeze_minutes": freeze_minutes,
                "raid_join_threshold": raid_join_threshold,
                "auto_lockdown": auto_lockdown,
                "last_lockdown": last_lockdown,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.lockdown_view_last_lockdown_type_0 import (
            LockdownViewLastLockdownType0,
        )

        d = dict(src_dict)
        enabled = d.pop("enabled")

        freeze_minutes = d.pop("freeze_minutes")

        raid_join_threshold = d.pop("raid_join_threshold")

        auto_lockdown = d.pop("auto_lockdown")

        def _parse_last_lockdown(data: object) -> LockdownViewLastLockdownType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_lockdown_type_0 = LockdownViewLastLockdownType0.from_dict(data)

                return last_lockdown_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LockdownViewLastLockdownType0 | None, data)

        last_lockdown = _parse_last_lockdown(d.pop("last_lockdown"))

        lockdown_view = cls(
            enabled=enabled,
            freeze_minutes=freeze_minutes,
            raid_join_threshold=raid_join_threshold,
            auto_lockdown=auto_lockdown,
            last_lockdown=last_lockdown,
        )

        lockdown_view.additional_properties = d
        return lockdown_view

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
