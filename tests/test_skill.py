"""Skill docs: token budgets, and every SlideMark example in them parses without warnings."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from slidemark.parser import parse

tiktoken = pytest.importorskip("tiktoken")
SKILL = Path(__file__).resolve().parent.parent / "src" / "slidemark" / "skill"
FENCE = re.compile(r"^(`{3,})markdown\n(.*?)^\1\s*$", re.S | re.M)


def _tokens(text: str) -> int:
    return len(tiktoken.get_encoding("o200k_base").encode(text))


def test_budgets():
    # SKILL.md is the only document an agent reads (docs/AGENT_COST.md): budget for completeness, not brevity;
    # 5000 since the composition vocabulary (16 forms, one line each); was 3800 at wave 3; target stays 3500
    # 5060 since the setup lines (owner, 2026-10-08): on a new machine an agent has this page only
    # 5120 since the description says when to use the page (owner, 2026-10-08): LESSONS.md "skill trigger"
    # 6600 since the design guide (owner, 2026-10-08): palette + motif, a visual on every slide, type scale,
    # the never / avoid lists and the three-step check, after the pptxgenjs comparison (docs/PLAN.md)
    # 6900 since icon discs / card.elevation / conclusion.icon (wave 2026-10-08; lane B's forms come next)
    # 7100 since @stairs / @nested / @flow disc / @cycle icons (wave 2026-10-08 lane B)
    # 7300 since cover.art, the steps card look and shape blocks (wave 2)
    # 7400 since @arch / @swimlane / @sequence / @venn and node roles (run 2026-11-08, diagram-design types)
    # 6700 and 21,500 characters since 2026-12-09 (docs/TARGETS.md PC4): the page and a brief must come back in
    # one 30,000-character tool result, or the agent spends two more calls re-reading (cost is calls first)
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert _tokens(text) <= 6700 and len(text) <= 21500
    refs = sorted((SKILL / "reference").glob("*.md"))
    assert len(refs) >= 5
    for p in refs:
        assert _tokens(p.read_text(encoding="utf-8")) <= 800, p.name


def test_examples_parse_clean():
    files = [SKILL / "SKILL.md", *sorted((SKILL / "reference").glob("*.md"))]
    count = 0
    for p in files:
        for m in FENCE.finditer(p.read_text(encoding="utf-8")):
            body = m.group(2)
            if not body.lstrip().startswith(("#", "theme:", "@", "{", "|", ">")) and "```" not in body:
                continue
            src = body if body.lstrip().startswith(("#", "theme:")) else "# T\n" + body
            deck = parse(src)
            bad = [str(d) for d in deck.diagnostics if d.level != "info"]
            assert not bad, f"{p.name}: {bad}"
            count += 1
    assert count >= 6
