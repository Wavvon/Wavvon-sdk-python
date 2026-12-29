from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.survey_question import SurveyQuestion


T = TypeVar("T", bound="Survey")


@_attrs_define
class Survey:
    """The onboarding survey, or the join application, as the person answering it sees it.

    Attributes:
        id (str):
        questions (list[SurveyQuestion]):
        answered (bool | Unset): Whether the caller has already answered; only on the survey of hubs advertising
            `survey.answered`.
    """

    id: str
    questions: list[SurveyQuestion]
    answered: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        questions = []
        for questions_item_data in self.questions:
            questions_item = questions_item_data.to_dict()
            questions.append(questions_item)

        answered = self.answered

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "questions": questions,
            }
        )
        if answered is not UNSET:
            field_dict["answered"] = answered

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.survey_question import SurveyQuestion

        d = dict(src_dict)
        id = d.pop("id")

        questions = []
        _questions = d.pop("questions")
        for questions_item_data in _questions:
            questions_item = SurveyQuestion.from_dict(questions_item_data)

            questions.append(questions_item)

        answered = d.pop("answered", UNSET)

        survey = cls(
            id=id,
            questions=questions,
            answered=answered,
        )

        survey.additional_properties = d
        return survey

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
