# Changelog

All notable changes to dots-app are recorded here, newest first. Entries are added when a change ships. Nothing is backdated.
## 2026-12-24: Holder gate raised to 1M $DOTs

### Changed

- Holder gate now requires at least 1M $DOTs.


## 2026-12-23: Universe growth

The Universe map at dots.pm/universe now holds 98 universes. It started at 30, passed 88 earlier today, and kept growing on its own as visitors used the chat. 28 universes carry recorded activity: 61 model runs across 10 distinct models. Each universe is built from the model sequence its visitor actually used, so the map is the product in use, visible in real time.

## 2026-12-23: Web search

- Web search is live in the chat at dots.pm/chat. A toggle next to the composer lets the model search the web in real time while it answers, and the sources are listed under the reply.
- Web search is for holders only, under the same server-side gate as the rest of the chat. It switches off in Private mode.
- The roadmap in this repository now lists web search under "Built and public now". The hosted MCP is next.

## 2026-12-23: Footer

- A new footer is live across dots.pm: Product, Resources and Legal columns, the contract address bar repeated at the bottom of the page, and the closing line "© 2026 DOTs · Robinhood Chain". Every link in it resolves.
- The landing mirror in this repository (index.html and style.css at the root) is updated to the exact files served at dots.pm.

## 2026-12-22: Gateway

- The Gateway is live at dots.pm/gateway: an OpenAI-compatible API endpoint at dots.pm/v1 for holders.
- Authentication is by wallet signature with a nonce; there are no API keys. The gate requires holding at least 1 $DOTs.
- The model list is public: GET dots.pm/v1/models returns the full catalog of 448 models in the OpenAI list shape.

## 2026-12-22: Landing and chat

- The home page at dots.pm is now an explanatory landing: what DOTs is, how the gate works, and one "Open the chat" action.
- The chat moved to dots.pm/chat. The model picker starts closed on load.

## 2026-12-22: Contract bar

- The landing carries a contract bar on its first screen: the full $DOTs contract address with a copy button, plus links to X and GitHub. There is no buy button in the bar.

## 2026-12-22: Access model

- The free trial is 50 messages in total, not per day: anyone can open the chat with no wallet and send 50 messages; the next message returns the trial limit. Holding 1M+ $DOTs removes the limit. This entry states the live model and supersedes the per-day wording in the entries below.

## 2026-12-22: Apps

DOTs is installable as a web app from dots.pm/app. Add it to the home screen on Android and iOS, or install it from the browser on Mac, Windows, and Linux. The native apps are built from the same live product: desktop for macOS, Windows, and Linux, mobile for Android and iOS. Google Play and the App Store are next: the developer accounts are in enrollment.

The top bar now carries a Get the app entry with the Apple, Google Play and Windows marks, so the downloads read at a glance.

## 2026-12-22: DOTs Universe

- DOTs Universe is live at dots.pm/universe: a living 3D universe of the full catalog, 448 models from 57 providers.
- Enter from the landing, where it says Universe.
- Made by DOTs Models API.

## 2026-12-22: Attachments

- Attachments are live in the chat: attach images, text and code files, or PDFs, up to 3 files per message and 10 MB each, and the model works with the file in the same conversation.
- Corrected files come back in the chat: when the model returns a fixed version of an attached file, the chat offers it as a download (saved as name.fixed.ext).
- Images go only to models that accept image input (321 of the 448); the picker marks the others, and the server rejects a mismatch with MODEL_NO_VISION. PDF text is extracted on the server. Files are processed in memory and never stored.
- Private mode covers attachments: with it on, attachments travel only to zero data retention routes. The API takes the same files as content parts, images as inline data URLs only; external image URLs are rejected. Models review and correct code as text; this update does not run code.

## 2026-12-22: Private mode

- Private mode is live in the web chat: a Private toggle next to the model picker. With it on, requests are routed only to endpoints with a zero data retention policy, and DOTs stores nothing from the conversation.
- 225 of the 448 catalog models have a zero data retention route. In the picker, models without one are marked "No zero data retention route" and cannot be selected while Private mode is on; the server rejects them too.
- The API accepts the same mode with "private": true in POST /v1/chat/completions (holders only), with the same model restriction.
- Docs, Privacy and Developers pages updated; the model catalog now marks zero retention models.

## 2026-12-22: FOMO Team Tag

### Added

- FOMO granted DOTs its Team Tag. The $DOTs token page on FOMO now identifies the team behind the project.
- The product the tag points to is unchanged and live: one chat with 448 models from 57 providers, a free guest trial of 50 messages in total with no wallet, and unlimited chat for wallets holding at least 1 $DOTs.

## 2026-12-21: Access update: the trial needs no wallet

Trying DOTs no longer requires a wallet. Anyone can open the web chat and use 50 free messages in total, with no wallet needed. Connecting a wallet is now only the holder path: holding 1+ $DOTs gives unlimited use. The API /v1 is holder-only.

## 2026-12-21: Access update: free trial

DOTs is now open to try without the token: open the chat and get 50 free messages in total; holding 1+ $DOTs removes the limit (unlimited use). The gate, catalog (448 models, 57 providers) and fee model (4%: 3% inference fund, 1% Pons) are unchanged.

## 2026-12-21: Launch day status

DOTs launched today, Monday, December 21, 2026, at 12:00 PM (America/Caracas), and the platform is stable. This entry records the verified state of the launch at the end of the launch window.

### Launch record

- The $DOTs token is live on Robinhood Chain (4663). Contract: 0xb111fbee2ffd9b7f7641e10ca9b16c7d089166ca, published on the protocol page of dots.pm and in docs/protocol.md of this repository.
- The holder gate opened at launch: connect a wallet, sign an ownership message, and hold at least 1 $DOTs to open the chat.
- The tokens held by the dev wallets were burned on launch day, sent to the burn address and out of circulation.

### Platform status

- Chat, model catalog, holder gate and API are live and were verified at repeated checks through the launch window: the status endpoint reports the gate live on chain 4663, inference connected, and the full catalog of 448 models from 57 providers.
- Every public page of dots.pm (home, protocol, docs, terms, privacy, models, developers, security) serves correctly, with the contract address published and no pre-launch wording remaining.
- Free means free in production, as designed: no per-wallet usage caps, no accounts, no subscriptions, no per-use charges. Every holder uses the full catalog on the same terms, and the trading fees fund the inference.

### Documentation

- All four repositories of the organization were updated on launch day: this application, the model catalog, the organization hub and the profile, with live status and the contract address throughout.

## 2026-12-21: Launch

DOTs opens to holders.

### Added

- Chat at dots.pm, open to wallets holding at least 1 $DOTs on Robinhood Chain.
- Model picker with the full launch catalog: 448 models from 57 providers, every model available to every holder on the same terms.
- Holder gate: connect a wallet, sign an ownership message, and hold at least 1 $DOTs to open the chat. Balance re-checked on a schedule during open sessions.
- OpenAI-compatible API for holders, authenticated by wallet signature or session token, with runnable examples under [examples](examples/).
- Free means free: no per-wallet usage caps, equal for every holder.
- Fee loop: trading $DOTs carries a 4% fee: 3% to the inference fund, 1% to Pons. The fund pays for holder inference.
- Product documentation in this repository: access, fees, models, security, API reference, protocol, and roadmap under [docs](docs/).
- Token contract address: 0xb111fbee2ffd9b7f7641e10ca9b16c7d089166ca, published on the protocol page (https://dots.pm/protocol) and in [docs/protocol.md](docs/protocol.md).
