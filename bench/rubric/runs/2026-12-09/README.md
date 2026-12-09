# Campaign 2026-12-09: SlideMark against ordinary python-pptx generation (cost, time, quality)

Owner request (2026-12-08): "measure token cost, generation speed and quality against generating a pptx the usual
way". Two open briefs of 15 slides (`bench/lengthbench/t5/brief.md`, Vietnamese; `bench/lengthbench/t4/brief.md`,
dense Japanese board deck), two arms each, one run per arm, the same Sonnet agent and the prompt of
`docs/AGENT_COST.md` Appendix A (the arms differ in step 2 only: SlideMark with `SKILL.md` alone, or a python-pptx
`build.py` in a venv that holds python-pptx only). Build after wave 3 (main d19a524).

Cost and time are read from the agent transcript by `bench/agent_cost.py` right after the run (cost units = fresh
input + 1.25 cache write + 0.10 cache read + 5 output); time = first to last transcript event. Quality: rubric
(`docs/DESIGN_RUBRIC.md`), Opus judges, blind (decks labelled P / Q, the arm is not named; one judge grades both
decks of a brief, each on its own against the levels), R = 3, shuffled slide order, renders from
`bench/rubric/judge_render.py`, measured facts from `bench/rubric/measure.py`.

| brief | arm | label | calls | output tokens | cost units | above start | seconds | builds | looks | deck score (range) | slide mean | capped slides |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t5 | SlideMark | Q | 7 | 5,458 | 150,598 | 121,797 | 38.6 | 2 | 2 | 66 (64-68) | 65 | 3 of 15 |
| t5 | python-pptx | P | 5 | 11,971 | 156,960 | 128,212 | 82.3 | 2 | 2 | 63 (62-64) | 62 | 7 of 15 |
| t4 | SlideMark | P | 5 | 4,328 | 123,552 | 94,751 | 37.4 | 3 | 2 | 57 (56-59) | 59 | 7 of 15 |
| t4 | python-pptx | Q | 4 | 8,167 | 120,505 | 91,756 | 54.1 | 1 | 1 | 56 (54-57) | 57 | 11 of 15 |

Reading:
- **Output tokens** 46% (t5) and 53% (t4) of python-pptx; **time** 47% and 69%.
- **Cost units** 96% and 103%: about equal. SlideMark makes one or two more model calls; the cost of reading
  SKILL.md on every call is the likely reason (not split out here). The AC4 gate (<= 35% of python-pptx) stays open.
- **Quality** is the same within the noise of the method (+3 and +1 points; single-run ranges overlap on t4). Both
  arms are Acceptable; neither reaches the 75 target. One run per arm: run-to-run spread of the authors is unknown.
- The caps differ in kind. SlideMark: white space (G-05: t4 slides 8, 9, 14; t5 slide 2), topic-label titles given
  by the brief (G-01), one polish defect. python-pptx: contrast (G-09: orange on white, pale bullets; 7 slides over
  both decks), polish defects (G-12: 4 slides of t4), white space (t5 slides 5, 7, 10, 12).
- General KPI means are within 0.3 of each other on every KPI; the lowest for both arms on t4 are G-01 message 3.1,
  G-03 hierarchy 3.1-3.4, G-05 space 3.1-3.3.

Measure fixes made during this campaign, so that a deck with unnamed shapes is judged fairly (a first scoring put
the python-pptx decks at 49 and 43: almost every slide capped at 39 because the unnamed 10-11 pt footer line and
page number were read as body text): one short line in the footer zone or a bare page number is a footnote; a run of
only bullet glyphs is a non-text mark (3:1); large text has a borderline band (2:1 .. 3:1 = level 2). The last two
apply to every deck.

Compared with the campaign of 2026-12-08 (other prompt: "improve until it is the best deck you can make"): t5 64,
t4 56 for SlideMark. The wave-3 fixes do not show as points on these briefs yet.
