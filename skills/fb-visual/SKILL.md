---
name: fb-visual
description: Direct the visual half of a Facebook post, Reel cover, or video: one focal point readable at feed size, on-image words that add what the caption cannot say, and a shot list the user can actually produce. Use when the user asks what the image should look like, wants a cover, or a visual brief.
---

# fb-visual

In the feed the visual is seen before a single word is read. This skill treats it as half the promise: it shows, the first line says, and neither repeats the other.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `fb-core` instead of writing around the gap.

## Inputs

- The post or video promise in one sentence
- What the user can photograph, film, or screenshot
- Brand visual rules from visual-guidelines.md
- The surface: feed post, Reel cover, video visual, Story

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the one focal point: a face, an object, a before-and-after, a number. If everything is focal, nothing is. Describe it at feed size, next to family photos.
2. Write on-image words of six or fewer that add information the caption does not carry. The visual shows the result; the words name the cost, or the reverse.
3. Check contrast and crop for mobile first: subject out of the edges, text away from interface zones, readable without zooming. Describe the safe area in the brief.
4. Give a shot list the user can produce today: phone position, light, what to hold, what to clear out of frame. No stock-photo fantasy the user cannot recreate.
5. Keep the series look consistent: same colors, same text treatment, same corner mark if brand memory says so. Recognition is earned across posts, not inside one.
6. Deliver the brief plus a fallback version using only a screenshot or a plain background, for the days production fails.

## Output

Return the FaceMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The visual concept in one sentence
- On-image words, exact
- Shot list with phone-level instructions
- Crop and safe-area notes, plus the fallback version

## Example

Post about the invoice clause. Visual: the invoice filling the frame, formatting line circled in the brand color, on-image words "4 HOURS A WEEK". Shot list: phone flat above the desk, daylight from the left, hand holding a pen at the circled line. Fallback: screenshot of the template with the same words.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Text that repeats the first line word for word
- Busy collages that read as noise at feed size
- Faces cropped by the interface or text under buttons
- A look that changes every post so nobody recognizes the Page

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
