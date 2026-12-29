from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SurveyResponseAnswer")


@_attrs_define
class SurveyResponseAnswer:
    """
    Attributes:
        question_id (str):
        prompt (str):
        choice_label (None | str):
        text_answer (None | str):
        checked (bool | Unset): On `consent` questions only.
    """

    question_id: str
    prompt: str
    choice_label: None | str
    text_answer: None | str
    checked: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        question_id = self.question_id

        prompt = self.prompt

        choice_label: None | str
        choice_label = self.choice_label

        text_answer: None | str
        text_answer = self.text_answer

        checked = self.checked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "question_id": question_id,
                "prompt": prompt,
                "choice_label": choice_label,
                "text_answer": text_answer,
            }
        )
        if checked is not UNSET:
            field_dict["checked"] = checked

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        question_id = d.pop("question_id")

        prompt = d.pop("prompt")

        def _parse_choice_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        choice_label = _parse_choice_label(d.pop("choice_label"))

        def _parse_text_answer(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        text_answer = _parse_text_answer(d.pop("text_answer"))

        checked = d.pop("checked", UNSET)

        survey_response_answer = cls(
            question_id=question_id,
            prompt=prompt,
            choice_label=choice_label,
            text_answer=text_answer,
            checked=checked,
        )

        survey_response_answer.additional_properties = d
        return survey_response_answer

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
