---
name: fb-story
description: Plan a Facebook Stories sequence that people tap through instead of away from: one idea across frames, a sticker or question that earns a reply, and a last frame that goes somewhere. Use when the user wants Stories, a daily update, a behind-the-scenes sequence, or a poll.
---

# fb-story

Stories are a conversation surface, not a billboard. This skill plans sequences where each frame earns the next tap and at least one frame earns a reply, because replies are the point.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The one thing the sequence is about
- What can be photographed or filmed today, honestly
- The job: replies, a click, an event reminder, or trust
- Anything time-bound: a deadline, a live session, an offer end

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Decide the arc before the frames: hook frame, build frames, payoff frame, ask frame. Four to seven frames. More than that needs a story that earns it.
2. First frame carries the hook as on-screen text readable in one glance. A Story that needs the second frame to make sense loses the tap.
3. Use one interactive element with a real question: a poll with two honest options, a question sticker the user will actually answer, a quiz with a payoff. Decorative stickers teach people to skip.
4. Show process, not polish: the desk, the draft, the mistake. Stories are where the Page is a person. Keep faces and hands in frame when the user is comfortable.
5. Last frame goes somewhere: reply prompt, event, the post that explains it, or tomorrow's continuation. A sequence that just stops wastes the attention it earned.
6. Write every frame's on-screen text in the output so it can be built without re-deciding.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Frame-by-frame plan: visual, on-screen text, sticker
- The one interactive question and how replies get answered
- The last frame's destination

## Example

Frame 1: invoice photo, text "4 hours a week. On formatting." Frame 2: the clause circled. Frame 3: poll - "Do you read clause four?" Frame 4: the template. Frame 5: "Full story in today's post" with the post shared to the Story.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Reposting the feed post to Stories with no new reason to tap
- A poll whose answer changes nothing
- Text walls on a photo nobody can read at Story size
- Sequences with no last-frame destination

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
