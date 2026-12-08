# Rubric campaign 2026-12-08: fresh-agent decks after wave 1 (baseline for targets T1 and T2)

Two decks written by fresh Sonnet agents from `SKILL.md` and the brief only (`bench/lengthbench/t5/slidemark-dec08-1`,
Vietnamese, 3 builds; `bench/lengthbench/t4/slidemark-dec08-1`, Japanese board deck, 7 builds), both 0 warnings.
Opus judges, blind, R = 3, shuffled slide order; measured facts from `bench/rubric/measure.py` (after two fixes found
here: a mark's backdrop is the shape that holds its whole box; the opening glyph of `@quote` is not an overflow).

| deck | score (range) | slide mean | bottom quartile | deck KPIs | capped slides | target |
|---|---|---|---|---|---|---|
| t5 (vi) | 64 (64-67) | 64 | 58 | 64 | 3 of 15 | T1: >= 75, no cap |
| t4 (ja) | 56 (55-56) | 58 | 52 | 53 | 7 of 15 | T2: >= 75, no cap |

The earlier t5 deck (2026-11-16, another author run) scored 69: the two runs differ by author and judge noise, not by
a regression of one KPI (general KPI means moved by -0.3 .. +0.1). Wave 1 did not move the score.

Where the points go (median level under 4, both decks, approximate slide points): G-05 white space 35 (20 slides),
G-01 message 29 (titles of the briefs are topic labels), G-03 hierarchy 24, T-TEXT-01 message first 18, G-02 form 18,
G-06 type 17, G-08 colour 15, G-12 polish 13, G-10 emphasis 12.

Product defects named by the judges (wave 3 work):
- a short list beside a chart stays 15 pt at the top of a column as tall as the chart: "dead quadrant" (t4 5, 11, 12);
  `dead-space` did not fire because the text frame's box counted as content;
- five KPI cards laid 3 + 2 leave a dead bottom-right quadrant (t4 4);
- the CJK orphan squeeze (`cjk_squeeze_max` 0.15 em) is visible: "text visibly compressed" on a highlighted table row
  and a timeline label, G-06 / G-12 = 2 (t4 6, 10); a katakana word broken across lines (リ / リース);
- pale chart series under 3:1 (t4 5, 11, 12): `render.chart_series_contrast` is on in the editorial preset only;
- cards stretched over one line of text: "cards mostly empty" (t4 2, 3, 8, 9); hugged cards float instead (t5 12, 14:
  G-05 = 2), so `card_min_content` went back to opt-in and the agent needs a warning that names a denser form;
- an `hl=` row that the title does not explain (t5 11): the emphasis must be the item the title names;
- a roadmap as four plain cards with no order cue (t5 14, T-PROC-01 = 2): the author's form choice.
Brief-limited (not product): topic-label titles (G-01), no presenter / date on the cover (T-FRAME-02).
