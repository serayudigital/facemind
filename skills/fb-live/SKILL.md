---
name: fb-live
description: Plan a Facebook Live session that holds joiners who arrive mid-stream: a looping opening, segments with reasons to stay, comment handling, and a replay plan that makes the recording worth watching. Use when the user wants to go live, plan a live Q and A, or structure a live session.
---

# fb-live

Live viewers join in the middle and decide in seconds. This skill builds the loop that re-orients every joiner, segments that reward staying, and a replay that is an asset instead of an archive.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The live topic and the promise in one sentence
- Planned length and what can be shown on screen
- Questions the audience already asks, if any
- The job: trust, teaching, launch support, or community

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the looping opening: what this is, who it is for, what happens next, repeated naturally every few minutes as people arrive. Joiners who cannot orient themselves leave.
2. Segment the session with a payoff per segment and a reason to stay for the next. Name segment times loosely; live runs long, so mark what can be cut.
3. Plan comment handling: who reads, how questions queue, which questions get answered on air versus in comments after. Say the rule out loud early.
4. Prepare the demonstration or story beats that carry the middle. Live teaching without something on screen becomes radio with a face.
5. Write the close: recap, the one next step, when the next live is, and what the replay caption will say. Then plan the replay: caption with sections, pinned comment, one clip worth cutting.
6. Promote honestly before: one post and one Story naming the topic, time, and who should come. No countdown spam.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Looping opening script, word for word
- Segment plan with payoffs and cut points
- Comment rules and question queue plan
- Close, replay caption, and clip candidate

## Example

Live clause clinic: opening loop names the topic and the template giveaway at the end. Segments: the invoice story, three member clauses reviewed, the template filled in. Replay caption carries section timestamps and the template link.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Starting with minutes of waiting and greeting by name
- No loop, so mid-stream joiners are lost
- Reading every comment and losing the segment thread
- A replay with no caption, sections, or pinned comment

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
