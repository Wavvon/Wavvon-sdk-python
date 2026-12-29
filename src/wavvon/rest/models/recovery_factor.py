from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecoveryFactor")


@_attrs_define
class RecoveryFactor:
    """One guardian of a recovery policy (identity-recovery-guardians.md). `admin_hub` is the hub key of the hub whose
    admin decides, for `kind: admin` only.

        Attributes:
            factor_id (str):
            kind (str): Known values: `phrase`, `totp`, `passkey`, `friend`, `admin`. A newer hub may add a value: read an
                unknown one as a factor this client cannot prove.
            admin_hub (None | str | Unset):
            public_data (list[str] | Unset):
    """

    factor_id: str
    kind: str
    admin_hub: None | str | Unset = UNSET
    public_data: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        factor_id = self.factor_id

        kind = self.kind

        admin_hub: None | str | Unset
        if isinstance(self.admin_hub, Unset):
            admin_hub = UNSET
        else:
            admin_hub = self.admin_hub

        public_data: list[str] | Unset = UNSET
        if not isinstance(self.public_data, Unset):
            public_data = self.public_data

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "factor_id": factor_id,
                "kind": kind,
            }
        )
        if admin_hub is not UNSET:
            field_dict["admin_hub"] = admin_hub
        if public_data is not UNSET:
            field_dict["public_data"] = public_data

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        factor_id = d.pop("factor_id")

        kind = d.pop("kind")

        def _parse_admin_hub(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        admin_hub = _parse_admin_hub(d.pop("admin_hub", UNSET))

        public_data = cast(list[str], d.pop("public_data", UNSET))

        recovery_factor = cls(
            factor_id=factor_id,
            kind=kind,
            admin_hub=admin_hub,
            public_data=public_data,
        )

        recovery_factor.additional_properties = d
        return recovery_factor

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
