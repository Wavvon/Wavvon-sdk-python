from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audit_log_entry_payload import AuditLogEntryPayload


T = TypeVar("T", bound="AuditLogEntry")


@_attrs_define
class AuditLogEntry:
    """
    Attributes:
        seq (int):
        event_type (str):
        at (int):
        actor_pubkey (None | str):
        target_pubkey (None | str):
        channel_id (None | str):
        payload (AuditLogEntryPayload):
        origin_hub_pubkey (str | Unset): Present on an entry by a visitor from an allied hub: the hub they acted from.
    """

    seq: int
    event_type: str
    at: int
    actor_pubkey: None | str
    target_pubkey: None | str
    channel_id: None | str
    payload: AuditLogEntryPayload
    origin_hub_pubkey: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        seq = self.seq

        event_type = self.event_type

        at = self.at

        actor_pubkey: None | str
        actor_pubkey = self.actor_pubkey

        target_pubkey: None | str
        target_pubkey = self.target_pubkey

        channel_id: None | str
        channel_id = self.channel_id

        payload = self.payload.to_dict()

        origin_hub_pubkey = self.origin_hub_pubkey

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "seq": seq,
                "event_type": event_type,
                "at": at,
                "actor_pubkey": actor_pubkey,
                "target_pubkey": target_pubkey,
                "channel_id": channel_id,
                "payload": payload,
            }
        )
        if origin_hub_pubkey is not UNSET:
            field_dict["origin_hub_pubkey"] = origin_hub_pubkey

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.audit_log_entry_payload import AuditLogEntryPayload

        d = dict(src_dict)
        seq = d.pop("seq")

        event_type = d.pop("event_type")

        at = d.pop("at")

        def _parse_actor_pubkey(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actor_pubkey = _parse_actor_pubkey(d.pop("actor_pubkey"))

        def _parse_target_pubkey(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target_pubkey = _parse_target_pubkey(d.pop("target_pubkey"))

        def _parse_channel_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel_id = _parse_channel_id(d.pop("channel_id"))

        payload = AuditLogEntryPayload.from_dict(d.pop("payload"))

        origin_hub_pubkey = d.pop("origin_hub_pubkey", UNSET)

        audit_log_entry = cls(
            seq=seq,
            event_type=event_type,
            at=at,
            actor_pubkey=actor_pubkey,
            target_pubkey=target_pubkey,
            channel_id=channel_id,
            payload=payload,
            origin_hub_pubkey=origin_hub_pubkey,
        )

        audit_log_entry.additional_properties = d
        return audit_log_entry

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
