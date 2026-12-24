![DOTs](assets/hero-banner.png)


# DOTs: dots-app

[![Models](https://img.shields.io/badge/models-448-4c6a7a)](https://dots.pm/v1/models)
[![Providers](https://img.shields.io/badge/providers-57-4c6a7a)](https://dots.pm/models)
[![Chain](https://img.shields.io/badge/chain-Robinhood%204663-4c6a7a)](https://dots.pm/protocol)
[![Trading fee](https://img.shields.io/badge/trading%20fee-4%25-4c6a7a)](https://dots.pm/protocol)
[![Status](https://img.shields.io/badge/status-live-brightgreen)](https://dots.pm)

Every major model in one chat, free for holders: connect your wallet, hold 1 $DOTs, and chat. Trading fees pay for the inference.

DOTs is one chat with every major model, free for holders on Robinhood Chain. Its product is a chat: a single screen with a chat window and a model picker holding 448 models from 57 providers, grouped by provider in one list. Inference is free for holders. No accounts, no subscriptions, no pay-per-use billing. The token's trading fees fund the inference.

Anyone can try DOTs with no wallet: the first 50 messages are free. Holding at least 1 $DOTs removes the limit.

## Quickstart

1. Open [dots.pm](https://dots.pm) and open the chat. With no wallet, the first 50 messages are free.
2. For unlimited use, connect a wallet on Robinhood Chain and hold at least 1 $DOTs in that wallet. The balance is checked on-chain.
3. Sign the connect message with your wallet. The signature proves you control the address; it is not a transaction and moves no funds.
4. Pick any model from the picker and write. There is no per-message price.

Developers: the same gate protects an OpenAI-compatible API. Endpoints, authentication and examples are documented at [dots.pm/developers](https://dots.pm/developers) and on the [Gateway page](https://dots.pm/gateway).

## The live app

The two captures below are the chat at [dots.pm/chat](https://dots.pm/chat), taken on December 20, 2026, with no wallet connected. The home page at dots.pm is an explanatory landing; the chat itself lives at /chat.

![The DOTs chat at dots.pm: headline, mercury drop background, empty conversation, model picker set to Claude Opus 5.5](assets/screenshot-app.png)

The chat in its opening state: headline, the mercury drop, the conversation area, and the composer with the model picker.

![The DOTs model picker open at dots.pm, showing the Anthropic group with Claude Opus 5.5 selected](assets/screenshot-picker.png)

The model picker open on the Anthropic group. The full catalog is 448 models from 57 providers, in one list, on the same terms for every holder.

## Interface artwork

![The DOTs chat artwork: a mercury drop deforming beside the chat panel](assets/chat-art.png)

Artwork of the DOTs chat surface: the mercury drop beside the conversation panel. The working product is the chat itself at [dots.pm/chat](https://dots.pm/chat).

## How DOTs works

![How DOTs works: connect your wallet, hold at least 1 $DOTs, chat free with every major model](assets/how-it-works.png)

Three steps: connect, hold, chat. The gate behind them is explained in [docs/access.md](docs/access.md).

![The DOTs fee loop: trading carries a 4% fee, 3% to the inference fund and 1% to Pons; the fund pays for inference and holders chat free](assets/fee-loop.png)

The fee loop: trading funds the inference that holders use for free. The full split is in the Fee split section of this page and in [docs/protocol.md](docs/protocol.md).


## Features

- **Landing plus chat.** The home page at dots.pm explains the product and carries the full contract address with a copy button; the chat lives at dots.pm/chat, one click away.
- **One catalog.** 448 models from 57 providers at launch, grouped by provider in a single picker.
- **Free trial, no wallet.** The first 50 messages are free for anyone, with no wallet and no account. The limit is a total, not a daily allowance.
- **Free for holders.** A connected wallet holding at least 1 $DOTs uses the chat at no per-use cost, with no limit.
- **Private mode.** A toggle in the chat routes requests only to endpoints with a zero data retention policy; DOTs stores nothing from the conversation. Models without a zero retention route are marked and cannot be selected while it is on.
- **Web search.** A toggle in the chat lets the model search the web while it answers. The sources behind the reply are listed under it, so each claim can be checked where it came from. Web search is for holders only, and it switches off in Private mode.
- **Attachments.** Attach images, text and code files, or PDFs (up to 3 files per message, 10 MB each) and the model works with the file in the same conversation. Files are processed in memory and never stored.
- **DOTs Universe.** A living 3D universe of the full catalog at dots.pm/universe.
- **Gateway.** An OpenAI-compatible API at dots.pm/v1 for holders, authenticated by wallet signature with no API keys. The model list is public at dots.pm/v1/models.
- **Apps.** DOTs is installable as a web app from dots.pm/app, and native apps are built from the same live product for macOS, Windows, Linux, Android and iOS. The top bar carries a Get the app entry.
- **No accounts.** The wallet address is the identity. A signature proves control; nothing is registered.
- **Streaming answers.** Responses stream into the conversation as they are generated.
- **Temporary chats.** A chat marked temporary is not stored in the chat history.
- **The product mark.** The mercury drop is the DOTs mark; the interface background is a looping video of it.
- **Equal terms.** Every holder sees the same catalog. Balance size does not unlock models, and there are no per-wallet usage caps.
- **Server-side gate.** There are no per-wallet usage caps. The holder gate is enforced on the server, where it cannot be bypassed from the browser.

## How it works

1. **Connect.** The wallet is the only credential. A signature proves ownership; no account is created.
2. **Hold.** The server checks the wallet's $DOTs balance on Robinhood Chain. At least 1 $DOTs opens unlimited use.
3. **Chat.** Pick any model from the catalog and start. The balance is re-checked on a schedule while the session is open.

Free means free: no per-wallet usage caps. See [docs/access.md](docs/access.md).

## Architecture

The application is a small server with a browser client. The browser never holds service credentials and never talks to model endpoints directly. Every request passes through the holder gate before it reaches the model gateway.

```mermaid
flowchart LR
    U[Holder browser] --> S[DOTs app server]
    S --> G[Holder gate]
    G --> C[Balance check on Robinhood Chain]
        G --> L[Approved request]
    L --> A[Model gateway]
    A --> M[Model catalog: 448 models grouped by provider]
    M --> R[Streamed response]
    R --> U
```

Components:

| Component | Job |
| --- | --- |
| Browser client | Renders the landing, the chat, the model picker, and the mercury-drop background video. Holds no service credentials. |
| App server | Serves the client, owns sessions, and enforces policy before any model call is made. |
| Holder gate | Verifies the wallet signature and the $DOTs balance. Opens or closes the session. |
| No usage caps | Free means free: no per-wallet usage caps, equal for every holder. |
| Model gateway | Routes an approved request to the selected model and streams the answer back. |
| Model catalog | The provider-grouped list of models offered to holders. Maintained as a public record in [dots-models](https://github.com/dots-ai-labs/dots-models). |

Design rules that follow from this shape:

- Policy is enforced on the server, never trusted to the browser.
- The gate decision comes before the model call, every time.
- If the gate fails, the chat returns an explicit status, not a silent error.

## Fee split

Trading $DOTs carries a 4% fee: 3% to the inference fund, 1% to Pons.

| Destination | Share | Purpose |
| --- | --- | --- |
| Inference fund | 3% | Pays for holder inference |
| Pons | 1% | Launch platform fee |
| **Total** | **4%** | |

Trading activity funds usage, and usage is the reason to hold. The full fee policy, including what happens when the fund is under pressure, is in [docs/fees.md](docs/fees.md).

## Model catalog

The catalog carries 448 models from 57 providers at launch: frontier models, mid-tier generalists, and low-cost, high-volume models, all in one picker. The catalog is grouped by provider and updated as new models ship. Every model in the picker is available to every holder on the same terms.

The catalog is documented in the [dots-models](https://github.com/dots-ai-labs/dots-models) repository and summarized for users in [docs/models.md](docs/models.md). The live list, in the OpenAI list shape, is public at [dots.pm/v1/models](https://dots.pm/v1/models).

## Testing

Every release passes the Bench before it ships: an autonomous adversarial test run driven by the strongest models in the catalog. Findings are validated with working proofs of concept, fixed, and retested; the release stays blocked until the retest passes. Each release carries its test record. See [Testing](docs/testing.md).

## Documentation

- [Access: the holder gate](docs/access.md)
- [Fees: the 4% split and the inference fund](docs/fees.md)
- [Models: picking a model and how the catalog is organized](docs/models.md)
- [Security: the gate design](docs/security.md)
- [Attachments: files in the chat](docs/attachments.md)
- [API reference: authentication, endpoints, errors](docs/api.md)
- [API examples: curl, Python, and JavaScript](examples/)
- [Protocol: the fee loop, the gate, and contracts](docs/protocol.md)
- [Roadmap: built, opened at launch, and after launch](docs/roadmap.md)
- [Testing](docs/testing.md)
- On the site: [Docs](https://dots.pm/docs), [Protocol](https://dots.pm/protocol), [Developers](https://dots.pm/developers), [Models](https://dots.pm/models), [Gateway](https://dots.pm/gateway), [Universe](https://dots.pm/universe)

## Status

Live: launched Monday, December 21, 2026, 12:00 PM (America/Caracas). The chat and the API are open to wallets holding at least 1 $DOTs, and anyone can try the chat with 50 free messages and no wallet.

- Landing at dots.pm, with the full contract address and a copy button on the first screen
- Chat at dots.pm/chat
- Gateway at dots.pm/gateway, with the OpenAI-compatible API at dots.pm/v1
- DOTs Universe at dots.pm/universe
- Private mode and Attachments live in the chat
- Web search live in the chat for holders, with sources cited under each reply
- Universe: 98 universes on the map at dots.pm/universe, each built from the models its visitor actually used in the chat.
- Apps: installable web app and native apps for desktop and mobile
- 448 models from 57 providers in one picker
- Holder gate: hold at least 1 $DOTs for unlimited use
- Free means free: no per-wallet usage caps
- Fee loop from launch: 3% to the inference fund, 1% to Pons

## Links

- Site: [dots.pm](https://dots.pm)
- Chat: [dots.pm/chat](https://dots.pm/chat)
- Gateway: [dots.pm/gateway](https://dots.pm/gateway)
- X: [@dots_labs](https://x.com/dots_labs)
- Organization: [github.com/dots-ai-labs](https://github.com/dots-ai-labs)
- Token: $DOTs on Robinhood Chain. Contract address: 0xb111fbee2ffd9b7f7641e10ca9b16c7d089166ca (also on the protocol page: https://dots.pm/protocol)

## License

Application code in this repository is released under the MIT License unless a file states otherwise. The $DOTs token and the inference service are operated by DOTs.
