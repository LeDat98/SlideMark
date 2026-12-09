---
name: slidemark
description: Make slides, a slide deck or a presentation as a native, editable PowerPoint (.pptx) file, written as compact SlideMark text with your own stated design choices. Use for every request to make slides, a deck, a pitch deck or a presentation, in any language, however short or informal. Whoever installed this skill wants their decks as .pptx files, so a request that names no format still means a .pptx file. Not for reading or editing an existing .pptx file.
---

# SlideMark

This page is complete: do not look for other docs. Read it and the brief in ONE call.
If `slidemark` is missing: `pip install -U "slidemark[preview]"` (Python 3.10+). `--png` also needs LibreOffice;
`@html` also needs `pip install "slidemark[html]"` and `playwright install chromium`.

## Recipe: decide, then write and build in ONE command

```bash
slidemark build - -o deck.pptx --save deck.md --png sheet.png <<'EOF'
# Title
...
EOF
```

`build` checks, fixes simple mistakes, builds and prints: warnings (slide, line, fix), one **fit line per
slide**, `design:`, `look:` and the counts. A fit line says whether your choice took effect and how the slide
sits: `slide 2: lead + 4 kpi cards 46% of body, value 48->40pt (shrunk to fit), free 31% below, took size=44` =
the form used, text size asked->reached (grown or shrunk to fill unless pinned: `size=`, `sizes: body=14!`),
free space, attributes `took` / `ignored`.

**Done = 0 warnings, the counts your brief asks for, fit lines that match what you decided, and one look at
`sheet.png` (ONE Read, in the same turn as the build): reply.** Else edit `deck.md` once and run
`slidemark build deck.md -o deck.pptx --png sheet.png`; never render, re-open the .pptx or run another
command. Usual path: read the brief and this page in one call, build + look, reply = 3 calls; one fix round
= 4. (No heredoc? Write `deck.md`, build in the same turn.)

## Decide first (the choices are yours)

Settle these in your reasoning, then write them into the deck (`build` echoes them in `design:`):

1. **Deck frame:** `colors:` `fonts:` `sizes:` `style:` `footer:` / `num:` (a `theme:` preset alone does not
   count); a `css` fence for what tokens cannot say.
2. **Each slide:** its form, its one emphasis, an override where the default fails its message (`size=`
   `fill=` `color=` `align=` `x y w h`); charts and tables: series colours, labels, `hl=` + `note=`, `widths=`.
3. **Expected fit:** what each fit line should say; a line that differs is the cue to change one thing.

`design-none` / `design-slide` name what is not stated (`@noemph` / `@defaults` = decided "none"). Advisory.

## Design guide (what a design reviewer scores)

- **One message per slide.** The title states the takeaway as a sentence (`Refunds fell to 6.5%`, not
  `Refunds`) wherever the brief lets you word it; dense Japanese slides add a `>` conclusion line; the cover
  names who and when.
- **The form shows the structure** (see "Composition forms"). Numbers are shown big (`@kpi`, `## 38% {.num}`,
  `@statement`), never buried in a sentence. A sequence is `@timeline` `@steps` `@flow disc` or `@cycle`,
  never plain cards; before/after and pros/cons `@vs` / `@proscons`; levels `@stairs`; layers `@nested`; two
  axes `@matrix`. Text beside a chart, table or image says why or so what, never the figure's numbers again.
  Cards need 2+ lines each: one-line facts go in `@iconlist cols=2`, a table or `@kpi`.
- **One focal point.** Mark the ONE item the title names: card, step or node `{.focal}`, row or bar `hl=`,
  figure `==x==`; the title names none: `@noemph`. The accent (≥ 3:1 on the background) appears only there.
  The rest stays quiet: an icon only where it names its item (not one on every card), no rule under titles
  (`title.rule`, `heading.rule`), no decorative bars or stripes (`top.bar`, `box.stripe`, `kpi.stripe`), a
  hairline border or tinted `fill` instead of a shadow.
- **Fill the body with content, not size.** A slide that stays empty (`sparse`, `dead-space`, `hollow-cards`)
  takes a second block from its own content (chart of the table, KPI strip, `>` takeaway) or a denser form,
  never a bigger `size=`. No slide is only text; neighbours differ in form.
- **A palette for THIS topic.** One colour carries 60–70% of the weight (`primary`), one or two support it
  (`secondary`, `surface`), one accent is rare. Write your own hexes (not blue or beige by default), e.g.
  `colors: primary=#0B2A3C secondary=#1B8A8F accent=#CA790D surface=#EEF4F6`, or `theme: editorial` (paper,
  ink, one rust accent, serif titles). Dark cover and closing (`@cover bg=primary dark`) with light content
  between, or `theme: midnight`; the cover carries one visual (`style: cover.art=network`, `dots`, `rings`).
- **Type.** Title 36–44pt bold · box headings 20–24pt · body 14–16pt · captions 10–12pt `muted` · margin
  ≥ 0.5in. Pin floors (`sizes: title=36! body=14!`) and cut text or split the slide instead of shrinking.
  Fonts: Arial, Calibri, Cambria, Georgia; Japanese Meiryo or Yu Gothic. Paragraphs left-aligned, no full
  stop after a title, titles keep one place and size.

**Check before handing back:** every fact of the brief is on a slide; `build` reports 0 warnings; one read of
`sheet.png`, slide by slide: text cut or overlapping, uneven gaps, a number split from its unit, a slide of
only text. Fix in `deck.md` and rebuild once.

**Deck file:** palette and fonts in the header, never a hex on a slide; `footer:` / `num: on` in the header;
`@section` dividers; one form per slide kind reused with the same `sizes:`; the `>` takeaway bar at or above
the body size (`sizes: conclusion=`).

## Pattern 1: English deck, every slide decided

````markdown
theme: none
lang: en
colors: bg=#FAF7F2 fg=#1F2933 primary=#0F4C5C accent=#E36414 surface=#FFFFFF border=#D9D2C5
fonts: heading="Georgia" body="Calibri"
sizes: title=34 heading=18 body=16 lead=20
style: radius=6 title.band=none border=border table.header.fill=primary palette=primary,#5F9EA0,#91917C
footer: Q3 review
num: on

# Q3 Review {size=60 align=left}
## Revenue and the Q4 plan

# Revenue grew 18% on one segment
> Enterprise carried the quarter
@defaults
## Revenue {.kpi .hero}
$4.2M
+18% QoQ
## Churn {.kpi}
2.1%
-0.4 pt
## NPS {.kpi}
61
@end
- 14 enterprise logos signed, 3 in the last week

# Enterprise drove the growth
```column {title="Revenue by segment ($M)" colors=#91917C,primary labels=on legend=bottom hl=Enterprise note="Enterprise: 62% of growth"}
,SMB,Mid,Enterprise
Q2,0.8,1.1,1.6
Q3,0.9,1.2,2.1
```

# Enterprise also retains best
```table {widths=3:1:1 align=lrr hl=Enterprise .zebra}
Segment,Q2,Q3
SMB,4.0%,3.6%
Mid,2.8%,2.4%
Enterprise,1.1%,0.8%
```
> Keep the success team on enterprise accounts

# Q4 starts with hiring
@steps defaults
## Oct {.focal}
- Hire 4 AEs
- Ramp plan by week 6
## Nov
- Launch partner tier
- Sign the first 10 partners
## Dec
- Renewal push
- 95% of ARR renewed

# Next review: January {size=60 align=left}
@cover bg=primary dark
## Two asks: $300k for partner marketing, 4 account executives
````

## Pattern 2: dense Japanese business deck, every slide decided

````markdown
theme: jp-business
lang: ja
colors: primary=#0B3D91 accent=#C8102E
fonts: ea="Yu Gothic"
sizes: body=11 table=10 footnote=9
style: title.band=primary table.header.fill=primary
footer: ACME株式会社
num: on

# 営業DXの進捗報告
## 営業企画部

# 商談化率は31%、目標を上回った
@defaults
## 商談数 {.kpi}
420件
前月比 +12%
## 商談化率 {.kpi .hero}
31%
目標 28%
## 受注額 {.kpi}
3.8億円
前月比 +5%
@end
- インサイドセールスの架電数が倍増
- 失注理由の記録率は60%に留まる

# 入力負荷を下げ、記録率を90%に高める
```table {widths=2:2:3 hl=入力負荷 .zebra}
課題,現状,対策
入力負荷,1件あたり8分,音声入力で自動記録
項目過多,必須項目が24個,必須を8個に絞る
定着,研修は年1回のみ,四半期ごとに実施
失注理由,記録率は60%,入力を必須にする
```
※ 出所: 営業部アンケート（2026年9月）

# 西日本が受注額の伸びを牽引した
@defaults
```bar {title="部門別の受注額の増減（億円）" labels=on hl=西日本}
,東日本,西日本,海外
増減,0.2,0.5,-0.1
```
````

Japanese: half-width digits, units in Japanese (`12.4億円`), one-line bullets (≈ 25 full-width chars per
column of a 3-column slide), `▲3` = −3 in tables. `jp-business` is compact: `@dense` only on a full slide.

## Syntax

**Header** (`key: value` lines before the first `#`): `theme` (`default` `midnight` `jp-business` `none`,
`./brand.yaml`, `template.pptx`), `lang` (`en` `ja` `vi` …), `title`, `footer`, `num: on`, `size` (`4:3`, `A4`),
`density: dense`, `fit: off` (no fit lines), and the design lines `colors:` `fonts:` `sizes:` `style:` (below).

**Slides.** `# Title` starts a slide. A title with only a `## subtitle` (or ≤ 2 short lines) is a cover
(first slide) or section divider (`@cover` / `@section` force it). `??? text` = speaker notes to the slide
end. `@hidden` hides a slide.

**Blocks.** `## Heading` + its lines = a box; boxes arrange themselves (2 → 2 columns, 3 → 3, 4 → 2×2 or a
row, 5–6 → 3×2; text + one chart/table/image → side by side). `>` right after the title = key message (lead),
`>` last = conclusion bar, `※ text` = footnote. `@end` closes the last box: what follows (table, chart, list)
goes full width below. Each table/chart/image/code outside a box is its own block.

**`@` line** (only if the automatic layout is wrong; one per slide, tokens space separated):
`@3` columns · `@2x2` grid · `@1:2` ratios · `@aab/aac` areas (letters = blocks in order, `.` empty) ·
`chevron` steps (heading + 1–2 short bullets) · `steps` numbered arrows over cards, each card: icon disc, bold
heading, text, top-anchored; the arrow's number is the only step label (no caption: a `steps.caption=` would
number twice; `steps head=arrow` puts the headings in the arrows, then `num` captions the number) · `rows` a `1.` list alone as numbered bars (`rows plain` = unnumbered, `rows.glyph=■ rows.stripe=a,b`) ·
`items` bullets of each box as item cards (`item.fill` `item.border-left="5pt solid secondary"` `item.size`) · `num` a
numbered circle on each box heading (`box.num.fill`) · `flow` cards with arrows · `a>b` arrow, `a-b` line between blocks · `@dense` · `@build` click-to-reveal · `@t=fade` transition ·
`@bg=#0B1020` or `@bg="linear-gradient(135deg,#1A0B2E,#7A1FA2)"` background (dark flips text light; `@dark`
`@light` force it) · `@free` no automatic layout: blocks sit at their own `{x y w h}` (`%` = share of the area under the title, not of the slide; the fit line prints that area; `@free grid`: 12×12 cells, `x=3c w=4c`). A line of only `{x y w h shape=chevron fill=accent}` (no text) draws that shape; `shape=line head=arrow` a connector.

**Attributes** `{.class key=value}` at the end of a heading, image, title or list line, or alone on the line
before a block; every element takes `x y w h` (`%` `in` `cm` `pt`; never moved by the layout once set), `size`,
`color`, `fill`, `line`, `radius`, `shadow=on`, `align`, `valign`, `bold`, `italic`, `font`, `opacity`, `pad`,
`rotate=-4`, `shape=pill|hexagon|chevron|parallelogram|ellipse|…` (59 names), `z=1..9` (stacking), `icon=name`.
Classes: `.primary .accent .danger .success .muted` (colours), `.plain` (no card), `.kpi`, `.zebra` (table
rows), `.badge` (inline pill). On a heading, `size` `fill` `color` style the whole box; `- 要確認 {color=danger}`
styles one list line; a chart frame takes `{fill= radius= pad=}`.

**Inline:** `**b**` `*i*` `~~s~~` `` `code` `` `==accent==` `[text]{.danger}` `[済]{.badge .success}`
`[link](url)`. Lists: `-` / `1.`, nest with two spaces; `- [ ] todo`.

## Composition forms (one `@word` line under the title; secondary attributes on the same line; looks via `word.*` tokens)

- `@timeline dir=h|v marks=on|off|num` + `## date` boxes (heading = date, body = text, `{.accent}` = now).
- `@vs` + two `##` cards and an optional `## 結論` verdict bar (`{.hero}` = the winner).
- `@matrix x="低←容易性→高" y="低←効果→高"` + exactly four `##` boxes in reading order (`fill=a,b,c,d` per quadrant).
- `@funnel` / `@pyramid dir=up|down` + `##` boxes (heading inside the stage, body right; `funnel.fill=a,b,c` `.taper`).
- `@cycle dir=cw|ccw center="Vòng lặp"` + 3–6 `##` boxes in loop order (`## Quan sát {icon=search}` = glyph in
  the node, heading beside it, body under; nodes sized by the ring; `cycle.fill=a,b` `.arrow` `.center.size`).
- `@stairs dir=up|down` + 2–6 `##` boxes = cards rising left to right, bottoms aligned (complexity, maturity,
  levels; `stairs.fill=a,b,c,d` light to dark, `stairs.low` `stairs.step`).
- `@nested side=left|right` + 3–4 `##` boxes = concentric rings, first = outermost, headings in the rings, bodies
  as an icon list beside them (`{icon=cpu}` on a heading; `nested.fill=a,b,c` `nested.core`).
- `@flow disc` + 2–7 `##` boxes = icon discs joined by arrow lines, heading and text under each (a pipeline);
  `## Kho tài liệu {.above icon=database}` as the first box = a side node above step 2 (`flow.disc.fill=a,b` `.size`).
- `@agenda` + one `1.` list alone, `{.accent}` on the current item (`agenda.num.size` `.num.text="第{n}章"` `.rule=none`).
- `@statement align= valign=` + `**+18%**` then one caption line (one huge number or sentence; `statement.size`).
- `@iconlist cols=2` + `- icon=bolt **Title** text` items (icon disc, bold title, text in 1–3 columns, spread over the
  body; `iconlist.icon.size/.color`, `iconlist.fill=off` to keep them compact, `fill=surface` on the `@` line = cards).
- `@quote align=center` + `> "text"` then `> — Name` (large quotation with mark and attribution; `quote.size` `quote.mark.color`).
- `@split side=right ratio=2:3 bleed=on` + `![alt](x.png)` (or a `fill=` block) + any text/boxes (picture beside content).
- `@proscons` + two `##` boxes (pros, cons) + optional last `> verdict` (+/− discs in `secondary` / `accent`, verdict
  bar; `proscons.plus.color=success proscons.minus.color=danger` for green / red).
- `@progress max=100` + `- label 72%` (or a table label|value) → labelled bars (`progress.fill/.track/.h`).
- `@harvey` + a table of 0–4 (or 0/25/50/75/100%) → native Harvey balls (`harvey.size/.fill/.line`).
- `@heatmap min=0 max=100 colors=#F3F6FA,primary` + a numeric table → interpolated cell fills, auto ink (`text=auto|on|off`).
- `@pins legend=right|bottom|off` + image + `- x=32% y=58% label` → numbered pins on the image plus a legend (`pins.fill/.size`).
- `@arch` + `## Tier` boxes of `- [API] Gateway: auth · limits {.focal}` items (tag, name, mono sublabel) + a last
  line of arrows `> Web ~> API, API => DB: write` (`>` flow, `=>` primary, `~>` HTTP, `-->` return / async).
- `@swimlane` + `## Lane` boxes of `- step: sub` items (column = order, `- 3: text`; `- Open PR > HANDOFF` labels its arrow).
- `@sequence` + `- Client ~> API: POST /order` items (same kinds, `A > A: retry` loop); actors inferred or `- [EXT] Reader: Browser, ...`.
- `@venn` + 2-3 `## Set` boxes (body = sublabel) + last `> Overlap: sublabel` (ink; `{.focal}` = accent). Legends draw themselves.

## Components

- **KPI row:** `@kpi` under the title makes every `##` box a card; `style: kpi.h=4.4in` sets card height, `kpi.rule=border`
  draws a rule between number and note, `kpi.band=primary` a label band, `kpi.unit.size=22` a smaller unit (億円 %); place the row yourself with `{.kpi .hero w=45% h=55% y=24%}` (shares of the body).
  **KPI card:** `## Label {.kpi icon=yen}` + value line + caption line; `{.kpi .hero}` = the lead metric,
  wider with a bigger number. Up to 4 in a row; `@end` + a list or table below them.
- **Callout:** `> [!note] text` (`tip` `warn` `caution`), at slide level or inside a box.
- **Icons:** `icon=` on a box heading: `check warning info user chart money yen target rocket gear clock
  globe shield flag refresh tag eye brain layers microphone list video database search code` or `icon=logo.svg` (an
  unknown name warns with the closest names). On a disc: `style: icon.disc=secondary` deck-wide
  (`icon.disc.shape=circle|rounded|square`, `icon.disc.size=0.8in`, `icon.color=` for the glyph),
  `{icon=gear disc=accent}` on one heading or `- icon=bolt disc=accent **T** text` in `@iconlist`, `disc=none`;
  the focal box's disc takes the accent. `conclusion.icon=refresh` = an icon on the conclusion bar.
- **Flowchart, org chart:** ` ```mermaid ` with `graph TD` / `graph LR`, `A[申請] --> B{承認?}`, `B -->|yes| C`.
  Node roles (boxes `{.store}` or mermaid `A[DB]:::store`): `.focal` (the one highlighted node) `.store`
  `.external` `.input` `.optional` (dashed) `.security`. At most 9 nodes, 12 arrows, labels of 14 characters.
- **Math:** ` ```math ` LaTeX → native equation. **Images:** `![what it shows](a.png)` (alt text required);
  `![alt](demo.mp4)` video/audio; ` ```svg ` inline SVG. Other fences are code.

## Tables and charts

Table: ` ```table ` fence with CSV (first row = header; quote cells with commas: `"1,240"`), or a GFM table.
Options on the fence or the line before: `{widths=3:1:1 align=lrr header=1 hcol=1 rowh=0.8in .zebra}` (one `align` letter
per column); `.gantt` draws filled period cells as bars; `hl=Metro,Kyoto` emphasises the rows whose first cell
matches, `hlcol=Q3` a column (highlight only what the takeaway names; an unexplained highlight reads as arbitrary). Merge: a lone `<` joins the cell to the left, `^` the cell above.

Chart fence kinds: `column bar line area pie doughnut scatter radar stacked-column stacked-bar waterfall` (waterfall: one row, `=` cell = total). CSV body:
first row = categories (first cell empty), then one row per series (name first). Options: `title="..."`
`labels=on|percent|off` `legend=bottom|right|top|none` `fmt="0.0"|"#,##0"|"0%"` `min=` `max=`
`colors=primary,accent,#888888` (names from `colors:` work) `gap=80` `marker=9` `size=14` (exact)
`labels=outside|inside|above|below` (`+name` on a pie) `labels.bold=on` `labels.color=` `size=16,14` (labels, axis)
`legend.size=` `overlap=-5` `step=200` `totals=off` `slice.line=bg` `axis=off`; one word per category
(`labels=above,below,above,above`) places each point's label; a one-series bar takes `colors=a,b,c,d` (one per bar); takeaway: `hl=Metro note="Metro: 40% of visits"` (`hl=` names a
category or a series). Numbers may be
`1,240`, `12%`, `▲3`; a decimal comma needs quotes (`"1,6"`). One value axis.

## Design tokens (header lines; `sizes:` / `style:` lines inside a slide change that slide only)

- `colors:` `bg fg primary accent surface border muted danger success` or any new name (`brand=#FF5A1F`).
  `primary` colours KPI numbers, badges, bars, charts and the title band.
- `eyebrow: section` = a small caps line above each title (the section name; `# T {eyebrow="Q3"}`).
- `fonts:` `heading body mono ea` (ea = Japanese/Chinese text) or `font="Yu Gothic"` for all three.
- `sizes:` pt per role: `title heading body lead conclusion caption footnote table code cover-title`; a trailing
  `!` (`heading=20!`) pins the size against automatic growth.
- `style:` `radius=14` `gap=12pt` `padding=12pt` `shadow="0 6 18 #00000055"` `card.fill=#141A2E` (`none` =
  no card; a `linear-gradient(...)` works) `title.band=primary|none`
  `heading.band=primary` `table.header.fill=primary`
  `palette=primary,accent,#FF5A1F` (chart series) `h1.letter-spacing=2pt` (any `selector.css-property`)
  `hero.fill=#FF5A1F` (your own class, used as `## X {.hero}`). Chrome: `top.bar=primary` `title.rule=secondary` `kpi.stripe=secondary` `kpi.label.size=20` `bullet=■` `lead.bold=on`
  `footer.color=muted` `steps-arrow.fill=a,b` `rows-num.fill=a,b` `heading.rule=accent` `title.rule2=accent` `cover.bar=teal|accent@edge`
  `cover.rule_w=6in cover.rule_pos=above|below` `cover.stripes=a@9in` `render.chevron_shape=pentagon,chevron`
  `table.num_pad=0.6in` `render.chart_grid=border`. A text look in one token:
  `kpi.label="20 bold primary"` `steps-card="24 bold center"` `heading=center` (size, bold, italic, left/center/right, colour).
- A ` ```css ` fence (header = whole deck, in a slide = that slide) styles `slide h1 h2 p li .lead
  .conclusion .footnote .box .kpi table th td tr code img .chart` and your `{.class}`: colours, gradients,
  borders, radius, shadows, fonts, spacing, `transform: rotate()`.
- A ` ```html ` fence under a title draws what syntax cannot (fishbone, kanban, journey map) as editable shapes,
  styled by kit classes: `.node` (`.tag` `<b>` `.sub`; roles `.focal` ...) `.board .col .badge .card .meta` `.legend`
  `.label` and SVG `.arrow` (`.primary .link .return`) `.bone`, heads `url(#arrow)`. Block 1180 x 490 px; text >= 20px.
- `@html` + one ` ```html ` fence = a slide written in HTML/CSS, converted to editable shapes (`var(--primary)`
  reads your tokens).

## Rules

- One message per slide (the `>` lead); at most 4 boxes × 6 bullets and 8 table rows, else split the slide.
- Set a position or size only where the default would not serve the slide: the layout fits text itself.
- Every image has alt text.
- A warning carries its fix after `->`: apply it to the named line only (`contrast`: paste the hint's colour;
  `overflow`: shorten or split).
