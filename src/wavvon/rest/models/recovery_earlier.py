from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.home_hub_list import HomeHubList
    from ..models.recovery_policy import RecoveryPolicy


T = TypeVar("T", bound="RecoveryEarlier")


@_attrs_define
class RecoveryEarlier:
    """A policy a recovery may still start from after a change, with every guardian proven.

    Attributes:
        based_on_seq (int): The control sequence the recovery request and its record extend.
        policy (RecoveryPolicy): What the user chose and signed (wire-format.md, `wavvon/recovery-policy/v1`). Highest
            `sequence` wins.
        home_hubs (HomeHubList): Signed by the controller key (wire-format.md).
        until (int): Unix seconds. A request must be opened before this; one opened in time runs to its own end.
    """

    based_on_seq: int
    policy: RecoveryPolicy
    home_hubs: HomeHubList
    until: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        based_on_seq = self.based_on_seq

        policy = self.policy.to_dict()

        home_hubs = self.home_hubs.to_dict()

        until = self.until

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "based_on_seq": based_on_seq,
                "policy": policy,
                "home_hubs": home_hubs,
                "until": until,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.home_hub_list import HomeHubList
        from ..models.recovery_policy import RecoveryPolicy

        d = dict(src_dict)
        based_on_seq = d.pop("based_on_seq")

        policy = RecoveryPolicy.from_dict(d.pop("policy"))

        home_hubs = HomeHubList.from_dict(d.pop("home_hubs"))

        until = d.pop("until")

        recovery_earlier = cls(
            based_on_seq=based_on_seq,
            policy=policy,
            home_hubs=home_hubs,
            until=until,
        )

        recovery_earlier.additional_properties = d
        return recovery_earlier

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
