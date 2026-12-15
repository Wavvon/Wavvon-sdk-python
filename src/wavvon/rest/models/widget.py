from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.widget_lang import WidgetLang
from ..models.widget_mode import WidgetMode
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
        button_label (None | str): Null uses the page's own word for Join.
        accent (None | str): Button colour; null is the default amber `#d99a2b`.
        theme (WidgetTheme): `auto` follows CSS `prefers-color-scheme`.
        lang (WidgetLang): Language of the page's own words.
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
    accent: None | str
    theme: WidgetTheme
    lang: WidgetLang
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

        accent: None | str
        accent = self.accent

        theme = self.theme.value

        lang = self.lang.value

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
                "accent": accent,
                "theme": theme,
                "lang": lang,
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

        def _parse_accent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        accent = _parse_accent(d.pop("accent"))

        theme = WidgetTheme(d.pop("theme"))

        lang = WidgetLang(d.pop("lang"))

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
            accent=accent,
            theme=theme,
            lang=lang,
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
