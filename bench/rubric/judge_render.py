"""Render a deck for the judges as PowerPoint shows it: a real bold CJK face, no CJK / Latin autospacing.

    python bench/rubric/judge_render.py deck.pptx <png-dir>

The repo's ``fonts.conf`` maps Meiryo / Yu Gothic to IPAPGothic, which has no bold: LibreOffice then draws bold
Japanese text with squeezed glyphs, and the judges score that as a defect of the slide (campaign 2026-12-08: G-06
and G-12 = 2 on highlighted table rows). PowerPoint has the bold face, so the judged image should too. When
``fonts-noto-cjk`` is installed this writes a copy of ``fonts.conf`` with ``Noto Sans CJK JP`` first in every CJK
list and renders with it; without the package it renders as ``slidemark preview`` does and says so. Goldens and
the gallery keep the repo's ``fonts.conf`` (docs/RENDERING.md). When the system python has LibreOffice's ``uno``
module the PDF is made by ``lo_pdf.py``, which turns off the quarter-em gaps LibreOffice adds between Japanese
and Latin text (PowerPoint has none); else by ``slidemark preview``.
"""

# ruff: noqa: E501
from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CONF = ROOT / "src" / "slidemark" / "fonts" / "fonts.conf"
NOTO = "Noto Sans CJK JP"


def judge_conf(text: str) -> str:
    """``fonts.conf`` with Noto first where IPAPGothic led a list; the aliases of the Noto names go."""
    lines = [
        ln for ln in text.splitlines() if not re.search(r"<family>Noto Sans (CJK )?JP</family><prefer>", ln)
    ]
    return "\n".join(lines).replace(
        "<family>IPAPGothic</family>", f"<family>{NOTO}</family><family>IPAPGothic</family>"
    )


def has_noto() -> bool:
    try:
        out = subprocess.run(["fc-list", NOTO], capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return False
    return bool(out.strip())


def system_python() -> str | None:
    """A python that has LibreOffice's ``uno`` module (the venv's does not)."""
    for exe in ("/usr/bin/python3", "python3"):
        try:
            ok = subprocess.run([exe, "-c", "import uno"], capture_output=True, timeout=20).returncode == 0
        except (OSError, subprocess.SubprocessError):
            ok = False
        if ok:
            return exe
    return None


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 2:
        sys.stderr.write(__doc__.split("\n\n")[1] + "\n")
        return 2
    env = dict(os.environ)
    out = Path(args[1])
    with tempfile.TemporaryDirectory() as tmp:
        if has_noto():
            conf = Path(tmp) / "fonts-judge.conf"
            conf.write_text(judge_conf(CONF.read_text(encoding="utf-8")), encoding="utf-8")
            env["FONTCONFIG_FILE"] = str(conf)
        else:
            env.setdefault("FONTCONFIG_FILE", str(CONF))
            sys.stderr.write("fonts-noto-cjk is not installed: bold CJK text will look squeezed\n")
        exe = system_python()
        pdf = Path(tmp) / "deck.pdf"
        if (
            exe
            and subprocess.run(
                [exe, str(HERE / "lo_pdf.py"), args[0], str(pdf)], env=env, check=False
            ).returncode
            == 0
        ):
            import pypdfium2 as pdfium

            out.mkdir(parents=True, exist_ok=True)
            doc = pdfium.PdfDocument(str(pdf))
            for i in range(len(doc)):
                page = doc[i]
                image = page.render(scale=1280 / page.get_width()).to_pil().convert("RGB")
                image.save(out / f"slide-{i + 1:02d}.png", optimize=True)
            doc.close()
            return 0
        sys.stderr.write(
            "LibreOffice UNO is not available: CJK / Latin gaps of LibreOffice stay in the image\n"
        )
        cmd = [sys.executable, "-m", "slidemark.cli", "preview", args[0], "-o", args[1]]
        return subprocess.run(cmd, env=env, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
