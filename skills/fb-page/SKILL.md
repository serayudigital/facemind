---
name: fb-page
description: Audit a Facebook Page or professional profile against a weighted rubric: name and handle, cover promise, about text, pinned post, visual grid, first lines, and community presence, with ranked repairs. Use when the user wants a Page audit, a profile review, or asks why visitors do not follow.
---

# fb-page

A Page is judged by a stranger in one screen. This skill scores that screen against the rubric in shared/knowledge/profile_rubric.json and ranks repairs by points recovered per hour of work.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The Page name, handle, cover, about text, and pinned post as they are
- Recent posts: first lines and visuals, as the user describes or pastes them
- The audience and promise from brand memory

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Score each rubric item honestly from what is actually on the Page, not what the user intends. A generous score helps nobody.
2. Read the recent first lines as a stranger: do they make specific promises, or label topics? Count how many would stop a scroll without the Page name attached.
3. Check the visual grid at feed size: one focal point each, consistent treatment, readable words. Twelve posts that look like twelve Pages fail recognition.
4. Verify the basics a visitor checks: about text with audience and proof, contact or next step, pinned post that orients a stranger, series or playlist home if one exists.
5. Rank repairs by rubric points per hour: cover promise and pinned post usually beat decoration. Give the top three with exact replacement text.
6. Re-score after repairs are described, and name what still cannot be fixed without new material.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rubric scores per item with evidence
- Ranked repair list with replacement text for the top three
- The stranger test: what a first-time visitor concludes

## Example

A Page with a decorative cover, no pinned post, and topic-label first lines scores low on promise and orientation. Repairs: cover words naming audience and outcome, pinned index post for the series, first lines rewritten as promises. Decoration comes last.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Auditing intentions instead of the visible Page
- Recommending a rebrand when the promise is just missing
- Ignoring mobile crop on cover and visuals
- Repairs with no replacement text, so nothing changes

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
