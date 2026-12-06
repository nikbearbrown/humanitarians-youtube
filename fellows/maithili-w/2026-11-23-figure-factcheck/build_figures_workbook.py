"""Build a reviewer workbook (Chapter_N_figures_review.xlsx) from a chapter's figures JSON.

Usage:
    python build_figures_workbook.py Chapter1/Chapter_1_figures_data.json

All figure, issue, claim and note content comes from the JSON. The workbook is
written next to the JSON. Each figure's image is looked up by file name in the
images/ folder beside the JSON; a ~500 px thumbnail is embedded (made in memory,
originals untouched) with a relative link to the full-size file. Requires
openpyxl and Pillow.
"""
import datetime
import io
import json
import os
import sys

from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.drawing.spreadsheet_drawing import AnchorMarker, OneCellAnchor
from openpyxl.drawing.xdr import XDRPositiveSize2D
from openpyxl.utils import column_index_from_string
from openpyxl.utils.units import pixels_to_EMU
from PIL import Image as PILImage
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

FONT = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="1F3864")
HEADER_FONT = Font(name=FONT, bold=True, color="FFFFFF")
BODY_FONT = Font(name=FONT)
BOLD_FONT = Font(name=FONT, bold=True)
TITLE_FONT = Font(name=FONT, bold=True, size=14)
REVIEWER_FILL = PatternFill("solid", fgColor="FFF9DB")  # cells reviewers fill in
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")

# Urgency colors: Level 1 red, Level 2 amber, Level 3 grey.
URGENCY_STYLES = {
    1: (PatternFill("solid", fgColor="FFC7CE"), Font(name=FONT, bold=True, color="9C0006")),
    2: (PatternFill("solid", fgColor="FFEB9C"), Font(name=FONT, bold=True, color="9C5700")),
    3: (PatternFill("solid", fgColor="D9D9D9"), Font(name=FONT, bold=True, color="404040")),
}

VERDICTS = ["Pass", "Pass (simplified)", "Needs review"]
THUMB_WIDTH_PX = 500
IMAGE_COL_WIDTH = 73  # Excel character units; ~520 px, so a 500 px thumbnail fits
PX_TO_PT = 0.75
MAX_ROW_PT = 409  # Excel's maximum row height


def make_thumbnail(path, max_row_pt=MAX_ROW_PT):
    """Return (in-memory JPEG thumbnail, width_px, height_px). The original file is only read."""
    with PILImage.open(path) as im:
        im.load()
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            bg = PILImage.new("RGB", im.size, "white")
            bg.paste(im, mask=im.getchannel("A"))
            im = bg
        else:
            im = im.convert("RGB")
        if im.width > THUMB_WIDTH_PX:
            im = im.resize((THUMB_WIDTH_PX, round(im.height * THUMB_WIDTH_PX / im.width)), PILImage.LANCZOS)
        # Keep the row within Excel's maximum height.
        max_h_px = int((max_row_pt - 8) / PX_TO_PT)
        if im.height > max_h_px:
            im = im.resize((round(im.width * max_h_px / im.height), max_h_px), PILImage.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=85, optimize=True)
        buf.seek(0)
        return buf, im.width, im.height
ISSUE_TYPES = ["factual error", "misleading or unclear", "editorial"]


def write_table(ws, headers, rows, widths, reviewer_cols=()):
    """Write a header row plus data rows; freeze, bold and wrap. Returns the last data row."""
    ws.append(headers)
    for cell in ws[1]:
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="center")
        cell.border = BORDER
    for row in rows:
        ws.append(row)
    last = ws.max_row
    for r in ws.iter_rows(min_row=2, max_row=last):
        for cell in r:
            cell.font = BODY_FONT
            cell.alignment = WRAP
            cell.border = BORDER
            if headers[cell.column - 1] in reviewer_cols:
                cell.fill = REVIEWER_FILL
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{max(last, 1)}"
    return last


def add_dropdown(ws, col_letter, options, last_row, prompt):
    dv = DataValidation(type="list", formula1='"' + ",".join(options) + '"', allow_blank=True,
                        showErrorMessage=True, errorTitle="Invalid value",
                        error="Choose one of: " + ", ".join(options),
                        showInputMessage=True, promptTitle="Reviewer", prompt=prompt)
    ws.add_data_validation(dv)
    dv.add(f"{col_letter}2:{col_letter}{max(last_row, 2)}")


def color_urgency(ws, col_letter, last_row):
    """Conditional fills so reviewer-entered urgencies are colored too."""
    rng = f"{col_letter}2:{col_letter}{max(last_row, 2)}"
    for level, (fill, font) in URGENCY_STYLES.items():
        ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[str(level)], fill=fill, font=font))


def col_of(headers, name):
    return get_column_letter(headers.index(name) + 1)


def main(json_path):
    json_path = os.path.abspath(json_path)
    with open(json_path, encoding="utf-8") as f:
        data = json.load(f)
    chapter = data["chapter"]
    figures = data["figures"]
    out_path = os.path.join(os.path.dirname(json_path), f"Chapter_{chapter}_figures_review.xlsx")

    wb = Workbook()
    summary = wb.active
    summary.title = "Summary"

    # ---------- Figures ----------
    ws_fig = wb.create_sheet("Figures")
    fig_headers = ["Figure", "Image", "Full-size Image", "File and Section", "Image File", "Source Line",
                   "Caption", "Comparison Case", "Verdict", "Urgency", "Level 1 Issues", "Level 2 Issues",
                   "Level 3 Issues", "Reviewer Agrees with Verdict", "Reviewer Urgency", "Missed Issues",
                   "Reviewer Comments"]
    fig_reviewer = fig_headers[-4:]
    images_dir = os.path.join(os.path.dirname(json_path), "images")
    fig_rows, image_paths = [], []
    for i, fig in enumerate(figures, start=2):
        file_section = f"{fig['mdx_file']}:{fig['mdx_line']}\n{fig['section']}"
        counts = [f'=COUNTIFS(Issues!$A:$A,$A{i},Issues!$D:$D,{lvl})' for lvl in (1, 2, 3)]
        # A figure may list several images ("image_files"). If a linked file is missing and the JSON
        # names an "intended_image_file", that file is shown instead and the substitution is noted.
        names = [os.path.basename(p) for p in (fig.get("image_files") or [fig["image_file"]])]
        found, missing, notes = [], [], []
        for name in names:
            if os.path.isfile(os.path.join(images_dir, name)):
                found.append(name)
                continue
            alt = os.path.basename(fig.get("intended_image_file") or "")
            if alt and os.path.isfile(os.path.join(images_dir, alt)):
                found.append(alt)
                notes.append(f"Linked file {name} not found; thumbnail shows intended file {alt}")
            else:
                missing.append(name)
        image_paths.append([os.path.join(images_dir, n) for n in found])
        image_cell = "\n".join([f"Image not found: images/{n}" for n in missing]) or None
        image_file_cell = "\n".join([fig["image_file"]] + notes)
        fig_rows.append([fig["figure"], image_cell,
                         "\n".join(f"images/{n}" for n in found) or "—", file_section, image_file_cell,
                         "Yes" if fig["has_source_line"] else "No", fig["caption"], fig["comparison_case"],
                         fig["verdict"], fig["urgency"] if fig["urgency"] is not None else "None",
                         *counts, None, None, None, None])
    fig_last = write_table(ws_fig, fig_headers, fig_rows,
                           [9, IMAGE_COL_WIDTH, 18, 34, 22, 9, 70, 15, 15, 10, 9, 9, 9, 14, 12, 40, 40],
                           fig_reviewer)
    img_col = col_of(fig_headers, "Image")
    link_idx = fig_headers.index("Full-size Image") + 1
    embedded = 0
    gap_px = 6
    for r, paths in enumerate(image_paths, start=2):
        if not paths:
            continue
        # Several images share the row's height budget and are stacked top to bottom in the cell.
        share_pt = (MAX_ROW_PT - (len(paths) - 1) * gap_px * PX_TO_PT) / len(paths)
        y = 0
        for path in paths:
            buf, w, h = make_thumbnail(path, share_pt)
            xl_img = XLImage(buf)
            xl_img.width, xl_img.height = w, h
            if y == 0:
                ws_fig.add_image(xl_img, f"{img_col}{r}")
            else:
                xl_img.anchor = OneCellAnchor(
                    _from=AnchorMarker(col=column_index_from_string(img_col) - 1, row=r - 1,
                                       colOff=0, rowOff=pixels_to_EMU(y)),
                    ext=XDRPositiveSize2D(pixels_to_EMU(w), pixels_to_EMU(h)))
                ws_fig.add_image(xl_img)
            y += h + gap_px
            embedded += 1
        ws_fig.row_dimensions[r].height = min((y - gap_px) * PX_TO_PT + 6, MAX_ROW_PT)
        link = ws_fig.cell(r, link_idx)
        link.hyperlink = link.value.split("\n")[0]  # relative; Excel allows one link per cell
        link.font = Font(name=FONT, color="0563C1", underline="single")
    print(f"Embedded {embedded} images for {sum(1 for p in image_paths if p)} of {len(figures)} figures")
    for c in (fig_headers.index("Urgency"), fig_headers.index("Level 1 Issues"),
              fig_headers.index("Level 2 Issues"), fig_headers.index("Level 3 Issues")):
        for r in range(2, fig_last + 1):
            ws_fig.cell(r, c + 1).alignment = Alignment(horizontal="center", vertical="top")
    add_dropdown(ws_fig, col_of(fig_headers, "Reviewer Agrees with Verdict"), ["Yes", "No"], fig_last,
                 "Do you agree with the verdict?")
    add_dropdown(ws_fig, col_of(fig_headers, "Reviewer Urgency"), ["1", "2", "3", "None"], fig_last,
                 "Your urgency for this figure (None = passes).")
    color_urgency(ws_fig, col_of(fig_headers, "Urgency"), fig_last)
    color_urgency(ws_fig, col_of(fig_headers, "Reviewer Urgency"), fig_last)

    # ---------- Issues (sorted by urgency, then figure order) ----------
    ws_iss = wb.create_sheet("Issues")
    iss_headers = ["Figure", "Issue", "Type", "Urgency", "Evidence / Source",
                   "Real Issue?", "Reviewer Urgency", "Reviewer Comments"]
    fig_order = {fig["figure"]: n for n, fig in enumerate(figures)}
    issues = [(fig["figure"], iss) for fig in figures for iss in fig["issues"]]
    issues.sort(key=lambda x: (x[1]["urgency"], fig_order[x[0]]))
    iss_rows = [[fnum, iss["description"], iss["type"], iss["urgency"], iss["evidence"], None, None, None]
                for fnum, iss in issues]
    iss_last = write_table(ws_iss, iss_headers, iss_rows, [9, 70, 20, 10, 55, 16, 12, 40], iss_headers[-3:])
    for r in range(2, iss_last + 1):
        ws_iss.cell(r, 4).alignment = Alignment(horizontal="center", vertical="top")
    add_dropdown(ws_iss, col_of(iss_headers, "Real Issue?"), ["True positive", "False positive"], iss_last,
                 "Is this a real problem in the figure?")
    add_dropdown(ws_iss, col_of(iss_headers, "Reviewer Urgency"), ["1", "2", "3"], iss_last,
                 "Your urgency for this issue.")
    color_urgency(ws_iss, col_of(iss_headers, "Urgency"), iss_last)
    color_urgency(ws_iss, col_of(iss_headers, "Reviewer Urgency"), iss_last)

    # ---------- Claims ----------
    ws_cl = wb.create_sheet("Claims")
    cl_headers = ["Figure", "Claim ID", "Claim", "From", "Verdict", "Source Link", "Passage"]
    cl_rows = []
    for fig in figures:
        for c in fig["claims"]:
            cl_rows.append([fig["figure"], c["id"], c["claim"], c["from"].capitalize(), c["verdict"],
                            "\n".join(c["source_urls"]) if c["source_urls"] else "—", c["passage"]])
    cl_last = write_table(ws_cl, cl_headers, cl_rows, [9, 9, 40, 12, 20, 55, 80])
    link_col = cl_headers.index("Source Link") + 1
    for r in range(2, cl_last + 1):
        cell = ws_cl.cell(r, link_col)
        if isinstance(cell.value, str) and cell.value.startswith("http"):
            cell.hyperlink = cell.value.split("\n")[0]  # Excel allows one link per cell; all URLs stay visible.
            cell.font = Font(name=FONT, color="0563C1", underline="single")

    # ---------- Chapter Notes ----------
    ws_notes = wb.create_sheet("Chapter Notes")
    note_rows = [[n, note["note"], note.get("source", "")] for n, note in enumerate(data["chapter_notes"], start=1)]
    write_table(ws_notes, ["#", "Note", "Source"], note_rows, [5, 100, 45])

    # ---------- Summary ----------
    ws = summary
    ws.column_dimensions["A"].width = 34
    ws.column_dimensions["B"].width = 90
    row = 1

    def put(label, value=None, bold_label=True):
        nonlocal row
        a = ws.cell(row, 1, label)
        a.font = BOLD_FONT if bold_label else BODY_FONT
        a.alignment = WRAP
        if value is not None:
            b = ws.cell(row, 2, value)
            b.font = BODY_FONT
            b.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left")
        row += 1
        return row - 1

    def section(title):
        nonlocal row
        row += 1
        for col in (1, 2):
            c = ws.cell(row, col, title if col == 1 else None)
            c.font = HEADER_FONT
            c.fill = HEADER_FILL
        row += 1

    ws.cell(row, 1, f"Chapter {chapter} Figures Review").font = TITLE_FONT
    row += 2
    put("Chapter", chapter)
    put("Date generated", datetime.date.today().isoformat())
    put("Source JSON file", os.path.basename(json_path))
    put("Figures in JSON", len(figures))

    section("Urgency levels")
    for level, text in data["urgency_levels"].items():
        r = put(f"Level {level}", text)
        fill, font = URGENCY_STYLES[int(level)]
        ws.cell(r, 1).fill, ws.cell(r, 1).font = fill, font

    vc, uc = col_of(fig_headers, "Verdict"), col_of(fig_headers, "Urgency")
    section("Figures by verdict")
    for v in VERDICTS:
        put(v, f'=COUNTIF(Figures!${vc}$2:${vc}${fig_last},"{v}")', bold_label=False)
    put("Total", f"=COUNTA(Figures!$A$2:$A${fig_last})")

    section("Figures by urgency")
    for lvl in (1, 2, 3):
        r = put(f"Level {lvl}", f"=COUNTIF(Figures!${uc}$2:${uc}${fig_last},{lvl})", bold_label=False)
        fill, font = URGENCY_STYLES[lvl]
        ws.cell(r, 1).fill, ws.cell(r, 1).font = fill, font
    put("None (passes)", f'=COUNTIF(Figures!${uc}$2:${uc}${fig_last},"None")', bold_label=False)

    section("Issues by urgency")
    for lvl in (1, 2, 3):
        r = put(f"Level {lvl}", f"=COUNTIF(Issues!$D$2:$D${iss_last},{lvl})", bold_label=False)
        fill, font = URGENCY_STYLES[lvl]
        ws.cell(r, 1).fill, ws.cell(r, 1).font = fill, font
    put("Total", f"=COUNTA(Issues!$A$2:$A${iss_last})")

    section("Issues by type")
    for t in ISSUE_TYPES:
        put(t, f'=COUNTIF(Issues!$C$2:$C${iss_last},"{t}")', bold_label=False)

    section("How to use the reviewer columns")
    notes = [
        ("Where to write", "Only the pale-yellow columns on the Figures and Issues sheets. Everything else is generated from the JSON and will be overwritten when the workbook is rebuilt."),
        ("Figures sheet", "Reviewer Agrees with Verdict: Yes or No. Reviewer Urgency: the level you would assign (1, 2, 3, or None if the figure should pass). Missed Issues: anything wrong with the figure that the Issues sheet does not list. Reviewer Comments: free text."),
        ("Issues sheet", "Real Issue?: True positive if the problem is real, False positive if it is not. Reviewer Urgency: 1, 2 or 3 if you would rate it differently (leave blank to accept). Reviewer Comments: free text, e.g. the source you checked."),
        ("Example (Issues row)", "Real Issue? = True positive · Reviewer Urgency = 2 · Reviewer Comments = \"Drawing is ambiguous rather than wrong; checked against Alberts NBK26856.\""),
        ("Claims and Chapter Notes", "Reference only. Use them to check the evidence behind each verdict."),
    ]
    for label, text in notes:
        put(label, text)

    ws.freeze_panes = "A2"
    wb.calculation.fullCalcOnLoad = True
    wb.save(out_path)
    print(out_path)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python build_figures_workbook.py path/to/Chapter_N_figures_data.json")
    main(sys.argv[1])
