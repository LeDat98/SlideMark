# ruff: noqa: E501
"""Open light cards, open `@steps` / `@iconlist` and open / grown KPI rows import back as their source.

The layout draws these anatomies from little: no card box (an invisible `Card N` frame stays), a disc and rules
it derived, a centred stack, a bigger heading, a grown number. None of that may come back as content or as an
attribute: the same `##` boxes, their headings, `icon=` only where the source said it, the `@` form, and a second
import of the rebuilt deck equal to the first."""

from __future__ import annotations

import re

import pytest
from pptx import Presentation
from pptx.enum.dml import MSO_FILL

from slidemark.build import build
from slidemark.importer import import_pptx

VI3 = "# Giám sát\n@3\n## Có giám sát {icon=check}\nMỗi bước có người duyệt\n## Tự động {icon=bolt}\nChạy theo lịch\n## Báo cáo {icon=chart}\nGửi mỗi tuần\n"
VI3_MIXED = "# Giám sát\n@3\n## A {icon=check}\nmột\n## B {icon=bolt}\nhai\n## C\nba\n"
GRID6 = "# Sáu việc\n@3x2\n" + "".join(
    f"## {h}{i}\n{t}\n"
    for h, i, t in (
        ("A", " {icon=check}", "một dòng"),
        ("B", "", "hai dòng"),
        ("C", "", "ba dòng"),
        ("D", " {icon=star}", "bốn dòng"),
        ("E", "", "năm dòng"),
        ("F", "", "sáu dòng"),
    )
)
CHURN = "# Pricing\n@2x2\n" + "".join(
    f"## {h}\n- {t}\n"
    for h, t in (
        ("Churn", "Churn falls to 4.2%"),
        ("Price", "The plan costs $12"),
        ("Term", "Kept for 12 months"),
        ("Scope", "Support in-house"),
    )
)
JP3 = "# 三つの強み\n@3\n## 監視あり {icon=check}\n各工程で承認します\n## 自動化 {icon=bolt}\nスケジュール実行\n## 報告\n毎週送信します\n"
DARK = "# Tối\n@3 bg=primary dark\n## A {icon=check}\nmột dòng\n## B {icon=bolt}\nhai dòng\n## C\nba dòng\n"
STEPS = "# Quy trình\n@steps\n## Thu thập\nGom dữ liệu\n## Phân tích\nChạy mô hình\n## Báo cáo\nGửi kết quả\n"
STEPS_ICON = "# Quy trình\n@steps\n## Thu thập {icon=check}\nGom\n## Phân tích {icon=bolt}\nChạy\n## Báo cáo {icon=chart}\nGửi\n"
STEPS_DARK = "# Tối\n@steps bg=primary dark\n## Một\nGom\n## Hai\nChạy\n## Ba\nGửi\n"
STEPS_JP = "# 手順\n@steps\n## 収集\nデータを集める\n## 分析\nモデルを実行\n## 報告\n結果を送る\n"
ICONLIST = "# Lợi ích\n@iconlist cols=2\n- {icon=check} Nhanh hơn\n- {icon=bolt} Rẻ hơn\n- {icon=star} An toàn\n- {icon=chart} Rõ ràng\n"
ICONLIST_JP = "# 利点\n@iconlist cols=2\n- {icon=check} 速い\n- {icon=bolt} 安い\n- {icon=star} 安全\n- {icon=chart} 明確\n"

_KPIS = (
    ("Tăng trưởng", "120%"),
    ("Churn", "4.2%"),
    ("Khách hàng", "38"),
    ("Đối tác", "9"),
    ("Quốc gia", "77"),
)


def kpi(n: int, hero: bool = False, jp: bool = False) -> str:
    rows = (
        (("前年比", "120%"), ("解約率", "4.2%"), ("新規顧客", "38社"), ("提携先", "9社"), ("拠点", "77"))
        if jp
        else _KPIS
    )
    return "# KPI\n@kpi\n" + "".join(
        f"## {lab}{' {.hero}' if hero and i == 0 else ''}\n{val}\n" for i, (lab, val) in enumerate(rows[:n])
    )


def style(src: str, **tokens: str) -> str:
    return "---\nstyle: " + " ".join(f"{k}={v}" for k, v in tokens.items()) + "\n---\n" + src


def _roundtrip(src: str, tmp_path):
    a, b = tmp_path / "a.pptx", tmp_path / "b.pptx"
    build(src, a)
    text, _ = import_pptx(a, tmp_path)
    build(text, b)
    again, _ = import_pptx(b, tmp_path)
    return text, again


def _body(text: str) -> list[str]:
    """The content lines: no front matter, no `@` line, no `.kpi` mark (the form says it)."""
    lines = text.split("\n")
    if lines and lines[0] == "---":
        lines = lines[lines.index("---", 1) + 1 :]
    out = []
    for ln in lines:
        if not ln.strip() or ln.startswith(("@", "style:", "lang:", "colors:")):
            continue
        ln = re.sub(r"\{([^{}]*)\}\s*$", lambda m: _attrs(m.group(1)), ln).rstrip()
        out.append(ln)
    return out


def _attrs(inner: str) -> str:
    toks = [t for t in inner.split() if t != ".kpi"]
    return " {" + " ".join(toks) + "}" if toks else ""


def _at(text: str) -> str:
    return next((ln for ln in text.split("\n") if ln.startswith("@")), "").lstrip("@")


CASES = {
    "icon cards (vi)": VI3,
    "icon cards, one without icon": VI3_MIXED,
    "grid 3x2": GRID6,
    "text cards 2x2": CHURN,
    "icon cards (ja)": JP3,
    "icon cards on a dark slide": DARK,
    "steps": STEPS,
    "steps with icons": STEPS_ICON,
    "steps on a dark slide": STEPS_DARK,
    "steps (ja)": STEPS_JP,
    "iconlist": ICONLIST,
    "iconlist (ja)": ICONLIST_JP,
}


@pytest.mark.parametrize("mode", ["open", "icon-top"])
@pytest.mark.parametrize("name", list(CASES))
def test_light_anatomies_import_as_their_source(name, mode, tmp_path):
    src = CASES[name]
    text, again = _roundtrip(style(src, **{"layout.light_cards": mode}), tmp_path)
    assert _body(text) == _body(src)
    assert again == text
    for drift in ("disc=", "size=", "align=", "fill=", "valign="):
        assert drift not in text


@pytest.mark.parametrize("name", list(CASES))
def test_the_default_anatomy_imports_as_its_source(name, tmp_path):
    src = CASES[name]
    text, again = _roundtrip(src, tmp_path)
    assert _body(text) == _body(src)
    assert again == text
    assert "layout.light_cards" not in text  # (the default is not a token to state)
    for drift in ("disc=", "size=", "align=", "fill="):
        assert drift not in text


def test_forms_keep_their_word(tmp_path):
    for src, word in ((STEPS, "steps"), (STEPS_ICON, "steps"), (STEPS_JP, "steps"), (ICONLIST, "iconlist")):
        text, _ = _roundtrip(src, tmp_path)
        assert word in _at(text).split()
    text, _ = _roundtrip(DARK, tmp_path)
    assert "bg=primary" in _at(text) and "dark" in _at(text).split()
    text, _ = _roundtrip(STEPS_DARK, tmp_path)
    assert "bg=primary" in _at(text) and "dark" in _at(text).split()


def test_a_source_without_an_at_line_gets_none(tmp_path):
    text, _ = _roundtrip(CHURN.replace("@2x2\n", ""), tmp_path)
    assert "@" not in "".join(ln for ln in text.split("\n") if not ln.startswith("style:"))


def test_an_explicit_disc_colour_survives_and_a_derived_one_is_not_written(tmp_path):
    src = "# T\n@3\n## A {icon=check disc=accent}\nx\n## B {icon=bolt}\ny\n## C {icon=star}\nz\n"
    text, again = _roundtrip(src, tmp_path)
    assert "{icon=check disc=accent}" in text and text.count("disc=") == 1
    assert again == text


def test_an_open_card_is_an_invisible_named_frame(tmp_path):
    out = tmp_path / "o.pptx"
    build(CHURN, out)
    names = [s.name for s in Presentation(str(out)).slides[0].shapes]
    assert [n for n in names if re.fullmatch(r"Card \d+", n)] == ["Card 1", "Card 2", "Card 3", "Card 4"]
    for s in Presentation(str(out)).slides[0].shapes:
        if s.name.startswith("Card "):
            assert MSO_FILL.SOLID not in (s.fill.type, s.line.fill.type)


@pytest.mark.parametrize("fill", ["off", "grow", "open"])
@pytest.mark.parametrize("n", [3, 4, 5])
@pytest.mark.parametrize("hero", [False, True])
def test_kpi_rows_import_as_their_source(fill, n, hero, tmp_path):
    src = kpi(n, hero)
    text, again = _roundtrip(style(src, **{"layout.kpi_fill": fill}), tmp_path)
    assert _body(text) == _body(src)
    assert again == text
    assert (".hero" in text) is hero
    assert not re.search(r"^@\d+:", text, re.M)  # (no column ratio for a hero: the class says it)


def test_a_japanese_kpi_row_round_trips(tmp_path):
    src = kpi(3, jp=True)
    text, again = _roundtrip(style(src, **{"layout.kpi_fill": "open"}), tmp_path)
    assert _body(text) == _body(src) and again == text
