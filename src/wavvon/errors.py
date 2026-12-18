from __future__ import annotations

from enum import StrEnum


class WavvonError(Exception):
    """Base class: every error this SDK raises on purpose is one of these."""


class UnsupportedByHubError(WavvonError):
    """The hub does not advertise a capability the call needs. Never a version check."""

    def __init__(self, capability: str) -> None:
        super().__init__(f'this hub does not advertise the "{capability}" capability')
        self.capability = capability


class HubUnavailableError(WavvonError):
    """The hub could not be reached or kept saying "not now" (429, 5xx, timeout,
    network) until the retry budget ran out. This is not an answer: the request
    may succeed later, and nothing about the resource can be concluded from it."""

    def __init__(self, message: str, last_status: int | None = None) -> None:
        super().__init__(message)
        self.last_status = last_status


class HubError(WavvonError):
    """A definitive refusal from the hub (4xx other than 429)."""

    def __init__(self, status: int, body: str) -> None:
        super().__init__(f"hub answered {status}: {body}")
        self.status = status
        self.body = body


class AuthSchemeError(WavvonError):
    """The challenge could not be answered safely (missing or unknown scheme)."""


class ReplayUnavailableError(WavvonError):
    """A poll cursor is older than the hub's 72-hour window: events after it
    were missed and cannot be replayed. Resynchronise from REST, then poll
    without a cursor."""

    def __init__(self, earliest_seq: int, earliest_at: int) -> None:
        super().__init__(f"events before seq {earliest_seq} are outside the hub's replay window")
        self.earliest_seq = earliest_seq
        self.earliest_at = earliest_at


class WebhookVerificationError(WavvonError):
    """A webhook request failed verification; answer it with 401 and do nothing."""


class RecipientHasNoDevicesError(WavvonError):
    """A peer has no live device the program may seal to, so nothing can be
    encrypted to it. Never sent in the clear instead."""

    def __init__(self, public_key: str) -> None:
        super().__init__(f"{public_key} has no device to encrypt to")
        self.public_key = public_key


class MasterChangedError(WavvonError):
    """The devices of `public_key` now chain to another master than the one
    pinned for it. The conversation is blocked until the program calls
    `Devices.accept_master`."""

    def __init__(self, public_key: str, pinned: str, fetched: str) -> None:
        super().__init__(f"the master of {public_key} changed (pinned {pinned}, now {fetched})")
        self.public_key = public_key
        self.pinned = pinned
        self.fetched = fetched


class DeviceDetachedError(WavvonError):
    """This device was unlinked by its home hubs for going unused. Its DM key
    is deleted; the next `Devices.start` publishes a new device. `must_relink`
    is False for a program: it holds the phrase."""

    def __init__(self, device_id: str, idle_days: int | None = None, must_relink: bool = False) -> None:
        super().__init__(f"device {device_id} was detached")
        self.device_id = device_id
        self.idle_days = idle_days
        self.must_relink = must_relink


class DmErrorReason(StrEnum):
    NOT_SIGNED_BY_SENDER = "not_signed_by_sender"
    """The envelope is not signed by the member the hub names as its sender, or by the sending device."""
    NOT_FOR_THIS_DEVICE = "not_for_this_device"
    """No slot for this device: sealed before it was linked, or sent by this device itself."""
    UNKNOWN_DEVICE = "unknown_device"
    """The sending device is not a known device of its sender."""
    DEVICE_BLOCKED = "device_blocked"
    """The sending device's key changed since it was pinned."""
    MASTER_CHANGED = "master_changed"
    """The sender's devices chain to another master than the one pinned."""
    DEVICES_CHANGED = "devices_changed"
    """The hub kept refusing the device lists the message was sealed to."""
    MALFORMED = "malformed"
    DECRYPTION_FAILED = "decryption_failed"
    NO_PEER = "no_peer"
    PEER_CHANGED = "peer_changed"
    """The conversation's other member is not the one first seen."""
    NO_SESSION = "no_session"
    TOO_MANY_SKIPPED = "too_many_skipped"


class DmError(WavvonError):
    """Why one DM could not be read or sent. Per message: a program keeps going."""

    def __init__(self, reason: DmErrorReason, detail: str = "") -> None:
        super().__init__(f"{reason.value}: {detail}" if detail else reason.value)
        self.reason = reason
        self.detail = detail
