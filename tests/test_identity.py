"""Program identities: the genesis, the key file shared with the other SDKs,
and adopting a chain read from the home hubs."""

from __future__ import annotations

import json

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from wavvon import ChainVerdict, ControlChainError, ControlRollbackError, create_program_identity, load_identity
from wavvon.control import control_record_signing_bytes
from wavvon.identity import IDENTITY_KEYS_FORMAT
from wavvon.wire import public_hex


def test_a_program_identity_is_its_own_master() -> None:
    ident = create_program_identity("bot", issued_at=1700000000)
    chain = ident.chain
    assert chain.sequence == 0 and chain.identity_id == ident.identity_id
    assert ident.identity_id != ident.public_key
    assert chain.master_subkey == ident.public_key
    assert ident.is_master and ident.is_program
    cert = ident.cert
    assert (cert["identity_id"], cert["control_seq"], cert["subkey_pubkey"]) == (ident.identity_id, 0, ident.public_key)
    assert cert["device_label"] == "bot" and cert["fallback_hubs"] == []
    chain.verify_cert(cert)
    assert create_program_identity().identity_id != ident.identity_id


def test_the_key_file_round_trips() -> None:
    ident = create_program_identity("bot")
    f = json.loads(ident.key_file_json())
    assert f["format"] == IDENTITY_KEYS_FORMAT and f["v"] == 1 and f["program"] is True
    assert f["identity_id"] == ident.identity_id and len(f["control"]) == 1
    assert "controller_seed_hex" in f and "candidate_seed_hex" not in f
    back = load_identity(json.dumps(f))
    assert (back.identity_id, back.public_key, back.is_master) == (ident.identity_id, ident.public_key, True)
    assert back.key_file() == ident.key_file()

    with pytest.raises(ValueError):
        load_identity({**f, "format": "other"})
    with pytest.raises(ControlChainError):
        load_identity({**f, "identity_id": "ab" * 32})
    with pytest.raises(ControlChainError):
        load_identity({**f, "subkey_seed_hex": "11" * 32})
    # A controller that is not the head's is dropped, not trusted.
    stale = load_identity({**f, "controller_seed_hex": "22" * 32})
    assert not stale.is_master


def test_adopting_a_chain() -> None:
    ident = create_program_identity("bot")
    ctrl, chain = ident.master("test")
    nxt = Ed25519PrivateKey.generate()
    r = {
        "identity_id": chain.identity_id,
        "sequence": 1,
        "prev_hash": chain.head_hash,
        "kind": "transfer",
        "controller_pubkey": public_hex(nxt),
        "controller_subkey": ident.public_key,
        "carried_subkeys": [ident.public_key],
        "carried_records": [],
        "issued_at": 1700000100,
        "evidence_hash": "",
        "signature": "",
    }
    r["signature"] = ctrl.sign(control_record_signing_bytes(r)).hex()
    records = [*chain.records, r]
    change = ident.adopt_chain(records)
    assert change.verdict is ChainVerdict.ADVANCES and change.transfer and change.lost_master
    assert not change.unlinked and not ident.is_master and ident.chain.sequence == 1
    assert ident.adopt_chain(records).verdict is ChainVerdict.SAME
    with pytest.raises(ControlRollbackError):
        ident.adopt_chain(records[:1])
    assert load_identity(ident.key_file()).chain.sequence == 1
