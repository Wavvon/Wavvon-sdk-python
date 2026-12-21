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


class ControlChainError(WavvonError):
    """A control chain that does not verify, or a record that does not extend
    it (identity-control.md sections 4-6)."""

    def __init__(self, message: str) -> None:
        super().__init__(f"control chain: {message}")
        self.detail = message


class ControlRollbackError(WavvonError):
    """A hub served a control chain whose head is below the one this program
    has seen: it is behind, or hiding newer records. The chain is refused."""

    def __init__(self, identity_id: str, pinned_sequence: int, served_sequence: int, hub_url: str = "") -> None:
        hub = hub_url or "a hub"
        super().__init__(
            f"{hub} served control sequence {served_sequence} for {identity_id}, "
            f"below the {pinned_sequence} already seen"
        )
        self.identity_id = identity_id
        self.pinned_sequence = pinned_sequence
        self.served_sequence = served_sequence
        self.hub_url = hub_url


class IdentityConflictError(WavvonError):
    """Two transfers extend the same head of an identity, possible only with a
    stolen controller key. The conversation with it is blocked until the
    program calls `Devices.accept_identity_head`."""

    def __init__(self, identity_id: str, pinned_head: str, fetched_head: str) -> None:
        super().__init__(f"two control records extend the same head of {identity_id}: an identity conflict")
        self.identity_id = identity_id
        self.pinned_head = pinned_head
        self.fetched_head = fetched_head


class NoIdentityControlError(WavvonError):
    """The call needs a controlled identity (`create_program_identity`,
    `load_identity`), and the client signs in with a bare key."""

    def __init__(self) -> None:
        super().__init__("this needs a controlled identity (create_program_identity or load_identity), not a bare key")


class NotMasterError(WavvonError):
    """Only the master device signs certs, unlinks, idle limits, the home hub
    list and transfers, and this device is not the master."""

    def __init__(self, what: str) -> None:
        super().__init__(f"only the master device can {what}")
        self.what = what


class NoHomeHubError(WavvonError):
    """The identity has no home hub yet. DMs and voice keys wait for one: the
    program names it with `Devices.publish_home_hubs`. Nothing is chosen for
    it."""

    def __init__(self) -> None:
        super().__init__("choose a home hub first (Devices.publish_home_hubs): this identity has none")


class DeviceDetachedError(WavvonError):
    """This device was unlinked (for going unused, retired by the master, or
    cut off by a recovery). Its DM key stays until the program calls
    `devices.retire()`. `must_relink` is False on the master device, which
    then publishes a new device key on its next `start`; True on any other,
    which has to be linked again."""

    def __init__(self, device_id: str, idle_days: int | None = None, must_relink: bool = False) -> None:
        super().__init__(f"device {device_id} was detached")
        self.device_id = device_id
        self.idle_days = idle_days
        self.must_relink = must_relink


class DmErrorReason(StrEnum):
    NOT_SIGNED_BY_SENDER = "not_signed_by_sender"
    """The envelope is not signed by the member the hub names as its sender,
    directly or through a cert live under its control chain, or by the sending device."""
    NOT_FOR_THIS_DEVICE = "not_for_this_device"
    """No slot for this device: sealed before it was linked, or sent by this device itself."""
    UNKNOWN_DEVICE = "unknown_device"
    """The sending device is not a known device of its sender."""
    DEVICE_BLOCKED = "device_blocked"
    """The sending device's key changed since it was pinned."""
    IDENTITY_CONFLICT = "identity_conflict"
    """Two transfers extend the sender's control chain; blocked until
    `Devices.accept_identity_head`."""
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
