from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RecoveryRequest")


@_attrs_define
class RecoveryRequest:
    """Signed by the new controller key (wire-format.md, `wavvon/recovery-request/v2`).

    Attributes:
        identity_id (str):
        request_id (str): 1-64 letters, digits, - or _.
        running_hub (str): Key of the home hub the request runs at.
        based_on_seq (int):
        policy_hash (str):
        home_hubs_hash (str):
        new_controller (str):
        new_subkey (str):
        device_label (str):
        opened_at (int):
        signature (str):
    """

    identity_id: str
    request_id: str
    running_hub: str
    based_on_seq: int
    policy_hash: str
    home_hubs_hash: str
    new_controller: str
    new_subkey: str
    device_label: str
    opened_at: int
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        request_id = self.request_id

        running_hub = self.running_hub

        based_on_seq = self.based_on_seq

        policy_hash = self.policy_hash

        home_hubs_hash = self.home_hubs_hash

        new_controller = self.new_controller

        new_subkey = self.new_subkey

        device_label = self.device_label

        opened_at = self.opened_at

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "request_id": request_id,
                "running_hub": running_hub,
                "based_on_seq": based_on_seq,
                "policy_hash": policy_hash,
                "home_hubs_hash": home_hubs_hash,
                "new_controller": new_controller,
                "new_subkey": new_subkey,
                "device_label": device_label,
                "opened_at": opened_at,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        request_id = d.pop("request_id")

        running_hub = d.pop("running_hub")

        based_on_seq = d.pop("based_on_seq")

        policy_hash = d.pop("policy_hash")

        home_hubs_hash = d.pop("home_hubs_hash")

        new_controller = d.pop("new_controller")

        new_subkey = d.pop("new_subkey")

        device_label = d.pop("device_label")

        opened_at = d.pop("opened_at")

        signature = d.pop("signature")

        recovery_request = cls(
            identity_id=identity_id,
            request_id=request_id,
            running_hub=running_hub,
            based_on_seq=based_on_seq,
            policy_hash=policy_hash,
            home_hubs_hash=home_hubs_hash,
            new_controller=new_controller,
            new_subkey=new_subkey,
            device_label=device_label,
            opened_at=opened_at,
            signature=signature,
        )

        recovery_request.additional_properties = d
        return recovery_request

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
