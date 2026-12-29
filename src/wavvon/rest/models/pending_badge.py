from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.badge_payload import BadgePayload


T = TypeVar("T", bound="PendingBadge")


@_attrs_define
class PendingBadge:
    """A badge another hub offers this one.

    Attributes:
        id (str):
        from_hub_pubkey (str):
        from_hub_url (str):
        label (str):
        note (None | str):
        payload (BadgePayload): Canonical badge payload signed by the issuing hub.
        created_at (int):
        from_hub_name (None | str | Unset): The issuing hub's name as it sent it with the offer; null when it did not.
            Capability `links.names`.
    """

    id: str
    from_hub_pubkey: str
    from_hub_url: str
    label: str
    note: None | str
    payload: BadgePayload
    created_at: int
    from_hub_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        from_hub_pubkey = self.from_hub_pubkey

        from_hub_url = self.from_hub_url

        label = self.label

        note: None | str
        note = self.note

        payload = self.payload.to_dict()

        created_at = self.created_at

        from_hub_name: None | str | Unset
        if isinstance(self.from_hub_name, Unset):
            from_hub_name = UNSET
        else:
            from_hub_name = self.from_hub_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "from_hub_pubkey": from_hub_pubkey,
                "from_hub_url": from_hub_url,
                "label": label,
                "note": note,
                "payload": payload,
                "created_at": created_at,
            }
        )
        if from_hub_name is not UNSET:
            field_dict["from_hub_name"] = from_hub_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.badge_payload import BadgePayload

        d = dict(src_dict)
        id = d.pop("id")

        from_hub_pubkey = d.pop("from_hub_pubkey")

        from_hub_url = d.pop("from_hub_url")

        label = d.pop("label")

        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))

        payload = BadgePayload.from_dict(d.pop("payload"))

        created_at = d.pop("created_at")

        def _parse_from_hub_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_hub_name = _parse_from_hub_name(d.pop("from_hub_name", UNSET))

        pending_badge = cls(
            id=id,
            from_hub_pubkey=from_hub_pubkey,
            from_hub_url=from_hub_url,
            label=label,
            note=note,
            payload=payload,
            created_at=created_at,
            from_hub_name=from_hub_name,
        )

        pending_badge.additional_properties = d
        return pending_badge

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
