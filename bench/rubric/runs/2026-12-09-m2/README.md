# Measurement M2 (2026-12-09): after wave 6, against the PQ targets of `docs/TARGETS.md`

Protocol of `docs/TARGETS.md` "PQ": briefs t5 (vi) and t4 (dense ja), 15 slides each; a fresh Sonnet author with
the prompt of `docs/AGENT_COST.md` Appendix A, **three author runs per brief, the median counts**; quality on the
median-cost run (t5 run b, t4 run b), Opus judges, blind, R = 3, renders from `bench/rubric/judge_render.py`.
Build: dev branch at 2c077bf (wave 6: KPI rows open and in two rows, light cards open, strip cards capped, text
after a form, `{.focal}` list items, chart colour repair, a deck-designed box keeps its box). Guide: SKILL.md of
that commit. Sources and transcripts' numbers: `bench/lengthbench/{t5,t4}/slidemark-m2-{a,b,c}/`.

## Author runs

| run | calls | output tokens | cost above start | seconds | builds |
|---|---|---|---|---|---|
| t5 a | 5 | 4,856 | 94,476 | 35.3 | 2 |
| t5 b | 4 | 4,168 | 79,624 | 28.9 | 1 |
| t5 c | 3 | 4,383 | 71,495 | 28.4 | 1 |
| t4 a | 4 | 3,588 | 74,054 | 28.5 | 1 |
| t4 b | 4 | 3,568 | 74,216 | 28.2 | 1 |
| t4 c | 5 | 3,816 | 88,342 | 32.6 | 2 |

Four of six runs built once and needed no fix round (M1: one of six). The two second builds were the author's
own second thoughts after the look (t5 a removed a table highlight it had set; t4 c looked twice), not a warning.
The only warning in all six first builds was the advisory `design-slide`.

python-pptx arm (2026-12-09, one run per brief): t5 128,212 above start, 11,971 output, 82.3 s, 5 calls;
t4 91,756, 8,167, 54.1 s, 4 calls.

## The ten rows

| id | metric | baseline t5 / t4 | M1 measured | M1 target | **M2 measured t5 / t4** | reached |
|---|---|---|---|---|---|---|
| PQ1 | rubric deck score | 66 / 57 | 64 / 58 | >= 70 / >= 63 | **64 (65-66) / 57 (56-58)** | no / no |
| PQ2 | capped slides of 15 | 3 / 7 | 5 / 4 | <= 2 / <= 4 | 3 / 4 | no / yes |
| PQ3 | lowest general KPI mean (G-01 aside) | 3.4 / 3.1 | 3.20 / 2.93 (G-05) | >= 3.6 / >= 3.4 | 3.40 (G-05) / 3.07 (G-05) | no / no |
| PQ4 | points over python-pptx (63 / 56) | +3 / +1 | +1 / +2 | >= +5 | +1 / +1 | no / no |
| PC1 | cost above start, share of python-pptx | 95% / 103% | 65% / 101% | <= 80% | **62% / 81%** | yes / no (1 point) |
| PC2 | model calls (median) | 7 / 5 | 4 / 5 | <= 5 | 4 / 4 | yes / yes |
| PC3 | output tokens, share of python-pptx | 46% / 53% | 40% / 54% | <= 45% | 37% / 44% | yes / yes |
| PC4 | SKILL.md size | 24.3k chars, 7,399 tokens | 20.8k, 6,589 | <= 21k, <= 6,500 | 20.4k, 6,499 | yes |
| PL1 | wall time (median) | 38.6 s / 37.4 s | 43.3 s (53%) / 41.7 s (77%) | <= 35 s and <= 55% | **28.9 s (35%) / 28.5 s (53%)** | yes / yes |
| PL2 | tool time | build 1.0 s, with sheet 2.6-4.1 s | unchanged | no regression | build 1.3-1.5 s here (main: 1.2-1.7 s on the same machine), with sheet 2.8-3.1 s | yes |

(PQ3 is the mean over slides of the median level of the three judges; the M1 column is recomputed the same way.)

**Reading: cost and time reached M1 except t4 cost by one point; quality did not move.** Six rows of ten are
reached on both briefs, PC1 and PQ2 on one, PQ1 / PQ3 / PQ4 on none.

## What moved inside the quality score

White space improved and the score did not, because other things capped the same slides.

- **G-05 (white space):** slides at level 2 went from 4 to 1 on t5 and from 4 to 2 on t4; the mean rose 3.20 ->
  3.40 and 2.93 -> 3.07. The open KPI rows and the capped strip cards are no longer named by any judge.
- **t5 lost its gain to three slides capped at 59:**
  - slide 4, timeline: "axis not to scale ... break marks are on the short intervals, not the long one"
    (T-TIME-01, one judge at 2, unstable). The tool drew `//` on the gaps it had stretched.
  - slide 7, steps: "awkward heading break 'Bước / 3 Attention'" (G-12 = 2, all three judges). Orphan control
    glued the last two words.
  - slide 8, 2x2 cards: "cards are hollow: content fills under half of each card height" (G-05 = 2, all three).
    The cards were boxed, not open: every t5 author copied `radius=... border=border` from the SKILL.md sample
    deck, which states a card look, and a stated card look keeps its box (a rule added in wave 6).
- **t4 is capped by its titles:** four slides at G-01 = 2 ("title is the label '市場環境'"); the brief fixes those
  titles. G-01 fell 3.20 -> 2.87 between the two measurements with a different author and the same brief, which
  is the size of the author noise on this deck. Also named: the same number three times on chart slides (G-07 = 2
  on slides 5, 11, 12: the author kept the brief's sentences beside the chart), an icon list whose three rows
  are spread over the whole body (slide 2), a short list floating beside a chart (slide 3).

## Fixed after the measurement (not re-judged)

Commit 6aa61c9, from the judges' evidence above:

| defect | fix |
|---|---|
| timeline `//` on the short gaps | the break sits on the long spans that were drawn shorter than the scale |
| 'Bước / 3 Attention' | a label and its 1-2 digit number stay together in a three-word line |
| boxed hollow cards on t5 | the SKILL.md sample states no card look, so the open default applies; `border=border` stays documented for authors who want boxes |

One blind Opus panel on the two card slides of t5 (boxed as judged against open): slide 5 G-05 3 against 2, slide
8 G-05 3 against 3 and overall 4 against 3; open ranked first on both. The open row of three text cards without
icons still "floats in the middle with large empty bands" (level 3): light cards without icons stay on the list.

These three fixes remove every cap the tool caused on t5 in this measurement; whether the deck then reaches 70
needs the next measurement (the caps hide the slide's own score, so it cannot be computed from these runs).

## What still blocks each target

- **PQ1 / PQ4 on t5:** the three caps above (fixed, unmeasured), then the general level: most general KPIs sit
  at 3.5-3.9, and 70 needs them near 4.
- **PQ1 on t4:** the titles (G-01 is a gate and the brief fixes them) and chart slides that repeat their numbers.
  The second is the author's form choice: SKILL.md does not yet say "a chart replaces the sentences it draws".
- **PQ3:** G-05 is still the lowest general KPI on both decks (3.40 / 3.07): open text cards without icons, a
  short list beside a chart, an icon list spread over the body.
- **PC1 on t4 (81%):** all three runs are at the floor of 4 calls except one; the rest is output tokens
  (3.6k against 8.2k) and the context re-read per call. Under 80% needs a shorter guide or a shorter deck source.
