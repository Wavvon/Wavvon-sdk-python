from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.widget_align import WidgetAlign
from ..models.widget_button_place import WidgetButtonPlace
from ..models.widget_density import WidgetDensity
from ..models.widget_mode import WidgetMode
from ..models.widget_order_item import WidgetOrderItem
from ..models.widget_theme import WidgetTheme

T = TypeVar("T", bound="Widget")


@_attrs_define
class Widget:
    """A saved widget, one full configuration.

    Attributes:
        id (str): Ten URL-safe characters; the widget's public address is `/widget/{id}`.
        name (str): For the admin's list only.
        mode (WidgetMode): The online count, names too, or names plus who is in which voice room. A widget that should
            not show is deleted.
        show_banner (bool): The hub card's banner behind the header, if the hub has one.
        avatars (bool):
        max_names (int): Names listed before the page says "+N more".
        voice_rooms (list[str] | None): Null shows every room a plain member could see; otherwise only these channel
            ids, still filtered by that rule.
        invite_code (None | str): The invite the Join button opens; null shows no button.
        button_label (None | str): Null shows "Join".
        online_label (None | str): The word after the online count; null shows "online".
        more_label (None | str): The word after "+N" when names are left out; null shows "more".
        accent (None | str): Button colour; null is the default amber `#d99a2b`.
        theme (WidgetTheme): `auto` follows CSS `prefers-color-scheme`.
        order (list[WidgetOrderItem]): The three parts top to bottom: header (name and online count), who is there, the
            Join button. Each once.
        align (WidgetAlign):
        button_place (WidgetButtonPlace): Under the parts at full width or at its own width, or on the header row beside
            the hub's name (then its place in `order` is ignored).
        density (WidgetDensity): The space around and between the parts.
        note (None | str): The admin's own note on what the widget is for. Returned only here, never by `/widget/{id}`.
        width (int): Frame size the client's embed code uses.
        height (int):
        created_at (int): Unix seconds.
        updated_at (int): Unix seconds.
    """

    id: str
    name: str
    mode: WidgetMode
    show_banner: bool
    avatars: bool
    max_names: int
    voice_rooms: list[str] | None
    invite_code: None | str
    button_label: None | str
    online_label: None | str
    more_label: None | str
    accent: None | str
    theme: WidgetTheme
    order: list[WidgetOrderItem]
    align: WidgetAlign
    button_place: WidgetButtonPlace
    density: WidgetDensity
    note: None | str
    width: int
    height: int
    created_at: int
    updated_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        mode = self.mode.value

        show_banner = self.show_banner

        avatars = self.avatars

        max_names = self.max_names

        voice_rooms: list[str] | None
        if isinstance(self.voice_rooms, list):
            voice_rooms = self.voice_rooms

        else:
            voice_rooms = self.voice_rooms

        invite_code: None | str
        invite_code = self.invite_code

        button_label: None | str
        button_label = self.button_label

        online_label: None | str
        online_label = self.online_label

        more_label: None | str
        more_label = self.more_label

        accent: None | str
        accent = self.accent

        theme = self.theme.value

        order = []
        for order_item_data in self.order:
            order_item = order_item_data.value
            order.append(order_item)

        align = self.align.value

        button_place = self.button_place.value

        density = self.density.value

        note: None | str
        note = self.note

        width = self.width

        height = self.height

        created_at = self.created_at

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "mode": mode,
                "show_banner": show_banner,
                "avatars": avatars,
                "max_names": max_names,
                "voice_rooms": voice_rooms,
                "invite_code": invite_code,
                "button_label": button_label,
                "online_label": online_label,
                "more_label": more_label,
                "accent": accent,
                "theme": theme,
                "order": order,
                "align": align,
                "button_place": button_place,
                "density": density,
                "note": note,
                "width": width,
                "height": height,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        mode = WidgetMode(d.pop("mode"))

        show_banner = d.pop("show_banner")

        avatars = d.pop("avatars")

        max_names = d.pop("max_names")

        def _parse_voice_rooms(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                voice_rooms_type_0 = cast(list[str], data)

                return voice_rooms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        voice_rooms = _parse_voice_rooms(d.pop("voice_rooms"))

        def _parse_invite_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        invite_code = _parse_invite_code(d.pop("invite_code"))

        def _parse_button_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        button_label = _parse_button_label(d.pop("button_label"))

        def _parse_online_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        online_label = _parse_online_label(d.pop("online_label"))

        def _parse_more_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        more_label = _parse_more_label(d.pop("more_label"))

        def _parse_accent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        accent = _parse_accent(d.pop("accent"))

        theme = WidgetTheme(d.pop("theme"))

        order = []
        _order = d.pop("order")
        for order_item_data in _order:
            order_item = WidgetOrderItem(order_item_data)

            order.append(order_item)

        align = WidgetAlign(d.pop("align"))

        button_place = WidgetButtonPlace(d.pop("button_place"))

        density = WidgetDensity(d.pop("density"))

        def _parse_note(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        note = _parse_note(d.pop("note"))

        width = d.pop("width")

        height = d.pop("height")

        created_at = d.pop("created_at")

        updated_at = d.pop("updated_at")

        widget = cls(
            id=id,
            name=name,
            mode=mode,
            show_banner=show_banner,
            avatars=avatars,
            max_names=max_names,
            voice_rooms=voice_rooms,
            invite_code=invite_code,
            button_label=button_label,
            online_label=online_label,
            more_label=more_label,
            accent=accent,
            theme=theme,
            order=order,
            align=align,
            button_place=button_place,
            density=density,
            note=note,
            width=width,
            height=height,
            created_at=created_at,
            updated_at=updated_at,
        )

        widget.additional_properties = d
        return widget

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
