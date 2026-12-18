from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WebhookDelivery")


@_attrs_define
class WebhookDelivery:
    """
    Attributes:
        id (str):
        webhook_id (str):
        event_type (str):
        event_seq (int | None):
        attempted_at (int):
        attempt_number (int):
        status_code (int | None):
        success (bool):
        error_msg (None | str):
    """

    id: str
    webhook_id: str
    event_type: str
    event_seq: int | None
    attempted_at: int
    attempt_number: int
    status_code: int | None
    success: bool
    error_msg: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        webhook_id = self.webhook_id

        event_type = self.event_type

        event_seq: int | None
        event_seq = self.event_seq

        attempted_at = self.attempted_at

        attempt_number = self.attempt_number

        status_code: int | None
        status_code = self.status_code

        success = self.success

        error_msg: None | str
        error_msg = self.error_msg

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "webhook_id": webhook_id,
                "event_type": event_type,
                "event_seq": event_seq,
                "attempted_at": attempted_at,
                "attempt_number": attempt_number,
                "status_code": status_code,
                "success": success,
                "error_msg": error_msg,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        webhook_id = d.pop("webhook_id")

        event_type = d.pop("event_type")

        def _parse_event_seq(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        event_seq = _parse_event_seq(d.pop("event_seq"))

        attempted_at = d.pop("attempted_at")

        attempt_number = d.pop("attempt_number")

        def _parse_status_code(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        status_code = _parse_status_code(d.pop("status_code"))

        success = d.pop("success")

        def _parse_error_msg(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_msg = _parse_error_msg(d.pop("error_msg"))

        webhook_delivery = cls(
            id=id,
            webhook_id=webhook_id,
            event_type=event_type,
            event_seq=event_seq,
            attempted_at=attempted_at,
            attempt_number=attempt_number,
            status_code=status_code,
            success=success,
            error_msg=error_msg,
        )

        webhook_delivery.additional_properties = d
        return webhook_delivery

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
