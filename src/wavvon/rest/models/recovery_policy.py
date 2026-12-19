from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.recovery_policy_factors_item import RecoveryPolicyFactorsItem
    from ..models.recovery_policy_home_hubs_item import RecoveryPolicyHomeHubsItem


T = TypeVar("T", bound="RecoveryPolicy")


@_attrs_define
class RecoveryPolicy:
    """What the user chose and signed (wire-format.md, `wavvon/recovery-policy/v1`). Highest `sequence` wins.

    Attributes:
        identity_id (str):
        control_seq (int):
        sequence (int):
        threshold (int):
        wait_seconds (int):
        home_hubs (list[RecoveryPolicyHomeHubsItem]):
        factors (list[RecoveryPolicyFactorsItem]):
        issued_at (int):
        signature (str):
    """

    identity_id: str
    control_seq: int
    sequence: int
    threshold: int
    wait_seconds: int
    home_hubs: list[RecoveryPolicyHomeHubsItem]
    factors: list[RecoveryPolicyFactorsItem]
    issued_at: int
    signature: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        identity_id = self.identity_id

        control_seq = self.control_seq

        sequence = self.sequence

        threshold = self.threshold

        wait_seconds = self.wait_seconds

        home_hubs = []
        for home_hubs_item_data in self.home_hubs:
            home_hubs_item = home_hubs_item_data.to_dict()
            home_hubs.append(home_hubs_item)

        factors = []
        for factors_item_data in self.factors:
            factors_item = factors_item_data.to_dict()
            factors.append(factors_item)

        issued_at = self.issued_at

        signature = self.signature

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "identity_id": identity_id,
                "control_seq": control_seq,
                "sequence": sequence,
                "threshold": threshold,
                "wait_seconds": wait_seconds,
                "home_hubs": home_hubs,
                "factors": factors,
                "issued_at": issued_at,
                "signature": signature,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recovery_policy_factors_item import RecoveryPolicyFactorsItem
        from ..models.recovery_policy_home_hubs_item import RecoveryPolicyHomeHubsItem

        d = dict(src_dict)
        identity_id = d.pop("identity_id")

        control_seq = d.pop("control_seq")

        sequence = d.pop("sequence")

        threshold = d.pop("threshold")

        wait_seconds = d.pop("wait_seconds")

        home_hubs = []
        _home_hubs = d.pop("home_hubs")
        for home_hubs_item_data in _home_hubs:
            home_hubs_item = RecoveryPolicyHomeHubsItem.from_dict(home_hubs_item_data)

            home_hubs.append(home_hubs_item)

        factors = []
        _factors = d.pop("factors")
        for factors_item_data in _factors:
            factors_item = RecoveryPolicyFactorsItem.from_dict(factors_item_data)

            factors.append(factors_item)

        issued_at = d.pop("issued_at")

        signature = d.pop("signature")

        recovery_policy = cls(
            identity_id=identity_id,
            control_seq=control_seq,
            sequence=sequence,
            threshold=threshold,
            wait_seconds=wait_seconds,
            home_hubs=home_hubs,
            factors=factors,
            issued_at=issued_at,
            signature=signature,
        )

        recovery_policy.additional_properties = d
        return recovery_policy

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
