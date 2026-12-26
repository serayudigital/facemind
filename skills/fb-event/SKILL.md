---
name: fb-event
description: Plan a Facebook Event that people actually attend: the event page copy, the invitation logic, reminder posts and Stories, and the follow-up that turns attendees into community. Use when the user wants an event, a workshop, a meetup, or a live session with registration.
---

# fb-event

An event page is a promise with a date. This skill writes the copy that makes the right people commit, the reminders that make them show up, and the follow-up that makes it worth repeating.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- What the event is, when, where or online, and cost if any
- Who it is for and who it is not for
- Capacity or any real limit
- What attendees leave with

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the event title as outcome plus audience, not a topic label. The cover visual carries the same promise in six words or fewer.
2. Event description in order: who it is for, what happens, what they leave with, logistics, cost and refund honesty, host proof. No invented attendance numbers or past-event claims.
3. Plan invitations by relevance, not volume: group members, past attendees, people who asked the question the event answers. Mass invites train people to ignore the Page.
4. Reminder rhythm: announcement post, one value post teaching part of the topic, Story sequence the day before, a short live or post on the day. Each reminder adds information, not just urgency.
5. Day-of plan: pinned post with joining details, comment monitoring, what happens if technology fails. Boring logistics decided early save the event.
6. Follow-up within a day: thank-you post with the best moment, resources promised, photos or clips with permission, and the next step for people who came and people who missed it.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Event title, cover words, and full description
- Invitation list logic by relevance
- Reminder sequence with drafts
- Day-of checklist and follow-up drafts

## Example

"Clause Clinic: Fix Your Freelance Contract Live" - ninety minutes, online, attendees leave with a revised clause list. Reminders teach one clause per post. Follow-up shares the template and the replay for people who missed it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Topic-label titles nobody can commit to
- Invented scarcity or attendance claims
- Reminder spam with no new information
- No follow-up, so the event evaporates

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
