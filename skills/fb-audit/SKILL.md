---
name: fb-audit
description: Diagnose Facebook performance and content together: read the user's own numbers by format and lever, inspect recent first lines and visuals, and rank repairs by evidence. Use when the user asks why posts flop, wants an audit, or what to fix first.
---

# fb-audit

An audit separates three problems people confuse: packaging nobody stops for, content nobody finishes, and an audience the Page never actually reaches. This skill uses the user's rows and recent posts to say which one it is.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- Recent post metrics the user copied: reach, reactions, comments, shares, clicks, format
- Recent first lines and visuals, pasted or described
- The pillars and jobs those posts were supposed to do

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/analytics.py on the metrics table. Read weakest lever and format medians before reading any single post. Small samples get described, not concluded from.
2. Inspect first lines against the hook criteria: specific promise, audience named or implied, reason to stop. Count how many are topic labels.
3. Check format-job fit: reach formats judged on shares, conversation formats on comments, sales posts on clicks. A post judged by the wrong job always looks like a failure.
4. Look for the pattern across the weakest rows: same pillar, same format, same opening move, same ask. One flop is weather; five with a shared trait is climate.
5. Rank repairs by evidence strength and effort: hook rewrites before format changes, format changes before repositioning. Each repair names the rows that justify it.
6. End with one experiment for the next two weeks and the number that will judge it, from the user's own baseline.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Lever and format reading from the user's rows
- First-line inspection with counts
- Ranked repairs, each tied to evidence
- One experiment with its judging number

## Example

Rows show Reels earning shares, posts earning comments, and sales posts earning neither clicks nor comments. First lines on sales posts are announcements. Repair order: rewrite sales first lines as stories, move the offer into the pinned comment, test for two weeks against the user's own click baseline.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Diagnosing from one flop or one outlier
- Comparing against benchmarks from blogs
- Recommending more posting before fixing hooks
- Repairs with no evidence rows attached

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
