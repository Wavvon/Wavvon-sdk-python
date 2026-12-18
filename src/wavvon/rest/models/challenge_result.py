from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.challenge_prompt import ChallengePrompt


T = TypeVar("T", bound="ChallengeResult")


@_attrs_define
class ChallengeResult:
    """Absent fields do not apply: `token` and `expires_at` come with a right answer, `next_challenge` and
    `attempts_remaining` with a wrong one.

        Attributes:
            ok (bool):
            token (str | Unset): One-time token for `POST /auth/verify`.
            expires_at (int | Unset):
            next_challenge (ChallengePrompt | Unset):
            attempts_remaining (int | Unset):
    """

    ok: bool
    token: str | Unset = UNSET
    expires_at: int | Unset = UNSET
    next_challenge: ChallengePrompt | Unset = UNSET
    attempts_remaining: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ok = self.ok

        token = self.token

        expires_at = self.expires_at

        next_challenge: dict[str, Any] | Unset = UNSET
        if not isinstance(self.next_challenge, Unset):
            next_challenge = self.next_challenge.to_dict()

        attempts_remaining = self.attempts_remaining

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ok": ok,
            }
        )
        if token is not UNSET:
            field_dict["token"] = token
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if next_challenge is not UNSET:
            field_dict["next_challenge"] = next_challenge
        if attempts_remaining is not UNSET:
            field_dict["attempts_remaining"] = attempts_remaining

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.challenge_prompt import ChallengePrompt

        d = dict(src_dict)
        ok = d.pop("ok")

        token = d.pop("token", UNSET)

        expires_at = d.pop("expires_at", UNSET)

        _next_challenge = d.pop("next_challenge", UNSET)
        next_challenge: ChallengePrompt | Unset
        if isinstance(_next_challenge, Unset):
            next_challenge = UNSET
        else:
            next_challenge = ChallengePrompt.from_dict(_next_challenge)

        attempts_remaining = d.pop("attempts_remaining", UNSET)

        challenge_result = cls(
            ok=ok,
            token=token,
            expires_at=expires_at,
            next_challenge=next_challenge,
            attempts_remaining=attempts_remaining,
        )

        challenge_result.additional_properties = d
        return challenge_result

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
