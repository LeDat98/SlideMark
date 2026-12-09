"""Two anatomies for LIGHT cards (``layout.light_cards``; rubric G-05 white space).

Cards that hold one or two lines read as hollow however the box is cut (stretched, hugged, tiles). The
judges score figure-like slides high: a big icon disc, a heading and a line under it, open on the page. This
final pass gives light cards that anatomy, switched by ``layout.light_cards``:

* ``tiles``: nothing here; ``tiles.py`` keeps its geometry.
* ``icon-top``: the card keeps its box. Its content becomes ONE vertical stack, centred in the card: the icon
  as a large filled disc (``layout.light_cards_disc``; a ``.focal`` card takes ``focal.color``), the heading
  (``light_cards_head`` x), the text, all centred. The disc diameter absorbs the free height so the stack
  fills ``light_cards_fill`` of the card, between ``light_cards_disc_min`` and ``light_cards_disc_max`` (and
  ``light_cards_disc_w`` of the card width). A card without an icon gets heading + text only. The headings
  of a row start on one line (a row shares the disc slot).
* ``open`` (default): the same stack, the box is not drawn (no fill, border or shadow). The rows hug their
  stack and the block is centred in the body; thin rules (``light_cards_rule_w``, colour ``border``)
  separate the columns, and the rows of a grid (``light_cards_hrule``; else a plain gap of at most
  ``light_cards_gap_max``).

``@steps`` cards: the arrow becomes a numbered disc (or its icon) at the stack's top and its text the
heading; the number in front of a heading moves into the disc.

It acts only where the hollow measure (``fit.hollow_fill``, ``layout.hollow_cards``) says the cards are
light, on card rows and grids with no strip, KPI / number cards or shrunk text. The cards keep their
``Container`` item (invisible in ``open``) with ``attrs["_anatomy"]`` so the fit map names the anatomy.
Never raises: anything unexpected returns the items unchanged.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from ..contrast import ratio
from ..ir import Container, Paragraph, Placed, Run, Shape, Style, Text
from ..theme import LayoutTokens, Theme
from ..units import EMU_PER_PT, to_emu
from . import icondisc, measure
from .grid import Rect
from .l3fill import _body_items, _card_rows, _text_pad
from .vfill import _contains

_SKIP_CLASSES = {"kpi", "diagram", "flow", "chevron", "tree"}
MODES = ("icon-top", "open")
_NUM = re.compile(r"^\s*(?:\D{0,12}?\s)?(\d{1,2})\s*[.:：)、-]?\s+(\S.*)$", re.S)


def light_cards(
    out: list[Placed],
    body: Rect,
    lt: LayoutTokens,
    theme: Theme,
    explicit=None,
    bg: str | None = None,
    sink: dict[str, str] | None = None,
) -> list[Placed]:
    """``explicit(element)``: the author sized that text (it keeps its size). ``bg`` / ``ink``: the slide's
    own background and the text colours it needs (``theme.slide_ink``) for ``open`` cards on a dark slide."""
    if lt.light_cards not in MODES or body.h <= 0:
        return out
    try:
        return _run(out, body, lt, theme, explicit or (lambda e: False), bg, sink or {})
    except Exception:
        return out


@dataclass
class _Card:
    c: Placed
    icon: Placed | None
    head: Placed | None
    bodies: list[Placed]
    arrow: Placed | None = None
    focal: bool = False
    # geometry (set by the planner)
    hh: int = 0
    hs: list[int] = field(default_factory=list)
    k: float = 1.0
    num: str | None = None
    head0: Placed | None = None  # the card's own heading item (as it came)
    synth: bool = False  # the heading is the arrow's text (a new item), not the card's own


def _focal(c: Placed) -> bool:
    cls = c.element.classes or []
    return "focal" in cls or ("hero" in cls and "kpi" not in cls)


def _run_pt(p: Placed) -> float:
    best = 0.0
    for para in p.element.paragraphs or []:
        sizes = [r.size for r in para.runs if r.size and r.text.strip()]
        if para.style is not None and para.style.font_size:
            sizes.append(para.style.font_size)
        if sizes:
            best = max(best, *(float(x) for x in sizes))
    return best * p.font_scale


def _pt_of(p: Placed) -> float:
    return float(p.style.font_size or 18) * p.font_scale


def _need(p: Placed, w: int, scale: float, paras=None) -> int:
    pad = _text_pad(p)
    h = measure.paragraphs_height(
        paras if paras is not None else p.element.paragraphs,
        w - 2 * pad,
        p.style,
        scale,
        gap=measure.element_gap(p.element),
    )
    return round(h) + 2 * pad


def _is_light(items: list[Placed], judged: list[Placed], lt: LayoutTokens, theme: Theme) -> bool:
    from ..fit import hollow_fill  # (fit imports the layout)

    if lt.hollow_cards <= 0:
        return False
    got = hollow_fill([p for p in items if not isinstance(p.element, Container)] + judged, judged, theme)
    return got is not None and got[0] < lt.hollow_cards - 1e-9


def _collect(out: list[Placed], body: Rect, lt: LayoutTokens, theme: Theme):
    """(cards, rows, owned) of a light card group alone in the body, else ``None``."""
    items = _body_items(out, body)
    boxes = [p for p in items if isinstance(p.element, Container)]
    tops = [p for p in boxes if not any(q is not p and _contains(q, p) for q in boxes)]
    if len(tops) < 2 or len(tops) > 8:
        return None
    if any((_SKIP_CLASSES & set(c.element.classes)) or getattr(c.element, "box", None) for c in tops):
        return None
    arrows = [p for p in items if isinstance(p.element, Shape) and "steps-arrow" in p.element.classes]
    steps = [c for c in tops if "steps-card" in c.element.classes]
    if steps and len(steps) != len(tops):
        return None
    if steps and len(arrows) != len(steps):
        return None
    tol = to_emu("0.03in")
    cards: list[_Card] = []
    owned = {id(c) for c in tops} | {id(a) for a in arrows}
    for c in tops:
        inn = [p for p in items if p is not c and _contains(c, p) and not isinstance(p.element, Container)]
        if not inn:
            return None
        if any(not isinstance(p.element, (Text, Shape)) or getattr(p.element, "box", None) for p in inn):
            return None
        icons = [p for p in inn if isinstance(p.element, Shape) and p.element.shape == "icon"]
        heads = [p for p in inn if isinstance(p.element, Text) and p.element.role == "heading"]
        bodies = sorted(
            (p for p in inn if isinstance(p.element, Text) and p.element.role != "heading"),
            key=lambda p: p.y,
        )
        if len(icons) > 1 or len(heads) > 1 or len(icons) + len(heads) + len(bodies) != len(inn):
            return None
        if any(
            p.style.fill not in (None, "", "none") for p in [*heads, *bodies]
        ):  # a strip or a filled text: not an open stack
            return None
        if any(p.font_scale < 0.99 for p in [*heads, *bodies]):  # shrunk to fit: a dense card
            return None
        if any(_run_pt(p) >= lt.hollow_number_pt for p in bodies):  # a number card
            return None
        if not heads and not bodies:
            return None
        arrow = None
        if steps:
            mid = c.x + c.w / 2
            near = [a for a in arrows if a.x <= mid <= a.x + a.w and a.y + a.h <= c.y + tol]
            if len(near) != 1:
                return None
            arrow = near[0]
        cards.append(_Card(c, icons[0] if icons else None, heads[0] if heads else None, bodies, arrow))
        cards[-1].head0 = heads[0] if heads else None
        owned |= {id(p) for p in inn}
        cards[-1].focal = _focal(c)
    for p in items:
        if id(p) in owned:
            continue
        return None  # a badge, arrow, table or loose text shares the body
    rows = _card_rows([k.c for k in cards])
    if any(
        max(c.y for c in r) - min(c.y for c in r) > tol or max(c.h for c in r) - min(c.h for c in r) > tol
        for r in rows
    ):
        return None
    by_id = {id(k.c): k for k in cards}
    krows = [sorted((by_id[id(c)] for c in r), key=lambda k: k.c.x) for r in rows]
    judged = [k.c for k in cards]
    if not _is_light(items, judged, lt, theme):
        return None
    return cards, krows, owned


def disc_fill(theme: Theme, lt: LayoutTokens, focal: bool, back: str | None) -> str:
    """The disc colour: ``focal.color`` on the focal card, else ``layout.light_cards_disc``; a colour that
    does not stand off its backing (a dark slide, a same-colour card) gives way to the next brand colour."""
    first = theme.focal_color if (focal and theme.focal_color) else lt.light_cards_disc
    bh = theme.hexval(back) or theme.hexval("bg")
    if focal and theme.focal_color and (hx := theme.hexval(first)) and bh and ratio(hx, bh) >= 1.5:
        return first  # the one key card keeps its colour
    for cand in dict.fromkeys([first, "accent", "secondary", "fg", "bg"]):
        hx = theme.hexval(cand)
        if hx is None or bh is None or ratio(hx, bh) >= 3.0:
            return cand
    return first


def _align_paras(paras: list[Paragraph]) -> list[Paragraph]:
    out = []
    for p in paras:
        if p.style is not None and p.style.align not in (None, "center"):
            p = p.model_copy(update={"style": p.style.model_copy(update={"align": "center"})})
        out.append(p)
    return out


def _step_heading(k: _Card) -> tuple[list[Paragraph], str | None]:
    """The heading paragraphs of a step (its arrow's text) and the number in front of it, if any."""
    paras = list(k.arrow.element.paragraphs)
    if not paras or not paras[0].runs:
        return paras, None
    first = paras[0].runs[0]
    m = _NUM.match(first.text) if len(paras[0].runs) == 1 else None
    if m is None:
        return paras, None
    run = first.model_copy(update={"text": m.group(2)})
    paras[0] = paras[0].model_copy(update={"runs": [run]})
    return paras, m.group(1)


def _run(
    out: list[Placed],
    body: Rect,
    lt: LayoutTokens,
    theme: Theme,
    explicit,
    bg: str | None,
    sink: dict[str, str],
) -> list[Placed]:
    got = _collect(out, body, lt, theme)
    if got is None:
        return out
    cards, rows, _owned = got
    mode = lt.light_cards
    mx = to_emu("0.12in")
    # --- the text of every card at its final width
    for k in cards:
        tw = k.c.w - 2 * mx
        if k.arrow is not None and k.head is not None:  # the arrow only carries the number
            plain = "".join(q.plain for q in k.arrow.element.paragraphs).strip()
            m = re.fullmatch(r"\D{0,12}?\s?(\d{1,2})\D{0,3}", plain)
            k.num = m.group(1) if m else None
            hp0 = list(k.head.element.paragraphs)
            if hp0 and len(hp0[0].runs) == 1 and (mh := _NUM.match(hp0[0].runs[0].text)):
                if k.num is None or mh.group(1) == k.num:
                    k.num = k.num or mh.group(1)
                    run = hp0[0].runs[0].model_copy(update={"text": mh.group(2)})
                    hp0[0] = hp0[0].model_copy(update={"runs": [run]})
                    k.head = k.head.model_copy(
                        update={"element": k.head.element.model_copy(update={"paragraphs": hp0})}
                    )
        elif k.arrow is not None:
            k.synth = True
            paras, k.num = _step_heading(k)
            ref = k.bodies[0] if k.bodies else k.arrow
            bsz = max((_pt_of(b) for b in k.bodies), default=0.0)
            asz = _pt_of(k.arrow)
            size = max(asz, bsz)
            st = ref.style.model_copy(
                update={"bold": True, "font_size": size, "align": "center", "valign": "top", "fill": None}
            )
            if k.arrow.style.color and k.arrow.style.color != ref.style.color:
                st = st.model_copy(update={"color": ref.style.color})
            head = Placed(
                element=Text(role="heading", paragraphs=paras, attrs={"shape_name": "Step heading"}),
                x=k.c.x + mx,
                y=k.c.y,
                w=tw,
                h=0,
                style=st,
                font_scale=1.0,
            )
            k.head = head
        if k.head is not None:
            h0 = _need(k.head, tw, k.head.font_scale)
            bsz = max((_pt_of(b) for b in k.bodies), default=0.0)
            kk = lt.light_cards_head
            if explicit(k.head.element) or (bsz and _pt_of(k.head) * kk > lt.light_cards_head_max * bsz):
                kk = 1.0  # an author size, or a heading the passes before already made big
            h1 = _need(k.head, tw, k.head.font_scale * kk)
            k.k = kk if h1 <= 1.6 * h0 + 1 else 1.0
            k.hh = _need(k.head, tw, k.head.font_scale * k.k)
        k.hs = [_need(b, tw, b.font_scale) for b in k.bodies]
    if (
        len({k.k for k in cards if k.head is not None}) > 1
    ):  # one heading size for the group: the smallest growth
        kmin = min(k.k for k in cards if k.head is not None)
        for k in cards:
            if k.head is not None:
                k.k = kmin
                k.hh = _need(k.head, k.c.w - 2 * mx, k.head.font_scale * kmin)
    hp = max((_pt_of(k.head) * k.k for k in cards if k.head is not None), default=18.0)
    gd = round(lt.light_cards_gap * hp * EMU_PER_PT)
    gt = round(lt.light_cards_text_gap * hp * EMU_PER_PT)
    gb = gt // 2

    def body_h(k: _Card) -> int:
        return sum(k.hs) + gb * max(len(k.hs) - 1, 0)

    def text_h(rw: list[_Card]) -> int:
        hh = max((k.hh for k in rw), default=0)
        bb = max((body_h(k) for k in rw), default=0)
        return hh + (gt if hh and bb else 0) + bb

    # --- the card rows (`@steps`: the card takes the arrow row's room too)
    row_top = [rw[0].c.y for rw in rows]
    row_h = [rw[0].c.h for rw in rows]
    if rows[0][0].arrow is not None:
        row_h[0] += row_top[0] - body.y
        row_top[0] = body.y
    # --- the disc: one diameter for the group, from the free height of the tightest row
    want_disc = any(k.icon is not None or k.arrow is not None for k in cards)
    dmax = to_emu(lt.light_cards_disc_max)
    dmin = min(to_emu(lt.light_cards_disc_min), dmax)
    d = dmax
    if want_disc:
        for i, rw in enumerate(rows):
            free = round(lt.light_cards_fill * row_h[i]) - text_h(rw) - gd
            d = min(d, free)
        d = min(d, round(lt.light_cards_disc_w * min(k.c.w for k in cards)))
        if d < dmin:
            tight = any(text_h(rw) + gd + dmin > 0.92 * h for rw, h in zip(rows, row_h, strict=True))
            d = 0 if tight else dmin
        d = min(d, dmax)
    else:
        d = 0
    slot = d + gd if d else 0
    stack = [slot + text_h(rw) for rw in rows]
    if any(s > h - to_emu("0.1in") for s, h in zip(stack, row_h, strict=True)):
        return out  # even without a disc the content does not fit the card: leave the layout alone
    # --- row rectangles
    pv = max(round(gd * 0.6), to_emu("0.1in"))
    tops: list[int]
    heights: list[int]
    if mode == "open":
        heights = [s + 2 * pv for s in stack]
        gap0 = min(
            (rows[i + 1][0].c.y - rows[i][0].c.y - rows[i][0].c.h for i in range(len(rows) - 1)), default=0
        )
        cap = to_emu(lt.light_cards_gap_max)
        free = body.h - sum(heights)
        gap = 0 if len(rows) == 1 else min(max(free // max(len(rows) - 1, 1), gap0), cap)
        total = sum(heights) + gap * (len(rows) - 1)
        y = body.y + max((body.h - total) // 2, 0)
        tops = []
        for h in heights:
            tops.append(y)
            y += h + gap
    else:
        heights, tops = row_h, row_top
    open_dark = mode == "open" and bool(sink)  # no card behind the text: the slide's own ink
    tint = {"color": sink["color"]} if open_dark else {}
    res: dict[int, Placed] = {}
    drop: set[int] = set()
    after: dict[int, list[Placed]] = {}
    mark = {"_anatomy": mode}
    disc_at: dict[int, tuple[int, int]] = {}  # card -> its disc's corner (for the arrows of open `@steps`)
    for rw, top, hgt, st_h in zip(rows, tops, heights, stack, strict=True):
        y0 = top + (hgt - st_h) // 2
        hh = max((k.hh for k in rw), default=0)
        for k in rw:
            c = k.c
            style = c.style
            if mode == "open":
                style = style.model_copy(
                    update={
                        "fill": None,
                        "line": None,
                        "shadow": None,
                        "radius": None,
                        "shape": None,
                        "border_top": None,
                        "border_right": None,
                        "border_bottom": None,
                        "border_left": None,
                    }
                )
            res[id(c)] = c.model_copy(
                update={
                    "y": top,
                    "h": hgt,
                    "style": style,
                    "element": c.element.model_copy(update={"attrs": {**c.element.attrs, **mark}}),
                }
            )
            extra: list[Placed] = []
            cx = c.x + c.w // 2
            if d:
                back = c.style.fill if mode == "icon-top" else bg
                disc = disc_fill(theme, lt, k.focal, back)
                dx, dy = cx - d // 2, y0
                disc_at[id(c)] = (dx, dy)
                if k.icon is not None:
                    attrs = dict(k.icon.element.attrs)
                    name = str(attrs.get("icon", ""))
                    own = attrs.get("disc")
                    if own and str(own).lower() not in icondisc._OFF:
                        disc = str(own)
                    shape = icondisc.icon_shape(theme, lt, name, disc).model_copy(
                        update={"classes": list(k.icon.element.classes)}
                    )
                    if disc != own:  # the anatomy's own disc: the importer reads it back as no `disc=`
                        shape.attrs["disc_name"] = icondisc.DERIVED_NAME
                    ink = icondisc.ink(theme, disc, "bg")
                    extra.append(
                        k.icon.model_copy(
                            update={
                                "element": shape,
                                "x": dx,
                                "y": dy,
                                "w": d,
                                "h": d,
                                "style": Style(fill=ink),
                            }
                        )
                    )
                    drop.add(id(k.icon))
                    res.pop(id(k.icon), None)
                elif k.arrow is not None:
                    a = k.arrow
                    ink = icondisc.ink(theme, disc, "bg")
                    if a.element.attrs.get("icon"):
                        shape = icondisc.icon_shape(theme, lt, str(a.element.attrs["icon"]), disc)
                        shape.attrs["disc_name"] = icondisc.DERIVED_NAME
                        extra.append(
                            Placed(
                                element=shape.model_copy(update={"classes": ["steps-arrow"]}),
                                x=dx,
                                y=dy,
                                w=d,
                                h=d,
                                style=Style(fill=ink),
                            )
                        )
                    else:
                        digit = k.num or str(sum(len(r_) for r_ in rows[: rows.index(rw)]) + rw.index(k) + 1)
                        el = Shape(
                            shape="ellipse",
                            classes=["steps-arrow", "steps-disc"],
                            paragraphs=[Paragraph(runs=[Run(text=digit, bold=True)])],
                            # (named like the arrow it replaces: the importer folds the step back from it)
                            attrs={"shape_name": a.element.attrs.get("shape_name") or f"Step {digit} arrow"},
                        )
                        extra.append(
                            Placed(
                                element=el,
                                x=dx,
                                y=dy,
                                w=d,
                                h=d,
                                style=Style(
                                    fill=disc,
                                    color=ink,
                                    bold=True,
                                    align="center",
                                    valign="middle",
                                    font_size=round(d / EMU_PER_PT * 0.42, 1),
                                    padding="0pt",
                                    line=None,
                                ),
                            )
                        )
            if k.arrow is not None:
                drop.add(id(k.arrow))
            ty = y0 + slot
            if k.head is not None:
                hp_ = k.head.model_copy(
                    update={
                        "x": c.x + mx,
                        "y": ty,
                        "w": c.w - 2 * mx,
                        "h": k.hh,
                        "font_scale": k.head.font_scale * k.k,
                        "style": k.head.style.model_copy(update={"align": "center", "valign": "top", **tint}),
                        "element": k.head.element.model_copy(
                            update={"paragraphs": _align_paras(k.head.element.paragraphs)}
                        ),
                    }
                )
                if k.synth:
                    extra.append(hp_)
                else:
                    res[id(k.head0)] = hp_
            by = ty + hh + (gt if hh and k.bodies else 0)
            for b, bh in zip(k.bodies, k.hs, strict=True):
                res[id(b)] = b.model_copy(
                    update={
                        "x": c.x + mx,
                        "y": by,
                        "w": c.w - 2 * mx,
                        "h": bh,
                        "style": b.style.model_copy(update={"align": "center", "valign": "top", **tint}),
                        "element": b.element.model_copy(
                            update={"paragraphs": _align_paras(b.element.paragraphs)}
                        ),
                    }
                )
                by += bh + gb
            after[id(c)] = extra
    ink_rule = Style(line=(sink.get("muted") if open_dark else "border"), line_width=lt.light_cards_rule_w)

    def rule(
        x: int, y: int, w: int, h: int, name: str, head: str = "none", style: Style = ink_rule
    ) -> Placed:
        el = Shape(shape="line", attrs={"head": head, "flip_h": False, "flip_v": False, "shape_name": name})
        return Placed(element=el, x=x, y=y, w=w, h=h, style=style)

    ink_arrow = Style(line=(sink.get("muted") if open_dark else "muted"), line_width=lt.light_cards_arrow_w)
    rules: list[Placed] = []
    if mode == "open":
        for rw, top, hgt in zip(rows, tops, heights, strict=True):
            for a, b in zip(rw, rw[1:], strict=False):
                pa, pb = disc_at.get(id(a.c)), disc_at.get(id(b.c))
                if a.arrow is not None and pa and pb and d:  # a sequence: an arrow from disc to disc, no rule
                    air = round(d * lt.light_cards_arrow_air)
                    x0, x1 = pa[0] + d + air, pb[0] - air
                    if x1 - x0 > air:
                        rules.append(rule(x0, pa[1] + d // 2, x1 - x0, 0, "Step arrow", "arrow", ink_arrow))
                    continue
                rules.append(rule((a.c.x + a.c.w + b.c.x) // 2, top, 0, hgt, "Column rule"))
        if len(rows) > 1 and lt.light_cards_hrule:
            xs = [k.c.x for rw in rows for k in rw]
            xe = [k.c.x + k.c.w for rw in rows for k in rw]
            for i in range(len(rows) - 1):
                ym = (tops[i] + heights[i] + tops[i + 1]) // 2
                rules.append(rule(min(xs), ym, max(xe) - min(xs), 0, "Row rule"))
    result: list[Placed] = []
    first = res[id(cards[0].c)]
    for p in out:
        if id(p) in drop:
            continue
        q = res.get(id(p), p)
        result.append(q)
        result.extend(after.get(id(p), []))
        if q is first:
            result.extend(rules)  # behind the content, over the first box
    return result
