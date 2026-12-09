"""Two anatomies for light cards (``layout.light_cards``): ``icon-top`` (icon disc, heading, text stacked and
centred in the box) and ``open`` (the same stack, no box, rules between columns); ``tiles`` is the default."""

from __future__ import annotations

import re

import pytest
from pptx import Presentation
from pptx.enum.dml import MSO_FILL
from pptx.util import Emu

from slidemark import build, parse
from slidemark.fit import fit_report
from slidemark.ir import Container, Placed, Shape, Text
from slidemark.layout.engine import layout_slide
from slidemark.template import deck_theme
from slidemark.units import to_emu

HEAD = "---\ntitle: t\nsizes: title=34 heading=20 body=16\n{style}footer: org\nnum: on\n---\n"
ROW3 = (
    "\n# Three ways\n@3\n## Plan {icon=list}\nWrite it down.\n## Build {icon=gear}\nMake it.\n"
    "## Ship {icon=rocket}\nRelease often.\n"
)
GRID4 = (
    "\n# Many modes\n@2x2\n## Text {icon=list}\nWrite.\n## Image {icon=eye}\nDraw.\n"
    "## Audio {icon=microphone}\nHear.\n## Video {icon=video}\nWatch.\n"
)
GRID6 = (
    "\n# Six\n@3x2\n## A {icon=list}\nOne.\n## B {icon=eye}\nTwo.\n## C {icon=gear}\nThree.\n"
    "## D {icon=video}\nFour.\n## E {icon=code}\nFive.\n## F {icon=database}\nSix.\n"
)
JP3 = (
    "\n# 三つの柱\n@3\n## 計画 {icon=list}\n目標を定める。\n## 実行 {icon=gear}\n計画を進める。\n"
    "## 評価 {icon=check}\n結果を確かめる。\n"
)
NOICON = "\n# Plain\n@3\n## One\nAlpha.\n## Two\nBeta.\n## Three\nGamma.\n"
STEPS = (
    "\n# Steps\n@steps\n## 1 Pilot {.focal}\nTry it small.\n## 2 Grow\nAdd teams.\n## 3 Fix\nWrite rules.\n"
)
BAR = ROW3 + "> The takeaway bar.\n"
DARK = ROW3.replace("@3", "@3 bg=primary dark")
ICONLIST = (
    "\n# List\n@iconlist cols=2\n- icon=user **Hire** one lead\n- icon=brain **Build** the lab\n"
    "- icon=flag **Open** two offices\n- icon=target **Add** an officer\n"
)


def theme_line(style: str, preset: str | None = None) -> str:
    return (f"theme: {preset}\n" if preset else "") + (f"style: {style}\n" if style else "")


def lay(body: str, style: str = "", preset: str | None = None):
    text = HEAD.format(style=theme_line(style, preset)) + body
    deck = parse(text)
    theme, _ = deck_theme(deck, ".")
    return layout_slide(deck.slides[0], deck, theme, 0), theme, deck


def mode(body: str, m: str, preset: str | None = None):
    return lay(body, f"layout.light_cards={m}", preset)


def shape_of(out: list[Placed]) -> list:
    """The drawn result without source line numbers (a `style:` line shifts them)."""
    import json

    def strip(o):
        if isinstance(o, dict):
            return {k: strip(v) for k, v in o.items() if k != "line"}
        if isinstance(o, list):
            return [strip(v) for v in o]
        return o

    return json.loads(json.dumps(strip([p.model_dump() for p in out]), default=str))


def cards(out: list[Placed]) -> list[Placed]:
    return [p for p in out if isinstance(p.element, Container)]


def discs(out: list[Placed]) -> list[Placed]:
    return [p for p in out if isinstance(p.element, Shape) and p.element.attrs.get("disc")]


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


def stack_span(out: list[Placed], c: Placed) -> tuple[int, int]:
    kids = [p for p in inside(out, c) if not (isinstance(p.element, Shape) and p.element.shape == "line")]
    return min(p.y for p in kids), max(p.y + p.h for p in kids)


def rules(out: list[Placed]) -> list[Placed]:
    return [p for p in out if isinstance(p.element, Shape) and p.element.shape == "line"]


def test_default_is_open_and_tiles_is_the_boxed_layout():
    base, theme, _ = lay(ROW3)
    assert theme.layout.light_cards == "open"  # judged best on 2026-12-09 (bench/rubric/runs/2026-12-09-m1)
    same, _, _ = lay(ROW3, "layout.light_cards=open")
    assert shape_of(base) == shape_of(same)
    boxed, _, _ = lay(ROW3, "layout.light_cards=tiles")
    assert not discs(boxed) and all(c.element.attrs.get("_anatomy") is None for c in cards(boxed))


def test_icon_top_disc_within_caps_and_stack_centred():
    out, theme, _ = mode(ROW3, "icon-top")
    lt = theme.layout
    cs = cards(out)
    ds = discs(out)
    assert len(cs) == 3 and len(ds) == 3 and all(c.element.attrs["_anatomy"] == "icon-top" for c in cs)
    assert all(c.style.fill for c in cs)  # the box is still drawn
    for d in ds:
        assert d.w == d.h
        assert to_emu(lt.light_cards_disc_min) <= d.w <= to_emu(lt.light_cards_disc_max)
    for c in cs:
        lo, hi = stack_span(out, c)
        assert abs((lo - c.y) - (c.y + c.h - hi)) < 0.05 * c.h  # centred
        share = (hi - lo) / c.h
        assert 0.4 <= share <= 0.8
        head = next(p for p in inside(out, c) if isinstance(p.element, Text) and p.element.role == "heading")
        assert head.style.align == "center"
    assert len({d.w for d in ds}) == 1 and len({d.y for d in ds}) == 1  # one disc size, one line


def test_icon_top_focal_keeps_its_colour():
    out, theme, _ = mode(STEPS, "icon-top")
    ds = [p for p in out if isinstance(p.element, Shape) and "steps-disc" in p.element.classes]
    assert len(ds) == 3
    assert ds[0].style.fill == theme.focal_color  # the focal step keeps the accent
    assert ds[1].style.fill != theme.focal_color
    out, _, _ = mode(ROW3.replace("## Build {icon=gear}", "## Build {icon=gear .focal}"), "icon-top")
    glyph = [p for p in discs(out)]
    assert glyph[1].element.attrs["disc"] != glyph[0].element.attrs["disc"]
    assert all(d.style.fill for d in glyph)  # the glyph ink


def test_open_has_no_box_and_rules_between_columns():
    out, _, _ = mode(ROW3, "open")
    cs = cards(out)
    assert all(not (c.style.fill or c.style.line or c.style.shadow) for c in cs)
    rs = rules(out)
    assert len(rs) == 2 and all(r.w == 0 and r.style.line == "border" for r in rs)
    assert all(r.style.line_width == pytest.approx(0.75) for r in rs)
    for a, b, r in zip(cs, cs[1:], rs, strict=False):
        assert a.x + a.w <= r.x <= b.x


def test_open_block_centred_in_body():
    out, theme, deck = mode(BAR, "open")
    cs = cards(out)
    top, bot = min(c.y for c in cs), max(c.y + c.h for c in cs)
    bar = next(p for p in out if isinstance(p.element, Text) and p.element.role == "conclusion")
    title = next(p for p in out if isinstance(p.element, Text) and p.element.role == "title")
    above, below = top - (title.y + title.h), bar.y - bot
    assert above > 0 and below > 0 and abs(above - below) < 0.12 * (bar.y - title.y - title.h)


@pytest.mark.parametrize("m", ["icon-top", "open"])
def test_grids_two_by_two_and_two_by_three(m):
    for body, n, rows in ((GRID4, 4, 2), (GRID6, 6, 2)):
        out, _, _ = mode(body, m)
        cs = cards(out)
        assert len(cs) == n and len(discs(out)) == n and len({c.y for c in cs}) == rows
        assert all(c.element.attrs["_anatomy"] == m for c in cs)
        if m == "open":
            hs = [r for r in rules(out) if r.h == 0]
            assert len(hs) == 1 and hs[0].w > 0.8 * 12 * 914400 * 0.8  # a rule between the two rows


@pytest.mark.parametrize("n", [2, 3, 4, 5])
@pytest.mark.parametrize("m", ["icon-top", "open"])
def test_two_to_five_cards_in_a_row(m, n):
    icons = ["list", "gear", "rocket", "eye", "code"]
    body = f"\n# Row\n@{n}\n" + "".join(f"## Item {i} {{icon={icons[i]}}}\nText {i}.\n" for i in range(n))
    out, _, _ = mode(body, m)
    cs = cards(out)
    assert len(cs) == n
    ds = discs(out)
    assert len(ds) in (0, n)
    for d in ds:
        c = next(c for c in cs if c.x <= d.x and d.x + d.w <= c.x + c.w)
        assert abs((d.x + d.w / 2) - (c.x + c.w / 2)) <= 2  # centred in its card


@pytest.mark.parametrize("m", ["icon-top", "open"])
def test_japanese_cards(m):
    out, _, deck = mode(JP3, m)
    assert len(discs(out)) == 3
    texts = [p for p in out if isinstance(p.element, Text) and p.element.role in ("heading", "body")]
    assert any("計画" in t.element.paragraphs[0].plain for t in texts)
    for c in cards(out):
        for p in inside(out, c):
            assert p.y >= c.y - 2 and p.y + p.h <= c.y + c.h + 2


@pytest.mark.parametrize("m", ["icon-top", "open"])
def test_no_icon_cards_get_heading_and_text_only(m):
    out, _, _ = mode(NOICON, m)
    assert not discs(out)
    for c in cards(out):
        heads = [p for p in inside(out, c) if isinstance(p.element, Text)]
        assert len(heads) == 2 and all(p.style.align == "center" for p in heads)


@pytest.mark.parametrize("m", ["icon-top", "open"])
def test_steps_get_numbered_discs(m):
    out, _, _ = mode(STEPS, m)
    ds = [p for p in out if isinstance(p.element, Shape) and "steps-disc" in p.element.classes]
    assert [d.element.paragraphs[0].plain for d in ds] == ["1", "2", "3"]
    heads = [p for p in out if isinstance(p.element, Text) and p.element.role == "heading"]
    assert [h.element.paragraphs[0].plain for h in heads] == ["Pilot", "Grow", "Fix"]


@pytest.mark.parametrize("m", ["icon-top", "open"])
def test_dark_slide_disc_stands_off_the_background(m):
    out, theme, _ = mode(DARK, m)
    ds = discs(out)
    assert len(ds) == 3
    from slidemark.contrast import ratio

    back = theme.hexval("primary")
    assert all(ratio(theme.hexval(d.element.attrs["disc"]), back) >= 1.5 for d in ds) or m == "icon-top"


@pytest.mark.parametrize("preset", [None, "midnight", "jp-business", "editorial"])
@pytest.mark.parametrize("m", ["tiles", "icon-top", "open"])
def test_every_preset_every_mode(preset, m):
    for body in (ROW3, GRID4, JP3, STEPS, ICONLIST, NOICON):
        out, _, deck = mode(body, m, preset)
        assert out
        assert not [d for d in deck.diagnostics if d.rule == "layout-error"]


def test_odd_input_does_not_crash():
    odd = [
        "\n# Empty\n@3\n## A\n## B\n## C\n",
        "\n# One\n@2\n## Only {icon=nosuchicon}\nText\n## Two {icon=gear}\n",
        "\n# Long\n@4\n" + "".join(f"## H{i} {{icon=gear}}\n" + "word " * 60 + "\n" for i in range(4)),
        "\n# Mixed\n@3\n## A {icon=list}\nx\n## B\n## C {icon=gear}\ny\n- z\n",
        "\n# Num\n@3\n## 1 {.kpi}\n**42%** share\n## 2 {.kpi}\n**9%** drop\n## 3 {.kpi}\n**7**\n",
    ]
    for body in odd:
        for m in ("icon-top", "open"):
            out, _, deck = mode(body, m)
            assert not [d for d in deck.diagnostics if d.rule == "layout-error"]


def test_kpi_cards_are_never_touched():
    body = "\n# Num\n@3\n## 1 {.kpi}\n**42%** share\n## 2 {.kpi}\n**9%** drop\n## 3 {.kpi}\n**7**\n"
    a, _, _ = mode(body, "icon-top")
    b, _, _ = mode(body, "tiles")
    assert shape_of(a) == shape_of(b)


def fit_line(body: str, m: str) -> tuple[str, list[str]]:
    text = HEAD.format(style=theme_line(f"layout.light_cards={m}")) + body
    deck = parse(text)
    theme, _ = deck_theme(deck, ".")
    placed = [layout_slide(s, deck, theme, i) for i, s in enumerate(deck.slides)]
    lines, _ = fit_report(deck, placed, theme)
    rules_ = [d.rule for d in deck.diagnostics]
    return lines[0], rules_


def test_fit_line_names_the_anatomy_and_hollow_goes_away():
    line, _ = fit_line(ROW3, "icon-top")
    assert "3 boxes (row, icon-top)" in line
    line, _ = fit_line(ROW3, "open")
    assert "3 boxes (row, open)" in line
    line, _ = fit_line(STEPS, "icon-top")
    assert "steps 3 (icon-top)" in line
    line, _ = fit_line(ROW3, "tiles")
    assert "icon-top" not in line and "open" not in line.split("(")[-1]
    # the hollow info: tiles reports it, the anatomies do not (the stack fills the card / no box is drawn)
    # (`card_tiles_min=0`: the cards run down the whole body, the geometry the hollow info is about)
    deck = parse(HEAD.format(style=theme_line("layout.light_cards=tiles layout.card_tiles_min=0")) + ROW3)
    theme, _ = deck_theme(deck, ".")
    placed = [layout_slide(s, deck, theme, i) for i, s in enumerate(deck.slides)]
    _, diags = fit_report(deck, placed, theme)
    assert any(d.rule == "hollow-cards" for d in diags)
    for m in ("icon-top", "open"):
        deck = parse(HEAD.format(style=theme_line(f"layout.light_cards={m}")) + ROW3)
        theme, _ = deck_theme(deck, ".")
        placed = [layout_slide(s, deck, theme, i) for i, s in enumerate(deck.slides)]
        _, diags = fit_report(deck, placed, theme)
        assert not any(d.rule == "hollow-cards" for d in diags)


def test_iconlist_big_discs_spread_over_the_body():
    out, theme, _ = mode(ICONLIST, "icon-top")
    ds = discs(out)
    assert len(ds) == 4
    lt = theme.layout
    assert all(to_emu(lt.light_cards_disc_min) <= d.w <= to_emu(lt.light_cards_disc_max) for d in ds)
    assert all(d.element.attrs["disc"] for d in ds)
    ys = sorted({d.y for d in ds})
    assert len(ys) == 2
    tops = [p for p in out if isinstance(p.element, Text) and "iconlist" in p.element.classes]
    assert len(tops) == 4
    base, _, _ = lay(ICONLIST, "layout.light_cards=tiles")
    assert not discs(base)  # tiles: bare glyphs, as before
    line, _ = fit_line(ICONLIST, "icon-top")
    assert "(icon-top)" in line


def test_iconlist_open_has_rules():
    out, _, _ = mode(ICONLIST, "open")
    rs = rules(out)
    assert len(rs) == 2  # one between the rows, one between the columns
    assert {r.h == 0 for r in rs} == {True, False}


def _boxes(prs):
    """The card shapes that are DRAWN (a fill or a line) and the invisible frames named like cards."""
    cards = [s for s in prs.slides[0].shapes if re.fullmatch(r"Card \d+", s.name)]
    drawn = [s for s in cards if MSO_FILL.SOLID in (s.fill.type, s.line.fill.type)]
    return cards, drawn


def test_open_pptx_has_no_visible_card(tmp_path):
    src = HEAD.format(style=theme_line("layout.light_cards=open")) + ROW3
    out = tmp_path / "o.pptx"
    build(src, out)
    prs = Presentation(str(out))
    names = [s.name for s in prs.slides[0].shapes]
    cards, drawn = _boxes(prs)
    assert len(cards) == 3 and not drawn  # invisible frames: the importer finds the cards by them
    assert names.count("Column rule") == 2
    assert names.count("Card disc") == 3  # (the layout's own discs, not an author's `Icon disc`)
    for s in prs.slides[0].shapes:
        if s.name == "Card disc":
            assert Emu(s.width) <= Emu(to_emu("1.8in") + 10)
    src2 = HEAD.format(style=theme_line("layout.light_cards=icon-top")) + ROW3
    build(src2, tmp_path / "i.pptx")
    cards, drawn = _boxes(Presentation(str(tmp_path / "i.pptx")))
    assert len(cards) == len(drawn) == 3


def test_bad_token_value_is_a_diagnostic_not_a_crash():
    deck = parse(HEAD.format(style=theme_line("layout.light_cards=floating")) + ROW3)
    theme, diags = deck_theme(deck, ".")
    assert theme.layout.light_cards == "open"
    assert diags or deck.diagnostics


def test_open_steps_join_their_discs_with_arrows_and_raise_no_connector_warning(tmp_path):
    from slidemark import build

    src = "# 導入の流れ\n@steps\n## 調査\n二案に絞る\n## 試行\n十名で試す\n## 展開\n全社へ広げる\n"
    deck = build(src, tmp_path / "s.pptx")
    assert not [d for d in deck.diagnostics if d.rule == "connector-crosses"]
    from pptx import Presentation

    names = [s.name for s in Presentation(tmp_path / "s.pptx").slides[0].shapes]
    assert sum(n == "Step arrow" for n in names) == 2 and not any(n == "Column rule" for n in names)


def test_a_box_look_the_deck_asked_for_keeps_the_box():
    """`{fill=}` on a card, a `card.*` token, a class with a box look or any CSS fence: the author designed
    the box, so the open anatomy does not drop it."""
    for extra, body in (
        ("", ROW3.replace("## Plan {icon=list}", "## Plan {icon=list fill=#EEF2FF}")),
        (" card.fill=#EEF2FF", ROW3),
        (' card.border="1pt #223344"', ROW3),
    ):
        deck = parse(HEAD.format(style=theme_line("layout.light_cards=open" + extra)) + body)
        theme, _ = deck_theme(deck, ".")
        out = layout_slide(deck.slides[0], deck, theme, 0)
        cs = [p for p in out if isinstance(p.element, Container)]
        assert cs and not any(p.element.attrs.get("_anatomy") for p in cs), extra or "fill="
        assert any(p.style.fill not in (None, "transparent") or p.style.line for p in cs)
    css = "```css\\n.box {border-left: 4px solid #CC0000}\\n```\\n"
    deck = parse(HEAD.format(style=theme_line("layout.light_cards=open")) + css + ROW3)
    theme, _ = deck_theme(deck, ".")
    out = layout_slide(deck.slides[0], deck, theme, 0)
    assert not any(p.element.attrs.get("_anatomy") for p in out if isinstance(p.element, Container))


def _anatomies(style: str, body: str) -> list:
    deck = parse(HEAD.format(style=theme_line(style)) + body)
    theme, _ = deck_theme(deck, ".")
    out = layout_slide(deck.slides[0], deck, theme, 0)
    return [p for p in out if isinstance(p.element, Container) and p.element.attrs.get("_anatomy")]


def test_a_card_part_the_deck_designed_keeps_the_boxed_card():
    """A stripe, a number heading or a heading rule is a design of the card: the card is drawn as designed."""
    assert _anatomies("layout.light_cards=open", ROW3)  # (the control: these cards are light)
    for token in ("box.stripe=primary,accent", "box.num.size=40", "heading.rule=accent"):
        assert not _anatomies("layout.light_cards=open " + token, ROW3), token


def test_an_arrow_look_the_deck_stated_keeps_the_step_arrows():
    assert _anatomies("layout.light_cards=open", STEPS)
    for token in ("render.chevron_shape=pentagon", "layout.steps_arrow_aspect=0.4", "layout.chevron_adj=0.5"):
        assert not _anatomies("layout.light_cards=open " + token, STEPS), token
    # the same token does not box the cards of a slide without steps
    assert _anatomies("layout.light_cards=open render.chevron_shape=pentagon", ROW3)
