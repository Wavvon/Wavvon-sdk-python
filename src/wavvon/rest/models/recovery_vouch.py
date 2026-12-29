from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RecoveryVouch")


@_attrs_define
class RecoveryVouch:
    """A home hub's visible vouch (`wavvon/recovery-vouch/v1`), signed by the hub key.

    Attributes:
        hub_pubkey (str):
        request_hash (str):
        factor_ids (list[str]):
        opened_at (int):
        vouched_at (int):
        signature (str):
    """

    hub_pubkey: str
    request_hash: str
    factor_ids: list[str]
    opened_at: int
    vouched_at: int
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hub_pubkey = self.hub_pubkey

        request_hash = self.request_hash

        factor_ids = self.factor_ids

        opened_at = self.opened_at

        vouched_at = self.vouched_at

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hub_pubkey": hub_pubkey,
                "request_hash": request_hash,
                "factor_ids": factor_ids,
                "opened_at": opened_at,
                "vouched_at": vouched_at,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        hub_pubkey = d.pop("hub_pubkey")

        request_hash = d.pop("request_hash")

        factor_ids = cast(list[str], d.pop("factor_ids"))

        opened_at = d.pop("opened_at")

        vouched_at = d.pop("vouched_at")

        signature = d.pop("signature")

        recovery_vouch = cls(
            hub_pubkey=hub_pubkey,
            request_hash=request_hash,
            factor_ids=factor_ids,
            opened_at=opened_at,
            vouched_at=vouched_at,
            signature=signature,
        )

        recovery_vouch.additional_properties = d
        return recovery_vouch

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
