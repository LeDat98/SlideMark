"""The one focal box of a slide: `.focal` (or `.hero` on a plain card) takes `focal.color` (the accent)."""

from __future__ import annotations

import re

from pptx import Presentation

from slidemark import build

HEAD = (
    "colors: primary=#0B2A3C secondary=#1B8A8F accent=#CA790D surface=#EEF4F6\nstyle: icon.disc=secondary\n\n"
)
CARDS = "# T\n@3\n## A {icon=search}\n- one\n## B {icon=bolt %s}\n- two\n## C {icon=check}\n- three\n"
STEPS = "# T\n@steps\n## Explore %s\nPick two\n## Pilot\nTen users\n## Scale\nTrain all\n"


def _fill(shape) -> str | None:
    try:
        return str(shape.fill.fore_color.rgb)
    except Exception:
        return None


def _slide(tmp_path, src: str):
    deck = build(src, tmp_path / "f.pptx")
    return deck, Presentation(tmp_path / "f.pptx").slides[0]


def test_the_focal_card_gets_the_accent_disc_and_the_others_keep_theirs(tmp_path):
    for mark in (".focal", ".hero"):
        _deck, slide = _slide(tmp_path, HEAD + CARDS % mark)
        discs = [_fill(s) for s in slide.shapes if s.name.startswith("Icon disc")]
        assert sorted(discs) == ["1B8A8F", "1B8A8F", "CA790D"], (mark, discs)


def test_a_stated_disc_and_the_token_win(tmp_path):
    _deck, slide = _slide(tmp_path, HEAD + CARDS % ".focal disc=primary")
    assert "CA790D" not in [_fill(s) for s in slide.shapes if s.name.startswith("Icon disc")]
    off = HEAD.replace("icon.disc=secondary", "icon.disc=secondary focal.color=none")
    _deck, slide = _slide(tmp_path, off + CARDS % ".focal")
    assert "CA790D" not in [_fill(s) for s in slide.shapes if s.name.startswith("Icon disc")]


def test_a_hero_kpi_card_is_not_a_focal_card(tmp_path):
    src = HEAD + "# K\n## Revenue {.kpi .hero}\n12\nup\n## Churn {.kpi}\n3\ndown\n"
    _deck, slide = _slide(tmp_path, src)
    fills = {_fill(s) for s in slide.shapes if s.name.startswith("Card")}
    assert len(fills) == 1  # the hero KPI keeps the card fill of its neighbours (no focal tint)


def test_the_focal_step_has_a_solid_accent_arrow_with_readable_ink(tmp_path):
    boxed = HEAD.replace("style: ", "style: layout.light_cards=tiles ")  # the arrows over boxed cards
    deck, slide = _slide(tmp_path, boxed + STEPS % "{.focal}")
    arrows = sorted((s for s in slide.shapes if s.name.endswith("arrow")), key=lambda s: s.left)
    assert [_fill(a) for a in arrows] == ["CA790D", "0B2A3C", "0B2A3C"]
    assert not [d for d in deck.diagnostics if d.rule == "contrast"]


def test_the_focal_step_of_open_steps_has_the_accent_disc(tmp_path):
    _deck, slide = _slide(tmp_path, HEAD + STEPS % "{.focal}")
    discs = sorted((s for s in slide.shapes if re.fullmatch(r"Step \d+ arrow", s.name)), key=lambda s: s.left)
    assert [_fill(d) for d in discs] == ["CA790D", "0B2A3C", "0B2A3C"]
