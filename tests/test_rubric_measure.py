"""bench/rubric/measure.py: facts of a .pptx for the gate KPIs (G-06 floors, G-09 contrast, G-12 defects),
the score.py rule that a measured pass only lifts a judge level, the campaign hook, and the editorial fixes
(chart series >= 3:1 on the paper, the `chart_series_contrast` lint)."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_AUTO_SIZE
from pptx.util import Inches, Pt

from slidemark import build
from slidemark.contrast import ratio

ROOT = Path(__file__).resolve().parent.parent
RUBRIC = ROOT / "bench" / "rubric"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"rubric_{name}", RUBRIC / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


M = _load("measure")
S = _load("score")
CAMP = _load("campaign")


def _deck(tmp_path: Path, *slides: list[dict], bg: str = "FFFFFF") -> Path:
    """One text box per dict: ``text``, ``size`` (pt), ``color`` (hex), optional ``name`` and ``box``."""
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    for boxes in slides:
        s = prs.slides.add_slide(prs.slide_layouts[6])
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = RGBColor.from_string(bg)
        for i, b in enumerate(boxes):
            x, y, w, h = b.get("box", (0.8, 0.6 + i * 1.2, 11.5, 0.9))
            tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
            tb.name = b.get("name", f"Box {i}")
            tb.text_frame.word_wrap = True
            tb.text_frame.auto_size = MSO_AUTO_SIZE.NONE
            r = tb.text_frame.paragraphs[0].add_run()
            r.text = b["text"]
            r.font.size = Pt(b.get("size", 18))
            r.font.color.rgb = RGBColor.from_string(b.get("color", "2D3142"))
    out = tmp_path / "d.pptx"
    prs.save(out)
    return out


def test_clean_slide_passes(tmp_path):
    res = M.measure_deck(_deck(tmp_path, [{"text": "Orders grew all year", "size": 18}]))
    assert res["slides"]["1"] == {"G-06": 3, "G-09": 3}
    assert "min body 18 pt (floor 14)" in res["facts"]["1"] and "min text contrast" in res["facts"]["1"]


def test_small_body_fails_g06(tmp_path):
    bad = _deck(tmp_path, [{"text": "A paragraph of running body text in nine points", "size": 9}])
    res = M.measure_deck(bad)
    assert res["slides"]["1"]["G-06"] == 1  # under 12 pt: a clear failure
    assert "min body 9 pt (floor 14)" in res["facts"]["1"]
    mid = _deck(tmp_path, [{"text": "Body text at thirteen points, a hair under the floor", "size": 13}])
    assert M.measure_deck(mid)["slides"]["1"]["G-06"] == 2  # borderline
    # a dense Japanese deck has a 10 pt floor
    ja = _deck(tmp_path, [{"text": "密度の高い日本語スライドの本文は十ポイント", "size": 10.5}])
    assert M.measure_deck(ja, dense_ja=True)["slides"]["1"]["G-06"] == 3
    assert M.measure_deck(ja)["slides"]["1"]["G-06"] == 1
    tiny_ja = _deck(tmp_path, [{"text": "密度の高い日本語スライドの本文は九ポイント", "size": 9}])
    assert M.measure_deck(tiny_ja, dense_ja=True)["slides"]["1"]["G-06"] == 1


def test_label_and_footnote_floors(tmp_path):
    ok = _deck(
        tmp_path,
        [
            {"text": "Source: internal", "size": 8, "name": "Footnote"},
            {"text": "A", "size": 8.5, "name": "Axis label"},
        ],
    )
    assert M.measure_deck(ok)["slides"]["1"]["G-06"] == 3
    low = _deck(tmp_path, [{"text": "Source: internal", "size": 6, "name": "Footnote"}])
    assert M.measure_deck(low)["slides"]["1"]["G-06"] == 1


def test_pale_text_fails_g09(tmp_path):
    pale = _deck(tmp_path, [{"text": "Faint grey sentence", "size": 18, "color": "C8C8C8"}])
    assert M.measure_deck(pale)["slides"]["1"]["G-09"] == 1  # about 1.7:1
    mid = _deck(tmp_path, [{"text": "Mid grey sentence", "size": 16, "color": "8A8A8A"}])
    res = M.measure_deck(mid)
    assert res["slides"]["1"]["G-09"] == 2  # 3.5:1 on white, under 4.5:1
    assert "min text contrast 3.5:1" in res["facts"]["1"]
    large = _deck(tmp_path, [{"text": "Large mid grey", "size": 24, "color": "8A8A8A"}])
    assert M.measure_deck(large)["slides"]["1"]["G-09"] == 3  # large text needs 3:1
    dark = _deck(tmp_path, [{"text": "Light text on dark paper", "size": 18, "color": "EEEEEE"}], bg="2D3142")
    assert M.measure_deck(dark)["slides"]["1"]["G-09"] == 3  # the slide background counts, not white


def test_text_over_a_shape_uses_that_fill(tmp_path):
    prs = Presentation()
    s = prs.slides.add_slide(prs.slide_layouts[6])
    card = s.shapes.add_shape(1, Inches(1), Inches(1), Inches(4), Inches(1.5))
    card.name = "Card"
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor.from_string("1F2937")
    card.line.fill.background()
    tf = card.text_frame
    r = tf.paragraphs[0].add_run()
    r.text = "Dark ink on a dark card"
    r.font.size = Pt(18)
    r.font.color.rgb = RGBColor.from_string("2D3142")  # fine on white, unreadable on the card
    out = tmp_path / "c.pptx"
    prs.save(out)
    assert M.measure_deck(out)["slides"]["1"]["G-09"] == 1


def test_overflow_and_off_slide_are_g12_defects(tmp_path):
    long = "A very long sentence that cannot fit into a tiny box. " * 6
    over = _deck(tmp_path, [{"text": long, "size": 18, "box": (1, 1, 2.5, 0.5)}])
    assert M.measure_deck(over)["slides"]["1"]["G-12"] == 1
    assert "overflows" in M.measure_deck(over)["facts"]["1"]
    off = _deck(tmp_path, [{"text": "Hanging off the right edge", "size": 18, "box": (12.5, 1, 3, 0.8)}])
    assert M.measure_deck(off)["slides"]["1"]["G-12"] == 1
    ok = _deck(tmp_path, [{"text": "Fits", "size": 18}])
    assert "G-12" not in M.measure_deck(ok)["slides"]["1"]  # no defect measured: nothing is claimed
    a = {"text": "Overlapping A", "size": 18, "box": (1, 1, 4, 1)}
    b = {"text": "Overlapping B", "size": 18, "box": (2, 1.2, 4, 1)}
    assert M.measure_deck(_deck(tmp_path, [a, b]))["slides"]["1"]["G-12"] == 1


def test_measured_pass_only_lifts_a_low_judge_level():
    assert S.measured_level(2, 3) == 3  # the judge was too hard: the floor is met
    assert S.measured_level(4, 3) == 4  # the pass never lowers a stronger judge level
    assert S.measured_level(4, 2) == 2  # a measured failure wins
    assert S.measured_level(None, 3) == 3
    assert S.measured_level(3, 1) == 1


def test_cli_writes_the_score_format(tmp_path):
    pp = _deck(tmp_path, [{"text": "Hello", "size": 18}])
    out = tmp_path / "measured-x.json"
    assert M.main([str(pp), "--deck", "x", "-o", str(out)]) == 0
    data = json.loads(out.read_text(encoding="utf-8"))
    assert set(data) == {"slides", "facts"} and data["slides"]["1"]["G-06"] == 3


def test_campaign_measures_a_deck_with_a_pptx_and_no_measured_file(tmp_path):
    pp = _deck(tmp_path, [{"text": "A paragraph of running body text in nine points", "size": 9}])
    (tmp_path / "demo.pptx").write_bytes(pp.read_bytes())
    run = {
        "deck": "demo",
        "slides": [
            {
                "slide": 1,
                "topic": "framing",
                "message": "m",
                "kpis": [{"id": "G-06", "level": 4, "evidence": []}],
            }
        ],
    }
    (tmp_path / "run1-demo.json").write_text(json.dumps(run), encoding="utf-8")
    CAMP.campaign(tmp_path)
    meas = json.loads((tmp_path / "measured-demo.json").read_text(encoding="utf-8"))
    assert meas["slides"]["1"]["G-06"] == 1
    assert "slide 1" in (tmp_path / "demo.md").read_text(encoding="utf-8")  # the facts reach the report
    # an existing measured file is never overwritten
    (tmp_path / "measured-demo.json").write_text('{"slides": {}, "facts": {}}', encoding="utf-8")
    CAMP.campaign(tmp_path)
    assert json.loads((tmp_path / "measured-demo.json").read_text(encoding="utf-8")) == {
        "slides": {},
        "facts": {},
    }


def test_example_27_measures_clean(tmp_path):
    out = tmp_path / "e27.pptx"
    build(ROOT / "examples" / "27-editorial.md", out)
    res = M.measure_deck(out)
    assert set(res["slides"]) == {"1", "2", "3", "4", "5", "6"}
    for n, lv in res["slides"].items():
        assert lv["G-09"] == 3, (n, res["facts"][n])  # text >= 4.5:1, series and marks >= 3:1
        assert "G-12" not in lv, (n, res["facts"][n])
    assert "chart series" in res["facts"]["4"]
    assert float(res["facts"]["4"].split("min non-text contrast ")[1].split(":")[0]) >= 3.0


# ---- Fix 5: editorial chart series


def test_editorial_chart_series_reach_3_to_1_on_the_paper():
    from slidemark.theme import get_theme

    th = get_theme("editorial")
    paper = th.hexval("bg")
    for c in th.chart_palette():
        assert ratio("#" + c, paper) >= 3.0, c


def _chart_md(theme: str, colors: str = "") -> str:
    head = f"theme: {theme}\n\n# Orders\n\n```column {{hl=Q2{colors}}}\n"
    return head + ",Orders,Refunds\nQ1,120,12\nQ2,150,14\n```\n"


def test_pale_series_lint_on_editorial(tmp_path):
    src = tmp_path / "d.md"
    src.write_text(_chart_md("editorial"), encoding="utf-8")
    r = build(src, tmp_path / "d.pptx")
    assert not [d for d in r.diagnostics if d.rule == "contrast"]  # the preset passes
    pale = _chart_md("editorial", " colors=#8794AB;#C2C9D6")  # the lint itself: the build's repair is off
    src.write_text("style: render.chart_series_fix=off\n" + pale, encoding="utf-8")
    r = build(src, tmp_path / "d.pptx")
    hits = [d for d in r.diagnostics if d.rule == "contrast" and "series" in d.message]
    assert hits and "non-text contrast" in hits[0].message
    new = hits[0].hint.split("{colors=")[1].split("}")[0].split(",")
    assert all(ratio(c, "#F5F5F5") >= 3.0 for c in new)  # the hint names passing colours


def test_lint_is_off_where_the_token_is_zero(tmp_path):
    src = tmp_path / "d.md"
    src.write_text(
        "style: render.chart_series_contrast=0\n\n" + _chart_md("default", " colors=#8794AB;#C2C9D6"),
        encoding="utf-8",
    )
    r = build(src, tmp_path / "d.pptx")
    assert not [d for d in r.diagnostics if d.rule == "contrast" and "series" in d.message]


def test_pale_pie_slice_is_measured_against_the_page(tmp_path):
    src = tmp_path / "d.md"
    src.write_text(
        "style: render.chart_series_fix=off\n\n"  # the measure must see the pale slice as written
        "# Split\n\n```pie {labels=percent colors=#14304A,#1F7A74,#DDE3E7}\n"
        ",Share\nA,50\nB,30\nその他,20\n```\n",
        encoding="utf-8",
    )
    out = tmp_path / "d.pptx"
    build(src, out)
    res = M.measure_deck(out)
    assert "chart slice 'その他'" in res["facts"]["1"]
    assert res["slides"]["1"]["G-09"] < 3


def test_an_icon_disc_is_a_container_not_a_mark(tmp_path):
    # a disc near the paper colour is fine when its icon reads on it (the glyph is the essential graphic)
    from slidemark import build

    src = (
        "style: icon.disc=#DCE3EA\n\n# Two ways\n@2\n"
        "## Fast {icon=bolt}\nShip weekly.\n## Safe {icon=check}\nReview each change.\n"
    )
    out = tmp_path / "i.pptx"
    build(src, out)
    res = M.measure_deck(out)
    assert "Icon disc" not in res["facts"]["1"].split("non-text")[-1] or res["slides"]["1"]["G-09"] >= 3


# --------------------------------------------------------------------------- G-05 empty space

LONE_TABLE = (
    "theme: editorial\nfooter: F\n\n# Gateway cost grew fastest\n\n"
    "| Service | Cost |\n|---|---|\n| Gateway | $4,200 |\n| Search | $2,900 |\n"
)
SPREAD = (
    "footer: F\n\n# History\n@timeline dir=h\n## 1956\nDartmouth\n## 1997\nDeep Blue\n## 2012\nAlexNet\n"
    "## 2017\nTransformer\n## 2022\nChatGPT\n"
)


def _space(tmp_path, src: str, sparse_ok: set[int] | None = None) -> dict:
    build(src, tmp_path / "s.pptx")
    return M.measure_deck(tmp_path / "s.pptx", sparse_ok=sparse_ok)


def test_a_lone_small_table_in_dead_space_is_measured_weak(tmp_path):
    res = _space(tmp_path, LONE_TABLE)
    assert res["slides"]["1"]["G-05"] <= 2 and "empty body" in res["facts"]["1"]


def test_content_that_spans_the_body_writes_no_g05(tmp_path):
    res = _space(tmp_path, SPREAD)
    assert "G-05" not in res["slides"].get("1", {}) and "empty body" in res["facts"]["1"]


def test_framing_and_statement_slides_are_not_measured_for_space(tmp_path):
    assert "G-05" not in _space(tmp_path, LONE_TABLE, sparse_ok={1})["slides"].get("1", {})
    hero = "footer: F\n\n# Margin\n\n[+6pt]{size=96}\n\nOperating margin from 12% to 18%\n"
    assert "G-05" not in _space(tmp_path, hero)["slides"].get("1", {})


def test_empty_bands_count_only_when_wide():
    assert M._empty([(0, 40), (45, 100)], 0, 100) == 0  # a 5% gutter is not dead space
    assert M._empty([(30, 60)], 0, 100) == pytest.approx(0.7)  # 30% above + 40% below


CHART_CARD = """theme: editorial
footer: F

# Orders grew all year
@3:2
```column {title="Orders per quarter (k)"}
,Q1,Q2,Q3,Q4
Orders,120,150,240,260
```
## Reading
- Growth came from repeat buyers
- Refunds fell from 10% to 6.5%
"""


def test_a_dead_quadrant_beside_a_chart_is_measured_weak(tmp_path):
    res = _space(tmp_path, CHART_CARD)
    assert res["slides"]["1"]["G-05"] == 2
    assert "empty block" in res["facts"]["1"] and "right" in res["facts"]["1"]


def test_a_takeaway_bar_instead_of_the_card_leaves_no_dead_quadrant(tmp_path):
    src = CHART_CARD.split("## Reading")[0].replace("@3:2", "@1") + "> Growth came from repeat buyers\n"
    res = _space(tmp_path, src)
    assert "G-05" not in res["slides"].get("1", {})


def test_a_thin_strip_and_a_centred_column_are_not_a_quadrant():
    from slidemark.fit import empty_rect

    region = (0, 0, 100, 100)
    assert M.RECT_MIN == 0.25 and M.RECT_SIDE == 0.25
    assert empty_rect([(0, 0, 90, 100)], region, M.RECT_SIDE, M.RECT_SIDE) is None
    assert empty_rect([(30, 0, 70, 100)], region, M.RECT_SIDE, M.RECT_SIDE) is None


# a top-anchored free text counts with the height of its text, not of its frame

LIST_CHART = (
    "footer: F\n\n# Revenue grew 32%\n{size=22}\n- APAC +48%\n- New customers: 1,240\n- Churn down to 2.1%\n"
    '```bar {title="Revenue"}\n,Q1,Q2,Q3\n2025,10,12,15\n2026,12,16,21\n```\n'
)


def test_a_short_top_anchored_list_beside_a_chart_is_a_dead_quadrant(tmp_path):
    res = _space(tmp_path, LIST_CHART)
    assert res["slides"]["1"]["G-05"] == 2
    assert "empty block" in res["facts"]["1"] and "bottom left" in res["facts"]["1"]


def test_a_list_centred_on_the_chart_keeps_its_cell(tmp_path):
    res = _space(tmp_path, LIST_CHART.replace("{size=22}\n", ""))  # layout.beside_text centres and grows it
    assert "G-05" not in res["slides"].get("1", {})


def test_only_a_plain_top_anchored_text_box_counts_with_its_text_height(tmp_path):
    build(LIST_CHART, tmp_path / "a.pptx")
    prs = Presentation(str(tmp_path / "a.pptx"))
    items: list = []
    M._flatten(prs.slides[0].shapes, items)
    box = next(i for i in items if i.name == "Text 1")
    x0, y0, x1, y1 = M._text_box(box, box.x, box.y, box.x + box.w, box.y + box.h)
    assert (x0, y0, x1) == (box.x, box.y, box.x + box.w) and y1 < box.y + box.h  # width kept, height = text
    card = next(i for i in items if i.name == "Text 1")
    card.sh.fill.solid()  # a fill keeps the box
    assert M._text_box(card, card.x, card.y, card.x + card.w, card.y + card.h)[3] == card.y + card.h


def test_the_drawn_paragraph_gap_is_read(tmp_path):
    build(LIST_CHART, tmp_path / "g.pptx")
    prs = Presentation(str(tmp_path / "g.pptx"))
    items: list = []
    M._flatten(prs.slides[0].shapes, items)
    box = next(i for i in items if i.name == "Text 1")
    tf = box.sh.text_frame
    plain = M._frame_text(box, tf)[0]
    tf.paragraphs[1].space_before = Pt(40)
    assert M._frame_text(box, tf)[0] > plain + 2 * 30 * 12700  # two gaps of 40 pt replace the token gap


# --------------------------------------------------------------------------- decks with unnamed shapes


def _foreign(tmp_path, build):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    build(slide)
    prs.save(tmp_path / "f.pptx")
    return M.measure_deck(tmp_path / "f.pptx")


def _box(slide, text, top, size, rgb=(0x22, 0x22, 0x22), height=0.4):
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(top), Inches(6), Inches(height))
    run = tb.text_frame.paragraphs[0].add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(*rgb)
    return tb


def test_an_unnamed_footer_line_and_page_number_are_footnotes_not_body(tmp_path):
    def build(slide):
        _box(slide, "Body text of the slide", 2.0, 18)
        _box(slide, "ACME Corp. board material", 7.0, 10)
        _box(slide, "7 / 15", 6.6, 10)

    res = _foreign(tmp_path, build)
    assert res["slides"]["1"]["G-06"] == 3 and "min footnote 10 pt" in res["facts"]["1"]
    assert "min body 18 pt" in res["facts"]["1"]


def test_a_small_line_in_the_body_is_still_body(tmp_path):
    res = _foreign(tmp_path, lambda slide: _box(slide, "Body text at ten points", 2.0, 10))
    assert res["slides"]["1"]["G-06"] == 1


def test_a_bullet_glyph_is_a_mark_and_large_text_has_a_borderline_band(tmp_path):
    def build(slide):
        _box(slide, "•", 2.0, 18, rgb=(0xF2, 0xA3, 0x3A))  # 2.1:1 on white: a mark under 3:1, not failed text
        _box(slide, "Readable body", 3.0, 18)

    res = _foreign(tmp_path, build)
    assert res["slides"]["1"]["G-09"] == 2 and "bullet glyph" in res["facts"]["1"]
    assert M._level_text(2.7, 28, False) == 2 and M._level_text(1.9, 28, False) == 1
    assert M._level_text(2.7, 12, False) == 1  # normal text keeps the 3:1 failure line
