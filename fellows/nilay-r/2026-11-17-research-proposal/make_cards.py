#!/usr/bin/env python3
"""make_cards.py — draw one 1920x1080 text card per beat into media/<BID>.png.

Reads beat_sheet.json (on_screen_text per beat). Each card becomes a STILL slot
for brutalist.art's compile.py (shot.motion = "hold"), so no beat is a slate.
Special cards: B06 pipeline diagram (answer -> claims -> cited passage -> 3
verdicts), B06A worked example (claim rows -> verdicts), B07A study table.

Usage (from this folder, in the `brutalist` conda env):
    python3 make_cards.py
"""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = Path.home() / "Projects/brutalist.art/runtime/fonts"
SERIF = FONTS / "EB_Garamond/static/EBGaramond-Medium.ttf"
SERIF_REG = FONTS / "EB_Garamond/static/EBGaramond-Regular.ttf"
SERIF_ITALIC = FONTS / "EB_Garamond/static/EBGaramond-Italic.ttf"

W, H = 1920, 1080
SAFE = (96, 54, 1824, 1026)          # title-safe box used by Gate V / GATE T
INK, CREAM = (47, 42, 38), (243, 235, 221)
TEXT_W = 1500                        # max line width for wrapped text


def font(path, size):
    return ImageFont.truetype(str(path), size)


def wrap(draw, text, f, max_w):
    """Greedy word wrap: add words to a line until it would exceed max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_block(draw, lines, f, y_center, gap=1.25):
    """Draw centered lines so the block's vertical middle sits at y_center."""
    lh = f.size * gap
    y = y_center - lh * len(lines) / 2 + lh / 2
    for ln in lines:
        draw.text((W / 2, y), ln, font=f, fill=INK, anchor="mm")
        y += lh


def text_card(beat):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    text = beat["on_screen_text"]
    if beat["beat_id"] == "B00":
        title, sub = text.split("\n")
        draw_block(d, wrap(d, title, font(SERIF, 96), TEXT_W), font(SERIF, 96), 430)
        draw_block(d, [sub], font(SERIF_REG, 52), 640)
        draw_block(d, ["Narrated with an AI voice (Kokoro)"], font(SERIF_REG, 40), 940)
    elif " · " in text:
        # " · "-separated items read better stacked, one per line.
        items = text.split(" · ")
        f = font(SERIF, 80)
        lines = [ln for it in items for ln in wrap(d, it, f, TEXT_W)]
        draw_block(d, lines, f, H / 2, gap=1.45)
    else:
        f = font(SERIF, 96)
        draw_block(d, wrap(d, text, f, TEXT_W), f, H / 2)
    return img


def box(d, cx, cy, w, h, label, f):
    d.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2),
                        radius=14, outline=INK, width=4)
    d.text((cx, cy), label, font=f, fill=INK, anchor="mm")


def arrow(d, x0, y0, x1, y1):
    """Straight line plus a filled triangular head pointing at (x1, y1)."""
    import math
    d.line((x0, y0, x1, y1), fill=INK, width=4)
    ang = math.atan2(y1 - y0, x1 - x0)
    L, s = 22, 0.45
    p1 = (x1 - L * math.cos(ang - s), y1 - L * math.sin(ang - s))
    p2 = (x1 - L * math.cos(ang + s), y1 - L * math.sin(ang + s))
    d.polygon([(x1, y1), p1, p2], fill=INK)


def diagram_card(beat):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    head = font(SERIF, 72)
    draw_block(d, wrap(d, beat["on_screen_text"], head, 1700), head, 190)
    f = font(SERIF, 44)
    cy, bh = 640, 110
    # left-to-right pipeline: (center_x, width, label)
    pipe = [(270, 260, "Answer"), (650, 260, "Claims"), (1080, 340, "Cited passage")]
    for cx, bw, label in pipe:
        box(d, cx, cy, bw, bh, label, f)
    for (ax, aw, _), (bx, bw, _) in zip(pipe, pipe[1:]):
        arrow(d, ax + aw / 2 + 12, cy, bx - bw / 2 - 12, cy)
    # fan out to the three verdicts
    vx, vw = 1590, 360
    src_x = pipe[-1][0] + pipe[-1][1] / 2 + 12
    for vy, label in ((440, "Supported"), (640, "Contradicted"), (840, "Not in source")):
        box(d, vx, vy, vw, bh, label, f)
        arrow(d, src_x, cy, vx - vw / 2 - 12, vy)
    return img


def example_card(beat):
    """B06A: passage + answer, then one row per claim -> verdict box."""
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.text((130, 100), "Illustrative example", font=font(SERIF_ITALIC, 44), fill=INK, anchor="lm")
    f = font(SERIF_REG, 44)
    y = 210
    for label, quote in (("Passage:", "“The Eiffel Tower, in Paris, was completed in 1889.”"),
                         ("Answer:", "“The Eiffel Tower was completed in 1889 in Lyon and is 500 meters tall.”")):
        d.text((130, y), label, font=font(SERIF, 44), fill=INK, anchor="lm")
        for ln in wrap(d, quote, f, 1460):
            d.text((330, y), ln, font=f, fill=INK, anchor="lm")
            y += 62
        y += 24
    fb = font(SERIF, 44)
    rows = (("“completed in 1889”", "Supported"), ("“in Lyon”", "Contradicted"),
            ("“500 meters tall”", "Not in source"))
    for i, (claim, verdict) in enumerate(rows):
        cy = 520 + i * 160
        box(d, 560, cy, 640, 110, claim, fb)
        arrow(d, 892, cy, 1128, cy)
        box(d, 1400, cy, 520, 110, verdict, fb)
    return img


def table_card(beat):
    """B07A: 3x2 grid, error type x check; one 'pilot signal' cell, rest '?'."""
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    draw_block(d, ["What the study fills in"], font(SERIF, 72), 140)
    xs = (130, 690, 1250, 1790)        # column edges: row label | check A | check B
    ys = (250, 370, 500, 630, 760)     # row edges: header + 3 rows
    for x in xs[1:-1]:
        d.line((x, ys[0], x, ys[-1]), fill=INK, width=3)
    for y in ys[1:-1]:
        d.line((xs[0], y, xs[-1], y), fill=INK, width=3)
    fh, fc = font(SERIF, 46), font(SERIF_REG, 46)
    mid = lambda a, b: (a + b) / 2
    for j, head in enumerate(("Paraphrase consistency", "Source-grounded")):
        d.text((mid(xs[j + 1], xs[j + 2]), mid(ys[0], ys[1])), head, font=fh, fill=INK, anchor="mm")
    for i, row in enumerate(("Fabricated premise", "Contradicted by source", "Not in source")):
        cy = mid(ys[i + 1], ys[i + 2])
        d.text((xs[0] + 10, cy), row, font=fh, fill=INK, anchor="lm")
        for j in range(2):
            cell = "pilot signal" if (i, j) == (0, 0) else "?"
            d.text((mid(xs[j + 1], xs[j + 2]), cy), cell, font=fc, fill=INK, anchor="mm")
    draw_block(d, ["Hypotheses, not results"], font(SERIF_ITALIC, 48), 890)
    return img


def schedule_card(beat):
    """B08: one row per week ('Wk1' label column + description), italic footer."""
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    *weeks, footer = beat["on_screen_text"].split("\n")
    fl, fr = font(SERIF, 54), font(SERIF_REG, 54)
    for i, row in enumerate(weeks):
        label, text = row.split("  ", 1)          # "Wk1  Reproduce: ..."
        y = 250 + i * 135
        d.text((170, y), label, font=fl, fill=INK, anchor="lm")
        d.text((340, y), text, font=fr, fill=INK, anchor="lm")
        assert 340 + d.textlength(text, font=fr) < SAFE[2], f"row too wide: {text}"
    draw_block(d, [footer], font(SERIF_ITALIC, 50), 880)
    return img


CARDS = {"B06": diagram_card, "B06A": example_card, "B07A": table_card, "B08": schedule_card}


def main():
    sheet = json.loads((HERE / "beat_sheet.json").read_text())
    out = HERE / "media"
    out.mkdir(exist_ok=True)
    for beat in sheet["beats"]:
        img = CARDS.get(beat["beat_id"], text_card)(beat)
        img.save(out / f"{beat['beat_id']}.png")
        print("wrote", out / f"{beat['beat_id']}.png")


if __name__ == "__main__":
    main()
