"""`hollow-cards` warning: text cards whose content (icon, heading, text) fills too little of the card, and
the matching G-05 measure of the .pptx (``bench/rubric/measure.py``)."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

from slidemark import build
from slidemark.cli import _grouped
from slidemark.ir import Diagnostic

ROOT = Path(__file__).resolve().parent.parent

BODY = [
    ("Market size", "chart", "The SMB software market grows from 1.2T to 2.1T yen by 2029"),
    ("Accounting", "yen", "Cloud accounting reaches 38% of small firms"),
    ("Labour", "user", "Staff shortage drives 22% more IT adoption"),
    ("Rivals", "flag", "The top three hold 41% share"),
]
# boxed cards on purpose: the hollow measure is about boxes (`layout.light_cards=open` draws none)
HEAD = "style: layout.light_cards=tiles\n\n# Market\n> The market grows 1.75x in three years\n@2x2\n"
THIN = HEAD + "".join(f"## {h} {{icon={i}}}\n- {t}\n" for h, i, t in BODY)
FULL = HEAD + "".join(
    f"## {h} {{icon={i}}}\n- {t}\n- {t} (second reading)\n- {t} (third reading)\n- {t} (fourth reading)\n"
    for h, i, t in BODY
)


def _load(name: str):
    spec = importlib.util.spec_from_file_location(f"rubric_{name}", ROOT / "bench" / "rubric" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


M = _load("measure")


def _hollow(src: str, tmp_path):
    deck = build(src, tmp_path / "d.pptx")
    return [d for d in deck.diagnostics if d.rule == "hollow-cards"]


def test_thin_icon_cards_warn_with_the_share_and_a_one_line_hint(tmp_path):
    got = _hollow(THIN, tmp_path)
    assert len(got) == 1 and got[0].level == "info" and got[0].slide == 1
    assert got[0].message.startswith("the cards are ") and got[0].message.endswith("% full on average")
    assert 0 < int(got[0].message.split()[3].rstrip("%")) < 55
    assert "\n" not in got[0].hint and len(got[0].hint) <= 160
    assert "@iconlist" in got[0].hint and "bigger sizes do not fix it" in got[0].hint


def test_cards_with_enough_text_do_not_warn(tmp_path):
    assert not _hollow(FULL, tmp_path)


def test_the_token_turns_it_off_or_moves_the_threshold(tmp_path):
    assert not _hollow("style: layout.hollow_cards=0\n" + THIN, tmp_path)
    assert not _hollow("style: layout.hollow_cards=0.2\n" + THIN, tmp_path)


def test_number_cards_kpi_cards_and_figure_cards_are_exempt(tmp_path):
    num = HEAD + "".join(f"## {h} {{icon={i}}}\n[{n}%]{{size=32}}\n" for n, (h, i, _t) in enumerate(BODY, 10))
    assert not _hollow(num, tmp_path)
    kpi = "# Market\n@kpi defaults\n" + "".join(
        f"## {h} {{.kpi}}\n{n}%\n" for n, (h, _i, _t) in enumerate(BODY, 10)
    )
    assert not _hollow(kpi, tmp_path)
    chart = (
        "# Market\n@2\n## Trend\n```bar\n,Q1,Q2\nA,1,2\n```\n"
        "## Reading {icon=chart}\n- Short\n## Other {icon=yen}\n- Short\n"
    )
    assert not _hollow(chart, tmp_path)


def test_covers_sections_and_free_slides_are_exempt(tmp_path):
    assert not _hollow("# Cover\n## sub\n@cover\n", tmp_path)
    free = "# Free\n@free\n## A {x=1in y=2in w=3in h=3in}\nshort\n## B {x=5in y=2in w=3in h=3in}\nshort\n"
    assert not _hollow(free, tmp_path)


def test_several_slides_print_one_grouped_line():
    hint = "too little for cards"
    ds = [
        Diagnostic(
            level="warning",
            message=f"the cards are {p}% full on average",
            slide=s,
            rule="hollow-cards",
            hint=hint,
        )
        for s, p in ((3, 52), (8, 49))
    ]
    lines = _grouped(ds)
    assert len(lines) == 1 and lines[0].startswith("warning slides 3,8 hollow-cards:")
    assert "slide 3: the cards are 52% full" in lines[0] and "slide 8: the cards are 49% full" in lines[0]
    assert lines[0].endswith(f"-> {hint} (x2)") or hint in lines[0]


def test_the_pptx_measure_reads_the_same_cards(tmp_path):
    build(THIN, tmp_path / "thin.pptx")
    res = M.measure_deck(tmp_path / "thin.pptx")
    assert "hollow cards: mean fill" in res["facts"]["1"] and res["slides"]["1"]["G-05"] == 2
    build(FULL, tmp_path / "full.pptx")
    res = M.measure_deck(tmp_path / "full.pptx")
    assert "hollow cards: mean fill" in res["facts"]["1"] and "G-05" not in res["slides"].get("1", {})


def test_the_pptx_measure_skips_number_cards_and_framing_slides(tmp_path):
    num = HEAD + "".join(f"## {h} {{icon={i}}}\n[{n}%]{{size=32}}\n" for n, (h, i, _t) in enumerate(BODY, 10))
    build(num, tmp_path / "n.pptx")
    assert "hollow cards" not in M.measure_deck(tmp_path / "n.pptx")["facts"]["1"]
    build(THIN, tmp_path / "t.pptx")
    framing = M.measure_deck(tmp_path / "t.pptx", sparse_ok={1})
    assert "hollow cards" not in framing["facts"].get("1", "")


# calibration (2026-12-09, judges' lines on t4 slides 3, 8, 14): cards as a viewer sees them

WORDS = [  # no figures: the key-number emphasis would change the text size and with it the fill
    ("Market size", "chart", "The software market keeps growing"),
    ("Accounting", "yen", "Cloud accounting reaches small firms"),
    ("Labour", "user", "Staff shortage drives IT adoption"),
    ("Rivals", "flag", "A few players hold the share"),
]
ICONS = "style: layout.light_cards=tiles\n\n# Market\n@iconlist cols=2 fill=surface\n" + "".join(
    f"- icon={i} **{h}** {t}\n" for h, i, t in WORDS
)
# (`card_tiles=off`: the tiles pass grows this text until the cards are no longer hollow)
STRIP = (
    "theme: jp-business\nstyle: layout.card_tiles=off layout.light_cards=tiles\n\n# Pricing\n@2x2\n"
    + "".join(f"## {h} {{icon={i}}}\n- {t}\n" for h, i, t in WORDS)
)
STEPS = "style: layout.light_cards=tiles\n\n# Plan\n@steps\n" + "".join(
    f"## {h}\n- {t}\n" for h, _i, t in WORDS[:3]
)


def test_filled_iconlist_cards_are_judged_by_their_drawn_lines(tmp_path):
    """A centred text does not fill its frame: the frame of an `@iconlist` item is the card itself."""
    got = _hollow(ICONS, tmp_path)
    assert len(got) == 1 and "% full on average" in got[0].message
    assert not _hollow(ICONS.replace(" fill=surface", ""), tmp_path)  # no card drawn, nothing hollow


def test_a_header_strip_is_the_label_not_the_content(tmp_path):
    """Heading band + one line: the share is read under the band (the band used to count as content)."""
    got = _hollow(STRIP, tmp_path)
    assert got and 0 < int(got[0].message.split()[3].rstrip("%")) < 55


def test_steps_cards_with_one_short_bullet_are_hollow(tmp_path):
    got = _hollow(STEPS, tmp_path)
    assert len(got) == 1 and got[0].slide == 1


def test_a_big_heading_does_not_make_a_number_card(tmp_path):
    """The exemption reads the body text: a heading grown to 28 pt or more is not a number."""
    got = _hollow("style: sizes=heading=32\n" + THIN, tmp_path)
    assert got


def test_the_pptx_measure_agrees_on_iconlist_strip_and_steps_cards(tmp_path):
    for name, src in (("i", ICONS), ("s", STRIP), ("p", STEPS)):
        build(src, tmp_path / f"{name}.pptx")
        res = M.measure_deck(tmp_path / f"{name}.pptx")
        assert "hollow cards: mean fill" in res["facts"]["1"], name
        assert res["slides"]["1"].get("G-05") == 2, name
