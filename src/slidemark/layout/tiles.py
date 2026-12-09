"""Light card groups as tiles (``layout.card_tiles``; rubric G-05 white space).

A group of text cards alone on a slide (a 2x2 grid, a row of 3-4, ``@vs``, ``@proscons``) whose content is
light used to end up in one of two shapes the judges both disliked: cards stretched down the body with the
text at the top ("lower half of every card empty"), or cards hugged to their text with dead bands above and
below ("the block floats"). This final pass makes tiles:

* the group fills the body (from under the title / lead down to the conclusion bar or the footer clearance,
  the gaps of the deck kept) and each card is as tall as its row;
* the content of a card (icon, heading, text; a header strip at the top edge stays put) is centred in the
  card, with ONE offset per row: the headings of a row stay on one line, the tallest card is centred and the
  lighter ones start at the same height.

``layout.card_content_valign``: ``auto`` (centre when the content fills under ``card_content_centre_under``
of the card's inner height, else it keeps its top inset), ``middle`` (always), ``top`` (this pass is off: the
geometry the other passes made). A card with the author's ``valign`` keeps it (``engine._valign_cards``).
Text growth happens in the passes before (never beyond ``layout.grow_max``); this pass moves, never resizes
text. Normal density only; ``layout.vcentre`` (editorial: hug and centre the block) switches it off. Never
raises: anything unexpected returns the items unchanged.
"""

from __future__ import annotations

from ..ir import Container, Placed, Shape, Text
from ..theme import LayoutTokens
from ..units import to_emu
from . import measure
from .balance import _bands, _heights, _place, _Scale
from .grid import Rect
from .l3fill import _body_items, _card_rows, _text_pad
from .vfill import _contains

_SKIP_CLASSES = {"kpi", "diagram", "flow", "chevron", "tree"}


def tiles(
    out: list[Placed], body: Rect, lt: LayoutTokens, explicit=None, grow: bool = True, cap: bool = False
) -> list[Placed]:
    """``explicit(text)`` says the author sized that text (pinned token, CSS, ``{size=}``): it never grows.

    ``cap``: the second call, for the groups that stay boxed tiles (``layout.light_cards`` took the light
    ones): a card stops stretching where its content would fill less than ``layout.card_tiles_min``."""
    try:
        return _tiles(out, body, lt, explicit, grow, cap)
    except Exception:
        return out


def _ink(p: Placed) -> int:
    """Visible height of an item: a shape its box, a top-aligned text its lines, any other text its box."""
    if not isinstance(p.element, Text):
        return p.h
    if p.style.valign in ("middle", "bottom"):
        return p.h
    pad = _text_pad(p)
    need = measure.paragraphs_height(
        p.element.paragraphs, p.w - 2 * pad, p.style, p.font_scale, gap=measure.element_gap(p.element)
    )
    return min(p.h, round(need) + 2 * pad)


def _run_pt(p: Placed) -> float:
    """The biggest size (pt) the author set on a run or paragraph of a placed text (not grown text)."""
    best = 0.0
    for para in p.element.paragraphs or []:
        sizes = [r.size for r in para.runs if r.size and r.text.strip()]
        if para.style is not None and para.style.font_size:
            sizes.append(para.style.font_size)
        if sizes:
            best = max(best, *(float(x) for x in sizes))
    return best * p.font_scale


def _is_fill(p: Placed) -> bool:
    return p.style.fill not in (None, "", "none")


def _strip_bottom(c: Placed, inner: list[Placed], tol: int) -> int:
    """Bottom edge of a header strip on the card's top edge (a full-width filled band), else the card top."""
    bottom = c.y
    for p in inner:
        band = isinstance(p.element, (Text, Shape)) and not (
            isinstance(p.element, Shape) and p.element.shape == "icon"
        )
        if band and _is_fill(p) and p.y <= c.y + tol and p.w >= 0.85 * c.w:
            bottom = max(bottom, p.y + p.h)
    return bottom


def _tiles(
    out: list[Placed], body: Rect, lt: LayoutTokens, explicit, grow: bool, cap: bool = False
) -> list[Placed]:
    mode = lt.card_content_valign
    if not lt.card_tiles or lt.vcentre or mode == "top" or body.h <= 0:
        return out
    items = _body_items(out, body)
    boxes = [p for p in items if isinstance(p.element, Container)]
    cards = [p for p in boxes if not any(q is not p and _contains(q, p) for q in boxes)]
    if len(cards) < 2 or len(cards) > 12:
        return out
    if any((_SKIP_CLASSES & set(c.element.classes)) or getattr(c.element, "box", None) for c in cards):
        return out
    tol = to_emu("0.03in")
    inner: dict[int, list[Placed]] = {}
    for c in cards:
        inn = [p for p in items if p is not c and _contains(c, p)]
        if not inn or any(not isinstance(p.element, (Text, Shape)) for p in inn):
            return out
        if any(getattr(p.element, "box", None) for p in inn):
            return out
        inner[id(c)] = inn
    if any(  # a number card (a run as big as `layout.hollow_number_pt`) is sized by its number: left as it is
        _run_pt(p) >= lt.hollow_number_pt
        for v in inner.values()
        for p in v
        if isinstance(p.element, Text) and p.element.role != "heading"
    ):
        return out
    owned = {id(p) for v in inner.values() for p in v} | {id(c) for c in cards}
    span0 = (min(c.y for c in cards), max(c.y + c.h for c in cards))
    between: list[Placed] = []
    above = below = False  # something outside the card span (a step arrow row, a block) keeps its place
    for p in items:
        if id(p) in owned:
            continue
        if p.y + p.h <= span0[0] + 2:
            above = True
        elif p.y >= span0[1] - 2:
            below = True
        elif isinstance(p.element, Shape) and p.h < 0.5 * (span0[1] - span0[0]):
            between.append(p)  # a "vs" badge between the cards follows their middle
        else:
            return out  # a table, chart, arrow or loose text shares the body
    if below:
        return out  # the block under the cards decides where they end: the passes before did that
    rows = _card_rows(cards)
    if any(
        max(c.y for c in r) - min(c.y for c in r) > tol or max(c.h for c in r) - min(c.h for c in r) > tol
        for r in rows
    ):
        return out  # not a regular grid (a card spans rows): the layout keeps its shape
    gaps_v = [min(q.y for q in rows[i + 1]) - max(q.y + q.h for q in rows[i]) for i in range(len(rows) - 1)]
    if any(gp < 0 for gp in gaps_v):
        return out
    gap = min(gaps_v, default=0)
    nrows = len(rows)
    new_top = span0[0] if above else body.y
    old_h = [max(c.h for c in r) for r in rows]
    room_h = body.bottom - new_top - gap * (nrows - 1)
    if room_h < sum(old_h) - tol:
        return out  # the cards already are taller than the room: nothing to stretch to
    hs = [room_h * x // sum(old_h) for x in old_h]  # the rows keep their proportions
    hs[-1] += room_h - sum(hs)
    h = hs[0]
    if (
        grow
        and lt.grow
        and lt.grow_max > 1.0
        and lt.card_tiles_fill > 0
        and not any("steps-card" in c.element.classes for c in cards)
        and max(hs) - min(hs) <= tol
    ):
        grown = _grow(out, lt, explicit, cards, rows, inner, between, gap, h, new_top, span0)
        if grown is not None:  # the group at its final rows with bigger text: centre it as it now is
            return _tiles(grown, body, lt, explicit, False)
    if (
        cap
        and 0 < lt.card_tiles_min <= 1
        and max(hs) - min(hs) <= tol
        and not any("steps-card" in c.element.classes for c in cards)  # (their arrows fix the top)
    ):
        # a card stops stretching when its content would fill less than `card_tiles_min` of the area under
        # its strip: the rows keep one height, the group is centred in the body and never gets shorter than
        # `card_group_min` of it (a small block floating in the body is no better than hollow cards)
        want = (round(room_h * min(max(lt.card_group_min, 0.0), 1.0)) + nrows - 1) // nrows
        for c in cards:
            sb = _strip_bottom(c, inner[id(c)], to_emu("0.05in"))
            rest = [p for p in inner[id(c)] if p.y + p.h / 2 > sb]
            if not rest:
                want = hs[0]
                break
            need = max(p.y + _ink(p) for p in rest) - min(p.y for p in rest)
            want = max(want, sb - c.y + round(need / lt.card_tiles_min))
        if want < hs[0] - tol:
            freed = (hs[0] - want) * nrows
            hs = [want] * nrows
            if not above:
                new_top += round(freed * lt.card_balance_top)
    res: dict[int, Placed] = {}
    for r, row in enumerate(rows):
        h = hs[r]
        row_top = new_top + sum(hs[:r]) + r * gap
        info = []
        for c in row:
            inn = inner[id(c)]
            sb = _strip_bottom(c, inn, to_emu("0.05in"))
            strip = [p for p in inn if p.y + p.h / 2 <= sb]
            rest = [p for p in inn if p not in strip]
            lo = min((p.y for p in rest), default=sb)
            hi = max((p.y + _ink(p) for p in rest), default=sb)
            own = getattr(getattr(c.element, "style", None), "valign", None)
            sv = c.element.attrs.get("_valign") if "steps-card" in c.element.classes else None
            info.append((c, strip, rest, sb - c.y, lo, hi, own is not None or sv in ("middle", "bottom")))
        pad = max((_text_pad(p) for c in row for p in inner[id(c)] if isinstance(p.element, Text)), default=0)
        free = [i for i in info if not i[6] and i[2]]
        t = None  # the offset of the content below the strip, shared by the row
        if free:
            inner_h = h - max(i[3] for i in free) - 2 * pad
            need = max(i[5] - i[4] for i in free)
            centre = mode == "middle" or need < lt.card_content_centre_under * max(inner_h, 1)
            room = h - max(i[3] for i in free) - need
            if centre and room >= 0:
                t = room // 2
            elif room >= 0:  # the content fills its card: it keeps the inset it has
                t = min(max(min(i[4] - c.y - i[3] for i in free for c in [i[0]]), 0), room)
        for c, strip, rest, sbo, lo, _hi, own in info:
            res[id(c)] = c.model_copy(update={"y": row_top, "h": h})
            for p in strip:
                res[id(p)] = p.model_copy(update={"y": p.y - c.y + row_top})
            if not rest:
                continue
            if (
                own or t is None
            ):  # the author's valign / a row that does not fit: the content stays at its top
                dy = row_top + sbo + max(lo - c.y - sbo, 0) - lo
            else:
                dy = row_top + sbo + t - lo
            for p in rest:
                ny = p.y + dy
                nh = p.h if ny + p.h <= row_top + h else max(row_top + h - ny, 1)
                res[id(p)] = p.model_copy(update={"y": ny, "h": nh})
    old0, old1 = span0
    new1 = new_top + sum(hs) + gap * (nrows - 1)
    for p in between:
        mid = (p.y + p.h / 2 - old0) / max(old1 - old0, 1)
        res[id(p)] = p.model_copy(update={"y": round(new_top + mid * (new1 - new_top) - p.h / 2)})
    return [res.get(id(p), p) for p in out]


def _grow(out, lt, explicit, cards, rows, inner, between, gap, h, top, span0):
    """Text grows (one factor; ``layout.grow_max`` and ``card_fill_text_max_pt`` apply, explicit sizes stay,
    headings never wrap more) until the fullest card's content reaches ``layout.card_tiles_fill`` of its
    inner height. The cards take their final rows and the content is stacked from the top; ``None`` = no
    growth (the caller centres what there is)."""
    tol = to_emu("0.05in")
    strips = {id(c): _strip_bottom(c, inner[id(c)], tol) for c in cards}
    rest = {id(c): [p for p in inner[id(c)] if p.y + p.h / 2 > strips[id(c)]] for c in cards}
    if any(not v for v in rest.values()):
        return None
    texts = [p for v in rest.values() for p in v if isinstance(p.element, Text)]
    g = _Scale(texts, lt, explicit)
    s_top = max((g.of(p, 10.0) for p in texts), default=1.0)
    if s_top <= 1.0 + 1e-9:
        return None
    plans = {}
    for c in cards:
        bands = _bands(rest[id(c)])
        gs = [max(b.y0 - a.y1, 0) for a, b in zip(bands, bands[1:], strict=False)]
        plans[id(c)] = (bands, max(bands[0].y0 - c.y, 0), gs)
    pad = max((_text_pad(p) for p in texts), default=0)

    def content(s: float):
        hs: dict[int, list[int]] = {}
        for row in rows:
            hs |= _heights(plans, row, s, g)
        worst = 0.0
        for c in cards:
            need = sum(hs[id(c)]) + round(sum(plans[id(c)][2]) * s)
            worst = max(worst, need / max(h - (strips[id(c)] - c.y) - 2 * pad, 1))
        return hs, worst

    hs, worst = content(1.0)
    if worst >= lt.card_tiles_fill:
        return None
    best, hbest, k = 1.0, hs, 1
    step = max(lt.l3_grow_step, 0.01)
    while best + 1e-9 < s_top:
        s = min(1.0 + k * step, s_top)
        hs2, w2 = content(s)
        if w2 > lt.card_tiles_fill:
            break
        best, hbest, k = s, hs2, k + 1
    if best <= 1.0 + 1e-9:
        return None
    res = _place(out, lt, cards, rows, rest, plans, g, hbest, best, h, gap, top, span0[0], between)
    moved: dict[int, Placed] = {}
    for r, row in enumerate(rows):
        for c in row:
            dy = top + r * (h + gap) - c.y
            for p in inner[id(c)]:
                if p.y + p.h / 2 <= strips[id(c)]:  # the header strip follows its card
                    moved[id(p)] = p.model_copy(update={"y": p.y + dy})
    by_old = {id(p): q for p, q in zip(out, res, strict=True)}
    return [moved.get(id(p), by_old[id(p)]) for p in out]
