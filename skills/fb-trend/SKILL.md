---
name: fb-trend
description: Judge a Facebook trend, format wave, or topic surge: what type it is, how fast it decays, whether it fits the pillars, and the honest version the user can publish while it is still alive. Use when the user asks about a trend, a viral format, or whether to jump on a topic.
---

# fb-trend

Trends decay at different speeds and most are not worth a Page's credibility. This skill ranks collected trends against crowding, freshness, momentum, and pillar fit, and names the one worth making or says none.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/competitors.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- Trends the user collected, with where they saw them
- For each: crowding, age in days, momentum as the user judges it
- The user's pillars and production speed

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Classify each trend: format wave, topic surge, meme, sound, or seasonal moment. The type sets the decay speed and therefore the deadline.
2. Score the set with tools/trend_analyzer.py against the pillars. Read the weakest component per trend: a fresh trend with no pillar fit is still a no.
3. Check the honest version: can the user say something true in this format from their own material? A trend that needs a borrowed story or a fake reaction is skipped, however hot.
4. Price the production time against the decay. A two-day build for a trend with a three-day life is a donation.
5. Decide one, with the working hook written now, or decide none and say why. "None this week" is a valid output of this skill.
6. After publishing, record what the numbers said in the hook bank, so the next trend judgment has the user's own evidence.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ranked trends with verdicts and weakest components
- The one worth making, with its working hook, or an honest none
- Production deadline set by the decay type

## Example

A format wave of invoice screenshots is two days old, moderately crowded, and fits the education pillar. The user's version uses their real invoice with numbers they choose to show. Verdict: make it today or skip it, because format waves decay in days.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Jumping on a trend that contradicts the Page's position
- Fake reactions and borrowed stories to fit a format
- Building slowly for a fast-decaying trend
- Treating trend reach as audience growth without a follow reason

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
