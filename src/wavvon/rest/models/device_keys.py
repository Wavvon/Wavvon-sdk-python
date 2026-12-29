from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.control_record import ControlRecord
    from ..models.device_key_retirement import DeviceKeyRetirement
    from ..models.device_keys_detached_item import DeviceKeysDetachedItem
    from ..models.device_keys_devices_item import DeviceKeysDevicesItem


T = TypeVar("T", bound="DeviceKeys")


@_attrs_define
class DeviceKeys:
    """
    Attributes:
        control (list[ControlRecord]): The control chain this hub holds, genesis first, so a reader can verify every
            record.
        devices (list[DeviceKeysDevicesItem]): Live records: not retired, not detached, signer not revoked.
        retirements (list[DeviceKeyRetirement]):
        detached (list[DeviceKeysDetachedItem]): Devices the hub detached for being unused, so the owner sees why.
    """

    control: list[ControlRecord]
    devices: list[DeviceKeysDevicesItem]
    retirements: list[DeviceKeyRetirement]
    detached: list[DeviceKeysDetachedItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        control = []
        for control_item_data in self.control:
            control_item = control_item_data.to_dict()
            control.append(control_item)

        devices = []
        for devices_item_data in self.devices:
            devices_item = devices_item_data.to_dict()
            devices.append(devices_item)

        retirements = []
        for retirements_item_data in self.retirements:
            retirements_item = retirements_item_data.to_dict()
            retirements.append(retirements_item)

        detached = []
        for detached_item_data in self.detached:
            detached_item = detached_item_data.to_dict()
            detached.append(detached_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "control": control,
                "devices": devices,
                "retirements": retirements,
                "detached": detached,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.control_record import ControlRecord
        from ..models.device_key_retirement import DeviceKeyRetirement
        from ..models.device_keys_detached_item import DeviceKeysDetachedItem
        from ..models.device_keys_devices_item import DeviceKeysDevicesItem

        d = dict(src_dict)
        control = []
        _control = d.pop("control")
        for control_item_data in _control:
            control_item = ControlRecord.from_dict(control_item_data)

            control.append(control_item)

        devices = []
        _devices = d.pop("devices")
        for devices_item_data in _devices:
            devices_item = DeviceKeysDevicesItem.from_dict(devices_item_data)

            devices.append(devices_item)

        retirements = []
        _retirements = d.pop("retirements")
        for retirements_item_data in _retirements:
            retirements_item = DeviceKeyRetirement.from_dict(retirements_item_data)

            retirements.append(retirements_item)

        detached = []
        _detached = d.pop("detached")
        for detached_item_data in _detached:
            detached_item = DeviceKeysDetachedItem.from_dict(detached_item_data)

            detached.append(detached_item)

        device_keys = cls(
            control=control,
            devices=devices,
            retirements=retirements,
            detached=detached,
        )

        device_keys.additional_properties = d
        return device_keys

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
