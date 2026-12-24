# Fees: the 4% split and the inference fund

This page states the full fee design of $DOTs: what is charged, where it goes, what the inference fund pays for, and what happens when the fund is under pressure.

## The split

$DOTs carries a 4% fee on trades, split as follows:

| Destination | Share | Purpose |
| --- | --- | --- |
| Inference fund | 3% | Pays for holder inference |
| Pons | 1% | Launch platform fee |
| **Total** | **4%** | |

There are no other DOTs fees. Using the chat costs a holder nothing per request, per message, or per model. There is no subscription, no credit balance to buy, and no top-up.

## What the inference fund pays for

The inference fund pays for the inference that holders use: the model calls made through the chat at dots.pm, served to wallets that pass the holder gate.

That is the whole job of the fund. Trading activity fills it, and holder usage spends it. The loop is public by design:

1. $DOTs trades.
2. 3% goes to the inference fund.
3. Holders chat with any model in the catalog.
4. The fund pays for those model calls.

## Why limits exist

Inference is free to the holder, but it is not free to provide. Every model call has a real cost, and models differ widely in what they cost to run. A fund fed by trading fees has a capacity that rises and falls with trading activity.

Per-wallet rate limits keep that capacity shared:

- Limits are enforced server-side, per wallet, over rolling windows.
- Limits are identical for every holder. A larger balance does not buy a larger limit.
- Limits apply across the whole catalog, so the shared fund is paced as one pool.

Without limits, a small number of heavy wallets could spend the fund down and close the chat for everyone else. Limits are what keep free inference durable over time. See [access.md](access.md) for how limits behave in the chat.

## When the fund is under pressure

This part is stated plainly, because it is the part most projects leave out.

When trading activity is low, or when usage grows faster than the fees that fund it, the inference fund has less capacity. When that happens:

- Per-wallet limits tune down. Holders can send fewer requests per window until capacity recovers.
- The chat stays free. No holder is asked to pay, buy credits, or subscribe to keep access.
- The gate does not change. Holding at least 1M $DOTs still opens the chat.
- The catalog does not shrink into tiers. Every holder keeps access to every model on the same terms.

When trading activity and fees recover, limits tune back up. Limit levels are an operational parameter set by the fund's capacity; they are adjusted without a code release and are not part of the public specification.

The tradeoff is deliberate: usage pacing is shared openly by all holders, instead of the product paywalling the models holders use most.

## What fees never do

- Fees are never charged inside the chat. There is no meter running while you talk to a model.
- Holding more $DOTs never raises a limit, unlocks a model, or changes a term.
- The 1% Pons share is the launch platform fee. It is not part of the inference fund and is never counted as inference capacity.
