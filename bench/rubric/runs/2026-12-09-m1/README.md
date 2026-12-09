# Measurement M1 (2026-12-09): after wave 5, against the PQ targets of `docs/TARGETS.md`

Protocol of `docs/TARGETS.md` "PQ": briefs t5 (vi) and t4 (dense ja), 15 slides each; a fresh Sonnet author with
the prompt of `docs/AGENT_COST.md` Appendix A, **three author runs per brief, the median counts**; quality on the
median-cost run (t5 run b, t4 run b), Opus judges, blind, R = 3, renders from `bench/rubric/judge_render.py`.
Build: main ca9c1a3 (wave 5: SKILL.md rewrite, number emphasis, card tiles; `dead-space` / `hollow-cards` as info).
Sources and transcripts' numbers: `bench/lengthbench/{t5,t4}/slidemark-m1-{a,b,c}/`.

## Author runs

| run | calls | output tokens | cost above start | seconds | builds |
|---|---|---|---|---|---|
| t5 a | 4 | 4,758 | 83,706 | 38.2 | 1 |
| t5 b | 4 | 4,712 | 83,834 | 43.3 | 2 |
| t5 c | 5 | 5,101 | 96,515 | 43.3 | 3 |
| t4 a | 4 | 4,201 | 78,991 | 37.8 | 2 |
| t4 b | 5 | 4,399 | 93,097 | 41.7 | 3 |
| t4 c | 5 | 4,720 | 94,984 | 44.5 | 3 |

python-pptx arm (2026-12-09, one run per brief): t5 128,212 above start, 11,971 output, 82.3 s, 5 calls;
t4 91,756, 8,167, 54.1 s, 4 calls.

## The ten rows

| id | metric | baseline t5 / t4 | M1 target | measured t5 / t4 | reached |
|---|---|---|---|---|---|
| PQ1 | rubric deck score | 66 / 57 | >= 70 / >= 63 | **64 (64-68) / 58 (57-58)** | no / no |
| PQ2 | capped slides of 15 | 3 / 7 | <= 2 / <= 4 | 5 / 4 | no / yes |
| PQ3 | lowest general KPI mean (G-01 aside) | 3.4 / 3.1 | >= 3.6 / >= 3.4 | 3.22 (G-05) / 2.89 (G-05) | no / no |
| PQ4 | points over python-pptx | +3 / +1 | >= +5 | +1 / +2 | no / no |
| PC1 | cost above start, share of python-pptx | 95% / 103% | <= 80% | 65% / 101% | yes / no |
| PC2 | model calls (median) | 7 / 5 | <= 5 | 4 / 5 | yes / yes |
| PC3 | output tokens, share of python-pptx | 46% / 53% | <= 45% | 40% / 54% | yes / no |
| PC4 | SKILL.md size | 24.3k chars, 7,399 tokens | <= 21k, <= 6,500 | 20.8k, 6,589 | chars yes, tokens no |
| PL1 | wall time (median) | 38.6 s / 37.4 s | <= 35 s and <= 55% | 43.3 s (53%) / 41.7 s (77%) | no / no |
| PL2 | tool time | build 1.0 s, with sheet 2.6-4.1 s | no regression | unchanged | yes |

**Reading: cost moved on t5 only; quality did not move; time did not improve.** Wave 5 changed how cards and
numbers are drawn and what the guide says, and the judges' scores stayed inside their noise (t5 66 -> 64, t4
57 -> 58).

## Why quality did not move (judges' own words, all three runs)

Nine slides are capped at 59, seven of them by white space (G-05 = 2):

- **Hollow cards** (t5 slides 5, 7, 8, 12; t4 slide 8): "one or two lines of text centred in boxes about 300 px
  tall", "content in the middle third of tall cards". The text is already 22-26 pt (grown), so type size is not
  the lever. Three geometries have now been judged for light cards: stretched with text at the top (3), hugging
  the text (2, "floats"), tiles with centred content (2, "hollow"). The level follows the **form**: mean G-05 by
  slide type over 75 judged slides is text-message 2.72, key-numbers 2.75, comparison 2.79, timeline 2.95,
  process-flow 3.30, data-table 3.45, data-chart 3.50, system-diagram 4.00; ink density and the largest empty
  rectangle do not correlate with it. Slides the same judges score 4 are open figures (a cycle or a flow of icon
  discs) and tight rows.
- **KPI rows** (t4 slides 2, 3, 4): "card row floats mid-slide with empty bands above and below (about 40% of the
  body)", "same role set at very different sizes (2倍 huge, 20% small)", "labels larger than values".
- **Number emphasis** (t4 slide 8, G-12 = 2 and G-06 = 2): "'12か月間' broken across lines", "enlarged inline runs
  disturb line spacing". The wave 5 feature cost this slide its polish gate.
- Smaller: a table header that leaves '度' alone on a line (t4 slide 7), stairs text touching the box edge (t5
  slide 13), rows of a three-row table stretched (t4 slides 7, 12), bands above and below a three-point timeline
  (t4 slides 6, 14; judges disagree: 2 and 4).
- Author side, not layout: topic-label titles on t4 (G-01 3.11), a KPI label that repeats its number in a
  sentence, `@vs` used for two parts of one policy, a takeaway bar about another subject.

## Why t4 still costs 101% (transcripts)

Every run that needed a fix round needed it for something the tool can prevent:

| first-build warning | runs | status |
|---|---|---|
| chart colours under 3:1 (`contrast`, the author pasted the hint's list) | t4 a, b, c | repaired by the build since 6f7da1b (`render.chart_series_fix`) |
| `bad-attr` on `hl=Tài chính .zebra` / `hl=Y\ tế` (a value with a space) | t5 b, c | accepted since 2ebb93a |
| `attr-ignored: style: palette=` in a deck with no chart | t5 a, b, c | info since 2ebb93a |
| `vs-skipped`: `@vs` followed by a list | t4 a | open (wave 6) |
| the author's own typo (Cyrillic letters in リスク) | t4 b | not preventable |
| second round: the author restructured sparse slides after the look | t4 b, c | the layout must make them right the first time |

Shape of the cost above start for a 4-call run (about 80k units): the build call 45k (the guide and the brief are
written to the cache here: 18k tokens x 1.25, plus the deck as output x 5), each further call 14-16k (0.1 x the
whole context of 90k+, of which 73k is the harness itself). So a run without a fix round costs about 62k: 68% of
python-pptx on t4, 48% on t5. `design-slide` stays as the one warning in every run and has not cost a call.

## Wave 6 (in progress)

1. KPI rows fill the body, one size per role, label never above its value; emphasised numbers never break and stay
   flat in wrapped text; header orphans; stairs padding (lane J).
2. Light cards as figures: an icon-disc stack inside the card, or open columns with no box; judged by a small
   panel before one becomes the default (lane I).
3. First build clean: the three warnings above are gone; `@vs` plus a list is next.
