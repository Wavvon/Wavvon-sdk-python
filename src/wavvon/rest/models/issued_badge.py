from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.badge_payload import BadgePayload


T = TypeVar("T", bound="IssuedBadge")


@_attrs_define
class IssuedBadge:
    """A badge this hub gave to another.

    Attributes:
        id (str):
        recipient_hub_url (str):
        recipient_hub_pubkey (str):
        label (str):
        payload (BadgePayload): Canonical badge payload signed by the issuing hub.
        issued_at (int):
        expires_at (int | None):
    """

    id: str
    recipient_hub_url: str
    recipient_hub_pubkey: str
    label: str
    payload: BadgePayload
    issued_at: int
    expires_at: int | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        recipient_hub_url = self.recipient_hub_url

        recipient_hub_pubkey = self.recipient_hub_pubkey

        label = self.label

        payload = self.payload.to_dict()

        issued_at = self.issued_at

        expires_at: int | None
        expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "recipient_hub_url": recipient_hub_url,
                "recipient_hub_pubkey": recipient_hub_pubkey,
                "label": label,
                "payload": payload,
                "issued_at": issued_at,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.badge_payload import BadgePayload

        d = dict(src_dict)
        id = d.pop("id")

        recipient_hub_url = d.pop("recipient_hub_url")

        recipient_hub_pubkey = d.pop("recipient_hub_pubkey")

        label = d.pop("label")

        payload = BadgePayload.from_dict(d.pop("payload"))

        issued_at = d.pop("issued_at")

        def _parse_expires_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        issued_badge = cls(
            id=id,
            recipient_hub_url=recipient_hub_url,
            recipient_hub_pubkey=recipient_hub_pubkey,
            label=label,
            payload=payload,
            issued_at=issued_at,
            expires_at=expires_at,
        )

        issued_badge.additional_properties = d
        return issued_badge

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
