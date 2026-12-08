"""Compose the four STILL beats (F02, F03, F04, F07) at 3840x2160 plus native 2160x3840 pantry versions.

Reads only: medhavi-cancer/public/images (figures), the snovy-d evidence folder (verdicts, workbook cells).
Writes only: media/<bid>.png and pantry/<bid>-916.png in this reel.
Run with a Python that has Pillow + openpyxl:  python3 -I scripts/compose_stills.py
"""
import json
from pathlib import Path

import openpyxl
from PIL import Image, ImageDraw, ImageFont

REEL = Path(__file__).resolve().parent.parent
GH = Path.home() / 'Documents/GitHub'
IMG = GH / 'medhavi-cancer'
EV = GH / 'humanitarians-youtube/fellows/snovy-d'
FONTS = GH / 'brutalist.art/runtime/fonts/Inter/static'

PAPER, CARD, INK, CLAY = '#F2F0E9', '#FAF9F5', '#3D3929', '#D97757'
MUTED, RULE = '#7A7466', '#D8D3C4'
W, H = 3840, 2160


def font(size, medium=False):
    return ImageFont.truetype(str(FONTS / ('Inter_28pt-Medium.ttf' if medium else 'Inter_28pt-Regular.ttf')), size)


def canvas(w, h):
    im = Image.new('RGB', (w, h), PAPER)
    return im, ImageDraw.Draw(im)


def fit(im, bw, bh):
    s = min(bw / im.width, bh / im.height)
    return im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)


def wrap(d, text, f, width):
    lines, cur = [], ''
    for word in text.split():
        t = (cur + ' ' + word).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, xy, text, f, width, fill=INK, gap=1.32):
    x, y = xy
    for line in wrap(d, text, f, width):
        d.text((x, y), line, font=f, fill=fill)
        y += round(f.size * gap)
    return y


def ring(d, box, width=14, pad=18):
    x0, y0, x1, y1 = box
    d.rounded_rectangle((x0 - pad, y0 - pad, x1 + pad, y1 + pad), radius=40, outline=CLAY, width=width)


def chip(d, xy, text, f, fill=CLAY, fg=CARD, padx=None, pady=None):
    padx = padx or round(f.size * .55)
    pady = pady or round(f.size * .28)
    x, y = xy
    tw = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + tw + 2 * padx, y + f.size + 2 * pady), radius=f.size, fill=fill)
    d.text((x + padx, y + pady - round(f.size * .08)), text, font=f, fill=fg)
    return x + tw + 2 * padx


# Title-safe is 5% per side (qc/final_frame_check.py). Ken Burns zooms up to 8% toward the
# focus, so content is refit into a box that stays inside title-safe after the crop.
SAFE_BOX = {(3840, 2160): (400, 250, 3440, 1910), (2160, 3840): (200, 340, 1960, 3500)}


def safe_fit(im):
    from PIL import ImageChops
    box = SAFE_BOX[im.size]
    diff = ImageChops.difference(im, Image.new('RGB', im.size, PAPER)).convert('L').point(lambda v: 255 if v > 28 else 0)
    bb = diff.getbbox()
    if not bb:
        return im
    content = im.crop(bb)
    bw, bh = box[2] - box[0], box[3] - box[1]
    s = min(bw / content.width, bh / content.height, 1.0)
    if s < 1.0:
        content = content.resize((round(content.width * s), round(content.height * s)), Image.LANCZOS)
    out = Image.new('RGB', im.size, PAPER)
    out.paste(content, (box[0] + (bw - content.width) // 2, box[1] + (bh - content.height) // 2))
    return out


def save(im, rel):
    p = REEL / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    im = safe_fit(im)
    im.save(p, optimize=True)
    print(rel, im.size)


# ---------------------------------------------------------------- F02 contact sheet
DATA = json.loads((EV / '2026-11-05-ch2-figure-factcheck/Chapter_2_figures_data.json').read_text())
NCI = {'2.1.1', '2.1.3', '2.1.4', '2.1.5', '2.5.1', '2.5.2'}  # inventory: source lines name NCI
CREDIT = 'NCI images: NIH National Cancer Institute (NCI) · 2.1.1 and 2.1.5 illustrated by Jane Hurd'


def tile(d, im, f, x, y, cw, ch):
    d.rounded_rectangle((x, y, x + cw, y + ch), radius=28, fill=CARD, outline=RULE, width=3)
    ih = round(ch * .70)
    pic = fit(Image.open(IMG / f['image_file']).convert('RGB'), cw - 40, ih - 30)
    im.paste(pic, (x + (cw - pic.width) // 2, y + 20 + (ih - 30 - pic.height) // 2))
    ty = y + ih + 6
    d.text((x + 28, ty), 'Figure ' + f['figure'], font=font(48, True), fill=INK)
    passed = f['verdict'].startswith('Pass')
    d.text((x + 28, ty + 66), f['verdict'], font=font(40), fill='#4A7C59' if passed else MUTED)
    cx = x + 28
    cy = ty + 130
    if f['urgency'] == 1:
        cx = chip(d, (cx, cy), 'factual error', font(34, True)) + 14
    if f['figure'] in NCI:
        chip(d, (cx, cy), 'NCI', font(34, True), fill=INK)


def counts_tile(d, x, y, cw, ch, big=72):
    d.rounded_rectangle((x, y, x + cw, y + ch), radius=28, fill=PAPER, outline=CLAY, width=5)
    rows = [('11', 'figures'), ('1', 'Pass (simplified)'), ('10', 'Needs review'),
            ('2', 'with factual errors'), ('30', 'issues'), ('50', 'sourced claims')]
    step = (ch - 60) / len(rows)
    for i, (n, label) in enumerate(rows):
        yy = y + 30 + i * step
        d.text((x + 36, yy), n, font=font(big, True), fill=CLAY if n == '2' else INK)
        d.text((x + 36 + round(big * 1.6), yy + round(big * .18)), label, font=font(round(big * .6)), fill=INK)


def f02():
    figs = DATA['figures']
    assert len(figs) == 11
    # landscape: 6 x 2
    im, d = canvas(W, H)
    d.text((120, 70), 'Chapter 2 · 11 figures checked', font=font(96, True), fill=INK)
    d.text((120, 196), 'Verdicts from Chapter_2_figures_report.md', font=font(48), fill=MUTED)
    gx, gy, cols, gap = 120, 300, 6, 30
    cw = (W - 2 * gx - (cols - 1) * gap) // cols
    ch = (H - gy - 150 - gap) // 2
    for i, f in enumerate(figs):
        tile(d, im, f, gx + (i % cols) * (cw + gap), gy + (i // cols) * (ch + gap), cw, ch)
    counts_tile(d, gx + 5 * (cw + gap), gy + ch + gap, cw, ch, big=78)
    d.text((120, H - 110), CREDIT, font=font(44), fill=MUTED)
    save(im, 'media/F02.png')
    # portrait: 3 x 4
    pw, ph = 2160, 3840
    im, d = canvas(pw, ph)
    d.text((100, 120), 'Chapter 2', font=font(110, True), fill=INK)
    d.text((100, 260), '11 figures checked', font=font(80), fill=INK)
    d.text((100, 370), 'Verdicts from Chapter_2_figures_report.md', font=font(46), fill=MUTED)
    gx, gy, cols, gap = 100, 500, 3, 30
    cw = (pw - 2 * gx - (cols - 1) * gap) // cols
    ch = (ph - gy - 260 - 3 * gap) // 4
    for i, f in enumerate(figs):
        tile(d, im, f, gx + (i % cols) * (cw + gap), gy + (i // cols) * (ch + gap), cw, ch)
    counts_tile(d, gx + 2 * (cw + gap), gy + 3 * (ch + gap), cw, ch, big=70)
    para(d, (100, ph - 220), CREDIT, font(44), pw - 200, fill=MUTED)
    save(im, 'pantry/F02-916.png')


# ---------------------------------------------------------------- F03 TNM figure
# ring boxes in source pixels (2048x2048), placed by looking at the image
N_LABELS = (725, 1335, 1255, 1480)      # "N1 (1-2 enlarged nodes)" + "N2 (4+ enlarged nodes)"
ARIAL = (1700, 1972, 2012, 2030)        # "Arial minimum 11pt"
F03_PANEL = [
    ('Figure 2.4.2 · TNM staging', True),
    ('AI-generated · Medhavy textbook', False),
    ('', False),
    ('Figure: N1 = 1–2 nodes, N2 = 4+', True),
    ('So 3 nodes fit neither.', False),
    ('', False),
    ('NCI PDQ: 3 underarm nodes = N1', True),
    ('N2 = 4–9 nodes · N3 missing', False),
    ('', False),
    ('Corner: "Arial minimum 11pt"', True),
    ('a design instruction printed into the image', False),
]


def panel(d, x, y, width, rows, size):
    for text, strong in rows:
        if not text:
            y += round(size * .7)
            continue
        y = para(d, (x, y), text, font(size, strong), width, fill=CLAY if strong and text.startswith(('Figure:', 'NCI', 'Corner')) else INK)
    return y


def f03():
    src = Image.open(IMG / 'public/images/2-4-3.png').convert('RGB')
    im, d = canvas(W, H)
    x0, y0 = 120, (H - src.height) // 2
    d.rounded_rectangle((x0 - 20, y0 - 20, x0 + src.width + 20, y0 + src.height + 20), radius=30, fill='white', outline=RULE, width=3)
    im.paste(src, (x0, y0))
    for b in (N_LABELS, ARIAL):
        ring(d, (x0 + b[0], y0 + b[1], x0 + b[2], y0 + b[3]))
    panel(d, x0 + src.width + 160, 380, W - (x0 + src.width + 160) - 120, F03_PANEL, 80)
    save(im, 'media/F03.png')
    pw, ph = 2160, 3840
    im, d = canvas(pw, ph)
    x0, y0 = (pw - src.width) // 2, 200
    d.rounded_rectangle((x0 - 20, y0 - 20, x0 + src.width + 20, y0 + src.height + 20), radius=30, fill='white', outline=RULE, width=3)
    im.paste(src, (x0, y0))
    for b in (N_LABELS, ARIAL):
        ring(d, (x0 + b[0], y0 + b[1], x0 + b[2], y0 + b[3]))
    panel(d, 140, y0 + src.height + 140, pw - 280, F03_PANEL, 76)
    save(im, 'pantry/F03-916.png')


# ---------------------------------------------------------------- F04 oncogene figure
PROTO = (368, 508, 612, 560)  # "Proto-oncogene ->" label and arrow, source pixels (900x1350)
CAPTION = 'An oncogene in a normal cell appears to regulate and influence cell growth and division.'
F04_CREDIT = 'Illustration: Jane Hurd / NIH National Cancer Institute'


def caption_block(d, x, y, width, size):
    d.text((x, y), 'Figure 2.1.1 · NCI illustration', font=font(size, True), fill=INK)
    y += round(size * 1.9)
    d.text((x, y), 'Caption says', font=font(round(size * .75), True), fill=MUTED)
    y += round(size * 1.2)
    f = font(size)
    # draw caption with "oncogene" (first word match) underlined in clay
    lines = wrap(d, '“' + CAPTION + '”', f, width)
    for line in lines:
        d.text((x, y), line, font=f, fill=INK)
        i = line.find('oncogene')
        if i >= 0 and 'Proto' not in line:
            ox = x + d.textlength(line[:i], font=f)
            ow = d.textlength('oncogene', font=f)
            d.rectangle((ox, y + size * 1.12, ox + ow, y + size * 1.12 + 10), fill=CLAY)
        y += round(size * 1.35)
    y += round(size * 1.0)
    d.text((x, y), 'NCI defines', font=font(round(size * .75), True), fill=MUTED)
    y += round(size * 1.2)
    defn = 'proto-oncogene: “A gene involved in normal cell growth.”'
    n = len(wrap(d, defn, font(size, True), width - 80))
    bh = 68 + round(size * 1.32) * n
    d.rounded_rectangle((x, y, x + width, y + bh), radius=30, fill=CARD, outline=CLAY, width=5)
    para(d, (x + 40, y + 30), defn, font(size, True), width - 80)
    y += bh + round(size * 1.0)
    para(d, (x, y), 'The image itself labels it “Proto-oncogene”.', font(size), width)
    return y


def f04():
    src = Image.open(IMG / 'public/images/2-1-1.jpg').convert('RGB')  # native size, not upscaled
    im, d = canvas(W, H)
    x0, y0 = 360, (H - src.height) // 2 - 40
    im.paste(src, (x0, y0))
    ring(d, (x0 + PROTO[0], y0 + PROTO[1], x0 + PROTO[2], y0 + PROTO[3]), width=10, pad=14)
    d.text((x0, y0 + src.height + 40), F04_CREDIT, font=font(40), fill=MUTED)
    caption_block(d, x0 + src.width + 220, 420, W - (x0 + src.width + 220) - 220, 76)
    save(im, 'media/F04.png')
    pw, ph = 2160, 3840
    im, d = canvas(pw, ph)
    x0, y0 = (pw - src.width) // 2, 200
    im.paste(src, (x0, y0))
    ring(d, (x0 + PROTO[0], y0 + PROTO[1], x0 + PROTO[2], y0 + PROTO[3]), width=10, pad=14)
    d.text((x0, y0 + src.height + 30), F04_CREDIT, font=font(40), fill=MUTED)
    caption_block(d, 140, y0 + src.height + 200, pw - 280, 70)
    save(im, 'pantry/F04-916.png')


# ---------------------------------------------------------------- F07 workbook row
def workbook_row():
    wb = openpyxl.load_workbook(EV / '2026-11-05-ch2-figure-factcheck/Chapter_2_figures_review.xlsx', read_only=True, data_only=True)
    rows = list(wb['Figures'].iter_rows(values_only=True))
    head = rows[0]
    row = next(r for r in rows[1:] if r and str(r[0]).strip() == '2.4.2')
    return dict(zip(head, row)), len(rows) - 1, wb.sheetnames


def short(s, n):
    s = ' '.join(str(s).split())
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def issues_lines(cell, n):
    return [short(line, n) for line in str(cell).split('\n') if line.strip()]


def f07():
    row, nfig, sheets = workbook_row()
    assert nfig == 11, nfig
    issues = 'Issues (numbered, most urgent first)'
    label = f'Cells read from Chapter_2_figures_review.xlsx · Figures sheet · row 2.4.2'
    im, d = canvas(W, H)
    d.text((120, 70), 'One sheet · one row per figure · numbered issues', font=font(88, True), fill=INK)
    d.text((120, 190), label, font=font(46), fill=MUTED)
    cols = [('Figure', 250), ('Verdict', 380), ('Urgency', 260), (issues, 2260), ('L1', 150), ('L2', 150), ('L3', 150)]
    x, y = 120, 320
    tw = sum(w for _, w in cols)
    hh, rh = 150, 1480
    d.rectangle((x, y, x + tw, y + hh), fill=INK)
    d.rectangle((x, y + hh, x + tw, y + hh + rh), fill=CARD, outline=RULE, width=3)
    cx = x
    for name, w in cols:
        para(d, (cx + 24, y + 26), name, font(44, True), w - 48, fill=CARD, gap=1.2)
        if cx > x:
            d.line((cx, y, cx, y + hh + rh), fill=RULE, width=3)
        val = row[name]
        top = y + hh + 34
        if name == issues:
            f = font(46)
            yy = top
            for line in issues_lines(val, 400):
                hit = line.startswith(('1.', '2.', '5.'))
                yy = para(d, (cx + 24, yy), line, font(46, hit), w - 48, fill=CLAY if hit else INK, gap=1.28) + 26
                if yy > y + hh + rh - 60:
                    break
        else:
            d.text((cx + 24, top), str(val), font=font(56, True), fill=INK)
        cx += w
    save(im, 'media/F07.png')
    # portrait: header: value card
    pw, ph = 2160, 3840
    im, d = canvas(pw, ph)
    d.text((100, 120), 'One sheet', font=font(110, True), fill=INK)
    d.text((100, 260), 'one row per figure · numbered issues', font=font(68), fill=INK)
    para(d, (100, 370), label, font(44), pw - 200, fill=MUTED)
    y = 560
    d.rounded_rectangle((80, y, pw - 80, ph - 160), radius=36, fill=CARD, outline=RULE, width=3)
    y += 50
    for name in ('Figure', 'Verdict', 'Urgency'):
        d.text((140, y), name, font=font(48, True), fill=MUTED)
        d.text((700, y), str(row[name]), font=font(60, True), fill=INK)
        y += 110
    d.text((140, y), f'L1 {row["L1"]} · L2 {row["L2"]} · L3 {row["L3"]}', font=font(56, True), fill=INK)
    y += 130
    d.line((140, y, pw - 140, y), fill=RULE, width=3)
    y += 50
    d.text((140, y), issues, font=font(48, True), fill=MUTED)
    y += 100
    for line in issues_lines(val := row[issues], 330):
        hit = line.startswith(('1.', '2.', '5.'))
        y = para(d, (140, y), line, font(50, hit), pw - 280, fill=CLAY if hit else INK, gap=1.3) + 34
    assert y < ph - 160, y
    save(im, 'pantry/F07-916.png')


# ---------------------------------------------------------------- F12 HAI outro (logo + handle)
# polygons transcribed from brutalist.art/logos/humanitarians/humanitarians-logo-1.svg (viewBox 311x368)
HAI_POLYS = [[(0, 0), (74, 0), (74, 148), (178, 148), (206, 218), (74, 218), (74, 368), (0, 368)],
             [(81, 1), (153, 1), (302, 367), (228, 367)],
             [(237, 0), (311, 0), (311, 368), (237, 368)]]


def hai_mark(height):
    ss = 4
    s = height * ss / 368
    im = Image.new('L', (round(311 * s), round(368 * s)), 0)
    d = ImageDraw.Draw(im)
    for poly in HAI_POLYS:
        d.polygon([(x * s, y * s) for x, y in poly], fill=255)
    return im.resize((round(311 * s / ss), round(height)), Image.LANCZOS)


def outro(w, h, mark_h, size):
    im, d = canvas(w, h)
    m = hai_mark(mark_h)
    total = mark_h + 120 + size * 2 + 60
    y = (h - total) // 2
    im.paste(Image.new('RGB', m.size, '#171717'), ((w - m.width) // 2, y), m)
    y += mark_h + 120
    f = font(size, True)
    t = '@HumanitariansAI'
    d.text(((w - d.textlength(t, font=f)) / 2, y), t, font=f, fill=INK)
    y += round(size * 1.5)
    bw = round(d.textlength(t, font=f) * .34)
    d.rectangle(((w - bw) // 2, y, (w + bw) // 2, y + 10), fill=CLAY)
    return im


def f12():
    save(outro(W, H, 760, 120), 'media/F12.png')
    save(outro(2160, 3840, 900, 130), 'pantry/F12-916.png')


if __name__ == '__main__' and 'portrait-cards' not in __import__('sys').argv:
    f02(); f03(); f04(); f07(); f12()


# ---------------------------------------------------------------- F01 / F05 portrait cards
# FormBCard916 cannot fit these cards in portrait at full type size (GATE T + Gate V), so the
# 9:16 versions are native still cards with exactly the props text from beat_sheet.json, in
# the FormBCard look (cream ground, pill panels, EB Garamond), auto-sized to the move-safe box.
GAR = GH / 'brutalist.art/runtime/fonts/EB_Garamond/static'
C_PAGE, C_PILL, C_INK, C_SOFT = '#FAF9F5', '#EDEBE1', '#3D3929', '#73705F'


def gar(size, strong=False):
    return ImageFont.truetype(str(GAR / ('EBGaramond-Medium.ttf' if strong else 'EBGaramond-Regular.ttf')), size)


def card_layout(d, props, s, width):
    """Return (total_height, draw_ops) for type size s."""
    ops, y = [], 0
    tf = gar(round(s * 1.02), True)
    for line in wrap(d, props['title'], tf, width):
        ops.append(('text', line, tf, C_INK, y, 'center')); y += round(tf.size * 1.12)
    y += round(s * 0.45)
    pad, gap = round(s * 0.30), round(s * 0.24)
    lf, sf = gar(s, True), gar(s)
    for it in props['items']:
        top = y; y += pad
        inner = []
        for line in wrap(d, it['label'], lf, width - 2 * pad):
            inner.append(('text', line, lf, C_INK, y, 'left')); y += round(s * 1.12)
        for line in wrap(d, it.get('sub', ''), sf, width - 2 * pad):
            inner.append(('text', line, sf, C_SOFT, y, 'left')); y += round(s * 1.18)
        y += pad
        ops.append(('panel', top, y)); ops += inner
        y += gap
    return y - gap, ops, pad


def portrait_card(bid):
    sheet = json.loads((REEL / 'beat_sheet.json').read_text())
    props = next(b for b in sheet['beats'] if b['beat_id'] == bid)['shot']['remotion']['props']
    w, h = 2160, 3840
    x0, y0, x1, y1 = SAFE_BOX[(w, h)]
    bw, bh = x1 - x0, y1 - y0
    im = Image.new('RGB', (w, h), C_PAGE); d = ImageDraw.Draw(im)
    s = 173  # FormBCard916's label size at 3840 px
    while True:
        total, ops, pad = card_layout(d, props, s, bw)
        if total <= bh or s <= 96:
            break
        s -= 2
    assert total <= bh, (bid, s, total, bh)
    top = y0 + (bh - total) // 2
    for op in ops:
        if op[0] == 'panel':
            d.rounded_rectangle((x0, top + op[1], x1, top + op[2]), radius=28, fill=C_PILL)
    for op in ops:
        if op[0] == 'text':
            _, line, f, col, yy, align = op
            x = x0 + (bw - d.textlength(line, font=f)) / 2 if align == 'center' else x0 + pad
            d.text((x, top + yy), line, font=f, fill=col)
    p = REEL / f'pantry/{bid}-916.png'
    im.save(p, optimize=True)
    print(f'pantry/{bid}-916.png', im.size, 'type', s, 'px (FormBCard916 full size 173 px)')


if __name__ == '__main__' and 'portrait-cards' in __import__('sys').argv:
    portrait_card('F01'); portrait_card('F05')
