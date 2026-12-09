"""Key number emphasis: the one number of a short card / list / iconlist / rows item is drawn big and bold.

A judge reading an agent deck wrote "key numbers buried in sentences instead of shown big" (G-02, T-KPI-03, G-11
of the 2026-12-09 rubric run): the agent wrote `- 解約率への影響は+0.2ptと想定し…` and never restyled the number.
The product default does it. In a text card, a list item, an `@iconlist` item or a `@rows` bar whose own text is
one short sentence and holds exactly ONE number token (``38%``, ``+22%``, ``2.1兆円``, ``12か月``, ``$4.8B``,
``19 minutes``), that number becomes a run of ``number.emph.scale`` x the text size, bold, in
``number.emph.color``. A text with two numbers is left alone unless it states a transition (``9,800円から
10,800円へ``, ``from 4% to 6%``, ``10% → 15%``): then the LAST number (where it ends up) is the one.

Derived, never authored: the layout puts ``Run.emph`` on a copy of the slide (the parser IR stays as written),
the renderer marks the run (``bmk="ne"``) and the importer reads it back as plain text. Never touched: text the
author styled (a span, ``==x==``, bold or colour on the number, ``{size=}``, ``.num`` ``.kpi`` ``.hero``),
titles, leads, conclusions, tables, charts, footnotes, dense slides, ``@noemph`` slides, dates (``2027年度``,
``2026年3月``, ``Q3 2026``, a bare year), ordinals / step numbers / list numbering and ``1名``-style counts of
one. A slide that would get more than ``number.emph.max_items`` emphasised numbers is left alone (emphasis
everywhere is no emphasis). ``style: number.emph=off`` turns it all off. Never raises.
"""

# ruff: noqa: E501
from __future__ import annotations

import re

from ..ir import Container, Paragraph, Run, Slide, Text

EMPH_MARK = (
    "ne"  # value of ``bmk`` on the rPr of a derived key-number run; the importer reads it as plain text
)

# --------------------------------------------------------------------------- tokenizer

_SIGN = r"(?P<sign>[+＋±▲△▼]|(?<![\w.])[\-−])?"
_DIGITS = r"(?P<num>(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)"
_MAG = "兆億万千"
_CJK_UNITS = (
    "年度|年間|年|か月間|ヶ月間|カ月間|か月|ヶ月|カ月|ケ月|ヵ月|月|日間|日|時間|時|分間|分|秒|週間|週|"
    "円|ドル|ユーロ|%|％|パーセント|ポイント|pt|倍|割|"
    "名|人|社|件|回|台|個|本|枚|店舗|店|拠点|か所|カ所|か国|カ国|ヶ国|棟|席|歳|位|番|つ"
)
_LATIN_WORDS = (
    "million|billion|trillion|thousand|percent|points?|minutes?|mins?|seconds?|secs?|hours?|hrs?|days?|weeks?|"
    "months?|years?|yrs?|"
    # Vietnamese
    "triệu|tỷ|tỉ|nghìn|ngàn|đồng|người|lần|tháng|năm|ngày|giờ|phút|giây|tuần"
)
_UNIT = (
    rf"(?P<unit>(?:[{_MAG}]+(?:{_CJK_UNITS})?|(?:{_CJK_UNITS}))"
    rf"|(?:%|pp|bps|ms)(?![A-Za-z])|[xX×kKMBT](?![A-Za-z])|bn(?![A-Za-z])"
    rf"|\s?(?:{_LATIN_WORDS})(?!\w)|(?:đ|VND|USD|EUR|JPY|GB|MB|TB|km|kg|px|pt)(?![A-Za-z]))?"
)
_PRE = r"(?P<cur>US\$|\$|€|£|¥|￥|₫)?"
_TOKEN = re.compile(_PRE + _SIGN + _DIGITS + _UNIT)

_DATE_BEFORE = re.compile(
    r"(?:第|上位|トップ|[Tt]op\s|No\.?\s?|#|Step\s|STEP\s|Phase\s|Bước\s|Giai đoạn\s|Quý\s|quý\s|[Tt]háng\s|[Nn]ăm\s|[Nn]gày\s|[Tt]uần\s"
    r"|Q|H|FY|CY|v|V|Fig\.?\s|Table\s"
    r"|(?i:month|week|day|year|quarter|phase|step|stage|round|wave|tier|level|version|release|sprint|page|slide|item"
    r"|chapter|section|figure|number)\s)$"
)
_ORD_AFTER = re.compile(r"^(?:st\b|nd\b|rd\b|th\b|つ目|番目|番手|次|期|章|節|条|項|ページ|頁|/\d|\.\d)")
_COUNTER = {
    "名",
    "人",
    "社",
    "件",
    "回",
    "台",
    "個",
    "本",
    "枚",
    "店舗",
    "店",
    "拠点",
    "か所",
    "カ所",
    "か国",
    "カ国",
}
_LETTER = re.compile(r"[A-Za-z]")
_ALLCAPS_BEFORE = re.compile(r"[A-Z]{2,}\s?$")
_ICON = re.compile(r"icon=\S+\s*")
_SENTENCE_END = re.compile(r"[。！？!?]\s*\S|[.．]\s+\S")
_ARROW = re.compile(r"[→⇒➔➜▶►]|->|=>")
_FROM_JA = re.compile(r"から|より")
_TO_JA = re.compile(r"^(?:へ|に|と|になる|となる)")
_TO_EN = re.compile(r"(?:^|\s)(?:to|into)(?:\s|$)", re.I)
_TO_VI = re.compile(r"(?:^|\s)(?:lên|xuống|thành|sang)(?:\s|$)", re.I)


class Tok:
    """One number token of a text: its span (sign, digits, unit) and what it is."""

    __slots__ = ("end", "kind", "start", "unit", "value")

    def __init__(self, start: int, end: int, kind: str, unit: str, value: float):
        self.start, self.end, self.kind, self.unit, self.value = start, end, kind, unit, value


def _classify(text: str, m: re.Match, prev: Tok | None) -> str:
    """``number`` for a figure worth showing big, else why it is not (``date``, ``ordinal``, ``id``)."""
    s, e = m.start(), m.end()
    num, unit = m.group("num"), m.group("unit") or ""
    digits = num.replace(",", "")
    before, after = text[max(0, s - 14) : s], text[e : e + 6]
    cur = m.group("cur")
    if not cur and s > 0 and _LETTER.match(text[s - 1]) and not m.group("sign"):
        return "id"  # B2B, SaaS2, COVID19, v2
    if s > 1 and text[s - 1] in "-–—~〜～" and text[s - 2].isdigit():
        return "range"  # the second number of 10-12, 3〜5
    if s > 1 and text[s - 1] in "-–" and text[s - 2].isalnum() and text[s - 2].isascii():
        return "id"  # COVID-19, A-2
    if after[:1] in ("-", "–", "—", "~", "〜", "～") and after[1:2].isdigit():
        return "range"  # 10-12, 3〜5
    if after[:1].isalpha() and after[:1].isascii() and not unit:
        return "id"  # 2026Q3, 3D, 4K
    if _DATE_BEFORE.search(before) and not cur:
        return "date"  # Q3, FY26, Step 2, Bước 2, tháng 3, năm 2026, ngày 15
    if _ORD_AFTER.match(after) or before.rstrip().endswith(("/",)) and digits.isdigit():
        return "ordinal"
    year = digits.isdigit() and len(digits) == 4 and 1900 <= int(digits) <= 2100
    if unit in ("年", "年度") and (year or unit == "年度"):
        return "date"
    if unit == "月" and digits.isdigit() and 1 <= int(digits) <= 12:
        return "date"
    if unit == "日" and prev is not None and prev.kind == "date" and prev.end == s:
        return "date"
    if unit == "時" and digits.isdigit() and int(digits) <= 24:
        return "date"
    if unit in ("位", "番", "つ"):
        return "ordinal"
    if not unit and not cur and "." not in num and "," not in num:
        if year:
            return "date"
        if len(digits) <= 1:
            return "ordinal"  # "Top 3", "Phase 2": a bare single digit is a rank or a step
        if len(digits) >= 5 or _ALLCAPS_BEFORE.search(before):
            return "id"  # ISO 27001, a postcode, an order number
    if unit in _COUNTER and digits in ("1", "1.0"):
        return "ordinal"  # "1名追加": a count of one is not a figure
    if re.match(r"\d{1,2}[:：]\d{2}", text[s : e + 3]) or (after[:1] == ":" and after[1:2].isdigit()):
        return "date"  # a clock time
    return "number"


def find_numbers(text: str) -> list[Tok]:
    """Every number token of ``text`` (digits with sign, separators and unit), each classified."""
    out: list[Tok] = []
    prev: Tok | None = None
    for m in _TOKEN.finditer(text):
        kind = _classify(text, m, prev)
        try:
            val = float(m.group("num").replace(",", ""))
        except ValueError:
            val = 0.0
        tok = Tok(m.start(), m.end(), kind, m.group("unit") or "", val)
        out.append(tok)
        prev = tok
    return out


def transition(text: str, a: Tok, b: Tok) -> bool:
    """``a`` -> ``b`` states a change (``9,800円から10,800円へ``, ``from 4% to 6%``, ``10% → 15%``), not a range."""
    between, after = text[a.end : b.start], text[b.end : b.end + 3]
    if _ARROW.search(between):
        return True
    if _FROM_JA.search(between) and _TO_JA.match(after):
        return True
    if _TO_EN.search(between) or _TO_VI.search(between):
        return not re.search(r"\b(?:and|or)\b", between)
    return False


def pick(text: str) -> Tok | None:
    """The key number of ``text``: its only number, or the last of two joined by a transition, else ``None``."""
    toks = [t for t in find_numbers(text) if t.kind == "number"]
    if len(toks) == 1:
        return toks[0]
    if len(toks) == 2 and transition(text, toks[0], toks[1]):
        return toks[1]
    return None


# --------------------------------------------------------------------------- the pass

_FORMS = {"iconlist", "rows", "vs", "proscons", "items", "plain"}  # slide forms that carry text cards / items
_LOOKS = {"defaults", "dark"}
_SKIP_BOX = {"kpi", "hero", "num", "diagram", "group", "node", "callout", "note", "quote", "code"}
_SKIP_TEXT = {"num", "kpi", "hero", "callout", "note", "quote", "code", "badge", "label", "caption"}


def _styled(st) -> bool:
    return bool(st and (st.font_size or st.color or st.bold or st.italic or st.underline or st.strike))


def _para_range(p: Paragraph, max_chars: int) -> tuple[int, int] | None:
    """(start, end) of the key number in the paragraph's text, or ``None`` when the item stays as written."""
    if p.style is not None and _styled(p.style):
        return None
    if any(k not in ("icon",) for k in p.attrs):
        return None  # `- item {color=red}`: the author styled it
    runs = p.runs
    if not runs or any(r.text == "\n" or "\n" in r.text for r in runs):
        return None
    # a span the author styled (colour, size, badge, code, link ...) means the item is hand-made
    if any(
        r.color
        or r.size
        or r.exact
        or r.emph
        or r.highlight
        or r.link
        or r.code
        or r.italic
        or r.underline
        or r.strike
        or r.sup
        or r.sub
        for r in runs
    ):
        return None
    # bold runs are labels (`**市場規模** …`): their characters are masked, a number inside one means it is styled
    text = "".join("\x00" * len(r.text) if r.bold else r.text for r in runs)
    if m := _ICON.match(text):  # `@iconlist`: the `icon=chart` prefix is still in the paragraph here
        text = "\x00" * m.end() + text[m.end() :]
    if any(r.bold and any(c.isdigit() for c in r.text) for r in runs):
        return None
    own = text.replace("\x00", "").strip()
    if not own or len(own) > max_chars or _SENTENCE_END.search(own):
        return None
    t = pick(text)
    if t is None:
        return None
    return t.start, t.end


def _split(p: Paragraph, a: int, b: int, scale: float, color: str | None, wrap: bool = False) -> Paragraph:
    runs: list[Run] = []
    pos = 0
    for r in p.runs:
        lo, hi = pos, pos + len(r.text)
        pos = hi
        if hi <= a or lo >= b:
            runs.append(r)
            continue
        i, j = max(a, lo) - lo, min(b, hi) - lo
        if i > 0:
            runs.append(r.model_copy(update={"text": r.text[:i]}))
        upd: dict = {"text": r.text[i:j], "bold": True, "emph": scale, "emph_wrap": wrap}
        if color:
            upd["color"] = color
        runs.append(r.model_copy(update=upd))
        if j < len(r.text):
            runs.append(r.model_copy(update={"text": r.text[j:]}))
    return p.model_copy(update={"runs": runs})


def _collect(slide: Slide) -> list[tuple[int, int | None, Container | None, Text]]:
    """(element index, child index, box, text) of every body text a key number may come from."""
    out: list[tuple[int, int | None, Container | None, Text]] = []
    for i, e in enumerate(slide.elements):
        if isinstance(e, Text):
            if e.role == "body" and not set(e.classes) & _SKIP_TEXT and e.box is None:
                out.append((i, None, None, e))
        elif isinstance(e, Container):
            if set(e.classes) & _SKIP_BOX:
                continue
            for j, ch in enumerate(e.children):
                if isinstance(ch, Text) and ch.role == "body" and not set(ch.classes) & _SKIP_TEXT:
                    out.append((i, j, e, ch))
    return out


def apply(slide: Slide, deck, theme) -> Slide:
    """``slide`` with the key numbers of its short items as emphasised runs (a copy), or ``slide`` itself."""
    try:
        return _apply(slide, deck, theme)
    except Exception:  # never raise on bad input
        return slide


def _apply(slide: Slide, deck, theme) -> Slide:
    if not getattr(theme, "number_emph", None) or slide.html is not None:
        return slide
    if (
        getattr(deck, "density", "normal") != "normal"
        or "dense" in slide.classes
        or "noemph" in slide.classes
    ):
        return slide
    if slide.layout in ("cover", "section", "blank", "center", "free") or not slide.elements:
        return slide
    if (
        set(slide.classes) - _FORMS - _LOOKS or slide.links
    ):  # a form of its own, or boxes joined by connectors
        return slide
    scale = float(theme.number_emph_scale or 0)
    if scale <= 1.0:
        return slide
    hits: list[tuple[int, int | None, Container | None, Text, list[tuple[int, int, int]]]] = []
    for i, j, box, el in _collect(slide):
        is_list = any(p.marker for p in el.paragraphs)
        if box is None and not is_list:
            continue  # a plain paragraph on the slide is not an item
        if el.style is not None and (el.style.font_size or el.style.color or el.style.bold):
            continue  # a text the author sized, coloured or bolded as a whole
        found = []
        for k, p in enumerate(el.paragraphs):
            if (rng := _para_range(p, int(theme.number_emph_max_chars))) is not None:
                found.append((k, *rng))
        if found:
            hits.append((i, j, box, el, found))
    n = sum(len(h[4]) for h in hits)
    if n == 0 or n > int(theme.number_emph_max_items):
        return slide
    dark = "dark" in slide.classes
    elements = list(slide.elements)
    boxes: dict[int, Container] = {}
    for i, j, box, el, found in hits:
        color = theme.number_emph_color
        if dark or (box is not None and (box.style is not None and (box.style.fill or box.style.color))):
            color = None  # a fill of the author's own: the ink stays the theme's
        if box is not None and "focal" in box.classes and color:
            color = "accent"
        paras = list(el.paragraphs)
        for k, a, b in found:
            paras[k] = _split(
                paras[k], a, b, scale, color, getattr(theme, "number_emph_wrap", "flat") == "flat"
            )
        new = el.model_copy(update={"paragraphs": paras})
        if box is None:
            elements[i] = new
        else:
            cur = boxes.get(i) or box.model_copy(update={"children": list(box.children)})
            cur.children[j] = new
            boxes[i] = cur
            elements[i] = cur
    out = slide.model_copy(deep=False)
    out.elements = elements
    return out
