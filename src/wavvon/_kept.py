"""The plaintext of DMs this device has already read or sent, kept in the
StateStore. This is the one place that writes or reads it.

It is kept because a double ratchet spends a message key on its first read, so
a message read once cannot be decrypted again, and a ratchet cannot read its
own output at all. Whether read plaintext should rest in the store is a
decision still open with the project owner (the reference SDKs keep it too);
changing it means changing only this file."""

from __future__ import annotations

import json
from typing import Any

_SENT = "own/"
_RECEIVED = "rx/"


def _encode(content: str, attachments: list[Any]) -> bytes:
    body: dict[str, Any] = {"content": content}
    if attachments:
        body["attachments"] = attachments
    return json.dumps(body, separators=(",", ":")).encode()


def keep_sent(store: Any, message_id: str, content: str, attachments: list[Any]) -> bool:
    """Stores what this device sent; False when the copy could not be stored."""
    try:
        store.put(_SENT + message_id, _encode(content, attachments))
    except Exception:
        return False
    return True


def has_sent(store: Any, message_id: str) -> bool:
    """Whether what this device sent is kept; a store that cannot say counts as yes."""
    try:
        return store.get(_SENT + message_id) is not None
    except Exception:
        return True


def forget_sent(store: Any, message_id: str) -> None:
    try:
        store.delete(_SENT + message_id)
    except Exception:
        return


def keep_received(store: Any, message_id: str, content: str, attachments: list[Any]) -> None:
    """Stores a message this device decrypted. A failure is ignored: the message
    was read, and only a later re-read would miss it."""
    try:
        store.put(_RECEIVED + message_id, _encode(content, attachments))
    except Exception:
        return


def kept_plaintext(store: Any, message_id: str) -> bytes | None:
    """The kept JSON of a message, sent or received, or None."""
    raw: bytes | None = store.get(_SENT + message_id)
    if raw is None:
        raw = store.get(_RECEIVED + message_id)
    return raw
