from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.banlist_flag_status import BanlistFlagStatus

T = TypeVar("T", bound="BanlistFlag")


@_attrs_define
class BanlistFlag:
    """
    Attributes:
        id (str):
        subject_pubkey (str):
        source_hub_pubkey (str):
        source_name (None | str): The followed source's hub name, while it is followed and a sync has reached it.
            Capability `moderation.pages`.
        reason (None | str):
        listed_at (int): When the source listed them
        raised_at (int):
        status (BanlistFlagStatus):
    """

    id: str
    subject_pubkey: str
    source_hub_pubkey: str
    source_name: None | str
    reason: None | str
    listed_at: int
    raised_at: int
    status: BanlistFlagStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        subject_pubkey = self.subject_pubkey

        source_hub_pubkey = self.source_hub_pubkey

        source_name: None | str
        source_name = self.source_name

        reason: None | str
        reason = self.reason

        listed_at = self.listed_at

        raised_at = self.raised_at

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "subject_pubkey": subject_pubkey,
                "source_hub_pubkey": source_hub_pubkey,
                "source_name": source_name,
                "reason": reason,
                "listed_at": listed_at,
                "raised_at": raised_at,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        subject_pubkey = d.pop("subject_pubkey")

        source_hub_pubkey = d.pop("source_hub_pubkey")

        def _parse_source_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_name = _parse_source_name(d.pop("source_name"))

        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))

        listed_at = d.pop("listed_at")

        raised_at = d.pop("raised_at")

        status = BanlistFlagStatus(d.pop("status"))

        banlist_flag = cls(
            id=id,
            subject_pubkey=subject_pubkey,
            source_hub_pubkey=source_hub_pubkey,
            source_name=source_name,
            reason=reason,
            listed_at=listed_at,
            raised_at=raised_at,
            status=status,
        )

        banlist_flag.additional_properties = d
        return banlist_flag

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
