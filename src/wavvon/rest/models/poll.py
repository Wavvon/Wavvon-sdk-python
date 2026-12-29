from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.poll_option import PollOption


T = TypeVar("T", bound="Poll")


@_attrs_define
class Poll:
    """
    Attributes:
        id (str):
        channel_id (str):
        creator_pubkey (str):
        question (str):
        options (list[PollOption] | str): A poll's options as a list. A hub before 0.13 sends the same list JSON-encoded
            as a string; read both (Wavvon-server#718).
        ends_at (int | None):
        max_choices (int):
        created_at (int):
    """

    id: str
    channel_id: str
    creator_pubkey: str
    question: str
    options: list[PollOption] | str
    ends_at: int | None
    max_choices: int
    created_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        channel_id = self.channel_id

        creator_pubkey = self.creator_pubkey

        question = self.question

        options: list[dict[str, Any]] | str
        if isinstance(self.options, list):
            options = []
            for componentsschemas_poll_options_type_0_item_data in self.options:
                componentsschemas_poll_options_type_0_item = (
                    componentsschemas_poll_options_type_0_item_data.to_dict()
                )
                options.append(componentsschemas_poll_options_type_0_item)

        else:
            options = self.options

        ends_at: int | None
        ends_at = self.ends_at

        max_choices = self.max_choices

        created_at = self.created_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel_id": channel_id,
                "creator_pubkey": creator_pubkey,
                "question": question,
                "options": options,
                "ends_at": ends_at,
                "max_choices": max_choices,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.poll_option import PollOption

        d = dict(src_dict)
        id = d.pop("id")

        channel_id = d.pop("channel_id")

        creator_pubkey = d.pop("creator_pubkey")

        question = d.pop("question")

        def _parse_options(data: object) -> list[PollOption] | str:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemas_poll_options_type_0 = []
                _componentsschemas_poll_options_type_0 = data
                for (
                    componentsschemas_poll_options_type_0_item_data
                ) in _componentsschemas_poll_options_type_0:
                    componentsschemas_poll_options_type_0_item = PollOption.from_dict(
                        componentsschemas_poll_options_type_0_item_data
                    )

                    componentsschemas_poll_options_type_0.append(
                        componentsschemas_poll_options_type_0_item
                    )

                return componentsschemas_poll_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PollOption] | str, data)

        options = _parse_options(d.pop("options"))

        def _parse_ends_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        ends_at = _parse_ends_at(d.pop("ends_at"))

        max_choices = d.pop("max_choices")

        created_at = d.pop("created_at")

        poll = cls(
            id=id,
            channel_id=channel_id,
            creator_pubkey=creator_pubkey,
            question=question,
            options=options,
            ends_at=ends_at,
            max_choices=max_choices,
            created_at=created_at,
        )

        poll.additional_properties = d
        return poll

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
