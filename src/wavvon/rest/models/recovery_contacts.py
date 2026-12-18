from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.recovery_contact import RecoveryContact


T = TypeVar("T", bound="RecoveryContacts")


@_attrs_define
class RecoveryContacts:
    """
    Attributes:
        owner_pubkey (str):
        contacts (list[RecoveryContact]):
        threshold (int):
    """

    owner_pubkey: str
    contacts: list[RecoveryContact]
    threshold: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        owner_pubkey = self.owner_pubkey

        contacts = []
        for contacts_item_data in self.contacts:
            contacts_item = contacts_item_data.to_dict()
            contacts.append(contacts_item)

        threshold = self.threshold

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "owner_pubkey": owner_pubkey,
                "contacts": contacts,
                "threshold": threshold,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recovery_contact import RecoveryContact

        d = dict(src_dict)
        owner_pubkey = d.pop("owner_pubkey")

        contacts = []
        _contacts = d.pop("contacts")
        for contacts_item_data in _contacts:
            contacts_item = RecoveryContact.from_dict(contacts_item_data)

            contacts.append(contacts_item)

        threshold = d.pop("threshold")

        recovery_contacts = cls(
            owner_pubkey=owner_pubkey,
            contacts=contacts,
            threshold=threshold,
        )

        recovery_contacts.additional_properties = d
        return recovery_contacts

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
