"""Light card groups alone on a slide are tiles (``layout.card_tiles``): the group fills the body and the
content of each card is centred with one offset per row (G-05); short one-column lists use two columns."""

from __future__ import annotations

from slidemark import parse
from slidemark.ir import Container, Placed, Shape, Text
from slidemark.layout.engine import layout_slide
from slidemark.layout.tiles import _ink
from slidemark.template import deck_theme

HEAD = "---\ntitle: t\nsizes: title=34 heading=20 body=16\n{style}footer: org\nnum: on\n---\n"
HEAD_JP = (
    "theme: jp-business\nlang: ja\nsizes: title=32 heading=18 body=16\n"
    "style: title.band=none layout.card_tiles_min=0\nfooter: 会社\nnum: on\n\n"
)
FILL = "layout.card_tiles_min=0"  # the tile geometry itself: cards reach the end of the body
GRID = (
    "\n# Many modes\n@2x2\n"
    "## Text {icon=list}\nWrite.\n## Image {icon=eye}\nDraw.\n"
    "## Audio {icon=microphone}\nHear.\n## Video {icon=video}\nWatch.\n"
)
UNEVEN = GRID.replace("Draw.", "Recognise, describe and draw pictures from a short prompt in many styles.")
BAR = GRID + "> The takeaway bar.\n"
VS = (
    "\n# Two eras\n@vs\n## Before\n- one word at a time\n- short memory\n"
    "## After\n- whole sentence\n- long memory\n> Bar.\n"
)
GRID_JP = (
    "\n# 価格\n@2x2\n## 時期 {icon=tag}\n- 2027年10月に改定する\n## 顧客 {icon=shield}\n- 据え置き\n"
    "## 契約 {icon=yen}\n- 割引率を拡大する方針です\n## 解約 {icon=warning}\n- 影響は小さい\n"
)
LIST5 = (
    "\n# Main\n@iconlist cols=1\n- icon=brain **A:** one\n- icon=layers **B:** two\n"
    "- icon=gear **C:** three\n- icon=globe **D:** four\n- icon=flag **E:** five\n"
)


def lay(body: str, style: str = "", head: str | None = None):
    style = f"{FILL} {style}".strip() if "card_tiles_min" not in style else style
    text = (head or HEAD.format(style=f"style: {style}\n")) + body
    deck = parse(text)
    theme, _ = deck_theme(deck, ".")
    return layout_slide(deck.slides[0], deck, theme, 0), theme


def cards(out: list[Placed]) -> list[Placed]:
    return [p for p in out if isinstance(p.element, Container)]


def inside(out: list[Placed], c: Placed) -> list[Placed]:
    return [
        p
        for p in out
        if p is not c
        and p.x >= c.x - 2
        and p.y >= c.y - 2
        and p.x + p.w <= c.x + c.w + 2
        and p.y + p.h <= c.y + c.h + 2
    ]


def strip_bottom(out: list[Placed], c: Placed) -> int:
    """Bottom of the header strip (a filled full-width band on the card's top edge), else the card top."""
    bands = [
        p
        for p in inside(out, c)
        if isinstance(p.element, (Shape, Text))
        and p.style.fill not in (None, "", "none")
        and p.w >= 0.85 * c.w
    ]
    return max((p.y + p.h for p in bands), default=c.y)


def content(out: list[Placed], c: Placed) -> list[Placed]:
    sb = strip_bottom(out, c)
    return [p for p in inside(out, c) if p.y + p.h / 2 > sb]


def span(out: list[Placed], c: Placed) -> tuple[int, int]:
    kids = content(out, c)
    return min(p.y for p in kids), max(p.y + _ink(p) for p in kids)


def rows_of(cs: list[Placed]) -> list[list[Placed]]:
    return [[c for c in cs if c.y == y] for y in sorted({c.y for c in cs})]


def test_cards_fill_the_body_and_content_is_centred():
    out, _ = lay(GRID)
    off, _ = lay(GRID, "layout.card_tiles=off")
    cs, cs_off = cards(out), cards(off)
    assert len(cs) == 4 and len(rows_of(cs)) == 2 and len({c.h for c in cs}) == 1
    assert max(c.y + c.h for c in cs) >= max(c.y + c.h for c in cs_off)
    assert min(c.y for c in cs) <= min(c.y for c in cs_off)
    for row in rows_of(cs):  # the tallest content of a row is centred: equal air above and below
        spans = {id(c): span(out, c) for c in row}
        k = max(row, key=lambda c: spans[id(c)][1] - spans[id(c)][0])
        lo, hi = spans[id(k)]
        assert abs((lo - k.y) - (k.y + k.h - hi)) < 0.05 * k.h


def test_one_offset_per_row_headings_on_one_line():
    out, _ = lay(UNEVEN)  # card 2 holds more text than card 1: the row still shares the heading line
    rows = rows_of(cards(out))
    assert len(rows) == 2
    for row in rows:
        tops = {
            min(p.y for p in inside(out, c) if isinstance(p.element, Text) and p.element.role == "heading")
            for c in row
        }
        assert len(tops) == 1
        starts = {span(out, c)[0] for c in row}
        assert len(starts) == 1  # the lighter card starts where the fuller one does


def test_token_top_is_the_old_geometry():
    top, _ = lay(GRID, "layout.card_content_valign=top")
    off, _ = lay(GRID, "layout.card_tiles=off")
    assert [(p.y, p.h) for p in top] == [(p.y, p.h) for p in off]
    tiles_, _ = lay(GRID)
    assert [(p.y, p.h) for p in tiles_] != [(p.y, p.h) for p in off]


def test_author_valign_keeps_its_place():
    body = GRID.replace("## Audio {icon=microphone}", "## Audio {icon=microphone valign=bottom}")
    out, _ = lay(body)
    cs = {
        c.element.title.paragraphs[0].plain if getattr(c.element, "title", None) else i: c
        for i, c in enumerate(cards(out))
    }
    assert len(cs) == 4
    audio = next(
        c
        for c in cards(out)
        if any(
            "Audio" in r.text
            for p in inside(out, c)
            if isinstance(p.element, Text)
            for q in p.element.paragraphs
            for r in q.runs
        )
    )
    other = next(c for c in cards(out) if c.y == audio.y and c is not audio)
    lo_a, hi_a = span(out, audio)
    lo_o, hi_o = span(out, other)
    assert audio.y + audio.h - hi_a < lo_a - audio.y  # bottom-anchored: less air under the content than above
    assert abs((lo_o - other.y) - (other.y + other.h - hi_o)) < 0.05 * other.h  # its neighbour is centred


def test_bar_follows_the_cards_by_one_gutter():
    out, _ = lay(BAR)
    bar = next(p for p in out if getattr(p.element, "role", None) == "conclusion")
    cs = cards(out)
    assert 0 <= bar.y - max(c.y + c.h for c in cs) < 0.05 * bar.y


def test_heading_strip_stays_at_the_card_top_cjk():
    out, _ = lay(GRID_JP, head=HEAD_JP)
    cs = cards(out)
    assert len(cs) == 4
    for c in cs:
        bands = [p for p in inside(out, c) if isinstance(p.element, Shape) and p.style.fill == "primary"]
        assert bands and min(p.y for p in bands) == c.y  # the strip sits on the card's top edge
        sb = strip_bottom(out, c)
        lo, hi = span(out, c)
        assert abs((lo - sb) - (c.y + c.h - hi)) < 0.06 * c.h  # the body under it is centred


def test_vs_cards_end_at_the_bar():
    out, _ = lay(VS)
    cs = cards(out)
    bar = next(p for p in out if getattr(p.element, "role", None) == "conclusion")
    assert len(cs) == 2 and cs[0].h == cs[1].h
    assert 0 <= bar.y - max(c.y + c.h for c in cs) < 0.06 * bar.y
    lo = [span(out, c) for c in cs]
    heads = {
        min(p.y for p in inside(out, c) if isinstance(p.element, Text) and p.element.role == "heading")
        for c in cs
    }
    assert len(heads) == 1 and lo


def test_dense_slide_is_left_alone():
    bullets = "".join(f"- point number {k} of this dense card with several words\n" for k in range(9))
    dense = "\n# Dense\n@3x2\n" + "".join(f"## Card {k}\n{bullets}" for k in range(6))
    on, _ = lay(dense)
    off, _ = lay(dense, "layout.card_tiles=off")
    assert [(p.x, p.y, p.w, p.h) for p in on] == [(p.x, p.y, p.w, p.h) for p in off]


def test_short_one_column_list_uses_two_columns_read_down():
    out, _ = lay(LIST5)
    items = [p for p in out if isinstance(p.element, Text) and p.element.role == "body"]
    xs = sorted({p.x for p in items})
    assert len(xs) == 2
    left = [p for p in items if p.x == xs[0]]
    right = [p for p in items if p.x == xs[1]]
    assert len(left) == 3 and len(right) == 2  # column-major: 1 2 3 | 4 5
    assert min(p.y for p in right) == min(p.y for p in left)


def test_row_order_and_keep_tokens():
    out, _ = lay(LIST5, "iconlist.order=row")
    items = [p for p in out if isinstance(p.element, Text) and p.element.role == "body"]
    assert len({p.x for p in items}) == 2
    assert [p.x for p in items][:2] != [items[0].x, items[0].x]  # item 2 is in the other column
    keep, _ = lay(LIST5, "iconlist.cols.short=keep")
    items = [p for p in keep if isinstance(p.element, Text) and p.element.role == "body"]
    assert len({p.x for p in items}) == 1


def test_three_short_items_are_centred_in_the_width():
    short = (
        "\n# Main\n@iconlist cols=1\n- icon=brain **A:** one\n- icon=layers **B:** two\n"
        "- icon=gear **C:** three\n"
    )
    out, _ = lay(short)
    items = [p for p in out if isinstance(p.element, Text) and p.element.role == "body"]
    left = min(p.x for p in items)
    right = max(p.x + p.w for p in items)
    assert left > 2_000_000 and abs(left - (12192000 - right)) < 100_000  # centred, margins equal


def test_a_boxed_card_stops_stretching_around_little_content():
    """`layout.card_tiles_min`: header-strip cards (`@vs`) with two short lines do not run down the whole
    body; the group is centred and keeps at least `card_group_min` of the body."""
    full, _ = lay(VS.replace("> Bar.\n", ""))
    capped, _ = lay(VS.replace("> Bar.\n", ""), style="layout.card_tiles_min=0.72")
    cf, cc = cards(full), cards(capped)
    assert len(cc) == 2 and cc[0].h == cc[1].h
    assert cc[0].h < cf[0].h  # shorter than the stretched tiles
    assert cc[0].h >= 0.7 * cf[0].h - 12700  # never under `card_group_min` (0.7) of the body
    assert cc[0].y > cf[0].y and cc[0].y + cc[0].h < cf[0].y + cf[0].h  # centred: air above and below
    for c in cc:  # the content is still inside its card
        lo, hi = span(capped, c)
        assert c.y <= lo and hi <= c.y + c.h


def test_the_stretch_cap_is_a_token_and_the_floor_follows_card_group_min():
    low, _ = lay(VS.replace("> Bar.\n", ""), style="layout.card_tiles_min=0.72 layout.card_group_min=0.5")
    high, _ = lay(VS.replace("> Bar.\n", ""), style="layout.card_tiles_min=0.72 layout.card_group_min=0.9")
    assert cards(low)[0].h < cards(high)[0].h


def test_cards_full_of_content_are_not_capped():
    body = (
        "\n# Two eras\n@vs\n## Before\n"
        + "".join(f"- point number {i} of the old way\n" for i in range(7))
        + "## After\n"
        + "".join(f"- point number {i} of the new way\n" for i in range(7))
    )
    full, _ = lay(body)
    capped, _ = lay(body, style="layout.card_tiles_min=0.72")
    assert [c.h for c in cards(full)] == [c.h for c in cards(capped)]


def test_stretch_cap_japanese_strip_cards():
    body = "\n# 価格改定\n@vs\n## 価格\n- 10,800円へ改定\n## 割引\n- 15%へ拡大\n"
    head_full = HEAD_JP
    head_cap = HEAD_JP.replace("layout.card_tiles_min=0", "layout.card_tiles_min=0.72")
    full, _ = lay(body, head=head_full)
    capped, _ = lay(body, head=head_cap)
    assert cards(capped)[0].h < cards(full)[0].h
    for c in cards(capped):
        assert strip_bottom(capped, c) > c.y  # the strip stays on the card's top edge
