---
name: fb-repurpose
description: Turn one piece of content into the other Facebook formats without repeating itself: a video into a Reel, a post into a Story sequence, a live session into clips and a written summary, each re-hooked for its surface. Use when the user has one strong piece and wants more from it.
---

# fb-repurpose

Repurposing is re-hooking, not reposting. Each surface decides in a different window, so each version gets its own first line, its own shape, and its own ask, while the core idea stays one.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The source piece: link description, transcript, or text
- Which surfaces are wanted: Reel, post, Stories, group post, live topic
- The strongest moment or line in the source
- The job of the set as a whole

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Extract the core idea in one sentence and the two or three supporting beats. Everything repurposed must still be that idea, or it is a new piece pretending to be a version.
2. For each surface, write a native hook: Reel hook spoken plus on screen, post first line before the fold, Story first frame, group post as a discussion question. Never reuse the same opening everywhere.
3. Cut, do not compress. A Reel from a long video is the single best beat with its own payoff, not the whole video sped up. A post from a video is the argument in writing, not the transcript.
4. Stagger the set so the same audience does not see the same idea four times in one day. Name the order and the spacing in the output.
5. Give each version its own ask matched to its surface: replies on Stories, discussion in the group, shares on the post, follows on the Reel.
6. Score each version's hook with tools/hookscore.py before delivering the set.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The core idea and its beats
- One native version per surface, each with its own hook
- Posting order and spacing
- The ask for each version

## Example

Source: the clause video. Reel: the invoice beat alone, hook "4 HOURS A WEEK". Post: the written story with the question ending. Stories: poll sequence. Group post: "What clause in your contracts would you delete?" with the story as context, posted two days later.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Posting the identical caption and visual to every surface
- Compressing instead of cutting, so every version feels rushed
- Same-day flooding that trains the audience to skip
- Versions with no ask, or the same ask four times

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
