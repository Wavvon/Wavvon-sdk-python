from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.admin_recovery_decision_decision import AdminRecoveryDecisionDecision

if TYPE_CHECKING:
    from ..models.recovery_request_view import RecoveryRequestView


T = TypeVar("T", bound="AdminRecoveryDecision")


@_attrs_define
class AdminRecoveryDecision:
    """
    Attributes:
        decision (AdminRecoveryDecisionDecision):
        request (None | RecoveryRequestView):
    """

    decision: AdminRecoveryDecisionDecision
    request: None | RecoveryRequestView
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.recovery_request_view import RecoveryRequestView

        decision = self.decision.value

        request: dict[str, Any] | None
        if isinstance(self.request, RecoveryRequestView):
            request = self.request.to_dict()
        else:
            request = self.request

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "decision": decision,
                "request": request,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recovery_request_view import RecoveryRequestView

        d = dict(src_dict)
        decision = AdminRecoveryDecisionDecision(d.pop("decision"))

        def _parse_request(data: object) -> None | RecoveryRequestView:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                request_type_1 = RecoveryRequestView.from_dict(data)

                return request_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecoveryRequestView, data)

        request = _parse_request(d.pop("request"))

        admin_recovery_decision = cls(
            decision=decision,
            request=request,
        )

        admin_recovery_decision.additional_properties = d
        return admin_recovery_decision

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
