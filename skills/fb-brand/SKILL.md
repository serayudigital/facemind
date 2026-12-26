---
name: fb-brand
description: Build and maintain the Facebook brand layer: identity, voice, positioning, pillars, and visual rules written into brand memory so every skill sounds like the same Page. Use when the user wants brand voice work, positioning, or consistency across posts.
---

# fb-brand

Brand is what makes the tenth post recognizable as the same Page as the first. This skill writes the decisions into brand memory once, so no skill has to re-derive them per post.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- Who the Page is and who it serves
- What it sells or will sell, honestly stated
- Examples of writing the user likes and dislikes
- Competitors and the position against them

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write identity as facts: name, handle, who is speaking, proof that can be stated. Nothing aspirational belongs in the identity file.
2. Define voice with evidence: sentence length, direct address, humor, words used and never used. The never-say list is machine-readable because tools enforce it.
3. State positioning in one sentence: for whom, against what alternative, by what difference. If it fits every Page in the niche, it is not a position.
4. Set three to five pillars with the promise each makes. Pillars are a recognition device for strangers, not a filing system for the owner.
5. Write visual rules a phone can follow: colors, text treatment, focal point habit, what never appears. Rules requiring a designer will be broken by Friday.
6. Record prohibited claims before they are needed. The list protects the Page on the day a draft is written in a hurry.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Updated brand-memory files, ready to save
- Positioning sentence and pillar promises
- Voice rules with the never-say list
- What was decided and what remains placeholder, flagged

## Example

Position: "For freelancers who bill by the hour, against tactic Pages, by showing real documents." Voice: short sentences, direct address, never "leverage" or "game-changer". Pillars: contracts, pricing, templates, client stories.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Brand values with no observable behavior attached
- Voice described as adjectives instead of examples
- Positioning that fits the whole niche
- Visual rules nobody can execute on a phone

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
