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


The picker in its open state: providers grouped in one list, with a model selected.


## Features


- **Chat:** one window, one conversation, with a model picker. Models are grouped by provider in a single list. Conversations persist in localStorage; a new chat starts with the button in the header.
- **Models:** 448 models from 57 providers, listed at [dots.pm/models](https://dots.pm/models) and served from the live endpoint at [dots.pm/v1/models](https://dots.pm/v1/models). The picker reads that endpoint directly, so the count on this page can change as the live list changes. It is maintained by the app, not by this repo.
- **Holder access:** connect a wallet on Robinhood Chain and hold at least 1 $DOTs for unlimited use. Without a wallet, the first 50 messages are free.
- **Fee-funded:** a 4% trading fee on $DOTs pays for the inference. Holders pay no per-message price.
- **Chat privacy:** your messages stay in your browser and the model you pick. DOTs collects no personal information and requires no account.
- **The Bench:** a public, holder-gated security check on dots.pm, and the first section of the landing page. A holder connects a wallet holding at least 1 $DOTs, submits the address of their own app, and receives a fast surface check with a clear report of what was found, how serious it is, and where it sits. Every DOTs release passes The Bench before it ships.
- **Testing:** every release ships with a documented test record, including the Bench below.


## Token


- Name: DOTs
- Symbol: $DOTs
- Network: Robinhood Chain (chain ID 4663)
- Contract: [0xb111fbee2ffd9b7f7641e10ca9b16c7d089166ca](https://explorer.robinhoodchain.com/address/0xb111fbee2ffd9b7f7641e10ca9b16c7d089166ca)
- Trading fee: 4% on every trade, paid in $DOTs
- Release: v1.1.0
- Release notes: [CHANGELOG.md](CHANGELOG.md)
- Status: live on dots.pm


### What the 4% pays for


The 4% trading fee funds the inference that holders use for free. It is a single, flat fee on every trade, split as follows:


- 1% funds the inference service
- 1% goes to a buyback-and-burn address
- 1% goes to the DEX as a liquidity provider
- 1% goes to the DOTs treasury


### How the fee is enforced


The token contract charges the 4% fee on every trade, by checking that the caller is a whitelisted DEX router or pool. The fee is collected in $DOTs and is distributed by the contract itself. A trade that is not routed through a whitelisted pool cannot be completed.


### DEX


The pool is on Uniswap v4 on Robinhood Chain. The pair is DOTs/ETH.


### Holder benefits


Holding at least 1 $DOTs is free for holders: the same balance that unlocks the chat also unlocks the API and The Bench.


## Architecture


DOTs is a single HTML file: [index.html](index.html) with [style.css](style.css). There is no framework, build system or other runtime dependency. The landing page at dots.pm is an explanatory page; the chat itself lives at /chat.


## Testing


The Bench is the public, holder-gated security check described in [Features](#features). Before a release ships, the team also runs the internal checks recorded below.


The test record is documented in a plain-language format, so anyone can read the results without knowing the underlying implementation. Each check records what was tested, what was found, and what was done about it. The full record is available on the [Security page](https://dots.pm/security).


### DOTs Bench


The Bench runs a security test suite against the live app before every release. It is a structured adversarial test: a set of checks that simulate what an attacker would try, and that verify that the app responds correctly. Every check is documented with a description, the expected behaviour, and the observed result.


The current release, v1.1.0, has 1,027 checks, of which 1,027 pass.


### Security testing


Each release is also tested against a structured security checklist. The checklist is a set of checks that verify the app's security posture, including:


- Authentication and session management
- Input validation and sanitisation
- Content Security Policy and HTTP security headers
- API security and rate limiting
- Data protection and privacy


The checklist is available on the [Security page](https://dots.pm/security).


### Test record


The full test record is available on the [Security page](https://dots.pm/security). It includes the Bench results, the security checklist, and the details of each check.


## Links


- [Website](https://dots.pm)
- [X](https://x.com/dots_labs)
- [Chat](https://dots.pm/chat)
- [Docs](https://dots.pm/developers)
- [Uniswap](https://app.uniswap.org/explore/tokens/robinhood/0xb111fbee2ffd9b7f7641e10ca9b16c7d089166ca)
- [DexScreener](https://dexscreener.com/robinhood/0xb05476005f0485207f1fc83346978100b1f1a2bd1e39a0d73986e9d3ba2509c6): the DOTs/ETH pair on Uniswap v4 on Robinhood Chain. The Enhanced Token Info profile is complete, with the token icon, header banner, description, and links to dots.pm, GitHub, and X.
- [Contract](https://explorer.robinhoodchain.com/address/0xb111fbee2ffd9b7f7641e10ca9b16c7d089166ca)
