from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AttachmentsUsage")


@_attrs_define
class AttachmentsUsage:
    """Disk used by attachment blobs.

    Attributes:
        used_bytes (int):
        cap_bytes (int):
        warning (bool):
        evictions (int): Blobs evicted for space since the hub started.
    """

    used_bytes: int
    cap_bytes: int
    warning: bool
    evictions: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        used_bytes = self.used_bytes

        cap_bytes = self.cap_bytes

        warning = self.warning

        evictions = self.evictions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "used_bytes": used_bytes,
                "cap_bytes": cap_bytes,
                "warning": warning,
                "evictions": evictions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        used_bytes = d.pop("used_bytes")

        cap_bytes = d.pop("cap_bytes")

        warning = d.pop("warning")

        evictions = d.pop("evictions")

        attachments_usage = cls(
            used_bytes=used_bytes,
            cap_bytes=cap_bytes,
            warning=warning,
            evictions=evictions,
        )

        attachments_usage.additional_properties = d
        return attachments_usage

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
