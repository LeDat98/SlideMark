"""``layout.kpi_fill``: a KPI row or grid that is the main block of the body uses the body.

* ``off``: nothing here runs; the older lone-row passes decide.
* ``grow``: the cards grow in height until their content fills at least ``kpi_fill_min`` of them (or the body
  is used up), the numbers, labels and notes grow with them (caps: ``kpi_fill_value_max_pt``,
  ``kpi_lone_text_max_pt``), content is centred in the card and the block sits in the body. Another block
  (a list under the cards) keeps its height; the cards take the rest of the body.
* ``open`` (default): no card box, one very large number size (``kpi_open_value_max_pt``), thin rules between
  the columns (``kpi_open_rule``), the whole block centred in the body. A deck that states the look of its
  KPI boxes (a ``card.*`` / ``kpi.fill`` token, ``{fill=}``, a class with a box look, CSS) keeps the boxes:
  it is laid out as ``grow``.

In both: every non-hero number has ONE size (the largest that fits the narrowest card and the height); a
hero number is ``kpi_hero_boost`` x bigger where it fits; a label never exceeds ``kpi_label_ratio`` x its
number; a long label wraps (at most ``kpi_label_lines`` lines at the floor ``kpi_label_min_pt``) instead of
shrinking the number. Geometry only; never raises: anything unexpected returns the items unchanged.
"""

from __future__ import annotations

import math

from ..ir import Container, Placed, Shape, Style, Text
from ..theme import LayoutTokens
from ..units import EMU_PER_PT, to_emu
from . import kpirow, measure
from .grid import Rect
from .kpiunit import value_em
from .l3fill import _apply, _body_items, _kpi_parts, _lone_geometry, _value_fit


def fill_kpi(out: list[Placed], body: Rect, lt: LayoutTokens, boxed: bool = False) -> list[Placed]:
    """``out`` with the KPI block of the body laid out by ``layout.kpi_fill`` (``off``: unchanged).
    ``boxed``: the deck stated the look of its KPI boxes, so ``open`` keeps them (it lays out as ``grow``)."""
    if lt.kpi_fill == "off":
        return out
    try:
        return _fill(out, body, lt, boxed)
    except Exception:  # never raise on bad input
        return out


def _label_pt(v: float, labels: list[Placed], lt: LayoutTokens, ratio: float | None = None) -> float:
    """Label size for a number of ``v`` pt: at most ``ratio`` (``kpi_label_ratio``) x the number, within the
    caps, and stepped down to the floor while the longest label needs more than ``kpi_label_lines`` lines."""
    lo = min(lt.kpi_label_min_pt, v)
    r = lt.kpi_label_ratio if ratio is None else ratio
    pt = max(min(v * r, max(lt.kpi_lone_text_max_pt, lo)), lo)
    while pt > lo:
        lines = 0
        for h in labels:
            w = max(h.w / EMU_PER_PT * lt.kpi_fit_margin, 1.0)
            lines = max(lines, math.ceil(measure.text_em(h.element.paragraphs[0].plain, bold=True) * pt / w))
        if lines <= lt.kpi_label_lines:
            break
        pt -= 0.5
    return max(pt, lo)


def _rebalance(parts: list, lt: LayoutTokens) -> list:
    """A single row whose columns are weighted (a hero 2x wide) so the widest number would shrink:
    the columns share the row width by the em width of their numbers (a hero counts ``kpi_hero_boost`` x).
    Returns new ``(card, label, text)`` tuples with the new x / w, or ``parts`` when it does not help."""
    if len(parts) < 2:
        return parts
    cards = [c for c, _h, _m in parts]
    gaps = [b.x - (a.x + a.w) for a, b in zip(cards, cards[1:], strict=False)]
    if any(g < 0 for g in gaps) or len({c.y for c in cards}) != 1:
        return parts
    total = sum(c.w for c in cards)
    em = []
    for c, _h, m in parts:
        p0 = m.element.paragraphs[0]
        e = max(value_em(p0, p0.style.font_size or 36), 2.5)
        em.append(e * (lt.kpi_hero_boost if "hero" in c.element.classes else 1.0))
    ws = [round(total * e / sum(em)) for e in em]
    x = cards[0].x
    new = []
    for (c, h, m), w, gap in zip(parts, ws, [*gaps, 0], strict=True):
        ph, pm = h.x - c.x, m.x - c.x
        new.append(
            (
                c.model_copy(update={"x": x, "w": w}),
                h.model_copy(update={"x": x + ph, "w": max(w - 2 * ph, 1)}),
                m.model_copy(update={"x": x + pm, "w": max(w - 2 * pm, 1)}),
            )
        )
        x += w + gap
    old_fit = min(_value_fit(m, lt) for _c, _h, m in parts)
    if min(_value_fit(m, lt) for _c, _h, m in new) < old_fit * 1.15:
        return parts
    return new


def _fill(out: list[Placed], body: Rect, lt: LayoutTokens, boxed: bool = False) -> list[Placed]:
    from .engine import _text_h

    if body.h <= 0:
        return out
    items = _body_items(out, body)
    cards = [p for p in items if isinstance(p.element, Container) and "kpi" in p.element.classes]
    if not cards or any(kpirow.pinned(c.element) for c in cards):
        return out
    parts = _kpi_parts(items, cards)
    if parts is None or all(h.style.fill for _c, h, _m in parts):  # (a `kpi.band` keeps its own layout)
        return out
    orig = parts
    if len({c.y for c in cards}) == 1:
        parts = _rebalance(parts, lt)
    used = {id(c) for c in cards} | {id(p) for part in orig for p in part[1:]}
    others = [p for p in items if id(p) not in used]
    if any(not isinstance(p.element, Text) or not p.element.paragraphs for p in others):
        return out
    # an open row is the only block of the body and has no box look of the deck's own (else: grow)
    open_ = lt.kpi_fill == "open" and not others and not boxed
    top0 = min(c.y for c in cards)
    bottom0 = max(c.y + c.h for c in cards)
    below = bool(others) and min(p.y for p in others) >= bottom0 - 2
    above = bool(others) and max(p.y + p.h for p in others) <= top0 + 2
    if others and not (below or above):
        return out
    o_ext = 0
    o_gap = 0
    if others:
        o_top = min(p.y for p in others)
        o_bot = max(p.y + _text_h(p) for p in others)
        o_ext = o_bot - o_top
        o_gap = round(max(o_top - bottom0 if below else top0 - o_bot, 6 * EMU_PER_PT))
    ys = sorted({c.y for c in cards})
    rows = [[t for t in parts if t[0].y == y] for y in ys]
    rgap = 0
    if len(ys) > 1:
        rgap = round(max(ys[1] - (ys[0] + max(c.h for c, _h, _m in rows[0])), 6 * EMU_PER_PT))
    nrow = len(rows)
    avail = body.h - o_ext - o_gap
    row_max = (avail - rgap * (nrow - 1)) // nrow
    if row_max <= 0:
        return out

    labels = [h for _c, h, _m in parts]
    heroes = ["hero" in c.element.classes for c, _h, _m in parts]
    fits = [_value_fit(m, lt) for _c, _h, m in parts]
    vcap = lt.kpi_open_value_max_pt if open_ else lt.kpi_fill_value_max_pt
    plain = [f for f, hero in zip(fits, heroes, strict=True) if not hero] or fits
    vmax = max(min(min(plain), vcap), 8.0)

    def geometry(v: float, ratio: float):
        values = [
            min(max(v * lt.kpi_hero_boost, v), f, max(vcap, v)) if hero else v
            for f, hero in zip(fits, heroes, strict=True)
        ]
        lab = _label_pt(v, labels, lt, ratio)
        news, hh, mh, pad, gap = _lone_geometry(parts, values, lab, max(lab * lt.kpi_note_ratio, 8.0), lt)
        return values, lab, news, hh, mh, pad, gap

    # the number is the figure: when the height is short the label steps down (to `kpi_label_ratio_min` x
    # the number) before the number does
    r_hi = lt.kpi_label_ratio
    r_lo = min(max(lt.kpi_label_ratio_min, 0.05), r_hi)
    ratios = [r_hi - (r_hi - r_lo) * k / 4 for k in range(5)] if r_lo < r_hi else [r_hi]
    v = vmax
    while True:
        for ratio in ratios:
            g = geometry(v, ratio)
            need = 2 * g[5] + g[3] + g[6] + g[4]
            if need <= row_max:
                break
        if need <= row_max or v <= 8.0:
            break
        v -= 1.0
    _values, _lab, news, hh, mh, pad, gap = g
    content = hh + gap + mh
    if open_:
        card_h = content + 2 * pad
    else:  # the card stops growing when its content would fill less than `kpi_fill_min` of it
        card_h = max(round(need / max(lt.kpi_fill_min, 0.05)), need)
    card_h = max(min(card_h, row_max), 1)
    block = card_h * nrow + rgap * (nrow - 1)
    free = max(body.h - block - o_ext - o_gap, 0)
    top = body.y + round(free * lt.kpi_lone_center)
    top_o = top
    if above:
        top = top_o + o_ext + o_gap
    index = {id(p[0]): i for i, p in enumerate(parts)}
    src = {id(p[0]): orig[i] for i, p in enumerate(parts)}
    res: dict[int, Placed] = {}
    for r, row in enumerate(rows):
        y = top + r * (card_h + rgap)
        for c, _h, _m in row:
            h2, m2 = news[index[id(c)]]
            c0, h0, m0 = src[id(c)]
            c_style = c.style
            if open_:
                c_style = c.style.model_copy(
                    update={"fill": "transparent", "line": "transparent", "line_width": 0, "shadow": False}
                )
            res[id(c0)] = c.model_copy(update={"y": y, "h": card_h, "style": c_style})
            cy = y + (card_h - content) // 2
            res[id(h0)] = h2.model_copy(update={"y": cy, "h": hh})
            own_valign = getattr(c.element.style, "valign", None)  # `{.kpi valign=...}` is honoured
            res[id(m0)] = m2.model_copy(
                update={
                    "y": cy + hh + gap,
                    "h": mh,
                    "style": m2.style.merged(Style(valign=own_valign or "top")),
                }
            )
    if others:
        first = min(p.y for p in others)
        dy = (top + block + o_gap - first) if below else (top_o - first)
        for p in others:
            res[id(p)] = p.model_copy(update={"y": p.y + dy, "h": min(p.h, max(_text_h(p), 1))})
    new = _apply(out, res)
    if open_ and lt.kpi_open_rule:
        new = new + _rules(rows, top, card_h, rgap, lt)
    return new


def _rules(rows, top: int, card_h: int, rgap: int, lt: LayoutTokens) -> list[Placed]:
    """Thin vertical rules between the columns of every row of an open KPI block."""
    w = max(round(to_emu(lt.kpi_open_rule_w)), 1)
    out: list[Placed] = []
    for r, row in enumerate(rows):
        cs = sorted((p[0] for p in row), key=lambda c: c.x)
        y = top + r * (card_h + rgap)
        inset = round(card_h * 0.12)
        for a, b in zip(cs, cs[1:], strict=False):
            x = (a.x + a.w + b.x) // 2 - w // 2
            out.append(
                Placed(
                    element=Shape(shape="rect", attrs={"shape_name": "rule"}),
                    x=x,
                    y=y + inset,
                    w=w,
                    h=max(card_h - 2 * inset, 1),
                    style=Style(fill=lt.kpi_open_rule, line=None),
                )
            )
    return out


__all__ = ["fill_kpi"]
