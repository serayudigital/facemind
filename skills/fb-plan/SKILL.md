---
name: fb-plan
description: Build a Facebook content plan where every slot has a format, a pillar, a working hook, and a reason: Page posts, Reels, Stories, group activity, and live sessions balanced against the time the user actually has. Use when the user wants a calendar, a posting rhythm, or asks what to publish next week.
---

# fb-plan

A plan is a set of decisions made once so daily posting is execution, not invention. This skill balances formats against real production time and gives every slot a job.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- Hours per week the user can honestly spend
- Content pillars and the audience from brand memory
- Formats the user can produce: writing, phone video, live, photos
- Any fixed dates: launches, events, seasonal moments

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Set the rhythm from production time, not ambition. Name the weekly count per format and what gets cut first when a week goes wrong.
2. Assign each slot a pillar and a job in rotation: reach, conversation, trust, sales. A week of only sales posts spends the audience the other posts earned.
3. Write the working hook for every slot now, while planning. A slot titled "tip post" will be invented under pressure; a slot with a first line is half written.
4. Mix surfaces deliberately: feed posts for depth, Reels for discovery, Stories for replies, group presence for community, live for trust. Name which surface carries which job.
5. Build one repurpose chain per week: one anchor piece, two native versions. That is where the plan gets cheaper without getting thinner.
6. End with the review ritual: which numbers get read, on what day, and what decision each number can change. A plan without a review date is a wish.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Weekly rhythm by format with production time per piece
- Slot table: day, surface, pillar, job, working hook
- The weekly repurpose chain
- Review day and the decisions the numbers can change

## Example

A creator with three hours a week: two posts, one Reel cut from the stronger post's story, Stories on posting days, one group discussion started from the week's best comment thread. Every slot carries its first line in the plan.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A calendar copied from a bigger Page's output
- Slots with topics but no hooks or jobs
- All reach formats and no conversation or trust formats
- No cut rule, so the first bad week kills the whole plan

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
