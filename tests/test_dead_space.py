"""`dead-space` warning: one block floating in a large body (the rubric G-05 soft gate, same measure)."""

from __future__ import annotations

from slidemark import build
from slidemark.fit import _bands

TABLE = "| Service | Cost |\n|---|---|\n| Gateway | $4,200 |\n| Search | $2,900 |\n"
TABLE4 = TABLE + "| Orders DB | $6,800 |\n| Reports | $1,100 |\n"
CARDS = "## A\n- one\n## B\n- two\n## C\n- three\n"


def _dead(src: str, tmp_path) -> list:
    deck = build(src, tmp_path / "d.pptx")
    return [d for d in deck.diagnostics if d.rule == "dead-space"]


def test_a_lone_small_table_in_the_editorial_body_warns_with_a_content_hint(tmp_path):
    got = _dead("theme: editorial\n\n# Gateway cost grew fastest\n@1\n" + TABLE, tmp_path)
    assert len(got) == 1 and got[0].level == "warning" and "empty bands" in got[0].message
    assert "second block" in got[0].hint and "bigger sizes do not fix it" in got[0].hint


def test_a_second_block_from_the_same_content_clears_it(tmp_path):
    chart = (
        '```bar {title="Cost ($k)"}\n,Gateway,Search,Orders DB,Reports\nCost,4.2,2.9,6.8,1.1\n```\n'
        "> Gateway is the largest line\n"
    )
    assert not _dead("theme: editorial\n\n# Gateway cost grew fastest\n@3:2\n" + TABLE4 + chart, tmp_path)


def test_cards_with_a_table_under_them_are_not_dead_space(tmp_path):
    cards = "".join(
        f"## {h}\n- first point of {h}\n- second point of {h}\n- third point of {h}\n" for h in "ABC"
    )
    rows = "".join(f"| Line {i} | {h} | $1,{i}00 |\n" for i, h in enumerate("ABCD"))
    src = (
        "theme: editorial\n\n# Plan\n> lead\n@3\n"
        + cards
        + "@end\n| Line | Card | Cost |\n|---|---|---|\n"
        + rows
    )
    assert not _dead(src, tmp_path)
    assert _dead("theme: editorial\n\n# Plan\n> lead\n@3\n" + CARDS, tmp_path)  # the cards alone float


def test_covers_statements_and_the_token_are_exempt(tmp_path):
    assert not _dead("theme: editorial\n\n# Cover\n## sub\n@cover\n", tmp_path)
    assert not _dead("theme: editorial\n\n# Margin\n\n[+6pt]{size=96}\n\nfrom 12% to 18%\n", tmp_path)
    off = "theme: editorial\nstyle: layout.dead_space=0\n\n# Gateway\n@1\n" + TABLE
    assert not _dead(off, tmp_path)


def test_only_wide_bands_count():
    assert _bands([(0, 40), (45, 100)], 0, 100, 0.1) == 0  # a 5% gutter is not dead space
    assert abs(_bands([(30, 60)], 0, 100, 0.1) - 0.7) < 1e-9  # 30% above + 40% below


# --- the empty block (dead quadrant): the largest empty rectangle of the body ---

REGION = (0, 0, 100, 100)
CHART_CARD = """theme: editorial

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


def test_empty_rect_finds_the_quadrant_exactly():
    from slidemark.fit import empty_rect

    boxes = [(0, 0, 60, 100), (60, 0, 100, 30)]  # chart on the left, a card top right
    share, rect = empty_rect(boxes, REGION, 0.25, 0.25) or (0, None)
    assert share == 0.28 and rect == (60, 30, 100, 100)  # 40 x 70


def test_empty_rect_skips_bands_and_thin_strips():
    from slidemark.fit import empty_rect

    assert empty_rect([(0, 0, 100, 40)], REGION, 0.25, 0.25) is None  # a full-width band: dead_share's
    assert empty_rect([(0, 0, 30, 100), (70, 0, 100, 100)], REGION, 0.25, 0.25) is None  # a centred column
    assert empty_rect([(0, 0, 90, 100)], REGION, 0.25, 0.25) is None  # a thin strip at the right
    assert empty_rect([(0, 0, 100, 100)], REGION, 0.25, 0.25) is None  # nothing empty


def test_a_chart_with_a_small_card_beside_it_warns_about_the_empty_block(tmp_path):
    got = _dead(CHART_CARD, tmp_path)
    assert len(got) == 1 and got[0].level == "warning"
    assert "empty block beside the content" in got[0].message and "right" in got[0].message
    assert "second block" in got[0].hint


def test_a_takeaway_bar_in_place_of_the_card_clears_it(tmp_path):
    src = CHART_CARD.split("## Reading")[0].replace("@3:2", "@1") + "> Growth came from repeat buyers\n"
    assert not _dead(src, tmp_path)


def test_a_tall_figure_centred_with_side_space_is_not_an_empty_block(tmp_path):
    three = "## Desirable\nPeople want it\n## Feasible\nWe can build it\n## Viable\nBusiness sustains\n"
    assert not _dead("theme: editorial\n\n# Build what is wanted\n@venn\n" + three, tmp_path)
    two = "## Strategy\nWhere to play\n## Execution\nWho does what\n> Ships: a plan to run\n"
    assert not _dead("theme: editorial\n\n# Strategy meets execution\n@venn\n" + two, tmp_path)


def test_the_empty_block_token_turns_it_off(tmp_path):
    assert not _dead("style: layout.dead_rect=0\n" + CHART_CARD, tmp_path)
    assert not _dead("style: layout.dead_rect=0.6\n" + CHART_CARD, tmp_path)
