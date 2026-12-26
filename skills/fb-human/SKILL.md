---
name: fb-human
description: Run the AI-fingerprint pass over Facebook drafts: stock phrases, rhythm, structure, and voice match against brand memory, with the detector report to prove the change. Use when a draft sounds like AI, sounds generic, or does not sound like the Page.
---

# fb-human

Readers forgive plain writing and punish stock writing. This skill removes the fingerprints - the phrases, the rhythm, the structure - and replaces them with the Page's own voice and detail.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The draft to humanize
- Voice profile and never-say words from brand memory
- One piece of the user's real writing as the reference, if available

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Run tools/detector.py first and read the report: which checks fail, which phrases trip. Fix causes, not symptoms.
2. Cut stock phrases and replace each with the specific thing it was hiding: the number, the name, the moment. A sentence that survives deletion of its adjectives was carrying no information.
3. Break the rhythm: vary sentence length, start some sentences mid-thought, let one paragraph be a single line. Uniform paragraphs read as generated even when the words are fine.
4. Restore the voice markers from voice.md: contractions or their absence, direct address, humor level, words the user actually uses. Compare against the reference piece line by line.
5. Run tools/humanizer.py for the mechanical pass, then re-read aloud. Anything the user would not say to a client gets rewritten or cut.
6. Re-run the detector and report both scores. The goal is not a number; it is a draft the audience recognizes as the Page.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Detector report before and after
- The humanized draft
- What was cut and what replaced it, named

## Example

Before: "In today's fast-paced world, leveraging the right template is a game-changer for freelancers." After: "I billed four hours a week for formatting. The template ended that. Here is the clause that caused it."

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Swapping synonyms while keeping generated structure
- Removing every contraction to sound professional
- Humanizing away the specific detail that made it true
- Chasing a detector score instead of the voice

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
