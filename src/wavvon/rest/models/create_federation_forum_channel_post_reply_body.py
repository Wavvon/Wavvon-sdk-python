from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateFederationForumChannelPostReplyBody")


@_attrs_define
class CreateFederationForumChannelPostReplyBody:
    """
    Attributes:
        author_pubkey (str):
        body (str):
        id (UUID | Unset): Made by the client and adopted by the hub, which makes one when it is absent. The same
            request sent again answers with what is stored; an id used by someone else or somewhere else is 409 `id_taken`.
        reply_to_id (str | Unset): For threaded replies
    """

    author_pubkey: str
    body: str
    id: UUID | Unset = UNSET
    reply_to_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        author_pubkey = self.author_pubkey

        body = self.body

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        reply_to_id = self.reply_to_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "author_pubkey": author_pubkey,
                "body": body,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if reply_to_id is not UNSET:
            field_dict["reply_to_id"] = reply_to_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        author_pubkey = d.pop("author_pubkey")

        body = d.pop("body")

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        reply_to_id = d.pop("reply_to_id", UNSET)

        create_federation_forum_channel_post_reply_body = cls(
            author_pubkey=author_pubkey,
            body=body,
            id=id,
            reply_to_id=reply_to_id,
        )

        create_federation_forum_channel_post_reply_body.additional_properties = d
        return create_federation_forum_channel_post_reply_body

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
