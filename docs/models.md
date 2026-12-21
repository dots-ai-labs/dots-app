# Models: picking a model and how the catalog is organized

The DOTs chat serves 448 models at launch. This page explains how the catalog is organized and how to choose a model for a job.

![The DOTs chat artwork: a mercury drop deforming beside the chat panel](../assets/chat-art.png)

The chat surface the picker lives on: one conversation, one picker, the full catalog behind it.

## How the catalog is organized

The picker is one list, grouped by provider. Providers are the companies and labs that build the models: Anthropic, OpenAI, Google, DeepSeek, Qwen, Meta, Mistral, and the rest of the groups documented in the [dots-models](https://github.com/dots-ai-labs/dots-models) repository.

Inside each provider group, models are listed by name. There are no paid placements in the list, no promoted models, and no DOTs house ranking that pushes one model over another.

The catalog is a living document. New models are added as they ship and pass the checks described in dots-models. Retired models are removed from the picker rather than left to fail.

## Equal access is the rule

Every model in the picker is available to every holder, on the same terms:

- No model is locked behind a larger balance.
- No model costs more to use than another. Use is free for holders; the shared per-wallet limits in [access.md](access.md) are the only pacing mechanism.
- Switching models is free and instant. Pick a different name in the picker and continue.

## How to pick a model

Start from the job, not from the brand.

- **Everyday questions, drafts, and summaries.** A current general-purpose model from any major provider handles these well. These are the models most holders will use most often.
- **Hard reasoning, math, and long analysis.** Use a provider's top reasoning model. Expect slower, longer answers; that is the model working, not the chat stalling.
- **Code.** Use a model from a provider known for code, and give it the full context: the file, the error, and what you already tried. Model choice matters less than context quality.
- **Long documents.** Use a model built for long inputs, and paste the whole document instead of fragments. A model cannot reason about pages it never saw.
- **Fast iteration.** When you are exploring and will ask twenty small questions, a smaller and faster model gives a better working rhythm than a flagship. Save the flagship for the question that decides something.
- **A second opinion.** Ask the same question of two models from different providers. Disagreement between strong models is information; it marks the part of the answer to verify.

When in doubt, start with a major provider's current flagship, get an answer, and move down to a faster model once you know the shape of the problem.

## What the picker will never do

- It will never show a price. There is nothing to buy per use.
- It will never label a model as premium, locked, or holder-tier-only. Those tiers do not exist at DOTs.
- It will never quietly substitute a cheaper model for the one you picked. The model named in the picker is the model that answers.
