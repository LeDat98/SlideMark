"""`layout.kpi_fill=open` (the default) draws lone `.kpi` cards without a box, but a box look the deck asked
for (a token, `{fill=}`, a class with a box look, CSS) is the author's design: the box stays (as grow)."""

from __future__ import annotations

import pytest

from slidemark import parse
from slidemark.ir import Container
from slidemark.layout import layout_slide
from slidemark.template import deck_theme

HEAD = (
    "theme: none\n"
    "colors: bg=#FFFFFF fg=#222B36 primary=#142B4D accent=#E09F1F border=#C9D2DE surface=#F1F4F8\n"
)
KPIS = (
    "\n# Three numbers carry the quarter\n"
    "## 売上 {.kpi}\n120億円\n前年比 +12%\n"
    "## 利益 {.kpi}\n18億円\n営業利益率 15%\n"
    "## 顧客 {.kpi}\n4,200社\n解約率 1.2%\n"
)
CSS = "\n```css\n.kpi { background: #F1F4F8; border: 1px solid #C9D2DE }\n```\n"


def cards(text: str):
    deck = parse(text)
    theme, _ = deck_theme(deck, ".")
    out = layout_slide(deck.slides[0], deck, theme, 0)
    found = [p for p in out if isinstance(p.element, Container) and "kpi" in p.element.classes]
    assert len(found) == 3
    return deck, found


def drawn(p) -> bool:
    return (p.style.fill or "transparent") not in ("transparent", "none")


def test_open_default_draws_no_box():
    _, found = cards(HEAD + KPIS)
    assert not any(drawn(p) for p in found)


@pytest.mark.parametrize(
    "style",
    [
        "style: classes.kpi.fill=surface classes.kpi.line=border\n",
        "style: classes.card.fill=surface\n",
        "style: card.line=border\n",
    ],
)
def test_a_box_token_keeps_the_kpi_box(style):
    deck, found = cards(HEAD + style + KPIS)
    assert all(drawn(p) or p.style.line not in (None, "transparent") for p in found)
    assert not [d for d in deck.diagnostics if d.level == "error"]


def test_css_on_the_kpi_keeps_the_box():
    _, found = cards(HEAD + KPIS + CSS)
    assert all(drawn(p) for p in found)


def test_a_fill_on_one_card_keeps_the_boxes():
    text = HEAD + KPIS.replace("## 利益 {.kpi}", "## 利益 {.kpi fill=surface}")
    _, found = cards(text)
    assert drawn(found[1])


def test_kept_boxes_use_the_body_like_grow():
    _, boxed = cards(HEAD + "style: classes.kpi.fill=surface\n" + KPIS)
    _, grow = cards(HEAD + "style: classes.kpi.fill=surface layout.kpi_fill=grow\n" + KPIS)
    assert [(p.y, p.h) for p in boxed] == [(p.y, p.h) for p in grow]


def test_a_text_token_of_the_kpi_class_is_not_a_box_look():
    _, found = cards(HEAD + "style: classes.kpi.font_size=40\n" + KPIS)
    assert not any(drawn(p) for p in found)


def test_a_hero_card_keeps_four_kpis_in_one_row():
    four = KPIS + "## 拠点 {.kpi}\n12か所\n国内\n"
    deck = parse(HEAD + four)
    theme, _ = deck_theme(deck, ".")
    out = layout_slide(deck.slides[0], deck, theme, 0)
    ys = {p.y for p in out if isinstance(p.element, Container) and "kpi" in p.element.classes}
    assert len(ys) == 2  # four equal cards: two rows
    deck = parse(HEAD + four.replace("## 売上 {.kpi}", "## 売上 {.kpi .hero}"))
    out = layout_slide(deck.slides[0], deck, theme, 0)
    found = [p for p in out if isinstance(p.element, Container) and "kpi" in p.element.classes]
    assert len({p.y for p in found}) == 1  # the hero takes its wide column in one row
    hero = next(p for p in found if "hero" in p.element.classes)
    assert hero.w > max(p.w for p in found if p is not hero)


def test_a_box_token_inside_one_slide_keeps_the_box_on_that_slide_only():
    first = KPIS.replace("\n# Three numbers carry the quarter\n", "\n# One\n\nstyle: kpi.fill=surface\n")
    deck = parse(HEAD + first + KPIS)
    theme, _ = deck_theme(deck, ".")
    shown = []
    for i, slide in enumerate(deck.slides):
        out = layout_slide(slide, deck, theme, i)
        kpis = [p for p in out if isinstance(p.element, Container) and "kpi" in p.element.classes]
        shown.append(any(drawn(p) for p in kpis))
    assert shown == [True, False]
