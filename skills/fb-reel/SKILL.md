---
name: fb-reel
description: Script a Facebook Reel that holds past the first second: spoken and on-screen hook together, beats that change before they repeat, captions that carry the meaning with the sound off, and an ending that loops or lands. Use when the user wants a Reel, a short vertical video, or a spoken tip under a minute.
---

# fb-reel

A Reel is decided before the second sentence, often with the sound off. This skill scripts for both ears and eyes: the hook is spoken, written on screen, and shown, all in the first second.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The one tip, story, or demonstration the Reel delivers
- The target length in seconds
- What can be shown on camera, not only said
- The job: reach, followers, conversation, or sales

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the hook three ways - negative command, number, confession - as spoken line plus on-screen text of six words or fewer. They must agree, not repeat. Score with tools/hookscore.py.
2. Start mid-action or mid-claim. No logo, no greeting, no "in this Reel". The first frame already shows the thing the hook names.
3. Beat the script with tools/beats.py against the target length. Every beat changes the picture, the number, or the angle. A beat that repeats the last one is where thumbs move.
4. Write captions as meaning, not transcript: short lines, the key words larger, readable at arm's length. Assume sound off and make it still work.
5. End on the payoff, then either loop back to the opening frame or ask the one question. A Reel that trails off teaches people to leave earlier next time.
6. Score with tools/content_scorer.py --type reel. Fix the weakest component before recording.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Hook: spoken line, on-screen text, first frame described
- Beat sheet with timings from tools/beats.py
- Caption lines as they will appear
- The ending: loop point or the one ask

## Example

Hook on screen: "4 HOURS A WEEK". Spoken: "I billed four hours a week for formatting." Beats: the invoice close-up, the clause highlighted, the template filled in, the new total. End frame matches the opening invoice shot, so the loop closes.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A hook that only works with sound on
- Reading a caption aloud word for word
- One static shot for the whole Reel
- Saving the payoff for a part two nobody asked for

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
