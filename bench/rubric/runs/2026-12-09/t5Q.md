# Design report: deck Q  (rubric v1, judge claude-opus-5-5, R=3 runs, 2026-12-09)

## Summary
Deck **66** (64-68)  Acceptable  ·  Slides 65 (bottom quartile 59)  ·  Deck KPIs 68
Gates: slide 2 capped at 59 (G-05=2); slide 6 capped at 59 (G-12=2); slide 14 capped at 59 (T-TIME-01=2). Unstable KPIs: none.

## Deck KPIs
| id | name | w | s (runs) | evidence (+/-) |
|---|---|---|---|---|
| D-01 | Narrative and storyline | 5 | 3 (3,3,3) | + most titles are sentences (Transformer changed..., Opportunity comes with risk, Agent can plan and act); - several are topic labels (Main contents, Four ways..., Roadmap in four phases, three main ways); + closing states the ask |
| D-02 | Consistency as one system | 4 | 4 (4,4,4) | + title position, footer text and page number identical on all content slides; + serif headings / sans body everywhere; - chevron cards (7, 14) and icon cards differ in padding |
| D-03 | Variety of form | 3 | 5 (5,5,4) | + form follows content: icon list, nested circles, scaled timeline, before/after, chevron steps, icon cards, cycle, icon flow, table, staircase, phased roadmap; + repeated chevrons only for parallel step content |
| D-04 | Pacing and framing slides | 3 | 3 (3,3,3) | + cover, agenda and actionable closing; - no section dividers in a 15-slide, five-part deck |
| D-05 | Fit to purpose and audience | 3 | 4 (4,4,4) | + large type and short text suited to a presented beginner deck |

## Slides
| # | topic | general | topic | raw | cap | score (range) | band | weakest KPIs (loss) |
|---|---|---|---|---|---|---|---|---|
| 1 | Framing slides (cover, agenda, section, closing, decision) | 72 | 56 | 66 | - | 66 (66-69) | Acceptable | T-FRAME-02 (3.0), G-06 (2.5), T-FRAME-03 (2.0) |
| 2 | Framing slides (cover, agenda, section, closing, decision) | 63 | 64 | 64 | 59 (G-05=2) | 59 (59-59) | Acceptable | G-05 (3.8), G-01 (2.5), T-FRAME-02 (2.0) |
| 3 | System, architecture and concept diagram | 70 | 81 | 74 | - | 74 (67-76) | Acceptable / Good (borderline) | G-12 (2.5), G-13 (1.5), G-07 (1.5) |
| 4 | Timeline and roadmap | 75 | 75 | 75 | - | 75 (73-82) | Good | G-04 (2.0), T-TIME-03 (1.5), T-TIME-02 (1.2) |
| 5 | Comparison and options | 65 | 61 | 64 | - | 64 (62-66) | Acceptable | T-CMP-02 (3.1), G-05 (2.5), G-03 (2.5) |
| 6 | Comparison and options | 64 | 69 | 66 | 59 (G-12=2) | 59 (59-66) | Acceptable | G-12 (3.8), T-CMP-04 (3.0), G-06 (2.5) |
| 7 | Process, flow and steps | 70 | 71 | 70 | - | 70 (65-71) | Acceptable / Good (borderline) | G-03 (2.5), T-PROC-05 (1.5), G-10 (1.5) |
| 8 | Text argument / message slide | 69 | 66 | 67 | - | 67 (63-67) | Acceptable | G-05 (2.5), G-03 (2.5), T-TEXT-04 (2.0) |
| 9 | Process, flow and steps | 77 | 78 | 77 | - | 77 (75-81) | Good | T-PROC-05 (1.5), G-12 (1.2), G-09 (1.2) |
| 10 | Process, flow and steps | 74 | 71 | 73 | - | 73 (71-79) | Good | T-PROC-05 (1.5), G-08 (1.5), T-PROC-01 (1.2) |
| 11 | Data table | 67 | 60 | 64 | - | 64 (62-70) | Acceptable / Good (borderline) | T-TABLE-02 (2.5), G-03 (2.5), G-01 (2.5) |
| 12 | Comparison and options | 68 | 64 | 67 | - | 67 (59-68) | Acceptable | T-CMP-01 (2.5), G-09 (2.5), G-05 (2.5) |
| 13 | Comparison and options | 64 | 69 | 66 | - | 66 (67-68) | Acceptable | T-CMP-02 (2.5), G-09 (2.5), G-05 (2.5) |
| 14 | Timeline and roadmap | 62 | 39 | 53 | 59 (T-TIME-01=2) | 53 (51-59) | Acceptable | T-TIME-01 (3.8), G-05 (3.8), T-TIME-02 (3.1) |
| 15 | Framing slides (cover, agenda, section, closing, decision) | 72 | 69 | 71 | - | 71 (69-71) | Acceptable / Good (borderline) | G-06 (2.5), T-FRAME-03 (2.0), G-04 (2.0) |

## Top fixes (gates and soft gates first, then by weighted loss)
1. Slide 2, G-05 White space and density (level 2, loss 3.8): the list occupies the left half; the right ~55% of the body is empty
2. Slide 6, G-12 Fidelity and polish (level 2, loss 3.8): right card's last bullet nearly touches the card border
3. Slide 14, G-05 White space and density (level 2, loss 3.8): cards are hollow: bullets fill under half of each card, empty bands above and below
4. Slide 14, T-TIME-01 Time axis is correct and legible (level 2, loss 3.8): no dates or periods; only phase numbers
5. Slide 14, T-TIME-02 Items placed at the right time (level 2.5, loss 3.1): start/end not shown

## Evidence lines
slide | KPI | s (runs) | sign | what is seen
S1 | G-01 | 4 (4,4,4) | + | cover states topic and audience
S1 | G-02 | 4 (4,4,4) | + | title slide with subtitle and a network motif fits
S1 | G-03 | 4 (4,4,4) | + | title dominant
S1 | G-03 | 4 (4,4,4) | - | orange node in the graphic competes
S1 | G-04 | 3 (4,3,3) | + | title and subtitle share a left edge
S1 | G-04 | 3 (4,3,3) | - | text block sits high-left while graphic spans the right; lower-left is empty
S1 | G-05 | 4 (4,3,4) | + | text left, network right; balanced
S1 | G-06 | 3  | + | large title/subtitle ratio
S1 | G-06 | 3  | - | title breaks after 'đến', splitting 'đến ứng dụng'
S1 | G-07 | 5 (5,5,5) | + | minimum words
S1 | G-08 | 4 (4,4,4) | + | dark teal, teal and one orange accent
S1 | G-09 | 4  | + | white on dark teal; pale subtitle readable
S1 | G-10 | 4 (3,4,4) | + | one orange node is the only accent
S1 | G-11 | 4 (4,4,5) | + | topic in one look
S1 | G-12 | 4 (4,4,4) | + | no defects
S1 | G-12 | 4 (4,4,4) | - | subtitle nearly touches title descenders
S1 | G-13 | 4 (4,4,4) | + | network nodes suit an AI topic; matches closing
S1 | G-14 | N/A  | ? | (no evidence given)
S1 | T-FRAME-01 | 4 (4,4,4) | + | title then subtitle; whitespace
S1 | T-FRAME-01 | 4 (4,4,4) | - | graphic competes a little
S1 | T-FRAME-02 | 2 (3,2,2) | - | no presenter, organisation or date on the cover
S1 | T-FRAME-03 | 3 (3,3,3) | + | not an agenda; subtitle scopes the deck
S1 | T-FRAME-03 | 3 (3,3,3) | - | no structure here
S1 | T-FRAME-04 | 4 (4,4,4) | + | one anchor (network graphic) that hints at AI; matches closing motif
S2 | G-01 | 3 (3,3,3) | + | agenda true to the deck
S2 | G-01 | 3 (3,3,3) | - | title is a label ('Main contents')
S2 | G-02 | 3 (3,3,4) | + | icon list fits an agenda
S2 | G-02 | 3 (3,3,4) | - | no numbers, so order is implied only by position
S2 | G-03 | 4 (4,3,4) | + | icons and part names lead; scope recedes
S2 | G-04 | 4 (4,4,4) | + | icons and text on two shared left edges; even rows
S2 | G-05 | 2 (2,2,2) | - | the list occupies the left half; the right ~55% of the body is empty
S2 | G-06 | 4  | + | clear sizes per role
S2 | G-07 | 4 (4,4,4) | + | names plus short scopes
S2 | G-07 | 4 (4,4,4) | - | trailing colons on every heading
S2 | G-08 | 3 (4,3,3) | + | single teal for all icons
S2 | G-08 | 3 (4,3,3) | - | colour is decorative, encodes nothing
S2 | G-09 | 4  | + | white icons on teal; dark text on white
S2 | G-10 | 3 (4,3,3) | - | five icon circles are decoration that encodes nothing
S2 | G-10 | 3 (4,3,3) | + | bold only on section names
S2 | G-11 | 4 (4,4,4) | + | five parts readable at a glance
S2 | G-12 | 4 (4,4,3) | + | no defects
S2 | G-12 | 4 (4,4,3) | - | last row close to the footer
S2 | G-13 | 4 (4,4,4) | + | icon-circle style consistent
S2 | G-14 | N/A  | ? | (no evidence given)
S2 | T-FRAME-01 | 4 (4,4,4) | + | one idea, clear hierarchy
S2 | T-FRAME-02 | 3 (3,3,3) | + | sections match the later slides
S2 | T-FRAME-02 | 3 (3,3,3) | - | not numbered
S2 | T-FRAME-03 | 4 (4,4,4) | + | five parallel items in deck order
S2 | T-FRAME-03 | 4 (4,4,4) | - | topics, not messages
S2 | T-FRAME-04 | 3 (4,3,3) | + | plain and legible
S2 | T-FRAME-04 | 3 (4,3,3) | - | icons add little
S3 | G-01 | 4 (5,4,4) | + | title states the relation (three nested layers) and the circles prove it
S3 | G-02 | 4 (4,4,4) | + | nested circles plus a definition list show containment and meaning
S3 | G-03 | 4 (4,4,4) | + | circles are the focal element; list second
S3 | G-04 | 4 (4,3,4) | + | list items equally spaced; diagram balanced against list
S3 | G-05 | 4 (4,4,4) | + | list and diagram fill the body
S3 | G-06 | 4  | + | clear scale; clean breaks
S3 | G-07 | 3 (3,3,3) | + | one line per layer
S3 | G-07 | 3 (3,3,3) | - | layer names repeated both in the list and inside the circles
S3 | G-08 | 4 (4,4,4) | + | three teal shades from light (outer) to dark (inner) encode depth
S3 | G-09 | 4  | + | dark text on pale circles and white page
S3 | G-10 | 4 (3,4,4) | + | emphasis only through the darker inner circle
S3 | G-11 | 4 (5,4,4) | + | the nesting reads in one look
S3 | G-12 | 3 (3,3,3) | + | no overflow
S3 | G-12 | 3 (3,3,3) | - | outer circle reaches the footer line; outer label close to the circle edge
S3 | G-13 | 3 (3,3,4) | + | palette consistent
S3 | G-13 | 3 (3,3,4) | - | mixed icon metaphors (bar chart for machine learning) look generic
S3 | G-14 | N/A  | ? | (no evidence given)
S3 | T-SYS-01 | 5 (5,5,4) | + | containment form proves the title
S3 | T-SYS-02 | 4 (4,4,3) | + | darkest inner circle (deep learning) is focal
S3 | T-SYS-03 | 4 (4,4,3) | + | labels inside circles readable and padded
S3 | T-SYS-04 | 4 (4,4,4) | + | no connectors needed; labels sit in their regions
S3 | T-SYS-05 | 4 (4,4,4) | + | exactly the three layers the title names
S4 | G-01 | 4 (5,4,4) | + | title states seven decades and five turning points; band gives the takeaway
S4 | G-02 | 5 (5,4,5) | + | time-scaled axis with events alternating above and below
S4 | G-03 | 4 (4,4,4) | + | orange 2022 is the focal point; years then events
S4 | G-04 | 3 (4,3,3) | + | markers on one axis
S4 | G-04 | 3 (4,3,3) | - | labels alternate above and below, left edges vary
S4 | G-05 | 4 (4,3,4) | + | timeline fills the body; band closes it
S4 | G-06 | 4  | + | clear scale; clean breaks
S4 | G-07 | 4 (4,4,4) | + | one short phrase per event
S4 | G-08 | 4 (5,4,4) | + | dark teal base, orange only on the latest milestone
S4 | G-09 | 4  | + | dark text on white; orange year readable at large size
S4 | G-10 | 4 (5,4,4) | + | one accent (2022) plus the band
S4 | G-11 | 4 (4,4,4) | + | span and turning points readable quickly
S4 | G-12 | 4 (4,4,4) | + | no overlaps; ticks clear of text
S4 | G-12 | 4 (4,4,4) | - | 2012 tick runs close to its label
S4 | G-13 | 4 (4,4,4) | + | consistent palette and type
S4 | G-14 | N/A  | ? | (no evidence given)
S4 | T-TIME-01 | 5 (5,5,5) | + | positions proportional to years with axis breaks marked where compressed
S4 | T-TIME-02 | 4 (5,4,4) | + | each milestone sits on its year
S4 | T-TIME-03 | 3 (3,3,3) | + | single lane, appropriate for a history
S4 | T-TIME-03 | 3 (3,3,3) | - | no grouping into eras
S4 | T-TIME-04 | 4 (4,4,4) | + | numbered markers; the latest highlighted; five items
S4 | T-TIME-05 | 3 (3,3,3) | + | highlight marks the present-day milestone
S4 | T-TIME-05 | 3 (3,3,3) | - | no explicit 'today' cue
S5 | G-01 | 3 (3,3,3) | + | three rows match 'three ways'
S5 | G-01 | 3 (3,3,3) | - | title is a topic count
S5 | G-02 | 4 (4,3,4) | + | three parallel rows with icon, name, definition and example fit a taxonomy
S5 | G-03 | 3 (3,3,3) | + | icons and names lead
S5 | G-03 | 3 (3,3,3) | - | all rows equal, no focal item (fine for parallel content)
S5 | G-04 | 4 (3,4,4) | + | icons, headings and text share edges; equal row gaps
S5 | G-05 | 3 (3,3,3) | + | rows fill the body
S5 | G-05 | 3 (3,3,3) | - | right third of each row empty
S5 | G-06 | 4  | + | clear scale; clean breaks
S5 | G-07 | 4 (4,4,4) | + | one line per type with an example
S5 | G-07 | 4 (4,4,4) | - | trailing colons on headings add nothing
S5 | G-08 | 3 (4,3,3) | + | one teal
S5 | G-08 | 3 (4,3,3) | - | colour decorative only
S5 | G-09 | 4  | + | dark text on pale rows; white icons on teal
S5 | G-10 | 3 (4,3,3) | - | three icon circles add decoration
S5 | G-10 | 3 (4,3,3) | + | no stray bold
S5 | G-11 | 4 (4,4,4) | + | three types readable at a glance
S5 | G-12 | 4 (4,4,4) | + | no defects
S5 | G-13 | 4 (4,4,4) | + | icon-row style consistent with the agenda
S5 | G-14 | N/A  | ? | (no evidence given)
S5 | T-CMP-01 | 4 (4,4) | + | each type has definition then example in the same order
S5 | T-CMP-02 | 2.5 (3,2) | + | descriptive slide, no verdict expected (reason)
S5 | T-CMP-03 | 4 (4,4) | + | three equal rows
S5 | T-CMP-04 | 3 (3,3) | + | named examples
S5 | T-CMP-04 | 3 (3,3) | - | no quantified difference
S5 | T-CMP-05 | 4 (4,4) | + | three items, short text
S5 | T-TEXT-01 | 3  | + | rows support the title
S5 | T-TEXT-01 | 3  | - | title names the topic only
S5 | T-TEXT-02 | 4  | + | three items, one line each
S5 | T-TEXT-03 | 4  | + | parallel: name, definition, example
S5 | T-TEXT-04 | 3  | + | concrete examples named
S5 | T-TEXT-04 | 3  | - | examples run inline, not set apart
S5 | T-TEXT-05 | 4  | + | parallel rows suit three definitions
S6 | G-01 | 4 (4,4,4) | + | title states the shift; before/after panels and band support it
S6 | G-02 | 4 (4,4,4) | + | before/after pair with a 'vs' marker fits a shift
S6 | G-03 | 4 (4,4,4) | + | the new side is outlined and reads as focal; title, headings, bullets form levels
S6 | G-04 | 3 (3,3,3) | + | two equal panels
S6 | G-04 | 3 (3,3,3) | - | headings sit almost on the panel's left edge while bullets are indented; bullet rows do not align across panels (wrap on the right)
S6 | G-05 | 3 (3,3,2) | + | content fills the panels' upper two thirds
S6 | G-05 | 3 (3,3,2) | - | empty band between panels and the bottom band
S6 | G-06 | 3  | + | sizes consistent per role
S6 | G-06 | 3  | - | 'Nhìn toàn câu cùng / lúc (attention)' breaks mid-phrase
S6 | G-07 | 4 (4,4,4) | + | short parallel phrases
S6 | G-08 | 4 (4,4,4) | + | same pale fill on both, the new side marked by a dark outline; restrained
S6 | G-09 | 4  | + | dark text on pale fill; white on dark band
S6 | G-10 | 4 (4,4,4) | + | one emphasis: the outline on the Transformer panel
S6 | G-11 | 4 (4,4,4) | + | before vs after reads in a few seconds
S6 | G-12 | 2 (3,2,2) | - | right card's last bullet nearly touches the card border
S6 | G-12 | 2 (3,2,2) | - | awkward wrap in first bullet of the right card
S6 | G-13 | 4 (4,3,4) | + | rounded panels and serif headings match the deck
S6 | G-14 | N/A  | ? | (no evidence given)
S6 | T-CMP-01 | 4 (4,4,4) | + | three matching criteria in the same order
S6 | T-CMP-01 | 4 (4,4,4) | - | rows misalign because of one wrap
S6 | T-CMP-02 | 4 (4,4,4) | + | chosen side outlined; band states the verdict
S6 | T-CMP-03 | 4 (4,3,4) | + | equal widths and identical layout; one deliberate emphasis
S6 | T-CMP-04 | 2 (2,3,2) | - | differences are adjectives only; no numbers or marks
S6 | T-CMP-05 | 5 (4,5,5) | + | two items shown as a before/after pair
S7 | G-01 | 4 (4,4,4) | + | title states the claim; four steps and loop band support it
S7 | G-01 | 4 (4,4,4) | - | the loop itself is text only
S7 | G-02 | 4 (4,4,4) | + | chevrons give direction, cards give content; numbered sequence is visible
S7 | G-03 | 3 (3,3,3) | + | title first, chevron row leads the eye
S7 | G-03 | 3 (3,3,3) | - | four heavy chevrons and the dark band compete; chevrons carry only a digit
S7 | G-04 | 4 (4,4,4) | + | chevrons and cards share columns and gutters; band aligned
S7 | G-05 | 4 (4,4,4) | + | cards filled by icon, name and description; balanced
S7 | G-06 | 4  | + | clear scale (title, step name, body)
S7 | G-06 | 4  | - | '(mảnh từ).' breaks onto its own line
S7 | G-07 | 3 (4,3,3) | - | step number appears in the chevron and again as 'Bước N'
S7 | G-07 | 3 (4,3,3) | + | descriptions short
S7 | G-08 | 4 (4,4,4) | + | one dark teal plus teal icon circles; coherent
S7 | G-09 | 4  | + | dark text on pale cards; white digits on dark chevrons
S7 | G-10 | 3 (3,3,3) | + | icons tie to step meaning
S7 | G-10 | 3 (3,3,3) | - | large dark chevrons spend heavy ink on numbers only
S7 | G-11 | 4 (4,4,4) | + | four steps read at a glance
S7 | G-12 | 4 (4,3,4) | + | no overflow or overlap
S7 | G-13 | 4 (4,3,4) | + | rounded cards, round icons and serif step names form one system
S7 | G-14 | N/A  | ? | (no evidence given)
S7 | T-PROC-01 | 4 (4,4,4) | + | numbered chevrons give one clear direction
S7 | T-PROC-01 | 4 (4,4,4) | - | loop back not drawn
S7 | T-PROC-02 | 4 (4,4,4) | + | parallel names and one-sentence details; equal boxes
S7 | T-PROC-03 | 4 (4,4,4) | + | four steps
S7 | T-PROC-04 | 4 (4,3,4) | + | chevrons imply flow without stray arrows; no crossings
S7 | T-PROC-05 | 3 (3,3,3) | + | output named in the band
S7 | T-PROC-05 | 3 (3,3,3) | - | no owner/time, not needed
S8 | G-01 | 4 (4,4,3) | + | title states the claim; four modality cards support it
S8 | G-02 | 3 (3,3,3) | + | 2x2 cards fit four parallel items
S8 | G-02 | 3 (3,3,3) | - | 'one model' is not shown as a link between them
S8 | G-03 | 3 (3,3,3) | + | title then icons and headings
S8 | G-03 | 3 (3,3,3) | - | four equal cards, no focal element
S8 | G-04 | 4 (4,4,4) | + | 2x2 grid with equal gutters on the title margin
S8 | G-05 | 3 (4,3,3) | + | margins even
S8 | G-05 | 3 (4,3,3) | - | top cards half empty below one-line text
S8 | G-06 | 4  | + | clear scale; clean breaks
S8 | G-07 | 4 (4,4,4) | + | short descriptions
S8 | G-08 | 4 (4,3,4) | + | one teal icon colour for equal items
S8 | G-09 | 4  | + | white icons on teal; dark text on pale cards
S8 | G-10 | 4 (4,3,4) | + | icons name each modality; no extra decoration
S8 | G-11 | 4 (4,4,4) | + | four modalities named at a glance
S8 | G-12 | 4 (3,4,4) | + | no defects
S8 | G-13 | 4 (4,3,4) | + | icon-circle card style consistent across the deck
S8 | G-14 | N/A  | ? | (no evidence given)
S8 | T-TEXT-01 | 4 (4,4,3) | + | title is the claim, all cards support it
S8 | T-TEXT-02 | 4 (4,4,4) | + | four items, one or two lines each
S8 | T-TEXT-03 | 4 (4,4,4) | + | parallel headings and descriptions
S8 | T-TEXT-04 | 3 (3,3,3) | + | named capabilities
S8 | T-TEXT-04 | 3 (3,3,3) | - | no examples or numbers
S8 | T-TEXT-05 | 3 (3,4,3) | + | cards suit a list
S8 | T-TEXT-05 | 3 (3,4,3) | - | a hub diagram would show 'one model' better
S9 | G-01 | 4 (4,4,4) | + | title states the claim; the four-step cycle shows it
S9 | G-02 | 5 (5,5,4) | + | circular arrows around a centre label: the cycle is the form
S9 | G-03 | 4 (4,4,4) | + | centre label and four icon nodes lead; details recede
S9 | G-04 | 4 (4,4,4) | + | nodes on a symmetric square; labels mirror left and right
S9 | G-05 | 4 (4,4,4) | + | cycle centred and fills the body
S9 | G-06 | 4  | + | clear scale; clean breaks
S9 | G-07 | 4 (5,4,4) | + | short verb phrases
S9 | G-08 | 4 (4,4,3) | + | one dark teal for nodes, grey arrows
S9 | G-09 | 4  | + | white icons on dark circles; dark text on white
S9 | G-09 | 4  | - | grey arrows lighter but visible
S9 | G-10 | 4 (4,4,4) | + | icons carry meaning; nothing extra
S9 | G-11 | 4 (5,4,4) | + | loop obvious at thumbnail size
S9 | G-12 | 4 (4,4,4) | + | arrows connect node edges cleanly
S9 | G-13 | 4 (4,4,4) | + | consistent icon-circle system
S9 | G-14 | N/A  | ? | (no evidence given)
S9 | T-PROC-01 | 5 (5,5,5) | + | numbered steps with clockwise curved arrows; loop explicit
S9 | T-PROC-02 | 4 (5,4,4) | + | parallel names and one-line detail
S9 | T-PROC-03 | 4 (4,4,4) | + | four steps
S9 | T-PROC-04 | 4 (4,4,4) | + | curved arrows attach to nodes without crossings
S9 | T-PROC-05 | 3 (3,3,3) | + | output per step named
S9 | T-PROC-05 | 3 (3,3,3) | - | no owner/time, not needed
S10 | G-01 | 4 (4,4,4) | + | title states what RAG does; flow, store and band support it
S10 | G-02 | 4 (5,4,4) | + | left-to-right flow with the document store branching in
S10 | G-03 | 4 (4,4,3) | + | node row is the focal line; labels then detail recede
S10 | G-04 | 4 (4,4,4) | + | four nodes equally spaced, labels centred under nodes; store centred above search
S10 | G-05 | 4 (4,4,4) | + | diagram fills the body; band closes it
S10 | G-06 | 4  | + | clear scale; clean breaks
S10 | G-07 | 4 (4,4,4) | + | short descriptions
S10 | G-08 | 3 (4,3,3) | + | restrained
S10 | G-08 | 3 (4,3,3) | - | all nodes same dark teal, no focal node
S10 | G-09 | 4  | + | white icons on dark circles; dark text on white
S10 | G-10 | 4 (4,4,4) | + | no decoration; icons carry meaning
S10 | G-11 | 4 (5,4,4) | + | flow clear at a glance
S10 | G-12 | 4 (4,4,4) | + | arrows attach to node edges; no overlap
S10 | G-13 | 4 (4,4,4) | + | icon-circle style matches slides 2, 5, 8, 9
S10 | G-14 | N/A  | ? | (no evidence given)
S10 | T-PROC-01 | 4 (4,4,4) | + | left-to-right arrows, clear start and end
S10 | T-PROC-01 | 4 (4,4,4) | - | steps not numbered
S10 | T-PROC-02 | 4 (5,4,4) | + | parallel names and details
S10 | T-PROC-03 | 4 (4,4,4) | + | four steps
S10 | T-PROC-04 | 4 (4,4,4) | + | straight arrows between node edges
S10 | T-PROC-04 | 4 (4,4,4) | - | store link has no arrowhead, direction implied
S10 | T-PROC-05 | 3 (4,3,3) | + | single flow; the store is labelled (reason)
S11 | G-01 | 3 (4,3,3) | + | band states the takeaway
S11 | G-01 | 3 (4,3,3) | - | title is a weak claim
S11 | G-02 | 3 (4,3,3) | + | table suits industry x use x value
S11 | G-02 | 3 (4,3,3) | - | no figure or emphasis shows which matters most
S11 | G-03 | 3 (3,3,3) | + | title first, dark header row second
S11 | G-03 | 3 (3,3,3) | - | row labels are regular weight, nothing in the body stands out
S11 | G-04 | 4 (4,4,4) | + | table, band and footer share the title's left and right edges
S11 | G-04 | 4 (4,4,4) | + | even row heights
S11 | G-05 | 4 (4,4,4) | + | table fills the body, band closes it; even margins
S11 | G-06 | 4  | + | serif title, sans body: a clear 3-size scale
S11 | G-06 | 4  | + | clean Vietnamese breaks
S11 | G-07 | 4 (4,4,4) | + | short phrases in cells, no repetition
S11 | G-08 | 4 (4,4,4) | + | dark teal header and band, faint zebra; colour marks structure only
S11 | G-09 | 4  | + | dark text on white/pale rows, white on dark teal
S11 | G-10 | 4 (4,4,4) | + | no decoration; emphasis only on header and band
S11 | G-11 | 3 (4,3,3) | + | topic clear
S11 | G-11 | 3 (4,3,3) | - | point needs reading the band
S11 | G-12 | 4 (4,4,4) | + | no overflow; even cell padding
S11 | G-13 | 4 (4,4,4) | + | serif headline with sans body and dark teal palette form a consistent editorial system
S11 | G-14 | N/A  | ? | (no evidence given)
S11 | T-TABLE-01 | 4 (4,4,4) | + | 5 rows x 3 columns, short cells, comfortable size
S11 | T-TABLE-02 | 3 (4,3,3) | + | text left aligned consistently; no numbers (reason)
S11 | T-TABLE-03 | 3 (3,3,3) | + | distinct dark header, faint zebra
S11 | T-TABLE-03 | 3 (3,3,3) | - | full thin vertical and horizontal grid lines
S11 | T-TABLE-04 | 3 (3,3,3) | + | header distinct
S11 | T-TABLE-04 | 3 (3,3,3) | - | first-column labels not separated by weight; no key row marked
S11 | T-TABLE-05 | 4 (4,3,4) | + | every column headed; text values need no units
S12 | G-01 | 4 (4,4,4) | + | title is a claim; both lists and the band support it
S12 | G-02 | 4 (3,4,4) | + | two-column benefits vs risks
S12 | G-03 | 3 (3,4,3) | + | title first
S12 | G-03 | 3 (3,4,3) | - | two coloured headers of equal weight and the band; no single focal point
S12 | G-04 | 4 (4,4,4) | + | two equal panels on the title margin; +/- markers aligned
S12 | G-05 | 3 (3,3,2) | + | panels fit the content
S12 | G-05 | 3 (3,3,2) | - | empty bands above and below the panels make the block float
S12 | G-06 | 4  | + | clear sizes per role; clean breaks
S12 | G-07 | 4 (4,4,4) | + | short phrases
S12 | G-08 | 4 (5,4,4) | + | teal for benefits, orange for risks, with + and - signs
S12 | G-09 | 3  | + | body text dark on pale fill
S12 | G-09 | 3  | - | dark heading text on mid teal and orange headers is lower contrast
S12 | G-10 | 4 (4,4,4) | + | emphasis tied to the two categories only
S12 | G-11 | 4 (4,4,4) | + | benefits vs risks grasped in a glance
S12 | G-12 | 4 (4,4,4) | + | no defects
S12 | G-13 | 4 (4,4,4) | + | rounded panels and markers consistent with the deck
S12 | G-14 | N/A  | ? | (no evidence given)
S12 | T-CMP-01 | 3 (3,3,3) | + | three points each
S12 | T-CMP-01 | 3 (3,3,3) | - | benefit and risk rows are not on shared criteria
S12 | T-CMP-02 | 4 (4,4,4) | + | band states the verdict: use AI with human confirmation
S12 | T-CMP-03 | 4 (4,4,4) | + | equal panels and layout
S12 | T-CMP-04 | 3 (3,3,3) | + | +/- marks make each item's polarity explicit
S12 | T-CMP-04 | 3 (3,3,3) | - | no quantities
S12 | T-CMP-05 | 4 (4,5,4) | + | two items, three short points
S13 | G-01 | 3 (4,3,3) | + | subtitle gives the advice
S13 | G-01 | 3 (4,3,3) | - | title only names the count
S13 | G-02 | 4 (5,4,4) | + | rising staircase encodes complexity
S13 | G-03 | 3 (3,4,3) | + | staircase reads left to right
S13 | G-03 | 3 (3,4,3) | - | the darkest, tallest block (train from scratch) wins the eye, while the advice is to start with the lightest
S13 | G-04 | 4 (4,4,4) | + | equal-width blocks with equal gutters on a shared baseline
S13 | G-05 | 3 (3,3,4) | + | blocks fill the body
S13 | G-05 | 3 (3,3,4) | - | blocks reach the footer with almost no bottom margin; large empty areas inside the taller blocks
S13 | G-06 | 4  | + | clear sizes per role; clean breaks
S13 | G-07 | 3 (3,4,3) | + | short text
S13 | G-07 | 3 (3,4,3) | - | 'Độ phức tạp:' repeated in every block while height already shows it
S13 | G-08 | 4 (4,4,4) | + | shade encodes complexity and the text states it
S13 | G-09 | 3  | + | white on the two dark blocks, dark on the lightest
S13 | G-09 | 3  | - | dark text on the mid grey RAG block is close to the limit
S13 | G-10 | 4 (4,4,3) | + | no decoration; shade is the only emphasis and it has meaning
S13 | G-11 | 4 (4,4,4) | + | the staircase lands at a glance
S13 | G-12 | 4 (3,4,4) | + | clean
S13 | G-13 | 4 (4,4,4) | + | rounded blocks and palette consistent with the deck
S13 | G-14 | N/A  | ? | (no evidence given)
S13 | T-CMP-01 | 4 (4,4,4) | + | each option gives complexity and use case in the same order
S13 | T-CMP-02 | 3 (3,3,3) | + | subtitle states the advice
S13 | T-CMP-02 | 3 (3,3,3) | - | no option marked recommended; strongest emphasis falls on the hardest option
S13 | T-CMP-03 | 4 (4,4,4) | + | equal widths; height difference carries meaning
S13 | T-CMP-04 | 4 (4,3,4) | + | complexity encoded by height and shade plus text
S13 | T-CMP-05 | 4 (4,4,4) | + | four items, short text
S14 | G-01 | 3 (3,3,3) | + | phases support the title
S14 | G-01 | 3 (3,3,3) | - | title is a topic, not a takeaway
S14 | G-02 | 3 (3,3,4) | + | chevrons show order and phases
S14 | G-02 | 3 (3,3,4) | - | no time scale
S14 | G-03 | 3 (3,3,3) | + | chevron row leads
S14 | G-03 | 3 (3,3,3) | - | four equal dark chevrons, no focal phase
S14 | G-04 | 4 (4,4,4) | + | chevrons and cards share columns and gutters; bullets aligned across cards
S14 | G-05 | 2 (3,2,2) | - | cards are hollow: bullets fill under half of each card, empty bands above and below
S14 | G-06 | 4  | + | clear scale; clean breaks with hanging indent
S14 | G-07 | 4 (4,4,4) | + | two short bullets per phase
S14 | G-08 | 3 (4,3,3) | + | restrained
S14 | G-08 | 3 (4,3,3) | - | no meaning
S14 | G-09 | 4  | + | white on dark chevrons; dark on pale cards
S14 | G-10 | 4 (4,3,4) | + | no decoration beyond chevrons, which carry order
S14 | G-11 | 4 (4,4,4) | + | four phases read at a glance
S14 | G-12 | 4 (4,4,4) | + | no defects
S14 | G-13 | 4 (4,4,4) | + | same chevron/card system as slide 7
S14 | G-14 | N/A  | ? | (no evidence given)
S14 | T-PROC-01 | 4  | + | numbered chevrons left to right
S14 | T-PROC-02 | 4  | + | parallel two bullets each
S14 | T-PROC-03 | 4  | + | four phases
S14 | T-PROC-04 | 4  | + | chevrons carry direction; no loose connectors
S14 | T-PROC-05 | 2  | - | no timing or owners on a roadmap
S14 | T-TIME-01 | 2 (2,2) | - | no dates or periods; only phase numbers
S14 | T-TIME-02 | 2.5 (3,2) | + | phases in order
S14 | T-TIME-02 | 2.5 (3,2) | - | start/end not shown
S14 | T-TIME-03 | 3 (3,3) | + | phases labelled with deliverables
S14 | T-TIME-03 | 3 (3,3) | - | no owners
S14 | T-TIME-04 | 3 (3,3) | + | phase names clear
S14 | T-TIME-04 | 3 (3,3) | - | no milestone or gate marked
S14 | T-TIME-05 | 2.5 (2,3) | - | no status or decision point; everything looks planned
S15 | G-01 | 4 (5,4,4) | + | claim title plus an action subtitle
S15 | G-02 | 4 (4,4,4) | + | closing statement on a dark framing slide fits
S15 | G-03 | 4 (4,4,4) | + | title dominant
S15 | G-03 | 4 (4,4,4) | - | bright orange dot in the dot grid pulls the eye away from the text
S15 | G-04 | 3 (4,3,3) | + | left edge shared
S15 | G-04 | 3 (4,3,3) | - | text block sits high
S15 | G-05 | 4 (4,3,4) | + | sparse on purpose; text left, pattern right balances the frame
S15 | G-06 | 3  | + | two sizes with a large ratio
S15 | G-06 | 3  | - | title breaks after 'từ', leaving 'cách dùng' split from its phrase
S15 | G-07 | 5 (5,5,5) | + | two lines carry the message and the ask
S15 | G-08 | 4 (4,4,4) | + | dark teal field with one orange accent, same as the cover
S15 | G-09 | 4  | + | white on dark teal; pale subtitle still clear
S15 | G-10 | 4 (3,4,4) | + | one accent
S15 | G-11 | 4 (4,4,5) | + | point lands quickly; readable as a thumbnail
S15 | G-12 | 4 (4,4,4) | + | no defects
S15 | G-12 | 4 (4,4,4) | - | subtitle nearly touches the title descenders
S15 | G-13 | 4 (4,4,4) | + | matches the cover's dark field, serif type and orange-node motif
S15 | G-14 | N/A  | ? | (no evidence given)
S15 | T-FRAME-01 | 4 (4,4,4) | + | one idea, title then subtitle
S15 | T-FRAME-01 | 4 (4,4,4) | - | decoration competes slightly
S15 | T-FRAME-02 | 4 (4,4,3) | + | states a specific action and time box
S15 | T-FRAME-02 | 4 (4,4,3) | - | no owner or date
S15 | T-FRAME-03 | 3 (3,3,3) | + | closing line summarises the stance
S15 | T-FRAME-03 | 3 (3,3,3) | - | no recap of the deck's points
S15 | T-FRAME-04 | 4 (3,4,4) | + | one motif matching the cover

## Measured facts
- slide 1: title 48.6 pt; min body 24 pt (floor 14); min text contrast 8.1:1 ('Subtitle' 'Tổng quan cho ngườ')
- slide 10: title 36 pt; min body 18 pt (floor 14); min node 21.6 pt (floor 10); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); min non-text contrast 5.3:1 (arrow 'Flow 2 line'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 11: title 36 pt; min body 18 pt (floor 14); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 12: title 36 pt; min body 18 pt (floor 14); min node 21.6 pt (floor 10); min label 26.4 pt (floor 8); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); min non-text contrast 4.8:1 (bullet glyph in 'Proscons 1 item 1 glyph'); empty body 30% (rows 30%, columns 0%; weak >= 40%)
- slide 13: title 36 pt; min body 20 pt (floor 14); min node 21.6 pt (floor 10); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 14: title 36 pt; min body 18 pt (floor 14); min node 18 pt (floor 10); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 15: title 44 pt; min body 21.6 pt (floor 14); min text contrast 8.1:1 ('Subtitle' 'Chọn một bài toán,')
- slide 2: title 36 pt; min body 24 pt (floor 14); min label 20.39 pt (floor 8); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); min non-text contrast 3.3:1 (icon on 'Icon disc')
- slide 3: title 36 pt; min body 19.44 pt (floor 14); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); min non-text contrast 12.2:1 (swatch 'icon brain'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 4: title 36 pt; min body 18 pt (floor 14); min node 13.77 pt (floor 10); min label 21.6 pt (floor 8); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Timeline 5 dot' '5'); empty body 13% (rows 13%, columns 0%; weak >= 40%)
- slide 5: title 36 pt; min body 24 pt (floor 14); min label 20.39 pt (floor 8); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); min non-text contrast 3.3:1 (icon on 'Icon disc'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 6: title 36 pt; min body 27.2 pt (floor 14); min node 18 pt (floor 10); min label 16.64 pt (floor 8); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); empty body 16% (rows 16%, columns 0%; weak >= 40%)
- slide 7: title 36 pt; min body 18 pt (floor 14); min node 16.8 pt (floor 10); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); min non-text contrast 3.3:1 (icon on 'Icon disc'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 8: title 34.19 pt; min body 24 pt (floor 14); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); min non-text contrast 3.3:1 (icon on 'Icon disc'); empty body 24% (rows 24%, columns 0%; weak >= 40%); hollow cards: mean fill 77%
- slide 9: title 36 pt; min node 27 pt (floor 10); min label 21.6 pt (floor 8); min footnote 12 pt (floor 8); min text contrast 5.3:1 ('Footer' 'AI: từ nền tảng đế'); min non-text contrast 12.2:1 (swatch 'icon eye'); empty body 10% (rows 10%, columns 0%; weak >= 40%)
