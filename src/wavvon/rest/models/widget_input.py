from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.widget_input_lang import WidgetInputLang
from ..models.widget_input_mode import WidgetInputMode
from ..models.widget_input_theme import WidgetInputTheme
from ..types import UNSET, Unset

T = TypeVar("T", bound="WidgetInput")


@_attrs_define
class WidgetInput:
    """A widget's configuration. Replacing is total: a field left out takes its default. Unknown fields are refused with
    422.

        Attributes:
            mode (WidgetInputMode):
            name (str | Unset): Required to save; a preview needs none.
            show_banner (bool | Unset):  Default: False.
            avatars (bool | Unset):  Default: False.
            max_names (int | Unset):  Default: 10.
            voice_rooms (list[str] | None | Unset): Existing channel ids of this hub.
            invite_code (None | str | Unset): Letters, digits, `-` and `_`, at most 64; empty is none.
            button_label (None | str | Unset):
            accent (None | str | Unset):
            theme (WidgetInputTheme | Unset):  Default: WidgetInputTheme.LIGHT.
            lang (WidgetInputLang | Unset):  Default: WidgetInputLang.EN.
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
    accent: None | str | Unset = UNSET
    theme: WidgetInputTheme | Unset = WidgetInputTheme.LIGHT
    lang: WidgetInputLang | Unset = WidgetInputLang.EN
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

        accent: None | str | Unset
        if isinstance(self.accent, Unset):
            accent = UNSET
        else:
            accent = self.accent

        theme: str | Unset = UNSET
        if not isinstance(self.theme, Unset):
            theme = self.theme.value

        lang: str | Unset = UNSET
        if not isinstance(self.lang, Unset):
            lang = self.lang.value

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
        if accent is not UNSET:
            field_dict["accent"] = accent
        if theme is not UNSET:
            field_dict["theme"] = theme
        if lang is not UNSET:
            field_dict["lang"] = lang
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

        _lang = d.pop("lang", UNSET)
        lang: WidgetInputLang | Unset
        if isinstance(_lang, Unset):
            lang = UNSET
        else:
            lang = WidgetInputLang(_lang)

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
            accent=accent,
            theme=theme,
            lang=lang,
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
