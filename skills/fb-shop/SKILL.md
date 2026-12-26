---
name: fb-shop
description: Plan the selling layer on Facebook honestly: Shop and Marketplace listings, offer posts, and ad concepts with budgets and claims the user can defend, without promising results. Use when the user wants to sell, list a product, run ads, or write an offer post.
---

# fb-shop

Selling on Facebook works when the offer, the proof, and the price are stated plainly. This skill plans listings, offer posts, and ad concepts from what is in products.md, and refuses every claim that is not.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/voice.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The offer exactly as in products.md: name, price, what is included
- Proof the user can state: results, testimonials with permission, demonstrations
- Budget the user can afford to lose, for ad planning
- Where the sale completes: Shop, Marketplace, messages, or external link

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the offer in one paragraph a stranger can repeat: who it is for, what they get, price, and the honest limit. If products.md cannot support a sentence, the sentence is cut.
2. Write the listing or offer post with the demonstration first: show the thing working, then the details, then the price, then one next step. Price hidden until messages reads as a trap.
3. For Marketplace and Shop, write titles in buyer words, photos that show scale and condition honestly, and descriptions that answer the questions buyers actually message about.
4. Plan ads as a test with a loss budget: one audience, one creative angle, one landing path, and the number that would make the user stop. No projected returns, no borrowed benchmarks.
5. Check every claim against prohibited-claims.md and run tools/content_scorer.py. A prohibited claim fails the draft however well it would sell.
6. Plan the comment and message handling for launch day: price questions, objections, and the reply that does not overpromise.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Offer paragraph and listing or post draft
- Photo and demonstration brief
- Ad test plan with loss budget and stop rule, if ads are wanted
- Claim check result against prohibited-claims.md

## Example

Template offer post: the invoice before and after, price stated, who it is not for named, one link. Ad test: one audience of freelancers, one creative showing the clause, budget the user can lose, stop rule written before spending.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Invented discounts, deadlines, or stock limits
- Before-and-after claims without the user's own evidence
- Ad plans with projected returns instead of a stop rule
- Hiding the price to force messages

## What this skill does not do

- It does not post, schedule or automate anything. It produces
  drafts and scores; the user publishes.
- It does not scrape Facebook or read a private account. Research
  works from what the user collects by hand.
- It does not predict reach, engagement or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       first lines and hooks, ranked
tools/caption_linter.py                  the caption checks
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      surfaces, formats, mechanics
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
```
