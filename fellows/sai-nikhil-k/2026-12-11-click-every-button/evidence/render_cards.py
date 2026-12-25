"""render_cards.py — three images for the reel, drawn from files, at 2x.

  checklist  Rows of the Checklist sheet of Gavia-test-checklist-2026-12-14.xlsx,
             cell text verbatim, in the workbook's own colours: header #1F2937
             on white, and its conditional formats (Pass #D1FAE5, Fail #FEE2E2,
             Partial #FEF3C7, Not tested #E5E7EB).
  suites     run_suites.out (our re-run of the 15 automated suites) as a
             terminal window, its lines verbatim apart from trimming cargo's
             timing tail.
  storage    Issue #1 as two folder listings: what "Use default" should leave,
             and what it left (storage_nest.out is the code reproduction).

usage: python3 render_cards.py <evidence dir> <out dir>
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

import openpyxl
from playwright.sync_api import sync_playwright

ev, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
FILL = {"Pass": "#D1FAE5", "Fail": "#FEE2E2", "Partial": "#FEF3C7", "Not tested": "#E5E7EB"}
SANS = "-apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "'SF Mono', Menlo, monospace"
e = html.escape


def checklist(first, last, cols):
    wb = openpyxl.load_workbook(ev / "Gavia-test-checklist-2026-12-14.xlsx")
    ws = wb["Checklist"]
    head = [c.value for c in ws[1]]
    idx = [head.index(c) for c in cols]
    width = {"#": 56, "Area": 230, "Feature": 420, "What happened": 760, "Status": 150}
    rows = [r for r in ws.iter_rows(min_row=2, values_only=True) if r[0] is not None and first <= r[0] <= last]
    th = "".join(f"<th style='width:{width[c]}px'>{e(c)}</th>" for c in cols)
    trs = "".join(
        f"<tr style='background:{FILL[r[6]]}'>" + "".join(f"<td>{e(str(r[i]))}</td>" for i in idx) + "</tr>"
        for r in rows)
    return f"""<html><body style="margin:0;background:#fff">
<table style="border-collapse:collapse;font:22px/1.3 {SANS};color:#111827;table-layout:fixed">
<thead><tr style="background:#1F2937;color:#fff;font-weight:700;text-align:left">{th}</tr></thead>
<tbody>{trs}</tbody></table>
<style>th,td{{border:1px solid #D1D5DB;padding:9px 12px;vertical-align:top;text-align:left}}</style>
</body></html>"""


def suites():
    lines = (ev / "run_suites.out").read_text().splitlines()
    rows = []
    for ln in lines:
        if " | " not in ln:
            continue
        res, name, cmd, summary, secs = [s.strip() for s in ln.split(" | ")]
        m = re.search(r"Tests (\d+) passed \((\d+)\)", summary)
        n = re.search(r"test result: ok\. (\d+) passed; (\d+) failed", summary)
        short = (f"{m.group(1)} of {m.group(2)} passed" if m else
                 f"{n.group(1)} passed, {n.group(2)} failed" if n else "clean")
        colour = "#4ADE80" if res == "PASS" else "#F87171"
        rows.append(f"<div><span style='color:{colour};font-weight:700'>{res}</span>  "
                    f"<span style='color:#E5E7EB'>{e(cmd):<48}</span><span style='color:#9CA3AF'>{e(short)}</span></div>")
    head = lines[0].replace("clone: ", "")
    return f"""<html><body style="margin:0;background:#fff">
<div style="width:1500px;border-radius:14px;overflow:hidden;background:#111827;font:24px/1.55 {MONO};box-shadow:0 0 0 1px #374151">
 <div style="background:#1F2937;padding:14px 18px;display:flex;gap:10px;align-items:center">
  <span style="width:16px;height:16px;border-radius:8px;background:#FF5F57;display:inline-block"></span>
  <span style="width:16px;height:16px;border-radius:8px;background:#FEBC2E;display:inline-block"></span>
  <span style="width:16px;height:16px;border-radius:8px;background:#28C840;display:inline-block"></span>
  <span style="color:#9CA3AF;font:20px {SANS};margin-left:14px">gavia · {e(head[:7])} · run_suites.sh</span>
 </div>
 <pre style="margin:0;padding:22px 28px;white-space:pre;color:#E5E7EB">{"".join(rows)}</pre>
</div></body></html>"""


def storage():
    def listing(title, items, note, good):
        def li(name, folder, depth, dim, flag):
            icon = "📁" if folder else "📄"
            mark = f"  <span style='color:#B91C1C;font-weight:700'>{e(flag)}</span>" if flag else ""
            fade = "opacity:.55" if dim else ""
            return (f"<div style='padding:10px 18px;border-top:1px solid #E5E7EB;"
                    f"padding-left:{18 + 34 * depth}px'><span style='{fade}'>{icon} {e(name)}</span>{mark}</div>")
        lis = "".join(li(*it) for it in items)
        border = "#16A34A" if good else "#DC2626"
        return f"""<div style="width:500px;border:3px solid {border};border-radius:14px;overflow:hidden;background:#fff">
  <div style="background:#F3F4F6;padding:12px 18px;font-weight:700">{e(title)}</div>{lis}
  <div style="padding:12px 18px;border-top:1px solid #E5E7EB;color:#374151;background:#F9FAFB">{e(note)}</div></div>"""
    want = listing("Expected: ~/Library/Gavia", [
        ("gavia.db", False, 0, False, ""), ("images", True, 0, False, ""),
        ("tests", True, 0, False, ""), ("thumbs", True, 0, False, "")], "Settings: default location", True)
    got = listing("What happened: ~/Library/Gavia", [
        (".DS_Store", False, 0, True, "← left by Finder"), ("Gavia", True, 0, False, ""),
        ("gavia.db", False, 1, False, ""), ("images", True, 1, False, ""),
        ("tests", True, 1, False, ""), ("thumbs", True, 1, False, "")], "Settings: still not the default", False)
    return f"""<html><body style="margin:0;background:#fff;font:30px/1.3 {SANS};color:#111827">
<div style="display:inline-flex;gap:50px;align-items:flex-start;padding:4px">{want}{got}</div></body></html>"""


CARDS = {
    "checklist_rows_19-29": (lambda: checklist(19, 29, ["#", "Area", "Feature", "Status"]),
                             "Rows 19–29 of the Checklist sheet, Gavia-test-checklist-2026-12-14.xlsx (Sai's file)"),
    "suites_rerun": (suites, "Our re-run of the checklist's 15 automated suites (evidence/run_suites.out)"),
    "storage_nest": (storage, "Diagram of Issue #1 (checklist Issues sheet; reproduced in evidence/storage_nest.out)"),
}

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1700, "height": 1400}, device_scale_factor=2)
    for name, (make, what) in CARDS.items():
        if len(sys.argv) > 3 and name not in sys.argv[3:]:
            continue
        pg.set_content(make())
        pg.wait_for_timeout(300)
        box = pg.evaluate("""(() => { const el = document.body.firstElementChild;
            const r = el.getBoundingClientRect(); return [r.x, r.y, r.width, r.height] })()""")
        png = pg.screenshot(clip={"x": box[0], "y": box[1], "width": box[2], "height": box[3]})
        (out / f"{name}.png").write_bytes(png)
        (out / f"{name}.json").write_text(json.dumps({
            "what": what, "made_by": "evidence/render_cards.py", "license": "Sai's own material",
            "credit": "Gavia test checklist, 14 Dec 2026", "sha256": hashlib.sha256(png).hexdigest()}, indent=2) + "\n")
        print(name, box)
    b.close()
