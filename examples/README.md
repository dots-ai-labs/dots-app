# API examples

Working examples for the DOTs API, documented in full in [docs/api.md](../docs/api.md). The API is OpenAI-compatible and gated by a wallet: there are no API keys. You authenticate each call with a signature over a fresh sign-in message, exactly as the web chat does.

## The flow

1. `GET https://dots.pm/api/nonce?address=0xYOUR_ADDRESS` returns the sign-in message.
2. You sign that exact message with your wallet (`personal_sign`). Signing moves no funds.
3. You send the signature in the `X-DOTs-Address` and `X-DOTs-Signature` headers.

Each sign-in message is single-use and expires after five minutes. The examples request a fresh nonce on every run and ask you to paste the signature, so they never touch your private key or seed phrase. Never paste a seed phrase or a private key into any tool, including these examples: a signature is all the API ever asks for.

## Examples

| File | What it does | Requirements |
| --- | --- | --- |
| [list-models.sh](list-models.sh) | Fetches the public catalog and prints the model count and the first entries. | `curl` (and `jq` for formatted output) |
| [chat.py](chat.py) | Runs the full flow and sends one chat message to Claude Opus 5.5. | Python 3, standard library only |
| [chat.js](chat.js) | The same flow in JavaScript. | Node.js 18 or newer |

Run them:

```bash
./list-models.sh
python3 chat.py 0xYOUR_ADDRESS
node chat.js 0xYOUR_ADDRESS
```

Both chat examples accept an optional second argument with the message text. The default message is `Hello`.

## Current behavior (pre-launch)

Authentication is live today; inference opens at token launch (Monday, December 21, 2026, 12:00 PM, America/Caracas). Until then:

- `list-models.sh` works in full: the catalog is public.
- The chat examples authenticate successfully, and the API then answers with the `GATE_PRELAUNCH` error code. No inference runs before launch.
- A call with no authentication returns HTTP 401 with this body (captured from the live service):

```json
{"error": {"message": "Authenticate with a session token or a wallet signature (see /developers).", "type": "authentication_error", "code": "AUTH_REQUIRED"}}
```

After launch, the same examples return a normal OpenAI-shaped `chat.completion` response, provided the wallet holds at least 1 $DOTs on Robinhood Chain (4663).
