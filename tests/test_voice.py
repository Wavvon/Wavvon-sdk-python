from __future__ import annotations

import asyncio
import os
from typing import Any

import httpx
import pytest

from wavvon import InvalidDeviceRecordError, RecipientHasNoDevicesError, WavvonClient, create_program_identity
from wavvon import _crypto as c
from wavvon.voice import Audio, BadFrameError, BadPositionError, UnknownZoneError, Voice
from wavvon.voice._opus import check_20ms, opus_duration_micros
from wavvon.voice.session import Participant, Zone, _OwnKey


def test_opus_durations() -> None:
    assert opus_duration_micros(b"\xf8" + b"x" * 10) == 20_000  # CELT FB 20 ms, one frame
    assert opus_duration_micros(b"\xf9\x00\x00") == 40_000  # code 1: two 20 ms frames
    assert opus_duration_micros(bytes([(1 << 3) | 0, 0])) == 20_000  # SILK NB 20 ms
    check_20ms(b"\xf8abc")
    with pytest.raises(ValueError):
        check_20ms(b"\xf9abc")
    with pytest.raises(ValueError):
        check_20ms(b"")


class _FakeStream:
    def __init__(self) -> None:
        self.sent: list[dict[str, Any]] = []

    async def send(self, msg: dict[str, Any]) -> None:
        self.sent.append(msg)

    async def close(self) -> None:
        pass


class _FakeSession:
    def __init__(self) -> None:
        self.datagrams: list[bytes] = []

    def send_datagram(self, b: bytes) -> None:
        self.datagrams.append(b)

    async def close(self) -> None:
        pass


def room() -> tuple[Voice, _FakeStream, _FakeSession]:
    client = WavvonClient("http://localhost:1", seed=os.urandom(32))
    stream, sess = _FakeStream(), _FakeSession()
    v = Voice(client, stream, None, "chan")  # type: ignore[arg-type]
    v._sess = sess  # type: ignore[assignment]
    v._in_room = True
    v._own = _OwnKey(os.urandom(32), os.urandom(4), 1)
    return v, stream, sess


async def test_send_is_paced_and_ts_advances() -> None:
    v, stream, sess = room()
    started = asyncio.get_running_loop().time()
    for _ in range(6):
        await v.send_opus(b"\xf8" + b"x" * 20)
    took = asyncio.get_running_loop().time() - started
    assert 0.08 <= took < 0.3  # five 20 ms slots after the first
    assert len(sess.datagrams) == 6
    headers = [c.voice_packet_open(v._own.key, v._own.salt, d)[:3] for d in sess.datagrams]
    assert [h[1] for h in headers] == list(range(6))
    assert [h[2] for h in headers] == [960 * n for n in range(6)]
    assert [m["speaking"] for m in stream.sent if m["type"] == "voice_speaking"] == [True]


async def test_refuses_what_listeners_cannot_play() -> None:
    v, _, sess = room()
    with pytest.raises(BadFrameError):
        await v.send_opus(b"\xf9\x00\x00")
    assert sess.datagrams == []


async def test_muted_sends_nothing_but_keeps_pace() -> None:
    v, _, sess = room()
    v.set_muted(True)
    await v.send_opus(b"\xf8abc")
    assert sess.datagrams == []


async def test_receive_replay_watermark_and_forgery() -> None:
    v, _, _ = room()
    key, salt = os.urandom(32), os.urandom(4)
    v._roster = {7: Participant("peer", 7)}
    v._remote = {("peer", 1): (key, salt)}

    def downlink(ctr: int, body: bytes = b"\xf8hello") -> bytes:
        return (7).to_bytes(2, "big") + b"\x00" + c.voice_packet_seal(key, salt, 1, ctr, 960 * ctr, body)

    v._handle_datagram(downlink(0))
    v._handle_datagram(downlink(0))  # replay
    forged = bytearray(downlink(5))
    forged[-1] ^= 1
    v._handle_datagram(bytes(forged))  # must not move the watermark
    v._handle_datagram(downlink(1))
    got = [v._events.get_nowait() for _ in range(v._events.qsize())]
    assert [(e.ctr, e.opus) for e in got if isinstance(e, Audio)] == [(0, b"\xf8hello"), (1, b"\xf8hello")]
    v.set_deafened(True)
    v._handle_datagram(downlink(2))
    assert v._events.empty()


async def test_position_checks_and_coalescing() -> None:
    v, _, _ = room()
    v._zones = [Zone("z", "zone", "2d")]
    with pytest.raises(UnknownZoneError):
        v.set_position("nope", [1, 2])
    with pytest.raises(BadPositionError):
        v.set_position("z", [1, 2, 3])
    for i in range(5):
        v.set_position("z", [float(i), 0.0])
    assert v._position == ("z", [4.0, 0.0])


def _cert_hub() -> httpx.MockTransport:
    def handle(req: httpx.Request) -> httpx.Response:
        if req.url.path == "/info":
            return httpx.Response(200, json={"public_key": "aa", "capabilities": []})
        if req.url.path == "/auth/challenge":
            return httpx.Response(200, json={"challenge": "00" * 32, "scheme": "tagged-v2"})
        if req.url.path == "/auth/verify":
            return httpx.Response(200, json={"token": "t", "scope": "member"})
        return httpx.Response(200, json={})

    return httpx.MockTransport(handle)


async def test_a_key_is_unwrapped_only_with_the_record_its_sender_joined_with() -> None:
    hub = _cert_hub()
    alice_id, bob_id = create_program_identity("alice"), create_program_identity("bob")
    alice = WavvonClient("http://hub.test", identity=alice_id, transport=hub)
    bob = WavvonClient("http://hub.test", identity=bob_id, transport=hub)
    alice_rec, bob_rec = alice.devices().own_record(), bob.devices().own_record()
    v = Voice(bob, _FakeStream(), None, "c")  # type: ignore[arg-type]
    v._record = bob_rec
    key, salt = os.urandom(32), os.urandom(4)
    ct, nonce = alice.devices().voice_key_wrap(bytes.fromhex(bob_rec["dh_pubkey_hex"]), "c", key, salt, 7)
    frm = alice_id.identity_id

    def received(recipient_device: str) -> dict[str, Any]:
        return {
            "channel_id": "c",
            "from_pubkey": frm,
            "from_sender_id": 5,
            "sender_device_id": alice_rec["device_id"],
            "recipient_device_id": recipient_device,
            "ciphertext_hex": ct.hex(),
            "nonce_hex": nonce.hex(),
        }

    # Wrapped to another of bob's devices: not this one's.
    v._handle_voice("voice_key_received", received("f" * 32))
    assert not v._waiting
    # Before alice's join is seen: held, not dropped.
    v._handle_voice("voice_key_received", received(bob_rec["device_id"]))
    assert len(v._waiting[frm]) == 1 and not v._remote
    joined = {"public_key": frm, "sender_id": 5, "device_record": alice_rec, "device_chain": alice_id.control_chain}
    v._handle_voice("voice_participant_joined", {"channel_id": "c", "participant": joined})
    assert v._remote[(frm, 7)] == (key, salt)
    assert v._roster[5].device_id == alice_rec["device_id"]

    # The same device id with another key is skipped and reported.
    v._records[frm] = {**alice_rec, "dh_pubkey_hex": bob_rec["dh_pubkey_hex"]}
    v._checked.clear()
    got = v._device_key(frm)
    assert got is not None and got[1] is not None

    # A record without the chain it was certified under does not verify for
    # a stranger, and neither does one presented under another identity.
    stranger = create_program_identity("carol")
    v._records[stranger.identity_id] = alice_rec
    v._chains[stranger.identity_id] = stranger.control_chain
    v._checked.clear()
    got = v._device_key(stranger.identity_id)
    assert got is not None and isinstance(got[1], InvalidDeviceRecordError)
    carol = WavvonClient("http://hub.test", identity=stranger, transport=hub)
    v._records[stranger.identity_id] = carol.devices().own_record()
    v._chains[stranger.identity_id] = []
    got = v._device_key(stranger.identity_id)
    assert got is not None and isinstance(got[1], RecipientHasNoDevicesError)
    await carol.aclose()
    await alice.aclose()
    await bob.aclose()
