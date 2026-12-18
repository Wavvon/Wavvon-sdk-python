from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OutgoingWebhook")


@_attrs_define
class OutgoingWebhook:
    """
    Attributes:
        id (str):
        url (str):
        display_name (None | str):
        active (bool):
        failure_count (int):
        last_delivery_at (int | None):
        last_failure_at (int | None):
        created_at (int):
        created_by_pubkey (str):
        subscription_count (int):
    """

    id: str
    url: str
    display_name: None | str
    active: bool
    failure_count: int
    last_delivery_at: int | None
    last_failure_at: int | None
    created_at: int
    created_by_pubkey: str
    subscription_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        url = self.url

        display_name: None | str
        display_name = self.display_name

        active = self.active

        failure_count = self.failure_count

        last_delivery_at: int | None
        last_delivery_at = self.last_delivery_at

        last_failure_at: int | None
        last_failure_at = self.last_failure_at

        created_at = self.created_at

        created_by_pubkey = self.created_by_pubkey

        subscription_count = self.subscription_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "url": url,
                "display_name": display_name,
                "active": active,
                "failure_count": failure_count,
                "last_delivery_at": last_delivery_at,
                "last_failure_at": last_failure_at,
                "created_at": created_at,
                "created_by_pubkey": created_by_pubkey,
                "subscription_count": subscription_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        url = d.pop("url")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        active = d.pop("active")

        failure_count = d.pop("failure_count")

        def _parse_last_delivery_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_delivery_at = _parse_last_delivery_at(d.pop("last_delivery_at"))

        def _parse_last_failure_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        last_failure_at = _parse_last_failure_at(d.pop("last_failure_at"))

        created_at = d.pop("created_at")

        created_by_pubkey = d.pop("created_by_pubkey")

        subscription_count = d.pop("subscription_count")

        outgoing_webhook = cls(
            id=id,
            url=url,
            display_name=display_name,
            active=active,
            failure_count=failure_count,
            last_delivery_at=last_delivery_at,
            last_failure_at=last_failure_at,
            created_at=created_at,
            created_by_pubkey=created_by_pubkey,
            subscription_count=subscription_count,
        )

        outgoing_webhook.additional_properties = d
        return outgoing_webhook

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
