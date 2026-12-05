from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.crest_level import CrestLevel


T = TypeVar("T", bound="Crest")


@_attrs_define
class Crest:
    """
    Attributes:
        enabled (bool):
        hub_name (str):
        hub_public_key (str):
        badge_id (None | str):
        show_join_button (bool): Whether the hub card opened from a crest invites to join.
        levels (list[CrestLevel]):
        member_count_approx (int | Unset): On GET /crest of a hub giving a crest: members, rounded down to ten. For the
            hub card.
        online_count (int | Unset): On GET /crest of a hub giving a crest: connected members, not counting invisible
            ones.
    """

    enabled: bool
    hub_name: str
    hub_public_key: str
    badge_id: None | str
    show_join_button: bool
    levels: list[CrestLevel]
    member_count_approx: int | Unset = UNSET
    online_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        hub_name = self.hub_name

        hub_public_key = self.hub_public_key

        badge_id: None | str
        badge_id = self.badge_id

        show_join_button = self.show_join_button

        levels = []
        for levels_item_data in self.levels:
            levels_item = levels_item_data.to_dict()
            levels.append(levels_item)

        member_count_approx = self.member_count_approx

        online_count = self.online_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "hub_name": hub_name,
                "hub_public_key": hub_public_key,
                "badge_id": badge_id,
                "show_join_button": show_join_button,
                "levels": levels,
            }
        )
        if member_count_approx is not UNSET:
            field_dict["member_count_approx"] = member_count_approx
        if online_count is not UNSET:
            field_dict["online_count"] = online_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.crest_level import CrestLevel

        d = dict(src_dict)
        enabled = d.pop("enabled")

        hub_name = d.pop("hub_name")

        hub_public_key = d.pop("hub_public_key")

        def _parse_badge_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        badge_id = _parse_badge_id(d.pop("badge_id"))

        show_join_button = d.pop("show_join_button")

        levels = []
        _levels = d.pop("levels")
        for levels_item_data in _levels:
            levels_item = CrestLevel.from_dict(levels_item_data)

            levels.append(levels_item)

        member_count_approx = d.pop("member_count_approx", UNSET)

        online_count = d.pop("online_count", UNSET)

        crest = cls(
            enabled=enabled,
            hub_name=hub_name,
            hub_public_key=hub_public_key,
            badge_id=badge_id,
            show_join_button=show_join_button,
            levels=levels,
            member_count_approx=member_count_approx,
            online_count=online_count,
        )

        crest.additional_properties = d
        return crest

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
