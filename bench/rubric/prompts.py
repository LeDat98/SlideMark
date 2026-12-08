"""Judge prompts for one deck: R copies of ``judge_prompt.md`` with the rubric and a shuffled slide order.

    python bench/rubric/prompts.py <png-dir> <out-dir> [--deck "deck A"] [--runs 3]

``<png-dir>`` holds ``slide-01.png`` ... (``slidemark preview``). Writes ``prompt<r>.md`` into ``<out-dir>``;
each judge (a fresh context) reads its prompt, reads the images in the listed order and writes
``run<r>-<deck id>.json`` (protocol: ``docs/DESIGN_RUBRIC.md`` section 9). The slide number is the number in
the file name.
"""

from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def prompts(png_dir: Path, deck: str, runs: int) -> list[str]:
    body = (HERE / "judge_prompt.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
    rubric = "\n\n".join((HERE / f).read_text(encoding="utf-8") for f in ("general.yaml", "topics.yaml"))
    slides = sorted(str(p.resolve()) for p in png_dir.glob("slide-*.png"))
    out = []
    for r in range(1, runs + 1):
        order = slides[:]
        random.Random(r * 17 + len(slides)).shuffle(order)
        listed = ", ".join(order) + " (the slide number is the number in the file name)"
        out.append(body.replace("{RUBRIC}", rubric).replace("{SLIDES}", listed).replace("{DECK}", deck))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("png_dir", type=Path)
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--deck", default="deck A")
    ap.add_argument("--runs", type=int, default=3)
    a = ap.parse_args(argv)
    a.out_dir.mkdir(parents=True, exist_ok=True)
    for r, text in enumerate(prompts(a.png_dir, a.deck, a.runs), 1):
        (a.out_dir / f"prompt{r}.md").write_text(text, encoding="utf-8")
    sys.stdout.write(f"wrote {a.runs} prompts to {a.out_dir}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
