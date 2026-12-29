from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.hub_settings_challenge_difficulty import HubSettingsChallengeDifficulty
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attachments_usage import AttachmentsUsage
    from ..models.landing import Landing
    from ..models.stream_limits import StreamLimits


T = TypeVar("T", bound="HubSettings")


@_attrs_define
class HubSettings:
    """
    Attributes:
        require_approval (bool):
        invite_only (bool):
        min_security_level (int):
        max_channel_depth (int):
        default_invite_role_id (None | str | Unset):
        timezone (None | str | Unset):
        birthdays_enabled (bool | Unset):
        afk_channel_id (None | str | Unset):
        afk_timeout_secs (int | Unset):
        name_color_mode (str | Unset):
        lobby_enabled (bool | Unset):
        challenge_difficulty (HubSettingsChallengeDifficulty | Unset):
        max_attachment_bytes (int | Unset):
        max_upload_bytes (int | Unset):
        max_preview_image_bytes (int | Unset):
        stickers_max_file_bytes (int | Unset):
        stickers_packs_cap_bytes (int | Unset):
        stickers_packs_warn_percent (int | Unset):
        stickers_copies_cap_bytes (int | Unset):
        stickers_per_pack (int | Unset):
        sticker_packs_per_hub (int | Unset):
        stickers_orphan_gc_days (int | Unset):
        stickers_export (bool | Unset):
        max_attachments_per_message (int | Unset):
        attachments_cap_bytes (int | Unset):
        attachments_warn_percent (int | Unset):
        attachments_retention_days (int | Unset):
        stream_limits (StreamLimits | Unset): The most a screen share or camera may declare in `screen_share_start`
            (hubs advertising `screenshare.limits`). Each field is omitted when uncapped. Read-only on `/info` and `GET
            /hub/settings`; in `PATCH /hub` the object replaces all four, and a field left out or 0 clears it.
        landing (Landing | Unset): How the invite landing looks (hubs advertising `hub.landing`). Each field is omitted
            when unset.
        attachments_usage (AttachmentsUsage | Unset): Disk used by attachment blobs.
        recovery_admin_text (None | str | Unset): How the admins decide when a recovery names them as guardian, shown to
            users in the setup wizard. Capability `recovery.admin.guardiantext`.
    """

    require_approval: bool
    invite_only: bool
    min_security_level: int
    max_channel_depth: int
    default_invite_role_id: None | str | Unset = UNSET
    timezone: None | str | Unset = UNSET
    birthdays_enabled: bool | Unset = UNSET
    afk_channel_id: None | str | Unset = UNSET
    afk_timeout_secs: int | Unset = UNSET
    name_color_mode: str | Unset = UNSET
    lobby_enabled: bool | Unset = UNSET
    challenge_difficulty: HubSettingsChallengeDifficulty | Unset = UNSET
    max_attachment_bytes: int | Unset = UNSET
    max_upload_bytes: int | Unset = UNSET
    max_preview_image_bytes: int | Unset = UNSET
    stickers_max_file_bytes: int | Unset = UNSET
    stickers_packs_cap_bytes: int | Unset = UNSET
    stickers_packs_warn_percent: int | Unset = UNSET
    stickers_copies_cap_bytes: int | Unset = UNSET
    stickers_per_pack: int | Unset = UNSET
    sticker_packs_per_hub: int | Unset = UNSET
    stickers_orphan_gc_days: int | Unset = UNSET
    stickers_export: bool | Unset = UNSET
    max_attachments_per_message: int | Unset = UNSET
    attachments_cap_bytes: int | Unset = UNSET
    attachments_warn_percent: int | Unset = UNSET
    attachments_retention_days: int | Unset = UNSET
    stream_limits: StreamLimits | Unset = UNSET
    landing: Landing | Unset = UNSET
    attachments_usage: AttachmentsUsage | Unset = UNSET
    recovery_admin_text: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        require_approval = self.require_approval

        invite_only = self.invite_only

        min_security_level = self.min_security_level

        max_channel_depth = self.max_channel_depth

        default_invite_role_id: None | str | Unset
        if isinstance(self.default_invite_role_id, Unset):
            default_invite_role_id = UNSET
        else:
            default_invite_role_id = self.default_invite_role_id

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        birthdays_enabled = self.birthdays_enabled

        afk_channel_id: None | str | Unset
        if isinstance(self.afk_channel_id, Unset):
            afk_channel_id = UNSET
        else:
            afk_channel_id = self.afk_channel_id

        afk_timeout_secs = self.afk_timeout_secs

        name_color_mode = self.name_color_mode

        lobby_enabled = self.lobby_enabled

        challenge_difficulty: str | Unset = UNSET
        if not isinstance(self.challenge_difficulty, Unset):
            challenge_difficulty = self.challenge_difficulty.value

        max_attachment_bytes = self.max_attachment_bytes

        max_upload_bytes = self.max_upload_bytes

        max_preview_image_bytes = self.max_preview_image_bytes

        stickers_max_file_bytes = self.stickers_max_file_bytes

        stickers_packs_cap_bytes = self.stickers_packs_cap_bytes

        stickers_packs_warn_percent = self.stickers_packs_warn_percent

        stickers_copies_cap_bytes = self.stickers_copies_cap_bytes

        stickers_per_pack = self.stickers_per_pack

        sticker_packs_per_hub = self.sticker_packs_per_hub

        stickers_orphan_gc_days = self.stickers_orphan_gc_days

        stickers_export = self.stickers_export

        max_attachments_per_message = self.max_attachments_per_message

        attachments_cap_bytes = self.attachments_cap_bytes

        attachments_warn_percent = self.attachments_warn_percent

        attachments_retention_days = self.attachments_retention_days

        stream_limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stream_limits, Unset):
            stream_limits = self.stream_limits.to_dict()

        landing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.landing, Unset):
            landing = self.landing.to_dict()

        attachments_usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attachments_usage, Unset):
            attachments_usage = self.attachments_usage.to_dict()

        recovery_admin_text: None | str | Unset
        if isinstance(self.recovery_admin_text, Unset):
            recovery_admin_text = UNSET
        else:
            recovery_admin_text = self.recovery_admin_text

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "require_approval": require_approval,
                "invite_only": invite_only,
                "min_security_level": min_security_level,
                "max_channel_depth": max_channel_depth,
            }
        )
        if default_invite_role_id is not UNSET:
            field_dict["default_invite_role_id"] = default_invite_role_id
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if birthdays_enabled is not UNSET:
            field_dict["birthdays_enabled"] = birthdays_enabled
        if afk_channel_id is not UNSET:
            field_dict["afk_channel_id"] = afk_channel_id
        if afk_timeout_secs is not UNSET:
            field_dict["afk_timeout_secs"] = afk_timeout_secs
        if name_color_mode is not UNSET:
            field_dict["name_color_mode"] = name_color_mode
        if lobby_enabled is not UNSET:
            field_dict["lobby_enabled"] = lobby_enabled
        if challenge_difficulty is not UNSET:
            field_dict["challenge_difficulty"] = challenge_difficulty
        if max_attachment_bytes is not UNSET:
            field_dict["max_attachment_bytes"] = max_attachment_bytes
        if max_upload_bytes is not UNSET:
            field_dict["max_upload_bytes"] = max_upload_bytes
        if max_preview_image_bytes is not UNSET:
            field_dict["max_preview_image_bytes"] = max_preview_image_bytes
        if stickers_max_file_bytes is not UNSET:
            field_dict["stickers_max_file_bytes"] = stickers_max_file_bytes
        if stickers_packs_cap_bytes is not UNSET:
            field_dict["stickers_packs_cap_bytes"] = stickers_packs_cap_bytes
        if stickers_packs_warn_percent is not UNSET:
            field_dict["stickers_packs_warn_percent"] = stickers_packs_warn_percent
        if stickers_copies_cap_bytes is not UNSET:
            field_dict["stickers_copies_cap_bytes"] = stickers_copies_cap_bytes
        if stickers_per_pack is not UNSET:
            field_dict["stickers_per_pack"] = stickers_per_pack
        if sticker_packs_per_hub is not UNSET:
            field_dict["sticker_packs_per_hub"] = sticker_packs_per_hub
        if stickers_orphan_gc_days is not UNSET:
            field_dict["stickers_orphan_gc_days"] = stickers_orphan_gc_days
        if stickers_export is not UNSET:
            field_dict["stickers_export"] = stickers_export
        if max_attachments_per_message is not UNSET:
            field_dict["max_attachments_per_message"] = max_attachments_per_message
        if attachments_cap_bytes is not UNSET:
            field_dict["attachments_cap_bytes"] = attachments_cap_bytes
        if attachments_warn_percent is not UNSET:
            field_dict["attachments_warn_percent"] = attachments_warn_percent
        if attachments_retention_days is not UNSET:
            field_dict["attachments_retention_days"] = attachments_retention_days
        if stream_limits is not UNSET:
            field_dict["stream_limits"] = stream_limits
        if landing is not UNSET:
            field_dict["landing"] = landing
        if attachments_usage is not UNSET:
            field_dict["attachments_usage"] = attachments_usage
        if recovery_admin_text is not UNSET:
            field_dict["recovery_admin_text"] = recovery_admin_text

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.attachments_usage import AttachmentsUsage
        from ..models.landing import Landing
        from ..models.stream_limits import StreamLimits

        d = dict(src_dict)
        require_approval = d.pop("require_approval")

        invite_only = d.pop("invite_only")

        min_security_level = d.pop("min_security_level")

        max_channel_depth = d.pop("max_channel_depth")

        def _parse_default_invite_role_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_invite_role_id = _parse_default_invite_role_id(
            d.pop("default_invite_role_id", UNSET)
        )

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

        birthdays_enabled = d.pop("birthdays_enabled", UNSET)

        def _parse_afk_channel_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        afk_channel_id = _parse_afk_channel_id(d.pop("afk_channel_id", UNSET))

        afk_timeout_secs = d.pop("afk_timeout_secs", UNSET)

        name_color_mode = d.pop("name_color_mode", UNSET)

        lobby_enabled = d.pop("lobby_enabled", UNSET)

        _challenge_difficulty = d.pop("challenge_difficulty", UNSET)
        challenge_difficulty: HubSettingsChallengeDifficulty | Unset
        if isinstance(_challenge_difficulty, Unset):
            challenge_difficulty = UNSET
        else:
            challenge_difficulty = HubSettingsChallengeDifficulty(_challenge_difficulty)

        max_attachment_bytes = d.pop("max_attachment_bytes", UNSET)

        max_upload_bytes = d.pop("max_upload_bytes", UNSET)

        max_preview_image_bytes = d.pop("max_preview_image_bytes", UNSET)

        stickers_max_file_bytes = d.pop("stickers_max_file_bytes", UNSET)

        stickers_packs_cap_bytes = d.pop("stickers_packs_cap_bytes", UNSET)

        stickers_packs_warn_percent = d.pop("stickers_packs_warn_percent", UNSET)

        stickers_copies_cap_bytes = d.pop("stickers_copies_cap_bytes", UNSET)

        stickers_per_pack = d.pop("stickers_per_pack", UNSET)

        sticker_packs_per_hub = d.pop("sticker_packs_per_hub", UNSET)

        stickers_orphan_gc_days = d.pop("stickers_orphan_gc_days", UNSET)

        stickers_export = d.pop("stickers_export", UNSET)

        max_attachments_per_message = d.pop("max_attachments_per_message", UNSET)

        attachments_cap_bytes = d.pop("attachments_cap_bytes", UNSET)

        attachments_warn_percent = d.pop("attachments_warn_percent", UNSET)

        attachments_retention_days = d.pop("attachments_retention_days", UNSET)

        _stream_limits = d.pop("stream_limits", UNSET)
        stream_limits: StreamLimits | Unset
        if isinstance(_stream_limits, Unset):
            stream_limits = UNSET
        else:
            stream_limits = StreamLimits.from_dict(_stream_limits)

        _landing = d.pop("landing", UNSET)
        landing: Landing | Unset
        if isinstance(_landing, Unset):
            landing = UNSET
        else:
            landing = Landing.from_dict(_landing)

        _attachments_usage = d.pop("attachments_usage", UNSET)
        attachments_usage: AttachmentsUsage | Unset
        if isinstance(_attachments_usage, Unset):
            attachments_usage = UNSET
        else:
            attachments_usage = AttachmentsUsage.from_dict(_attachments_usage)

        def _parse_recovery_admin_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recovery_admin_text = _parse_recovery_admin_text(
            d.pop("recovery_admin_text", UNSET)
        )

        hub_settings = cls(
            require_approval=require_approval,
            invite_only=invite_only,
            min_security_level=min_security_level,
            max_channel_depth=max_channel_depth,
            default_invite_role_id=default_invite_role_id,
            timezone=timezone,
            birthdays_enabled=birthdays_enabled,
            afk_channel_id=afk_channel_id,
            afk_timeout_secs=afk_timeout_secs,
            name_color_mode=name_color_mode,
            lobby_enabled=lobby_enabled,
            challenge_difficulty=challenge_difficulty,
            max_attachment_bytes=max_attachment_bytes,
            max_upload_bytes=max_upload_bytes,
            max_preview_image_bytes=max_preview_image_bytes,
            stickers_max_file_bytes=stickers_max_file_bytes,
            stickers_packs_cap_bytes=stickers_packs_cap_bytes,
            stickers_packs_warn_percent=stickers_packs_warn_percent,
            stickers_copies_cap_bytes=stickers_copies_cap_bytes,
            stickers_per_pack=stickers_per_pack,
            sticker_packs_per_hub=sticker_packs_per_hub,
            stickers_orphan_gc_days=stickers_orphan_gc_days,
            stickers_export=stickers_export,
            max_attachments_per_message=max_attachments_per_message,
            attachments_cap_bytes=attachments_cap_bytes,
            attachments_warn_percent=attachments_warn_percent,
            attachments_retention_days=attachments_retention_days,
            stream_limits=stream_limits,
            landing=landing,
            attachments_usage=attachments_usage,
            recovery_admin_text=recovery_admin_text,
        )

        hub_settings.additional_properties = d
        return hub_settings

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
