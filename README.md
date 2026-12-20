![DOTs AI Labs](../assets/hero-banner.png)

# DOTs AI Labs: dots-app

Free inference for holders, across the full model catalog.

DOTs AI Labs is an AI research company on Robinhood Chain. Its product is a chat: a single screen with a chat window and a model picker holding 448 models across every major provider, grouped by provider in one list.

Inference is free for holders. Connect a wallet, hold at least 1 $DOTs, and chat. No accounts, no subscriptions, no pay-per-use billing. The token's trading fees fund the inference.

## Interface artwork

![The DOTs chat concept: a mercury drop deforming beside the chat panel](../assets/chat-art.png)

Artwork of the DOTs chat surface: the live mercury drop beside the conversation panel. The working product is the chat itself at [dots.pm](https://dots.pm).

## Features

- **Chat first.** The first screen is the chat. There is no landing page and no plan to choose.
- **One catalog.** 448 models at launch, grouped by provider in a single picker.
- **Free for holders.** A connected wallet holding at least 1 $DOTs uses the chat at no per-use cost.
- **No accounts.** The wallet address is the identity. A signature proves control; nothing is registered.
- **Streaming answers.** Responses stream into the conversation as they are generated.
- **A live product mark.** The mercury drop deforms on screen while the system works. It is the interface state, not a decoration.
- **Equal terms.** Every holder sees the same catalog. Balance size does not raise limits or unlock models.
- **Server-side limits.** Per-wallet rate limits are enforced on the server, where they cannot be bypassed from the browser.

## How it works

1. **Connect.** The wallet is the only credential. A signature proves ownership; no account is created.
2. **Hold.** The server checks the wallet's $DOTs balance on Robinhood Chain. At least 1 token opens the chat.
3. **Chat.** Pick any model from the catalog and start. The balance is re-checked on a schedule while the session is open.

Free does not mean unlimited: per-wallet rate limits run server-side so the inference fund serves every holder. See [docs/access.md](docs/access.md).

## Architecture

The application is a small server with a browser client. The browser never holds service credentials and never talks to model endpoints directly. Every request passes through the holder gate and the rate limiter before it reaches the model gateway adapter.

```mermaid
flowchart LR
    U[Holder browser] --> S[DOTs app server]
    S --> G[Holder gate]
    G --> C[Balance check on Robinhood Chain]
    G --> L[Per-wallet rate limits]
    L --> A[Model gateway adapter]
    A --> M[Model catalog: 448 models grouped by provider]
    M --> R[Streamed response]
    R --> U
```

Components:

| Component | Job |
| --- | --- |
| Browser client | Renders the single-screen chat, the model picker, and the live mercury drop. Holds no service credentials. |
| App server | Serves the client, owns sessions, and enforces policy before any model call is made. |
| Holder gate | Verifies the wallet signature and the $DOTs balance. Opens or closes the session. |
| Rate limiter | Applies per-wallet limits on the server, equal for every holder. |
| Gateway adapter | Routes an approved request to the selected model and streams the answer back. |
| Model catalog | The provider-grouped list of models offered to holders. Maintained as a lab document in [dots-models](https://github.com/dots-ai-labs/dots-models). |

Design rules that follow from this shape:

- Policy is enforced on the server, never trusted to the browser.
- The gate decision comes before the model call, every time.
- If the gate fails or a limit is reached, the chat returns a stated state, not a silent error.

## Fee split

$DOTs carries a 4% trading fee, split as follows:

| Destination | Share | Purpose |
| --- | --- | --- |
| Inference fund | 3% | Pays for holder inference |
| Pons | 1% | Launch platform fee |
| **Total** | **4%** | |

Trading activity funds usage, and usage is the reason to hold.

The full fee policy, including what happens when the fund is under pressure, is in [docs/fees.md](docs/fees.md).

## Model catalog

The gateway serves 448 models at launch, spanning every major provider: frontier models, mid-tier generalists, and low-cost, high-volume models, all in one picker. The catalog is grouped by provider and updated as new models ship. Every model in the picker is available to every holder on the same terms.

The catalog is documented in the [dots-models](https://github.com/dots-ai-labs/dots-models) repository and summarized for users in [docs/models.md](docs/models.md).

## Documentation

- [Access: the holder gate and per-wallet limits](docs/access.md)
- [Fees: the 4% split and the inference fund](docs/fees.md)
- [Models: picking a model and how the catalog is organized](docs/models.md)
- [Security: the gate design](docs/security.md)
- [Changelog](CHANGELOG.md)

## Status

Live at launch (December 21, 2026):

- Chat application at dots.pm (single screen, no landing page)
- 448 model catalog in one picker
- Holder gate: hold at least 1 $DOTs
- Server-side per-wallet rate limits
- Fee loop active: 3% inference fund, 1% Pons

## Links

- Site: [dots.pm](https://dots.pm)
- X: [@dots_labs](https://x.com/dots_labs)
- Organization: [github.com/dots-ai-labs](https://github.com/dots-ai-labs)
- Token: $DOTs on Robinhood Chain (contract address published at launch)

## License

Application code in this repository is released under the MIT License unless a file states otherwise. The $DOTs token and the inference service are operated by DOTs AI Labs.
