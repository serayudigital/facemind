---
name: fb-group
description: Run a Facebook Group as a community, not a broadcast feed: membership questions, discussion prompts, moderation norms, member spotlights, and the line between group value and Page promotion. Use when the user wants a group strategy, group posts, or moderation help.
---

# fb-group

A group works when members talk to each other, not only to the admin. This skill designs the prompts, norms, and rituals that make member-to-member conversation the default.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The group's purpose and who it is for
- Current size and activity, as the user reports it
- Rules the user already enforces, or none
- How the group relates to the Page and any offer

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the group promise and membership questions that filter for it: who they are, what they want, agreement to the norms. Vague questions admit vague members.
2. Set three to five norms in plain language with consequences, pinned where new members land. Norms written before a conflict are policy; after, they are excuses.
3. Design weekly rituals members can predict: an introductions thread, a wins thread, a question day, a member spotlight. Rituals beat random prompts because members prepare for them.
4. Write discussion prompts that ask for experience, not opinions about the admin's content. The admin answers last, so members answer each other first.
5. Plan moderation honestly: what gets removed, what gets a warning, how spam and self-promotion are handled, and how much admin time it costs at the current size.
6. Keep the promotion line explicit: how often the Page or offer may appear, in what form, and what members get that non-members do not. Groups killed by selling rarely recover.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Group promise and membership questions
- Norms with consequences, ready to pin
- Weekly ritual calendar with prompt drafts
- Moderation plan and the promotion line

## Example

A freelancers group: Monday wins thread, Wednesday clause clinic where members post contract lines for discussion, Friday introductions. The admin's product appears once a month inside a teaching post, named as such.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Treating the group as a second Page feed
- Prompts only the admin can answer
- Norms invented during the first conflict
- Letting self-promotion flood until members mute the group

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
