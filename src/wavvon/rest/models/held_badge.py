from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.badge_payload import BadgePayload


T = TypeVar("T", bound="HeldBadge")


@_attrs_define
class HeldBadge:
    """A badge this hub accepted from another.

    Attributes:
        id (str):
        issuer_pubkey (str):
        issuer_url (str):
        label (str):
        payload (BadgePayload): Canonical badge payload signed by the issuing hub.
        accepted_at (int):
        issuer_name (None | str | Unset): The issuing hub's name as it sent it with the offer; null when it did not.
            Capability `links.names`.
    """

    id: str
    issuer_pubkey: str
    issuer_url: str
    label: str
    payload: BadgePayload
    accepted_at: int
    issuer_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        issuer_pubkey = self.issuer_pubkey

        issuer_url = self.issuer_url

        label = self.label

        payload = self.payload.to_dict()

        accepted_at = self.accepted_at

        issuer_name: None | str | Unset
        if isinstance(self.issuer_name, Unset):
            issuer_name = UNSET
        else:
            issuer_name = self.issuer_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "issuer_pubkey": issuer_pubkey,
                "issuer_url": issuer_url,
                "label": label,
                "payload": payload,
                "accepted_at": accepted_at,
            }
        )
        if issuer_name is not UNSET:
            field_dict["issuer_name"] = issuer_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.badge_payload import BadgePayload

        d = dict(src_dict)
        id = d.pop("id")

        issuer_pubkey = d.pop("issuer_pubkey")

        issuer_url = d.pop("issuer_url")

        label = d.pop("label")

        payload = BadgePayload.from_dict(d.pop("payload"))

        accepted_at = d.pop("accepted_at")

        def _parse_issuer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issuer_name = _parse_issuer_name(d.pop("issuer_name", UNSET))

        held_badge = cls(
            id=id,
            issuer_pubkey=issuer_pubkey,
            issuer_url=issuer_url,
            label=label,
            payload=payload,
            accepted_at=accepted_at,
            issuer_name=issuer_name,
        )

        held_badge.additional_properties = d
        return held_badge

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
