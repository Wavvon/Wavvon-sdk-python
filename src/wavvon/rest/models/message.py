from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attachment_ref import AttachmentRef
    from ..models.component_row import ComponentRow
    from ..models.embed import Embed
    from ..models.game_launch_card import GameLaunchCard
    from ..models.masquerade import Masquerade
    from ..models.reaction import Reaction
    from ..models.reply_context import ReplyContext
    from ..models.sticker import Sticker


T = TypeVar("T", bound="Message")


@_attrs_define
class Message:
    """
    Attributes:
        id (str):
        channel_id (str):
        sender (str):
        sender_name (None | str):
        content (str):
        created_at (int):
        edited_at (int | None):
        attachments (list[AttachmentRef]):
        reactions (list[Reaction]):
        reply_to (None | ReplyContext):
        reply_count (int): Number of direct replies; non-zero only on thread roots.
        visible_to_pubkey (str | Unset): Omitted unless set. When present, only the named user should see this message
            (ephemeral bot replies).
        embeds (list[Embed] | Unset): Omitted unless set. Rich embeds authored by an app (docs/apps.md).
        game (GameLaunchCard | Unset):
        components (list[ComponentRow] | Unset): Omitted unless set. Buttons and selects authored by an app; a click is
            sent back as `component_interaction` (docs/apps.md).
        masquerade (Masquerade | Unset):
        poll_id (str | Unset): Omitted unless set. The poll this message is the card of.
        sticker (Sticker | Unset): A sticker this hub holds (stickers.md). `url` is relative to the hub that holds it,
            which is the only hub a reader fetches from.
    """

    id: str
    channel_id: str
    sender: str
    sender_name: None | str
    content: str
    created_at: int
    edited_at: int | None
    attachments: list[AttachmentRef]
    reactions: list[Reaction]
    reply_to: None | ReplyContext
    reply_count: int
    visible_to_pubkey: str | Unset = UNSET
    embeds: list[Embed] | Unset = UNSET
    game: GameLaunchCard | Unset = UNSET
    components: list[ComponentRow] | Unset = UNSET
    masquerade: Masquerade | Unset = UNSET
    poll_id: str | Unset = UNSET
    sticker: Sticker | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.reply_context import ReplyContext

        id = self.id

        channel_id = self.channel_id

        sender = self.sender

        sender_name: None | str
        sender_name = self.sender_name

        content = self.content

        created_at = self.created_at

        edited_at: int | None
        edited_at = self.edited_at

        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = attachments_item_data.to_dict()
            attachments.append(attachments_item)

        reactions = []
        for reactions_item_data in self.reactions:
            reactions_item = reactions_item_data.to_dict()
            reactions.append(reactions_item)

        reply_to: dict[str, Any] | None
        if isinstance(self.reply_to, ReplyContext):
            reply_to = self.reply_to.to_dict()
        else:
            reply_to = self.reply_to

        reply_count = self.reply_count

        visible_to_pubkey = self.visible_to_pubkey

        embeds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.embeds, Unset):
            embeds = []
            for embeds_item_data in self.embeds:
                embeds_item = embeds_item_data.to_dict()
                embeds.append(embeds_item)

        game: dict[str, Any] | Unset = UNSET
        if not isinstance(self.game, Unset):
            game = self.game.to_dict()

        components: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.components, Unset):
            components = []
            for components_item_data in self.components:
                components_item = components_item_data.to_dict()
                components.append(components_item)

        masquerade: dict[str, Any] | Unset = UNSET
        if not isinstance(self.masquerade, Unset):
            masquerade = self.masquerade.to_dict()

        poll_id = self.poll_id

        sticker: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sticker, Unset):
            sticker = self.sticker.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "channel_id": channel_id,
                "sender": sender,
                "sender_name": sender_name,
                "content": content,
                "created_at": created_at,
                "edited_at": edited_at,
                "attachments": attachments,
                "reactions": reactions,
                "reply_to": reply_to,
                "reply_count": reply_count,
            }
        )
        if visible_to_pubkey is not UNSET:
            field_dict["visible_to_pubkey"] = visible_to_pubkey
        if embeds is not UNSET:
            field_dict["embeds"] = embeds
        if game is not UNSET:
            field_dict["game"] = game
        if components is not UNSET:
            field_dict["components"] = components
        if masquerade is not UNSET:
            field_dict["masquerade"] = masquerade
        if poll_id is not UNSET:
            field_dict["poll_id"] = poll_id
        if sticker is not UNSET:
            field_dict["sticker"] = sticker

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.attachment_ref import AttachmentRef
        from ..models.component_row import ComponentRow
        from ..models.embed import Embed
        from ..models.game_launch_card import GameLaunchCard
        from ..models.masquerade import Masquerade
        from ..models.reaction import Reaction
        from ..models.reply_context import ReplyContext
        from ..models.sticker import Sticker

        d = dict(src_dict)
        id = d.pop("id")

        channel_id = d.pop("channel_id")

        sender = d.pop("sender")

        def _parse_sender_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sender_name = _parse_sender_name(d.pop("sender_name"))

        content = d.pop("content")

        created_at = d.pop("created_at")

        def _parse_edited_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        edited_at = _parse_edited_at(d.pop("edited_at"))

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = AttachmentRef.from_dict(attachments_item_data)

            attachments.append(attachments_item)

        reactions = []
        _reactions = d.pop("reactions")
        for reactions_item_data in _reactions:
            reactions_item = Reaction.from_dict(reactions_item_data)

            reactions.append(reactions_item)

        def _parse_reply_to(data: object) -> None | ReplyContext:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reply_to_type_0 = ReplyContext.from_dict(data)

                return reply_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReplyContext, data)

        reply_to = _parse_reply_to(d.pop("reply_to"))

        reply_count = d.pop("reply_count")

        visible_to_pubkey = d.pop("visible_to_pubkey", UNSET)

        _embeds = d.pop("embeds", UNSET)
        embeds: list[Embed] | Unset = UNSET
        if _embeds is not UNSET:
            embeds = []
            for embeds_item_data in _embeds:
                embeds_item = Embed.from_dict(embeds_item_data)

                embeds.append(embeds_item)

        _game = d.pop("game", UNSET)
        game: GameLaunchCard | Unset
        if isinstance(_game, Unset):
            game = UNSET
        else:
            game = GameLaunchCard.from_dict(_game)

        _components = d.pop("components", UNSET)
        components: list[ComponentRow] | Unset = UNSET
        if _components is not UNSET:
            components = []
            for components_item_data in _components:
                components_item = ComponentRow.from_dict(components_item_data)

                components.append(components_item)

        _masquerade = d.pop("masquerade", UNSET)
        masquerade: Masquerade | Unset
        if isinstance(_masquerade, Unset):
            masquerade = UNSET
        else:
            masquerade = Masquerade.from_dict(_masquerade)

        poll_id = d.pop("poll_id", UNSET)

        _sticker = d.pop("sticker", UNSET)
        sticker: Sticker | Unset
        if isinstance(_sticker, Unset):
            sticker = UNSET
        else:
            sticker = Sticker.from_dict(_sticker)

        message = cls(
            id=id,
            channel_id=channel_id,
            sender=sender,
            sender_name=sender_name,
            content=content,
            created_at=created_at,
            edited_at=edited_at,
            attachments=attachments,
            reactions=reactions,
            reply_to=reply_to,
            reply_count=reply_count,
            visible_to_pubkey=visible_to_pubkey,
            embeds=embeds,
            game=game,
            components=components,
            masquerade=masquerade,
            poll_id=poll_id,
            sticker=sticker,
        )

        message.additional_properties = d
        return message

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
