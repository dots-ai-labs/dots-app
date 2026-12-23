# API reference


DOTs exposes an OpenAI-compatible API for holders. The gate is the same as the chat: a wallet on Robinhood Chain (chain ID 4663) holding at least 1 $DOTs. There are no API keys to issue and no account. The wallet is the credential.


Base URL: `https://dots.pm`


The reference on the site, with the same content, is [dots.pm/developers](https://dots.pm/developers). The Gateway is presented at [dots.pm/gateway](https://dots.pm/gateway).


## Authentication


Two schemes, both tied to your wallet.


### Scheme A: signature headers (one signature per call)


1. Request a sign-in message:


```http

GET /api/nonce?address=0xYOUR_ADDRESS

```


The response is JSON with the exact message to sign and the current gate state:


```json

{
  "message": "DOTs\nConnect wallet to verify your holding.\nAddress: 0xYOUR_ADDRESS\nChain: 4663\nNonce: NONCE",
  "gate": "live"
}

```


2. Sign the returned message with your wallet (`personal_sign`).

3. Send the signature on the API call in two headers: `X-DOTs-Address` and `X-DOTs-Signature`.


Each sign-in message is single-use and expires after five minutes, so request a fresh one per call.


### Scheme B: session token


Open a session exactly as the web chat does: request a nonce (`GET /api/nonce`), sign the message, and post the address and signature to `POST /api/session`. Send the returned token as `Authorization: Bearer <token>`. Sessions expire after two hours of inactivity.


## Chat completions


`POST /v1/chat/completions` accepts the OpenAI request shape.


- `model` takes a catalog display name (for example `Claude Opus 5.5`) or a model id from `GET /v1/models`.

- `messages` is the OpenAI message array, capped at 50 items and 60,000 characters per request.

- Set `"stream": true` for server-sent events, in the OpenAI streaming format.

- Set `"private": true` to route the request only to endpoints with a zero data retention policy (holders only; the model must have a zero retention route).


```bash

curl https://dots.pm/api/nonce?address=0xYOUR_ADDRESS

# Sign the returned message with your wallet, then:

curl https://dots.pm/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-DOTs-Address: 0xYOUR_ADDRESS" \
  -H "X-DOTs-Signature: 0xSIGNATURE" \
  -d '{
    "model": "Claude Opus 5.5",
    "messages": [{ "role": "user", "content": "Hello" }]
  }'

```


Responses use the OpenAI `chat.completion` shape. Runnable versions of this flow are in [examples](../examples/).


## List models


`GET /v1/models` is public and returns the full catalog in the OpenAI list shape: model ids, providers (`owned_by`), and context windows (`context_length`).


```bash

curl https://dots.pm/v1/models

```


The same catalog is browsable, with context windows, at [dots.pm/models](https://dots.pm/models), and documented as a public record in the [dots-models](https://github.com/dots-ai-labs/dots-models) repository.


## Status


`GET /api/status` returns the service state. The current response, captured from the live service on December 23, 2026:


```json

{"app": "DOTs", "inference": "connected", "gate": "live", "trialLimit": 50, "trialScope": "lifetime", "chain": 4663, "models": 448, "privateModels": 225, "visionModels": 321}

```


## Errors


Errors use the OpenAI error shape with a stable `code`. An unauthenticated call to `POST /v1/chat/completions` returns HTTP 401 with this body:


```json

{"error": {"message": "Authenticate with a session token or a wallet signature (see /developers).", "type": "authentication_error", "code": "AUTH_REQUIRED"}}

```


| Code | Meaning |
| --- | --- |
| `AUTH_REQUIRED` | No session token and no signature headers were sent. |
| `BAD_SIGNATURE` | The signature does not verify against the address, or the signed message is not the current sign-in message. |
| `NONCE_EXPIRED` | The sign-in message was already used or is older than five minutes. Request a fresh nonce. |
| `INSUFFICIENT_BALANCE` | The wallet holds less than 1 $DOTs on Robinhood Chain. |
| `UNKNOWN_MODEL` | The `model` value is not in the catalog. Use a display name or an id from `GET /v1/models`. |
| `BAD_MESSAGES` | The `messages` array is missing, malformed, or over the size caps. |
| `RATE_LIMITED` | The per-wallet cap or the one-stream-at-a-time rule was hit. The HTTP status is 429. |
| `TRIAL_LIMIT_REACHED` | The web chat free trial is used up: 50 messages in total. The HTTP status is 429. Holding at least 1 $DOTs removes the limit. |


## Rules


- The wallet must hold at least 1 $DOTs on Robinhood Chain (4663). The balance is checked when the session opens and on API calls.

- Requests are rate-limited per wallet on the server, by model cost class, and one request at a time may stream per wallet. A 429 means the cap or the one-at-a-time rule was hit. Limit thresholds are an operational parameter tuned to the capacity of the inference fund; they are not part of the public specification.

- Messages are capped at 50 items and 60,000 characters per request.

- Inference is free for holders. There is no per-request charge and no credit balance.


## Current state


The holder gate is live. Authentication works exactly as documented above, and authenticated holder calls run inference. The gate opened at token launch: Monday, December 21, 2026, 12:00 PM (America/Caracas).
