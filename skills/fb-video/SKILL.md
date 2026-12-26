---
name: fb-video
description: Plan and script a longer Facebook video for Watch: packaging first, an opening that confirms the promise, sections that escalate, and a caption that carries search words and sections. Use when the user wants a long-form video, a tutorial, a recorded talk, or a video over three minutes.
---

# fb-video

Long Facebook video lives or dies on whether the opening keeps the promise the title and visual made. This skill packages first, then scripts sections that each pay part of the promise and open the next loop.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The topic and who it is for
- The promise in one sentence a stranger understands
- The material only the user has: demonstration, story, numbers
- Target length and what can be shown on screen

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Package before scripting: title, visual text of three words or fewer, and the opening line as one promise in three parts. Score the title options with tools/hookscore.py.
2. Open by confirming the promise and showing the result or the problem. No Page intro, no biography. The first section pays part of the promise within the first minute.
3. Structure sections that escalate: problem, cause, fix, proof, next step. Each section ends with the reason to stay for the next. Beat it with tools/beats.py.
4. Write the caption with the search words in the first lines, section timestamps when the length earns them, and one link path at most. Lint with tools/caption_linter.py.
5. Plan the pinned comment before publishing: the question, the resource, or the correction. It is part of the video, not an afterthought.
6. Score with tools/content_scorer.py --type video and fix the weakest component.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Title, visual text, and opening line as one promise
- Section outline with timings and the loop each section opens
- The caption, linted, with sections if earned
- Pinned comment draft

## Example

Title: "The Clause That Cost Me 4 Hours a Week". Visual text: "CLAUSE FOUR". Opening: the invoice on screen, the formatting line circled. Sections: the invoice, the clause, the template, what changed. Pinned comment asks what clause readers would delete from their own contracts.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Scripting first and packaging whatever came out
- A title the video only reaches in the last minute
- Sections that repeat the same point at different lengths
- A caption that is only hashtags and a link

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
