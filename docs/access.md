# Access: the holder gate and per-wallet limits


DOTs has no accounts. Anyone can try the web chat with no wallet needed: the free trial is 50 messages in total. Unlimited use is controlled by the holder gate and by rate limits. This page explains both in plain terms.


![The DOTs chat artwork: a mercury drop deforming beside the chat panel](../assets/chat-art.png)


The chat surface the gate opens: one conversation and the model picker, at dots.pm/chat.


![Access at DOTs: no accounts and no sign-up; sign in with a wallet signature, the gate checks the balance, and per-wallet limits run on the server](../assets/access.png)


How access works, in one plate: signature sign-in, the balance check, and server-side limits.


## The holder gate


To get unlimited use in the chat at dots.pm:

1. Connect a wallet.

2. Sign the ownership message the site presents. Signing costs nothing and moves no funds.

3. The server reads the wallet's $DOTs balance on Robinhood Chain.


If the wallet holds at least 1M $DOTs, the chat is unlimited. The free trial is available in the web chat with no wallet needed: 50 messages in total, with the full catalog, at no per-use cost. The API /v1 is holder-only. There is no waitlist, no approval step, and no account to create.


The balance is re-checked on a schedule during an open session. If the balance falls below 1M $DOTs, unlimited use ends at the next check and use returns to the free trial of 50 messages in total.


Notes on the gate:

- The site never asks for a seed phrase or a private key. It only ever requests a signature.

- One wallet, one session identity. The wallet is the only credential. There is no account.

- Holding more than 1M $DOTs does not raise limits or unlock extra models. Every holder gets the full catalog and the same terms.


## Per-wallet limits


Inference is free, and free capacity is shared. To keep it shared fairly, the server enforces per-wallet rate limits:

- Limits apply to request volume over rolling windows.

- Limits are enforced server-side. They cannot be bypassed from the browser.

- Limits are identical for every holder, regardless of balance size.

- When a wallet reaches its limit, new requests wait until the window opens again. The chat shows the state instead of failing silently.


The limits exist for one reason: the inference fund is paid from trading fees, and the fund has to serve every holder, not only the heaviest user. Exact thresholds are an operational parameter and are tuned to the fund's capacity; they are not part of the public specification and may change at any time.


## What this means in practice


Open the web chat and try DOTs with no wallet needed: the free trial is 50 messages in total, with the full 448 model catalog, at no per-use cost. Hold 1M $DOTs and the limit is gone: unlimited use. Trial use is capped at 50 messages in total. That cap is what keeps the inference free for the next holder.
