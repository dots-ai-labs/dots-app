# Security: the gate design

DOTs access runs on a holder gate. This page describes the design: what the site asks for, what it never asks for, and how a session is created, held, and closed.

## The core rule

The site only ever requests a signature.

A signature proves that the person connecting controls the wallet address. It is free, it moves no funds, and it cannot be reused to move funds later.

The site never asks for, and no DOTs page, document, or representative will ever ask for:

- A seed phrase.
- A private key.
- An exchange password or an exchange API key.
- A token transfer to prove ownership. Ownership is proven by signing, never by sending.

If a page or a message asks for any of these in the name of DOTs, it is not DOTs. Close it.

## No custody

DOTs does not take custody of anything.

- Tokens stay in the holder's wallet at all times.
- Connecting a wallet does not deposit, lock, stake, or approve any token.
- The gate reads a balance. Reading is all it does: the check cannot move funds and does not ask the wallet to grant permission over them.

## How a session works

1. The wallet connects and the site presents an ownership message.
2. The wallet signs the message. The server verifies the signature against the address.
3. The server reads the wallet's $DOTs balance on Robinhood Chain.
4. A balance of at least 1M $DOTs opens a session bound to that wallet address.
5. During the session, the balance is re-checked on a schedule. If it falls below 1M $DOTs, the session closes at the next check.

There is no password, no email, and no account record separate from the wallet address. One wallet is one session identity.

## Enforcement lives on the server

- The gate decision is made on the server for every session and every request. The browser's view of access is display only.
- Per-wallet rate limits are enforced on the server. Editing the page, replaying client state, or calling from a script does not bypass them, because the server checks the session and the limit before any model call is routed.
- Service credentials never reach the browser. The client holds nothing that could call a model on its own.

## What this design does not claim

Plainly stated:

- A signature proves control of a wallet at a moment in time. It does not prove who a person is, and DOTs does not ask.
- If a holder's own wallet is compromised, the attacker controls that wallet everywhere, not only at DOTs. Wallet security stays with the holder; the gate cannot fix a lost seed phrase, and DOTs cannot recover one.
- The gate protects access to the chat. It is not an audit of the $DOTs token contract, and it is not presented as one.

## Reporting

If you find a page impersonating DOTs or a message soliciting seed phrases or keys in the name of DOTs, report it through the official X account, [@dots_labs](https://x.com/dots_labs). The only DOTs site is [dots.pm](https://dots.pm).
