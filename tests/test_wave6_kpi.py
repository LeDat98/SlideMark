"""`layout.kpi_fill` (off / grow / open): a KPI row or grid that is the main block uses the body; one number
size per role; a label is never larger than its number; a long label wraps instead of shrinking the number."""

from __future__ import annotations

import pytest

from slidemark.ir import Container, Shape, Text
from slidemark.layout import layout_slide
from slidemark.parser import parse
from slidemark.theme import LayoutTokens

from .test_layout_l3_fill import EX, resolve_theme

ROW = """theme: jp-business
lang: ja
sizes: body=16

# 市場環境
@kpi
## 国内の中小企業向けSaaS市場は2026年の1.2兆円から2029年に2.1兆円へ {.kpi .hero}
2.1兆円
1.2兆円（2026年）→ 2029年
## クラウド会計の導入率は中小企業で38% {.kpi}
38%
## 人手不足を理由にITを導入した企業は前年比+22% {.kpi}
+22%
## 競合上位3社のシェア合計は41% {.kpi}
41%
"""
LIST = """theme: jp-business
lang: ja
sizes: body=16

# 社長メッセージ
@noemph
> 3年で売上を2倍、営業利益率を20%へ
## 売上 {.kpi .hero}
2倍
## 営業利益率 {.kpi}
20%
## 業務時間削減 {.kpi}
年間1,000万時間
@end
- 顧客の業務時間を年間1,000万時間削減する
- 「現場が使い続けるSaaS」をつくる
"""
GRID = """theme: jp-business
lang: ja
sizes: body=16

# 数値目標
@kpi
## 売上高 {.kpi .hero}
420億円
## 営業利益率 {.kpi}
20%
## ARR {.kpi}
380億円
## 解約率 {.kpi}
年0.8%以下
## 有料顧客数 {.kpi}
48,000社
"""


def lay(src: str, mode: str | None):
    deck = parse(src)
    theme, _ = resolve_theme(deck.theme, EX)
    if mode is not None:
        theme = theme.model_copy(update={"layout": theme.layout.model_copy(update={"kpi_fill": mode})})
    return layout_slide(deck.slides[0], deck, theme, 0)


def _cards(placed):
    return [p for p in placed if isinstance(p.element, Container) and "kpi" in p.element.classes]


def _in_card(placed, p):
    return any(c.x <= p.x and p.x + p.w <= c.x + c.w + 2 and c.y <= p.y for c in _cards(placed))


def _vals(placed):
    return [
        p.element.paragraphs[0].style.font_size * p.font_scale
        for p in placed
        if isinstance(p.element, Text) and p.element.role == "body" and _in_card(placed, p)
    ]


def _labels(placed):
    return [
        (
            (p.element.paragraphs[0].style and p.element.paragraphs[0].style.font_size)
            or p.style.font_size
            or 11
        )
        * p.font_scale
        for p in placed
        if isinstance(p.element, Text) and p.element.role == "heading" and _in_card(placed, p)
    ]


def test_token_default_is_off():
    assert LayoutTokens().kpi_fill == "off"


def test_off_equals_default():
    a, b = lay(ROW, "off"), lay(ROW, None)
    assert [(p.x, p.y, p.w, p.h) for p in a] == [(p.x, p.y, p.w, p.h) for p in b]


@pytest.mark.parametrize("mode", ["grow", "open"])
def test_row_fills_body_one_size(mode):
    placed, off = lay(ROW, mode), lay(ROW, "off")
    assert min(_vals(placed)) >= min(_vals(off))
    vals = sorted(_vals(placed))
    assert max(vals[:3]) - min(vals[:3]) < 0.01  # the three non-hero numbers share one size
    assert vals[3] >= vals[0]
    assert min(vals) > 26  # grown from the 26pt base
    assert max(_labels(placed)) <= min(vals) + 0.01  # a number is never smaller than its label


def test_grow_cards_share_a_height_and_content_is_centred():
    placed = lay(ROW, "grow")
    cards = _cards(placed)
    assert len({(c.y, c.h) for c in cards}) == 1
    for c in cards:
        inner = [
            p
            for p in placed
            if isinstance(p.element, Text) and _in_card(placed, p) and c.x <= p.x < c.x + c.w
        ]
        top = min(p.y for p in inner) - c.y
        bottom = c.y + c.h - max(p.y + p.h for p in inner)
        assert abs(top - bottom) <= 2


def test_open_has_no_box_and_rules():
    placed = lay(ROW, "open")
    for c in _cards(placed):
        assert c.style.fill == "transparent" and not c.style.shadow
    rules = [
        p for p in placed if isinstance(p.element, Shape) and p.element.attrs.get("shape_name") == "rule"
    ]
    assert len(rules) == 3


def test_list_under_cards_shares_body():
    placed, off = lay(LIST, "grow"), lay(LIST, "off")
    cards = _cards(placed)
    vals = sorted(_vals(placed))
    assert vals[0] > min(_vals(off))  # no longer shrunk to 20pt
    assert max(_labels(placed)) <= vals[0] + 0.01
    lists = [
        p
        for p in placed
        if isinstance(p.element, Text) and p.element.role == "body" and not _in_card(placed, p)
    ]
    assert lists and all(p.y >= max(c.y + c.h for c in cards) for p in lists)


@pytest.mark.parametrize("mode", ["grow", "open"])
def test_grid_one_size(mode):
    placed = lay(GRID, mode)
    vals = sorted(_vals(placed))
    assert max(vals[:4]) - min(vals[:4]) < 0.01
    assert max(_labels(placed)) <= vals[0] + 0.01


@pytest.mark.parametrize("mode", ["off", "grow", "open"])
@pytest.mark.parametrize(
    "src", ["# t\n@kpi\n## a {.kpi}\n", "# t\n@kpi\n## a {.kpi}\n\n## b {.kpi}\n- x\n", "# t\n## a {.kpi}\n"]
)
def test_odd_input_no_crash(src, mode):
    lay(src, mode)
