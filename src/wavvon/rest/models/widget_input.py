from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.widget_input_align import WidgetInputAlign
from ..models.widget_input_button_place import WidgetInputButtonPlace
from ..models.widget_input_density import WidgetInputDensity
from ..models.widget_input_mode import WidgetInputMode
from ..models.widget_input_order_item import WidgetInputOrderItem
from ..models.widget_input_theme import WidgetInputTheme
from ..types import UNSET, Unset

T = TypeVar("T", bound="WidgetInput")


@_attrs_define
class WidgetInput:
    """A widget's configuration. Replacing is total: a field left out takes its default. Unknown fields are refused with
    422.

        Attributes:
            mode (WidgetInputMode):
            name (str | Unset): 1 to 64 characters to save (the hub refuses an empty name with 400); a preview takes an
                empty one.
            show_banner (bool | Unset):  Default: False.
            avatars (bool | Unset):  Default: False.
            max_names (int | Unset):  Default: 10.
            voice_rooms (list[str] | None | Unset): Existing channel ids of this hub.
            invite_code (None | str | Unset): Letters, digits, `-` and `_`, at most 64; empty is none.
            button_label (None | str | Unset): Trimmed; empty is none.
            online_label (None | str | Unset): Trimmed; empty is none.
            more_label (None | str | Unset): Trimmed; empty is none.
            accent (None | str | Unset):
            theme (WidgetInputTheme | Unset):  Default: WidgetInputTheme.LIGHT.
            order (list[WidgetInputOrderItem] | Unset): Capability `hub.widgets.layout`, as are the fields below and the two
                labels above.
            align (WidgetInputAlign | Unset):  Default: WidgetInputAlign.LEFT.
            button_place (WidgetInputButtonPlace | Unset):  Default: WidgetInputButtonPlace.BELOW_COMPACT.
            density (WidgetInputDensity | Unset):  Default: WidgetInputDensity.NORMAL.
            note (None | str | Unset): Trimmed; empty is none.
            width (int | Unset):  Default: 320.
            height (int | Unset):  Default: 240.
    """

    mode: WidgetInputMode
    name: str | Unset = UNSET
    show_banner: bool | Unset = False
    avatars: bool | Unset = False
    max_names: int | Unset = 10
    voice_rooms: list[str] | None | Unset = UNSET
    invite_code: None | str | Unset = UNSET
    button_label: None | str | Unset = UNSET
    online_label: None | str | Unset = UNSET
    more_label: None | str | Unset = UNSET
    accent: None | str | Unset = UNSET
    theme: WidgetInputTheme | Unset = WidgetInputTheme.LIGHT
    order: list[WidgetInputOrderItem] | Unset = UNSET
    align: WidgetInputAlign | Unset = WidgetInputAlign.LEFT
    button_place: WidgetInputButtonPlace | Unset = WidgetInputButtonPlace.BELOW_COMPACT
    density: WidgetInputDensity | Unset = WidgetInputDensity.NORMAL
    note: None | str | Unset = UNSET
    width: int | Unset = 320
    height: int | Unset = 240
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode.value

        name = self.name

        show_banner = self.show_banner

        avatars = self.avatars

        max_names = self.max_names

        voice_rooms: list[str] | None | Unset
        if isinstance(self.voice_rooms, Unset):
            voice_rooms = UNSET
        elif isinstance(self.voice_rooms, list):
            voice_rooms = self.voice_rooms

        else:
            voice_rooms = self.voice_rooms

        invite_code: None | str | Unset
        if isinstance(self.invite_code, Unset):
            invite_code = UNSET
        else:
            invite_code = self.invite_code

        button_label: None | str | Unset
        if isinstance(self.button_label, Unset):
            button_label = UNSET
        else:
            button_label = self.button_label

        online_label: None | str | Unset
        if isinstance(self.online_label, Unset):
            online_label = UNSET
        else:
            online_label = self.online_label

        more_label: None | str | Unset
        if isinstance(self.more_label, Unset):
            more_label = UNSET
        else:
            more_label = self.more_label

        accent: None | str | Unset
        if isinstance(self.accent, Unset):
            accent = UNSET
        else:
            accent = self.accent

        theme: str | Unset = UNSET
        if not isinstance(self.theme, Unset):
            theme = self.theme.value

        order: list[str] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = []
            for order_item_data in self.order:
                order_item = order_item_data.value
                order.append(order_item)

        align: str | Unset = UNSET
        if not isinstance(self.align, Unset):
            align = self.align.value

        button_place: str | Unset = UNSET
        if not isinstance(self.button_place, Unset):
            button_place = self.button_place.value

        density: str | Unset = UNSET
        if not isinstance(self.density, Unset):
            density = self.density.value

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        width = self.width

        height = self.height

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mode": mode,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if show_banner is not UNSET:
            field_dict["show_banner"] = show_banner
        if avatars is not UNSET:
            field_dict["avatars"] = avatars
        if max_names is not UNSET:
            field_dict["max_names"] = max_names
        if voice_rooms is not UNSET:
            field_dict["voice_rooms"] = voice_rooms
        if invite_code is not UNSET:
            field_dict["invite_code"] = invite_code
        if button_label is not UNSET:
            field_dict["button_label"] = button_label
        if online_label is not UNSET:
            field_dict["online_label"] = online_label
        if more_label is not UNSET:
            field_dict["more_label"] = more_label
        if accent is not UNSET:
            field_dict["accent"] = accent
        if theme is not UNSET:
            field_dict["theme"] = theme
        if order is not UNSET:
            field_dict["order"] = order
        if align is not UNSET:
            field_dict["align"] = align
        if button_place is not UNSET:
            field_dict["button_place"] = button_place
        if density is not UNSET:
            field_dict["density"] = density
        if note is not UNSET:
            field_dict["note"] = note
        if width is not UNSET:
            field_dict["width"] = width
        if height is not UNSET:
            field_dict["height"] = height

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        mode = WidgetInputMode(d.pop("mode"))

        name = d.pop("name", UNSET)

        show_banner = d.pop("show_banner", UNSET)

        avatars = d.pop("avatars", UNSET)

        max_names = d.pop("max_names", UNSET)

        def _parse_voice_rooms(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                voice_rooms_type_0 = cast(list[str], data)

                return voice_rooms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        voice_rooms = _parse_voice_rooms(d.pop("voice_rooms", UNSET))

        def _parse_invite_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invite_code = _parse_invite_code(d.pop("invite_code", UNSET))

        def _parse_button_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        button_label = _parse_button_label(d.pop("button_label", UNSET))

        def _parse_online_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        online_label = _parse_online_label(d.pop("online_label", UNSET))

        def _parse_more_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        more_label = _parse_more_label(d.pop("more_label", UNSET))

        def _parse_accent(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        accent = _parse_accent(d.pop("accent", UNSET))

        _theme = d.pop("theme", UNSET)
        theme: WidgetInputTheme | Unset
        if isinstance(_theme, Unset):
            theme = UNSET
        else:
            theme = WidgetInputTheme(_theme)

        _order = d.pop("order", UNSET)
        order: list[WidgetInputOrderItem] | Unset = UNSET
        if _order is not UNSET:
            order = []
            for order_item_data in _order:
                order_item = WidgetInputOrderItem(order_item_data)

                order.append(order_item)

        _align = d.pop("align", UNSET)
        align: WidgetInputAlign | Unset
        if isinstance(_align, Unset):
            align = UNSET
        else:
            align = WidgetInputAlign(_align)

        _button_place = d.pop("button_place", UNSET)
        button_place: WidgetInputButtonPlace | Unset
        if isinstance(_button_place, Unset):
            button_place = UNSET
        else:
            button_place = WidgetInputButtonPlace(_button_place)

        _density = d.pop("density", UNSET)
        density: WidgetInputDensity | Unset
        if isinstance(_density, Unset):
            density = UNSET
        else:
            density = WidgetInputDensity(_density)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        width = d.pop("width", UNSET)

        height = d.pop("height", UNSET)

        widget_input = cls(
            mode=mode,
            name=name,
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
        )

        widget_input.additional_properties = d
        return widget_input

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
