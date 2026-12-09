"""IR + Placed -> .pptx. Owner: renderer workstream."""

from __future__ import annotations

import re
import uuid
from math import cos, radians, sin
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Emu, Pt

from .. import shapes as shape_table
from ..ir import (
    Chart,
    Code,
    Container,
    Deck,
    Diagnostic,
    Image,
    Media,
    Placed,
    Raw,
    Shape,
    Slide,
    Style,
    Table,
    Text,
)
from ..layout import measure
from ..layout.css import has_side_borders, side_borders, slide_style
from ..template import clone_footer, open_template, pick_layout
from ..theme import DEFAULT_SIZES, Theme, slide_theme
from ..units import slide_size, to_emu
from .anim import build_timing
from .coverart import set_line_alpha
from .design_part import write_design_part
from .effects import apply_fill, apply_shadow, cover_crop, set_picture
from .htmlimg import add_html_image, add_html_native, close_html
from .icons import add_bar_icon, add_chevron_icon, add_icon
from .math import add_math
from .media import add_media, finish_timing
from .objects import add_chart, add_image, add_table, code_paragraphs, resolve_image
from .text import fill_text, insert_rpr_child, text_width
from .util import RenderCtx, emu, is_gradient, parse_color, rgb
from .vocabshapes import draw_arc, draw_freeform, draw_trapezoid

__all__ = ["render"]

_SHAPES = {
    "rect": MSO_SHAPE.RECTANGLE,
    "rectangle": MSO_SHAPE.RECTANGLE,
    "rounded-rect": MSO_SHAPE.ROUNDED_RECTANGLE,
    "rounded-rectangle": MSO_SHAPE.ROUNDED_RECTANGLE,
    "ellipse": MSO_SHAPE.OVAL,
    "oval": MSO_SHAPE.OVAL,
    "circle": MSO_SHAPE.OVAL,
    "arrow-right": MSO_SHAPE.RIGHT_ARROW,
    "arrow-left": MSO_SHAPE.LEFT_ARROW,
    "arrow-up": MSO_SHAPE.UP_ARROW,
    "arrow-down": MSO_SHAPE.DOWN_ARROW,
    "chevron": MSO_SHAPE.CHEVRON,
    "pentagon": MSO_SHAPE.PENTAGON,
    "diamond": MSO_SHAPE.DIAMOND,
    "triangle": MSO_SHAPE.ISOSCELES_TRIANGLE,
    "hexagon": MSO_SHAPE.HEXAGON,
    "star": MSO_SHAPE.STAR_5_POINT,
    "cylinder": MSO_SHAPE.CAN,
    "parallelogram": MSO_SHAPE.PARALLELOGRAM,
    "trapezoid": MSO_SHAPE.TRAPEZOID,
    "cloud": MSO_SHAPE.CLOUD,
    "plus": MSO_SHAPE.MATH_PLUS,
    "pie": MSO_SHAPE.PIE,  # `@harvey` balls: attrs pie_start / pie_end (degrees clockwise from 3 o'clock)
    "callout": MSO_SHAPE.RECTANGULAR_CALLOUT,
}
_TRANSITIONS = {
    "fade": "<p:fade/>",
    "push": '<p:push dir="l"/>',
    "wipe": '<p:wipe dir="l"/>',
    "split": '<p:split orient="horz" dir="out"/>',
    "cover": '<p:cover dir="l"/>',
    "zoom": '<p:zoom dir="in"/>',
    "morph": '<p159:morph option="byObject"/>',  # fallback: fade
}
_NS_P = "http://schemas.openxmlformats.org/presentationml/2006/main"
_NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
_NS_P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
_NS_P159 = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"
_SECTION_URI = "{521415D9-36F7-43E2-AB2F-B90AF26B5E84}"


def render(deck: Deck, placed: list[list[Placed]], theme: Theme, out: str | Path) -> Path:
    """Write ``deck`` to ``out``. ``placed[i]`` is the layout result for ``deck.slides[i]``."""
    out = Path(out)
    prs = None
    measure.set_tokens(theme.layout)
    rc = RenderCtx(deck=deck, theme=theme, base_dir=str(deck.attrs.get("base_dir", ".")))
    if theme.template:
        try:
            prs = open_template(theme.template)
            rc.template = True  # the template's own slide size wins
        except Exception as e:
            deck.diagnostics.append(
                Diagnostic(
                    level="warning",
                    message=f"template {theme.template!r} could not be opened: {type(e).__name__}",
                    rule="bad-theme",
                    hint="re-save the template as .pptx; the default design was used",
                )
            )
    if prs is None:
        prs = Presentation()
        try:
            prs.slide_width, prs.slide_height = (Emu(v) for v in slide_size(deck.size))
        except ValueError:
            prs.slide_width, prs.slide_height = (Emu(v) for v in slide_size("16:9"))
    for i, slide in enumerate(deck.slides):
        rc.slide_index = i
        rc.theme = slide_theme(theme, slide)  # `sizes:` / `style:` lines inside the slide
        items = placed[i] if i < len(placed) else []
        try:
            rc.slides.append(_render_slide(rc, prs, slide, items))
        except Exception as e:  # never raise on bad input: keep an empty slide and say why
            rc.slides.append(
                prs.slides.add_slide(pick_layout(prs, "blank") if rc.template else prs.slide_layouts[6])
            )
            rc.diag(
                "render-error",
                f"slide failed to render: {type(e).__name__}: {e}",
                "simplify this slide or report a bug",
                "error",
            )
    rc.theme = theme
    close_html(rc)
    _resolve_links(rc)
    _sections(rc, prs)
    _core_properties(prs, deck)
    write_design_part(prs, deck, rc.slides)
    out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(out))
    return out


# --------------------------------------------------------------------------- slide


def _render_slide(rc: RenderCtx, prs, slide: Slide, items: list[Placed]):
    has_title = any(isinstance(p.element, Text) and p.element.role == "title" for p in items)
    if rc.template:
        kind = _slide_kind(slide, rc.slide_index)
        if kind == "content":
            kind = "title" if has_title else "blank"
        s = prs.slides.add_slide(pick_layout(prs, kind))
    else:
        s = prs.slides.add_slide(prs.slide_layouts[5 if has_title else 6])
    _background(rc, prs, s, slide)
    arrows = sorted(
        (pl for pl in items if isinstance(pl.element, Shape) and pl.element.shape == "chevron"),
        key=lambda pl: (round(pl.y / 91440), pl.x),  # reading order, rows of 0.1 in
    )
    rc.chev_rank = {id(pl): k for k, pl in enumerate(arrows)}
    counters: dict[str, int] = {}
    used_title = False
    shape_ids: list[list[int]] = []  # per Placed index: ids of the shapes it produced (for animations)
    for pl in items:
        seen = {int(i) for i in s.shapes._spTree.xpath("./*/*[1]/p:cNvPr/@id")}
        shape_ids.append([])
        try:
            use_ph = (
                has_title and not used_title and isinstance(pl.element, Text) and pl.element.role == "title"
            )
            used_title = used_title or use_ph
            if rc.template and _native_footer(rc, s, pl):
                continue
            _render_item(rc, s, pl, counters, use_ph)
            now = [int(i) for i in s.shapes._spTree.xpath("./*/*[1]/p:cNvPr/@id")]
            shape_ids[-1] = [i for i in now if i not in seen]
        except Exception as e:
            rc.diag(
                "render-error",
                f"{pl.element.type} failed to render: {type(e).__name__}: {e}",
                "simplify this element",
                "error",
            )
    for cx, at, fh, fv in rc.glue:
        _glue(s, cx, at, fh, fv)
    rc.glue.clear()
    if has_title and not used_title and s.shapes.title is not None:
        s.shapes.title._element.getparent().remove(s.shapes.title._element)
    if rc.template:  # drop unused template placeholders (empty "Click to add ..." prompts)
        keep = s.shapes.title._element if used_title and s.shapes.title is not None else None
        for shp in list(s.placeholders):
            if shp._element is not keep and not shp._element.xpath(".//p:ph[@type='ftr' or @type='sldNum']"):
                shp._element.getparent().remove(shp._element)
    if slide.notes:
        s.notes_slide.notes_text_frame.text = slide.notes
    if slide.hidden:
        s._element.set("show", "0")
    _transition(rc, s, slide)
    try:
        _timing(s, slide, items, shape_ids)
    except Exception as e:  # animations are optional: keep the slide static
        rc.diag("anim", f"build animation skipped: {type(e).__name__}: {e}", "report a bug", "warning")
    finish_timing(rc, s)
    return s


def _slide_kind(slide: Slide, index: int) -> str:
    """Same inference as the layout engine: cover | section | blank | content."""
    if slide.layout in ("cover", "section", "blank"):
        return slide.layout
    if slide.layout is None and slide.title and not slide.elements and not slide.conclusion:
        return "cover" if index == 0 else "section"
    return "content"


def _native_footer(rc: RenderCtx, s, pl: Placed) -> bool:
    """With a template, footer / slide number become the layout's native placeholders (fields)."""
    el = pl.element
    field = el.attrs.get("field") if isinstance(el, Text) else None
    if field == "footer":
        return clone_footer(s, "ftr", "".join(p.plain for p in el.paragraphs))
    if field == "slide_number":
        return clone_footer(s, "sldNum", str(rc.slide_index + 1))
    return False


def _background(rc: RenderCtx, prs, s, slide: Slide) -> None:
    """Slide background: ``Slide.background``, else CSS ``slide { background }`` (color, gradient, url)."""
    bg = slide.background
    if not bg:
        css_fill = slide_style(rc.deck, slide, rc.slide_index).fill
        bg = css_fill if css_fill and parse_color(rc.theme, css_fill)[1] != 0 else None
    if rc.template and not bg:
        return  # keep the template's own background
    theme = rc.theme
    fill = s.background.fill
    if bg and (m := re.fullmatch(r"\s*url\(\s*(.*?)\s*\)\s*", bg, re.I | re.S)):
        bg = m.group(1).strip("\"'")
    if bg and is_gradient(bg):
        fill.solid()
        tmp = etree.Element(qn("a:spPr"))
        if apply_fill(rc, tmp, Style(fill=bg)):
            bgpr = s._element.find(qn("p:cSld")).find(qn("p:bg")).find(qn("p:bgPr"))
            for old in bgpr.findall(qn("a:solidFill")):
                old.addprevious(tmp[0])
                bgpr.remove(old)
            return
    if bg and (resolve_image(rc, bg) is not None or re.search(r"\.(png|jpe?g|gif|bmp)$", bg, re.I)):
        fill.solid()
        fill.fore_color.rgb = rgb(theme, "bg")
        path = resolve_image(rc, bg)
        if path is None:
            rc.diag(
                "image-missing",
                f"background image not found: {bg}",
                "check the path, relative to the .md file",
            )
            return
        pic = s.shapes.add_picture(str(path), 0, 0, prs.slide_width, prs.slide_height)
        pic.name = "Background"
        tree = s.shapes._spTree
        tree.remove(pic._element)
        tree.insert(2, pic._element)
        return
    fill.solid()
    fill.fore_color.rgb = rgb(theme, bg or "bg", theme.render.slide_bg)


def _transition(rc: RenderCtx, s, slide: Slide) -> None:
    name, _, dur = (slide.transition or "").strip().lower().partition(":")
    if not name or name == "none":
        return
    inner = _TRANSITIONS.get(name)
    if inner is None:
        rc.diag(
            "transition", f"unknown transition {name!r}", f"use one of: {', '.join(_TRANSITIONS)}", "info"
        )
        return
    try:
        secs = min(max(float(dur), 0.1), 10.0) if dur else None
    except ValueError:
        secs = None
    if name == "morph" and secs is None:
        secs = 2.0
    spd = "med" if secs is None else "fast" if secs <= 0.5 else "med" if secs <= 0.75 else "slow"
    if secs is None:
        xml = f'<p:transition xmlns:p="{_NS_P}" spd="{spd}">{inner}</p:transition>'
    else:
        fallback_inner = "<p:fade/>" if name == "morph" else inner
        xml = (
            f'<mc:AlternateContent xmlns:mc="{_NS_MC}" xmlns:p="{_NS_P}" xmlns:p14="{_NS_P14}" '
            f'xmlns:p159="{_NS_P159}"><mc:Choice Requires="{"p159" if name == "morph" else "p14"}">'
            f'<p:transition spd="{spd}" p14:dur="{round(secs * 1000)}">{inner}</p:transition></mc:Choice>'
            f'<mc:Fallback><p:transition spd="{spd}">{fallback_inner}</p:transition></mc:Fallback>'
            "</mc:AlternateContent>"
        )
    sld = s._element
    anchor = sld.find(qn("p:clrMapOvr"))
    if anchor is None:
        anchor = sld.find(qn("p:cSld"))
    anchor.addnext(etree.fromstring(xml))


def _timing(s, slide: Slide, items: list[Placed], shape_ids: list[list[int]]) -> None:
    """Add ``p:timing`` after the transition (schema order: cSld, clrMapOvr, transition, timing, extLst)."""
    counts = {shp.shape_id: len(shp.text_frame.paragraphs) for shp in s.shapes if shp.has_text_frame}
    timing = build_timing(items, shape_ids, "build" in slide.classes, counts)
    if timing is None:
        return
    sld = s._element
    anchor = sld.find(qn("p:transition"))
    if anchor is None:
        for child in sld:
            if child.tag == f"{{{_NS_MC}}}AlternateContent":
                anchor = child
    if anchor is None:
        anchor = sld.find(qn("p:clrMapOvr"))
    if anchor is None:
        anchor = sld.find(qn("p:cSld"))
    anchor.addnext(timing)


def _sections(rc: RenderCtx, prs) -> None:
    """``p14:sectionLst``: one PowerPoint section per section slide (default on, header ``sections: off``)."""
    deck = rc.deck
    if str(deck.attrs.get("sections", "on")).lower() == "off":
        return
    kinds = [_slide_kind(sl, i) for i, sl in enumerate(deck.slides)]
    sld_ids = [e.get("id") for e in prs.slides._sldIdLst]
    if "section" not in kinds or len(sld_ids) != len(deck.slides):
        return
    groups: list[tuple[str, list[str]]] = []
    for i, sl in enumerate(deck.slides):
        title = " ".join(p.plain for p in sl.title.paragraphs).strip() if sl.title else ""
        if kinds[i] == "section":
            groups.append((title or f"Section {len(groups) + 1}", []))
        elif not groups:
            groups.append((title if kinds[i] == "cover" and title else "Default", []))
        groups[-1][1].append(str(sld_ids[i]))
    parts = []
    for k, (name, ids) in enumerate(groups):
        guid = str(uuid.uuid5(uuid.NAMESPACE_URL, f"slidemark-section-{k}-{name}")).upper()
        sec = etree.Element(f"{{{_NS_P14}}}section", nsmap={"p14": _NS_P14})
        sec.set("name", name)
        sec.set("id", "{" + guid + "}")
        lst = etree.SubElement(sec, f"{{{_NS_P14}}}sldIdLst")
        for sid in ids:
            etree.SubElement(lst, f"{{{_NS_P14}}}sldId").set("id", sid)
        parts.append(sec)
    ext = etree.Element(qn("p:ext"))
    ext.set("uri", _SECTION_URI)
    sl = etree.SubElement(ext, f"{{{_NS_P14}}}sectionLst", nsmap={"p14": _NS_P14})
    sl.extend(parts)
    pres = prs.part._element
    ext_lst = pres.find(qn("p:extLst"))
    if ext_lst is None:
        ext_lst = etree.SubElement(pres, qn("p:extLst"))
    for old in ext_lst.findall(qn("p:ext")):
        if old.get("uri") == _SECTION_URI:
            ext_lst.remove(old)
    ext_lst.insert(0, ext)


# --------------------------------------------------------------------------- items


def _name(pl: Placed, counters: dict[str, int]) -> str:
    el = pl.element
    if getattr(el, "id", None):
        return str(el.id)
    if isinstance(el, (Container, Shape, Text)) and el.attrs.get("shape_name"):
        return str(el.attrs["shape_name"])  # `@steps` arrows and cards: the importer reads them back
    if isinstance(el, Text):
        field = el.attrs.get("field")
        if field == "footer":
            return "Footer"
        if field == "slide_number":
            return "Slide Number"
        if field == "eyebrow":
            return "Eyebrow"
        base = {"title": "Title", "subtitle": "Subtitle", "lead": "Lead", "conclusion": "Conclusion"}.get(
            el.role
        )
        if base:
            return base
        base = {"heading": "Heading", "footnote": "Footnote"}.get(el.role, "Text")
    elif isinstance(el, Container):
        base = "Card"
    else:
        base = (
            "Pill"
            if isinstance(el, Shape) and "pill" in el.classes
            else {
                "table": "Table",
                "chart": "Chart",
                "image": "Image",
                "media": "Media",
                "code": "Code",
                "raw": "Raw",
                "shape": "Shape",
            }[el.type]
        )
    counters[base] = counters.get(base, 0) + 1
    return f"{base} {counters[base]}"


_DASH = {"dash": MSO_LINE.DASH, "dot": MSO_LINE.ROUND_DOT}


def _line(rc: RenderCtx, line, spec: tuple[float, str, str]) -> None:
    width, dash, color = spec
    line.color.rgb = rgb(rc.theme, color)
    line.width = Pt(width)
    if dash in _DASH:
        line.dash_style = _DASH[dash]


def _border_plan(rc: RenderCtx, st: Style):
    """(closed outline of the shape or None, per-side lines to draw or None).

    Without per-side borders this is the old ``line`` / ``line_width``. With them, sides that differ from the
    uniform line are drawn as separate lines on top of it; if a side is removed (``border-left: none``) the
    outline goes and every remaining side is drawn as a line."""
    dw = rc.theme.render.line_width
    uniform = None
    if st.line and (st.line_width is None or st.line_width > 0):
        uniform = (st.line_width if st.line_width is not None else dw, st.line_dash or "solid", st.line)
    if not has_side_borders(st):
        return uniform, None
    sides = side_borders(st, dw)
    diff = {k: v for k, v in sides.items() if v != uniform}
    if not diff:
        return uniform, None
    if uniform is not None and all(v is not None for v in diff.values()):
        return uniform, diff
    return None, {k: v for k, v in sides.items() if v is not None}


def _picture_fill(rc: RenderCtx, shp, st: Style, pl: Placed | None) -> bool:
    """``background: url(path)`` as a native picture fill (cover); False (with a diagnostic) when unusable."""
    m = re.fullmatch(r"\s*url\(\s*(.*?)\s*\)\s*", st.fill or "", re.I | re.S)
    src = m.group(1).strip("\"'") if m else ""
    path = resolve_image(rc, src) if src else None
    if path is None:
        rc.diag(
            "image-missing",
            f"background image not found: {src or st.fill}",
            "check the path, relative to the .md file; the shape has no fill",
        )
        return False
    try:
        from PIL import Image as PILImage

        with PILImage.open(path) as pil:
            iw, ih = pil.size
        _part, rid = shp.part.get_or_add_image_part(str(path))
        crop = cover_crop(iw, ih, pl.w if pl else 0, pl.h if pl else 0)
        op = st.opacity if st.opacity is not None and 0 <= st.opacity < 1 else None
        set_picture(shp._element.spPr, rid, crop, op)
        return True
    except Exception as e:
        rc.diag(
            "image-unreadable",
            f"cannot read background image {src}: {type(e).__name__}",
            "use PNG, JPEG or GIF",
        )
        return False


def _style_shape(rc: RenderCtx, shp, st: Style, pl: Placed | None = None) -> None:
    spPr = shp._element.spPr
    if st.fill and st.fill.lower().startswith("url("):
        if not _picture_fill(rc, shp, st, pl):
            shp.fill.background()
    elif not apply_fill(rc, spPr, st):
        shp.fill.background()
    outline, _sides = _border_plan(rc, st)
    if outline:
        _line(rc, shp.line, outline)
    else:
        shp.line.fill.background()
    if st.shadow:
        apply_shadow(rc, spPr, st, pl.w if pl else 0, pl.h if pl else 0)
    else:
        shp.shadow.inherit = False


def _turn(x: int, y: int, center: tuple[float, float], deg: float) -> tuple[int, int]:
    """Point (x, y) rotated clockwise by ``deg`` about ``center``."""
    rad = radians(deg)
    dx, dy = x - center[0], y - center[1]
    return round(center[0] + dx * cos(rad) - dy * sin(rad)), round(center[1] + dx * sin(rad) + dy * cos(rad))


def _side_lines(rc: RenderCtx, slide, pl: Placed, st: Style, name: str) -> None:
    """Per-side borders (``border-bottom: 2px solid #0DD``) as thin straight lines on the edges of ``pl``."""
    _outline, sides = _border_plan(rc, st)
    for side, spec in (sides or {}).items():
        w = max(round(spec[0] * 12700), 1)
        half = w // 2
        if side == "top":
            x0, y0, x1, y1 = pl.x, pl.y + half, pl.x + pl.w, pl.y + half
        elif side == "bottom":
            x0, y0, x1, y1 = pl.x, pl.y + pl.h - half, pl.x + pl.w, pl.y + pl.h - half
        elif side == "left":
            x0, y0, x1, y1 = pl.x + half, pl.y, pl.x + half, pl.y + pl.h
        else:
            x0, y0, x1, y1 = pl.x + pl.w - half, pl.y, pl.x + pl.w - half, pl.y + pl.h
        if st.rotation:  # the item is rotated about its center: so are its edges
            c = (pl.x + pl.w / 2, pl.y + pl.h / 2)
            (x0, y0), (x1, y1) = _turn(x0, y0, c, st.rotation), _turn(x1, y1, c, st.rotation)
        cx = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Emu(x0), Emu(y0), Emu(x1), Emu(y1))
        cx.name = f"{name} border {side}"
        style_el = cx._element.find(qn("p:style"))
        if style_el is not None:
            cx._element.remove(style_el)
        _line(rc, cx.line, spec)


def _round(shp, st: Style, pl: Placed) -> None:
    if st.radius and shp.auto_shape_type == MSO_SHAPE.ROUNDED_RECTANGLE:
        short = max(min(pl.w, pl.h), 1)
        shp.adjustments[0] = min(emu(st.radius) / short, 0.5)


def _set_adj(shp, value: float) -> None:
    """The first adjust handle of ``shp`` (a pill's corner share); a preset without one keeps its look."""
    try:
        shp.adjustments[0] = value
    except (IndexError, ValueError):
        pass


def _autoshape(rc: RenderCtx, slide, pl: Placed, kind, name: str):
    """A native auto shape of ``pl``; ``{shape=hexagon}`` (``Style.shape``) swaps the preset geometry."""
    spec = shape_table.SHAPES.get(pl.style.shape or "")
    if spec is not None:
        kind = shape_table.member(pl.style.shape)
    shp = slide.shapes.add_shape(kind, Emu(pl.x), Emu(pl.y), Emu(pl.w), Emu(pl.h))
    shp.name = name
    style_el = shp._element.find(qn("p:style"))
    if (
        style_el is not None
    ):  # drop theme style refs: LibreOffice/PowerPoint would add a shadow and white text
        shp._element.remove(style_el)
    _style_shape(rc, shp, pl.style, pl)
    _round(shp, pl.style, pl)
    if spec is not None and spec[1] is not None:  # `shape=pill`: the corners are half the short side
        _set_adj(shp, spec[1])
    return shp


def _frame(rc: RenderCtx, s, pl: Placed, name: str, st: Style) -> None:
    """A plain plate behind a table / chart (fill, border, shadow, corners): drawn first, the object on it."""
    kind = MSO_SHAPE.ROUNDED_RECTANGLE if st.radius else MSO_SHAPE.RECTANGLE
    _autoshape(rc, s, pl.model_copy(update={"style": st}), kind, f"{name} frame")


def _chart_frame(rc: RenderCtx, s, pl: Placed, name: str) -> Placed:
    """``{fill= line= radius= shadow= shape= pad=}`` on a chart: the plate behind it and the plot area inside
    ``pad`` of it. Returns the box the chart itself takes."""
    st = pl.style
    if st.fill or st.line or st.shadow:
        _frame(
            rc,
            s,
            pl,
            name,
            Style(
                fill=st.fill or ("bg" if st.shadow else None),
                line=st.line,
                line_width=st.line_width,
                line_dash=st.line_dash,
                radius=st.radius,
                shadow=st.shadow,
                shape=st.shape,
                opacity=st.opacity,
            ),
        )
    try:
        pad = max(to_emu(st.padding), 0) if st.padding is not None else 0
    except ValueError:
        pad = 0
    if not pad:
        return pl
    return pl.model_copy(
        update={"x": pl.x + pad, "y": pl.y + pad, "w": max(pl.w - 2 * pad, 1), "h": max(pl.h - 2 * pad, 1)}
    )


def _style_placeholder(rc: RenderCtx, shp, st: Style, pl: Placed) -> None:
    """A title placeholder with its own look (``# T {fill=accent radius=12 shape=pill}``): fill, border,
    shadow and preset geometry on the placeholder itself, so the slide keeps its native title."""
    if st.rotation:  # (the placeholder already exists, so the generic rotation of new shapes misses it)
        shp.rotation = st.rotation % 360
    if not (st.fill or st.line or st.shape or st.shadow or st.radius):
        return
    _style_shape(rc, shp, st, pl)
    prst = (
        shape_table.prst(st.shape) if st.shape in shape_table.SHAPES else "roundRect" if st.radius else None
    )
    if prst is None:
        return
    spPr = shp._element.spPr
    geom = spPr.find(qn("a:prstGeom"))
    if geom is None:
        geom = OxmlElement("a:prstGeom")
        geom.append(OxmlElement("a:avLst"))
        spPr.find(qn("a:xfrm")).addnext(geom)
    geom.set("prst", prst)
    adj = shape_table.SHAPES[st.shape][1] if st.shape in shape_table.SHAPES else None
    if prst == "roundRect" and adj is None and st.radius:
        adj = min(emu(st.radius) / max(min(pl.w, pl.h), 1), 0.5)
    if adj is not None:
        _set_adj(shp, adj)


def _render_item(rc: RenderCtx, s, pl: Placed, counters: dict[str, int], use_placeholder: bool) -> None:
    """Draw ``pl``; then its per-side borders (CSS) and its rotation (``transform: rotate()``)."""
    before = len(s.shapes)
    _render_item0(rc, s, pl, counters, use_placeholder)
    el = pl.element
    st = pl.style
    if has_side_borders(st) and isinstance(el, (Container, Text, Shape, Code)):
        first = list(s.shapes)[before:]
        _side_lines(rc, s, pl, st, first[0].name if first else _name(pl, {}))
    if st.rotation:
        if isinstance(el, (Table, Chart)):
            rc.diag(
                "css-unsupported",
                f"rotate on a {el.type} is not drawn (PowerPoint cannot rotate tables and charts)",
                "remove the rotation from tables and charts, or rotate the box around them",
            )
        else:
            for shp in list(s.shapes)[before:]:
                if etree.QName(shp._element).localname != "cxnSp":
                    shp.rotation = st.rotation % 360


def _stripe(rc: RenderCtx, s, pl: Placed, el: Container, card: bool) -> None:
    """The stripe on an edge of a card: ``kpi.stripe`` / ``box.stripe`` / ``item.stripe`` (the layout stamps
    colour of this card, a list cycles over the cards) or ``{stripe=teal}`` on one card. Drawn from the final
    card rectangle, so a card a pass stretched or moved keeps it. A KPI card keeps its stripe shape name
    ``rule`` (the importer skips it); the others are ``Stripe``."""
    th = rc.theme
    kind = "kpi" if "kpi" in el.classes else "item" if "item" in el.classes else "box"
    color = el.attrs.get("stripe")
    if kind == "kpi" and not color and th.kpi_stripe:
        color = th.kpi_stripe.split(",")[0].strip()  # a card the layout did not stamp
    if not color or (kind != "kpi" and not card):
        return
    thick = {"kpi": th.kpi_stripe_h, "item": th.item_stripe_h, "box": th.box_stripe_h}[kind]
    side = {"kpi": th.kpi_stripe_side, "item": th.item_stripe_side, "box": th.box_stripe_side}[kind]
    side = side if side in ("top", "bottom", "left", "right") else "top"
    t = max(to_emu(thick), 1)
    t = min(t, pl.h if side in ("top", "bottom") else pl.w)
    x, y, w, h = {
        "top": (pl.x, pl.y, pl.w, t),
        "bottom": (pl.x, pl.y + pl.h - t, pl.w, t),
        "left": (pl.x, pl.y, t, pl.h),
        "right": (pl.x + pl.w - t, pl.y, t, pl.h),
    }[side]
    bar = pl.model_copy(update={"x": x, "y": y, "w": w, "h": h, "style": Style(fill=str(color), line=None)})
    _autoshape(rc, s, bar, MSO_SHAPE.RECTANGLE, "rule" if kind == "kpi" else "Stripe")


def _render_item0(rc: RenderCtx, s, pl: Placed, counters: dict[str, int], use_placeholder: bool) -> None:
    el = pl.element
    st = pl.style
    name = _name(pl, counters)
    if isinstance(el, Container):
        if st.fill or st.line or st.shape:
            kind = MSO_SHAPE.ROUNDED_RECTANGLE if st.radius else MSO_SHAPE.RECTANGLE
            _autoshape(rc, s, pl, kind, name)
        elif el.attrs.get("_anatomy"):  # an open card (no box drawn): an invisible named frame groups its stack
            _autoshape(rc, s, pl, MSO_SHAPE.RECTANGLE, name)
        _stripe(rc, s, pl, el, bool(st.fill or st.line or st.shape))
    elif isinstance(el, Text):
        field = el.attrs.get("field")
        if use_placeholder:
            shp = s.shapes.title
            shp.left, shp.top, shp.width, shp.height = Emu(pl.x), Emu(pl.y), Emu(pl.w), Emu(pl.h)
            shp.name = name
            tree = shp._element.getparent()
            tree.remove(shp._element)
            tree.append(shp._element)  # keep layout z-order
            _style_placeholder(rc, shp, st, pl)
            tf = shp.text_frame
        elif st.fill or st.line or st.shape:
            kind = MSO_SHAPE.ROUNDED_RECTANGLE if st.radius else MSO_SHAPE.RECTANGLE
            shp = _autoshape(rc, s, pl, kind, name)
            tf = shp.text_frame
        else:
            shp = s.shapes.add_textbox(Emu(pl.x), Emu(pl.y), Emu(pl.w), Emu(pl.h))
            shp.name = name
            if st.shadow:  # a text box without a fill: the shadow follows the glyphs
                apply_shadow(rc, shp._element.spPr, st, pl.w, pl.h)
            tf = shp.text_frame
        gap = el.attrs.get("para_gap")
        fill_text(
            rc,
            tf,
            el.paragraphs,
            st,
            pl.font_scale,
            field=field,
            gap_em=float(gap) if isinstance(gap, (int, float)) else None,
            # a one-line html text (Chromium measured it, `wrap="none"` below) gets no phrase breaks either
            box_w=None if field or el.attrs.get("nowrap") else pl.w,
            squeeze=el.attrs.get("measured") != "html",  # Chromium fixed the line breaks: no tracking squeeze
        )
        if el.attrs.get("nowrap"):  # one line measured by Chromium: a wider substitute font must not wrap it
            tf.word_wrap = False
        if el.attrs.get("vert"):  # a vertical axis label (`vert270`: reads bottom to top)
            tf._txBody.find(qn("a:bodyPr")).set("vert", str(el.attrs["vert"]))
        if "callout" in el.classes and st.line and not use_placeholder:
            _accent_bar(rc, s, pl, name)
        if el.role == "conclusion" and el.attrs.get("icon_side"):  # `conclusion.icon`: at the bar's left end
            add_bar_icon(rc, s, pl)
    elif isinstance(el, Shape) and el.shape == "line":
        _connector(rc, s, pl, name)
    elif isinstance(el, Shape) and el.shape == "icon":
        add_icon(rc, s, pl, name)  # unknown names draw nothing (the parser warns)
    elif isinstance(el, Shape) and el.shape == "freeform":  # `@venn` overlap: an exact lens, many points
        draw_freeform(rc, s, pl, name, _style_shape)
    elif isinstance(el, Shape) and el.shape in ("arc", "trap"):  # DL3b: curved arrows, tapered stages
        (draw_arc if el.shape == "arc" else draw_trapezoid)(rc, s, pl, name, _autoshape)
    elif isinstance(el, Shape):
        kind = _SHAPES.get(el.shape)
        if kind is None:
            rc.diag(
                "shape",
                f"unknown shape {el.shape!r}",
                f"use one of: {', '.join(sorted(_SHAPES))}",
                line=el.line,
            )
            kind = MSO_SHAPE.RECTANGLE
        if el.shape == "chevron" and _flat_tail(rc, pl):
            kind = MSO_SHAPE.PENTAGON  # `render.chevron_shape=pentagon`: a flat tail, a pointed head
        shp = _autoshape(rc, s, pl, kind, name)
        if "line_alpha" in el.attrs:  # `cover.art=rings`: an outline that is only partly opaque
            set_line_alpha(shp.line, el.attrs["line_alpha"])
        if el.paragraphs:
            chev = el.shape == "chevron"
            pill = bool(el.attrs.get("pill"))
            box_w: int | None = text_width(el.shape, pl.w)  # an ellipse wraps in its inscribed square
            if chev:  # the preset text rectangle starts a point depth inside both ends
                adj = float(el.attrs.get("adj", rc.theme.layout.chevron_adj))
                box_w = pl.w - 2 * round(adj * min(pl.w, pl.h)) - int(el.attrs.get("icon_inset", 0))
            elif el.attrs.get("icon_inset") or pill:
                box_w = None
            fill_text(rc, shp.text_frame, el.paragraphs, st, pl.font_scale, box_w=box_w, squeeze=not chev)
            if pill:  # a pill is one line: a wider substitute font spills over, never wraps
                shp.text_frame.word_wrap = False
            if inset := el.attrs.get("icon_inset"):  # room for the icon the layout placed before the text
                shp.text_frame.margin_left = Emu(shp.text_frame.margin_left + int(inset))
        if el.shape == "chevron" and not st.shape:
            shp.adjustments[0] = float(el.attrs.get("adj", rc.theme.layout.chevron_adj))
        if el.attrs.get(
            "icon_side"
        ):  # a chevron / `@steps` arrow with `icon=`: drawn from its final rectangle
            add_chevron_icon(rc, s, pl, st)
        if (
            el.shape == "pie" and "pie_end" in el.attrs
        ):  # angles are 60000ths of a degree (python-pptx: / 1e5)
            shp.adjustments[0] = float(el.attrs.get("pie_start", 270.0)) * 0.6
            shp.adjustments[1] = float(el.attrs["pie_end"]) * 0.6
    elif isinstance(el, Table):
        if st.shadow:  # a table cannot carry an effect: a plate of the page colour behind it does
            rows = el.attrs.get("_row_h") or []
            plate = pl.model_copy(update={"h": max(pl.h, round(sum(rows)))})  # (rows may outgrow the box)
            _frame(rc, s, plate, name, Style(fill="bg", shadow=st.shadow))
        add_table(rc, s, pl, name)
    elif isinstance(el, Chart):
        add_chart(rc, s, _chart_frame(rc, s, pl, name), name)
    elif isinstance(el, Image):
        if not add_image(rc, s, pl, name):
            _placeholder(rc, s, pl, name, f"[image: {el.alt or el.src[:60]}]")
    elif isinstance(el, Media):
        if not add_media(rc, s, pl, name):
            _placeholder(rc, s, pl, name, f"[{el.kind}: {el.alt or el.src}]")
    elif isinstance(el, Code):
        shp = _autoshape(rc, s, pl, MSO_SHAPE.ROUNDED_RECTANGLE if st.radius else MSO_SHAPE.RECTANGLE, name)
        fill_text(
            rc,
            shp.text_frame,
            code_paragraphs(el, rc.theme.render.code_style, rc.diag),
            st,
            pl.font_scale,
            para_gap=False,
            mono=st.font,  # `{font=Consolas}` on a code block (the theme's mono font is the default)
        )
    elif isinstance(el, Raw) and el.kind == "math" and add_math(rc, s, pl, name):
        pass
    elif (
        isinstance(el, Raw)
        and el.kind == "html"
        and add_html_native(rc, pl, lambda p: _render_item(rc, s, p, counters, False))
    ):
        pass
    elif isinstance(el, Raw) and el.kind == "html" and add_html_image(rc, s, pl):
        pass
    elif isinstance(el, Raw) and el.kind == "html":
        _placeholder(rc, s, pl, name, "[html]")
    elif isinstance(el, Raw):
        _placeholder(rc, s, pl, name, f"[{el.kind}]")
        rc.diag(
            "raw",
            f"{el.kind} content is not rendered yet",
            "replace it with an image or native elements",
            "info",
            line=el.line,
        )


def _flat_tail(rc: RenderCtx, pl: Placed) -> bool:
    """``render.chevron_shape`` names the shape of the arrows in reading order (``pentagon,chevron``: the
    first arrow is a pentagon, the rest chevrons; one word = every arrow; the last word repeats)."""
    names = [w.strip().lower() for w in str(rc.theme.render.chevron_shape).split(",") if w.strip()]
    if not names:
        return False
    word = names[min(rc.chev_rank.get(id(pl), 0), len(names) - 1)]
    return word in ("pentagon", "homeplate")


def _accent_bar(rc: RenderCtx, slide, pl: Placed, name: str) -> None:
    """Callout cards get a thick accent bar on the left edge, in the border color."""
    bar = pl.model_copy(
        update={
            "w": min(to_emu(rc.theme.layout.callout_bar_w), pl.w),
            "style": Style(fill=pl.style.line, line=None),
        }
    )
    _autoshape(rc, slide, bar, MSO_SHAPE.RECTANGLE, f"{name} accent")


def _connector(rc: RenderCtx, slide, pl: Placed, name: str) -> None:
    """A connector: straight (corner to opposite corner, flips pick the diagonal) or an elbow.

    Elbows are ``bentConnector3``: horizontal-vertical-horizontal for ``route="h"``; for ``route="v"`` the
    shape is rotated by 90 degrees (vertical-horizontal-vertical). ``adj`` places the middle segment.
    """
    el = pl.element
    fh, fv = bool(el.attrs.get("flip_h")), bool(el.attrs.get("flip_v"))
    x0, x1 = (pl.x + pl.w, pl.x) if fh else (pl.x, pl.x + pl.w)
    y0, y1 = (pl.y + pl.h, pl.y) if fv else (pl.y, pl.y + pl.h)
    elbow = bool(el.attrs.get("elbow"))
    kind = MSO_CONNECTOR.ELBOW if elbow else MSO_CONNECTOR.STRAIGHT
    cx = slide.shapes.add_connector(kind, Emu(x0), Emu(y0), Emu(x1), Emu(y1))
    cx.name = name
    style_el = cx._element.find(qn("p:style"))
    if style_el is not None:
        cx._element.remove(style_el)
    if elbow:
        _elbow_geometry(cx, el.attrs, pl, fh, fv)
    gattrs = {**el.attrs, "_ends": ((x0, y0), (x1, y1))}  # the ends find their boxes when the boxes moved
    if el.attrs.get("under"):  # drawn before (under) its boxes (diagram kit): glued once they exist
        rc.glue.append((cx, gattrs, fh, fv))
    else:
        _glue(slide, cx, gattrs, fh, fv)
    st = pl.style
    cx.line.color.rgb = rgb(rc.theme, st.line or rc.theme.render.connector_color)
    cx.line.width = Pt(st.line_width if st.line_width is not None else rc.theme.render.connector_width)
    if st.line_dash in _DASH:  # a dashed reply / lifeline (`@sequence`)
        cx.line.dash_style = _DASH[st.line_dash]
    if "line_alpha" in el.attrs:  # `cover.art`: a thin line that is only partly opaque
        set_line_alpha(cx.line, el.attrs["line_alpha"])
    if el.attrs.get("head") == "arrow":
        ln = cx.line._get_or_add_ln()
        tail = etree.SubElement(ln, qn("a:tailEnd"))
        tail.set("type", "triangle")
        tail.set("w", "med")
        tail.set("len", "med")


def _find_box(slide, box) -> object | None:
    """The first rectangle / rounded rectangle / diamond on ``slide`` with exactly this (x, y, w, h).

    All three have the same connection sites (0 top, 1 left, 2 bottom, 3 right). A diamond used to be skipped,
    so a connector leaving a decision node stayed unglued and LibreOffice drew its rotated geometry wrongly
    (the bend ran along the top edge of the target).
    """
    if not box:
        return None
    for shp in slide.shapes:
        if shp.shape_type != MSO_SHAPE_TYPE.AUTO_SHAPE:
            continue
        if (shp.left, shp.top, shp.width, shp.height) == tuple(box):
            if shp.auto_shape_type in (MSO_SHAPE.RECTANGLE, MSO_SHAPE.ROUNDED_RECTANGLE, MSO_SHAPE.DIAMOND):
                return shp
    return None


_SITE_TOL = 12000  # EMU (about 1.3 px): how far an arrow end may be from a connection site


def _find_site(slide, pt: tuple[int, int], idx: int) -> object | None:
    """The rectangle / rounded rectangle / diamond whose connection site ``idx`` (0 top, 1 left, 2 bottom,
    3 right) is at ``pt``. A layout pass that moves a block (vertical centring) does not always move the
    ``src_box`` / ``dst_box`` of its connectors; the end of the arrow itself is always right."""
    for shp in slide.shapes:
        if shp.shape_type != MSO_SHAPE_TYPE.AUTO_SHAPE or shp.auto_shape_type not in (
            MSO_SHAPE.RECTANGLE,
            MSO_SHAPE.ROUNDED_RECTANGLE,
            MSO_SHAPE.DIAMOND,
        ):
            continue
        x, y, w, h = shp.left, shp.top, shp.width, shp.height
        sx, sy = ((x + w // 2, y), (x, y + h // 2), (x + w // 2, y + h), (x + w, y + h // 2))[idx]
        if abs(sx - pt[0]) <= _SITE_TOL and abs(sy - pt[1]) <= _SITE_TOL:
            return shp
    return None


def _glue(slide, cx, attrs: dict, fh: bool, fv: bool) -> None:
    """Attach both ends to the connected boxes (connection sites 0 top, 1 left, 2 bottom, 3 right).

    Glued connectors follow their boxes when the slide is edited, and LibreOffice routes them by the sides.
    """
    route = attrs.get("route")
    if route not in ("v", "h"):
        return
    if route == "v":
        s_idx, e_idx = (0, 2) if fv else (2, 0)
    else:
        s_idx, e_idx = (1, 3) if fh else (3, 1)
    src, dst = _find_box(slide, attrs.get("src_box")), _find_box(slide, attrs.get("dst_box"))
    ends = attrs.get("_ends")
    if ends and (src is None or dst is None):
        src = src or _find_site(slide, ends[0], s_idx)
        dst = dst or _find_site(slide, ends[1], e_idx)
    if src is None or dst is None:
        return
    c_nv = cx._element.find(qn("p:nvCxnSpPr")).find(qn("p:cNvCxnSpPr"))
    free = attrs.get("free_ends") or []  # ends off a connection site (a port): left unglued
    for tag, shp, idx, end in (("a:stCxn", src, s_idx, "s"), ("a:endCxn", dst, e_idx, "e")):
        if end in free:
            continue
        el = etree.SubElement(c_nv, qn(tag))
        el.set("id", str(shp.shape_id))
        el.set("idx", str(idx))


def _elbow_geometry(cx, attrs: dict, pl: Placed, fh: bool, fv: bool) -> None:
    """Set the bend position and, for vertical routes, the 90 degree rotation of a ``bentConnector3``."""
    adj = attrs.get("adj")
    geom = cx._element.spPr.find(qn("a:prstGeom"))
    if adj is not None and geom is not None and abs(adj - 0.5) > 1e-4:
        av = geom.find(qn("a:avLst"))
        if av is None:
            av = etree.SubElement(geom, qn("a:avLst"))
        gd = etree.SubElement(av, qn("a:gd"))
        gd.set("name", "adj1")
        gd.set("fmla", f"val {round(adj * 100000)}")
    if attrs.get("route") != "v":
        return
    # vertical route: rotate the unrotated (w=|dy|, h=|dx|) box by 90 degrees around the bounding box center.
    # With rot=90 the path starts top-right; flipV moves the start to the left, flipH to the bottom.
    xfrm = cx._element.spPr.find(qn("a:xfrm"))
    mx, my = pl.x + pl.w // 2, pl.y + pl.h // 2
    xfrm.set("rot", "5400000")
    for k in ("flipH", "flipV"):
        xfrm.attrib.pop(k, None)
    if fv:
        xfrm.set("flipH", "1")
    if not fh:
        xfrm.set("flipV", "1")
    xfrm.find(qn("a:off")).set("x", str(mx - pl.h // 2))
    xfrm.find(qn("a:off")).set("y", str(my - pl.w // 2))
    xfrm.find(qn("a:ext")).set("cx", str(pl.h))
    xfrm.find(qn("a:ext")).set("cy", str(pl.w))


def _placeholder(rc: RenderCtx, s, pl: Placed, name: str, label: str) -> None:
    st = Style(
        font_size=rc.theme.sizes.get("caption", DEFAULT_SIZES["caption"]),
        color="muted",
        fill="surface",
        line="border",
        line_width=1,
        align="center",
        valign="middle",
    ).merged(pl.style)
    shp = _autoshape(rc, s, pl.model_copy(update={"style": st}), MSO_SHAPE.RECTANGLE, name)
    shp.line.dash_style = 4  # dash
    from ..ir import Paragraph, Run

    fill_text(rc, shp.text_frame, [Paragraph(runs=[Run(text=label)])], st, 1.0)


# --------------------------------------------------------------------------- second pass


def _resolve_links(rc: RenderCtx) -> None:
    ids = {sl.id: i for i, sl in enumerate(rc.deck.slides) if sl.id}
    for _run_el, rpr, target, src_idx in rc.links:
        idx: int | None = None
        if target.isdigit():
            idx = int(target) - 1
        elif target in ids:
            idx = ids[target]
        rc.slide_index = src_idx
        if idx is None or not 0 <= idx < len(rc.slides):
            rc.diag(
                "bad-jump",
                f"slide link #{target} does not exist; link dropped",
                "use #<n> with n from 1 to the slide count, or a slide id= set with '@id=name'",
                "info",
            )
            continue
        src = rc.slides[src_idx]
        rid = src.part.relate_to(rc.slides[idx].part, RT.SLIDE)
        h = etree.Element(qn("a:hlinkClick"))
        h.set(qn("r:id"), rid)
        h.set("action", "ppaction://hlinksldjump")
        insert_rpr_child(rpr, h)


def _core_properties(prs, deck: Deck) -> None:
    cp = prs.core_properties
    title = deck.title
    if not title:
        for sl in deck.slides:
            if sl.title and sl.title.paragraphs:
                title = " ".join(p.plain for p in sl.title.paragraphs)
                break
    # core properties are limited to 255 characters (python-pptx raises beyond that)
    if title:
        cp.title = title[:255]
    if deck.author:
        cp.author = deck.author[:255]
    if deck.lang:
        cp.language = deck.lang[:255]
