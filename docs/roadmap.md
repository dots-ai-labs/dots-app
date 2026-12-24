# Roadmap


The state of DOTs, stated plainly: what is built, what opened at launch, and what comes after. Items after launch carry no dates; they ship when they are ready and are recorded in the changelog when they do.


## Built and public now


- The landing at [dots.pm](https://dots.pm): what DOTs is, how the gate works, the full contract address with a copy button, and one "Open the chat" action. The chat itself is at [dots.pm/chat](https://dots.pm/chat), with the conversation, the model picker, and the mercury drop background.

- The free trial: 50 messages in total with no wallet and no account.

- The catalog: 448 models from 57 providers, public at [dots.pm/v1/models](https://dots.pm/v1/models) and documented in the [dots-models](https://github.com/dots-ai-labs/dots-models) repository.

- The holder gate: wallet connection, signature verification, and the on-chain balance check.

- Private mode: requests routed only to zero data retention endpoints, with nothing from the conversation stored.

- Attachments: images, text and code files, and PDFs in the chat, processed in memory and never stored.

- **Web search:** models in the chat can search the web while they answer, with the sources cited in the reply. Web search runs under the same gate as the chat: it is part of the holder session, and the free trial stays as it is.

- DOTs Universe: a living 3D universe of the full catalog at [dots.pm/universe](https://dots.pm/universe).

- The Gateway: an OpenAI-compatible API for holders at [dots.pm/gateway](https://dots.pm/gateway), authenticated by wallet signature with no API keys.

- The API: an OpenAI-compatible surface for holders, documented in [api.md](api.md).

- The apps: an installable web app from dots.pm/app, and native apps for macOS, Windows, Linux, Android and iOS built from the same live product.

- This documentation: access, fees, models, security, protocol, and the API reference.


## Opened at token launch


Monday, December 21, 2026, 12:00 PM (America/Caracas):

- Chat sessions opened for wallets holding at least 1 $DOTs.

- API inference opened under the same gate.

- The fee loop started: trading $DOTs carries a 4% fee: 3% to the inference fund, 1% to Pons.

- The $DOTs contract address was published in [protocol.md](protocol.md) and on the site.


## After launch


- **App stores:** Google Play and the App Store are next: the developer accounts are in enrollment.



- Token utility, next: the DOTs Card. A payment card for holders is on the roadmap, to be issued with a licensed partner. No date is published until a program agreement is signed.

- **Robinhood listing:** after the token completes its launch phase on Pons, DOTs will apply for listing on Robinhood.

- **Hosted MCP:** a hosted MCP server at dots.pm, so holders can plug DOTs models into their own agents and tools. It authenticates by wallet signature, the same as the Gateway, and runs under the same holder gate. No API keys.


- **Video generation in chat:** create videos from a prompt inside the chat, with Veo 3.1 Lite, Seedance 2.0 Mini and Grok Imagine Video. Holders only.
