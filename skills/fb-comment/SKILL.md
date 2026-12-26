---
name: fb-comment
description: Write pinned comments, replies, and comment prompts that read like a person: answers that add value, disagreement handled without heat, and questions that start real threads. Use when the user wants comment replies, a pinned comment, or help answering their audience.
---

# fb-comment

Comments are where a Page becomes a community or a comment section. This skill writes replies that add something, prompts that earn real answers, and pinned comments that do a job.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/products.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The post the comments sit under
- The comments to answer, pasted by the user
- The job: conversation, correction, resource, or sales support
- Anything the user must not promise in replies

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Sort comments before answering: genuine question, shared experience, disagreement, spam or abuse, buying intent. Each gets a different reply shape; spam gets moderation, not engagement.
2. Answer questions with the answer plus one useful extra: the reason, the example, the next step. A reply that only says thanks wastes the thread's visibility.
3. Handle disagreement by naming the part that is right, then the difference, then the evidence. Never win the thread and lose the audience watching it.
4. Write the pinned comment to do one job: ask the question, hold the resource link, correct the record, or set the thread's norm. Update it when the job changes.
5. End posts with questions people can answer from experience, not yes-or-no bait. The best prompt asks for the reader's version of the story.
6. Keep replies in the Page's voice from voice.md, shorter than the post, and never argue with a screenshot of the user's own words.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Replies grouped by comment type, ready to paste
- Pinned comment draft with its job named
- One prompt question for the next post

## Example

Disagreement: "Clause four is standard, you are overthinking it." Reply: "It is standard, that is the problem. Standard clauses are written for the other side. Here is the line that cost me four hours a week, and the version I use now."

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Replying to abuse as if it were discussion
- Generic thanks under every comment
- Promising in comments what the offer does not include
- Arguing to win while the audience watches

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
