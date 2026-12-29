from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pinned_message_message import PinnedMessageMessage


T = TypeVar("T", bound="PinnedMessage")


@_attrs_define
class PinnedMessage:
    """
    Attributes:
        message_id (str):
        pinned_by (str):
        pinned_at (int):
        message (PinnedMessageMessage):
    """

    message_id: str
    pinned_by: str
    pinned_at: int
    message: PinnedMessageMessage
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message_id = self.message_id

        pinned_by = self.pinned_by

        pinned_at = self.pinned_at

        message = self.message.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message_id": message_id,
                "pinned_by": pinned_by,
                "pinned_at": pinned_at,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pinned_message_message import PinnedMessageMessage

        d = dict(src_dict)
        message_id = d.pop("message_id")

        pinned_by = d.pop("pinned_by")

        pinned_at = d.pop("pinned_at")

        message = PinnedMessageMessage.from_dict(d.pop("message"))

        pinned_message = cls(
            message_id=message_id,
            pinned_by=pinned_by,
            pinned_at=pinned_at,
            message=message,
        )

        pinned_message.additional_properties = d
        return pinned_message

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
