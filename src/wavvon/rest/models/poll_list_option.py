from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PollListOption")


@_attrs_define
class PollListOption:
    """
    Attributes:
        id (str):
        text (str):
        vote_count (int):
        voted (bool): The caller voted for it.
    """

    id: str
    text: str
    vote_count: int
    voted: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        text = self.text

        vote_count = self.vote_count

        voted = self.voted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "text": text,
                "vote_count": vote_count,
                "voted": voted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        text = d.pop("text")

        vote_count = d.pop("vote_count")

        voted = d.pop("voted")

        poll_list_option = cls(
            id=id,
            text=text,
            vote_count=vote_count,
            voted=voted,
        )

        poll_list_option.additional_properties = d
        return poll_list_option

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
