from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.survey_response_answer import SurveyResponseAnswer


T = TypeVar("T", bound="SurveyResponse")


@_attrs_define
class SurveyResponse:
    """
    Attributes:
        response_id (str):
        pubkey (str):
        display_name (None | str):
        submitted_at (int):
        answers (list[SurveyResponseAnswer]):
    """

    response_id: str
    pubkey: str
    display_name: None | str
    submitted_at: int
    answers: list[SurveyResponseAnswer]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        response_id = self.response_id

        pubkey = self.pubkey

        display_name: None | str
        display_name = self.display_name

        submitted_at = self.submitted_at

        answers = []
        for answers_item_data in self.answers:
            answers_item = answers_item_data.to_dict()
            answers.append(answers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "response_id": response_id,
                "pubkey": pubkey,
                "display_name": display_name,
                "submitted_at": submitted_at,
                "answers": answers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.survey_response_answer import SurveyResponseAnswer

        d = dict(src_dict)
        response_id = d.pop("response_id")

        pubkey = d.pop("pubkey")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        submitted_at = d.pop("submitted_at")

        answers = []
        _answers = d.pop("answers")
        for answers_item_data in _answers:
            answers_item = SurveyResponseAnswer.from_dict(answers_item_data)

            answers.append(answers_item)

        survey_response = cls(
            response_id=response_id,
            pubkey=pubkey,
            display_name=display_name,
            submitted_at=submitted_at,
            answers=answers,
        )

        survey_response.additional_properties = d
        return survey_response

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
