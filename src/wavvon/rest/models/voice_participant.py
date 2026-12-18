from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="VoiceParticipant")


@_attrs_define
class VoiceParticipant:
    """
    Attributes:
        public_key (str):
        display_name (None | str):
        visiting_from (str | Unset): The visitor's own hub; omitted for a member.
        muted (bool | Unset): Capability `voice.mute.state`.
        deafened (bool | Unset):
    """

    public_key: str
    display_name: None | str
    visiting_from: str | Unset = UNSET
    muted: bool | Unset = UNSET
    deafened: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        public_key = self.public_key

        display_name: None | str
        display_name = self.display_name

        visiting_from = self.visiting_from

        muted = self.muted

        deafened = self.deafened

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "public_key": public_key,
                "display_name": display_name,
            }
        )
        if visiting_from is not UNSET:
            field_dict["visiting_from"] = visiting_from
        if muted is not UNSET:
            field_dict["muted"] = muted
        if deafened is not UNSET:
            field_dict["deafened"] = deafened

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        public_key = d.pop("public_key")

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        visiting_from = d.pop("visiting_from", UNSET)

        muted = d.pop("muted", UNSET)

        deafened = d.pop("deafened", UNSET)

        voice_participant = cls(
            public_key=public_key,
            display_name=display_name,
            visiting_from=visiting_from,
            muted=muted,
            deafened=deafened,
        )

        voice_participant.additional_properties = d
        return voice_participant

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
