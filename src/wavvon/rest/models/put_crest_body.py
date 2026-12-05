from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.put_crest_body_levels_item import PutCrestBodyLevelsItem


T = TypeVar("T", bound="PutCrestBody")


@_attrs_define
class PutCrestBody:
    """
    Attributes:
        enabled (bool):
        levels (list[PutCrestBodyLevelsItem]):
        badge_id (None | str | Unset):
        show_join_button (bool | Unset):  Default: True.
    """

    enabled: bool
    levels: list[PutCrestBodyLevelsItem]
    badge_id: None | str | Unset = UNSET
    show_join_button: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        levels = []
        for levels_item_data in self.levels:
            levels_item = levels_item_data.to_dict()
            levels.append(levels_item)

        badge_id: None | str | Unset
        if isinstance(self.badge_id, Unset):
            badge_id = UNSET
        else:
            badge_id = self.badge_id

        show_join_button = self.show_join_button

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "levels": levels,
            }
        )
        if badge_id is not UNSET:
            field_dict["badge_id"] = badge_id
        if show_join_button is not UNSET:
            field_dict["show_join_button"] = show_join_button

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.put_crest_body_levels_item import PutCrestBodyLevelsItem

        d = dict(src_dict)
        enabled = d.pop("enabled")

        levels = []
        _levels = d.pop("levels")
        for levels_item_data in _levels:
            levels_item = PutCrestBodyLevelsItem.from_dict(levels_item_data)

            levels.append(levels_item)

        def _parse_badge_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        badge_id = _parse_badge_id(d.pop("badge_id", UNSET))

        show_join_button = d.pop("show_join_button", UNSET)

        put_crest_body = cls(
            enabled=enabled,
            levels=levels,
            badge_id=badge_id,
            show_join_button=show_join_button,
        )

        put_crest_body.additional_properties = d
        return put_crest_body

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
