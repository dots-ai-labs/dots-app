![DOTs](assets/hero-banner.png)

<p align="center"><img src="assets/drop-mark.png" width="72" alt="The DOTs mercury drop mark"></p>

# DOTs: dots-app

[![Models](https://img.shields.io/badge/models-448-4c6a7a)](https://dots.pm/v1/models)
[![Providers](https://img.shields.io/badge/providers-57-4c6a7a)](https://dots.pm/models)
[![Chain](https://img.shields.io/badge/chain-Robinhood%204663-4c6a7a)](https://dots.pm/protocol)
[![Trading fee](https://img.shields.io/badge/trading%20fee-4%25-4c6a7a)](https://dots.pm/protocol)
[![Status](https://img.shields.io/badge/status-pre--launch-8a6d1d)](https://dots.pm)

Every major model in one chat, free for holders: connect your wallet, hold 1 $DOTs, and chat. Trading fees pay for the inference.

DOTs is one chat with every major model, free for holders on Robinhood Chain. Its product is a chat: a single screen with a chat window and a model picker holding 448 models from 57 providers, grouped by provider in one list. Inference is free for holders. No accounts, no subscriptions, no pay-per-use billing. The token's trading fees fund the inference.

## Quickstart

1. Open [dots.pm](https://dots.pm) and connect a wallet on Robinhood Chain.
2. Hold at least 1 $DOTs in that wallet. The balance is checked on-chain.
3. Sign the connect message with your wallet. The signature proves you control the address; it is not a transaction and moves no funds.
4. Pick any model from the picker and write. There is no per-message price.

Developers: the same gate protects an OpenAI-compatible API. Endpoints, authentication and examples are documented at [dots.pm/developers](https://dots.pm/developers).

## The live app

The two captures below are the live app at [dots.pm](https://dots.pm), taken on December 20, 2026, in its pre-launch state, with no wallet connected.

![The DOTs chat at dots.pm: headline, mercury drop background, empty conversation, model picker set to Claude Opus 5.5](assets/screenshot-app.png)

The chat in its opening state. The first screen is the product: headline, the mercury drop, the conversation area, and the composer with the model picker.

![The DOTs model picker open at dots.pm, showing the Anthropic group with Claude Opus 5.5 selected](assets/screenshot-picker.png)

The model picker open on the Anthropic group. The full catalog is 448 models from 57 providers, in one list, on the same terms for every holder.

## Interface artwork

![The DOTs chat artwork: a mercury drop deforming beside the chat panel](assets/chat-art.png)

Artwork of the DOTs chat surface: the mercury drop beside the conversation panel. The working product is the chat itself at [dots.pm](https://dots.pm).

## How DOTs works

![How DOTs works: connect your wallet, hold at least 1 $DOTs, chat free with every major model](assets/how-it-works.png)

Three steps: connect, hold, chat. The gate and the per-wallet limits behind them are explained in [docs/access.md](docs/access.md).

![The DOTs fee loop: trading carries a 4% fee, 3% to the inference fund and 1% to Pons; the fund pays for inference and holders chat free](assets/fee-loop.png)

The fee loop: trading funds the inference that holders use for free. The full split is in the Fee split section of this page and in [docs/protocol.md](docs/protocol.md).


## Features

- **Chat first.** The first screen is the chat. There is no landing page and no plan to choose.
- **One catalog.** 448 models from 57 providers at launch, grouped by provider in a single picker.
- **Free for holders.** A connected wallet holding at least 1 $DOTs uses the chat at no per-use cost.
- **No accounts.** The wallet address is the identity. A signature proves control; nothing is registered.
- **Streaming answers.** Responses stream into the conversation as they are generated.
- **Temporary chats.** A chat marked temporary is not stored in the chat history.
- **The product mark.** The mercury drop is the DOTs mark; the interface background is a looping video of it.
- **Equal terms.** Every holder sees the same catalog. Balance size does not raise limits or unlock models.
- **Server-side limits.** Per-wallet rate limits are enforced on the server, where they cannot be bypassed from the browser.

## How it works

1. **Connect.** The wallet is the only credential. A signature proves ownership; no account is created.
2. **Hold.** The server checks the wallet's $DOTs balance on Robinhood Chain. At least 1 $DOTs opens the chat.
3. **Chat.** Pick any model from the catalog and start. The balance is re-checked on a schedule while the session is open.

Free does not mean unlimited: per-wallet rate limits run server-side so the inference fund serves every holder. See [docs/access.md](docs/access.md).

## Architecture

The application is a small server with a browser client. The browser never holds service credentials and never talks to model endpoints directly. Every request passes through the holder gate and the rate limiter before it reaches the model gateway.

```mermaid
flowchart LR
    U[Holder browser] --> S[DOTs app server]
    S --> G[Holder gate]
    G --> C[Balance check on Robinhood Chain]
    G --> L[Per-wallet rate limits]
    L --> A[Model gateway]
    A --> M[Model catalog: 448 models grouped by provider]
    M --> R[Streamed response]
    R --> U
```

Components:

| Component | Job |
| --- | --- |
| Browser client | Renders the single-screen chat, the model picker, and the mercury-drop background video. Holds no service credentials. |
| App server | Serves the client, owns sessions, and enforces policy before any model call is made. |
| Holder gate | Verifies the wallet signature and the $DOTs balance. Opens or closes the session. |
| Rate limiter | Applies per-wallet limits on the server, equal for every holder. |
| Model gateway | Routes an approved request to the selected model and streams the answer back. |
| Model catalog | The provider-grouped list of models offered to holders. Maintained as a public record in [dots-models](https://github.com/dots-ai-labs/dots-models). |

Design rules that follow from this shape:

- Policy is enforced on the server, never trusted to the browser.
- The gate decision comes before the model call, every time.
- If the gate fails or a limit is reached, the chat returns an explicit status, not a silent error.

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

## Documentation

- [Access: the holder gate and per-wallet limits](docs/access.md)
- [Fees: the 4% split and the inference fund](docs/fees.md)
- [Models: picking a model and how the catalog is organized](docs/models.md)
- [Security: the gate design](docs/security.md)
- [API reference: authentication, endpoints, errors](docs/api.md)
- [API examples: curl, Python, and JavaScript](examples/)
- [Protocol: the fee loop, the gate, and contracts](docs/protocol.md)
- [Roadmap: built, opening at launch, and after launch](docs/roadmap.md)
- On the site: [Docs](https://dots.pm/docs), [Protocol](https://dots.pm/protocol), [Developers](https://dots.pm/developers), [Models](https://dots.pm/models)

## Status

Pre-launch. The chat opens at token launch: Monday, December 21, 2026, 12:00 PM (America/Caracas). Until then, connecting a wallet verifies the signature, but no session opens, and authenticated API calls are answered with a pre-launch status.

- Chat application at dots.pm (single screen, no landing page)
- 448 models from 57 providers in one picker
- Holder gate: hold at least 1 $DOTs
- Server-side per-wallet rate limits
- Fee loop from launch: 3% to the inference fund, 1% to Pons

## Links

- Site: [dots.pm](https://dots.pm)
- X: [@dots_labs](https://x.com/dots_labs)
- Organization: [github.com/dots-ai-labs](https://github.com/dots-ai-labs)
- Token: $DOTs on Robinhood Chain (contract address published at launch)

## License

Application code in this repository is released under the MIT License unless a file states otherwise. The $DOTs token and the inference service are operated by DOTs.
