from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.survey_submit_result_next_state import SurveySubmitResultNextState

T = TypeVar("T", bound="SurveySubmitResult")


@_attrs_define
class SurveySubmitResult:
    """
    Attributes:
        next_state (SurveySubmitResultNextState):
        applied_roles (list[str]): Ids of the roles the answers gave.
    """

    next_state: SurveySubmitResultNextState
    applied_roles: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_state = self.next_state.value

        applied_roles = self.applied_roles

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "next_state": next_state,
                "applied_roles": applied_roles,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        next_state = SurveySubmitResultNextState(d.pop("next_state"))

        applied_roles = cast(list[str], d.pop("applied_roles"))

        survey_submit_result = cls(
            next_state=next_state,
            applied_roles=applied_roles,
        )

        survey_submit_result.additional_properties = d
        return survey_submit_result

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
