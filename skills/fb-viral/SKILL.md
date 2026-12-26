---
name: fb-viral
description: Research what is working in the user's niche from posts they collected themselves: rank by outlier multiple against the set median, classify the hook formula, and separate the structure worth borrowing from the topic that only worked once. Use when the user wants topic research, hook research, or asks what is working.
---

# fb-viral

This skill reads the user's own collected posts, never scraped data. Outlier multiple compares rows to each other, so a small Page's breakout and a big Page's normal post can sit in the same table honestly.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- A TSV of collected posts: title or first line, Page, reach, reactions, comments, shares, format
- The niche and audience the collection represents
- The user's pillars, for fit checks

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Collect by hand from posts the user actually saw: first line, Page, reach or views as shown, reactions, comments, shares, format. Ten rows minimum before ranking means anything.
2. Run tools/swipe.py on the table. Read the outlier ranking and the formula classification together: a high outlier with a named formula is a structure; a high outlier with no formula is a question.
3. Separate structure from topic. The borrowable part is the hook shape, the format, and the ask. The topic, the story, and the numbers belong to the original Page.
4. Check pillar fit for the top rows. An outlier outside the user's pillars is entertainment, not research, unless it reveals an adjacent audience problem.
5. Turn the top three structures into working hooks in the user's voice and material. Score them with tools/hookscore.py. If a hook only works with the original's story, discard it.
6. Record what was learned in the hook bank: formula, example, what the numbers said. Research that is not written down gets repeated.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ranked table reading: outliers, formulas, unclassified count
- The structures worth borrowing, named
- Three working hooks in the user's own material, scored
- What the collection cannot tell us, stated

## Example

A collection of fourteen posts about freelancing: the top outlier is a confession hook at several times the median reach. The borrowable structure is cost-plus-confession. The user's version uses their own invoice story, not the original's numbers.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Scraping or buying data instead of collecting by hand
- Copying the topic and story instead of the structure
- Reading one outlier as a strategy
- Collections mixing niches, so the median means nothing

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
