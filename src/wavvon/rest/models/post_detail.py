from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attachment_ref import AttachmentRef
    from ..models.post_summary_tags_item import PostSummaryTagsItem
    from ..models.reaction import Reaction
    from ..models.reply_view import ReplyView


T = TypeVar("T", bound="PostDetail")


@_attrs_define
class PostDetail:
    """
    Attributes:
        id (str):
        channel_id (str):
        author_pubkey (None | str): Null on tombstoned posts for non-moderators
        title (None | str):
        created_at (int):
        is_pinned (bool):
        is_locked (bool):
        reply_count (int):
        last_activity_at (int):
        is_deleted (bool):
        reactions (list[Reaction]):
        attachments (list[AttachmentRef]):
        body (None | str):
        replies (list[ReplyView]):
        excerpt (str | Unset): The body on one line, at most 240 characters and an ellipsis when cut. Omitted on a
            deleted post.
        edited_at (int | Unset): Omitted when never edited
        unread_reply_count (int | Unset): Replies after the viewer's read cursor. Omitted when unauthenticated.
        author_hub (str | Unset): Origin hub public key (hex) when the post came in through the alliance forum write-
            proxy. Hub-asserted, not proven: render it as mediated ("via HubName"). Omitted for local posts.
        tags (list[PostSummaryTagsItem] | Unset):
        reply_cursor (str | Unset): Omitted when there are no more replies
    """

    id: str
    channel_id: str
    author_pubkey: None | str
    title: None | str
    created_at: int
    is_pinned: bool
    is_locked: bool
    reply_count: int
    last_activity_at: int
    is_deleted: bool
    reactions: list[Reaction]
    attachments: list[AttachmentRef]
    body: None | str
    replies: list[ReplyView]
    excerpt: str | Unset = UNSET
    edited_at: int | Unset = UNSET
    unread_reply_count: int | Unset = UNSET
    author_hub: str | Unset = UNSET
    tags: list[PostSummaryTagsItem] | Unset = UNSET
    reply_cursor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        channel_id = self.channel_id

        author_pubkey: None | str
        author_pubkey = self.author_pubkey

        title: None | str
        title = self.title

        created_at = self.created_at

        is_pinned = self.is_pinned

        is_locked = self.is_locked

        reply_count = self.reply_count

        last_activity_at = self.last_activity_at

        is_deleted = self.is_deleted

        reactions = []
        for reactions_item_data in self.reactions:
            reactions_item = reactions_item_data.to_dict()
            reactions.append(reactions_item)

        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = attachments_item_data.to_dict()
            attachments.append(attachments_item)

        body: None | str
        body = self.body

        replies = []
        for replies_item_data in self.replies:
            replies_item = replies_item_data.to_dict()
            replies.append(replies_item)

        excerpt = self.excerpt

        edited_at = self.edited_at

        unread_reply_count = self.unread_reply_count

        author_hub = self.author_hub

        tags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item = tags_item_data.to_dict()
                tags.append(tags_item)

        reply_cursor = self.reply_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel_id": channel_id,
                "author_pubkey": author_pubkey,
                "title": title,
                "created_at": created_at,
                "is_pinned": is_pinned,
                "is_locked": is_locked,
                "reply_count": reply_count,
                "last_activity_at": last_activity_at,
                "is_deleted": is_deleted,
                "reactions": reactions,
                "attachments": attachments,
                "body": body,
                "replies": replies,
            }
        )
        if excerpt is not UNSET:
            field_dict["excerpt"] = excerpt
        if edited_at is not UNSET:
            field_dict["edited_at"] = edited_at
        if unread_reply_count is not UNSET:
            field_dict["unread_reply_count"] = unread_reply_count
        if author_hub is not UNSET:
            field_dict["author_hub"] = author_hub
        if tags is not UNSET:
            field_dict["tags"] = tags
        if reply_cursor is not UNSET:
            field_dict["reply_cursor"] = reply_cursor

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.attachment_ref import AttachmentRef
        from ..models.post_summary_tags_item import PostSummaryTagsItem
        from ..models.reaction import Reaction
        from ..models.reply_view import ReplyView

        d = dict(src_dict)
        id = d.pop("id")

        channel_id = d.pop("channel_id")

        def _parse_author_pubkey(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        author_pubkey = _parse_author_pubkey(d.pop("author_pubkey"))

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        created_at = d.pop("created_at")

        is_pinned = d.pop("is_pinned")

        is_locked = d.pop("is_locked")

        reply_count = d.pop("reply_count")

        last_activity_at = d.pop("last_activity_at")

        is_deleted = d.pop("is_deleted")

        reactions = []
        _reactions = d.pop("reactions")
        for reactions_item_data in _reactions:
            reactions_item = Reaction.from_dict(reactions_item_data)

            reactions.append(reactions_item)

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = AttachmentRef.from_dict(attachments_item_data)

            attachments.append(attachments_item)

        def _parse_body(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        body = _parse_body(d.pop("body"))

        replies = []
        _replies = d.pop("replies")
        for replies_item_data in _replies:
            replies_item = ReplyView.from_dict(replies_item_data)

            replies.append(replies_item)

        excerpt = d.pop("excerpt", UNSET)

        edited_at = d.pop("edited_at", UNSET)

        unread_reply_count = d.pop("unread_reply_count", UNSET)

        author_hub = d.pop("author_hub", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: list[PostSummaryTagsItem] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = PostSummaryTagsItem.from_dict(tags_item_data)

                tags.append(tags_item)

        reply_cursor = d.pop("reply_cursor", UNSET)

        post_detail = cls(
            id=id,
            channel_id=channel_id,
            author_pubkey=author_pubkey,
            title=title,
            created_at=created_at,
            is_pinned=is_pinned,
            is_locked=is_locked,
            reply_count=reply_count,
            last_activity_at=last_activity_at,
            is_deleted=is_deleted,
            reactions=reactions,
            attachments=attachments,
            body=body,
            replies=replies,
            excerpt=excerpt,
            edited_at=edited_at,
            unread_reply_count=unread_reply_count,
            author_hub=author_hub,
            tags=tags,
            reply_cursor=reply_cursor,
        )

        post_detail.additional_properties = d
        return post_detail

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
