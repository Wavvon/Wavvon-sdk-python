from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.hub_info_badges_item import HubInfoBadgesItem
    from ..models.hub_info_cert_requirement import HubInfoCertRequirement
    from ..models.hub_info_message_disclosures_item import HubInfoMessageDisclosuresItem
    from ..models.hub_info_rotation import HubInfoRotation
    from ..models.hub_info_self_tag_emoji import HubInfoSelfTagEmoji
    from ..models.hub_info_theme import HubInfoTheme
    from ..models.hub_languages import HubLanguages
    from ..models.landing import Landing
    from ..models.stream_limits import StreamLimits


T = TypeVar("T", bound="HubInfo")


@_attrs_define
class HubInfo:
    """`GET /info`. Additive by rule: ignore fields you do not recognise. A field is `required`
    only if every published hub release sends it (v0.2.0 on): `capabilities` and `birthdays_enabled`
    arrived in v0.5.0, `emoji_count` in v0.2.1, `lan_mode` in v0.3.0, `max_attachment_bytes` in
    v0.6.0, so a client reads their absence as empty, false or unknown.

        Attributes:
            name (str):
            description (None | str):
            icon (None | str):
            public_key (str): The hub's Ed25519 identity, hex. This is the hub's ID.
            version (str): For display and "this hub is very old" warnings **only**. Never
                decide whether a feature exists by comparing this — use
                `capabilities`.
            invite_only (bool):
            min_security_level (int):
            challenge_mode (str): Known values: `off`, `click`, `puzzle`, `both`. Open: a newer hub may add one; treat an
                unknown value as a challenge you cannot answer.
            self_tags (list[str]):
            nsfw (bool):
            badges (list[HubInfoBadgesItem]): Badges other hubs issued to this hub.
            now (int | Unset): This hub's clock, unix seconds. Sign with it, never with the device's own clock, wherever
                the hub compares the signed time with its own: a recovery request's `opened_at`, a signed
                plaintext DM's `created_at`, a pairing offer's `issued_at` and `expires_at`. Absent on
                hubs up to v0.12.0.
            capabilities (list[str] | Unset): What this hub can do, e.g. `voice.alliance`, `list.cursor`. Test
                membership to decide what to offer; absent or empty means a hub
                predating capability advertising, which reads correctly as "knows
                nothing". The list only ever grows — a string never changes
                spelling or meaning once published.
                 Example: ['list.cursor', 'list.cursor.lists', 'voice.alliance', 'voice.talk'].
            canonical_url (str | Unset): The address this hub says clients should use for it. Behind a farm
                this is the hub's owner-chosen name (`https://farm.example/hub/
                MangiaDaPippo`) and it **changes** when the hub is renamed —
                re-read it whenever you refresh `/info` and update the address you
                have stored.

                Following it is safe because a hub is identified by `public_key`,
                never by its address: you change *where* you look, not who you
                believe you are talking to. Absent when the hub has no public
                address.
            landing (Landing | Unset): How the invite landing looks (hubs advertising `hub.landing`). Each field is omitted
                when unset.
            theme (HubInfoTheme | Unset): The hub theme in use (`hub.theme`), present while one is in use. The package is at
                `/hub/theme/{sha256}` and, when `has_preview`, its preview image at `/hub/theme/{sha256}/preview`.
            languages (HubLanguages | Unset):
            message_disclosures (list[HubInfoMessageDisclosuresItem] | Unset): Capability `webhooks.disclosure`. One entry
                per active outgoing webhook subscribed to a `message.*` event: where message content leaves the hub. Derived
                from the subscriptions, never a setting, so an admin cannot switch it off. Webhooks that receive no message
                content are not listed. Omitted while the list is empty.
            farm_url (str | Unset): When present, send `/auth/*` here instead of to the hub. Omitted unless set.
            self_tag_emoji (HubInfoSelfTagEmoji | Unset): Optional emoji per self-tag, keyed by tag; presentation only
                (`hub.tagemoji`).
            spoken_languages (list[str] | Unset): Language codes spoken on the hub.
            cert_requirement (HubInfoCertRequirement | Unset): Which certificates take a newcomer through the fast lane (no
                lobby, approval or challenge). Omitted while both trust lists are empty.
            sfu_url (str | Unset): Omitted unless the hub runs an SFU.
            emoji_count (int | Unset):
            rotation (HubInfoRotation | Unset): Hub key rotation payload during the transition window after a rotate-key
                ceremony (see `GET /key-rotation`). Omitted when no rotation is in progress.
            lan_mode (bool | Unset):
            lan_tls (str | Unset): Omitted unless set.
            lan_fingerprint (str | Unset): Omitted unless set.
            created_at (int | Unset): When the hub was created, unix seconds. Recorded once; for a hub that predates the
                field it is the earliest timestamp the database holds. Omitted when unknown (capability `hub.createdat`).
            timezone (str | Unset): Omitted unless set.
            birthdays_enabled (bool | Unset):
            max_attachment_bytes (int | Unset):
            max_upload_bytes (int | Unset): The most one upload to a channel may carry (banners excepted). A file past it is
                refused while it is still uploading, which a browser may report as an aborted connection, so a client checks it
                first. Absent from older hubs.
            stream_limits (StreamLimits | Unset): The most a screen share or camera may declare in `screen_share_start`
                (hubs advertising `screenshare.limits`). Each field is omitted when uncapped. Read-only on `/info` and `GET
                /hub/settings`; in `PATCH /hub` the object replaces all four, and a field left out or 0 clears it.
    """

    name: str
    description: None | str
    icon: None | str
    public_key: str
    version: str
    invite_only: bool
    min_security_level: int
    challenge_mode: str
    self_tags: list[str]
    nsfw: bool
    badges: list[HubInfoBadgesItem]
    now: int | Unset = UNSET
    capabilities: list[str] | Unset = UNSET
    canonical_url: str | Unset = UNSET
    landing: Landing | Unset = UNSET
    theme: HubInfoTheme | Unset = UNSET
    languages: HubLanguages | Unset = UNSET
    message_disclosures: list[HubInfoMessageDisclosuresItem] | Unset = UNSET
    farm_url: str | Unset = UNSET
    self_tag_emoji: HubInfoSelfTagEmoji | Unset = UNSET
    spoken_languages: list[str] | Unset = UNSET
    cert_requirement: HubInfoCertRequirement | Unset = UNSET
    sfu_url: str | Unset = UNSET
    emoji_count: int | Unset = UNSET
    rotation: HubInfoRotation | Unset = UNSET
    lan_mode: bool | Unset = UNSET
    lan_tls: str | Unset = UNSET
    lan_fingerprint: str | Unset = UNSET
    created_at: int | Unset = UNSET
    timezone: str | Unset = UNSET
    birthdays_enabled: bool | Unset = UNSET
    max_attachment_bytes: int | Unset = UNSET
    max_upload_bytes: int | Unset = UNSET
    stream_limits: StreamLimits | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str
        description = self.description

        icon: None | str
        icon = self.icon

        public_key = self.public_key

        version = self.version

        invite_only = self.invite_only

        min_security_level = self.min_security_level

        challenge_mode = self.challenge_mode

        self_tags = self.self_tags

        nsfw = self.nsfw

        badges = []
        for badges_item_data in self.badges:
            badges_item = badges_item_data.to_dict()
            badges.append(badges_item)

        now = self.now

        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        canonical_url = self.canonical_url

        landing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.landing, Unset):
            landing = self.landing.to_dict()

        theme: dict[str, Any] | Unset = UNSET
        if not isinstance(self.theme, Unset):
            theme = self.theme.to_dict()

        languages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.languages, Unset):
            languages = self.languages.to_dict()

        message_disclosures: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.message_disclosures, Unset):
            message_disclosures = []
            for message_disclosures_item_data in self.message_disclosures:
                message_disclosures_item = message_disclosures_item_data.to_dict()
                message_disclosures.append(message_disclosures_item)

        farm_url = self.farm_url

        self_tag_emoji: dict[str, Any] | Unset = UNSET
        if not isinstance(self.self_tag_emoji, Unset):
            self_tag_emoji = self.self_tag_emoji.to_dict()

        spoken_languages: list[str] | Unset = UNSET
        if not isinstance(self.spoken_languages, Unset):
            spoken_languages = self.spoken_languages

        cert_requirement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cert_requirement, Unset):
            cert_requirement = self.cert_requirement.to_dict()

        sfu_url = self.sfu_url

        emoji_count = self.emoji_count

        rotation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rotation, Unset):
            rotation = self.rotation.to_dict()

        lan_mode = self.lan_mode

        lan_tls = self.lan_tls

        lan_fingerprint = self.lan_fingerprint

        created_at = self.created_at

        timezone = self.timezone

        birthdays_enabled = self.birthdays_enabled

        max_attachment_bytes = self.max_attachment_bytes

        max_upload_bytes = self.max_upload_bytes

        stream_limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stream_limits, Unset):
            stream_limits = self.stream_limits.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "description": description,
                "icon": icon,
                "public_key": public_key,
                "version": version,
                "invite_only": invite_only,
                "min_security_level": min_security_level,
                "challenge_mode": challenge_mode,
                "self_tags": self_tags,
                "nsfw": nsfw,
                "badges": badges,
            }
        )
        if now is not UNSET:
            field_dict["now"] = now
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if canonical_url is not UNSET:
            field_dict["canonical_url"] = canonical_url
        if landing is not UNSET:
            field_dict["landing"] = landing
        if theme is not UNSET:
            field_dict["theme"] = theme
        if languages is not UNSET:
            field_dict["languages"] = languages
        if message_disclosures is not UNSET:
            field_dict["message_disclosures"] = message_disclosures
        if farm_url is not UNSET:
            field_dict["farm_url"] = farm_url
        if self_tag_emoji is not UNSET:
            field_dict["self_tag_emoji"] = self_tag_emoji
        if spoken_languages is not UNSET:
            field_dict["spoken_languages"] = spoken_languages
        if cert_requirement is not UNSET:
            field_dict["cert_requirement"] = cert_requirement
        if sfu_url is not UNSET:
            field_dict["sfu_url"] = sfu_url
        if emoji_count is not UNSET:
            field_dict["emoji_count"] = emoji_count
        if rotation is not UNSET:
            field_dict["rotation"] = rotation
        if lan_mode is not UNSET:
            field_dict["lan_mode"] = lan_mode
        if lan_tls is not UNSET:
            field_dict["lan_tls"] = lan_tls
        if lan_fingerprint is not UNSET:
            field_dict["lan_fingerprint"] = lan_fingerprint
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if timezone is not UNSET:
            field_dict["timezone"] = timezone
        if birthdays_enabled is not UNSET:
            field_dict["birthdays_enabled"] = birthdays_enabled
        if max_attachment_bytes is not UNSET:
            field_dict["max_attachment_bytes"] = max_attachment_bytes
        if max_upload_bytes is not UNSET:
            field_dict["max_upload_bytes"] = max_upload_bytes
        if stream_limits is not UNSET:
            field_dict["stream_limits"] = stream_limits

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.hub_info_badges_item import HubInfoBadgesItem
        from ..models.hub_info_cert_requirement import HubInfoCertRequirement
        from ..models.hub_info_message_disclosures_item import (
            HubInfoMessageDisclosuresItem,
        )
        from ..models.hub_info_rotation import HubInfoRotation
        from ..models.hub_info_self_tag_emoji import HubInfoSelfTagEmoji
        from ..models.hub_info_theme import HubInfoTheme
        from ..models.hub_languages import HubLanguages
        from ..models.landing import Landing
        from ..models.stream_limits import StreamLimits

        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_icon(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        icon = _parse_icon(d.pop("icon"))

        public_key = d.pop("public_key")

        version = d.pop("version")

        invite_only = d.pop("invite_only")

        min_security_level = d.pop("min_security_level")

        challenge_mode = d.pop("challenge_mode")

        self_tags = cast(list[str], d.pop("self_tags"))

        nsfw = d.pop("nsfw")

        badges = []
        _badges = d.pop("badges")
        for badges_item_data in _badges:
            badges_item = HubInfoBadgesItem.from_dict(badges_item_data)

            badges.append(badges_item)

        now = d.pop("now", UNSET)

        capabilities = cast(list[str], d.pop("capabilities", UNSET))

        canonical_url = d.pop("canonical_url", UNSET)

        _landing = d.pop("landing", UNSET)
        landing: Landing | Unset
        if isinstance(_landing, Unset):
            landing = UNSET
        else:
            landing = Landing.from_dict(_landing)

        _theme = d.pop("theme", UNSET)
        theme: HubInfoTheme | Unset
        if isinstance(_theme, Unset):
            theme = UNSET
        else:
            theme = HubInfoTheme.from_dict(_theme)

        _languages = d.pop("languages", UNSET)
        languages: HubLanguages | Unset
        if isinstance(_languages, Unset):
            languages = UNSET
        else:
            languages = HubLanguages.from_dict(_languages)

        _message_disclosures = d.pop("message_disclosures", UNSET)
        message_disclosures: list[HubInfoMessageDisclosuresItem] | Unset = UNSET
        if _message_disclosures is not UNSET:
            message_disclosures = []
            for message_disclosures_item_data in _message_disclosures:
                message_disclosures_item = HubInfoMessageDisclosuresItem.from_dict(
                    message_disclosures_item_data
                )

                message_disclosures.append(message_disclosures_item)

        farm_url = d.pop("farm_url", UNSET)

        _self_tag_emoji = d.pop("self_tag_emoji", UNSET)
        self_tag_emoji: HubInfoSelfTagEmoji | Unset
        if isinstance(_self_tag_emoji, Unset):
            self_tag_emoji = UNSET
        else:
            self_tag_emoji = HubInfoSelfTagEmoji.from_dict(_self_tag_emoji)

        spoken_languages = cast(list[str], d.pop("spoken_languages", UNSET))

        _cert_requirement = d.pop("cert_requirement", UNSET)
        cert_requirement: HubInfoCertRequirement | Unset
        if isinstance(_cert_requirement, Unset):
            cert_requirement = UNSET
        else:
            cert_requirement = HubInfoCertRequirement.from_dict(_cert_requirement)

        sfu_url = d.pop("sfu_url", UNSET)

        emoji_count = d.pop("emoji_count", UNSET)

        _rotation = d.pop("rotation", UNSET)
        rotation: HubInfoRotation | Unset
        if isinstance(_rotation, Unset):
            rotation = UNSET
        else:
            rotation = HubInfoRotation.from_dict(_rotation)

        lan_mode = d.pop("lan_mode", UNSET)

        lan_tls = d.pop("lan_tls", UNSET)

        lan_fingerprint = d.pop("lan_fingerprint", UNSET)

        created_at = d.pop("created_at", UNSET)

        timezone = d.pop("timezone", UNSET)

        birthdays_enabled = d.pop("birthdays_enabled", UNSET)

        max_attachment_bytes = d.pop("max_attachment_bytes", UNSET)

        max_upload_bytes = d.pop("max_upload_bytes", UNSET)

        _stream_limits = d.pop("stream_limits", UNSET)
        stream_limits: StreamLimits | Unset
        if isinstance(_stream_limits, Unset):
            stream_limits = UNSET
        else:
            stream_limits = StreamLimits.from_dict(_stream_limits)

        hub_info = cls(
            name=name,
            description=description,
            icon=icon,
            public_key=public_key,
            version=version,
            invite_only=invite_only,
            min_security_level=min_security_level,
            challenge_mode=challenge_mode,
            self_tags=self_tags,
            nsfw=nsfw,
            badges=badges,
            now=now,
            capabilities=capabilities,
            canonical_url=canonical_url,
            landing=landing,
            theme=theme,
            languages=languages,
            message_disclosures=message_disclosures,
            farm_url=farm_url,
            self_tag_emoji=self_tag_emoji,
            spoken_languages=spoken_languages,
            cert_requirement=cert_requirement,
            sfu_url=sfu_url,
            emoji_count=emoji_count,
            rotation=rotation,
            lan_mode=lan_mode,
            lan_tls=lan_tls,
            lan_fingerprint=lan_fingerprint,
            created_at=created_at,
            timezone=timezone,
            birthdays_enabled=birthdays_enabled,
            max_attachment_bytes=max_attachment_bytes,
            max_upload_bytes=max_upload_bytes,
            stream_limits=stream_limits,
        )

        hub_info.additional_properties = d
        return hub_info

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
