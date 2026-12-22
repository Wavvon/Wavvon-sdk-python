from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.rsvp_federation_event_body_status import RsvpFederationEventBodyStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="RsvpFederationEventBody")


@_attrs_define
class RsvpFederationEventBody:
    """
    Attributes:
        voter_pubkey (str): The remote user the calling hub asserts
        status (RsvpFederationEventBodyStatus):
        slot_id (str | Unset):
    """

    voter_pubkey: str
    status: RsvpFederationEventBodyStatus
    slot_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        voter_pubkey = self.voter_pubkey

        status = self.status.value

        slot_id = self.slot_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "voter_pubkey": voter_pubkey,
                "status": status,
            }
        )
        if slot_id is not UNSET:
            field_dict["slot_id"] = slot_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        voter_pubkey = d.pop("voter_pubkey")

        status = RsvpFederationEventBodyStatus(d.pop("status"))

        slot_id = d.pop("slot_id", UNSET)

        rsvp_federation_event_body = cls(
            voter_pubkey=voter_pubkey,
            status=status,
            slot_id=slot_id,
        )

        rsvp_federation_event_body.additional_properties = d
        return rsvp_federation_event_body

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
