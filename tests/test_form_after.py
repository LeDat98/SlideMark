"""Text after a form's boxes (``## `` boxes, ``@end``, then a list or a paragraph) sits under the form
instead of switching the form off (``<form>-skipped`` cost authors a rebuild), and ``- item {.focal}`` in an
ordinary list marks that item instead of printing the mark."""

from __future__ import annotations

import pytest
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st
from pptx import Presentation

from slidemark import build, parse
from slidemark.ir import Container, Text
from slidemark.layout.engine import layout_slide
from slidemark.template import deck_theme

HEAD = "theme: none\nfonts: heading=Arial body=Arial\nsizes: title=32 body=16\n{style}\n"
VS = (
    "# Price\n@vs\n## Now\n- Plan 9,800\n- Discount 10%\n## From October\n- Plan 10,800\n- Discount 15%\n"
    "@end\n- Existing customers keep the price for 12 months\n- Churn impact +0.2pt\n"
)
VS_JA = (
    "# 価格改定の方針\n@vs\n## 現行\n- スタンダードプラン 9,800円\n"
    "## 2027年10月から\n- スタンダードプラン 10,800円\n"
    "@end\n- 既存顧客は12か月間据え置き\n- 解約率への影響は+0.2ptと想定\n"
)
TIMELINE = "# Plan\n@timeline\n## 2026\nPilot\n## 2027\nScale\n@end\nOne sentence about the plan.\n"


def lay(body: str, style: str = ""):
    deck = parse(HEAD.format(style=f"style: {style}" if style else "") + body)
    theme, _ = deck_theme(deck, ".")
    out = layout_slide(deck.slides[0], deck, theme, 0)
    return deck, out


def skipped(deck) -> list:
    return [d for d in deck.diagnostics if d.rule and d.rule.endswith("-skipped")]


def after_text(out: list, start: str):
    return next(
        p for p in out if isinstance(p.element, Text) and p.element.paragraphs[0].plain.startswith(start)
    )


@pytest.mark.parametrize(
    "body,start",
    [(VS, "Existing"), (VS_JA, "既存顧客"), (TIMELINE, "One sentence")],
    ids=["vs", "ja", "timeline"],
)
def test_text_after_the_boxes_sits_under_the_form_without_a_warning(body, start):
    deck, out = lay(body)
    assert not skipped(deck)
    after = after_text(out, start)
    rest = [p for p in out if p is not after and p.element.attrs.get("shape_name") != "Title"]
    drawn = [p for p in rest if not (isinstance(p.element, Text) and p.element.role == "title")]
    assert drawn
    for p in drawn:
        if isinstance(p.element, Container):
            assert p.y + p.h <= after.y  # the form's cards end above the text
    assert after.y > min(p.y for p in drawn)


def test_vs_keeps_its_badge_and_the_list_is_bigger_than_body_size():
    _, out = lay(VS)
    assert any(getattr(p.element, "attrs", {}).get("shape_name") == "VS badge" for p in out)
    assert after_text(out, "Existing").style.font_size == pytest.approx(16 * 1.25)
    _, out2 = lay(VS, style="layout.form_after_grow=1")
    assert after_text(out2, "Existing").style.font_size == pytest.approx(16)


def test_text_that_would_take_most_of_the_body_switches_the_form_off_and_says_so():
    long = VS + "".join(f"- another line of text number {i}\n" for i in range(7))
    deck, _ = lay(long)
    got = [d for d in deck.diagnostics if d.rule == "vs-skipped"]
    assert got and got[0].hint and "ordinary blocks" in got[0].hint
    deck, _ = lay(long, style="layout.form_after_max=0.95")  # the share is a token
    assert not [d for d in deck.diagnostics if d.rule == "vs-skipped"]


def test_a_table_after_the_boxes_still_skips_the_form():
    deck, _ = lay("# T\n@vs\n## A\n- a\n## B\n- b\n@end\n| x | y |\n|---|---|\n| 1 | 2 |\n")
    assert [d for d in deck.diagnostics if d.rule == "vs-skipped"]


def test_rendered_pptx_holds_the_form_and_the_text(tmp_path):
    out = tmp_path / "d.pptx"
    res = build(HEAD.format(style="") + VS_JA, out)
    assert not [d for d in res.diagnostics if d.rule and d.rule.endswith("-skipped")]
    shapes = list(Presentation(out).slides[0].shapes)
    texts = [s.text_frame.text for s in shapes if s.has_text_frame]
    assert any("既存顧客は" in t for t in texts)
    assert any(s.name == "VS badge" for s in shapes)


def test_focal_on_a_list_item_marks_the_item_and_leaves_no_mark_text():
    deck = parse(HEAD.format(style="") + "# T\n- one\n- two {.focal}\n- 三つ目 {.focal}\n")
    paras = deck.slides[0].elements[0].paragraphs
    assert [p.plain for p in paras] == ["one", "two", "三つ目"]
    assert paras[0].style is None
    assert paras[1].style.color == "accent" and paras[1].style.bold
    deck = parse(HEAD.format(style="") + "# T\n## Box\n- a {.focal}\n- b\n")
    inner = [p for c in deck.slides[0].elements for t in c.children for p in getattr(t, "paragraphs", [])]
    assert [p.plain for p in inner if p.marker] == ["a", "b"]


def test_diagram_forms_keep_reading_their_own_item_marks():
    deck = parse(
        HEAD.format(style="") + "# A\n@arch\n## Tier\n- [API] Gateway {.focal}\n## Data\n- DB {.store}\n"
    )
    plain = [
        p.plain for c in deck.slides[0].elements for t in c.children for p in getattr(t, "paragraphs", [])
    ]
    assert "[API] Gateway {.focal}" in plain  # `@arch` parses the role itself


@settings(max_examples=40, deadline=None, suppress_health_check=[HealthCheck.too_slow])
@given(st.text(alphabet="ab -#{}.@\n一二三", max_size=60))
def test_odd_text_after_a_form_never_raises(tail):
    deck, out = lay("# T\n@vs\n## A\n- a\n## B\n- b\n@end\n" + tail)
    assert isinstance(out, list)
