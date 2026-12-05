from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.crest_policy_policy import CrestPolicyPolicy
from ..types import UNSET, Unset

T = TypeVar("T", bound="CrestPolicy")


@_attrs_define
class CrestPolicy:
    """
    Attributes:
        policy (CrestPolicyPolicy):
        blocklist (list[str] | Unset):
    """

    policy: CrestPolicyPolicy
    blocklist: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy = self.policy.value

        blocklist: list[str] | Unset = UNSET
        if not isinstance(self.blocklist, Unset):
            blocklist = self.blocklist

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "policy": policy,
            }
        )
        if blocklist is not UNSET:
            field_dict["blocklist"] = blocklist

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        policy = CrestPolicyPolicy(d.pop("policy"))

        blocklist = cast(list[str], d.pop("blocklist", UNSET))

        crest_policy = cls(
            policy=policy,
            blocklist=blocklist,
        )

        crest_policy.additional_properties = d
        return crest_policy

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
