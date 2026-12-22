from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.admin_recovery_item_decision import AdminRecoveryItemDecision

T = TypeVar("T", bound="AdminRecoveryItem")


@_attrs_define
class AdminRecoveryItem:
    """An open request for which this hub's admin is a guardian.

    Attributes:
        identity_id (str):
        request_id (str):
        request_hash (str):
        factor_id (str):
        device_label (str):
        opened_at (int):
        wait_ends_at (int | None):
        proven_factor_ids (list[str]):
        decision (AdminRecoveryItemDecision):
    """

    identity_id: str
    request_id: str
    request_hash: str
    factor_id: str
    device_label: str
    opened_at: int
    wait_ends_at: int | None
    proven_factor_ids: list[str]
    decision: AdminRecoveryItemDecision
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        request_id = self.request_id

        request_hash = self.request_hash

        factor_id = self.factor_id

        device_label = self.device_label

        opened_at = self.opened_at

        wait_ends_at: int | None
        wait_ends_at = self.wait_ends_at

        proven_factor_ids = self.proven_factor_ids

        decision = self.decision.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "request_id": request_id,
                "request_hash": request_hash,
                "factor_id": factor_id,
                "device_label": device_label,
                "opened_at": opened_at,
                "wait_ends_at": wait_ends_at,
                "proven_factor_ids": proven_factor_ids,
                "decision": decision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        request_id = d.pop("request_id")

        request_hash = d.pop("request_hash")

        factor_id = d.pop("factor_id")

        device_label = d.pop("device_label")

        opened_at = d.pop("opened_at")

        def _parse_wait_ends_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        wait_ends_at = _parse_wait_ends_at(d.pop("wait_ends_at"))

        proven_factor_ids = cast(list[str], d.pop("proven_factor_ids"))

        decision = AdminRecoveryItemDecision(d.pop("decision"))

        admin_recovery_item = cls(
            identity_id=identity_id,
            request_id=request_id,
            request_hash=request_hash,
            factor_id=factor_id,
            device_label=device_label,
            opened_at=opened_at,
            wait_ends_at=wait_ends_at,
            proven_factor_ids=proven_factor_ids,
            decision=decision,
        )

        admin_recovery_item.additional_properties = d
        return admin_recovery_item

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
