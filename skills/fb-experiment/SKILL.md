---
name: fb-experiment
description: Design honest Facebook experiments: one variable at a time across hooks, formats, posting surfaces, and asks, judged against the user's own baseline with a stop rule written first. Use when the user wants to A/B test, try a new format, or settle an argument with evidence.
---

# fb-experiment

Most Page arguments cannot be settled by opinion because both sides are guessing. This skill turns the argument into a small test with one variable, a baseline, and a decision rule agreed before the numbers arrive.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The argument or question to settle
- The user's baseline numbers for the relevant lever
- How many posts the user can commit to the test
- What decision the result will change

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the hypothesis as a falsifiable sentence: changing X will move lever Y on our rows. If no result could change the decision, it is not an experiment.
2. Change one variable: hook style, format, surface, ask, or visual treatment. Two changes at once produce a result nobody can interpret.
3. Set the sample honestly: how many posts per side, over what period, judged by which lever per reach. Small samples get longer runs or weaker claims.
4. Write the stop and decision rules before publishing: what result adopts the change, what result kills it, what result means run longer.
5. Keep everything else constant: pillar, production quality, posting rhythm. A test where one side got the best topic is rigged.
6. Report the result against the pre-written rule, including when the answer is inconclusive. Inconclusive is information; pretending otherwise is not.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Hypothesis and the single variable
- Sample plan and judging lever
- Decision and stop rules, written before publishing
- Result report against the rule, when numbers exist

## Example

Hypothesis: confession first lines earn more comments per reach than tip first lines on this Page. Four posts each side, same pillar, judged on comments per reach against the Page median. Adopt if confession wins on median, kill if it loses, extend if within noise the user defines in advance.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Changing hook, format, and topic in the same test
- Declaring a winner from one post per side
- Moving the decision rule after seeing numbers
- Testing things no decision depends on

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
