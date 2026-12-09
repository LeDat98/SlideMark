"""Wave 6 lane J text rules: key numbers never break and stay flat in wrapped paragraphs (J2), table header
cells never leave one character alone (J3), the lowest `@stairs` step keeps its bottom padding (J4)."""

from __future__ import annotations

from pptx import Presentation

from slidemark.build import build

WJ = "⁠"

VS = """theme: jp-business
lang: ja
sizes: body=16

# 価格改定の方針
@vs
## 価格
- 2027年10月からスタンダードプランを9,800円から10,800円へ
- 既存顧客は12か月間据え置き
## 割引と影響
- 年間契約の割引率を10%から15%へ拡大
- 解約率への影響は+0.2ptと想定し、サポート体制で吸収する
"""


def _runs(path):
    prs = Presentation(str(path))
    out = []
    for sh in prs.slides[0].shapes:
        if not sh.has_text_frame:
            continue
        for para in sh.text_frame.paragraphs:
            rs = list(para.runs)
            if any((r._r.get_or_add_rPr().get("bmk") == "ne") for r in rs):
                out.append(rs)
    return out


def test_emph_number_unit_cannot_break(tmp_path):
    build(VS, tmp_path / "a.pptx")
    paras = _runs(tmp_path / "a.pptx")
    assert paras
    texts = [r.text for rs in paras for r in rs if r._r.get_or_add_rPr().get("bmk") == "ne"]
    assert any("12" in t for t in texts)
    for t in texts:
        plain = t.replace(WJ, "")
        if any(ord(c) > 0x2E80 for c in plain):  # a CJK unit: every pair next to a CJK char is joined
            pairs = [(a, b) for a, b in zip(t, t[1:], strict=False)]
            assert all(WJ in pair or not any(ord(c) > 0x2E80 for c in pair) for pair in pairs), t


def test_emph_flat_when_wrapped_scaled_on_one_line(tmp_path):
    build(VS, tmp_path / "b.pptx")
    sizes = {}
    for rs in _runs(tmp_path / "b.pptx"):
        base = [r.font.size for r in rs if r._r.get_or_add_rPr().get("bmk") != "ne" and r.font.size]
        num = [r.font.size for r in rs if r._r.get_or_add_rPr().get("bmk") == "ne"]
        sizes["".join(r.text for r in rs)] = (max(base) if base else None, num[0])
    assert sizes
    for _t, (base, num) in sizes.items():
        assert base is None or num >= base  # bold + colour always; never smaller


def test_emph_wrap_scale_keeps_old_size(tmp_path):
    build("style: number.emph.wrap=scale\n" + VS, tmp_path / "c.pptx")
    for rs in _runs(tmp_path / "c.pptx"):
        base = [r.font.size for r in rs if r._r.get_or_add_rPr().get("bmk") != "ne" and r.font.size]
        num = [r.font.size for r in rs if r._r.get_or_add_rPr().get("bmk") == "ne"]
        if base:
            assert num[0] > max(base)


def test_flat_emph_unit():
    from slidemark.ir import Paragraph, Run, Style
    from slidemark.layout import measure

    p = Paragraph(
        runs=[
            Run(text="既存顧客の契約は"),
            Run(text="12か月間", bold=True, emph=1.3, emph_wrap=True),
            Run(text="据え置きとし、その後は個別に協議して決定する"),
        ]
    )
    st = Style(font_size=16)
    narrow = measure.flat_emph(p, st, 180.0, 16.0)
    wide = measure.flat_emph(p, st, 900.0, 16.0)
    assert [r.emph for r in narrow.runs] == [None, 1.0, None]  # wraps: bold + colour kept, size flat
    assert wide is p  # one line: the scaled number stays


TABLE = """theme: jp-business
lang: ja

# 競合との比較
```table {widths=6:1:1:1.4}
,月額,導入日数,サポート満足度
北斗クラウド,"9,800円",3日,92%
A社,"12,000円",10日,85%
```
"""


def test_table_header_never_leaves_one_character():
    from slidemark.layout import measure
    from slidemark.layout.tables import _orphan_need, column_widths, table_grid
    from slidemark.parser import parse
    from slidemark.units import EMU_PER_PT

    deck = parse(TABLE)
    (tbl,) = [e for e in deck.slides[0].elements if type(e).__name__ == "Table"]
    _n, ncols, anchors = table_grid(tbl)
    total = round(5.2 * 914400)
    widths = column_widths(tbl, ncols, anchors, total, 12.0)
    assert sum(widths) == total
    px = measure.cell_pad()[0]
    for r, c, cell in anchors:
        wpt = (widths[c] - 2 * px) / EMU_PER_PT
        assert _orphan_need(cell, r == 0, wpt, 12.0, None) == 0, (r, c, wpt)
    # the explicit 6:1:1:1.4 would have wrapped サポート満足度 and left 度 alone: the first column gave way
    from slidemark.layout.tables import _column_widths

    raw = _column_widths(tbl, ncols, anchors, total, 12.0)
    assert widths[0] < raw[0] and widths[3] > raw[3]


def test_table_header_odd_input_no_crash():
    from slidemark.layout.tables import column_widths, table_grid
    from slidemark.parser import parse

    for src in ("# t\n```table\n,\n```\n", "# t\n```table\na\n```\n"):
        deck = parse(src)
        for e in deck.slides[0].elements:
            if type(e).__name__ == "Table":
                _n, ncols, anchors = table_grid(e)
                column_widths(e, ncols, anchors, 914400, 12.0)


STAIRS = """theme: jp-business
lang: ja

# 四つの導入方法
@stairs dir=up
## プロンプト / API
複雑さ: 低。素早い試行と汎用的なタスクに向く。
## RAG
複雑さ: 中。社内文書に基づいて回答する。
## ファインチューニング
複雑さ: 高。特定の文体やタスクに合わせる。
## ゼロから学習
複雑さ: 非常に高い。大量のデータと予算がある場合のみ。
"""


def test_stairs_lowest_step_keeps_bottom_padding():
    from slidemark.layout import layout_slide, measure
    from slidemark.parser import parse
    from slidemark.units import EMU_PER_PT

    from .test_layout_l3_fill import EX, resolve_theme

    deck = parse(STAIRS)
    theme, _ = resolve_theme(deck.theme, EX)
    placed = layout_slide(deck.slides[0], deck, theme, 0)
    steps = sorted(
        (
            p
            for p in placed
            if str(getattr(p.element, "attrs", {}).get("shape_name", "")).startswith("Stairs")
        ),
        key=lambda p: p.h,
    )
    assert len(steps) == 4
    low = steps[0]
    pst = low.element.paragraphs[-1].style
    size = ((pst.font_size if pst else None) or low.style.font_size or 16) * low.font_scale
    pad = (float(str(low.style.padding).replace("pt", "")) if low.style.padding else 0) * EMU_PER_PT
    need = measure.paragraphs_height(low.element.paragraphs, low.w - 2 * pad, low.style, low.font_scale)
    assert need + 2 * pad + 0.5 * size * EMU_PER_PT <= low.h  # a line's worth of air under the text
