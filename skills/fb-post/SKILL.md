---
name: fb-post
description: Write a Facebook Page or professional-profile post that earns the stop: a first line that works before the fold, one idea developed in short paragraphs, a visual brief, and one ask. Use when the user wants a text post, a photo post caption, a story told in writing, or asks what to post today.
---

# fb-post

A Facebook post is read in a feed, on a phone, between family photos. The first line is the whole audition. This skill writes posts that survive that context: hook first, white space, one idea, one ask.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The topic and the one idea the post must land
- The job: reach, conversation, trust, or sales - pick one
- Any real detail only the user has: a number, a name, a moment
- The visual that will sit with it, or none

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write three first lines before writing the post: a confession, a cost, and a contradiction. Score them with tools/hookscore.py and keep the winner. The first line must work before the fold, with no greeting and no announcement of the topic.
2. Open the loop the first line promised. The second paragraph pays part of it, not background. Background goes after the reader cares, or nowhere.
3. Develop one idea in short paragraphs, one to three lines each. A wall of text on mobile is a closed door. Every paragraph either advances the idea or is cut.
4. Put the searchable words in the first two lines as plain language a person would type into Facebook search. Hashtags are labels at the end, a few specific ones, never a wall.
5. End with one ask matched to the job: a question for conversation, a share prompt naming who it is for, or the next step for sales. Two asks is the same as none.
6. Lint the caption with tools/caption_linter.py and score the draft with tools/content_scorer.py --type post. Fix the weakest component, then re-run.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Three scored first lines and the winner
- The post, ready to paste, paragraphs broken for mobile
- The visual brief in one line: what the image shows and its on-image words, if any
- The one ask, named

## Example

First line: "I charged for the formatting, not the work. Four hours a week of it." Then the invoice story in five short paragraphs, the clause that caused it, the template that ended it, and one question: "What line on your invoice would embarrass you if a client read it closely?"

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Starting with a greeting, a date, or "just sharing" - the feed does not wait
- Five ideas in one post, so none of them is shareable
- A link as the whole post with no reason to stop scrolling
- Hashtag walls and tagging people who are not in the story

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
