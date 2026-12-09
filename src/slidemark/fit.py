"""The per-slide fit map of ``slidemark build``: how each slide came out, without opening an image (AC7).

A deciding agent that has stated its choices (``{.hero}``, ``kpi.value.size=48``, ``{size=44}``) renders the
deck to see whether they took effect, what form the slide got and how much of it is empty. One short line per
slide answers that from the layout result (the ``Placed`` items plus the few facts the layout left in
``deck.attrs["_fit"]``: the body rectangle and the sizes that were asked for). No second layout, no render.

    slide 2: lead + 4 kpi (hero) cards 46% of body, value 48->40pt (shrunk to fit), free 31% below
    slide 5: steps 4, arrows + cards fill 90%, card text 14->24pt (grown)
    slide 6: table 5x4 at 13->18pt (grown) + conclusion bar attached
    slide 11: line chart, 3 series, labels on, hl=北米

Each line says the form actually used, text sizes reached (``asked->reached`` when they differ), the free
space in the body (below / beside the content), and which author attributes took effect or were ignored
(``took size=44, ignored h y``; the ``attr-ignored`` warnings carry the hints). On by default; ``--quiet``
or the header line ``fit: off`` turns it off.

A slide whose body stays more than ``layout.sparse_note`` empty after every growth pass (text growth stops at
``layout.grow_max``) ends its line with ``sparse: 42% free`` instead of the plain free-space fact, and gets
one ``sparse`` info diagnostic (``sparse_findings``): a composition cue (merge, add a figure, change the
form), never a size cue. Both read the same number.
"""

from __future__ import annotations

from typing import Any

from .forms2 import WORDS as COMPOSED
from .forms2 import word_of
from .honour import audit
from .ir import Chart, Code, Container, Deck, Diagnostic, Image, Media, Placed, Raw, Shape, Table, Text
from .layout import css, measure
from .layout.forms2 import fit_part
from .theme import DEFAULT_SIZES, Theme
from .units import EMU_PER_INCH, EMU_PER_PT

FREE_MIN = 0.10  # free space below this share of the body is not worth a word
FREE_ABOVE = 0.20  # ... and the band above a centred block is named only when it is this large
SIZE_TOL = 0.04  # a text size within 4% of what was asked counts as the asked size
_CHROME_ROLES = {"title", "subtitle", "lead", "conclusion", "footnote", "caption"}
_CHROME_SHAPES = {"band", "rule"}


# --------------------------------------------------------------------------- helpers


def _chrome(p: Placed) -> bool:
    el = p.element
    if isinstance(el, Text):
        return el.role in _CHROME_ROLES
    return isinstance(el, Shape) and el.id in _CHROME_SHAPES


def _inside(a: Placed, b: Placed) -> bool:
    """``a`` lies within ``b`` (b larger)."""
    tol = round(EMU_PER_PT)
    return (
        a is not b
        and b.x - tol <= a.x
        and b.y - tol <= a.y
        and a.x + a.w <= b.x + b.w + tol
        and a.y + a.h <= b.y + b.h + tol
        and (b.w * b.h) > (a.w * a.h)
    )


def _pt(p: Placed) -> float | None:
    """The size (pt) the first paragraph with text is drawn at: merged style size x autofit / growth scale."""
    el = p.element
    for para in getattr(el, "paragraphs", None) or []:
        if para.plain.strip():
            size = (
                para.style.font_size if para.style and para.style.font_size else None
            ) or p.style.font_size
            return float(size or 18) * p.font_scale
    size = p.style.font_size
    return float(size) * p.font_scale if size else None


def _size(reached: float | None, asked: float | None = None) -> str:
    """``18pt``, or ``14->24pt (grown)`` when the layout moved the size away from what was asked."""
    if reached is None:
        return ""
    r = f"{round(reached)}pt"
    if asked and abs(reached - asked) / asked > SIZE_TOL:
        verb = "shrunk to fit" if reached < asked else "grown"
        return f"{round(asked)}->{round(reached)}pt ({verb})"
    return r


def _asked(theme: Theme, role: str, dense_k: float, explicit: float | None = None) -> float:
    return explicit or float(theme.sizes.get(role, DEFAULT_SIZES.get(role, DEFAULT_SIZES["body"]))) * dense_k


def _n(n: int, one: str, many: str | None = None) -> str:
    return f"{n} {one if n == 1 else many or one + 's'}"


def _share(x: float) -> int:
    return round(min(max(x, 0.0), 1.0) * 100)


def _free(body: list[int] | None, items: list[Placed]) -> str | None:
    """``free 31% below`` / ``free 22% right`` / ``free 18% beside``: the empty part of the body."""
    from .layout.engine import _content_bottom

    if not body or not items or body[2] <= 0 or body[3] <= 0:
        return None
    bx, by, bw, bh = body
    bottom = _content_bottom(items)
    below = (by + bh - bottom) / bh
    left = (min(p.x for p in items) - bx) / bw
    right = (bx + bw - max(p.x + p.w for p in items)) / bw
    above = (min(p.y for p in items) - by) / bh
    if below >= FREE_MIN:
        return (
            f"free {_share(above)}% above, " if above >= FREE_MIN else "free "
        ) + f"{_share(below)}% below"
    if left >= FREE_MIN and right >= FREE_MIN:
        return f"free {_share(left + right)}% beside"
    if right >= FREE_MIN:
        return f"free {_share(right)}% right"
    if left >= FREE_MIN:
        return f"free {_share(left)}% left"
    return "fills body" if below < 0.05 else None


def _free_share(body: list[int] | None, items: list[Placed]) -> float | None:
    """The share of the body rectangle outside the bounding box of the content (0..1), or ``None``."""
    from .layout.engine import _content_bottom

    if not body or not items or body[2] <= 0 or body[3] <= 0:
        return None
    bx, by, bw, bh = body
    left, right = max(min(p.x for p in items), bx), min(max(p.x + p.w for p in items), bx + bw)
    top, bottom = max(min(p.y for p in items), by), min(_content_bottom(items), by + bh)
    return 1.0 - max(right - left, 0) * max(bottom - top, 0) / (bw * bh)


_BORDERS = ("border_top", "border_right", "border_bottom", "border_left")


def text_extent(p: Placed) -> Placed:
    """A free text block (list, paragraphs, lead) with a top-anchored frame counts with the height of its
    text, not of its frame (the frame width stays: a timeline or an icon list is as wide as it is drawn).

    A text that is centred in its cell, and anything with a fill or a border, keeps its box."""
    el, st = p.element, p.style
    if (
        not isinstance(el, Text)
        or el.role not in ("body", "lead")
        or p.h <= 0
        or st.valign not in (None, "top")
        or st.fill
        or st.line
        or any(getattr(st, b, None) for b in _BORDERS)
        or not any(q.plain.strip() for q in el.paragraphs)
    ):
        return p
    ph, pv = css.inset_hv(st)
    need = (
        measure.paragraphs_height(el.paragraphs, p.w - ph, st, p.font_scale, gap=measure.element_gap(el)) + pv
    )
    if need >= p.h:
        return p
    return p.model_copy(update={"h": max(round(need), 1)})


def _bands(spans: list[tuple[int, int]], lo: int, hi: int, band: float) -> float:
    """Share of ``[lo, hi]`` in gaps between ``spans`` (and the ends) at least ``band`` of it wide."""
    gaps, end = [], lo
    for a, b in sorted((max(a, lo), min(b, hi)) for a, b in spans if min(b, hi) > max(a, lo)):
        if a > end:
            gaps.append(a - end)
        end = max(end, b)
    gaps.append(hi - end)
    return sum(g for g in gaps if g >= band * (hi - lo)) / (hi - lo)


def dead_share(body: list[int] | None, items: list[Placed], theme: Theme) -> float | None:
    """The `dead-space` share (the rubric's G-05 measure, ``bench/rubric/measure.py``).

    Full-width and full-height bands of the body that meet no block, each at least ``layout.dead_band``
    of it; the larger of the row share and ``layout.dead_side`` (0.5) times the column share (side
    space around a figure that fills the height is a choice). A small block floating mid-slide scores
    high (dead bands above and below), content that spans the body scores 0 whatever its gutters.
    ``None`` for a statement slide (text of ``layout.statement_pt`` or more and at most 3 blocks) or
    when there is nothing to judge."""
    if not body or not items or body[2] <= 0 or body[3] <= 0:
        return None
    if len(items) <= 3 and any((_pt(p) or 0) >= theme.layout.statement_pt for p in items):
        return None
    bx, by, bw, bh = body
    items = [text_extent(p) for p in items]
    band = theme.layout.dead_band
    rows = _bands([(p.y, p.y + max(p.h, 1)) for p in items], by, by + bh, band)
    cols = _bands([(p.x, p.x + max(p.w, 1)) for p in items], bx, bx + bw, band)
    return max(rows, theme.layout.dead_side * cols)


def empty_rect(
    boxes: list[tuple[float, float, float, float]],
    region: tuple[float, float, float, float],
    min_w: float,
    min_h: float,
) -> tuple[float, tuple[float, float, float, float]] | None:
    """The largest empty axis-aligned rectangle of ``region`` (x0, y0, x1, y1) that meets no box, exactly.

    Only rectangles at least ``min_w`` of the region wide and ``min_h`` high count, and a rectangle spanning
    the whole width or height, or lying wholly inside an empty full-height / full-width band, is a band
    (``_bands`` handles those) and is skipped. Returns (area share of the
    region, the rectangle) or ``None``. Coordinates are compressed to box edges, then the stack
    stack runs over the rows of cells: O(rows x columns), fast for a slide's few dozen boxes."""
    rx0, ry0, rx1, ry1 = region
    rw, rh = rx1 - rx0, ry1 - ry0
    if rw <= 0 or rh <= 0:
        return None
    cl = [
        (max(a, rx0), max(b, ry0), min(c, rx1), min(d, ry1))
        for a, b, c, d in boxes
        if min(c, rx1) > max(a, rx0) and min(d, ry1) > max(b, ry0)
    ]
    xs = sorted({rx0, rx1, *(v for b in cl for v in (b[0], b[2]))})
    ys = sorted({ry0, ry1, *(v for b in cl for v in (b[1], b[3]))})
    xi = {v: i for i, v in enumerate(xs)}
    yi = {v: i for i, v in enumerate(ys)}
    nx, ny = len(xs) - 1, len(ys) - 1
    taken = [[False] * nx for _ in range(ny)]
    for a, b, c, d in cl:
        for r in range(yi[b], yi[d]):
            row = taken[r]
            for k in range(xi[a], xi[c]):
                row[k] = True
    colfree = [0] * (nx + 1)  # prefix counts of columns empty over the whole height / rows over the width
    for k in range(nx):
        colfree[k + 1] = colfree[k] + (not any(taken[r][k] for r in range(ny)))
    rowfree = [0] * (ny + 1)
    for r in range(ny):
        rowfree[r + 1] = rowfree[r] + (not any(taken[r]))
    best: tuple[float, tuple[float, float, float, float]] | None = None
    heights = [0.0] * nx  # empty extent above each column of the current row
    for r in range(ny):
        rh_r = ys[r + 1] - ys[r]
        for k in range(nx):
            heights[k] = 0.0 if taken[r][k] else heights[k] + rh_r
        stack: list[tuple[int, float]] = []  # (start column, height), heights increasing
        for k in range(nx + 1):
            h = heights[k] if k < nx else 0.0
            start = k
            while stack and stack[-1][1] >= h:
                s0, sh = stack.pop()
                w = xs[k] - xs[s0]
                if sh > 0 and w >= min_w * rw and sh >= min_h * rh and (best is None or w * sh > best[0]):
                    top = yi[min(ys, key=lambda v: abs(v - (ys[r + 1] - sh)))]
                    in_col_band = colfree[k] - colfree[s0] == k - s0  # part of a full-height band
                    in_row_band = rowfree[r + 1] - rowfree[top] == r + 1 - top  # part of a full-width band
                    if not (in_col_band or in_row_band):
                        best = (w * sh, (xs[s0], ys[r + 1] - sh, xs[k], ys[r + 1]))
                start = s0
            if not stack or stack[-1][1] < h:
                stack.append((start, h))
    if best is None:
        return None
    return best[0] / (rw * rh), best[1]


def dead_rect(body: list[int] | None, items: list[Placed], theme: Theme) -> tuple[float, str] | None:
    """The `dead-space` empty block: (share of the body, where it is), else ``None``.

    The largest empty rectangle (``empty_rect``) when it takes at least ``layout.dead_rect`` of the
    body and is at least ``layout.dead_rect_side`` of it wide and high; full-width and full-height bands are
    ``dead_share``'s. Same exemptions as ``dead_share``."""
    need = theme.layout.dead_rect
    if need <= 0 or not body or not items or body[2] <= 0 or body[3] <= 0:
        return None
    if len(items) <= 3 and any((_pt(p) or 0) >= theme.layout.statement_pt for p in items):
        return None
    bx, by, bw, bh = body
    items = [text_extent(p) for p in items]
    side = theme.layout.dead_rect_side
    got = empty_rect(
        [(p.x, p.y, p.x + max(p.w, 1), p.y + max(p.h, 1)) for p in items],
        (bx, by, bx + bw, by + bh),
        side,
        side,
    )
    if got is None or got[0] < need - 1e-9:
        return None
    return got[0], where_rect(got[1], (bx, by, bx + bw, by + bh))


def where_rect(rect: tuple[float, float, float, float], region: tuple[float, float, float, float]) -> str:
    """left, right, top, bottom, top right ... or centre: where a rectangle sits in a region."""
    cx = ((rect[0] + rect[2]) / 2 - region[0]) / (region[2] - region[0])
    cy = ((rect[1] + rect[3]) / 2 - region[1]) / (region[3] - region[1])
    h = "left" if cx < 0.4 else "right" if cx > 0.6 else ""
    v = "top" if cy < 0.4 else "bottom" if cy > 0.6 else ""
    return " ".join(w for w in (v, h) if w) or "centre"


# the `dead-space` warning: (rule, message, hint)
DEAD = (
    "dead-space",
    "{pct}% of the body is empty bands around one block",
    "add a second block from the same content (chart of the table, KPI strip, takeaway `>` bar) "
    "or set blocks side by side; bigger sizes do not fix it",
)

DEAD_RECT_MSG = "{pct}% of the body is an empty block beside the content ({where})"

# the `hollow-cards` warning: (rule, message, hint)
HOLLOW = (
    "hollow-cards",
    "the cards are {pct}% full on average",
    "too little for cards: use a denser form (`@iconlist`, a table, `@kpi` / `{{.num}}` for a number) "
    "or merge with a neighbour slide; bigger sizes do not fix it",
)


def _run_pt(p: Placed) -> float:
    """The biggest size (pt) drawn in a placed text: its runs, else its paragraph or frame size."""
    el = p.element
    best = 0.0
    for para in getattr(el, "paragraphs", None) or []:
        base = (para.style.font_size if para.style and para.style.font_size else None) or p.style.font_size
        sizes = [r.size for r in para.runs if r.size and r.text.strip()] or ([base] if base else [])
        best = max(best, *(float(x) for x in sizes)) if sizes else best
    return best * p.font_scale


def _need(p: Placed) -> float:
    """The height (EMU) the drawn lines of a placed text take, insets included (never more than its frame)."""
    el, st = p.element, p.style
    ph, pv = css.inset_hv(st)
    need = (
        measure.paragraphs_height(el.paragraphs, p.w - ph, st, p.font_scale, gap=measure.element_gap(el)) + pv
    )
    return min(float(need), float(p.h)) if p.h > 0 else 0.0


def _ink(p: Placed) -> tuple[float, float]:
    """(top, bottom) of what a viewer sees of a placed item: a text counts with its drawn lines wherever it is
    anchored in its frame (a centred or bottom text does not fill its frame), anything else with its box."""
    if not isinstance(p.element, Text) or p.h <= 0 or not any(q.plain.strip() for q in p.element.paragraphs):
        return float(p.y), float(p.y + p.h)
    need = _need(p)
    va = p.style.valign
    top = p.y + (p.h - need) / 2 if va == "middle" else p.y + p.h - need if va == "bottom" else p.y
    return float(top), float(top + need)


def _strip(c: Placed, kids: list[Placed]) -> float | None:
    """The bottom edge of a card's header strip (a filled band or heading on its top edge, nearly as wide as
    the card, in a fill of its own), else ``None``. A strip is the card's label, not its content."""
    tol = round(EMU_PER_PT) * 2
    band = [
        k
        for k in kids
        if k.h > 0
        and abs(k.y - c.y) <= tol
        and k.w >= 0.8 * c.w
        and k.style.fill
        and k.style.fill != c.style.fill
        and (isinstance(k.element, Shape) or (isinstance(k.element, Text) and k.element.role == "heading"))
    ]
    return max((k.y + k.h for k in band), default=None)


def _number_card(texts: list[Placed], theme: Theme) -> bool:
    """A card whose text holds a number run: ``layout.hollow_number_pt`` or more AND ``hollow_number_ratio`` x
    the smallest other text drawn in it (a heading or a body grown to that size is not a number)."""
    big = 0.0
    small = None
    for k in texts:
        if k.element.role == "heading":
            continue
        for para in k.element.paragraphs:
            sz = para.style.font_size if para.style and para.style.font_size else k.style.font_size
            for r in para.runs or [None]:
                v = float((r.size if r is not None and r.size else sz) or 0) * k.font_scale
                if v <= 0:
                    continue
                big = max(big, v)
                small = v if small is None else min(small, v)
    if big < theme.layout.hollow_number_pt:
        return False
    return small is None or big >= theme.layout.hollow_number_ratio * small or big == small


def hollow_fill(inner: list[Placed], cards: list[Placed], theme: Theme) -> tuple[float, int] | None:
    """The `hollow-cards` measure: (mean fill, cards judged) of the text ``cards`` of a slide, else ``None``.

    A card is read the way a viewer reads it: its drawn lines wherever they sit in their frame (a centred
    text does not fill its frame), the icon disc, and a header strip (a band or heading in its own fill on
    the top edge) as the card's label, not its content: with a strip the fill is the share of the area under
    it that the content reaches, else the content block (first to last ink) over the card. A group with a card
    holding a chart, table, picture or code is not judged (that card sets the height), nor are number cards
    (see ``_number_card``) and text shrunk to fit (a dense slide); fewer than two judged cards give ``None``.
    An ``@iconlist`` item is a card whose frame is its text."""
    fills: list[float] = []
    for c in cards:
        if c.h <= 0:
            continue
        kids = [
            p
            for p in inner
            if p is not c and not isinstance(p.element, Container) and _inside(p, c) and not _chrome(p)
        ]
        if any(isinstance(k.element, (Chart, Table, Image, Media, Code, Raw)) for k in kids):
            return (
                None  # a card with a figure sets the group's height: its neighbours are stretched, not hollow
            )
        own = isinstance(c.element, Text)  # an iconlist item: the card is its own text
        texts = [c] if own else [k for k in kids if isinstance(k.element, Text)]
        if own:
            kids = [k for k in kids if isinstance(k.element, Shape)]
        if not kids and not own:
            continue
        if not texts or any(k.font_scale < 0.99 for k in texts):
            continue  # a card without text, or text shrunk to fit: dense, not hollow
        if _number_card(texts, theme):
            continue
        strip = None if own else _strip(c, kids)
        ink = [
            _ink(k)
            for k in [*([c] if own else []), *kids]
            if strip is None or k.y + k.h > strip + 2 * EMU_PER_PT
        ]
        if not ink:
            continue
        top, bottom = min(t[0] for t in ink), max(t[1] for t in ink)
        if strip is not None:
            span, whole = bottom - strip, c.y + c.h - strip
        else:
            span, whole = bottom - top, c.h
        if whole > 0:
            fills.append(min(max(span / whole, 0.0), 1.0))
    if len(fills) < 2:
        return None
    return sum(fills) / len(fills), len(fills)


# the `sparse` info: (rule, message, hint); the fit-line suffix and the diagnostic read one share
SPARSE = (
    "sparse",
    "slide {n} is sparse ({pct}% free)",
    "merge it into a neighbour, add a figure/table/chart, or change its form (@rows, @items, @steps, side by "
    "side); bigger text is capped by layout.grow_max={cap:g}",
)


def _first_text(items: list[Placed], within: list[Placed] | None = None) -> Placed | None:
    for p in items:
        if isinstance(p.element, Text) and p.element.role == "body" and p.element.paragraphs:
            if within is None or any(_inside(p, c) for c in within):
                return p
    return None


# --------------------------------------------------------------------------- chunks


def _kpi(cards: list[Placed], items: list[Placed], body: list[int] | None, asked: dict, theme: Theme):
    hero = any("hero" in c.element.classes for c in cards)
    h = max(c.h for c in cards)
    name = f"{len(cards)} kpi{' (hero)' if hero else ''} {'card' if len(cards) == 1 else 'cards'}"
    if body and body[3]:
        name += f" {_share(h / body[3])}% of body"
    facts = []
    values = [
        _pt(p)
        for p in items
        if isinstance(p.element, Text)
        and p.element.role == "body"
        and p.element.paragraphs
        and p.element.attrs.get("shape_name") != "KPI caption"  # `kpi.rule` splits the caption off
        and any(_inside(p, c) for c in cards)
    ]
    values = [v for v in values if v]
    if values:
        lo, hi = min(values), max(values)
        facts.append("value " + _size(lo, asked.get("kpi_value")))
        if hi > lo * (1 + SIZE_TOL):  # a hero card carries a bigger number than the rest of the row
            facts.append(f"hero {round(hi)}pt")
    return name, facts


def _body_pt(p: Placed) -> float | None:
    """The size (pt) of the body text of a card: its last paragraph with text (a ``STEP 1`` caption comes
    first and is smaller by design, so the first paragraph would report the caption)."""
    paras = [q for q in (getattr(p.element, "paragraphs", None) or []) if q.plain.strip()]
    if not paras:
        return _pt(p)
    q = paras[-1]
    size = (q.style.font_size if q.style and q.style.font_size else None) or p.style.font_size
    return float(size or 18) * p.font_scale


def _anatomy(cards: list[Placed]) -> str:
    """`layout.light_cards`: the anatomy the cards were given (``icon-top`` / ``open``), else ``""``."""
    return next((str(c.element.attrs["_anatomy"]) for c in cards if c.element.attrs.get("_anatomy")), "")


def _steps(arrows: list[Placed], cards: list[Placed], items, body, theme, dense_k):
    look = _anatomy(cards)
    name = f"steps {len(arrows)}" + (f" ({look})" if look else "")
    facts = []
    if cards and body and body[3]:
        top = min(a.y for a in arrows)
        facts.append(f"arrows + cards fill {_share((max(c.y + c.h for c in cards) - top) / body[3])}%")
    txt = _first_text(items, cards)
    if txt is not None:
        facts.append("card text " + _size(_body_pt(txt), _asked(theme, "body", dense_k)))
    nat = [c.element.attrs.get("_nat_h") for c in cards]
    if cards and all(nat) and any(c.h > n * (1 + SIZE_TOL) for c, n in zip(cards, nat, strict=True)):
        facts.append("cards grown to fill")
    return name, facts


def _chevron(row: list[Placed], theme: Theme):
    return f"chevron {len(row)} (compact)", [f"text {round(_pt(row[0]) or 0)}pt"]


def _boxes(cards: list[Placed], items, theme, dense_k):
    rows = len({round(c.y / max(c.h, 1) * 2) for c in cards})
    cols = len({round(c.x / max(c.w, 1) * 2) for c in cards})
    shape = "row" if rows == 1 else "stack" if cols == 1 else f"{cols}x{rows}"
    look = _anatomy(cards)
    name = f"{_n(len(cards), 'box', 'boxes')} ({shape}{', ' + look if look else ''})"
    facts = []
    txt = _first_text(items, cards)
    if txt is not None:
        facts.append("text " + _size(_pt(txt), _asked(theme, "body", dense_k)))
    return name, facts


def _table(p: Placed, theme, dense_k):
    t: Table = p.element
    cols = max((sum(c.colspan for c in r) for r in t.rows), default=0)
    asked = _asked(theme, "table", dense_k, t.style.font_size if t.style is not None else None)
    base = p.style.font_size
    reached = float(base) * p.font_scale if base else None
    extra = []
    if "zebra" in t.classes:
        extra.append("zebra")
    if t.attrs.get("hl"):
        extra.append(f"hl {_n(len(t.attrs['hl']), 'row')}")
    return f"table {len(t.rows)}x{cols} at {_size(reached, asked)}", extra


def _chart(c: Chart):
    o = c.options
    facts = []
    if o.get("labels"):
        facts.append(f"labels {o['labels']}")
    hl = o.get("hl") or o.get("hl_series")
    if hl:
        facts.append("hl=" + ",".join(str(x) for x in hl))
    if o.get("note"):
        facts.append("note")
    n = len(c.series)
    return f"{c.kind} chart, {n} series{'' if n != 1 else ''}", facts


def _vocab(v: dict, theme: Theme, dense_k: float):
    """The line of a composition form (``@timeline`` ...): its name with the choices that took effect and the
    text sizes (``asked->reached`` when the layout moved them)."""
    form, n = v.get("form", "form"), v.get("n")
    asked = v.get("base") or _asked(theme, "body", dense_k)
    text = ("text " + _size(v.get("size"), asked)) if v.get("size") else "no body text"
    if form == "timeline":
        scale = ", to scale" if v.get("scale") == "time" else ""
        return f"timeline {n} ({v.get('dir')}, marks {v.get('marks')}{scale})", [text]
    if form == "vs":
        extra = (["verdict bar"] if v.get("verdict") else []) + (["winner marked"] if v.get("win") else [])
        return "vs 2 sides", [*extra, text]
    if form == "matrix":
        axes = v.get("axes") or 0
        return "matrix 2x2" + (f", {_n(axes, 'axis', 'axes')}" if axes else ""), [text]
    if form in ("funnel", "pyramid"):
        word = "stage" if v.get("n") == 1 else "stages"
        return f"{form} {n} {word} (narrow end {v.get('dir')})", [
            f"heading {round(v.get('head') or 0)}pt",
            text,
        ]
    if form == "cycle":
        facts = ([f"node text {round(v['head'])}pt"] if v.get("head") else []) + (
            [f"{_n(v['icons'], 'icon')} in nodes"] if v.get("icons") else []
        )
        facts += ["numbered nodes, headings beside them"] if v.get("numbered") else []
        facts += [f"centre label {round(v['center'])}pt"] if v.get("center") else []
        return f"cycle {n} nodes ({v.get('dir')})", [*facts, text]
    if form == "stairs":
        return f"stairs {n} ({v.get('dir')})", [f"step {v.get('step')}pt", text]
    if form == "nested":
        return f"nested {n} rings ({v.get('side')})", [f"ring headings {round(v.get('head') or 0)}pt", text]
    if form == "flowdisc":
        return f"flow of {n} discs" + (", side node above" if v.get("above") else ""), [
            f"disc {round(v.get('disc') or 0)}pt",
            text,
        ]
    if form in ("swimlane", "sequence"):  # wave 2026-11-08 lane C
        from .forms5 import fit_line

        return fit_line(v, text)
    if form == "arch":
        return f"architecture {n} nodes in {v.get('tiers')} tiers, {_n(v.get('edges') or 0, 'arrow')}", [text]
    if form == "venn":
        return f"venn {n} sets" + (", centre label" if v.get("overlap") else ""), [text]
    if form == "agenda":
        return f"agenda {n} rows" + (", current marked" if v.get("now") else ""), [
            f"numbers {round(v.get('num') or 0)}pt",
            text,
        ]
    if form == "statement":
        return "statement" + (" + caption" if v.get("caption") else ""), [
            f"big line {_size(v.get('size'), v.get('big_asked'))}"
        ]
    return form, [text]


def _list(texts: list[Placed], theme, dense_k):
    n = sum(len(p.element.paragraphs) for p in texts)
    asked = _asked(theme, "body", dense_k)
    if texts[0].element.style and texts[0].element.style.font_size:
        asked = texts[0].element.style.font_size
    return f"list {_n(n, 'item')} {_size(_pt(texts[0]), asked)}"


# --------------------------------------------------------------------------- one slide


def _set_ignored(slide, theme: Theme, index: int) -> list[str]:
    took: list[str] = []
    ignored: list[str] = []
    for el, _kind, attr, hint in audit(slide, theme, index):
        label = attr
        if attr == "size" and getattr(el, "style", None) is not None and el.style.font_size:
            label = f"size={el.style.font_size:g}"
        target = took if hint is None else ignored
        if label not in target:
            target.append(label)
    out = []
    if took:
        out.append("took " + " ".join(took))
    if ignored:
        out.append("ignored " + " ".join(ignored))
    return out


def _slide_line(
    deck: Deck, slide, items: list[Placed], theme: Theme, i: int
) -> tuple[str, int | None, str | None, str | None]:
    """(the fit line, the percent of the body left free when the slide counts as sparse, else ``None``, the
    dead-space message, else ``None``, the hollow-cards message, else ``None``)."""
    n = i + 1
    if slide.html is not None:
        shapes = sum(1 for p in items if not _chrome(p))
        return f"slide {n}: html, {_n(shapes, 'shape')}", None, None, None
    fit: dict[str, Any] = deck.attrs.get("_fit", {}).get(i) or {}
    kind, body = fit.get("kind"), fit.get("body")
    asked, dense_k = fit.get("asked") or {}, float(fit.get("dense_k") or 1.0)
    if kind in ("cover", "section"):
        return (
            _cover_line(slide, items, theme, n, kind, extra=_set_ignored(slide, theme, i)),
            None,
            None,
            None,
        )

    inner = [p for p in items if not _chrome(p)]
    cards = [p for p in inner if isinstance(p.element, Container)]
    tops = [c for c in cards if not any(_inside(c, o) for o in cards)]
    kpis = [c for c in tops if "kpi" in c.element.classes]
    step_cards = [c for c in cards if "steps-card" in c.element.classes]
    boxes = [
        c
        for c in tops
        if "kpi" not in c.element.classes
        and "steps-card" not in c.element.classes
        and not {"diagram", "group"} & set(c.element.classes)
    ]
    arrows = [p for p in inner if isinstance(p.element, Shape) and "steps-arrow" in p.element.classes]
    chev = [
        p
        for p in inner
        if isinstance(p.element, Shape)
        and p.element.shape == "chevron"
        and "steps-arrow" not in p.element.classes
    ]
    parts: list[tuple[str, list[str]]] = []
    if slide.lead is not None and slide.lead.paragraphs and word_of(slide.classes) != "quote":
        parts.append(("lead", []))  # (an @quote slide draws its lead as the quotation)
    if kpis:
        parts.append(_kpi(kpis, inner, body, asked, theme))
    if arrows:
        parts.append(_steps(arrows, step_cards, inner, body, theme, dense_k))
    if chev:
        parts.append(_chevron(chev, theme))
    if kind == "rows":
        bars = [p for p in inner if isinstance(p.element, Shape) and "rows" in p.element.classes]
        size = _size(_pt(bars[0]), _asked(theme, "body", dense_k)) if bars else ""
        parts.append((f"rows {_n(len(bars), 'bar')} {size}".rstrip(), []))
    if boxes and not arrows:
        parts.append(_boxes(boxes, inner, theme, dense_k))
    for p in inner:
        el = p.element
        if isinstance(el, Table):
            parts.append(_table(p, theme, dense_k))
        elif isinstance(el, Chart):
            parts.append(_chart(el))
        elif isinstance(el, (Image, Media)):
            parts.append(("video" if getattr(el, "kind", "") == "video" else "image", []))
        elif isinstance(el, Code):
            parts.append(("code", []))
        elif isinstance(el, Raw):
            parts.append((el.kind or "diagram", []))
    loose = [
        p
        for p in inner
        if isinstance(p.element, Text)
        and p.element.role == "body"
        and p.element.paragraphs
        and not p.element.attrs.get("chart_note")
        and not any(_inside(p, c) for c in cards)
    ]
    if loose and kind != "rows":
        if "callout" in loose[0].element.classes and len(loose) == 1:
            parts.append(("callout", []))
        else:
            parts.append((_list(loose, theme, dense_k), []))
    form = fit_part(slide, kind, inner, fit)  # DL3b part 2: @iconlist @quote @split @heatmap ...
    if form is not None:
        keep = [p for p in parts if p[0] == "lead"]
        parts = [*keep, form] if kind in COMPOSED else [form, *parts]
    if kind == "vocab" and fit.get("vocab"):
        parts = [p for p in parts if p[0] == "lead"] + [_vocab(fit["vocab"], theme, dense_k)]
    if kind == "free":
        pinned = sum(1 for e in slide.elements if getattr(e, "box", None) is not None and e.box.x is not None)
        drawn = sum(1 for e in slide.elements if isinstance(e, Shape))
        head = f"free {_n(len(slide.elements), 'block')}, {pinned} pinned" + (
            f", {_n(drawn, 'shape')}" if drawn else ""
        )
        area = []  # what `%` refers to: the body under the title, in inches
        if body and body[2] > 0 and body[3] > 0:
            k = EMU_PER_INCH
            area = [f"free area {body[0] / k:.1f},{body[1] / k:.1f} {body[2] / k:.1f}x{body[3] / k:.1f}in"]
        parts = [(head, area)] + [p for p in parts if p[0] == "lead"]
    bar_in: list[Placed] = []
    if slide.conclusion is not None and slide.conclusion.paragraphs and body:
        bar = next((p for p in items if isinstance(p.element, Text) and p.element.role == "conclusion"), None)
        if bar is not None and bar.y < body[1] + body[3]:  # moved up into the body (table + bar)
            parts.append(("conclusion bar attached", []))
            bar_in = [bar]
    names = " + ".join(name for name, _ in parts) or "title only"
    facts = [f for _, fs in parts for f in fs]
    seen = [*(p for p in inner if not isinstance(p.element, Shape) or p.element.shape != "line"), *bar_in]
    free = _free(body, seen)
    share = _free_share(body, seen) if inner and kind not in ("free",) else None
    sparse = round(share * 100) if share is not None and share > theme.layout.sparse_note else None
    if sparse is None and free and kind not in ("free",):
        facts.append(free)
    facts += _set_ignored(slide, theme, i)
    if (
        slide.conclusion is not None and slide.conclusion.paragraphs
    ):  # the bar text size (never under the body)
        bar = next((p for p in items if isinstance(p.element, Text) and p.element.role == "conclusion"), None)
        if bar is not None and (bar_pt := _pt(bar)):
            facts.append(f"bar {_size(bar_pt)}")
    if sparse is not None:  # the composition cue ends the line (it replaces the plain free-space fact)
        facts.append(f"sparse: {sparse}% free")
    dead: str | None = None
    if inner and kind not in ("free",) and word_of(slide.classes) != "quote":
        texts = [  # the lead, a conclusion bar or caption in the body are content for the reader
            p
            for p in items
            if isinstance(p.element, Text)
            and p.element.role in ("lead", "conclusion", "caption")
            and body
            and p.y + p.h > body[1]
            and p.y < body[1] + body[3]
        ]
        content = [*inner, *bar_in, *(t for t in texts if t not in inner)]
        share = dead_share(body, content, theme)
        if share is not None and theme.layout.dead_space > 0 and share >= theme.layout.dead_space - 1e-9:
            dead = DEAD[1].format(pct=round(share * 100))
        elif (rect := dead_rect(body, content, theme)) is not None:
            dead = DEAD_RECT_MSG.format(pct=round(rect[0] * 100), where=rect[1])
    hollow: str | None = None
    judged = [
        *boxes,
        *step_cards,
        *(
            p
            for p in inner
            if isinstance(p.element, Text)
            and "iconlist" in p.element.classes
            and (p.style.fill or p.style.line)
        ),
    ]
    if (
        theme.layout.hollow_cards > 0
        and judged
        and kind not in ("free", "rows")
        and dense_k >= 1.0
        and word_of(slide.classes) != "quote"
    ):
        got = hollow_fill(inner, judged, theme)
        if _anatomy(judged) == "open":
            got = None  # no box is drawn: nothing can look hollow
        if got is not None and got[0] < theme.layout.hollow_cards - 1e-9:
            hollow = HOLLOW[1].format(pct=round(got[0] * 100))
    return f"slide {n}: " + ", ".join([names, *facts]), sparse, dead, hollow


def _cover_line(slide, items: list[Placed], theme: Theme, n: int, kind: str, extra: list[str]) -> str:
    title = next((p for p in items if isinstance(p.element, Text) and p.element.role == "title"), None)
    sub = next(
        (p for p in items if isinstance(p.element, Text) and p.element.role in ("subtitle", "lead")), None
    )
    facts = []
    if title is not None:
        explicit = slide.title.style.font_size if slide.title and slide.title.style else None
        facts.append("title " + _size(_pt(title), explicit or _asked(theme, "cover-title", 1.0)))
    if sub is not None:
        facts.append("subtitle " + _size(_pt(sub)))
    if kind == "cover":
        anchored = theme.cover_band_h > 0 and not (
            title is not None and slide.title.style and slide.title.style.font_size
        )
        facts.append("band composed" if anchored else "centred block")
    return f"slide {n}: {kind}, " + ", ".join([*facts, *extra])


def fit_report(deck: Deck, placed: list[list[Placed]], theme: Theme) -> tuple[list[str], list[Diagnostic]]:
    """(one fit line per slide, one ``sparse`` info per slide that stays sparse). Never raises.

    A slide the map cannot read gets ``(no fit data)``. The info is level ``info`` (a composition cue must not
    cost a rebuild); its percent is the one printed at the end of the slide's fit line."""
    out: list[str] = []
    diags: list[Diagnostic] = []
    rule, msg, hint = SPARSE
    for i, (slide, items) in enumerate(zip(deck.slides, placed, strict=False)):
        try:
            line, sparse, dead, hollow = _slide_line(deck, slide, items, theme, i)
        except Exception:
            out.append(f"slide {i + 1}: (no fit data)")
            continue
        out.append(line)
        if hollow is not None:
            h_rule, _, h_hint = HOLLOW
            diags.append(
                Diagnostic(level="info", message=hollow, slide=i + 1, rule=h_rule, hint=h_hint.format())
            )
        if dead is not None:
            d_rule, _, d_hint = DEAD
            diags.append(
                Diagnostic(
                    level="info",  # composition advice: it must not cost a rebuild the author cannot win
                    message=dead,
                    slide=i + 1,
                    rule=d_rule,
                    hint=d_hint,
                )
            )
            continue  # the warning carries the composition cue: no second `sparse` info
        if sparse is not None:
            diags.append(
                Diagnostic(
                    level="info",
                    message=msg.format(n=i + 1, pct=sparse),
                    slide=i + 1,
                    rule=rule,
                    hint=hint.format(cap=theme.layout.grow_max),
                )
            )
    return out, diags


def fit_lines(deck: Deck, placed: list[list[Placed]], theme: Theme) -> list[str]:
    """One line per slide (see ``fit_report``)."""
    return fit_report(deck, placed, theme)[0]


__all__ = ["fit_lines", "fit_report"]
