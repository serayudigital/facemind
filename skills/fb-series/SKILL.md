---
name: fb-series
description: Design a named Facebook series people follow on purpose: the promise, the episode order, the recurring shape, and how each part points to the next. Use when the user wants a series, a recurring format, a playlist of videos, or a multi-part story.
---

# fb-series

A series turns single posts into a reason to follow. This skill designs the promise and the recurring shape so part three is easier to make than part one, and a stranger landing mid-series knows where they are.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The topic that can sustain multiple parts
- How many parts the user can honestly commit to
- The format per part: post, Reel, video, live
- What changes across parts: skill, story, build, challenge

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the series promise in one sentence: who it is for, what changes by the end, how many parts. The name itself should carry the promise or the audience.
2. Order parts by dependency and payoff: the part that hooks strangers first, the part that rewards followers last. Write the working hook for every part now.
3. Fix the recurring shape: same opening move, same visual treatment, same closing bridge to the next part. Recognition is the series' distribution.
4. Plan the mid-series landing: every part restates the promise in one line and points back to part one, so a stranger is never lost and never needs homework.
5. Decide the collection surface: playlist for videos, pinned post index for written parts, guide or album where the surface supports it. One home, linked from every part.
6. Set the honest end: what the final part delivers and what happens after - a second season, a product, a live session. Series that fade out teach people not to start the next one.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Series name and promise sentence
- Part list with working hooks and order reasoning
- The recurring shape: opening, visual, bridge
- Collection home and the final part's payoff

## Example

"Clause by Clause": five posts, one contract clause per post, each opening with the cost of ignoring it. Pinned index post links all five. Final part is the template, which is also the product bridge.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Part numbers with no promise, so nobody knows why to start
- Parts that only make sense in order, posted to a feed that shuffles
- A shape that changes every part, killing recognition
- Committing to thirty parts with material for six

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
