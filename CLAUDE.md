# CLAUDE.md

Guidance for working in this repo: `wavvon-sdk` (import `wavvon`), the Python
SDK for programs (bots and apps) that talk to a Wavvon hub. The design is
[sdk.md](https://github.com/Wavvon/Wavvon-docs/blob/main/docs/sdk.md); this is
its tier 1. The TypeScript SDK
([Wavvon-sdk-js](https://github.com/Wavvon/Wavvon-sdk-js)) is the reference
for surface and behaviour; this one mirrors it idiomatically. Hub code lives in
[Wavvon-server](https://github.com/Wavvon/Wavvon-server), the REST spec and
protocol docs in [Wavvon-docs](https://github.com/Wavvon/Wavvon-docs).

## Commands

```sh
python -m venv .venv && .venv/bin/pip install -e . --group dev   # .venv\Scripts on Windows
python scripts/check          # ruff check + ruff format --check + mypy --strict + pytest. Must pass before a commit.
python -m pytest -q           # tests only
python scripts/generate.py [<path-to-Wavvon-docs>] [--ref <git-ref>]   # regenerate src/wavvon/rest
python scripts/smoke_local.py # real hub binary, see below
```

Code comments in English, only where the why is not obvious. No comments in
GitHub Actions workflow files: explain choices in the commit message.

## Layers

1. **Generated REST** - `src/wavvon/rest/`, from Wavvon-docs `openapi.yaml`
   by `scripts/generate.py` (openapi-python-client, pinned in the dev group).
   Committed; never edit by hand. `SPEC_COMMIT` records the docs commit:
   `-dirty` means local edits. Excluded from ruff and from mypy
   errors.
2. **Hand-written core** - `src/wavvon/`:
   `auth.py` challenge rules and login; `retry.py` backoff; `client.py`
   `WavvonClient` (the generated client over an httpx transport that adds the
   bearer, retries and re-authenticates on 401), capabilities, app
   registration, polling, `ok()`; `pager.py`; `events.py` the WebSocket stream
   and frame TypedDicts; `webhooks.py` dispatch and outgoing-webhook
   verification, reply TypedDicts, the framework-agnostic handler and `to_asgi`;
   `identity.py` program identities (`create_program_identity`,
   `load_identity`, `ControlledIdentity`: genesis key dropped after record 0,
   controller key, device subkey and its cert, the `wavvon.identity-keys` v1
   key file shared with the JS and Go SDKs, `adopt_chain`); `control.py` the
   control chain (identity-control.md: record signing bytes and hashes,
   verification, era rules, `compare_chains`, `fork_winner`, `ControlPin`);
   `recovery.py` recovery evidence verification only (policy, request,
   attestations, phrase and friend proofs, vouch); `webauthn.py` passkey
   assertions (ES256, RS256, EdDSA); `wire.py` signing bytes, verification
   against a chain and builders of the DM envelope v3, the v2 identity
   records (subkey-cert, home-hub-list, revocation, device-retire,
   device-idle) and the device DH key record; `_crypto.py` the pure key
   derivations and AEADs; `store.py` the `StateStore` (in-memory default);
   `devices.py` (`client.devices()`, multi-device-dms.md and
   identity-control.md: this install's random device key, the explicit home
   hub list, publication, use reports, idle limits the master signs when asked,
   verified device lists, chain pins (id, sequence, head; never back) and
   device pins and their notices); `dm.py` E2E DMs (`client.dms()`: envelope
   v3 sealed once and wrapped per device through one double ratchet per pair
   of devices, the 409 `devices_changed` retry, the sender's cert checked
   against its chain); `_kept.py` the only place read and sent plaintext is
   stored. A bare seed (`identity_from_seed`) signs in as itself and has no
   devices; there is no master derivation. A program identity is its own
   master: no pairing (so no history transfer), no linking, no recovery.
   `voice/` voice
   (`client.join_voice()`): `session.py` the room, `_rtc.py` the WebRTC
   data channel over aiortc (voice-transport-v3.md), `_opus.py` the 20 ms check and the optional
   opuslib codec. Voice keys are wrapped to the device each participant
   joined with (`device_record` and `device_chain` on `voice_join`, both
   read back from the roster and checked against the pin); a bundle or key request
   that arrives before that record is held until the participant's join is
   seen.
3. **Conformance** - `tests/test_conformance.py` reads Wavvon-server
   `crates/identity/wire-vectors.json` (default `../../server/...` relative
   to the working directory, or `WAVVON_WIRE_VECTORS`). Strings starting with
   `@` refer to `fixtures`. Never copied into this repo. Missing file: loud
   skip locally, failure when `CI` is set.

## Rules the SDK must keep (sdk.md §5, §6)

- **Capabilities, never versions.** Gate features on `GET /info`
  `capabilities` and raise `UnsupportedByHubError`. Never compare `version`.
- **429 is "not now", never "no".** Retry 429/5xx/timeouts/transport errors
  with capped exponential backoff and jitter. On exhaustion raise
  `HubUnavailableError`; never turn a transient failure into an empty list,
  "not found", or any other definitive answer. A pager page that fails must
  raise, not end the list. Only transport errors and timeouts are retried;
  a programming error propagates.
- **Unknown is loud.** Unknown socket frames and dispatch types are delivered
  as an `unknown` variant with the raw payload, never dropped. `info()`
  returns the hub's JSON rather than a generated model because generated enums
  raise on a value they do not know.
- **Re-auth on its own**, with the state observable (`on_state_change`).
- **Auth challenge**: `scheme: "tagged-v2"` -> sign
  `"wavvon/auth-challenge/v2\0" || u32le(len) || server_pubkey || challenge`,
  where `server_pubkey` is the hub's own `GET /info` `public_key`, never a key
  from the challenge response (Wavvon-server#294). `"tagged-v1"` (older hubs)
  -> sign `"wavvon/auth-challenge/v1\0" || challenge`. A missing or unknown
  scheme -> `AuthSchemeError`, never a raw signature. The challenge is
  exactly 32 bytes.
- **Never send the seed** or any private key anywhere. Never invent a wire
  format: signed bytes come from wire-format.md and the vectors; a new one is
  a server-side change first. Never model a bot as an account or send
  `is_bot`. No pairing. **Nothing designates a home hub automatically**: the
  program calls `Devices.publish_home_hubs`; until then publishing and DMs
  raise `NoHomeHubError`. Voice never needs a home hub: the device record
  travels inline in `voice_join` (`Devices.voice_record`). No backward compatibility with the
  master-key model: v2 records only, `identity_id` everywhere. E2E DMs
  (`dm.py`) never fall back to plaintext; two transfers off one head of a
  peer's chain block the conversation until `accept_identity_head`, a chain
  below the pin is ignored (`ControlBehind`), and a changed device key
  blocks that device until the program accepts it. Voice
  sends only exactly-20 ms Opus and decides nothing for the program (mute,
  AFK moves and a changed device key are events and calls).
- **Events that arrive while `voice_rtc_answer` is awaited are replayed** after
  the join: a dropped `voice_key_received` there leaves a listener deaf to that
  speaker.

Code is authoritative over docs. When they disagree, follow the hub code and
report the doc bug to Wavvon-docs.

## Facts verified against the hub that the docs get wrong or omit

- The challenge is hex. The hub removes a pending challenge when verify reads
  it, so a transient verify failure restarts from a fresh challenge.
- `resume` and `hub_event` push only work on a socket whose identity had an
  app profile **when it connected** (`is_app` is read at connect). Register
  first, then `connect()`. Replay can re-deliver: drop `seq <= last`.
- The app side of a mini-app sends `app_announce` / `app_dismiss` and talks to
  players with `mini_app_message` + `to_pubkey`. `app_join` is answered by the
  hub, not the app.
- Paging: a bare array plus `limit` (default 100, max 500) and `cursor` = key
  of the previous page's last row; the key differs per endpoint (`code`,
  `public_key`, `id`); channel messages too since Wavvon-server#184.
- Outgoing-webhook HKDF input is the **decoded** secret bytes (the admin sees
  base64url without padding); the HMAC key is the 32 HKDF bytes, not hex.
- `GET /me/events` reads the audit log (Wavvon-server#183): `hub_event`
  envelopes after a `seq` cursor, 410 outside the 72-hour window, no ack.
- `POST /identity/{id}/control` and `/designation` are unauthenticated but
  answer 403 for an identity the hub has never seen: sign in there first.
  `/designation` needs the chain stored first (409 otherwise).
- The 409 `devices_changed` body still names its map `masters`, and
  `dm_devices_changed` its field `master`; both carry identity ids.
- A plaintext DM must be v2 (`message_id`, `created_at`); sent by a device
  subkey it carries `plaintext_signer_cert` (`dms.plaintext.signercert`).
- The device list carries `control`, the chain records, beside the devices.

## Smoke test

`tests/smoke.py` runs against a real hub (`WAVVON_SMOKE_HUB`,
`WAVVON_SMOKE_INVITE` for an invite whose role grants `apps.register`,
optional `WAVVON_SMOKE_CHANNEL`) as a program identity that names its home
hub. `tests/smoke_dm.py` is the DM smoke against one hub with three program
identities (one names no home hub and must publish nothing) and a second
install of one from its key file. `tests/smoke_voice.py` is the voice smoke
(sustained traffic, rotation, proximity), optionally against a Rust SDK peer
(`WAVVON_RUST_VOICE_PEER`, contract in its docstring). `scripts/smoke_local.py` copies a hub binary
(`WAVVON_HUB_BIN`, default a sibling Wavvon-server checkout's
`target/debug/wavvon-hub`) into a temp directory, boots it on a fresh database
in a PostgreSQL docker container (`WAVVON_PG_CONTAINER`, default `wavvon-pg`),
sets up a role, invite and channel as owner, runs the smoke, and kills only
the hub it started. In-process tests have missed every cross-process bug this
project has had: run it when touching auth, the socket or webhooks.

## Git

Work on `develop`; `main` is for releases. Commit in logical steps.

## Releasing

Bump `version` in `pyproject.toml` on `develop`, open a PR from `develop` to
`main`; a maintainer merges it with a merge commit. `.github/workflows/release.yml`
then builds and checks on `main`; the `publish` job runs in the GitHub
environment `pypi`, which only `main` may use and which waits for a
maintainer's approval in the Actions tab. PyPI trusted publishing is bound to
that environment, so nothing outside it can publish; there is no token. After
the upload the workflow tags `v<version>` and creates the GitHub release.
