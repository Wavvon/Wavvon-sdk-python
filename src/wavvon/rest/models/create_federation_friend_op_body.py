from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_federation_friend_op_body_kind import (
    CreateFederationFriendOpBodyKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateFederationFriendOpBody")


@_attrs_define
class CreateFederationFriendOpBody:
    """
    Attributes:
        kind (CreateFederationFriendOpBodyKind):
        requester (str):
        target (str):
        actor_hub_url (str):
        created_at (int):
        requester_name (None | str | Unset):
        target_name (None | str | Unset):
    """

    kind: CreateFederationFriendOpBodyKind
    requester: str
    target: str
    actor_hub_url: str
    created_at: int
    requester_name: None | str | Unset = UNSET
    target_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        requester = self.requester

        target = self.target

        actor_hub_url = self.actor_hub_url

        created_at = self.created_at

        requester_name: None | str | Unset
        if isinstance(self.requester_name, Unset):
            requester_name = UNSET
        else:
            requester_name = self.requester_name

        target_name: None | str | Unset
        if isinstance(self.target_name, Unset):
            target_name = UNSET
        else:
            target_name = self.target_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "requester": requester,
                "target": target,
                "actor_hub_url": actor_hub_url,
                "created_at": created_at,
            }
        )
        if requester_name is not UNSET:
            field_dict["requester_name"] = requester_name
        if target_name is not UNSET:
            field_dict["target_name"] = target_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = CreateFederationFriendOpBodyKind(d.pop("kind"))

        requester = d.pop("requester")

        target = d.pop("target")

        actor_hub_url = d.pop("actor_hub_url")

        created_at = d.pop("created_at")

        def _parse_requester_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        requester_name = _parse_requester_name(d.pop("requester_name", UNSET))

        def _parse_target_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        target_name = _parse_target_name(d.pop("target_name", UNSET))

        create_federation_friend_op_body = cls(
            kind=kind,
            requester=requester,
            target=target,
            actor_hub_url=actor_hub_url,
            created_at=created_at,
            requester_name=requester_name,
            target_name=target_name,
        )

        create_federation_friend_op_body.additional_properties = d
        return create_federation_friend_op_body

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
