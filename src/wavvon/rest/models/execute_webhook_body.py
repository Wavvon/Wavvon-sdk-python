from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execute_webhook_body_embeds import ExecuteWebhookBodyEmbeds


T = TypeVar("T", bound="ExecuteWebhookBody")


@_attrs_define
class ExecuteWebhookBody:
    """
    Attributes:
        content (str):
        id (UUID | Unset): Made by the client and adopted by the hub, which makes one when it is absent. The same
            request sent again answers with what is stored; an id used by someone else or somewhere else is 409 `id_taken`.
        username (str | Unset): Shown instead of the webhook's display name on this message (stored as its `masquerade`)
        avatar_url (str | Unset): An http(s) URL, shown as this message's avatar (stored as its `masquerade`)
        embeds (ExecuteWebhookBodyEmbeds | Unset):
    """

    content: str
    id: UUID | Unset = UNSET
    username: str | Unset = UNSET
    avatar_url: str | Unset = UNSET
    embeds: ExecuteWebhookBodyEmbeds | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        username = self.username

        avatar_url = self.avatar_url

        embeds: dict[str, Any] | Unset = UNSET
        if not isinstance(self.embeds, Unset):
            embeds = self.embeds.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "content": content,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if username is not UNSET:
            field_dict["username"] = username
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if embeds is not UNSET:
            field_dict["embeds"] = embeds

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.execute_webhook_body_embeds import ExecuteWebhookBodyEmbeds

        d = dict(src_dict)
        content = d.pop("content")

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        username = d.pop("username", UNSET)

        avatar_url = d.pop("avatar_url", UNSET)

        _embeds = d.pop("embeds", UNSET)
        embeds: ExecuteWebhookBodyEmbeds | Unset
        if isinstance(_embeds, Unset):
            embeds = UNSET
        else:
            embeds = ExecuteWebhookBodyEmbeds.from_dict(_embeds)

        execute_webhook_body = cls(
            content=content,
            id=id,
            username=username,
            avatar_url=avatar_url,
            embeds=embeds,
        )

        execute_webhook_body.additional_properties = d
        return execute_webhook_body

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
