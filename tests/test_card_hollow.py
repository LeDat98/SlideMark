"""No hollow text card (`layout.card_min_content`) and footer clearance (`layout.foot_clear`); G-05."""

from __future__ import annotations

from pptx import Presentation

from slidemark import build

EMU_IN = 914400
HEAD = "---\ntitle: t\nsizes: title=34 heading=20 body=16\n{style}footer: org\nnum: on\n---\n"

VS = (
    "\n# Two eras\n@vs\n## Before\n- read one word at a time\n- lose long context\n- train slowly\n"
    "## After {.hero}\n- read the whole sentence\n- keep long context\n- scale out\n> The takeaway bar.\n"
)
VS_JA = (
    "\n# 二つの時代\n@vs\n## 以前\n- 一語ずつ読む\n- 長い文脈を保てない\n- 学習が遅い\n"
    "## 以後 {.hero}\n- 文全体を同時に読む\n- 長い文脈を保てる\n- 並列化できる\n> 注意機構が基盤になった。\n"
)
GRID = (
    "\n# Many modes\n@2x2\n## Text {icon=list}\nWrite.\n## Image {icon=eye}\nDraw.\n"
    "## Audio {icon=microphone}\nHear.\n## Video {icon=video}\nWatch.\n> Takeaway.\n"
)
LIST5 = (
    "\n# Main\n@iconlist cols=1\n- icon=brain **A:** one\n- icon=layers **B:** two\n"
    "- icon=gear **C:** three\n"
    "- icon=globe **D:** four\n- icon=flag **E:** five\n"
)


def make(tmp_path, body: str, style: str = "", name: str = "d"):
    style = f"{style} layout.light_cards=tiles".strip()  # boxed cards: this file is about their geometry
    head = HEAD.format(style=f"style: {style}\n")
    deck = build(head + body, tmp_path / f"{name}.pptx")
    return deck, Presentation(str(tmp_path / f"{name}.pptx"))


def cards(prs):
    return [s for s in prs.slides[0].shapes if s.name.startswith("Card")]


def kids(prs, card):
    return [
        s
        for s in prs.slides[0].shapes
        if s is not card
        and s.has_text_frame
        and s.text_frame.text.strip()
        and s.left >= card.left
        and s.top >= card.top
        and s.top + s.height <= card.top + card.height + 2
        and s.name.startswith("Text")
    ]


def test_token_off_keeps_the_old_geometry(tmp_path):
    _d, off = make(tmp_path, VS, "layout.card_min_content=0 layout.card_tiles=off", "off")
    _d, on = make(tmp_path, VS, "layout.card_min_content=0.95 layout.card_tiles=off", "on")
    c_off, c_on = cards(off), cards(on)
    assert len(c_off) == len(c_on) == 2
    assert all(a.height > b.height for a, b in zip(c_off, c_on, strict=True))  # the hollow cards shrank
    assert {c.top for c in c_off} == {c.top for c in c_on}  # the row keeps its top (no new placement)


def test_a_hollow_card_hugs_one_shared_height(tmp_path):
    _d, prs = make(tmp_path, VS, "layout.card_min_content=0.9")
    cs = cards(prs)
    assert len({c.height for c in cs}) == 1
    for c in cs:
        ks = kids(prs, c)
        assert ks
        bottom = max(k.top + k.height for k in ks)
        assert bottom <= c.top + c.height + 2  # the text stays inside
        assert (bottom - c.top) / c.height >= 0.7  # and fills most of the card


def test_second_row_follows_the_first(tmp_path):
    _d, off = make(tmp_path, GRID, "layout.card_min_content=0", "off")
    _d, on = make(tmp_path, GRID, "layout.card_min_content=0.95", "on")
    a, b = sorted(cards(off), key=lambda c: (c.top, c.left)), sorted(cards(on), key=lambda c: (c.top, c.left))
    gap_off = a[2].top - (a[0].top + a[0].height)
    gap_on = b[2].top - (b[0].top + b[0].height)
    assert abs(gap_on - gap_off) <= 2  # the row gap is kept
    assert b[0].top == a[0].top and b[2].top <= a[2].top


def test_cjk_cards_stay_inside_and_raise_nothing(tmp_path):
    deck, prs = make(tmp_path, VS_JA, "layout.card_min_content=0.9")
    assert not [d for d in deck.diagnostics if d.rule in ("overflow", "layout-error")]
    cs = cards(prs)
    assert len(cs) == 2 and len({c.height for c in cs}) == 1
    for c in cs:
        assert all(k.top + k.height <= c.top + c.height + 2 for k in kids(prs, c))


def test_default_token_values():
    from slidemark.theme import LayoutTokens

    lt = LayoutTokens()
    assert lt.card_min_content == 0 and lt.foot_clear == "0.12in"  # hugging is opt-in (judge 2026-12-08)


def test_body_ends_above_the_footer(tmp_path):
    _d, prs = make(tmp_path, LIST5)
    foot = min(s.top for s in prs.slides[0].shapes if s.has_text_frame and s.text_frame.text in ("org", "1"))
    body = [
        s for s in prs.slides[0].shapes if s.name.startswith(("Text", "Icon")) and s.top + s.height < foot
    ]
    assert foot - max(s.top + s.height for s in body) >= round(0.12 * EMU_IN) - 2


def test_foot_clear_off_is_the_old_edge(tmp_path):
    _d, on = make(tmp_path, LIST5, name="on")
    _d, off = make(tmp_path, LIST5, "layout.foot_clear=0", "off")

    def bottom(prs):
        foot = min(
            s.top for s in prs.slides[0].shapes if s.has_text_frame and s.text_frame.text in ("org", "1")
        )
        body = [
            s for s in prs.slides[0].shapes if s.name.startswith(("Text", "Icon")) and s.top + s.height < foot
        ]
        return foot - max(s.top + s.height for s in body)

    assert bottom(off) < bottom(on)
