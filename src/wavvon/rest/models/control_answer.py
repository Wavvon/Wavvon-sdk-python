from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.control_answer_outcome import ControlAnswerOutcome

T = TypeVar("T", bound="ControlAnswer")


@_attrs_define
class ControlAnswer:
    """
    Attributes:
        sequence (int): The control sequence this hub now holds.
        head_hash (str):
        outcome (ControlAnswerOutcome):
    """

    sequence: int
    head_hash: str
    outcome: ControlAnswerOutcome
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        sequence = self.sequence

        head_hash = self.head_hash

        outcome = self.outcome.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sequence": sequence,
                "head_hash": head_hash,
                "outcome": outcome,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sequence = d.pop("sequence")

        head_hash = d.pop("head_hash")

        outcome = ControlAnswerOutcome(d.pop("outcome"))

        control_answer = cls(
            sequence=sequence,
            head_hash=head_hash,
            outcome=outcome,
        )

        control_answer.additional_properties = d
        return control_answer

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
