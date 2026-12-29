from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Report")


@_attrs_define
class Report:
    """
    Attributes:
        id (str):
        message_id (str):
        message_content (None | str):
        channel_id (str):
        reporter_pubkey (str):
        reason (str):
        reported_at (int):
        status (str):
        message_author_pubkey (str | Unset): Who wrote the reported message. Capability `moderation.pages`.
    """

    id: str
    message_id: str
    message_content: None | str
    channel_id: str
    reporter_pubkey: str
    reason: str
    reported_at: int
    status: str
    message_author_pubkey: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        message_id = self.message_id

        message_content: None | str
        message_content = self.message_content

        channel_id = self.channel_id

        reporter_pubkey = self.reporter_pubkey

        reason = self.reason

        reported_at = self.reported_at

        status = self.status

        message_author_pubkey = self.message_author_pubkey

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "message_id": message_id,
                "message_content": message_content,
                "channel_id": channel_id,
                "reporter_pubkey": reporter_pubkey,
                "reason": reason,
                "reported_at": reported_at,
                "status": status,
            }
        )
        if message_author_pubkey is not UNSET:
            field_dict["message_author_pubkey"] = message_author_pubkey

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        message_id = d.pop("message_id")

        def _parse_message_content(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message_content = _parse_message_content(d.pop("message_content"))

        channel_id = d.pop("channel_id")

        reporter_pubkey = d.pop("reporter_pubkey")

        reason = d.pop("reason")

        reported_at = d.pop("reported_at")

        status = d.pop("status")

        message_author_pubkey = d.pop("message_author_pubkey", UNSET)

        report = cls(
            id=id,
            message_id=message_id,
            message_content=message_content,
            channel_id=channel_id,
            reporter_pubkey=reporter_pubkey,
            reason=reason,
            reported_at=reported_at,
            status=status,
            message_author_pubkey=message_author_pubkey,
        )

        report.additional_properties = d
        return report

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
