# Changelog

All notable changes to dots-app are recorded here, newest first. Entries are added when a change ships. Nothing is backdated.

## 2026-12-21: Launch

DOTs opens to holders.

### Added

- Single-screen chat at dots.pm, open to wallets holding at least 1 $DOTs on Robinhood Chain. The first screen is the chat; there is no landing page.
- Model picker with the full launch catalog: 448 models from 57 providers, every model available to every holder on the same terms.
- Holder gate: connect a wallet, sign an ownership message, and hold at least 1 $DOTs to open the chat. Balance re-checked on a schedule during open sessions.
- OpenAI-compatible API for holders, authenticated by wallet signature or session token, with runnable examples under [examples](examples/).
- Free means free: no per-wallet usage caps, equal for every holder.
- Fee loop: trading $DOTs carries a 4% fee: 3% to the inference fund, 1% to Pons. The fund pays for holder inference.
- Product documentation in this repository: access, fees, models, security, API reference, protocol, and roadmap under [docs](docs/).
- Token contract address: 0xb111fbee2ffd9b7f7641e10ca9b16c7d089166ca, published on the protocol page (https://dots.pm/protocol) and in [docs/protocol.md](docs/protocol.md).
