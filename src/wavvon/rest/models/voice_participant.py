from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.control_record import ControlRecord
    from ..models.device_key_record import DeviceKeyRecord


T = TypeVar("T", bound="VoiceParticipant")


@_attrs_define
class VoiceParticipant:
    """
    Attributes:
        public_key (str):
        display_name (None | str):
        visiting_from (str | Unset): The visitor's own hub; omitted for a member.
        muted (bool | Unset): Capability `voice.mute.state`.
        deafened (bool | Unset):
        camera (bool | Unset): Whether their camera is on. Omitted by a hub that does not say: unknown, not off.
        device_record (DeviceKeyRecord | Unset): A device's own DM and voice key, signed by the device's subkey and
            chained to the master by `signer_cert` (wire-format.md, DeviceKeyRecord). A client verifies it; a hub only
            stores it.
        device_chain (list[ControlRecord] | Unset): The chain presented with device_record; omitted when none.
    """

    public_key: str
    display_name: None | str
    visiting_from: str | Unset = UNSET
    muted: bool | Unset = UNSET
    deafened: bool | Unset = UNSET
    camera: bool | Unset = UNSET
    device_record: DeviceKeyRecord | Unset = UNSET
    device_chain: list[ControlRecord] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_key = self.public_key

        display_name: None | str
        display_name = self.display_name

        visiting_from = self.visiting_from

        muted = self.muted

        deafened = self.deafened

        camera = self.camera

        device_record: dict[str, Any] | Unset = UNSET
        if not isinstance(self.device_record, Unset):
            device_record = self.device_record.to_dict()

        device_chain: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.device_chain, Unset):
            device_chain = []
            for device_chain_item_data in self.device_chain:
                device_chain_item = device_chain_item_data.to_dict()
                device_chain.append(device_chain_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "public_key": public_key,
                "display_name": display_name,
            }
        )
        if visiting_from is not UNSET:
            field_dict["visiting_from"] = visiting_from
        if muted is not UNSET:
            field_dict["muted"] = muted
        if deafened is not UNSET:
            field_dict["deafened"] = deafened
        if camera is not UNSET:
            field_dict["camera"] = camera
        if device_record is not UNSET:
            field_dict["device_record"] = device_record
        if device_chain is not UNSET:
            field_dict["device_chain"] = device_chain

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.control_record import ControlRecord
        from ..models.device_key_record import DeviceKeyRecord

        d = dict(src_dict)
        public_key = d.pop("public_key")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        visiting_from = d.pop("visiting_from", UNSET)

        muted = d.pop("muted", UNSET)

        deafened = d.pop("deafened", UNSET)

        camera = d.pop("camera", UNSET)

        _device_record = d.pop("device_record", UNSET)
        device_record: DeviceKeyRecord | Unset
        if isinstance(_device_record, Unset):
            device_record = UNSET
        else:
            device_record = DeviceKeyRecord.from_dict(_device_record)

        _device_chain = d.pop("device_chain", UNSET)
        device_chain: list[ControlRecord] | Unset = UNSET
        if _device_chain is not UNSET:
            device_chain = []
            for device_chain_item_data in _device_chain:
                device_chain_item = ControlRecord.from_dict(device_chain_item_data)

                device_chain.append(device_chain_item)

        voice_participant = cls(
            public_key=public_key,
            display_name=display_name,
            visiting_from=visiting_from,
            muted=muted,
            deafened=deafened,
            camera=camera,
            device_record=device_record,
            device_chain=device_chain,
        )

        voice_participant.additional_properties = d
        return voice_participant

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
