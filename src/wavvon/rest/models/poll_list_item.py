from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.poll_list_option import PollListOption


T = TypeVar("T", bound="PollListItem")


@_attrs_define
class PollListItem:
    """
    Attributes:
        id (str):
        channel_id (str):
        question (str):
        options (list[PollListOption]):
        total_votes (int):
        created_by (str):
        created_at (int):
        ends_at (int | None):
        is_deleted (bool):
    """

    id: str
    channel_id: str
    question: str
    options: list[PollListOption]
    total_votes: int
    created_by: str
    created_at: int
    ends_at: int | None
    is_deleted: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        channel_id = self.channel_id

        question = self.question

        options = []
        for options_item_data in self.options:
            options_item = options_item_data.to_dict()
            options.append(options_item)

        total_votes = self.total_votes

        created_by = self.created_by

        created_at = self.created_at

        ends_at: int | None
        ends_at = self.ends_at

        is_deleted = self.is_deleted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel_id": channel_id,
                "question": question,
                "options": options,
                "total_votes": total_votes,
                "created_by": created_by,
                "created_at": created_at,
                "ends_at": ends_at,
                "is_deleted": is_deleted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.poll_list_option import PollListOption

        d = dict(src_dict)
        id = d.pop("id")

        channel_id = d.pop("channel_id")

        question = d.pop("question")

        options = []
        _options = d.pop("options")
        for options_item_data in _options:
            options_item = PollListOption.from_dict(options_item_data)

            options.append(options_item)

        total_votes = d.pop("total_votes")

        created_by = d.pop("created_by")

        created_at = d.pop("created_at")

        def _parse_ends_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        ends_at = _parse_ends_at(d.pop("ends_at"))

        is_deleted = d.pop("is_deleted")

        poll_list_item = cls(
            id=id,
            channel_id=channel_id,
            question=question,
            options=options,
            total_votes=total_votes,
            created_by=created_by,
            created_at=created_at,
            ends_at=ends_at,
            is_deleted=is_deleted,
        )

        poll_list_item.additional_properties = d
        return poll_list_item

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
