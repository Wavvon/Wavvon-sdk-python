from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_alliance_channel_post_body_attachments_item import (
        CreateAllianceChannelPostBodyAttachmentsItem,
    )


T = TypeVar("T", bound="CreateAllianceChannelPostBody")


@_attrs_define
class CreateAllianceChannelPostBody:
    """
    Attributes:
        title (str):
        body (str):
        id (UUID | Unset): Made by the client and adopted by the hub, which makes one when it is absent. The same
            request sent again answers with what is stored; an id used by someone else or somewhere else is 409 `id_taken`.
        attachments (list[CreateAllianceChannelPostBodyAttachmentsItem] | Unset):
        tag_ids (list[str] | Unset):
    """

    title: str
    body: str
    id: UUID | Unset = UNSET
    attachments: list[CreateAllianceChannelPostBodyAttachmentsItem] | Unset = UNSET
    tag_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        body = self.body

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        tag_ids: list[str] | Unset = UNSET
        if not isinstance(self.tag_ids, Unset):
            tag_ids = self.tag_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
                "body": body,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if tag_ids is not UNSET:
            field_dict["tag_ids"] = tag_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_alliance_channel_post_body_attachments_item import (
            CreateAllianceChannelPostBodyAttachmentsItem,
        )

        d = dict(src_dict)
        title = d.pop("title")

        body = d.pop("body")

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        _attachments = d.pop("attachments", UNSET)
        attachments: list[CreateAllianceChannelPostBodyAttachmentsItem] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = (
                    CreateAllianceChannelPostBodyAttachmentsItem.from_dict(
                        attachments_item_data
                    )
                )

                attachments.append(attachments_item)

        tag_ids = cast(list[str], d.pop("tag_ids", UNSET))

        create_alliance_channel_post_body = cls(
            title=title,
            body=body,
            id=id,
            attachments=attachments,
            tag_ids=tag_ids,
        )

        create_alliance_channel_post_body.additional_properties = d
        return create_alliance_channel_post_body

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
