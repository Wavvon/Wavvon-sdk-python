from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invite_client_kind import InviteClientKind

T = TypeVar("T", bound="InviteClient")


@_attrs_define
class InviteClient:
    """
    Attributes:
        id (str):
        name (str):
        address (str): The client's http(s) address for a `web` entry; empty for an `app` entry.
        kind (InviteClientKind): `web` opens `<address>?invite=<the full invite link>`. `app` opens the
            `wavvon://<hub>/<code>` form of the link in an installed client.
        recommended (bool):
        position (int): Order the admin gave, from 0.
    """

    id: str
    name: str
    address: str
    kind: InviteClientKind
    recommended: bool
    position: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        address = self.address

        kind = self.kind.value

        recommended = self.recommended

        position = self.position

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "address": address,
                "kind": kind,
                "recommended": recommended,
                "position": position,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        address = d.pop("address")

        kind = InviteClientKind(d.pop("kind"))

        recommended = d.pop("recommended")

        position = d.pop("position")

        invite_client = cls(
            id=id,
            name=name,
            address=address,
            kind=kind,
            recommended=recommended,
            position=position,
        )

        invite_client.additional_properties = d
        return invite_client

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
