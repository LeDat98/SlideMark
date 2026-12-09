"""Chart series / bar / slice contrast (WCAG 1.4.11), on by default: `render.chart_series_contrast` = 3."""

from __future__ import annotations

import re

import pytest

from slidemark import build
from slidemark.contrast import ratio
from slidemark.theme import get_theme

PALE = "#DDE3E7"


def _diags(tmp_path, md: str, fix: bool = False):
    """The warnings of the lint (`render.chart_series_fix=off`: the build repairs the colours by default)."""
    src = tmp_path / "d.md"
    src.write_text(md if fix else "style: render.chart_series_fix=off\n" + md, encoding="utf-8")
    r = build(src, tmp_path / "d.pptx")
    if fix:
        return [d for d in r.diagnostics if d.rule == "chart-colors"]
    return [d for d in r.diagnostics if d.rule == "contrast" and "non-text" in d.message]


def _hint_colors(hint: str) -> list[str]:
    return re.search(r"\{colors=([^}]*)\}", hint).group(1).split(",")


def test_default_is_on_for_every_preset():
    for name in ("default", "jp-business", "midnight", "editorial"):
        assert get_theme(name).render.chart_series_contrast == 3


@pytest.mark.parametrize("name", ["default", "jp-business", "midnight", "editorial"])
def test_preset_chart_series_pass_on_bg_and_surface(name):
    th = get_theme(name)
    for back in (th.hexval("bg"), th.hexval("surface")):
        for c in th.chart_palette():
            assert ratio("#" + c, back) >= 3.0, (name, c, back)


def test_pale_series_warns_by_default(tmp_path):
    md = "# Orders\n\n```column {colors=#14304A,#C9D3DA}\n,Q1,Q2\nA,1,2\nB,3,4\n```\n"
    hits = _diags(tmp_path, md)
    assert len(hits) == 1 and "series 'B'" in hits[0].message
    assert all(ratio(c, "#FFFFFF") >= 3.0 for c in _hint_colors(hits[0].hint))


def test_one_series_bars_are_judged_per_bar(tmp_path):
    md = "# Mix\n\n```column {colors=#14304A,#1F7A74,#DDE3E7}\n,A,B,C\nShare,5,4,3\n```\n"
    hits = _diags(tmp_path, md)
    assert len(hits) == 1 and "bar 'C'" in hits[0].message


def test_pie_slices_are_judged_on_the_page_and_the_hint_lists_all_colours(tmp_path):
    md = (
        "# Split\n\n```pie {labels=percent colors=#14304A,#1F7A74,#8FB8B5,#DDE3E7,#B9C4CB}\n"
        ",Share\nA,40\nB,25\nC,15\nその他,12\nD,8\n```\n"
    )
    hits = _diags(tmp_path, md)
    assert len(hits) == 1
    h = hits[0]
    assert "slice 'C'" in h.message and "(+2 more)" in h.message
    cols = _hint_colors(h.hint)
    assert len(cols) == 5 and cols[0] == "#14304A" and cols[1] == "#1F7A74"  # passing colours unchanged
    assert all(ratio(c, "#FFFFFF") >= 3.0 for c in cols)
    assert len(set(cols)) == 5
    assert "every colour passes 3:1" in h.hint


def test_repaired_colours_stay_distinguishable(tmp_path):
    md = "# Pale\n\n```pie {colors=#DDE3E7,#DFE5E9,#E1E7EB}\n,Share\nA,3\nB,2\nC,1\n```\n"
    cols = _hint_colors(_diags(tmp_path, md)[0].hint)
    rgb = [tuple(int(c[i : i + 2], 16) for i in (1, 3, 5)) for c in cols]
    for i in range(3):
        for j in range(i + 1, 3):
            assert sum((a - b) ** 2 for a, b in zip(rgb[i], rgb[j], strict=True)) ** 0.5 >= 20


def test_hl_colour_is_not_judged(tmp_path):
    md = "# Hl\n\n```column {hl=Q2 colors=#14304A}\n,A\nQ1,1\nQ2,3\n```\n"
    assert not _diags(tmp_path, md)


def test_zero_turns_it_off(tmp_path):
    md = (
        "style: render.chart_series_contrast=0\n\n# Orders\n\n"
        f"```column {{colors={PALE}}}\n,A\nQ1,1\nQ2,3\n```\n"
    )
    assert not _diags(tmp_path, md)


def test_a_deck_palette_beats_the_preset_chart_series(tmp_path):
    md = "style: palette=#DDE3E7,#C9D3DA\n\n# Orders\n\n```column\n,A,B\nQ1,1,2\nQ2,3,4\n```\n"
    hits = _diags(tmp_path, md)
    assert hits and "#DDE3E7" in hits[0].message  # the pale deck palette is the one linted


def test_by_default_the_build_draws_the_passing_colours_and_says_so_once(tmp_path):
    from pptx import Presentation

    md = "# Orders\n\n```column {colors=#14304A,#C9D3DA}\n,Q1,Q2\nA,1,2\nB,3,4\n```\n"
    hits = _diags(tmp_path, md, fix=True)
    assert len(hits) == 1 and hits[0].level == "info" and "drawn as" in hits[0].message
    src = tmp_path / "w.md"
    src.write_text(md, encoding="utf-8")
    deck = build(src, tmp_path / "w.pptx")
    assert not [d for d in deck.diagnostics if d.level == "warning" and d.rule == "contrast"]
    chart = next(s for s in Presentation(tmp_path / "w.pptx").slides[0].shapes if s.has_chart).chart
    fills = [str(p.format.fill.fore_color.rgb) for p in chart.plots[0].series]
    assert fills[0] == "14304A" and fills[1] != "C9D3DA" and ratio("#" + fills[1], "#FFFFFF") >= 3.0
