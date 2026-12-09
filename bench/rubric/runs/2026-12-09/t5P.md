# Design report: deck P  (rubric v1, judge claude-opus-5-5, R=3 runs, 2026-12-09)

## Summary
Deck **63** (62-64)  Acceptable  ·  Slides 62 (bottom quartile 56)  ·  Deck KPIs 64
Gates: slide 4 capped at 59 (T-TIME-01=2); slide 5 capped at 59 (G-05=2); slide 6 capped at 59 (G-09=2); slide 7 capped at 59 (G-05=2); slide 10 capped at 59 (G-05=2); slide 12 capped at 59 (G-05=2); slide 14 capped at 59 (G-09=2). Unstable KPIs: G-08 (slide 3), G-05 (slide 9).

## Deck KPIs
| id | name | w | s (runs) | evidence (+/-) |
|---|---|---|---|---|
| D-01 | Narrative and storyline | 5 | 3 (3,3,3) | + most titles are sentences (Transformer changed..., Opportunity comes with risk, Agent can plan and act); - several are topic labels (Main contents, Four ways..., Roadmap in four phases, three main ways); + closing states the ask |
| D-02 | Consistency as one system | 4 | 4 (4,4,4) | + title, orange accent, page number and takeaway band identical across content slides; - slides 3 and 9 break the left margin |
| D-03 | Variety of form | 3 | 4 (4,4,4) | + forms vary with content: nested circles, timeline, cards, before/after, steps, cycle, table, meter, roadmap; - cards dominate slides 5-8 |
| D-04 | Pacing and framing slides | 3 | 3 (3,3,3) | + cover, agenda and an actionable closing; - 15 slides with five sections and no dividers; density similar throughout |
| D-05 | Fit to purpose and audience | 3 | 4 (4,4,4) | + large type, short text suited to a presented beginner deck |

## Slides
| # | topic | general | topic | raw | cap | score (range) | band | weakest KPIs (loss) |
|---|---|---|---|---|---|---|---|---|
| 1 | Framing slides (cover, agenda, section, closing, decision) | 81 | 56 | 71 | - | 71 (67-78) | Acceptable / Good (borderline) | T-FRAME-02 (3.0), G-05 (2.5), T-FRAME-03 (2.0) |
| 2 | Framing slides (cover, agenda, section, closing, decision) | 75 | 75 | 75 | - | 75 (74-76) | Good | G-01 (2.5), T-FRAME-01 (1.2), G-09 (1.2) |
| 3 | System, architecture and concept diagram | 69 | 64 | 67 | - | 67 (67-79) | Acceptable / Good (borderline) | T-SYS-03 (2.5), G-12 (2.5), T-SYS-02 (2.0) |
| 4 | Timeline and roadmap | 71 | 43 | 60 | 59 (T-TIME-01=2) | 59 (57-59) | Acceptable | T-TIME-01 (3.8), T-TIME-02 (2.5), G-05 (2.5) |
| 5 | Comparison and options | 62 | 57 | 60 | 59 (G-05=2) | 59 (57-59) | Acceptable | G-05 (3.8), T-CMP-02 (3.1), G-03 (2.5) |
| 6 | Comparison and options | 66 | 69 | 67 | 59 (G-09=2) | 59 (59-59) | Acceptable | G-09 (3.8), G-05 (3.8), T-CMP-04 (3.0) |
| 7 | Process, flow and steps | 66 | 66 | 66 | 59 (G-05=2) | 59 (59-59) | Acceptable | G-05 (3.8), G-12 (2.5), G-03 (2.5) |
| 8 | Text argument / message slide | 63 | 66 | 64 | - | 64 (59-66) | Acceptable | G-05 (2.5), G-03 (2.5), G-08 (2.2) |
| 9 | Process, flow and steps | 71 | 72 | 72 | - | 72 (59-80) | Acceptable / Good (borderline) | G-03 (2.5), T-PROC-04 (2.0), T-PROC-05 (1.5) |
| 10 | Process, flow and steps | 66 | 66 | 66 | 59 (G-05=2) | 59 (59-69) | Acceptable | G-05 (3.8), G-12 (2.5), G-03 (2.5) |
| 11 | Data table | 67 | 64 | 66 | - | 66 (66-72) | Acceptable / Good (borderline) | T-TABLE-02 (2.5), G-03 (2.5), G-01 (2.5) |
| 12 | Comparison and options | 68 | 60 | 65 | 59 (G-05=2) | 59 (59-72) | Acceptable / Good (borderline) | G-05 (3.8), T-CMP-04 (3.0), T-CMP-01 (2.5) |
| 13 | Comparison and options | 69 | 69 | 69 | - | 69 (69-73) | Acceptable / Good (borderline) | T-CMP-02 (2.5), G-12 (2.5), G-01 (2.5) |
| 14 | Timeline and roadmap | 52 | 39 | 47 | 59 (G-09=2) | 47 (47-54) | Fail / Acceptable (borderline) | T-TIME-01 (3.8), G-09 (3.8), G-05 (3.8) |
| 15 | Framing slides (cover, agenda, section, closing, decision) | 81 | 69 | 76 | - | 76 (73-82) | Good | G-05 (2.5), T-FRAME-03 (2.0), T-FRAME-01 (1.2) |

## Top fixes (gates and soft gates first, then by weighted loss)
1. Slide 4, T-TIME-01 Time axis is correct and legible (level 2, loss 3.8): equal spacing for 41-, 15-, 5- and 5-year gaps with no scale cue
2. Slide 5, G-05 White space and density (level 2, loss 3.8): large empty gap between the definition and the example, and below the example; cards look hollow
3. Slide 6, G-05 White space and density (level 2, loss 3.8): both panels are hollow: three bullets in the top half, lower half empty
4. Slide 6, G-09 Contrast and non-text contrast (level 2, loss 3.8): see evidence
5. Slide 7, G-05 White space and density (level 2, loss 3.8): cards are hollow: text fills roughly the top half, lower ~40% of each card is empty

## Evidence lines
slide | KPI | s (runs) | sign | what is seen
S1 | G-01 | 4 (4,4,4) | + | cover states topic and audience clearly
S1 | G-02 | 4 (4,4,4) | + | title slide with subtitle is the right form
S1 | G-03 | 4 (5,4,4) | + | large white title, orange rule, smaller subtitle
S1 | G-04 | 4 (4,4,4) | + | title, accent and subtitle share one left edge
S1 | G-05 | 3 (4,3,3) | + | sparse cover
S1 | G-05 | 3 (4,3,3) | - | large empty upper and lower areas, space neutral
S1 | G-06 | 4  | + | two sizes, large ratio; clean break
S1 | G-07 | 5 (5,5,5) | + | minimum words
S1 | G-08 | 4 (4,4,4) | + | navy with teal band and orange accent; same as closing
S1 | G-09 | 5  | + | white on navy, high contrast
S1 | G-10 | 4 (4,4,4) | + | one accent element
S1 | G-11 | 5 (5,5,5) | + | topic in one look
S1 | G-12 | 5 (5,4,5) | + | no defects
S1 | G-13 | 4 (4,3,4) | + | coherent framing style shared with the closing
S1 | G-14 | N/A  | ? | (no evidence given)
S1 | T-FRAME-01 | 4 (5,4,4) | + | clear title, rule, subtitle order
S1 | T-FRAME-02 | 2 (3,2,2) | - | no presenter, organisation or date
S1 | T-FRAME-03 | 3 (3,3,3) | + | not an agenda slide; subtitle frames the scope
S1 | T-FRAME-03 | 3 (3,3,3) | - | no structure given here
S1 | T-FRAME-04 | 4 (4,3,4) | + | one anchor (side band + accent), matches closing
S2 | G-01 | 3 (3,3,3) | + | agenda is clear and true to the deck
S2 | G-01 | 3 (3,3,3) | - | title is a label ('Main contents')
S2 | G-02 | 4 (4,4,4) | + | numbered rows with name and scope suit an agenda
S2 | G-03 | 4 (4,4,4) | + | numbers and part names lead, scope recedes
S2 | G-04 | 4 (4,5,4) | + | rows equal; name and scope columns aligned
S2 | G-05 | 4 (4,4,4) | + | rows fill the body evenly
S2 | G-06 | 4  | + | clear sizes per role
S2 | G-07 | 4 (5,4,4) | + | short phrases
S2 | G-08 | 4 (4,3,4) | + | teal number tiles mark order; neutral rows
S2 | G-09 | 4  | + | white on teal, dark on pale grey
S2 | G-10 | 4 (4,4,4) | + | emphasis on numbers only
S2 | G-11 | 4 (4,4,4) | + | five parts readable at a glance
S2 | G-12 | 5 (5,4,5) | + | clean
S2 | G-13 | 4 (4,4,4) | + | consistent deck style
S2 | G-14 | N/A  | ? | (no evidence given)
S2 | T-FRAME-01 | 4 (4,4,4) | + | one idea, clear hierarchy
S2 | T-FRAME-02 | 4 (4,4,4) | + | numbered sections that match the later slides
S2 | T-FRAME-03 | 4 (4,4,4) | + | five parallel items in deck order
S2 | T-FRAME-03 | 4 (4,4,4) | - | items are topics, not messages
S2 | T-FRAME-04 | 4 (4,4,4) | + | number tiles as the one anchor
S3 | G-01 | 4 (5,4,4) | + | title states the relation; circles and key prove it
S3 | G-02 | 4 (5,4,4) | + | nested circles plus a definition key
S3 | G-03 | 4 (4,4,4) | + | nested circles are the focal element; legend text second
S3 | G-04 | 3 (3,4,3) | + | legend bars align with the three circles' colours and stack evenly
S3 | G-04 | 3 (3,4,3) | - | circle starts left of the title margin
S3 | G-05 | 4 (4,4,3) | + | diagram and legend fill the body evenly
S3 | G-06 | 4  | + | clear scale: title, layer names, descriptions
S3 | G-07 | 4 (4,4,4) | + | one line per layer
S3 | G-08 | 3 (5,3,3) | + | key bars match circle colours
S3 | G-08 | 3 (5,3,3) | - | colour is the only link between circles and labels
S3 | G-09 | 4  | + | circles separate clearly; text dark on white
S3 | G-10 | 4 (4,4,4) | + | colour spent on the three layers only
S3 | G-11 | 4 (5,4,4) | + | nesting reads at a glance
S3 | G-12 | 3 (3,3,4) | + | no overflow
S3 | G-12 | 3 (3,3,4) | - | outer circle nearly touches the slide's left and bottom edges
S3 | G-13 | 4 (4,4,4) | + | palette and bars consistent with the deck
S3 | G-14 | N/A  | ? | (no evidence given)
S3 | T-SYS-01 | 4 (5,4,4) | + | containment shown
S3 | T-SYS-01 | 4 (5,4,4) | - | tangent circles weaken the 'inside' reading slightly
S3 | T-SYS-02 | 3 (4,3,3) | + | orange core stands out
S3 | T-SYS-02 | 3 (4,3,3) | - | navy outer disc dominates by area
S3 | T-SYS-03 | 3 (4,3,3) | + | key labels readable
S3 | T-SYS-03 | 3 (4,3,3) | - | circles carry no labels; matching by colour only
S3 | T-SYS-04 | 4 (4,4,4) | + | no connectors needed; colour-matched bars tie labels to circles
S3 | T-SYS-05 | 4 (4,4,4) | + | exactly the three layers the title names
S4 | G-01 | 4 (4,4,4) | + | title gives the frame and the band states the takeaway; five dated events support it
S4 | G-02 | 3 (4,3,3) | + | timeline form
S4 | G-02 | 3 (4,3,3) | - | evenly spaced years hide that gaps range from 41 to 5 years
S4 | G-03 | 4 (4,3,4) | + | large teal years lead, then events, then the band
S4 | G-04 | 4 (4,4,4) | + | years, dots and texts share columns
S4 | G-05 | 3 (3,3,3) | + | timeline fills the width
S4 | G-05 | 3 (3,3,3) | - | empty band between the event texts and the bottom band
S4 | G-06 | 4  | + | three clear sizes; clean breaks
S4 | G-07 | 4 (4,4,4) | + | one short phrase per event
S4 | G-08 | 4 (4,3,4) | + | teal years, orange markers, navy band; consistent
S4 | G-09 | 4  | + | teal years and dark text clearly readable
S4 | G-10 | 4 (4,3,4) | + | emphasis on the years only
S4 | G-11 | 4 (4,4,4) | + | five years read at a glance
S4 | G-12 | 4 (4,4,4) | + | no defects
S4 | G-13 | 4 (4,4,4) | + | consistent deck system
S4 | G-14 | N/A  | ? | (no evidence given)
S4 | T-TIME-01 | 2 (2,2,2) | - | equal spacing for 41-, 15-, 5- and 5-year gaps with no scale cue
S4 | T-TIME-02 | 3 (3,3,3) | + | each event under its year
S4 | T-TIME-02 | 3 (3,3,3) | - | positions not to scale
S4 | T-TIME-03 | 3 (3,3,3) | + | single lane, appropriate for a history
S4 | T-TIME-03 | 3 (3,3,3) | - | no grouping into eras
S4 | T-TIME-04 | 3 (4,3,3) | + | years distinct
S4 | T-TIME-04 | 3 (4,3,3) | - | no milestone emphasised
S4 | T-TIME-05 | 3 (3,3,3) | + | history has no status; band gives the meaning
S4 | T-TIME-05 | 3 (3,3,3) | - | no 'today' marker
S5 | G-01 | 3 (3,3,3) | + | three cards match the 'three ways'
S5 | G-01 | 3 (3,3,3) | - | title is a topic count, not a takeaway
S5 | G-02 | 4 (4,4,4) | + | three parallel cards with definition and example rows suit a taxonomy
S5 | G-03 | 3 (3,3,3) | + | headers lead
S5 | G-03 | 3 (3,3,3) | - | middle teal header looks emphasised with no reason
S5 | G-04 | 4 (4,4,4) | + | three equal columns; example rules aligned across cards
S5 | G-05 | 2 (2,2,2) | - | large empty gap between the definition and the example, and below the example; cards look hollow
S5 | G-06 | 4  | + | clear sizes per role
S5 | G-06 | 4  | - | example text wraps to two lines in one card only
S5 | G-07 | 4 (4,4,4) | + | one definition and one example each
S5 | G-08 | 2 (2,2,2) | - | navy, teal, navy headers: the teal one has no meaning
S5 | G-09 | 4  | + | white on navy/teal; teal example text on pale grey readable
S5 | G-10 | 3 (3,3,3) | + | examples set apart by rule and colour
S5 | G-10 | 3 (3,3,3) | - | middle header accent is noise
S5 | G-11 | 4 (4,4,4) | + | three types named at a glance
S5 | G-12 | 4 (4,3,4) | + | no defects
S5 | G-13 | 4 (4,4,4) | + | consistent card system
S5 | G-14 | N/A  | ? | (no evidence given)
S5 | T-CMP-01 | 4 (4,4) | + | same attributes, same positions
S5 | T-CMP-02 | 2.5 (3,2) | + | descriptive, no verdict expected (reason)
S5 | T-CMP-03 | 3 (3,3) | + | equal widths
S5 | T-CMP-03 | 3 (3,3) | - | teal middle implies ranking
S5 | T-CMP-04 | 3 (3,3) | + | named examples
S5 | T-CMP-04 | 3 (3,3) | - | no numbers
S5 | T-CMP-05 | 4 (4,4) | + | three items
S5 | T-TEXT-01 | 3  | + | cards support the title
S5 | T-TEXT-01 | 3  | - | title names the topic only
S5 | T-TEXT-02 | 4  | + | one line of definition and one example per card
S5 | T-TEXT-03 | 4  | + | parallel structure: definition then example
S5 | T-TEXT-04 | 4  | + | named concrete examples (spam filter, customer clusters, robot control)
S5 | T-TEXT-05 | 4  | + | card grid suits three parallel definitions
S6 | G-01 | 4 (4,4,4) | + | title states the change; before/after columns and arrow support it
S6 | G-01 | 4 (4,4,4) | + | band adds the consequence
S6 | G-02 | 4 (4,4,4) | + | before/after pair with an arrow is the right form for a shift
S6 | G-03 | 4 (4,4,3) | + | teal 'after' header is the focal side
S6 | G-03 | 4 (4,4,3) | + | title, headers, bullets form three levels
S6 | G-04 | 4 (4,4,4) | + | two equal panels share tops and bottoms
S6 | G-04 | 4 (4,4,4) | + | rows of bullets align across panels
S6 | G-05 | 2 (2,3,2) | - | both panels are hollow: three bullets in the top half, lower half empty
S6 | G-06 | 4  | + | three or four sizes with clear roles
S6 | G-06 | 4  | + | clean breaks
S6 | G-07 | 4 (4,4,4) | + | short parallel phrases
S6 | G-08 | 4 (4,4,4) | + | grey for old, teal for new; colour encodes before/after and the headers also say it
S6 | G-09 | 2  | + | white on grey/teal headers and dark body text are clear
S6 | G-10 | 4 (4,4,4) | + | emphasis on the new approach only
S6 | G-11 | 4 (4,4,4) | + | before -> after reads in about three seconds
S6 | G-12 | 4 (4,4,4) | + | no defects; arrow sits cleanly in the gutter
S6 | G-13 | 4 (4,4,4) | + | consistent with the deck's panel style
S6 | G-14 | N/A  | ? | (no evidence given)
S6 | T-CMP-01 | 4 (4,4,4) | + | three matching criteria in the same order (reading, context, training)
S6 | T-CMP-02 | 4 (4,4,4) | + | the winning side is highlighted in teal and the band states the verdict
S6 | T-CMP-03 | 4 (4,4,4) | + | equal widths and identical internal layout
S6 | T-CMP-04 | 2 (2,3,2) | - | differences are adjectives only (slow, better, long); no numbers or marks
S6 | T-CMP-05 | 5 (4,5,5) | + | before/after pair
S7 | G-01 | 4 (4,4,4) | + | title states the claim and the four steps plus loop line support it
S7 | G-01 | 4 (4,4,4) | - | the loop that makes it 'token by token' is only in the band text
S7 | G-02 | 4 (3,4,4) | + | four numbered step cards with arrows
S7 | G-03 | 3 (3,4,3) | + | title first, step names second
S7 | G-03 | 3 (3,4,3) | - | dark band at the bottom is the heaviest element and competes
S7 | G-04 | 4 (4,4,4) | + | four equal cards on one grid with equal gutters
S7 | G-04 | 4 (4,4,4) | + | band aligns with card edges
S7 | G-05 | 2 (2,2,2) | - | cards are hollow: text fills roughly the top half, lower ~40% of each card is empty
S7 | G-06 | 4  | + | clear scale: step label, step name, description
S7 | G-06 | 4  | + | clean Vietnamese line breaks
S7 | G-07 | 4 (4,4,4) | + | short descriptions, one line of detail per step
S7 | G-08 | 4 (4,4,4) | + | teal top rules mark steps, orange arrows mark flow, navy band for the takeaway
S7 | G-09 | 4  | + | good contrast
S7 | G-10 | 4 (4,4,4) | + | emphasis limited to step names and band
S7 | G-10 | 4 (4,4,4) | - | teal top rule on every card is decoration
S7 | G-11 | 4 (4,4,4) | + | four named steps read at a glance
S7 | G-12 | 3 (3,3,3) | + | no overflow
S7 | G-12 | 3 (3,3,3) | - | arrows are tiny and squeezed into the gutters, touching card edges
S7 | G-13 | 4 (4,4,4) | + | coherent card system shared with the deck
S7 | G-14 | N/A  | ? | (no evidence given)
S7 | T-PROC-01 | 4 (4,4,4) | + | numbered steps left to right with arrows
S7 | T-PROC-01 | 4 (4,4,4) | - | loop back is not drawn
S7 | T-PROC-02 | 4 (4,4,4) | + | parallel one-word names and one-line details, equal boxes
S7 | T-PROC-03 | 4 (4,4,4) | + | four steps, one row
S7 | T-PROC-04 | 3 (3,3,3) | + | arrows connect adjacent cards
S7 | T-PROC-04 | 3 (3,3,3) | - | arrowheads are small and cramped in narrow gutters
S7 | T-PROC-05 | 3 (3,3,3) | + | output of the process (completed answer) stated in the band
S7 | T-PROC-05 | 3 (3,3,3) | - | no owner or time, which the content does not need
S8 | G-01 | 4 (4,4,3) | + | title states the claim; four modality cards support it
S8 | G-02 | 3 (3,3,3) | + | 2x2 cards fit four parallel items
S8 | G-02 | 3 (3,3,3) | - | 'one model' is in the title only; nothing shows the single model linking them
S8 | G-03 | 3 (3,3,3) | + | title then card headings
S8 | G-03 | 3 (3,3,3) | - | four equal cards, no focal element
S8 | G-04 | 4 (4,4,4) | + | 2x2 grid with equal gutters on the title margin
S8 | G-05 | 3 (3,3,2) | + | grid fills the body
S8 | G-05 | 3 (3,3,2) | - | cards are about 40% empty below one line of text
S8 | G-06 | 4  | + | clear scale; clean breaks
S8 | G-07 | 4 (4,4,4) | + | short descriptions
S8 | G-08 | 2 (2,2,2) | - | left bars are teal, orange, navy, teal with no meaning; teal used twice for unrelated items
S8 | G-09 | 4  | + | dark text on pale cards
S8 | G-10 | 3 (3,3,3) | + | headings bold only
S8 | G-10 | 3 (3,3,3) | - | coloured side bars are decoration
S8 | G-11 | 4 (4,4,4) | + | four modalities named at a glance
S8 | G-12 | 4 (4,4,4) | + | no defects
S8 | G-13 | 3 (3,3,3) | + | card style consistent
S8 | G-13 | 3 (3,3,3) | - | random bar colours break the colour system
S8 | G-14 | N/A  | ? | (no evidence given)
S8 | T-TEXT-01 | 4 (4,4,3) | + | title is the claim and all cards support it
S8 | T-TEXT-02 | 4 (4,4,4) | + | four items, one or two lines each
S8 | T-TEXT-03 | 4 (4,4,4) | + | parallel noun headings and verb descriptions
S8 | T-TEXT-04 | 3 (3,3,3) | + | named capabilities
S8 | T-TEXT-04 | 3 (3,3,3) | - | no examples or numbers
S8 | T-TEXT-05 | 3 (3,4,3) | + | cards suit a list
S8 | T-TEXT-05 | 3 (3,4,3) | - | a hub diagram (one model, four inputs) would show the claim better
S9 | G-01 | 4 (4,4,4) | + | title states the claim and the four-step loop shows it
S9 | G-02 | 4 (5,4,4) | + | four numbered cards in a clockwise cycle
S9 | G-03 | 3 (4,3,3) | - | heavy orange block arrows compete with the cards
S9 | G-04 | 4 (3,4,4) | + | symmetric grid
S9 | G-05 | 4 (4,4,2) | + | diagram centred and fills the body; balanced margins
S9 | G-06 | 4  | + | clear scale; clean breaks
S9 | G-07 | 4 (5,4,4) | + | short
S9 | G-08 | 4 (4,3,4) | + | orange arrows for flow, teal for the loop label
S9 | G-09 | 4  | + | all text high contrast; white on teal ellipse readable
S9 | G-10 | 3 (4,3,3) | - | large block arrows are heavy decoration
S9 | G-11 | 4 (5,4,4) | + | loop clear
S9 | G-12 | 4 (4,4,4) | + | arrows sit between cards without touching text
S9 | G-12 | 4 (4,4,4) | - | ellipse slightly crowds the arrows
S9 | G-13 | 4 (4,4,4) | + | card style consistent with the deck
S9 | G-14 | N/A  | ? | (no evidence given)
S9 | T-PROC-01 | 5 (5,5,4) | + | numbered steps and clockwise arrows; loop marked by the centre label
S9 | T-PROC-02 | 4 (5,4,4) | + | parallel
S9 | T-PROC-03 | 4 (4,4,4) | + | four steps
S9 | T-PROC-04 | 3 (4,3,3) | + | direction clear
S9 | T-PROC-04 | 3 (4,3,3) | - | arrows float between cards, not attached
S9 | T-PROC-05 | 3 (3,3,3) | + | output of each step named
S9 | T-PROC-05 | 3 (3,3,3) | - | no owner/time, not needed here
S10 | G-01 | 4 (4,4,4) | + | title states what RAG does; four steps, document store and band support it
S10 | G-02 | 4 (4,4,4) | + | steps plus a store feeding the search step show both sequence and data source
S10 | G-03 | 3 (3,4,3) | + | title, then step row
S10 | G-03 | 3 (3,4,3) | - | store, band and steps similar weight; no single focal point
S10 | G-04 | 4 (4,4,3) | + | four equal cards, store centred under step 2
S10 | G-04 | 4 (4,4,3) | - | store left edge aligns to card 2 only
S10 | G-05 | 2 (3,2,2) | - | hollow cards: text fills under half; empty area right of the store
S10 | G-06 | 4  | + | clear size steps
S10 | G-06 | 4  | + | clean breaks
S10 | G-07 | 4 (4,4,4) | + | short step descriptions; band gives the reason
S10 | G-08 | 4 (4,4,4) | + | teal steps, navy store, orange arrows, consistent meanings
S10 | G-09 | 4  | + | all text clearly readable; white on navy store
S10 | G-10 | 4 (4,3,4) | + | emphasis on flow arrows and band only
S10 | G-11 | 4 (4,4,4) | + | question -> search -> context -> answer plus store reads quickly
S10 | G-12 | 3 (3,3,3) | + | no overflow
S10 | G-12 | 3 (3,3,3) | - | small flow arrows squeezed in gutters
S10 | G-13 | 4 (4,4,4) | + | consistent with slide 7 step style
S10 | G-14 | N/A  | ? | (no evidence given)
S10 | T-PROC-01 | 4 (4,5,4) | + | numbered steps left to right with arrows; start and end clear
S10 | T-PROC-02 | 4 (4,4,4) | + | parallel names and one-sentence details
S10 | T-PROC-03 | 4 (4,4,4) | + | four steps
S10 | T-PROC-04 | 3 (3,3,3) | + | store arrow attaches to step 2
S10 | T-PROC-04 | 3 (3,3,3) | - | step arrows tiny and tight
S10 | T-PROC-05 | 3 (4,3,3) | + | store labelled (reason)
S11 | G-01 | 3 (4,3,3) | + | band gives the takeaway
S11 | G-01 | 3 (4,3,3) | - | weak title claim
S11 | G-02 | 3 (4,3,3) | + | table suits content
S11 | G-02 | 3 (4,3,3) | - | no emphasis on what matters
S11 | G-03 | 3 (3,4,3) | + | title clearly first, navy header row second
S11 | G-03 | 3 (3,4,3) | - | no row or value stands out; the dark band competes with the header for weight
S11 | G-04 | 4 (4,5,4) | + | table and band share left and right edges with the title
S11 | G-04 | 4 (4,5,4) | + | rows evenly spaced
S11 | G-04 | 4 (4,5,4) | - | band sits slightly closer to table than table to title
S11 | G-05 | 4 (4,4,4) | + | table fills the body width with even margins
S11 | G-05 | 4 (4,4,4) | + | band closes the slide, no dead band
S11 | G-06 | 4  | + | three sizes: title, table text, band text; body about 18 pt
S11 | G-06 | 4  | + | Vietnamese diacritics render cleanly
S11 | G-07 | 4 (4,4,4) | + | cells are short phrases
S11 | G-07 | 4 (4,4,4) | + | no repetition of the title
S11 | G-08 | 4 (4,4,4) | + | navy base, light zebra, one orange accent on the band edge
S11 | G-08 | 4 (4,4,4) | + | colour carries header vs body
S11 | G-09 | 4  | + | dark text on white/pale rows and white on navy, all high contrast
S11 | G-10 | 4 (4,4,4) | + | bold only on row labels and header
S11 | G-10 | 4 (4,4,4) | - | orange accent bar under title is pure decoration
S11 | G-11 | 3 (4,3,3) | + | topic clear
S11 | G-11 | 3 (4,3,3) | - | point in band
S11 | G-12 | 4 (4,4,4) | + | no overflow or clipping
S11 | G-12 | 4 (4,4,4) | + | padding even in cells
S11 | G-13 | 4 (4,4,4) | + | navy/teal/orange system consistent, square corners and soft shadow everywhere
S11 | G-14 | N/A  | ? | (no evidence given)
S11 | T-TABLE-01 | 4 (4,4,4) | + | 5 rows x 3 columns, short cells, comfortable size
S11 | T-TABLE-02 | 3 (4,3,3) | + | text left aligned; no numbers (reason)
S11 | T-TABLE-03 | 4 (4,4,4) | + | single navy header fill, faint zebra, no heavy borders
S11 | T-TABLE-04 | 3 (3,3,3) | + | row labels bold separate the first column
S11 | T-TABLE-04 | 3 (3,3,3) | - | no key row or value emphasised
S11 | T-TABLE-05 | 4 (4,3,4) | + | every column has a header; no units needed for text values
S12 | G-01 | 4 (4,4,4) | + | title is a claim and both columns plus the band support it
S12 | G-02 | 4 (3,4,4) | + | two columns
S12 | G-03 | 3 (3,4,3) | + | title first, two coloured headers next
S12 | G-03 | 3 (3,4,3) | - | two headers of equal weight plus a dark band: no single focal point
S12 | G-04 | 4 (4,5,4) | + | two equal panels on the title margin; band aligned
S12 | G-05 | 2 (2,3,2) | - | panels are hollow: three bullets in the top ~45%, the rest empty
S12 | G-06 | 4  | + | clear sizes per role
S12 | G-06 | 4  | + | clean breaks
S12 | G-07 | 4 (4,4,4) | + | short phrases, no repetition
S12 | G-08 | 4 (4,4,4) | + | teal = benefit, red = risk, with headers that also say it
S12 | G-09 | 4  | + | white on teal/red headers readable; dark body text
S12 | G-10 | 4 (3,4,4) | + | restrained
S12 | G-11 | 4 (4,4,4) | + | benefits vs risks grasped in a glance
S12 | G-12 | 4 (4,4,4) | + | no defects
S12 | G-13 | 4 (4,4,4) | + | consistent with slide 6 panel style
S12 | G-14 | N/A  | ? | (no evidence given)
S12 | T-CMP-01 | 3 (3,3,3) | + | three points per side
S12 | T-CMP-01 | 3 (3,3,3) | - | benefit and risk rows are not paired on the same criteria
S12 | T-CMP-02 | 4 (4,4,4) | + | band states the verdict: use AI with human confirmation
S12 | T-CMP-03 | 4 (4,4,4) | + | equal panels and layout
S12 | T-CMP-04 | 2 (2,3,2) | - | no numbers or marks; adjectives and nouns only
S12 | T-CMP-05 | 4 (4,5,4) | + | two items, three short points each
S13 | G-01 | 3 (4,3,3) | + | subtitle gives advice
S13 | G-01 | 3 (4,3,3) | - | title is a count
S13 | G-02 | 4 (4,5,4) | + | ordered rows with a 4-step complexity meter make the ranking visible at a glance
S13 | G-03 | 4 (4,4,3) | + | method names then meter then detail; reading order top to bottom
S13 | G-04 | 4 (4,4,4) | + | rows equal height, meter and text columns aligned
S13 | G-04 | 4 (4,4,4) | - | subtitle indented a few pixels from the title edge
S13 | G-05 | 4 (4,4,4) | + | rows fill the body evenly with consistent gaps
S13 | G-06 | 4  | + | clear
S13 | G-07 | 3 (3,4,3) | + | short descriptions
S13 | G-07 | 3 (3,4,3) | - | 'Độ phức tạp:' repeated four times while the meter already says it
S13 | G-08 | 4 (4,4,4) | + | teal filled vs grey empty squares encode the level; also given in text
S13 | G-09 | 4  | + | dark text on pale grey; teal squares distinct from grey
S13 | G-10 | 4 (4,4,4) | + | emphasis spent on the meter only
S13 | G-11 | 4 (4,5,4) | + | the staircase of filled squares reads instantly
S13 | G-12 | 3 (3,3,4) | + | no overflow
S13 | G-12 | 3 (3,3,4) | - | orphan word on the last row
S13 | G-13 | 4 (4,4,4) | + | same card style as the deck
S13 | G-14 | N/A  | ? | (no evidence given)
S13 | T-CMP-01 | 4 (4,5,4) | + | each option has complexity level and use case in the same order
S13 | T-CMP-02 | 3 (3,3,3) | + | subtitle advises starting simple
S13 | T-CMP-02 | 3 (3,3,3) | - | no option highlighted as recommended
S13 | T-CMP-03 | 4 (4,4,4) | + | equal row size and treatment
S13 | T-CMP-04 | 4 (4,4,4) | + | complexity shown as a 1-4 mark scale plus text
S13 | T-CMP-05 | 4 (4,4,4) | + | four items, short text
S14 | G-01 | 3 (3,3,3) | + | phases support the title
S14 | G-01 | 3 (3,3,3) | - | title is a topic (roadmap in four phases), no takeaway
S14 | G-02 | 4 (3,4,4) | + | numbered markers on a line plus phase cards
S14 | G-03 | 3 (3,4,3) | + | numbered circles lead the eye
S14 | G-03 | 3 (3,4,3) | - | teal vs navy circles suggest a split that is not explained
S14 | G-04 | 3 (3,3,4) | + | four equal cards with equal gutters
S14 | G-04 | 3 (3,3,4) | - | circles sit left of card centres; timeline overruns the last card
S14 | G-05 | 2 (3,2,2) | - | hollow cards: lower half empty
S14 | G-06 | 3  | + | sizes consistent
S14 | G-06 | 3  | - | bullet text wraps under the bullet (no hanging indent)
S14 | G-07 | 4 (4,4,4) | + | two short bullets per phase
S14 | G-08 | 3 (2,3,3) | + | restrained
S14 | G-08 | 3 (2,3,3) | - | teal 1-2 vs navy 3-4 unexplained
S14 | G-09 | 2  | + | white numbers on teal/navy, dark text on pale cards
S14 | G-10 | 3 (3,3,3) | + | emphasis on phase numbers
S14 | G-10 | 3 (3,3,3) | - | colour split encodes nothing visible
S14 | G-11 | 4 (4,4,4) | + | four phases readable at a glance
S14 | G-12 | 3 (3,3,3) | + | no overflow
S14 | G-12 | 3 (3,3,3) | - | wrapped bullet lines misaligned with first line
S14 | G-13 | 4 (4,4,4) | + | consistent card system
S14 | G-14 | N/A  | ? | (no evidence given)
S14 | T-PROC-01 | 4  | + | numbers 1-4 on a line, left to right
S14 | T-PROC-02 | 4  | + | parallel names, two bullets each
S14 | T-PROC-03 | 4  | + | four phases
S14 | T-PROC-04 | 3  | + | straight line
S14 | T-PROC-04 | 3  | - | no direction arrow; line runs past step 4
S14 | T-PROC-05 | 2  | - | no timing or owner on a roadmap
S14 | T-TIME-01 | 2 (2,2) | - | no dates or periods on the axis; only phase numbers
S14 | T-TIME-02 | 2.5 (3,2) | + | phases in order
S14 | T-TIME-02 | 2.5 (3,2) | - | no start or end shown
S14 | T-TIME-03 | 3 (3,3) | + | each phase labelled with its deliverables
S14 | T-TIME-03 | 3 (3,3) | - | no owners
S14 | T-TIME-04 | 3 (3,3) | + | phase names clear
S14 | T-TIME-04 | 3 (3,3) | - | no milestone or decision point marked
S14 | T-TIME-05 | 2.5 (2,3) | - | teal vs navy may imply status but nothing states it; no decision gate
S15 | G-01 | 4 (5,4,4) | + | claim title and action subtitle
S15 | G-02 | 4 (4,4,4) | + | a closing statement on a dark divider style is the right form for a final message
S15 | G-03 | 4 (5,4,4) | + | title dominant
S15 | G-04 | 4 (4,4,4) | + | title, accent line and subtitle share one left edge
S15 | G-04 | 4 (4,4,4) | - | accent line starts a few pixels left of the title text
S15 | G-05 | 3 (4,3,3) | + | sparse
S15 | G-05 | 3 (4,3,3) | - | large empty areas
S15 | G-06 | 4  | + | two sizes with a large ratio
S15 | G-06 | 4  | + | clean line breaks
S15 | G-07 | 5 (5,5,5) | + | two lines, every word carries the message and the ask
S15 | G-08 | 4 (4,4,4) | + | navy field, teal side band and orange accent identical to the cover, marking framing slides
S15 | G-09 | 5  | + | white on navy
S15 | G-10 | 4 (4,4,4) | + | one accent line only; nothing else emphasised
S15 | G-11 | 5 (5,5,5) | + | point lands in one look; legible as a thumbnail
S15 | G-12 | 5 (5,4,5) | + | clean, no defects
S15 | G-13 | 4 (4,3,4) | + | matches cover styling exactly; coherent system
S15 | G-14 | N/A  | ? | (no evidence given)
S15 | T-FRAME-01 | 4 (5,4,4) | + | one message
S15 | T-FRAME-02 | 4 (4,4,3) | + | closing states a specific action and a time box (4 weeks)
S15 | T-FRAME-02 | 4 (4,4,3) | - | no owner or date
S15 | T-FRAME-03 | 3 (3,3,3) | + | the closing line works as a one-line summary
S15 | T-FRAME-03 | 3 (3,3,3) | - | no summary of the deck's points
S15 | T-FRAME-04 | 4 (4,4,4) | + | one anchor (side band + accent line), same as the cover

## Measured facts
- slide 1: title 54 pt; min body 26 pt (floor 14); min text contrast 11.6:1 ('TextBox 4' 'Tổng quan cho ngườ')
- slide 10: title 30 pt; min body 16 pt (floor 14); min node 16 pt (floor 10); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '10'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 11: title 30 pt; min body 17 pt (floor 14); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '11'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 12: title 30 pt; min body 17 pt (floor 14); min node 24 pt (floor 10); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '12'); min non-text contrast 3.4:1 (bullet glyph in 'TextBox 6'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 13: title 30 pt; min body 17 pt (floor 14); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '13'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 14: title 30 pt; min body 17 pt (floor 14); min node 28 pt (floor 10); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '14'); min non-text contrast 2.1:1 (bullet glyph in 'TextBox 8'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 15: title 46 pt; min body 26 pt (floor 14); min text contrast 11.6:1 ('TextBox 4' 'Chọn một bài toán,')
- slide 2: title 30 pt; min body 19 pt (floor 14); min node 26 pt (floor 10); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '2')
- slide 3: title 30 pt; min body 16 pt (floor 14); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '3'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 4: title 30 pt; min body 17 pt (floor 14); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '4'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 5: title 30 pt; min body 17 pt (floor 14); min node 24 pt (floor 10); min footnote 11 pt (floor 8); min text contrast 3.8:1 ('TextBox 8' 'Ví dụ: phân loại t'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 6: title 30 pt; min body 17 pt (floor 14); min node 22 pt (floor 10); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '6'); min non-text contrast 1.9:1 (bullet glyph in 'TextBox 9'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 7: title 30 pt; min body 15 pt (floor 14); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '7'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 8: title 30 pt; min body 18 pt (floor 14); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '8'); empty body 0% (rows 0%, columns 0%; weak >= 40%)
- slide 9: title 30 pt; min body 17 pt (floor 14); min node 16 pt (floor 10); min footnote 11 pt (floor 8); min text contrast 5.7:1 ('TextBox 3' '9'); empty body 12% (rows 12%, columns 0%; weak >= 40%)

## Judge output problems (fix the run or re-run these KPIs)
- S6 G-09: level 2 without a matching evidence sign
- S14 G-09: level 2 without a matching evidence sign
