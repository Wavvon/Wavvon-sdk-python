from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.factor_proof import FactorProof
    from ..models.recovery_request import RecoveryRequest
    from ..models.recovery_vouch import RecoveryVouch


T = TypeVar("T", bound="RecoveryRequestView")


@_attrs_define
class RecoveryRequestView:
    """
    Attributes:
        request (RecoveryRequest): Signed by the new controller key (wire-format.md, `wavvon/recovery-request/v2`).
        request_hash (str):
        state (str): Known values: `open`, `cancelled`, `void`, `completed`, `expired`. A newer hub may add a value:
            read an unknown one as not open.
        locked (bool): Every guardian is proven: nobody can cancel it any more. Never true for a policy with one
            guardian, or one whose guardians a single home hub could all prove.
        threshold (int): How many guardians this request needs: the policy's K, or all of them when `earlier`.
        factor_count (int):
        wait_seconds (int):
        proven_factor_ids (list[str]):
        webauthn_challenge (str): SHA-256 of the request signing bytes, lowercase hex: the challenge a passkey ceremony
            signs.
        cancellable (bool | Unset): The master may still cancel it (capability `recovery.simple`). Absent on older hubs,
            where it is neither `locked` nor `earlier`.
        earlier (bool | Unset): The request starts from a policy that was replaced since (capability
            `recovery.anchored`): every guardian is needed. Absent on older hubs.
        clock_started_at (int | None | Unset): Null until the running hub has announced the request.
        wait_ends_at (int | None | Unset):
        expires_at (int | None | Unset): Fourteen days after the wait ends.
        vouch (None | RecoveryVouch | Unset):
        proofs (list[FactorProof] | None | Unset): What the recovering device puts in its recovery record's evidence.
            Present once vouched.
    """

    request: RecoveryRequest
    request_hash: str
    state: str
    locked: bool
    threshold: int
    factor_count: int
    wait_seconds: int
    proven_factor_ids: list[str]
    webauthn_challenge: str
    cancellable: bool | Unset = UNSET
    earlier: bool | Unset = UNSET
    clock_started_at: int | None | Unset = UNSET
    wait_ends_at: int | None | Unset = UNSET
    expires_at: int | None | Unset = UNSET
    vouch: None | RecoveryVouch | Unset = UNSET
    proofs: list[FactorProof] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.recovery_vouch import RecoveryVouch

        request = self.request.to_dict()

        request_hash = self.request_hash

        state = self.state

        locked = self.locked

        threshold = self.threshold

        factor_count = self.factor_count

        wait_seconds = self.wait_seconds

        proven_factor_ids = self.proven_factor_ids

        webauthn_challenge = self.webauthn_challenge

        cancellable = self.cancellable

        earlier = self.earlier

        clock_started_at: int | None | Unset
        if isinstance(self.clock_started_at, Unset):
            clock_started_at = UNSET
        else:
            clock_started_at = self.clock_started_at

        wait_ends_at: int | None | Unset
        if isinstance(self.wait_ends_at, Unset):
            wait_ends_at = UNSET
        else:
            wait_ends_at = self.wait_ends_at

        expires_at: int | None | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        else:
            expires_at = self.expires_at

        vouch: dict[str, Any] | None | Unset
        if isinstance(self.vouch, Unset):
            vouch = UNSET
        elif isinstance(self.vouch, RecoveryVouch):
            vouch = self.vouch.to_dict()
        else:
            vouch = self.vouch

        proofs: list[dict[str, Any]] | None | Unset
        if isinstance(self.proofs, Unset):
            proofs = UNSET
        elif isinstance(self.proofs, list):
            proofs = []
            for proofs_type_0_item_data in self.proofs:
                proofs_type_0_item = proofs_type_0_item_data.to_dict()
                proofs.append(proofs_type_0_item)

        else:
            proofs = self.proofs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "request": request,
                "request_hash": request_hash,
                "state": state,
                "locked": locked,
                "threshold": threshold,
                "factor_count": factor_count,
                "wait_seconds": wait_seconds,
                "proven_factor_ids": proven_factor_ids,
                "webauthn_challenge": webauthn_challenge,
            }
        )
        if cancellable is not UNSET:
            field_dict["cancellable"] = cancellable
        if earlier is not UNSET:
            field_dict["earlier"] = earlier
        if clock_started_at is not UNSET:
            field_dict["clock_started_at"] = clock_started_at
        if wait_ends_at is not UNSET:
            field_dict["wait_ends_at"] = wait_ends_at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if vouch is not UNSET:
            field_dict["vouch"] = vouch
        if proofs is not UNSET:
            field_dict["proofs"] = proofs

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.factor_proof import FactorProof
        from ..models.recovery_request import RecoveryRequest
        from ..models.recovery_vouch import RecoveryVouch

        d = dict(src_dict)
        request = RecoveryRequest.from_dict(d.pop("request"))

        request_hash = d.pop("request_hash")

        state = d.pop("state")

        locked = d.pop("locked")

        threshold = d.pop("threshold")

        factor_count = d.pop("factor_count")

        wait_seconds = d.pop("wait_seconds")

        proven_factor_ids = cast(list[str], d.pop("proven_factor_ids"))

        webauthn_challenge = d.pop("webauthn_challenge")

        cancellable = d.pop("cancellable", UNSET)

        earlier = d.pop("earlier", UNSET)

        def _parse_clock_started_at(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        clock_started_at = _parse_clock_started_at(d.pop("clock_started_at", UNSET))

        def _parse_wait_ends_at(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        wait_ends_at = _parse_wait_ends_at(d.pop("wait_ends_at", UNSET))

        def _parse_expires_at(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expires_at", UNSET))

        def _parse_vouch(data: object) -> None | RecoveryVouch | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                vouch_type_1 = RecoveryVouch.from_dict(data)

                return vouch_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecoveryVouch | Unset, data)

        vouch = _parse_vouch(d.pop("vouch", UNSET))

        def _parse_proofs(data: object) -> list[FactorProof] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                proofs_type_0 = []
                _proofs_type_0 = data
                for proofs_type_0_item_data in _proofs_type_0:
                    proofs_type_0_item = FactorProof.from_dict(proofs_type_0_item_data)

                    proofs_type_0.append(proofs_type_0_item)

                return proofs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FactorProof] | None | Unset, data)

        proofs = _parse_proofs(d.pop("proofs", UNSET))

        recovery_request_view = cls(
            request=request,
            request_hash=request_hash,
            state=state,
            locked=locked,
            threshold=threshold,
            factor_count=factor_count,
            wait_seconds=wait_seconds,
            proven_factor_ids=proven_factor_ids,
            webauthn_challenge=webauthn_challenge,
            cancellable=cancellable,
            earlier=earlier,
            clock_started_at=clock_started_at,
            wait_ends_at=wait_ends_at,
            expires_at=expires_at,
            vouch=vouch,
            proofs=proofs,
        )

        recovery_request_view.additional_properties = d
        return recovery_request_view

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
