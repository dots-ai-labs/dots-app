# Protocol


How trading fees fund holder inference, and how the holder gate works. The same text is published on the site at [dots.pm/protocol](https://dots.pm/protocol).


## The fee loop


Trading $DOTs carries a 4% fee: 3% to the inference fund, 1% to Pons.


- **3% to the inference fund.** This is the budget that pays for model inference.

- **1% to Pons**, the launch platform.


When a holder sends a message, the DOTs server runs it against the model the holder selected and the inference fund covers the cost. Holders never see a per-message price, a credit balance, or a subscription: holding the token is the payment, and trading activity refills the fund.


## How the fund pays inference


- The server holds the inference credential. The browser never sees it.

- Each request is checked against the gate and the per-wallet rate limits before it reaches a model, so the fund is spent only on holder traffic.

- Rate limits are enforced per wallet on the server, by model cost class, so heavy models remain available to every holder.


## The gate


Anyone can try DOTs in the web chat with no wallet needed: the free trial is 50 messages in total. Holding at least 1 $DOTs with a connected wallet on Robinhood Chain (chain ID 4663) removes the limit (unlimited use). The API /v1 is holder-only.


- Control of the wallet is proven by signing a message (`personal_sign`). The signature is verified on the server; it is not a transaction and moves no funds.

- The balance is read from the chain when the session opens and re-checked while the session runs. If it drops below 1 $DOTs, unlimited use ends and use returns to the free trial of 50 messages in total.

- There are no accounts and no email. The wallet address is the only identity the protocol uses.


The gate design is documented in full in [security.md](security.md).


## Contracts


**$DOTs token, Robinhood Chain (4663).**

The $DOTs token is live on Robinhood Chain. Contract address: 0xb111fbee2ffd9b7f7641e10ca9b16c7d089166ca. The address is also published on the site protocol page. Do not trust a $DOTs contract address from any other source.


## After launch


After the token completes its launch phase on Pons, DOTs will apply for listing on Robinhood. The apps are live: DOTs is installable as a web app from dots.pm/app, and native apps for macOS, Windows, Linux, Android and iOS are built from the same live product. Google Play and the App Store are next: the developer accounts are in enrollment. The full list is in [roadmap.md](roadmap.md).
