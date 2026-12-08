"""Free text beside a figure (``layout.beside_text``): a short list next to a chart, table or image.

The grid gives the text the figure's whole height, so a few bullets sat top-anchored at the body size in a
column that stayed three quarters empty (a dead quadrant) and were the smallest type on the slide. This final
pass, token driven and geometry only, works on a body that holds one figure and one column of plain body text:

* the text grows (one common factor, never onto a new wrapped line, never past ``layout.grow_max`` x its role
  size or ``beside_text_max_pt``) while the block stays within ``beside_text_fill`` of the figure's height;
* the block is then centred on the figure (``layout.beside_text_valign=middle``; ``top`` keeps the top edge).

Explicit author input wins: a ``{x y w h}`` box, an own font size or a class on the text, a vertical
alignment, a fill or border, ``layout.grow=off`` and ``layout.body_valign=top`` leave it as it is.
"""

from __future__ import annotations

import math

from ..ir import Chart, Placed, Table, Text
from ..theme import LayoutTokens
from ..units import EMU_PER_PT
from . import measure
from .grid import Rect
from .l3fill import _body_items, _text_pad
from .vcentre import _roots

_FIGURES = (Chart, Table)  # a picture is drawn at the top of its cell (its rect is not what is seen)


def fill_beside_text(out: list[Placed], body: Rect, lt: LayoutTokens) -> list[Placed]:
    try:
        return _fill(out, body, lt)
    except Exception:  # never raise on bad input
        return out


def _own_size(el) -> bool:
    return bool(getattr(el, "style", None) and el.style.font_size) or any(
        q.style is not None and q.style.font_size for q in getattr(el, "paragraphs", [])
    )


def _fill(out: list[Placed], body: Rect, lt: LayoutTokens) -> list[Placed]:
    if not lt.beside_text or not lt.grow or lt.body_valign == "top" or body.h <= 0:
        return out
    roots = _roots(_body_items(out, body))
    figs = [p for p in roots if isinstance(p.element, _FIGURES)]
    texts = sorted((p for p in roots if p not in figs), key=lambda p: p.y)
    if len(figs) != 1 or not texts or len(texts) > 2:
        return out
    fig = figs[0]
    for p in texts:
        el = p.element
        if (
            not isinstance(el, Text)
            or el.role != "body"
            or not el.paragraphs
            or el.classes
            or el.box is not None
            or _own_size(el)
            or p.style.valign not in (None, "top")
            or p.style.fill
            or p.style.line
            or abs(p.x - texts[0].x) > 2
            or abs(p.w - texts[0].w) > 2
            or not (p.x + p.w <= fig.x + 2 or fig.x + fig.w <= p.x + 2)  # beside, not above / below
        ):
            return out
    if fig.h <= 0 or any(p.y < fig.y - 2 or p.y + p.h > fig.y + fig.h + 2 for p in texts):
        return out
    from .engine import _text_h

    pads = [_text_pad(p) for p in texts]
    gaps = [b.y - (a.y + _text_h(a)) for a, b in zip(texts, texts[1:], strict=False)]
    g = measure.para_gap()
    cur_pt = max((p.style.font_size or 18) * p.font_scale for p in texts)
    base_pt = max((p.style.font_size or 18) for p in texts)
    target = round(lt.beside_text_fill * fig.h)

    def height(s: float) -> int:
        h = sum(
            round(
                measure.paragraphs_height(
                    p.element.paragraphs, p.w - 2 * pad, p.style, p.font_scale * s, gap=g
                )
            )
            + 2 * pad
            for p, pad in zip(texts, pads, strict=True)
        )
        return h + round(sum(max(x, 0) for x in gaps) * s)

    def shape(q, st, width: float, size: float) -> tuple[int, float]:
        """(lines, last line width in em) of paragraph ``q`` as the viewer lays it out (LibreOffice: a gap
        between CJK and Latin text, no joiners between CJK characters)."""
        bold = bool((q.style and q.style.bold) or st.bold)
        segs = measure._viewer_segments(measure.para_segments(q, bold), lt.cjk_latin_gap)
        return measure._lines_tail(segs, width, size, st.font, 0.0)

    def wraps_ok(s: float, strict: bool) -> bool:
        """``strict``: a paragraph that is one line stays one line (one that already wrapped may wrap more).
        Otherwise any paragraph may wrap, but none ends in a stub (last line under ``cjk_phrase_tail``)."""
        if s <= 1.0:
            return True
        for p, pad in zip(texts, pads, strict=True):
            w = (p.w - 2 * pad) / EMU_PER_PT
            size = (p.style.font_size or 18) * p.font_scale
            for q in p.element.paragraphs:
                ind = measure.list_indent(size, q.level)[0] / EMU_PER_PT if q.marker else 0.0
                avail = w - ind
                was = shape(q, p.style, avail, size)[0]
                n, tail = shape(q, p.style, avail * (1.0 - lt.l3_wrap_margin), size * s)
                if strict and was == 1 and n > 1:
                    return False
                if not strict and n > 1 and tail * size * s < max(lt.cjk_phrase_tail, 0.3) * avail:
                    return False
        return True

    s_top = measure.grow_cap(lt, base_pt, cur_pt, lt.beside_text_max_pt)
    step = max(lt.l3_grow_step, 0.01)
    n = int((s_top - 1.0) / step + 1e-9)
    best = 1.0
    for strict in (True, False) if lt.beside_text_wrap else (True,):
        if strict is False and best >= 1.0 + lt.beside_text_min_gain:
            break
        for i in range(n + 1):
            s = max(math.floor((s_top - i * step) * 10000 + 1e-6) / 10000, 1.0)
            if s > best and s > 1.0 and wraps_ok(s, strict) and height(s) <= target:
                best = s
                break
    total = height(best)
    if total > fig.h:
        return out  # the text is taller than the figure: nothing to centre
    if best <= 1.0 and lt.beside_text_valign == "top":
        return out
    top = fig.y + (round((fig.h - total) / 2) if lt.beside_text_valign != "top" else 0)
    res: dict[int, Placed] = {}
    y = top
    for k, (p, pad) in enumerate(zip(texts, pads, strict=True)):
        fs = p.font_scale * best
        h = (
            round(measure.paragraphs_height(p.element.paragraphs, p.w - 2 * pad, p.style, fs, gap=g))
            + 2 * pad
        )
        res[id(p)] = p.model_copy(update={"y": y, "h": h, "font_scale": round(fs, 4)})
        y += h + (round(max(gaps[k], 0) * best) if k < len(gaps) else 0)
    return [res.get(id(p), p) for p in out]
