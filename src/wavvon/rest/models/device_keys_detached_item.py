from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.device_idle_policy import DeviceIdlePolicy
    from ..models.device_key_record import DeviceKeyRecord


T = TypeVar("T", bound="DeviceKeysDetachedItem")


@_attrs_define
class DeviceKeysDetachedItem:
    """
    Attributes:
        record (DeviceKeyRecord): A device's own DM and voice key, signed by the device's subkey and chained to the
            master by `signer_cert` (wire-format.md, DeviceKeyRecord). A client verifies it; a hub only stores it.
        detached_at (int):
        idle_policy (DeviceIdlePolicy | Unset): How long one device may go unused before its home hubs detach it.
            `max_idle_days` 0 is never; the highest `sequence` wins. Signed by the master or by the device's own subkey.
    """

    record: DeviceKeyRecord
    detached_at: int
    idle_policy: DeviceIdlePolicy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        record = self.record.to_dict()

        detached_at = self.detached_at

        idle_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.idle_policy, Unset):
            idle_policy = self.idle_policy.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "record": record,
                "detached_at": detached_at,
            }
        )
        if idle_policy is not UNSET:
            field_dict["idle_policy"] = idle_policy

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.device_idle_policy import DeviceIdlePolicy
        from ..models.device_key_record import DeviceKeyRecord

        d = dict(src_dict)
        record = DeviceKeyRecord.from_dict(d.pop("record"))

        detached_at = d.pop("detached_at")

        _idle_policy = d.pop("idle_policy", UNSET)
        idle_policy: DeviceIdlePolicy | Unset
        if isinstance(_idle_policy, Unset):
            idle_policy = UNSET
        else:
            idle_policy = DeviceIdlePolicy.from_dict(_idle_policy)

        device_keys_detached_item = cls(
            record=record,
            detached_at=detached_at,
            idle_policy=idle_policy,
        )

        device_keys_detached_item.additional_properties = d
        return device_keys_detached_item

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
