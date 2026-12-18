"""Where the SDK keeps state it must not lose: this install's device key, the
master and device pins, the DM ratchet sessions and the plaintext already read."""

from __future__ import annotations

from typing import Protocol


class StateStore(Protocol):
    """A byte-valued key/value store. Keys are opaque strings the SDK chooses
    (`device/self`, `master/<pubkey>`, `devs/<master>`,
    `dr3/<conv>/<device>/<device>`, `own/<message>`, `rx/<message>`, ...);
    values are JSON.

    Losing it makes a new device and leaves older messages unreadable,
    so a persistent implementation should make `put` durable before it
    returns. The methods are synchronous and called from the event loop."""

    def get(self, key: str) -> bytes | None: ...
    def put(self, key: str, value: bytes) -> None: ...
    def delete(self, key: str) -> None: ...


class MemoryStore:
    """The default: lost when the process ends."""

    def __init__(self) -> None:
        self._m: dict[str, bytes] = {}

    def get(self, key: str) -> bytes | None:
        return self._m.get(key)

    def put(self, key: str, value: bytes) -> None:
        self._m[key] = bytes(value)

    def delete(self, key: str) -> None:
        self._m.pop(key, None)
