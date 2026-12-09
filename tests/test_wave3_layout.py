"""Wave 3 layout fixes seen by blind judges: a short list beside a chart, a short last row of cards,
squeezed CJK text and orphan lines (``layout.beside_text``, ``layout.grid_last_row``, ``cjk_squeeze_max``)."""

from __future__ import annotations

from pathlib import Path

import pytest
from pptx import Presentation

from slidemark import build
from slidemark.ir import Paragraph, Run, Style
from slidemark.layout import jbreak, measure
from slidemark.theme import LayoutTokens

A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
CHART = "```bar {labels=on}\n,A,B,C\nx,3,5,4\n```\n"
DECK_CJK = "lang: ja\nfonts: heading=Meiryo body=Meiryo ea=Meiryo\n"


def _slide(tmp_path: Path, src: str, index: int = 0):
    out = tmp_path / "d.pptx"
    build(src, out)
    return Presentation(str(out)).slides[index]


def _text_shape(slide, needle: str):
    return next(sh for sh in slide.shapes if sh.has_text_frame and needle in sh.text_frame.text)


def _chart_shape(slide):
    return next(sh for sh in slide.shapes if sh.has_chart)


def _sizes(shape) -> set[float]:
    return {int(r._r.find(A + "rPr").get("sz")) / 100 for p in shape.text_frame.paragraphs for r in p.runs}


def _centre(shape) -> float:
    return shape.top + shape.height / 2


# ----------------------------------------------------------------------------------------------- D1


@pytest.mark.parametrize(
    "bullets",
    [
        ["Retail 31%", "Wholesale 24%"],
        ["Retail 31%", "Wholesale 24%", "Construction 18%", "Services 15%", "Other 12%"],
        ["製造業 31%", "卸・小売 24%", "建設・不動産 18%", "サービス業 15%", "その他 12%"],
    ],
    ids=["two-latin", "five-latin", "five-cjk"],
)
def test_short_list_beside_a_chart_grows_and_is_centred(tmp_path, bullets):
    src = DECK_CJK + "\n# Mix\n" + CHART + "".join(f"- {b}\n" for b in bullets)
    slide = _slide(tmp_path, src)
    txt, chart = _text_shape(slide, bullets[0]), _chart_shape(slide)
    assert max(_sizes(txt)) > 18  # body is 18 pt: it grew
    block = txt.text_frame  # the box is the block (not the figure's whole height)
    assert txt.height < chart.height * 0.85
    assert abs(_centre(txt) - _centre(chart)) < 0.03 * chart.height
    assert block.paragraphs


def test_chart_on_the_left_and_on_the_right(tmp_path):
    items = "- Alpha 31%\n- Beta 24%\n- Gamma 18%\n"
    for src in ("# T\n" + CHART + items, "# T\n" + items + CHART):
        slide = _slide(tmp_path, src)
        txt, chart = _text_shape(slide, "Alpha"), _chart_shape(slide)
        assert max(_sizes(txt)) > 18
        assert abs(_centre(txt) - _centre(chart)) < 0.03 * chart.height
        assert txt.left + txt.width <= chart.left or chart.left + chart.width <= txt.left


def test_eight_bullets_grow_less_but_stay_inside_the_figure(tmp_path):
    items = "".join(f"- Item number {k} with some words\n" for k in range(8))
    slide = _slide(tmp_path, "# T\n" + CHART + items)
    txt, chart = _text_shape(slide, "Item number 0"), _chart_shape(slide)
    assert txt.top >= chart.top - 1000 and txt.top + txt.height <= chart.top + chart.height + 1000


def test_pinned_size_never_grows(tmp_path):
    slide = _slide(tmp_path, "# T\n{size=16}\n- Alpha 31%\n- Beta 24%\n" + CHART)
    assert _sizes(_text_shape(slide, "Alpha")) == {16.0}  # the box size= is the author's: no growth
    src = "# T\n" + CHART + "- [Alpha 31%]{size=14}\n- [Beta 24%]{size=14}\n"
    slide = _slide(tmp_path, src)
    assert _sizes(_text_shape(slide, "Alpha")) == {14.0}


def test_beside_text_tokens(tmp_path):
    items = "- Alpha 31%\n- Beta 24%\n- Gamma 18%\n"
    top = _slide(tmp_path, "style: layout.beside_text_valign=top number.emph=off\n# T\n" + CHART + items)
    txt, chart = _text_shape(top, "Alpha"), _chart_shape(top)
    assert max(_sizes(txt)) > 18 and abs(txt.top - chart.top) < 0.03 * chart.height  # grows, stays on top
    off = _slide(tmp_path, "style: layout.beside_text=off number.emph=off\n# T\n" + CHART + items)
    txt, chart = _text_shape(off, "Alpha"), _chart_shape(off)
    assert max(_sizes(txt)) <= 18  # the old geometry: nominal size, the column as tall as the figure
    assert txt.height >= chart.height * 0.9


def test_beside_text_respects_the_growth_ceiling(tmp_path):
    items = "- Alpha 31%\n- Beta 24%\n"
    slide = _slide(tmp_path, "style: layout.grow_max=1.1 number.emph=off\n# T\n" + CHART + items)
    assert max(_sizes(_text_shape(slide, "Alpha"))) <= 18 * 1.1 + 0.01


# ----------------------------------------------------------------------------------------------- D2


def _rects(slide, names: list[str]):
    out = []
    for n in names:
        sh = _text_shape(slide, n)
        out.append(sh)
    return out


KPI5 = "# Goals\n@kpi\n" + "".join(
    f"## {n} {{.kpi}}\n{v}\n"
    for n, v in (("A", "420億円"), ("B", "20%"), ("C", "380億円"), ("D", "年0.8%以下"), ("E", "48,000社"))
)


def _card_boxes(slide):
    """Card rectangles (auto shapes with a fill that are wider than tall-ish)."""
    return sorted(
        (sh for sh in slide.shapes if sh.shape_type == 1 and sh.width > 1_000_000 and sh.height > 500_000),
        key=lambda s: (s.top, s.left),
    )


def test_short_last_row_of_five_cards_spans_the_row(tmp_path):
    slide = _slide(tmp_path, DECK_CJK + KPI5)
    cards = _card_boxes(slide)
    first = [c for c in cards if c.top == cards[0].top]
    last = [c for c in cards if c.top == cards[-1].top]
    assert len(cards) == 5 and len(first) == 3 and len(last) == 2
    assert last[0].left == first[0].left  # the last row starts at the left edge ...
    assert (
        abs((last[-1].left + last[-1].width) - (first[-1].left + first[-1].width)) < 2000
    )  # ... and ends at the right
    assert last[0].width > first[0].width * 1.3


def test_grid_last_row_left_keeps_the_old_geometry(tmp_path):
    slide = _slide(tmp_path, "style: layout.grid_last_row=left\n" + DECK_CJK + KPI5)
    cards = _card_boxes(slide)
    first = [c for c in cards if c.top == cards[0].top]
    last = [c for c in cards if c.top == cards[-1].top]
    assert abs(last[0].width - first[0].width) < 2000


def test_grid_last_row_centre(tmp_path):
    slide = _slide(tmp_path, "style: layout.grid_last_row=centre\n" + DECK_CJK + KPI5)
    cards = _card_boxes(slide)
    first = [c for c in cards if c.top == cards[0].top]
    last = [c for c in cards if c.top == cards[-1].top]
    left_gap = last[0].left - first[0].left
    right_gap = (first[-1].left + first[-1].width) - (last[-1].left + last[-1].width)
    assert abs(left_gap - right_gap) < 3000 and left_gap > 0
    assert abs(last[0].width - first[0].width) < 2000


def test_explicit_three_columns_keep_three_but_span_the_last_row(tmp_path):
    src = "# T\n@3\n" + "".join(f"## Card {k}\n- text {k}\n" for k in range(5))
    slide = _slide(tmp_path, src)
    heads = [_text_shape(slide, f"Card {k}") for k in range(5)]
    assert len({h.left for h in heads[:3]}) == 3
    assert heads[3].left == heads[0].left and heads[4].left > heads[1].left - 1


def test_four_kpi_cards_fit_one_row_when_the_numbers_stay_big(tmp_path):
    src = "# T\n@kpi\n" + "".join(
        f"## K{k} {{.kpi}}\n{v}\n" for k, v in enumerate(("12%", "34%", "56%", "78%", "90%"))
    )
    slide = _slide(tmp_path, "style: layout.kpi_fill=off\n" + src)
    cards = _card_boxes(slide)
    assert len(cards) == 5 and len({c.top for c in cards}) == 1  # short numbers: five across


# ----------------------------------------------------------------------------------------------- D3


@pytest.fixture
def tokens():
    measure.set_tokens(LayoutTokens())
    measure.set_default_font(None)
    yield
    measure.set_tokens(LayoutTokens())
    measure.set_default_font(None)


def test_default_squeeze_is_not_visible(tokens):
    tk = LayoutTokens()
    assert tk.cjk_squeeze_max <= 0.05  # a reader does not see 0.04 em
    assert tk.cjk_squeeze_near_max <= 0.1


def _para(text: str) -> Paragraph:
    return Paragraph(runs=[Run(text=text)])


def test_label_never_breaks_inside_a_katakana_word(tokens):
    # "在庫管理と請求書の自動照合をリリース" in a 296 pt label at 20.25 pt: the viewer breaks after "リ"
    p, st = _para("在庫管理と請求書の自動照合をリリース"), Style(font="Meiryo", font_size=20.25)
    sq = measure.paragraph_squeeze(p, st, 296, 20.25)
    plan = jbreak.plan_breaks(p, st, 296, 20.25, sq)
    assert plan is not None
    cuts, _ = plan
    (off,) = cuts[0]
    text = p.plain
    assert not (measure.is_katakana(text[off - 1]) and measure.is_katakana(text[off]))  # not リ / リース
    assert off in jbreak.phrase_cuts(text)
    assert off >= 5  # the second line is not a stub either: a balanced break exists


def test_balanced_break_instead_of_a_stub(tokens):
    p, st = _para("在庫管理と請求書の自動照合をリリース"), Style(font="Meiryo", font_size=20.25)
    plan = jbreak.plan_breaks(p, st, 296, 20.25, 0.0)
    assert plan is not None
    (off,) = plan[0][0]
    first, second = p.plain[:off], p.plain[off:]
    assert min(len(first), len(second)) >= 0.3 * len(p.plain)


def test_orphan_is_pulled_back_by_a_small_squeeze_only(tokens):
    p = _para("AIによる資金繰り予測を全プランに搭載")
    sq = measure.paragraph_squeeze(p, Style(font="Meiryo"), 355.2, 20.25)
    assert -0.04 * 20.25 - 1e-9 <= sq < 0  # invisible spacing: one line


def test_squeezed_text_in_the_pptx_stays_under_the_ceiling(tmp_path):
    out = tmp_path / "t.pptx"
    build(
        DECK_CJK
        + "\n# プロダクト計画\n@timeline dir=h marks=num\n## 2027年度\n在庫管理と請求書の自動照合をリリース\n"
        "## 2028年度\nAIによる資金繰り予測を全プランに搭載\n## 2029年度\n業種別テンプレートを30業種に拡大\n",
        out,
    )
    for slide in Presentation(str(out)).slides:
        for sh in slide.shapes:
            if not sh.has_text_frame:
                continue
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    spc = r._r.find(A + "rPr").get("spc")
                    if spc is not None:
                        size = int(r._r.find(A + "rPr").get("sz")) / 100
                        assert int(spc) / 100 >= -0.081 * size  # never beyond the near-full ceiling


def test_highlighted_table_row_does_not_squeeze_its_text(tmp_path):
    src = (
        DECK_CJK
        + "\n# リスク\n{hl=採用難}\n| リスク | 対策 |\n|-|-|\n| 大手の参入 | 業種特化機能で差別化 |\n"
        "| 採用難 | リファラル採用比率を40%へ、年収テーブル改定 |\n| 為替 | 複数クラウド契約で原価低減 |\n"
    )
    slide = _slide(tmp_path, src)
    tbl = next(sh for sh in slide.shapes if sh.has_table).table
    cell = tbl.cell(2, 1)
    for p in cell.text_frame.paragraphs:
        for r in p.runs:
            spc = r._r.find(A + "rPr").get("spc")
            size = int(r._r.find(A + "rPr").get("sz")) / 100
            assert spc is None or int(spc) / 100 >= -0.081 * size
