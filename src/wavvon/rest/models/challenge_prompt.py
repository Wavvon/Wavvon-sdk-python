from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ChallengePrompt")


@_attrs_define
class ChallengePrompt:
    """
    Attributes:
        id (str):
        mode (str): Known values: `click`, `puzzle`, `both`. A newer hub may add a value: read an unknown one as a
            challenge this client cannot answer.
        prompt_svg (None | str): SVG puzzle image, present when mode includes puzzle
        expires_at (int):
    """

    id: str
    mode: str
    prompt_svg: None | str
    expires_at: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        mode = self.mode

        prompt_svg: None | str
        prompt_svg = self.prompt_svg

        expires_at = self.expires_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "mode": mode,
                "prompt_svg": prompt_svg,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        mode = d.pop("mode")

        def _parse_prompt_svg(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        prompt_svg = _parse_prompt_svg(d.pop("prompt_svg"))

        expires_at = d.pop("expires_at")

        challenge_prompt = cls(
            id=id,
            mode=mode,
            prompt_svg=prompt_svg,
            expires_at=expires_at,
        )

        challenge_prompt.additional_properties = d
        return challenge_prompt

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
