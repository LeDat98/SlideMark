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


def lay(src: str, mode: str | None, **tokens):
    deck = parse(src)
    theme, _ = resolve_theme(deck.theme, EX)
    upd = dict(tokens)
    if mode is not None:
        upd["kpi_fill"] = mode
    if upd:
        theme = theme.model_copy(update={"layout": theme.layout.model_copy(update=upd)})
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


def test_token_default_is_open():
    assert LayoutTokens().kpi_fill == "open"


def test_default_equals_explicit_open_and_differs_from_off():
    a, b, off = lay(ROW, None), lay(ROW, "open"), lay(ROW, "off")
    box = lambda pl: [(p.x, p.y, p.w, p.h) for p in pl]  # noqa: E731
    assert box(a) == box(b)
    assert box(a) != box(off)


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
    placed = lay(ROW, "grow", kpi_fill_wrap=0)  # one row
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
    placed = lay(ROW, "open", kpi_fill_wrap=0)  # one row: 3 rules between 4 columns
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


# ---------------------------------------------------- the open default (two rows, label ratio)


def _kpis(n: int, label: str = "Label") -> str:
    return "".join(f"## {label} {i} {{.kpi}}\n{i}0%\n" for i in range(1, n + 1))


def _row_counts(placed) -> list[int]:
    cards = _cards(placed)
    return [sum(1 for c in cards if c.y == y) for y in sorted({c.y for c in cards})]


@pytest.mark.parametrize("tokens,expected", [({}, [2, 2]), ({"kpi_fill_wrap": 0}, [4])])
def test_four_lone_cards_take_two_rows_unless_wrap_is_off(tokens, expected):
    assert _row_counts(lay("theme: jp-business\n\n# t\n@kpi\n" + _kpis(4), None, **tokens)) == expected


def test_three_cards_stay_one_row():
    assert _row_counts(lay("theme: jp-business\n\n# t\n@kpi\n" + _kpis(3), None)) == [3]


def test_four_cards_with_a_list_under_them_stay_one_row():
    src = "theme: jp-business\n\n# t\n@kpi\n" + _kpis(4) + "@end\n- a point under the cards\n- another one\n"
    assert _row_counts(lay(src, None)) == [4]


def test_label_steps_down_before_the_number_on_a_short_row():
    src = "theme: jp-business\nsizes: body=16\n\n# t\n@kpi\n" + _kpis(3, "A much longer label here")
    src += "@end\n" + "".join(f"- point {i}\n" for i in range(10))  # a list shares the body: short card rows
    lt = LayoutTokens()
    placed = lay(src, "grow")
    v, labs = min(_vals(placed)), _labels(placed)
    strict = lay(src, "grow", kpi_label_ratio_min=0.6)  # ratio_min = ratio: the label never steps down
    assert max(_labels(strict)) > max(labs) + 0.01  # the label stepped down ...
    assert v > min(_vals(strict)) + 0.01  # ... so the number stays larger
    assert min(labs) >= lt.kpi_label_ratio_min * v - 0.01  # never below ratio_min x the number
    assert min(labs) >= lt.kpi_label_min_pt - 0.01


def test_open_block_text_is_judged_by_the_contrast_lint():
    from slidemark.lint import lint
    from slidemark.template import deck_theme

    src = (
        "theme: none\ncolors: bg=#FFFFFF fg=#1F2937 primary=#84CC16\nstyle: kpi.color=#84CC16\n\n# t\n@kpi\n"
    )
    deck = parse(src + _kpis(3))
    theme, _ = deck_theme(deck, ".")
    placed = [layout_slide(s, deck, theme, i) for i, s in enumerate(deck.slides)]
    assert all(c.style.fill == "transparent" for c in _cards(placed[0]))
    assert any(d.rule == "contrast" for d in lint(deck, placed, theme))


def test_cjk_two_by_two_has_two_rows_and_every_number_fits_its_column():
    src = (
        "theme: jp-business\nlang: ja\n\n# 市場\n@kpi\n"
        "## 国内市場規模 {.kpi}\n2.1兆円\n## 導入率 {.kpi}\n38%\n"
        "## 前年比成長率 {.kpi}\n+22%\n## 上位3社シェア {.kpi}\n41%\n"
    )
    placed = lay(src, None)
    assert _row_counts(placed) == [2, 2]
    for p in placed:
        if isinstance(p.element, Text) and p.element.role == "body" and _in_card(placed, p):
            para = p.element.paragraphs[0]
            pt = para.style.font_size * p.font_scale
            assert len(p.element.paragraphs) == 1
            assert len(para.plain) * pt * 1.0 <= p.w / 12700  # full-width ~ 1em per char fits on one line


def test_style_token_off_reaches_the_literal_field():
    from slidemark.template import deck_theme

    deck = parse("theme: jp-business\nstyle: layout.kpi_fill=off\n\n# t\n- a\n")
    theme, diags = deck_theme(deck, ".")
    assert theme.layout.kpi_fill == "off" and not diags
