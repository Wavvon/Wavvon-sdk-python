from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.update_invite_client_body_kind import UpdateInviteClientBodyKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateInviteClientBody")


@_attrs_define
class UpdateInviteClientBody:
    """
    Attributes:
        name (str | Unset):
        kind (UpdateInviteClientBodyKind | Unset):
        address (str | Unset):
        recommended (bool | Unset):
    """

    name: str | Unset = UNSET
    kind: UpdateInviteClientBodyKind | Unset = UNSET
    address: str | Unset = UNSET
    recommended: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        address = self.address

        recommended = self.recommended

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if kind is not UNSET:
            field_dict["kind"] = kind
        if address is not UNSET:
            field_dict["address"] = address
        if recommended is not UNSET:
            field_dict["recommended"] = recommended

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: UpdateInviteClientBodyKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = UpdateInviteClientBodyKind(_kind)

        address = d.pop("address", UNSET)

        recommended = d.pop("recommended", UNSET)

        update_invite_client_body = cls(
            name=name,
            kind=kind,
            address=address,
            recommended=recommended,
        )

        update_invite_client_body.additional_properties = d
        return update_invite_client_body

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
