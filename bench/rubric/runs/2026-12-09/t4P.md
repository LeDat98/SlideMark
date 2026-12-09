# Design report: deck P  (rubric v1, judge claude-opus-5-5, R=3 runs, 2026-12-09)

## Summary
Deck **57** (56-59)  Acceptable  ·  Slides 59 (bottom quartile 52)  ·  Deck KPIs 53
Gates: slide 3 capped at 59 (G-01=2); slide 6 capped at 59 (unstable T-TIME-01); slide 7 capped at 59 (G-12=2); slide 8 capped at 59 (G-05=2); slide 9 capped at 59 (G-05=2); slide 12 capped at 59 (G-01=2); slide 14 capped at 59 (G-05=2). Unstable KPIs: T-TIME-01 (slide 6).

## Deck KPIs
| id | name | w | s (runs) | evidence (+/-) |
|---|---|---|---|---|
| D-01 | Narrative and storyline | 5 | 2 (2,2,2) | - almost every title is a topic label (市場環境, 競合との比較, 採用計画); + answer appears early on slide 2 and closing asks on 15 |
| D-02 | Consistency as one system | 4 | 4 (4,4,4) | + identical title position, footer, page number; - green means different things across charts |
| D-03 | Variety of form | 3 | 4 (4,4,4) | + cards, tables, doughnut, bars, timeline, quote, chevrons, numbered list vary with content; - run of card slides 8-9 |
| D-04 | Pacing and framing slides | 3 | 3 (3,3,3) | + cover and closing with the asks; - no agenda or dividers in 15 slides |
| D-05 | Fit to purpose and audience | 3 | 3 (3,3,3) | + board register, JA business terms; - light density, few sources or notes for a board reading deck |

## Slides
| # | topic | general | topic | raw | cap | score (range) | band | weakest KPIs (loss) |
|---|---|---|---|---|---|---|---|---|
| 1 | Framing slides (cover, agenda, section, closing, decision) | 77 | 69 | 74 | - | 74 (70-78) | Good | G-05 (2.5), T-FRAME-03 (2.0), T-FRAME-01 (1.2) |
| 2 | Text argument / message slide | 59 | 64 | 61 | - | 61 (52-68) | Acceptable | G-03 (3.8), T-TEXT-01 (2.5), G-05 (2.5) |
| 3 | KPI cards / key numbers | 49 | 42 | 46 | 59 (G-01=2) | 46 (45-59) | Fail / Acceptable (borderline) | T-KPI-03 (4.0), G-03 (3.8), G-01 (3.8) |
| 4 | Data table | 69 | 75 | 71 | - | 71 (58-73) | Acceptable / Good (borderline) | G-03 (2.5), G-01 (2.5), G-11 (2.0) |
| 5 | Data chart | 55 | 60 | 57 | - | 57 (57-59) | Acceptable | G-09 (2.5), G-05 (2.5), G-03 (2.5) |
| 6 | Timeline and roadmap | 65 | 57 | 62 | 59 (unstable T-TIME-01) | 59 (58-73) | Acceptable / Good (borderline) | T-TIME-02 (2.5), G-05 (2.5), G-03 (2.5) |
| 7 | Comparison and options | 62 | 79 | 68 | 59 (G-12=2) | 59 (59-73) | Acceptable / Good (borderline) | G-12 (3.8), T-CMP-02 (2.5), G-06 (2.5) |
| 8 | Text argument / message slide | 57 | 49 | 54 | 59 (G-05=2) | 54 (53-57) | Acceptable | T-TEXT-01 (3.8), G-05 (3.8), G-03 (3.8) |
| 9 | Text argument / message slide | 57 | 49 | 54 | 59 (G-05=2) | 54 (49-59) | Fail / Acceptable (borderline) | T-TEXT-01 (3.8), G-05 (3.8), G-03 (3.8) |
| 10 | Data table | 66 | 59 | 63 | - | 63 (59-70) | Acceptable | T-TABLE-02 (2.5), G-05 (2.5), G-03 (2.5) |
| 11 | Data chart | 64 | 66 | 65 | - | 65 (61-66) | Acceptable | G-01 (2.5), G-08 (2.2), G-07 (2.2) |
| 12 | Data chart | 52 | 60 | 56 | 59 (G-01=2) | 56 (53-59) | Acceptable | G-01 (3.8), T-CHART-04 (3.0), G-06 (2.5) |
| 13 | Text argument / message slide | 75 | 64 | 71 | - | 71 (69-74) | Acceptable / Good (borderline) | T-TEXT-01 (2.5), G-01 (2.5), T-TEXT-04 (2.0) |
| 14 | Timeline and roadmap | 61 | 57 | 59 | 59 (G-05=2) | 59 (53-59) | Acceptable | G-05 (3.8), T-TIME-02 (2.5), G-03 (2.5) |
| 15 | Framing slides (cover, agenda, section, closing, decision) | 77 | 75 | 76 | - | 76 (72-79) | Good | G-05 (2.5), G-03 (2.5), T-FRAME-01 (1.2) |

## Top fixes (gates and soft gates first, then by weighted loss)
1. Slide 3, G-01 One message, true to content (level 2, loss 3.8): label title; four facts of equal weight, no governing point
2. Slide 7, G-12 Fidelity and polish (level 2, loss 3.8): orphan '度' in header cell from an awkward break
3. Slide 8, G-05 White space and density (level 2, loss 3.8): cards hollow (text fills about half); empty band above the grid
4. Slide 9, G-05 White space and density (level 2, loss 3.8): dead bands above and below the card grid; block floats mid-slide
5. Slide 12, G-01 One message, true to content (level 2, loss 3.8): title is a label

## Evidence lines
slide | KPI | s (runs) | sign | what is seen
S1 | G-01 | 4 (4,4,4) | + | title, owner, purpose and date stated
S1 | G-02 | 4 (4,4,4) | + | classic cover
S1 | G-03 | 4 (5,4,4) | + | large title then subtitle
S1 | G-04 | 4 (4,4,4) | + | title, subtitle, rule share the left margin
S1 | G-05 | 3 (4,3,3) | + | deliberate white cover
S1 | G-05 | 3 (4,3,3) | - | large empty lower half
S1 | G-06 | 4  | + | title/subtitle/footer scale
S1 | G-07 | 4 (4,5,4) | + | no filler
S1 | G-07 | 4 (4,5,4) | - | footer repeats subtitle
S1 | G-08 | 4 (4,4,4) | + | single red accent rule
S1 | G-09 | 4  | + | dark title on white
S1 | G-09 | 4  | - | grey subtitle lighter
S1 | G-10 | 4 (4,5,4) | + | one accent
S1 | G-11 | 5 (5,5,4) | + | topic in one look
S1 | G-12 | 5 (5,5,4) | + | clean
S1 | G-13 | 4 (4,4,3) | + | restrained corporate style
S1 | G-14 | N/A  | ? | (no evidence given)
S1 | T-FRAME-01 | 4 (4,4,4) | + | clear three levels
S1 | T-FRAME-02 | 4 (4,4,4) | + | title, company, board purpose, date
S1 | T-FRAME-02 | 4 (4,4,4) | - | no presenter
S1 | T-FRAME-03 | 3 (3,3,3) | + | not an agenda
S1 | T-FRAME-03 | 3 (3,3,3) | - | no agenda follows in a 15-slide deck
S1 | T-FRAME-04 | 4 (4,4,4) | + | one red rule anchor
S2 | G-01 | 3 (4,3,3) | - | label title
S2 | G-01 | 3 (4,3,3) | + | three statements, first is the goal
S2 | G-02 | 3 (3,3,3) | + | three statements in a list
S2 | G-02 | 3 (3,3,3) | - | numeric goal not shown as a figure
S2 | G-03 | 2 (3,2,2) | - | three equal rows; icons strongest elements
S2 | G-04 | 4 (4,4,4) | + | icons and text share edges, equal gaps
S2 | G-05 | 3 (3,3,3) | + | generous spacing
S2 | G-05 | 3 (3,3,3) | - | right half of slide empty
S2 | G-06 | 4  | + | two sizes, clean JA
S2 | G-07 | 4 (5,4,4) | + | three short statements
S2 | G-08 | 3 (3,3,3) | + | green icons only
S2 | G-08 | 3 (3,3,3) | - | colour decorative
S2 | G-09 | 5  | + | high contrast
S2 | G-10 | 2 (3,2,2) | - | three large icons encode nothing; all text bold
S2 | G-11 | 3 (4,3,3) | + | readable
S2 | G-11 | 3 (4,3,3) | - | no hero point
S2 | G-12 | 4 (4,4,3) | + | clean
S2 | G-12 | 4 (4,4,3) | - | third line has a leading space before 「
S2 | G-13 | 3 (3,4,3) | + | coherent
S2 | G-13 | 3 (3,4,3) | - | generic icon list
S2 | G-14 | N/A  | ? | (no evidence given)
S2 | T-TEXT-01 | 3 (3,3,2) | + | statements are claims
S2 | T-TEXT-01 | 3 (3,3,2) | - | title is a label
S2 | T-TEXT-02 | 5 (5,5,4) | + | three one-line items
S2 | T-TEXT-03 | 3 (4,3,3) | + | ordered goal first
S2 | T-TEXT-03 | 3 (4,3,3) | - | items mix target and vision
S2 | T-TEXT-04 | 3 (3,3,3) | + | numbers present
S2 | T-TEXT-04 | 3 (3,3,3) | - | numbers not emphasised
S2 | T-TEXT-05 | 4 (4,4,3) | + | text suits a message
S3 | G-01 | 2 (2,2,3) | - | label title; four facts of equal weight, no governing point
S3 | G-02 | 2 (2,3,2) | - | key numbers buried in sentences instead of shown big
S3 | G-03 | 2 (2,3,2) | - | four equal cards; icons dominate over numbers
S3 | G-04 | 4 (4,4,4) | + | 2x2 grid, equal gutters, icon and text aligned
S3 | G-05 | 3 (3,3,2) | + | cards fill body
S3 | G-05 | 3 (3,3,2) | - | text occupies the top half of each card
S3 | G-06 | 4  | + | heading and body sizes distinct; JA fine
S3 | G-07 | 3 (3,3,3) | + | short sentences
S3 | G-07 | 3 (3,3,3) | - | full sentences where numbers suffice
S3 | G-08 | 3 (3,3,3) | + | one green accent
S3 | G-08 | 3 (3,3,3) | - | icons decorative
S3 | G-09 | 4  | + | white on green, dark on pale
S3 | G-10 | 2 (2,2,3) | - | four large icons are the loudest items and encode nothing
S3 | G-11 | 2 (2,3,2) | - | numbers need reading
S3 | G-12 | 4 (4,4,4) | + | no defects
S3 | G-13 | 3 (3,4,3) | + | coherent
S3 | G-13 | 3 (3,4,3) | - | generic icon-card template
S3 | G-14 | N/A  | ? | (no evidence given)
S3 | T-KPI-01 | 3 (3,3) | + | values with units and labels
S3 | T-KPI-01 | 3 (3,3) | - | period missing for 38% and 41%
S3 | T-KPI-02 | 2.5 (3,2) | + | market growth and +22% have bases
S3 | T-KPI-02 | 2.5 (3,2) | - | 38% and 41% bare
S3 | T-KPI-03 | 1 (1,1) | - | numbers same size as body text; icons larger
S3 | T-KPI-04 | 3.5 (4,3) | + | four uniform cards
S3 | T-KPI-05 | 4 (4,4) | + | consistent formats (兆円, %)
S3 | T-TEXT-01 | 2  | - | label title
S3 | T-TEXT-02 | 4  | + | four items, short
S3 | T-TEXT-03 | 4  | + | parallel heading + fact form
S3 | T-TEXT-04 | 3  | + | each has a number
S3 | T-TEXT-04 | 3  | - | numbers not emphasised
S3 | T-TEXT-05 | 3  | + | text acceptable
S3 | T-TEXT-05 | 3  | - | key numbers would read better big
S4 | G-01 | 3 (3,3,3) | + | targets vs baseline shown, sales row highlighted
S4 | G-01 | 3 (3,3,3) | - | title is a label; no claim
S4 | G-02 | 4 (4,4,3) | + | table with target and baseline columns suits lookup
S4 | G-03 | 3 (4,3,3) | + | revenue row highlighted
S4 | G-03 | 3 (4,3,3) | - | numbers same size as labels; little hierarchy
S4 | G-04 | 4 (4,4,4) | + | columns aligned, numbers right-aligned
S4 | G-05 | 4 (4,4,3) | + | table fills body evenly
S4 | G-06 | 4  | + | consistent sizes
S4 | G-07 | 4 (4,4,4) | + | numbers with units
S4 | G-08 | 4 (4,4,4) | + | pink highlight = key metric
S4 | G-09 | 4  | + | good contrast
S4 | G-10 | 4 (4,4,4) | + | one highlighted row
S4 | G-11 | 3 (3,3,3) | + | sales row stands out
S4 | G-11 | 3 (3,3,3) | - | 'double' must be computed
S4 | G-12 | 4 (4,4,3) | + | no defects
S4 | G-13 | 4 (4,4,3) | + | matches table system
S4 | G-14 | N/A  | ? | (no evidence given)
S4 | T-TABLE-01 | 4 (4,4,4) | + | 5 rows x 3 columns
S4 | T-TABLE-02 | 4 (4,4,3) | + | numbers right-aligned
S4 | T-TABLE-02 | 4 (4,4,3) | - | units repeated per cell; target column before baseline
S4 | T-TABLE-03 | 4 (4,4,3) | + | navy header, light rules
S4 | T-TABLE-04 | 4 (4,4,3) | + | sales row emphasised
S4 | T-TABLE-05 | 4 (4,4,3) | + | headers with years
S4 | T-TABLE-05 | 4 (4,4,3) | - | ARR baseline '−' unexplained
S5 | G-01 | 3 (3,3,3) | + | title gives subject and year; red slice shows the leader
S5 | G-01 | 3 (3,3,3) | - | title is a label
S5 | G-02 | 3 (3,3,3) | + | doughnut for 5 shares of a whole
S5 | G-02 | 3 (3,3,3) | - | bullet list repeats the chart instead of a takeaway
S5 | G-03 | 3 (3,3,4) | + | red slice draws first
S5 | G-03 | 3 (3,3,4) | - | bullets and legend compete
S5 | G-04 | 3 (3,3,3) | + | bullets and chart in two columns
S5 | G-04 | 3 (3,3,3) | - | legend wedged between chart and right edge
S5 | G-05 | 3 (4,3,3) | + | body filled
S5 | G-05 | 3 (4,3,3) | - | left list sits in a loose band with empty space above and below
S5 | G-06 | 4  | + | consistent sizes
S5 | G-07 | 2 (1,2,2) | - | values shown three times: bullets, slice labels, legend
S5 | G-08 | 3 (3,3,3) | + | red for the top segment
S5 | G-08 | 3 (3,3,3) | - | green second slice has no meaning
S5 | G-09 | 3  | + | white labels on dark slices
S5 | G-09 | 3  | - | dark label on mid-blue 18% slice is close to the limit
S5 | G-10 | 3 (3,3,3) | + | red on largest
S5 | G-10 | 3 (3,3,3) | - | green also strong
S5 | G-11 | 4 (4,4,4) | + | manufacturing largest at a glance
S5 | G-12 | 4 (4,4,4) | + | no clipping
S5 | G-13 | 3 (3,3,3) | + | consistent palette
S5 | G-13 | 3 (3,3,3) | - | legend plus list redundancy looks default
S5 | G-14 | N/A  | ? | (no evidence given)
S5 | T-CHART-01 | 4 (4,4,4) | + | doughnut with 5 slices, sorted clockwise
S5 | T-CHART-02 | 4 (4,4,4) | + | parts add to 100%
S5 | T-CHART-03 | 3 (3,3,3) | - | legend plus direct labels plus bullet list; legend not needed
S5 | T-CHART-04 | 3 (3,3,3) | + | red top slice
S5 | T-CHART-04 | 3 (3,3,3) | - | second slice coloured green too
S5 | T-CHART-05 | 3 (3,3,3) | - | redundant labelling
S5 | T-CHART-06 | 3 (3,3,3) | + | subject and period
S5 | T-CHART-06 | 3 (3,3,3) | - | finding not stated
S6 | G-01 | 3 (3,3,3) | + | three milestones with outcomes
S6 | G-01 | 3 (3,3,3) | - | title is a topic label; no claim
S6 | G-02 | 4 (4,5,4) | + | horizontal timeline suits a yearly sequence
S6 | G-03 | 3 (3,4,3) | + | year labels bold, then text
S6 | G-03 | 3 (3,4,3) | - | red 2028 marker draws the eye without a reason
S6 | G-04 | 4 (4,4,4) | + | markers evenly spaced on one line
S6 | G-04 | 4 (4,4,4) | - | alternate above/below placement gives two text baselines
S6 | G-05 | 3 (2,3,3) | + | balanced around the axis
S6 | G-05 | 3 (2,3,3) | - | empty band above content
S6 | G-06 | 4  | + | year heading, body, footnote sizes distinct
S6 | G-06 | 4  | + | JA breaks at phrase boundaries
S6 | G-07 | 4 (4,4,4) | + | short outcome phrases
S6 | G-08 | 3 (3,3,3) | + | navy base
S6 | G-08 | 3 (3,3,3) | - | red on 2028 only, meaning unexplained
S6 | G-09 | 4  | + | strong contrast
S6 | G-09 | 4  | - | footnote grey
S6 | G-10 | 3 (3,3,3) | - | emphasis on 2028 is not the message
S6 | G-11 | 4 (4,4,3) | + | three-year roadmap readable in a glance
S6 | G-12 | 4 (4,5,4) | + | clean connectors and markers
S6 | G-13 | 4 (4,4,4) | + | clean line-and-dot system
S6 | G-14 | N/A  | ? | (no evidence given)
S6 | T-TIME-01 | 4 (4,5,3) | + | fiscal years ordered and evenly spaced
S6 | T-TIME-02 | 3 (3,4,3) | + | each item at its year
S6 | T-TIME-02 | 3 (3,4,3) | - | no start/end within year; footnote gives Q1/Q3 only in text
S6 | T-TIME-03 | 3 (3,3,3) | + | single product stream, lanes not needed
S6 | T-TIME-03 | 3 (3,3,3) | - | no owner
S6 | T-TIME-04 | 3 (3,4,3) | + | year labels clear
S6 | T-TIME-04 | 3 (3,4,3) | - | highlighted 2028 not tied to title
S6 | T-TIME-05 | 3 (2,3,3) | - | no status
S6 | T-TIME-05 | 3 (2,3,3) | + | cadence footnote
S7 | G-01 | 3 (3,3,3) | + | highlighted own row makes the point findable
S7 | G-01 | 3 (3,3,3) | - | title 'comparison with competitors' is a label; the verdict is inferred
S7 | G-02 | 4 (4,4,4) | + | table with aligned columns suits a 3x4 comparison
S7 | G-03 | 4 (3,4,4) | + | highlighted own row focal
S7 | G-04 | 4 (4,4,4) | + | columns aligned; numbers right-aligned
S7 | G-04 | 4 (4,4,4) | - | first column much wider than the rest
S7 | G-05 | 3 (3,4,3) | + | table fills body
S7 | G-05 | 3 (3,4,3) | - | rows very tall for one line each; space looks stretched to fill
S7 | G-06 | 3  | + | body size large
S7 | G-06 | 3  | - | header 'サポート満足度' breaks with '度' alone on line two
S7 | G-07 | 4 (4,5,4) | + | numbers with units, no prose
S7 | G-08 | 4 (4,4,4) | + | pink row = our company; navy header; restrained
S7 | G-09 | 4  | + | dark on light, white on navy; good contrast
S7 | G-10 | 4 (4,4,4) | + | bold and fill only on own row
S7 | G-11 | 3 (3,3,3) | + | own row stands out
S7 | G-11 | 3 (3,3,3) | - | why it wins needs reading of all cells
S7 | G-12 | 2 (2,3,2) | - | orphan '度' in header cell from an awkward break
S7 | G-13 | 4 (4,4,3) | + | flat navy table with one highlight colour matches deck
S7 | G-14 | N/A  | ? | (no evidence given)
S7 | T-CMP-01 | 5 (5,5,4) | + | same four criteria for all three companies, aligned rows
S7 | T-CMP-02 | 3 (3,3,3) | + | own row highlighted
S7 | T-CMP-02 | 3 (3,3,3) | - | no verdict line or claim title
S7 | T-CMP-03 | 4 (4,4,4) | + | equal row heights and treatment; single deliberate emphasis
S7 | T-CMP-04 | 4 (4,4,4) | + | all criteria numeric with units
S7 | T-CMP-04 | 4 (4,4,4) | - | no delta or best-in-column marker
S7 | T-CMP-05 | 5 (5,5,4) | + | three companies, four criteria
S8 | G-01 | 3 (3,3,3) | + | four policy points with figures
S8 | G-01 | 3 (3,3,3) | - | title is a label; key change not stated
S8 | G-02 | 3 (3,3,3) | + | cards for parallel points
S8 | G-02 | 3 (3,3,3) | - | the price change (one number) is not shown big
S8 | G-03 | 2 (2,2,2) | - | four equal headers; the price change does not stand out
S8 | G-04 | 4 (4,4,4) | + | 2x2 grid, equal gaps
S8 | G-05 | 2 (2,2,3) | - | cards hollow (text fills about half); empty band above the grid
S8 | G-06 | 4  | + | consistent sizes, JA breaks fine
S8 | G-07 | 4 (4,3,4) | + | concise with numbers
S8 | G-08 | 3 (3,3,3) | + | navy/green consistent
S8 | G-08 | 3 (3,3,3) | - | warning icon in same green as others
S8 | G-09 | 4  | + | good contrast
S8 | G-10 | 3 (3,2,3) | - | icons everywhere, no real emphasis
S8 | G-11 | 3 (3,3,3) | - | price figure buried in a bullet
S8 | G-12 | 4 (4,4,4) | + | no defects
S8 | G-13 | 4 (4,4,3) | + | same card system as slide 9
S8 | G-14 | N/A  | ? | (no evidence given)
S8 | T-TEXT-01 | 2 (2,2,2) | - | label title; message found by reading
S8 | T-TEXT-02 | 4 (5,4,4) | + | one bullet per card
S8 | T-TEXT-03 | 3 (4,3,3) | + | parallel cards
S8 | T-TEXT-03 | 3 (4,3,3) | - | mixed forms
S8 | T-TEXT-04 | 3 (3,3,3) | + | numbers present
S8 | T-TEXT-04 | 3 (3,3,3) | - | not emphasised
S8 | T-TEXT-05 | 3 (3,3,3) | + | text suits policy
S8 | T-TEXT-05 | 3 (3,3,3) | - | before/after price would read faster as numbers
S9 | G-01 | 3 (3,2,3) | + | four changes clearly listed
S9 | G-01 | 3 (3,2,3) | - | title is a label
S9 | G-02 | 3 (3,2,3) | + | 2x2 cards suit four parallel items
S9 | G-02 | 3 (3,2,3) | - | icons add little; card form is a default
S9 | G-03 | 2 (3,2,2) | - | four equal headers and icons
S9 | G-04 | 4 (4,4,4) | + | 2x2 grid with equal gaps
S9 | G-05 | 2  | - | dead bands above and below the card grid; block floats mid-slide
S9 | G-05 | 2  | - | cards short with one line in some
S9 | G-06 | 4  | + | header, body sizes clear; JA breaks fine
S9 | G-07 | 4 (4,3,4) | + | short phrases with dates and counts
S9 | G-07 | 4 (4,3,4) | - | bullet marker for single-item cards is redundant
S9 | G-08 | 3 (3,3,3) | + | navy headers, green icon circles
S9 | G-08 | 3 (3,3,3) | - | green icons decorate only
S9 | G-09 | 4  | + | white on navy and dark on pale; clear
S9 | G-10 | 3 (3,2,3) | - | icons on every card are decoration
S9 | G-11 | 3 (3,3,3) | + | four headings readable
S9 | G-11 | 3 (3,3,3) | - | point needs reading
S9 | G-12 | 4 (4,4,4) | + | no clipping
S9 | G-12 | 4 (4,4,4) | - | icon circles fill the header band tightly
S9 | G-13 | 4 (4,4,3) | + | same card system as slide 8
S9 | G-14 | N/A  | ? | (no evidence given)
S9 | T-TEXT-01 | 2 (3,2,2) | - | label title
S9 | T-TEXT-02 | 4 (5,4,4) | + | one bullet per card
S9 | T-TEXT-03 | 3 (4,3,3) | + | parallel
S9 | T-TEXT-03 | 3 (4,3,3) | - | order unexplained
S9 | T-TEXT-04 | 3 (4,3,3) | + | dates and headcount
S9 | T-TEXT-04 | 3 (4,3,3) | - | not emphasised
S9 | T-TEXT-05 | 3 (3,2,3) | + | text suits a list
S9 | T-TEXT-05 | 3 (3,2,3) | - | a before/after org view would show the change better
S10 | G-01 | 3 (3,3,3) | + | risk-to-countermeasure pairs are clear
S10 | G-01 | 3 (3,3,3) | - | title is a label; no prioritisation
S10 | G-02 | 4 (4,4,4) | + | two-column table suits risk-response pairs
S10 | G-03 | 3 (3,3,3) | + | header then rows
S10 | G-03 | 3 (3,3,3) | - | no row stands out
S10 | G-04 | 4 (4,4,4) | + | two equal columns, consistent left edges
S10 | G-05 | 3 (3,4,3) | + | table fills width
S10 | G-05 | 3 (3,4,3) | - | empty band under the table
S10 | G-06 | 4  | + | large body, consistent
S10 | G-06 | 4  | + | JA wraps cleanly
S10 | G-07 | 4 (4,4,4) | + | short phrases with numbers (40%, 5%, 2028)
S10 | G-08 | 3 (3,4,3) | + | navy header, zebra rows
S10 | G-08 | 3 (3,4,3) | - | colour encodes nothing beyond structure
S10 | G-09 | 5  | + | high contrast throughout
S10 | G-10 | 3 (3,3,3) | - | no emphasis on the biggest risk
S10 | G-11 | 3 (3,3,3) | + | topic clear
S10 | G-11 | 3 (3,3,3) | - | point needs reading of all rows
S10 | G-12 | 4 (4,4,4) | + | no defects
S10 | G-13 | 4 (4,4,3) | + | matches deck table style
S10 | G-14 | N/A  | ? | (no evidence given)
S10 | T-TABLE-01 | 4 (4,4,4) | + | 4 rows x 2 columns, readable
S10 | T-TABLE-02 | 3 (3,4,3) | + | text left-aligned
S10 | T-TABLE-02 | 3 (3,4,3) | - | numbers embedded in text, mixed formats
S10 | T-TABLE-03 | 4 (4,4,3) | + | distinct header, light rules, zebra
S10 | T-TABLE-04 | 3 (3,3,3) | + | header distinct
S10 | T-TABLE-04 | 3 (3,3,3) | - | no key row marked
S10 | T-TABLE-05 | 3 (3,4,3) | + | both columns labelled
S10 | T-TABLE-05 | 3 (3,4,3) | - | no impact or likelihood columns
S11 | G-01 | 3 (3,3,3) | + | title gives subject and the 150 total; bars 70+40+25+15 add to 150
S11 | G-01 | 3 (3,3,3) | - | title is a topic label, the takeaway (product first) is left to the chart
S11 | G-02 | 4 (4,4,4) | + | sorted horizontal bars suit an allocation ranking
S11 | G-02 | 4 (4,4,4) | + | long JA category labels read horizontally
S11 | G-03 | 4 (4,3,4) | + | longest red bar wins the first look
S11 | G-03 | 4 (4,3,4) | + | clear title, bars, labels levels
S11 | G-04 | 4 (4,4,4) | + | bars share one baseline and equal gaps
S11 | G-04 | 4 (4,4,4) | - | category labels right-aligned to axis with value repeated in them
S11 | G-05 | 4 (4,4,4) | + | chart fills the body with even margins
S11 | G-05 | 4 (4,4,4) | - | right third beyond the short bars is empty, but it is data space
S11 | G-06 | 4  | + | three sizes: title, labels, footer
S11 | G-06 | 4  | + | JA labels clean, no bad breaks
S11 | G-07 | 2 (2,2,3) | - | each value appears twice: in the category label ('70 億円') and as a bar label ('70')
S11 | G-07 | 2 (2,2,3) | - | unit repeated in every label
S11 | G-08 | 2 (2,2,3) | - | four different bar colours (red, green, two blues) for one series with no stated meaning
S11 | G-08 | 2 (2,2,3) | + | red does mark the largest item
S11 | G-09 | 4  | + | dark text on white; bars well separated from background
S11 | G-09 | 4  | - | pale grey-blue last bar is the weakest mark but above 3:1
S11 | G-10 | 3 (3,3,3) | + | red emphasis on the top item
S11 | G-10 | 3 (3,3,3) | - | green second bar competes with no reason
S11 | G-11 | 4 (4,4,4) | + | at a glance: product development is the biggest slice of 150
S11 | G-11 | 4 (4,4,4) | + | bars readable at half size
S11 | G-12 | 4 (4,4,4) | + | no clipping or overlap
S11 | G-12 | 4 (4,4,4) | - | value labels sit tight against bar ends
S11 | G-13 | 3 (3,3,3) | + | consistent flat style
S11 | G-13 | 3 (3,3,3) | - | bar palette looks like a default category palette rather than a chosen system
S11 | G-14 | N/A  | ? | (no evidence given)
S11 | T-CHART-01 | 5 (5,5,4) | + | sorted horizontal bar for a 4-part allocation; simplest form
S11 | T-CHART-02 | 4 (4,4,4) | + | bars start at zero
S11 | T-CHART-02 | 4 (4,4,4) | - | no axis, unit given only in labels
S11 | T-CHART-03 | 3 (3,3,3) | + | categories named directly
S11 | T-CHART-03 | 3 (3,3,3) | - | values doubled in labels and bar ends; clutter
S11 | T-CHART-04 | 3 (3,3,3) | + | largest bar in red accent
S11 | T-CHART-04 | 3 (3,3,3) | - | other bars also coloured (green, blues), so emphasis is partial
S11 | T-CHART-05 | 3 (4,3,3) | + | no gridlines
S11 | T-CHART-05 | 3 (4,3,3) | - | redundant labels
S11 | T-CHART-06 | 3 (3,3,3) | + | title names subject, period (3 years) and total
S11 | T-CHART-06 | 3 (3,3,3) | - | the finding (product first) is not stated
S12 | G-01 | 2 (2,2,2) | - | title is a label
S12 | G-01 | 2 (2,2,2) | - | bullets repeat the chart and add a second message (women managers 25%)
S12 | G-02 | 3 (3,3,3) | + | grouped columns suit yearly totals
S12 | G-02 | 3 (3,3,3) | - | bullets duplicate the chart instead of a takeaway
S12 | G-03 | 3 (3,3,3) | + | chart is the clear focus
S12 | G-03 | 3 (3,3,3) | - | bullets at similar weight compete
S12 | G-04 | 3 (4,3,3) | + | chart and bullets in two columns
S12 | G-04 | 3 (4,3,3) | - | bullet block vertically floats; continuation lines indented oddly
S12 | G-05 | 3 (4,3,3) | + | body used
S12 | G-05 | 3 (4,3,3) | - | left column has empty bands above and below the bullets
S12 | G-06 | 3  | + | sizes consistent
S12 | G-06 | 3  | - | bullets wrap with '(うちエンジニア60名)' on a second line each
S12 | G-07 | 2 (2,2,2) | - | three bullets restate the chart data verbatim
S12 | G-08 | 4 (4,4,4) | + | navy total vs green engineers, legend given
S12 | G-09 | 4  | + | good contrast
S12 | G-10 | 3 (3,3,3) | - | no emphasis on the growth; nothing highlighted
S12 | G-11 | 3 (3,3,3) | + | rising columns visible
S12 | G-11 | 3 (3,3,3) | - | point needs reading
S12 | G-12 | 4 (4,4,4) | + | no clipping
S12 | G-13 | 3 (4,3,3) | + | coherent palette
S12 | G-13 | 3 (4,3,3) | - | bullets-plus-chart repeats data
S12 | G-14 | N/A  | ? | (no evidence given)
S12 | T-CHART-01 | 4 (4,4,3) | + | grouped column for 3 years of two series
S12 | T-CHART-02 | 4 (4,4,4) | + | bars at zero
S12 | T-CHART-03 | 4 (4,4,4) | + | value labels on bars, legend below, unit (名) in legend
S12 | T-CHART-04 | 2 (2,2,2) | - | no focal series or year highlighted
S12 | T-CHART-05 | 4 (4,4,4) | + | no gridlines or effects
S12 | T-CHART-06 | 2 (2,2,2) | - | title names subject only
S13 | G-01 | 3 (4,3,3) | - | title is a topic label (お客様の声)
S13 | G-01 | 3 (4,3,3) | + | quote carries one proof point
S13 | G-02 | 4 (4,4,4) | + | large centred quote suits a testimonial
S13 | G-03 | 4 (4,4,4) | + | quote dominates, attribution secondary
S13 | G-04 | 4 (4,4,4) | + | centred axis for mark, quote and attribution
S13 | G-05 | 4 (4,4,4) | + | space isolates the quote; intentional
S13 | G-06 | 4  | + | quote, attribution, title sizes distinct; JA breaks fine
S13 | G-07 | 4 (4,5,4) | + | single quote, no filler
S13 | G-08 | 4 (4,4,4) | + | red quotation mark as the only accent
S13 | G-09 | 4  | + | dark text; grey attribution still readable
S13 | G-10 | 4 (4,4,4) | + | one accent element
S13 | G-11 | 4 (4,4,4) | + | point lands in one look
S13 | G-12 | 5 (5,5,4) | + | clean
S13 | G-13 | 4 (4,4,4) | + | restrained editorial quote style
S13 | G-14 | N/A  | ? | (no evidence given)
S13 | T-TEXT-01 | 3 (3,3,3) | + | quote carries the claim
S13 | T-TEXT-01 | 3 (3,3,3) | - | title is a label
S13 | T-TEXT-02 | 5 (5,5,4) | + | one statement
S13 | T-TEXT-03 | 3 (4,3,3) | + | single item
S13 | T-TEXT-03 | 3 (4,3,3) | - | nothing to group
S13 | T-TEXT-04 | 3 (3,3,4) | + | number present (3 days to half day)
S13 | T-TEXT-04 | 3 (3,3,4) | - | number not emphasised
S13 | T-TEXT-05 | 4 (4,4,4) | + | text is the right form for a testimonial
S14 | G-01 | 3 (4,3,3) | - | label title
S14 | G-01 | 3 (4,3,3) | + | timeline and target band
S14 | G-02 | 3 (4,3,3) | + | chevron sequence by year
S14 | G-02 | 3 (4,3,3) | - | chevrons numbered 1-2-3 duplicate year headers
S14 | G-03 | 3 (3,3,3) | + | bottom band strong
S14 | G-03 | 3 (3,3,3) | - | chevrons with '1 2 3' and year headers create two competing top rows
S14 | G-04 | 4 (4,4,4) | + | three equal columns aligned
S14 | G-05 | 2 (2,2,2) | - | cards about 60% empty under two lines of text
S14 | G-06 | 4  | + | consistent sizes; JA breaks at phrases
S14 | G-07 | 3 (3,3,3) | - | chevron numbers 1/2/3 duplicate the years
S14 | G-08 | 3 (3,3,3) | + | navy only
S14 | G-08 | 3 (3,3,3) | - | no colour for key item
S14 | G-09 | 5  | + | high contrast
S14 | G-10 | 3 (3,3,2) | - | chevron plus header band are double decoration
S14 | G-11 | 4 (4,4,3) | + | three-step expansion clear at a glance
S14 | G-12 | 4 (4,3,4) | + | no clipping
S14 | G-13 | 3 (4,3,3) | + | consistent
S14 | G-13 | 3 (4,3,3) | - | stacked chevron + header duplicates
S14 | G-14 | N/A  | ? | (no evidence given)
S14 | T-TIME-01 | 4 (4,4,3) | + | years in order, equal widths
S14 | T-TIME-02 | 3 (3,4,3) | + | items at their year
S14 | T-TIME-02 | 3 (3,4,3) | - | start/end within year implied
S14 | T-TIME-03 | 3 (3,3,3) | + | single stream
S14 | T-TIME-04 | 3 (3,3,3) | + | year names clear
S14 | T-TIME-04 | 3 (3,3,3) | - | no milestone emphasis
S14 | T-TIME-05 | 3 (2,3,3) | - | no status
S14 | T-TIME-05 | 3 (2,3,3) | + | plan only
S15 | G-01 | 4 (4,4,4) | + | the ask is clear: four approvals, each named with key figures
S15 | G-01 | 4 (4,4,4) | - | title is a label, but on a closing it states the role
S15 | G-02 | 4 (4,5,4) | + | numbered rows fit a list of decisions
S15 | G-03 | 3 (3,4,3) | + | title first, then numbered rows
S15 | G-03 | 3 (3,4,3) | - | all four rows equal weight; no row stands out (acceptable for parallel asks)
S15 | G-04 | 5 (5,5,4) | + | rows share one left edge and equal gaps; number blocks aligned
S15 | G-05 | 3 (3,3,3) | + | even margins
S15 | G-05 | 3 (3,3,3) | - | band below the rows (about 15% of height) empty
S15 | G-06 | 4  | + | two clear sizes, body large
S15 | G-06 | 4  | + | JA and digits sit together
S15 | G-07 | 4 (4,4,4) | + | short phrases with dates and figures
S15 | G-07 | 4 (4,4,4) | - | 'の承認' repeated four times
S15 | G-08 | 4 (4,4,4) | + | navy for number blocks, pale fill for rows; restrained
S15 | G-09 | 5  | + | white on navy and dark on pale fill, high contrast
S15 | G-10 | 4 (4,4,4) | + | emphasis only on the numbers
S15 | G-11 | 4 (4,4,4) | + | 'four approvals' understood in one look
S15 | G-12 | 5 (5,5,4) | + | clean rows, even padding
S15 | G-13 | 4 (4,4,4) | + | consistent flat navy system matching the deck
S15 | G-14 | N/A  | ? | (no evidence given)
S15 | T-FRAME-01 | 4 (4,4,4) | + | one idea, clear hierarchy
S15 | T-FRAME-02 | 4 (4,4,4) | + | states each ask with figures and date
S15 | T-FRAME-02 | 4 (4,4,4) | - | no deadline or owner for the decision
S15 | T-FRAME-03 | 4 (4,4,4) | + | 4 parallel items in deck order (plan, budget, price, org)
S15 | T-FRAME-04 | 4 (4,4,4) | + | navy number blocks are the one anchor; restrained

## Measured facts
- slide 1: title 48.09 pt; min body 18 pt (floor 14); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料')
- slide 10: title 32 pt; min body 20.3 pt (floor 14); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); empty body 13% (rows 13%, columns 0%; weak >= 40%)
- slide 11: title 32 pt; min footnote 9 pt (floor 8); min chart 14 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 3.0:1 (chart series '投資額（億円）'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 12: title 32 pt; min body 20 pt (floor 14); min footnote 9 pt (floor 8); min chart 14 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 4.9:1 (chart series 'うちエンジニア（名）'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 13: title 32 pt; min body 21.12 pt (floor 14); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 5.9:1 (bullet glyph in 'Quote by')
- slide 14: title 32 pt; min node 16.8 pt (floor 10); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 15: title 32 pt; min node 25.7 pt (floor 10); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料')
- slide 2: title 32 pt; min body 24 pt (floor 14); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 4.9:1 (icon on 'Icon disc'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 3: title 32 pt; min node 24 pt (floor 10); min label 20.39 pt (floor 8); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 4.9:1 (icon on 'Icon disc'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 4: title 32 pt; min body 20.3 pt (floor 14); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 5: title 32 pt; min body 24 pt (floor 14); min footnote 9 pt (floor 8); min chart 14 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 3.0:1 (chart slice 'その他'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 6: title 32 pt; min body 21.6 pt (floor 14); min node 13.77 pt (floor 10); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Timeline 2 dot' '2'); empty body 17% (rows 17%, columns 0%; weak >= 40%)
- slide 7: title 32 pt; min body 20.3 pt (floor 14); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 8: title 32 pt; min node 19.31 pt (floor 10); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 4.9:1 (icon on 'Icon disc'); empty body 30% (rows 30%, columns 0%; weak >= 40%); hollow cards: mean fill 71%
- slide 9: title 32 pt; min node 19.31 pt (floor 10); min footnote 9 pt (floor 8); min text contrast 5.9:1 ('Footer' '北斗クラウド株式会社 取締役会資料'); min non-text contrast 4.9:1 (icon on 'Icon disc'); empty body 43% (rows 43%, columns 0%; weak >= 40%); hollow cards: mean fill 88%
