"""pptx -> PDF through LibreOffice UNO with the CJK / Latin autospacing turned off (run by the system python).

    /usr/bin/python3 bench/rubric/lo_pdf.py <deck.pptx> <out.pdf>

LibreOffice adds about a quarter em wherever Japanese and Latin text or digits touch (`3 年間`, `（ 2027 年`);
PowerPoint does not, and DrawingML has no attribute for it. A plain `soffice --convert-to pdf` therefore shows
gaps the real slide does not have, and the judges score them (campaign 2026-12-08, G-06: "stray spaces inside
full-width brackets"). This script loads the deck over UNO, sets ``ParaIsCharacterDistance`` to false on every
shape and table cell, and exports the PDF. It needs the ``uno`` module of the system python (python3-uno) and
honours ``FONTCONFIG_FILE``. Used by ``judge_render.py``; exits 3 when UNO is not available. Known limit: table
cells and chart labels keep LibreOffice's gaps (the cell property is accepted but the table layout ignores it).
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        sys.stderr.write("usage: lo_pdf.py <deck.pptx> <out.pdf>\n")
        return 2
    try:
        import uno
        from com.sun.star.beans import PropertyValue
    except ImportError:
        return 3
    src, out = os.path.abspath(argv[0]), os.path.abspath(argv[1])
    port = 2100 + os.getpid() % 800
    profile = tempfile.mkdtemp(prefix="slidemark-lo-uno-")
    proc = subprocess.Popen(
        [
            "soffice",
            "--headless",
            "--invisible",
            "--norestore",
            f"--accept=socket,host=localhost,port={port};urp;",
            f"-env:UserInstallation=file://{profile}",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    def pv(name: str, value: object):
        p = PropertyValue()
        p.Name, p.Value = name, value
        return p

    try:
        ctx = None
        local = uno.getComponentContext()
        resolver = local.ServiceManager.createInstanceWithContext("com.sun.star.bridge.UnoUrlResolver", local)
        for _ in range(120):
            try:
                ctx = resolver.resolve(
                    f"uno:socket,host=localhost,port={port};urp;StarOffice.ComponentContext"
                )
                break
            except Exception:
                time.sleep(0.5)
        if ctx is None:
            return 4
        desktop = ctx.ServiceManager.createInstanceWithContext("com.sun.star.frame.Desktop", ctx)
        doc = desktop.loadComponentFromURL("file://" + src, "_blank", 0, (pv("Hidden", True),))

        def walk(sh) -> None:
            if sh.supportsService("com.sun.star.drawing.GroupShape"):
                for i in range(sh.Count):
                    walk(sh.getByIndex(i))
                return
            if sh.supportsService("com.sun.star.drawing.TableShape"):
                model = sh.Model
                for r in range(model.RowCount):
                    for c in range(model.ColumnCount):
                        cell = model.getCellByPosition(c, r)
                        try:
                            cell.ParaIsCharacterDistance = False
                        except Exception:
                            pass
                        try:  # a cell keeps the setting on its text range
                            cur = cell.createTextCursor()
                            cur.gotoStart(False)
                            cur.gotoEnd(True)
                            cur.setPropertyValue("ParaIsCharacterDistance", False)
                        except Exception:
                            pass
                return
            try:
                sh.ParaIsCharacterDistance = False
            except Exception:
                pass

        for i in range(doc.DrawPages.Count):
            page = doc.DrawPages.getByIndex(i)
            for j in range(page.Count):
                walk(page.getByIndex(j))
        doc.storeToURL("file://" + out, (pv("FilterName", "impress_pdf_Export"),))
        doc.close(True)
        try:
            desktop.terminate()
        except Exception:
            pass
    finally:
        try:
            proc.wait(timeout=20)
        except subprocess.TimeoutExpired:
            proc.kill()
    return 0 if os.path.exists(out) else 5


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
