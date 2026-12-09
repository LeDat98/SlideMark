# Design report: deck Q  (rubric v1, judge claude-opus-5-5, R=3 runs, 2026-12-09)

## Summary
Deck **56** (54-57)  Acceptable  ·  Slides 57 (bottom quartile 50)  ·  Deck KPIs 53
Gates: slide 2 capped at 59 (G-12=2); slide 3 capped at 59 (G-01=2); slide 4 capped at 59 (G-09=2); slide 5 capped at 59 (G-09=2); slide 6 capped at 59 (unstable G-12,T-TIME-01); slide 8 capped at 59 (G-09=2); slide 9 capped at 59 (G-12=2); slide 10 capped at 59 (G-12=2); slide 11 capped at 59 (G-09=2); slide 12 capped at 59 (G-01=2); slide 14 capped at 59 (G-09=2). Unstable KPIs: G-03 (slide 6), G-10 (slide 6), G-12 (slide 6), T-TIME-01 (slide 6).

## Deck KPIs
| id | name | w | s (runs) | evidence (+/-) |
|---|---|---|---|---|
| D-01 | Narrative and storyline | 5 | 2 (2,2,2) | - titles are topic labels throughout; + answer early on slide 2, asks on slide 15 |
| D-02 | Consistency as one system | 4 | 4 (3,4,4) | + identical navy title band, footer and page number on every content slide; - accent bar placement and tile colour vary (orange/teal) |
| D-03 | Variety of form | 3 | 4 (4,4,4) | + bars, KPI cards, tables, timeline, chevrons, quote, numbered lists; - tables used for hiring trend |
| D-04 | Pacing and framing slides | 3 | 3 (3,3,3) | + cover and closing asks; - no agenda in 15 slides |
| D-05 | Fit to purpose and audience | 3 | 3 (3,3,3) | + board register; - few sources or notes for a reading deck |

## Slides
| # | topic | general | topic | raw | cap | score (range) | band | weakest KPIs (loss) |
|---|---|---|---|---|---|---|---|---|
| 1 | Framing slides (cover, agenda, section, closing, decision) | 78 | 69 | 74 | - | 74 (70-77) | Good | G-05 (2.5), T-FRAME-03 (2.0), T-FRAME-01 (1.2) |
| 2 | Text argument / message slide | 61 | 64 | 62 | 59 (G-12=2) | 59 (58-59) | Acceptable | G-12 (3.8), G-05 (3.8), T-TEXT-01 (2.5) |
| 3 | KPI cards / key numbers | 42 | 45 | 43 | 59 (G-01=2) | 43 (42-43) | Fail | G-12 (3.8), G-05 (3.8), G-03 (3.8) |
| 4 | KPI cards / key numbers | 68 | 74 | 70 | 59 (G-09=2) | 59 (59-59) | Acceptable | G-09 (3.8), T-KPI-02 (2.5), G-01 (2.5) |
| 5 | Data chart | 69 | 79 | 73 | 59 (G-09=2) | 59 (59-59) | Acceptable | G-09 (3.8), G-01 (2.5), T-CHART-06 (1.5) |
| 6 | Timeline and roadmap | 70 | 57 | 65 | 59 (unstable G-12,T-TIME-01) | 59 (56-79) | Acceptable / Good (borderline) | T-TIME-02 (2.5), G-03 (2.5), G-01 (2.5) |
| 7 | Comparison and options | 66 | 74 | 69 | - | 69 (59-71) | Acceptable / Good (borderline) | T-CMP-02 (2.5), G-05 (2.5), G-01 (2.5) |
| 8 | Text argument / message slide | 70 | 70 | 70 | 59 (G-09=2) | 59 (59-59) | Acceptable | G-09 (3.8), T-TEXT-01 (2.5), G-01 (2.5) |
| 9 | Text argument / message slide | 43 | 45 | 43 | 59 (G-12=2) | 43 (42-47) | Fail | T-TEXT-01 (3.8), G-12 (3.8), G-05 (3.8) |
| 10 | Data table | 57 | 59 | 58 | 59 (G-12=2) | 58 (55-63) | Acceptable | G-12 (3.8), T-TABLE-02 (2.5), G-06 (2.5) |
| 11 | Data chart | 68 | 79 | 72 | 59 (G-09=2) | 59 (59-59) | Acceptable | G-09 (3.8), G-01 (2.5), T-CHART-06 (1.5) |
| 12 | Data table | 61 | 52 | 58 | 59 (G-01=2) | 58 (50-58) | Fail / Acceptable (borderline) | T-TABLE-02 (3.8), G-01 (3.8), G-03 (2.5) |
| 13 | Text argument / message slide | 66 | 64 | 66 | - | 66 (64-70) | Acceptable | T-TEXT-01 (2.5), G-06 (2.5), G-05 (2.5) |
| 14 | Timeline and roadmap | 57 | 57 | 57 | 59 (G-09=2) | 57 (54-59) | Acceptable | G-12 (3.8), G-09 (3.8), T-TIME-02 (2.5) |
| 15 | Framing slides (cover, agenda, section, closing, decision) | 76 | 75 | 76 | - | 76 (73-79) | Good | G-03 (2.5), G-10 (1.5), G-08 (1.5) |

## Top fixes (gates and soft gates first, then by weighted loss)
1. Slide 2, G-05 White space and density (level 2, loss 3.8): hollow support cards; text fills under half
2. Slide 2, G-12 Fidelity and polish (level 2, loss 3.8): orphan 'る' and split word; text touches box edges
3. Slide 3, G-01 One message, true to content (level 2, loss 3.8): label title; four facts with equal weight
4. Slide 3, G-05 White space and density (level 2, loss 3.8): cards hollow with text floating mid-card
5. Slide 3, G-12 Fidelity and polish (level 2, loss 3.8): number split from its unit across lines

## Evidence lines
slide | KPI | s (runs) | sign | what is seen
S1 | G-01 | 4 (4,4,4) | + | title, owner, purpose, date
S1 | G-02 | 4 (4,4,4) | + | classic cover
S1 | G-03 | 4 (5,4,4) | + | large white title first, subtitle second
S1 | G-04 | 4 (4,4,3) | + | shared left edge
S1 | G-05 | 3 (4,3,3) | + | deliberate open cover
S1 | G-05 | 3 (4,3,3) | - | content sits mid-left with a large empty lower half
S1 | G-06 | 4  | + | clear scale
S1 | G-07 | 5 (5,5,4) | + | minimal
S1 | G-08 | 4 (4,4,4) | + | navy with one orange accent
S1 | G-09 | 4  | + | white on navy; subtitle light blue still readable
S1 | G-10 | 4 (4,5,4) | + | one accent
S1 | G-11 | 5 (5,5,4) | + | topic in one look
S1 | G-12 | 5 (5,5,4) | + | clean
S1 | G-13 | 4 (4,4,4) | + | distinct navy cover consistent with header bands
S1 | G-14 | N/A  | ? | (no evidence given)
S1 | T-FRAME-01 | 4 (4,4,4) | + | three levels
S1 | T-FRAME-02 | 4 (4,4,4) | + | company, purpose, date
S1 | T-FRAME-02 | 4 (4,4,4) | - | no presenter
S1 | T-FRAME-03 | 3 (3,3,3) | + | not an agenda
S1 | T-FRAME-03 | 3 (3,3,3) | - | no agenda follows
S1 | T-FRAME-04 | 4 (4,4,4) | + | orange rule anchor
S2 | G-01 | 4 (4,4,3) | + | lead goal in a banner, supporting goals below
S2 | G-01 | 4 (4,4,3) | - | label title
S2 | G-02 | 4 (4,4,4) | + | hero banner plus two support cards shows hierarchy
S2 | G-03 | 4 (4,4,4) | + | banner is focal
S2 | G-04 | 3 (3,3,3) | + | cards share edges
S2 | G-04 | 3 (3,3,3) | - | text flush to box edges
S2 | G-05 | 2 (3,2,2) | - | hollow support cards; text fills under half
S2 | G-06 | 3  | - | mid-word breaks ('時/間', 'つく/る')
S2 | G-07 | 4 (5,4,4) | + | three short statements
S2 | G-08 | 4 (4,4,3) | + | navy banner = main goal
S2 | G-09 | 5  | + | high contrast
S2 | G-10 | 3 (3,3,4) | - | all text bold
S2 | G-11 | 4 (4,4,4) | + | main goal clear at once
S2 | G-12 | 2 (2,2,2) | - | orphan 'る' and split word; text touches box edges
S2 | G-13 | 3 (3,3,3) | + | consistent
S2 | G-13 | 3 (3,3,3) | - | left-bar cards differ from other cards
S2 | G-14 | N/A  | ? | (no evidence given)
S2 | T-TEXT-01 | 3 (4,3,3) | - | title is a label (社長メッセージ)
S2 | T-TEXT-01 | 3 (4,3,3) | + | banner carries the claim
S2 | T-TEXT-02 | 5 (5,5,4) | + | three items
S2 | T-TEXT-03 | 3 (4,3,3) | + | goal then supports
S2 | T-TEXT-03 | 3 (4,3,3) | - | supports differ in form
S2 | T-TEXT-04 | 3 (3,4,3) | + | numbers
S2 | T-TEXT-04 | 3 (3,4,3) | - | not emphasised separately
S2 | T-TEXT-05 | 4 (4,4,4) | + | text form deliberate
S3 | G-01 | 2 (2,2,3) | - | label title; four facts with equal weight
S3 | G-02 | 2 (2,2,2) | - | key numbers inside bold sentences, not shown big
S3 | G-03 | 2 (2,2,2) | - | four equal bold cards; orange top bar weakly marks one
S3 | G-04 | 4 (3,4,4) | + | 2x2 grid with equal cards and gutters
S3 | G-05 | 2 (2,2,2) | - | cards hollow with text floating mid-card
S3 | G-06 | 3  | + | one bold size in all cards
S3 | G-06 | 3  | - | 2.1/兆円 broken across lines on card one
S3 | G-07 | 3 (3,3,3) | - | sentences instead of figures
S3 | G-08 | 3 (3,2,3) | + | orange marks market size
S3 | G-08 | 3 (3,2,3) | - | teal bars meaningless
S3 | G-09 | 5  | + | high contrast
S3 | G-10 | 2 (2,2,2) | - | all text bold
S3 | G-11 | 2 (2,2,2) | - | numbers need reading
S3 | G-12 | 2 (2,3,2) | - | number split from its unit across lines
S3 | G-13 | 3 (3,3,3) | - | top-bar cards differ from left-bar cards elsewhere
S3 | G-14 | N/A  | ? | (no evidence given)
S3 | T-KPI-01 | 3 (3,3) | + | values with units
S3 | T-KPI-01 | 3 (3,3) | - | periods missing for some
S3 | T-KPI-02 | 2.5 (3,2) | + | some bases
S3 | T-KPI-02 | 2.5 (3,2) | - | 38%, 41% bare
S3 | T-KPI-03 | 1.5 (1,2) | - | numbers same size as surrounding text
S3 | T-KPI-04 | 3.5 (4,3) | + | four uniform cards
S3 | T-KPI-05 | 4 (4,4) | + | consistent formats
S3 | T-TEXT-01 | 2  | - | label title; message only from reading all cards
S3 | T-TEXT-02 | 4  | + | four items, one to three lines each
S3 | T-TEXT-03 | 3  | + | parallel fact statements
S3 | T-TEXT-03 | 3  | - | order and grouping not explained
S3 | T-TEXT-04 | 3  | + | every card has a number
S3 | T-TEXT-04 | 3  | - | numbers not emphasised over text
S3 | T-TEXT-05 | 2  | - | numeric facts left as prose; key numbers or a growth chart would serve better
S4 | G-01 | 3 (3,3,3) | + | targets with baselines; sales in orange
S4 | G-01 | 3 (3,3,3) | - | label title
S4 | G-02 | 4 (5,4,4) | + | big-number cards with baseline under each fit a target scorecard
S4 | G-03 | 4 (4,4,4) | + | orange 420 is focal, then other numbers
S4 | G-04 | 4 (4,3,4) | + | cards equal, gaps equal
S4 | G-04 | 4 (4,3,4) | - | 2-card second row centred, ragged
S4 | G-05 | 4 (4,3,4) | + | body filled
S4 | G-06 | 4  | + | number, label, baseline sizes distinct
S4 | G-07 | 4 (4,4,4) | + | minimal words
S4 | G-08 | 4 (4,4,4) | + | orange = key figure
S4 | G-09 | 2  | + | good contrast; grey baselines readable
S4 | G-10 | 4 (5,4,4) | + | accent used once on revenue
S4 | G-11 | 4 (5,4,4) | + | numbers readable at thumbnail size
S4 | G-12 | 4 (4,4,4) | + | clean
S4 | G-13 | 4 (4,4,4) | + | consistent card system
S4 | G-14 | N/A  | ? | (no evidence given)
S4 | T-KPI-01 | 4 (4,4,4) | + | value, unit, label; period in title
S4 | T-KPI-02 | 3 (3,3,3) | + | baseline per card
S4 | T-KPI-02 | 3 (3,3,3) | - | ARR has no comparison; '同' base implicit
S4 | T-KPI-03 | 5 (5,5,4) | + | numbers about 2.5x label size
S4 | T-KPI-04 | 4 (4,3,4) | + | 5 cards ordered sales to customers
S4 | T-KPI-04 | 4 (4,3,4) | - | ragged second row
S4 | T-KPI-05 | 4 (4,4,4) | + | consistent scales
S5 | G-01 | 3 (3,3,3) | + | orange bar shows the leader; period in title
S5 | G-01 | 3 (3,3,3) | - | label title
S5 | G-02 | 4 (4,4,4) | + | sorted bars make shares comparable
S5 | G-03 | 4 (4,4,4) | + | orange top bar focal
S5 | G-04 | 4 (4,4,4) | + | bars equal height and gap
S5 | G-05 | 4 (4,4,4) | + | chart fills body
S5 | G-06 | 4  | + | clear sizes
S5 | G-07 | 5 (5,5,4) | + | values once, no legend
S5 | G-08 | 4 (4,4,4) | + | orange focus, navy rest
S5 | G-09 | 2  | + | strong marks
S5 | G-10 | 4 (5,4,4) | + | emphasis spent once (orange bar); values bold but uniform
S5 | G-11 | 4 (4,4,4) | + | leader visible at once
S5 | G-12 | 4 (4,5,4) | + | clean
S5 | G-13 | 4 (4,4,4) | + | matches slide 11 chart
S5 | G-14 | N/A  | ? | (no evidence given)
S5 | T-CHART-01 | 4 (4,5,4) | + | sorted bars for shares
S5 | T-CHART-01 | 4 (4,5,4) | - | part-of-whole not explicit (no 100% cue)
S5 | T-CHART-02 | 4 (4,4,4) | + | bars from zero
S5 | T-CHART-03 | 5 (5,5,4) | + | direct labels with %
S5 | T-CHART-04 | 4 (4,4,3) | + | one accent bar
S5 | T-CHART-05 | 5 (5,5,4) | + | no gridlines
S5 | T-CHART-06 | 3 (3,3,3) | + | subject and period
S5 | T-CHART-06 | 3 (3,3,3) | - | finding not stated
S6 | G-01 | 3 (3,3,3) | + | three outcomes by year
S6 | G-01 | 3 (3,3,3) | - | label title
S6 | G-02 | 4 (4,5,4) | + | timeline with cards fits yearly sequence
S6 | G-03 | 3 (2,4,3) | + | years lead
S6 | G-03 | 3 (2,4,3) | - | bottom navy band (release cadence note) is the heaviest element
S6 | G-04 | 5 (5,5,4) | + | years, dots and cards share column centres
S6 | G-05 | 4 (4,4,4) | + | body filled evenly
S6 | G-06 | 4  | + | clear sizes; JA breaks at phrases
S6 | G-07 | 4 (4,4,4) | + | short outcomes
S6 | G-08 | 3 (3,4,3) | + | orange dots
S6 | G-08 | 3 (3,4,3) | - | orange carries no meaning here
S6 | G-09 | 5  | + | high contrast
S6 | G-10 | 2 (2,4,2) | - | all text bold; banner emphasises a detail
S6 | G-11 | 4 (4,4,3) | + | three-year roadmap clear
S6 | G-12 | 4 (4,5,3) | + | clean
S6 | G-13 | 4 (4,4,4) | + | consistent shadows and band
S6 | G-14 | N/A  | ? | (no evidence given)
S6 | T-TIME-01 | 4 (4,5,3) | + | years ordered, even
S6 | T-TIME-02 | 3 (3,4,3) | + | items at their year
S6 | T-TIME-02 | 3 (3,4,3) | - | start/end implied
S6 | T-TIME-03 | 3 (3,3,3) | + | one stream
S6 | T-TIME-04 | 3 (3,4,3) | + | years clear
S6 | T-TIME-04 | 3 (3,4,3) | - | no milestone emphasis
S6 | T-TIME-05 | 3 (2,3,3) | - | no status
S6 | T-TIME-05 | 3 (2,3,3) | + | cadence band adds timing
S7 | G-01 | 3 (3,3,3) | + | own row highlighted
S7 | G-01 | 3 (3,3,3) | - | label title, no verdict
S7 | G-02 | 4 (4,4,4) | + | table with aligned criteria suits the comparison
S7 | G-03 | 4 (3,4,4) | + | own row highlighted and bold is focal
S7 | G-04 | 4 (4,4,4) | + | columns aligned
S7 | G-04 | 4 (4,4,4) | - | B row lacks fill so zebra looks inconsistent
S7 | G-05 | 3 (2,3,3) | + | table fills width
S7 | G-05 | 3 (2,3,3) | - | empty band below the table
S7 | G-06 | 4  | + | sizes consistent, no bad breaks
S7 | G-07 | 2 (1,2,2) | - | each cell repeats its column header (月額, 導入日数, サポート満足度, API連携数)
S7 | G-08 | 4 (4,4,4) | + | orange tint = own company
S7 | G-09 | 4  | + | good contrast
S7 | G-10 | 4 (4,4,4) | + | bold and fill only on own row
S7 | G-11 | 3 (2,3,3) | + | own row visible
S7 | G-11 | 3 (2,3,3) | - | which values win needs reading
S7 | G-12 | 4 (4,4,3) | + | no clipping
S7 | G-13 | 4 (4,4,3) | + | matches navy/orange system
S7 | G-14 | N/A  | ? | (no evidence given)
S7 | T-CMP-01 | 5 (5,5,4) | + | same criteria, aligned rows
S7 | T-CMP-02 | 3 (3,3,3) | + | own row highlighted
S7 | T-CMP-02 | 3 (3,3,3) | - | no bottom line
S7 | T-CMP-03 | 4 (4,4,4) | + | equal columns
S7 | T-CMP-04 | 3 (3,4,3) | + | numbers with units
S7 | T-CMP-04 | 3 (3,4,3) | - | buried after repeated labels, centred
S7 | T-CMP-05 | 5 (5,5,4) | + | three companies
S8 | G-01 | 3 (4,3,3) | - | title is a topic label (価格改定の方針)
S8 | G-01 | 3 (4,3,3) | + | item 1 states the core change; the others support it
S8 | G-02 | 3 (3,4,3) | + | numbered rows for policy points
S8 | G-02 | 3 (3,4,3) | - | numbers imply order that does not exist
S8 | G-03 | 4 (4,4,4) | + | orange first row is focal; others quieter
S8 | G-04 | 5 (5,5,4) | + | single left edge, equal gaps
S8 | G-05 | 4 (4,4,4) | + | body filled evenly
S8 | G-06 | 4  | + | consistent sizes; no bad breaks
S8 | G-07 | 4 (4,4,4) | + | concise with figures
S8 | G-08 | 4 (4,4,4) | + | orange = key point
S8 | G-09 | 2  | + | strong contrast
S8 | G-10 | 4 (4,4,4) | + | emphasis once on the price change
S8 | G-11 | 4 (4,4,4) | + | price change readable at a glance
S8 | G-12 | 5 (5,5,4) | + | clean
S8 | G-13 | 4 (4,4,4) | + | same list system as slide 15
S8 | G-14 | N/A  | ? | (no evidence given)
S8 | T-TEXT-01 | 3 (3,3,2) | + | first item carries the claim
S8 | T-TEXT-01 | 3 (3,3,2) | - | label title
S8 | T-TEXT-02 | 5 (5,5,4) | + | four one-line items
S8 | T-TEXT-03 | 3 (4,3,3) | + | ordered by importance
S8 | T-TEXT-03 | 3 (4,3,3) | - | mixed forms (decision, fact, assumption)
S8 | T-TEXT-04 | 4 (4,4,3) | + | numbers present and the key one emphasised
S8 | T-TEXT-05 | 4 (4,4,3) | + | text fits policy
S9 | G-01 | 3 (3,2,3) | + | four changes listed
S9 | G-01 | 3 (3,2,3) | - | label title
S9 | G-02 | 2 (2,2,3) | - | four cards of bold prose without headings; structure not visible
S9 | G-03 | 2 (2,2,2) | - | all four cards same bold weight; no entry point
S9 | G-04 | 3 (3,3,3) | + | 2x2 grid, equal gaps
S9 | G-04 | 3 (3,3,3) | - | text sits flush against accent bars
S9 | G-05 | 2 (2,2,2) | - | cards hollow: two lines in tall boxes
S9 | G-06 | 3  | - | mid-word breaks ('か/ら', '20名/体制')
S9 | G-07 | 3 (3,3,4) | + | facts with dates
S9 | G-07 | 3 (3,3,4) | - | full sentences
S9 | G-08 | 3 (3,3,3) | + | teal bars
S9 | G-08 | 3 (3,3,3) | - | teal encodes nothing
S9 | G-09 | 5  | + | high contrast
S9 | G-10 | 2 (2,2,2) | - | everything bold
S9 | G-11 | 2 (2,2,3) | - | must read each card
S9 | G-12 | 2 (2,2,2) | - | text touches the accent bar with no padding
S9 | G-12 | 2 (2,2,2) | - | awkward mid-word breaks
S9 | G-13 | 3 (3,3,3) | + | consistent with deck
S9 | G-13 | 3 (3,3,3) | - | card style differs from slide 3 cards
S9 | G-14 | N/A  | ? | (no evidence given)
S9 | T-TEXT-01 | 2 (2,2,2) | - | label title; message by reading
S9 | T-TEXT-02 | 4 (4,4,4) | + | one item per card
S9 | T-TEXT-03 | 3 (4,3,3) | + | parallel items
S9 | T-TEXT-03 | 3 (4,3,3) | - | order not explained
S9 | T-TEXT-04 | 3 (3,3,3) | + | dates, counts
S9 | T-TEXT-04 | 3 (3,3,3) | - | not emphasised
S9 | T-TEXT-05 | 2 (2,2,3) | - | headings missing, structure hidden in prose
S10 | G-01 | 3 (3,3,3) | + | risk/response pairs clear
S10 | G-01 | 3 (3,3,3) | - | label title
S10 | G-02 | 4 (4,4,4) | + | two-column table suits pairs
S10 | G-03 | 3 (3,3,3) | + | bold risks lead each row
S10 | G-03 | 3 (3,3,3) | - | no row stands out
S10 | G-04 | 3 (3,3,3) | + | columns aligned
S10 | G-04 | 3 (3,3,3) | - | left column left-aligned, right column centred: mixed alignment
S10 | G-05 | 3 (3,4,3) | + | table fills width
S10 | G-05 | 3 (3,4,3) | - | band below
S10 | G-06 | 3  | + | consistent sizes
S10 | G-06 | 3  | - | 改定 broken leaving 定 alone on a line
S10 | G-07 | 4 (4,4,4) | + | short phrases with numbers
S10 | G-08 | 3 (3,4,3) | + | navy header, zebra
S10 | G-09 | 5  | + | high contrast
S10 | G-10 | 3 (3,3,3) | - | whole first column bold
S10 | G-11 | 3 (3,3,3) | - | point needs reading
S10 | G-12 | 2 (2,3,2) | - | orphan character from the '改定' split
S10 | G-13 | 4 (4,4,3) | + | consistent
S10 | G-14 | N/A  | ? | (no evidence given)
S10 | T-TABLE-01 | 4 (4,4,4) | + | 4 x 2 readable
S10 | T-TABLE-02 | 3 (2,3,3) | + | text left in risk column
S10 | T-TABLE-02 | 3 (2,3,3) | - | text centred in countermeasure column
S10 | T-TABLE-03 | 4 (4,4,4) | + | distinct header, zebra
S10 | T-TABLE-04 | 3 (3,3,3) | - | no key row
S10 | T-TABLE-05 | 3 (3,4,3) | + | headers present
S11 | G-01 | 3 (3,3,3) | + | total 150 in title matches 70+40+25+15; orange bar shows the leader
S11 | G-01 | 3 (3,3,3) | - | title is a topic label
S11 | G-02 | 4 (4,4,4) | + | sorted columns suit an allocation ranking
S11 | G-03 | 4 (4,4,4) | + | orange bar is the single focal point
S11 | G-03 | 4 (4,4,4) | + | value labels bold, categories below
S11 | G-04 | 4 (4,4,4) | + | equal column widths and gaps, shared baseline
S11 | G-05 | 4 (4,4,4) | + | chart fills the body with even margins
S11 | G-06 | 4  | + | three clear sizes; JA labels fit on one line
S11 | G-07 | 4 (4,4,4) | + | values once with unit, no legend
S11 | G-08 | 4 (4,4,4) | + | orange = focus, navy = rest; meaning clear
S11 | G-09 | 2  | + | navy and orange strong on white
S11 | G-10 | 4 (5,4,4) | + | emphasis once
S11 | G-11 | 4 (4,4,4) | + | product first is clear in one look
S11 | G-12 | 4 (4,5,4) | + | no clipping
S11 | G-13 | 4 (4,4,4) | + | navy/orange system consistent with header band
S11 | G-14 | N/A  | ? | (no evidence given)
S11 | T-CHART-01 | 4 (5,4,4) | + | sorted columns for category amounts
S11 | T-CHART-01 | 4 (5,4,4) | - | part-of-whole of 150 not shown as share
S11 | T-CHART-02 | 4 (4,4,4) | + | columns from zero baseline
S11 | T-CHART-02 | 4 (4,4,4) | - | no axis, but direct labels
S11 | T-CHART-03 | 5 (5,5,4) | + | direct value labels with unit, no legend
S11 | T-CHART-04 | 4 (4,4,3) | + | one accent bar, rest muted navy
S11 | T-CHART-05 | 5 (5,5,4) | + | no gridlines, minimal ink
S11 | T-CHART-06 | 3 (3,3,3) | + | subject, period, total
S11 | T-CHART-06 | 3 (3,3,3) | - | finding not stated as a claim
S12 | G-01 | 2 (2,2,2) | - | label title; table and banner carry two unrelated messages
S12 | G-02 | 3 (2,3,3) | + | table works for three years of numbers
S12 | G-02 | 3 (2,3,3) | - | a growth trend shown as a table; no chart for the trend
S12 | G-03 | 3 (3,3,2) | + | banner is focal
S12 | G-03 | 3 (3,3,2) | - | banner is the secondary message
S12 | G-04 | 4 (4,4,4) | + | table and banner share edges
S12 | G-05 | 4 (4,4,4) | + | body balanced
S12 | G-06 | 4  | + | consistent sizes
S12 | G-07 | 2 (2,2,2) | - | 'うちエンジニア' repeated in header and every cell
S12 | G-08 | 3 (3,4,3) | + | navy base
S12 | G-08 | 3 (3,4,3) | - | no colour meaning
S12 | G-09 | 5  | + | high contrast
S12 | G-10 | 3 (3,3,2) | - | emphasis on the side message
S12 | G-11 | 3 (3,3,3) | + | topic clear
S12 | G-11 | 3 (3,3,3) | - | growth must be read
S12 | G-12 | 4 (4,4,3) | + | no clipping
S12 | G-13 | 4 (4,4,3) | + | consistent
S12 | G-14 | N/A  | ? | (no evidence given)
S12 | T-TABLE-01 | 3 (3,4,3) | + | small readable table
S12 | T-TABLE-01 | 3 (3,4,3) | - | a chart would show the rise better
S12 | T-TABLE-02 | 2 (2,2,2) | - | numbers centred and prefixed with repeated text
S12 | T-TABLE-03 | 4 (4,4,4) | + | distinct header, light zebra
S12 | T-TABLE-04 | 3 (3,2,3) | - | no key row marked
S12 | T-TABLE-05 | 4 (4,4,3) | + | headers and units (名)
S13 | G-01 | 3 (4,3,3) | - | title is a topic label (お客様の声)
S13 | G-01 | 3 (4,3,3) | + | the quote itself carries one clear proof point with numbers
S13 | G-02 | 4 (4,4,4) | + | pull quote form suits a testimonial
S13 | G-03 | 4 (4,4,4) | + | large bold quote, quieter attribution
S13 | G-04 | 3 (3,3,3) | + | quote aligned to the bar
S13 | G-04 | 3 (3,3,3) | - | attribution right-aligned far from the quote; bar extends past text
S13 | G-05 | 3 (3,3,3) | + | space around quote
S13 | G-05 | 3 (3,3,3) | - | empty area under quote inside the bar
S13 | G-06 | 3  | + | large bold quote and smaller attribution, clear roles
S13 | G-06 | 3  | - | quote breaks 現場/が mid-phrase across lines
S13 | G-07 | 4 (4,5,4) | + | no filler
S13 | G-08 | 4 (4,4,4) | + | orange bar only accent
S13 | G-09 | 4  | + | good contrast
S13 | G-10 | 4 (4,4,4) | + | single accent
S13 | G-11 | 4 (4,4,4) | + | point lands quickly
S13 | G-12 | 4 (4,4,3) | + | clean
S13 | G-13 | 4 (4,4,4) | + | consistent system
S13 | G-14 | N/A  | ? | (no evidence given)
S13 | T-TEXT-01 | 3 (3,3,3) | + | quote carries the claim
S13 | T-TEXT-01 | 3 (3,3,3) | - | label title
S13 | T-TEXT-02 | 5 (5,5,4) | + | one statement
S13 | T-TEXT-03 | 3 (4,3,3) | + | single item, nothing to parallel
S13 | T-TEXT-03 | 3 (4,3,3) | - | no grouping needed; neutral
S13 | T-TEXT-04 | 3 (3,3,4) | + | number present
S13 | T-TEXT-04 | 3 (3,3,4) | - | not emphasised
S13 | T-TEXT-05 | 4 (4,4,4) | + | text is the right form
S14 | G-01 | 3 (4,3,3) | - | title is a label (地域展開)
S14 | G-01 | 3 (4,3,3) | + | chevrons and orange band give a clear plan and target
S14 | G-02 | 4 (4,4,4) | + | chevrons for yearly phases plus takeaway band
S14 | G-03 | 4 (4,3,4) | + | orange banner is the focal point, chevrons second
S14 | G-04 | 4 (4,4,4) | + | three equal columns aligned
S14 | G-05 | 3 (3,3,2) | + | body filled
S14 | G-05 | 3 (3,3,2) | - | cards half empty
S14 | G-06 | 3  | + | consistent sizes
S14 | G-06 | 3  | - | 追/加 split leaving 加 alone on a line
S14 | G-07 | 4 (4,4,4) | + | short phrases
S14 | G-08 | 4 (4,3,4) | + | orange = takeaway
S14 | G-09 | 2  | + | white on navy strong
S14 | G-09 | 2  | - | white on orange band near the large-text limit
S14 | G-10 | 3 (3,3,4) | - | all card text bold
S14 | G-11 | 4 (4,4,4) | + | point clear quickly
S14 | G-12 | 2 (2,3,2) | - | orphan '加' from a mid-word break
S14 | G-13 | 4 (4,4,4) | + | consistent
S14 | G-14 | N/A  | ? | (no evidence given)
S14 | T-TIME-01 | 4 (4,4,3) | + | years ordered, even
S14 | T-TIME-02 | 3 (3,4,3) | + | items at year
S14 | T-TIME-02 | 3 (3,4,3) | - | no dates
S14 | T-TIME-03 | 3 (3,3,3) | + | single stream
S14 | T-TIME-04 | 3 (3,3,3) | + | years clear
S14 | T-TIME-04 | 3 (3,3,3) | - | no milestone emphasis
S14 | T-TIME-05 | 3 (2,3,3) | - | no status
S14 | T-TIME-05 | 3 (2,3,3) | + | plan only, title not about progress
S15 | G-01 | 4 (4,4,4) | + | four named approvals with figures
S15 | G-01 | 4 (4,4,4) | - | label title, acceptable on a closing
S15 | G-02 | 4 (4,5,4) | + | numbered rows fit a decision list
S15 | G-03 | 3 (3,4,3) | + | number blocks lead
S15 | G-03 | 3 (3,4,3) | - | four equal rows, all bold
S15 | G-04 | 5 (5,5,4) | + | one left edge, equal gaps
S15 | G-05 | 4 (4,4,4) | + | rows fill the body evenly
S15 | G-06 | 4  | + | clear sizes; JA clean
S15 | G-07 | 4 (4,4,4) | + | short phrases
S15 | G-07 | 4 (4,4,4) | - | 'の承認' repeated
S15 | G-08 | 3 (3,3,4) | + | teal number blocks
S15 | G-08 | 3 (3,3,4) | - | teal here, navy/orange on slide 8 for the same element
S15 | G-09 | 5  | + | high contrast
S15 | G-10 | 3 (3,4,3) | - | all text bold, so bold carries no emphasis
S15 | G-11 | 4 (4,4,4) | + | four approvals understood quickly
S15 | G-12 | 5 (5,5,4) | + | clean
S15 | G-13 | 4 (4,4,4) | + | shadowed cards consistent with deck
S15 | G-14 | N/A  | ? | (no evidence given)
S15 | T-FRAME-01 | 4 (4,4,4) | + | one idea
S15 | T-FRAME-02 | 4 (4,4,4) | + | each ask with figure or date
S15 | T-FRAME-02 | 4 (4,4,4) | - | no decision deadline
S15 | T-FRAME-03 | 4 (4,4,4) | + | 4 parallel items in deck order
S15 | T-FRAME-04 | 4 (4,4,4) | + | number blocks as one anchor

## Measured facts
- slide 1: min body 22 pt (floor 14); min text contrast 9.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料 ')
- slide 10: min body 22 pt (floor 14); min footnote 10 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料')
- slide 11: min body 28 pt (floor 14); min footnote 10 pt (floor 8); min chart 18 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 3.0:1 (chart series '投資額')
- slide 12: min body 22 pt (floor 14); min node 26 pt (floor 10); min footnote 10 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料')
- slide 13: min body 22 pt (floor 14); min footnote 10 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料')
- slide 14: min body 28 pt (floor 14); min node 22 pt (floor 10); min footnote 10 pt (floor 8); min text contrast 3.0:1 ('Rectangle 12' '各拠点で地元の会計事務所と提携し、紹')
- slide 15: min body 28 pt (floor 14); min node 26 pt (floor 10); min footnote 10 pt (floor 8); min text contrast 4.0:1 ('Rectangle 6' '1')
- slide 2: min body 28 pt (floor 14); min node 26 pt (floor 10); min footnote 10 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料')
- slide 3: min body 28 pt (floor 14); min node 24 pt (floor 10); min footnote 10 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料')
- slide 4: min body 18 pt (floor 14); min footnote 10 pt (floor 8); min text contrast 2.7:1 ('TextBox 9' '420億円')
- slide 5: min body 28 pt (floor 14); min footnote 10 pt (floor 8); min chart 18 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 3.0:1 (chart series '構成比')
- slide 6: min body 28 pt (floor 14); min node 22 pt (floor 10); min footnote 10 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料')
- slide 7: min body 18 pt (floor 14); min footnote 10 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料')
- slide 8: min body 28 pt (floor 14); min node 24 pt (floor 10); min footnote 10 pt (floor 8); min text contrast 3.0:1 ('Rectangle 6' '1')
- slide 9: min body 28 pt (floor 14); min node 24 pt (floor 10); min footnote 10 pt (floor 8); min text contrast 6.2:1 ('TextBox 4' '北斗クラウド株式会社 取締役会資料')

## Judge output problems (fix the run or re-run these KPIs)
- S4 G-09: level 2 without a matching evidence sign
- S5 G-09: level 2 without a matching evidence sign
- S8 G-09: level 2 without a matching evidence sign
- S11 G-09: level 2 without a matching evidence sign
