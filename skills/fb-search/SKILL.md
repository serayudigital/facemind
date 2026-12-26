---
name: fb-search
description: Make Facebook content findable: the words people type into Facebook search placed as plain language in first lines, captions, Page about text, group names, and event titles, without keyword stuffing. Use when the user wants search visibility, SEO, or to be found for a topic.
---

# fb-search

Facebook search rewards plain language that matches what people type. This skill places those words where they are read first and keeps them reading like sentences, because stuffing reads as spam to humans before it helps anywhere else.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The phrases the audience would type, from audience.md
- The draft or Page text to optimize
- The surface: post, Reel caption, video, group, event, Page

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. List the search phrases in the audience's words, not industry words. If the user does not know them, derive from comments and group questions they collected.
2. Place the main phrase in the first line or title as a sentence. Secondary phrases go in the caption body, about text, or description, once each, naturally.
3. Check with tools/caption_linter.py --keywords. A phrase present only inside a hashtag is a warning, not a pass.
4. Name things findably: group name, event title, series name, and playlist title carry the topic words a stranger types, with the brand name after, not before.
5. Keep hashtags as a few specific labels. They describe; they do not rank a post by volume, and a wall of them reads as desperation.
6. Re-read the optimized text aloud. If it sounds like a keyword list, rewrite until it sounds like the Page again, then re-lint.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Search phrases chosen, with where each was placed
- Optimized text, linted
- What was deliberately not stuffed, and why

## Example

Phrase: "freelance contract clause". First line: "The freelance contract clause that cost me four hours a week." Caption carries "invoice template" once. Hashtags: three labels. The post still reads like a story.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Keyword walls in captions and about text
- Industry jargon the audience never types
- Hashtags doing the job sentences should do
- Renaming everything for search until the brand disappears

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
