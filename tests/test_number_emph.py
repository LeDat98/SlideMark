# ruff: noqa: E501
"""Key number emphasis (`layout/numemph.py`): the one number of a short card / list / iconlist / rows item is drawn
big, bold and in the primary colour by default; derived at layout time, marked in the .pptx, read back as plain."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from pptx import Presentation

from slidemark.build import build, deck_theme
from slidemark.importer import import_pptx
from slidemark.layout import layout_slide, numemph
from slidemark.layout.numemph import EMPH_MARK, pick
from slidemark.parser import parse

ROOT = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------------- the tokenizer


@pytest.mark.parametrize(
    "text, want",
    [
        # Japanese
        ("クラウド会計の導入率は中小企業で38%", "38%"),
        ("人手不足を理由にITを導入した企業は前年比+22%", "+22%"),
        ("国内の市場は2026年の1.2兆円から2029年に2.1兆円へ", "2.1兆円"),
        ("2027年10月からスタンダードプランを9,800円から10,800円へ", "10,800円"),
        ("年間契約の割引率を10%から15%へ拡大", "15%"),
        ("既存顧客は12か月間据え置き", "12か月間"),
        ("AI開発室を新設、2027年度中に20名体制", "20名"),
        ("解約率への影響は+0.2ptと想定し、体制で吸収する", "+0.2pt"),
        ("投資枠150億円の承認", "150億円"),
        ("▲8%の減少", "▲8%"),
        ("3割が未導入", "3割"),
        ("競合上位3社のシェア合計は41%", "41%"),
        ("顧客の業務時間を年間1,000万時間削減する", "1,000万時間"),
        # English
        ("Cloud accounting reaches 38% of small firms", "38%"),
        ("Median build time is 19 minutes", "19 minutes"),
        ("Revenue grows from $4.8B to $6.1B", "$6.1B"),
        ("Churn goes from 4% to 6%", "6%"),
        ("Churn 4% → 6%", "6%"),
        # Vietnamese
        ("Doanh thu tăng 25% so với năm 2026", "25%"),
        ("Giảm từ 10% lên 15%", "15%"),
        ("Mỗi bước kéo dài khoảng 12 tháng", "12 tháng"),
    ],
)
def test_the_key_number_is_found(text, want):
    t = pick(text)
    assert t is not None and text[t.start : t.end] == want


@pytest.mark.parametrize(
    "text",
    [
        "2027年度の目標",  # a fiscal year
        "2026年3月に発足",  # a date
        "カスタマーサクセス部を営業本部から独立させ、2027年7月に発足",
        "Q3 2026 launch",
        "Launch in 2026",  # a bare year
        "Quý 3 năm 2026",
        "tháng 3/2026",
        "Step 2 of 3",  # step numbers
        "Top 3 priorities",
        "Phase 2",
        "Bước 2",
        "第3四半期の見通し",
        "執行役員にCS担当を1名追加",  # a count of one
        "3年で売上を2倍、営業利益率を20%へ",  # three numbers, no transition
        "Median build 38 s instead of 4 minutes",  # two numbers, no transition
        "Plans take 3 to 5 days and cost 10% or 12%",
        "ISO 27001 certified",
        "COVID-19 changed it",
        "The 2nd phase",
        "No numbers here",
        "EBITDA positive in month 15",  # an index, not a figure
        "Plans take 10-12 days",  # a range
        "Cut 3〜5 days",
    ],
)
def test_dates_ordinals_and_ambiguous_texts_are_left_alone(text):
    assert pick(text) is None


# --------------------------------------------------------------------------- the pass on a slide


def _placed(src: str, n: int = 1):
    deck = parse(src)
    theme, _ = deck_theme(deck, ".")
    return layout_slide(deck.slides[n], deck, theme, n), deck


def _emph(items) -> list[str]:
    out = []
    for p in items:
        for para in getattr(p.element, "paragraphs", None) or []:
            out += [r.text for r in para.runs if r.emph]
    return out


CARDS = "# Pricing\n@2x2\n" + "".join(
    f"## {h}\n- {t}\n"
    for h, t in (
        ("Churn", "Churn falls to 4.2% after the change"),
        ("Price", "The plan costs $12 per seat"),
        ("Term", "Existing customers keep it for 12 months"),
        ("Scope", "Support moves in-house"),
    )
)


def test_cards_get_their_number_as_a_run():
    items, _ = _placed("# Cover\n## sub\n\n" + CARDS, 1)
    assert _emph(items) == ["4.2%", "$12", "12 months"]


def test_the_emphasis_is_bold_scaled_and_primary():
    items, deck = _placed("# Cover\n## sub\n\n" + CARDS, 1)
    runs = [
        r for p in items for para in getattr(p.element, "paragraphs", []) or [] for r in para.runs if r.emph
    ]
    assert runs and all(r.bold and r.emph == 1.3 and r.color == "primary" for r in runs)


def test_an_iconlist_item_after_its_bold_label():
    src = (
        "# Cover\n## sub\n\n# 市場環境\n@iconlist cols=2 fill=surface\n"
        "- icon=chart **導入率** クラウド会計の導入率は中小企業で38%\n"
        "- icon=user **人手不足** 人手不足を理由にITを導入した企業は前年比+22%\n"
    )
    items, _ = _placed(src, 1)
    assert _emph(items) == ["38%", "+22%"]


def test_a_rows_bar_and_a_list_item():
    rows = "# Cover\n## sub\n\n# 依頼事項\n@rows\n1. 中期経営計画の承認\n2. 投資枠150億円の承認\n3. 価格改定（2027年10月実施）の承認\n"
    items, _ = _placed(rows, 1)
    assert _emph(items) == ["150億円"]  # the date and the step numbers are not figures
    lst = "# Cover\n## sub\n\n# Plan\n- Churn falls to 4.2%\n- Support moves in-house\n"
    items, _ = _placed(lst, 1)
    assert _emph(items) == ["4.2%"]


def test_a_transition_emphasises_the_last_number():
    items, _ = _placed(
        "# Cover\n## sub\n\n# 価格\n@2x2\n## A\n- 9,800円から10,800円へ\n## B\n- 既存顧客は12か月間据え置き\n",
        1,
    )
    assert _emph(items) == ["10,800円", "12か月間"]


# --------------------------------------------------------------------------- what is never touched

HEAD = "# Cover\n## sub\n\n"


def _none(body: str) -> bool:
    items, _ = _placed(HEAD + body, 1)
    return not _emph(items)


def test_author_styled_text_is_left_alone():
    base = "# Plan\n@2x2\n## A\n- {x}\n## B\n- Support moves in-house\n"
    assert not _none(base.replace("{x}", "Churn falls to 4.2%"))
    for styled in (
        "Churn falls to **4.2%**",  # bold on the number
        "Churn falls to ==4.2%==",  # a highlight
        "Churn falls to [4.2%]{color=red}",  # a coloured span
        "Churn falls to [4.2%]{size=28}",  # a sized span
        "Churn falls to 4.2% {color=red}",  # a styled item
    ):
        assert _none(base.replace("{x}", styled)), styled
    assert _none("# Plan\n@2x2\n## A {.hero}\n- Churn falls to 4.2%\n## B {.kpi}\n- 12 months\n")


def test_dates_titles_tables_and_dense_slides_are_left_alone():
    assert _none(
        "# Churn falls to 4.2% by 2027\n@2x2\n## A\n- Support moves in-house\n## B\n- Starts in 2027年度\n"
    )
    assert _none("# Plan\n> Churn falls to 4.2%\n```table\nA,B\nChurn 4.2%,12 months\n```\n")


def test_dense_decks_and_noemph_slides_are_left_alone():
    src = "density: dense\n\n" + HEAD + CARDS
    items, _ = _placed(src, 1)
    assert not _emph(items)
    items, _ = _placed(HEAD + CARDS.replace("@2x2", "@2x2 noemph"), 1)
    assert not _emph(items)


def test_other_forms_are_left_alone():
    steps = "# Plan\n@steps\n## 2027\n- Churn falls to 4.2%\n## 2028\n- Price is $12 per seat\n@end\n"
    assert _none(steps)
    kpi = "# Plan\n@kpi\n## Churn {.kpi}\n4.2%\n## Price {.kpi}\n$12\n"
    assert _none(kpi)


def test_more_than_the_item_limit_leaves_the_slide_alone():
    body = "# Plan\n" + "".join(f"- Churn falls to {n}.5%\n" for n in range(1, 8))
    assert _none(body)  # seven emphasised numbers are no emphasis
    ok = "# Plan\n" + "".join(f"- Churn falls to {n}.5%\n" for n in range(1, 7))
    items, _ = _placed(HEAD + ok, 1)
    assert len(_emph(items)) == 6


def test_a_long_item_is_left_alone():
    assert _none(
        "# Plan\n- " + "A long sentence about the plan " * 3 + "reaches 38%\n- Support moves in-house\n"
    )
    assert _none("# Plan\n- Churn falls to 4.2%. Support moves in-house as well\n- Support moves in-house\n")


# --------------------------------------------------------------------------- tokens


def test_the_tokens_move_the_defaults():
    items, _ = _placed("style: number.emph.scale=1.6 number.emph.color=accent\n" + HEAD + CARDS, 1)
    runs = [
        r for p in items for para in getattr(p.element, "paragraphs", []) or [] for r in para.runs if r.emph
    ]
    assert runs and all(r.emph == 1.6 and r.color == "accent" for r in runs)
    items, _ = _placed("style: number.emph.max_items=2\n" + HEAD + CARDS, 1)
    assert not _emph(items)  # three items > 2
    items, _ = _placed("style: number.emph.max_chars=20\n" + HEAD + CARDS, 1)
    assert not _emph(items)


def test_a_focal_box_uses_the_accent():
    src = CARDS.replace("## Churn\n", "## Churn {.focal}\n")
    items, _ = _placed(HEAD + src, 1)
    runs = [
        r for p in items for para in getattr(p.element, "paragraphs", []) or [] for r in para.runs if r.emph
    ]
    assert runs[0].color == "accent" and runs[1].color == "primary"


def test_off_is_the_old_output(tmp_path, monkeypatch):
    src = HEAD + CARDS
    build("style: number.emph=off\n" + src, tmp_path / "off.pptx")
    monkeypatch.setattr(numemph, "apply", lambda slide, deck, theme: slide)
    build(src, tmp_path / "old.pptx")

    def xml(p):
        prs = Presentation(str(p))
        return [s._element.xml for s in prs.slides]

    assert xml(tmp_path / "off.pptx") == xml(tmp_path / "old.pptx")


# --------------------------------------------------------------------------- the .pptx and the round trip


def test_the_pptx_run_is_bigger_bold_primary_and_marked(tmp_path):
    out = tmp_path / "d.pptx"
    build(
        "style: number.emph.wrap=scale\n" + HEAD + CARDS, out
    )  # (`flat`, the default, is in test_wave6_text)
    prs = Presentation(str(out))
    marked = []
    for sl in prs.slides:
        for sh in sl.shapes:
            if not sh.has_text_frame:
                continue
            for para in sh.text_frame.paragraphs:
                sizes = {r.font.size.pt for r in para.runs if r.font.size}
                for r in para.runs:
                    rpr = r._r.find("{http://schemas.openxmlformats.org/drawingml/2006/main}rPr")
                    if rpr is not None and rpr.get("bmk") == EMPH_MARK:
                        marked.append((r.text, r.font.bold, r.font.size.pt, min(sizes)))
    assert [m[0].replace("\u00a0", " ") for m in marked] == ["4.2%", "$12", "12 months"]
    for _t, bold, size, base in marked:
        assert bold and size == pytest.approx(base * 1.3, rel=0.02)


def test_the_importer_reads_the_derived_runs_back_as_plain_text(tmp_path):
    out = tmp_path / "d.pptx"
    build(HEAD + CARDS, out)
    text, _ = import_pptx(out, tmp_path)
    assert "4.2%" in text and "$12" in text
    assert "**4.2%**" not in text and "{size" not in text and "==4.2%==" not in text
    assert not re.search(r"\[[^\]]*(4\.2%|\$12|12 months)[^\]]*\]\{", text)


def test_a_rebuilt_import_has_the_same_emphasis(tmp_path):
    out = tmp_path / "d.pptx"
    build(HEAD + CARDS, out)
    text, _ = import_pptx(out, tmp_path)
    again = tmp_path / "again.pptx"
    build(text, again)

    def marked(p):
        n = 0
        for sl in Presentation(str(p)).slides:
            n += sl._element.xml.count(f'bmk="{EMPH_MARK}"')
        return n

    assert marked(out) == marked(again) == 3


def test_the_t4_board_deck_cards_carry_the_numbers():
    deck = parse((ROOT / "bench/lengthbench/t4/slidemark-dec09-1/deck.md").read_text(encoding="utf-8"))
    theme, _ = deck_theme(deck, ".")
    got = {}
    for n in (2, 7, 8):  # slides 3, 8, 9
        items = layout_slide(deck.slides[n], deck, theme, n)
        got[n + 1] = _emph(items)
    assert got[3] == ["2.1兆円", "38%", "+22%", "41%"]
    assert got[8] == ["10,800円", "12か月間", "15%", "+0.2pt"]
    assert got[9] == ["20名"]
