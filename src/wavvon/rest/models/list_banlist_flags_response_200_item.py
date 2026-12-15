from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.list_banlist_flags_response_200_item_status import (
    ListBanlistFlagsResponse200ItemStatus,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ListBanlistFlagsResponse200Item")


@_attrs_define
class ListBanlistFlagsResponse200Item:
    """
    Attributes:
        id (str | Unset):
        subject_pubkey (str | Unset):
        source_hub_pubkey (str | Unset):
        source_name (None | str | Unset): The followed source's hub name, while it is followed and a sync has reached
            it. Capability `moderation.pages`.
        reason (None | str | Unset):
        listed_at (int | Unset): When the source listed them
        raised_at (int | Unset):
        status (ListBanlistFlagsResponse200ItemStatus | Unset):
    """

    id: str | Unset = UNSET
    subject_pubkey: str | Unset = UNSET
    source_hub_pubkey: str | Unset = UNSET
    source_name: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    listed_at: int | Unset = UNSET
    raised_at: int | Unset = UNSET
    status: ListBanlistFlagsResponse200ItemStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        subject_pubkey = self.subject_pubkey

        source_hub_pubkey = self.source_hub_pubkey

        source_name: None | str | Unset
        if isinstance(self.source_name, Unset):
            source_name = UNSET
        else:
            source_name = self.source_name

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        listed_at = self.listed_at

        raised_at = self.raised_at

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if subject_pubkey is not UNSET:
            field_dict["subject_pubkey"] = subject_pubkey
        if source_hub_pubkey is not UNSET:
            field_dict["source_hub_pubkey"] = source_hub_pubkey
        if source_name is not UNSET:
            field_dict["source_name"] = source_name
        if reason is not UNSET:
            field_dict["reason"] = reason
        if listed_at is not UNSET:
            field_dict["listed_at"] = listed_at
        if raised_at is not UNSET:
            field_dict["raised_at"] = raised_at
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        subject_pubkey = d.pop("subject_pubkey", UNSET)

        source_hub_pubkey = d.pop("source_hub_pubkey", UNSET)

        def _parse_source_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_name = _parse_source_name(d.pop("source_name", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        listed_at = d.pop("listed_at", UNSET)

        raised_at = d.pop("raised_at", UNSET)

        _status = d.pop("status", UNSET)
        status: ListBanlistFlagsResponse200ItemStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ListBanlistFlagsResponse200ItemStatus(_status)

        list_banlist_flags_response_200_item = cls(
            id=id,
            subject_pubkey=subject_pubkey,
            source_hub_pubkey=source_hub_pubkey,
            source_name=source_name,
            reason=reason,
            listed_at=listed_at,
            raised_at=raised_at,
            status=status,
        )

        list_banlist_flags_response_200_item.additional_properties = d
        return list_banlist_flags_response_200_item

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
