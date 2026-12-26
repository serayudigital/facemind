---
name: fb-analytics
description: Read the user's own Facebook numbers back as one decision: format medians, weakest lever, hook score correlation, and what to make next, with small-sample honesty. Use when the user shares metrics, asks how they did, or wants to know what is working.
---

# fb-analytics

Numbers without a decision are decoration. This skill compares the user's rows to each other, names the weakest lever, and ends with the next piece of content the evidence suggests.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- A TSV of posts: title or first line, format, reach, reactions, comments, shares, clicks, followers, hook score if recorded
- The period the rows cover
- What decision the user is trying to make

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py and read in order: weakest lever, format medians, hook score correlation, then individual rows. Order matters; single posts mislead.
2. Respect the sample rules: under five rows, describe only. A format needs three rows before it can win. Correlation on the user's rows is a hint, not a law.
3. Translate the weakest lever into a content change, not a metric wish: weak shares means name who it is for; weak comments means ask answerable questions; weak clicks means the offer path is unclear.
4. Check whether higher hook scores actually paid off for this Page. If they did not, the criteria in dimensions.json get edited, because the score serves the Page, not the reverse.
5. Name the next piece: format, pillar, working hook, and the lever it is meant to move. One recommendation, not a list of maybes.
6. Record the read in shared/state so the next analysis compares against this one instead of starting over.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Weakest lever and format medians, with row counts
- Hook score correlation reading, honestly hedged
- The next piece to make, with its working hook

## Example

Six rows: Reels lead on shares, posts lead on comments, clicks are the weakest lever. Recommendation: the next post is a story-format offer post with the price and link path in the first three lines, judged against the user's own click median.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Benchmarks imported from other Pages or blogs
- Conclusions from two rows
- Reporting every metric with no decision
- Treating correlation as proof the score causes reach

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
