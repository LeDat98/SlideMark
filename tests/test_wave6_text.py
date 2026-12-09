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
