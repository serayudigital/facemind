---
name: fb-competitor
description: Analyze the Pages and groups the audience actually treats as alternatives: what each is known for, the job it does for the audience, and the gap the user can own without copying. Use when the user asks about competitors, benchmarking, or positioning against other Pages.
---

# fb-competitor

Competitors are whoever the audience would miss, not whoever has the most followers. This skill maps the alternatives from the user's own observations and finds the unowned job.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/positioning.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- Three to seven Pages or groups the audience also follows
- What the user has observed: formats, topics, posting rhythm, comment tone
- The user's positioning from brand memory

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. For each alternative, name the job it does for the audience in one sentence: teaches, entertains, connects, sells, reassures. Pages doing different jobs are not direct competitors.
2. Record observable facts only: formats used, pillars visible, how comments are handled, what gets shared. No invented reach, revenue, or strategy claims about other Pages.
3. Find the overlap: where the user's pillars collide with a stronger alternative, and where nobody serves the audience's stated problem.
4. Name the gap as a position the user can hold with their own material: a narrower audience, a proof style, a format nobody uses, a tone the niche lacks.
5. Turn the gap into three working hooks and one series idea. Positioning that does not change what gets published is decoration.
6. Update competitors.md with the shortlist and the gap, dated, so the next analysis starts from evidence.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Alternative map: Page, job for the audience, observable strengths
- The overlap and the unowned gap
- Three hooks and one series idea from the gap

## Example

Three freelancing Pages all teach tactics. None shows real invoices and real clauses. The gap is proof-first teaching. Hooks come from the user's own documents, which the tactic Pages cannot copy without becoming proof-first themselves.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Benchmarking follower counts instead of audience jobs
- Inventing competitors' numbers or motives
- Copying the strongest Page's format and topics
- A gap the user has no material to fill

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
