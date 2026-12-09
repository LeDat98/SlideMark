"""Test helper: pin ``layout.kpi_fill=off`` (the boxed lone-KPI layout) in a deck source with a KPI card.

The default is ``open`` (lone `.kpi` cards drawn without a box, 4+ in two rows). Tests whose subject is the
boxed card (its fill, stripe, rule, band, height, width ratios) pin the older layout. A second ``style:``
line in the front matter replaces the first, so the token is appended to the first ``style:`` line.
"""

from __future__ import annotations

PIN = "layout.kpi_fill=off"


def pin_off(text: str) -> str:
    """``text`` with ``layout.kpi_fill=off`` added to its first front-matter ``style:`` line (or a new one)"""
    if ".kpi" not in text and "@kpi" not in text:
        return text  # (the token would be reported as having no effect here)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith("# ") or ln.startswith("@"):
            break
        if ln.startswith("style:"):
            lines[i] = f"{ln.rstrip()} {PIN}"
            return "\n".join(lines)
    return f"style: {PIN}\n{text}"
