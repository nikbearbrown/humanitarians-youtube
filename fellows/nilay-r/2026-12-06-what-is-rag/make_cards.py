#!/usr/bin/env python3
"""make_cards.py — draw one 3840x2160 (native 4K) card per beat into media/<BID>.png.

Reads beat_sheet.json (on_screen_text per beat). Each card becomes a STILL slot
for brutalist.art's compile.py (shot.motion = "hold"), so no beat is a slate.
Special cards: B01 and B02 RAG pipeline diagram (B01 with the Lewis et al. credit), B04 illustrative claim-check example.

Usage (from this folder, in the `brutalist` conda env):
    python3 make_cards.py              # 16:9 cards -> media/<BID>.png
    python3 make_cards.py --portrait   # native 9:16 cards (2160x3840) -> pantry/<BID>-916.png,
                                       # which `./art vertical` uses instead of cropping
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
S = 2                                # draw natively at 3840x2160; layout numbers are 1920x1080 units


class Scaled:
    """ImageDraw wrapper: takes layout coordinates (1920x1080 units) and draws
    them S times larger, so every card is drawn natively at 4K, not upscaled."""

    def __init__(self, img):
        self.d = ImageDraw.Draw(img)

    def _p(self, xy):
        return tuple(v * S for v in xy)

    def text(self, xy, text, **kw):
        self.d.text(self._p(xy), text, **kw)

    def line(self, xy, width=1, **kw):
        self.d.line(self._p(xy), width=round(width * S), **kw)

    def polygon(self, xy, **kw):
        self.d.polygon([self._p(p) for p in xy], **kw)

    def rounded_rectangle(self, xy, radius=0, width=1, **kw):
        self.d.rounded_rectangle(self._p(xy), radius=radius * S, width=round(width * S), **kw)

    def textlength(self, text, font):
        return self.d.textlength(text, font=font) / S




def font(path, size):
    return ImageFont.truetype(str(path), size * S)   # font pixels scale with S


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


def draw_block(draw, lines, f, y_center, gap=1.25, cx=W / 2):
    """Draw centered lines so the block's vertical middle sits at y_center."""
    lh = f.size / S * gap                # line height back in layout units
    y = y_center - lh * len(lines) / 2 + lh / 2
    for ln in lines:
        draw.text((cx, y), ln, font=f, fill=INK, anchor="mm")
        y += lh


def text_card(beat):
    img = Image.new("RGB", (W * S, H * S), CREAM)
    d = Scaled(img)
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
    """B02: Question -> Retriever -> Passages -> Model -> Answer, left to right."""
    img = Image.new("RGB", (W * S, H * S), CREAM)
    d = Scaled(img)
    head = font(SERIF, 72)
    draw_block(d, wrap(d, beat["on_screen_text"], head, 1700), head, 220)
    if beat["beat_id"] == "B01":
        draw_block(d, ["Lewis et al., NeurIPS 2020"], font(SERIF_ITALIC, 44), 320)
    f = font(SERIF, 44)
    cy, bh = 600, 110
    pipe = [(250, 260, "Question"), (590, 260, "Retriever"), (930, 260, "Passages"),
            (1270, 260, "Model"), (1640, 300, "Answer")]
    for cx, bw, label in pipe:
        box(d, cx, cy, bw, bh, label, f)
    for (ax, aw, _), (bx, bw, _) in zip(pipe, pipe[1:]):
        arrow(d, ax + aw / 2 + 10, cy, bx - bw / 2 - 10, cy)
    draw_block(d, ["The model reads the question and the retrieved passages"],
               font(SERIF_ITALIC, 46), 820)
    return img


def example_card(beat):
    """B04: passage + answer, then one row per claim -> verdict box."""
    img = Image.new("RGB", (W * S, H * S), CREAM)
    d = Scaled(img)
    d.text((130, 100), "Illustrative example", font=font(SERIF_ITALIC, 44), fill=INK, anchor="lm")
    f = font(SERIF_REG, 44)
    y = 210
    for label, quote in (("Passage:", "“The museum opens at 10 a.m., Tuesday to Sunday.”"),
                         ("Answer:", "“The museum opens at 9 a.m., Tuesday to Sunday, and entry is free.”")):
        d.text((130, y), label, font=font(SERIF, 44), fill=INK, anchor="lm")
        for ln in wrap(d, quote, f, 1460):
            d.text((330, y), ln, font=f, fill=INK, anchor="lm")
            y += 62
        y += 24
    fb = font(SERIF, 44)
    rows = (("“Tuesday to Sunday”", "Supported"), ("“opens at 9 a.m.”", "Contradicted"),
            ("“entry is free”", "Not in source"))
    for i, (claim, verdict) in enumerate(rows):
        cy = 520 + i * 160
        box(d, 560, cy, 640, 110, claim, fb)
        arrow(d, 892, cy, 1128, cy)
        box(d, 1400, cy, 520, 110, verdict, fb)
    return img


CARDS = {"B01": diagram_card, "B02": diagram_card, "B04": example_card}


# ── 9:16 portrait layouts: same content, laid out for a 1080x1920 frame ──
PW, PH = 1080, 1920                  # portrait layout units (drawn at S x = 2160x3840)
PTEXT_W = 900                        # max line width in portrait


def bwrap(draw, text, f, max_w):
    """Balanced wrap: same number of lines as wrap(), but as even as possible,
    so a title never ends with one stray word on its own line."""
    n = len(wrap(draw, text, f, max_w))
    w = max_w
    while w > 200 and len(wrap(draw, text, f, w - 10)) == n:
        w -= 10
    return wrap(draw, text, f, w)


def portrait_canvas():
    img = Image.new("RGB", (PW * S, PH * S), CREAM)
    return img, Scaled(img)


def text_card_916(beat):
    img, d = portrait_canvas()
    text = beat["on_screen_text"]
    if beat["beat_id"] == "B00":
        title, sub = text.split("\n")
        tf = font(SERIF, 84)
        draw_block(d, bwrap(d, title, tf, PTEXT_W), tf, 760, cx=PW / 2)
        draw_block(d, sub.split(" · "), font(SERIF_REG, 52), 1120, gap=1.4, cx=PW / 2)
        draw_block(d, ["Narrated with an AI voice (Kokoro)"], font(SERIF_REG, 44), 1720, cx=PW / 2)
    elif " · " in text:
        f = font(SERIF, 72)
        lines = []
        for it in text.split(" · "):
            lines += bwrap(d, it, f, PTEXT_W) + [""]      # blank line between items
        draw_block(d, lines[:-1], f, PH / 2, gap=1.3, cx=PW / 2)
    else:
        f = font(SERIF, 88)
        draw_block(d, bwrap(d, text, f, PTEXT_W), f, PH / 2, cx=PW / 2)
    return img


def diagram_card_916(beat):
    """The RAG pipeline, top to bottom instead of left to right."""
    img, d = portrait_canvas()
    head = font(SERIF, 68)
    draw_block(d, bwrap(d, beat["on_screen_text"], head, PTEXT_W), head, 300, cx=PW / 2)
    if beat["beat_id"] == "B01":
        draw_block(d, ["Lewis et al., NeurIPS 2020"], font(SERIF_ITALIC, 48), 480, cx=PW / 2)
    f = font(SERIF, 52)
    bw, bh = 480, 120
    ys = [680 + i * 210 for i in range(5)]
    for cy, label in zip(ys, ("Question", "Retriever", "Passages", "Model", "Answer")):
        box(d, PW / 2, cy, bw, bh, label, f)
    for a, b in zip(ys, ys[1:]):
        arrow(d, PW / 2, a + bh / 2 + 8, PW / 2, b - bh / 2 - 8)
    cap = font(SERIF_ITALIC, 48)
    draw_block(d, bwrap(d, "The model reads the question and the retrieved passages", cap, PTEXT_W),
               cap, 1700, cx=PW / 2)
    return img


def example_card_916(beat):
    """Passage and answer on top, then claim -> verdict rows stacked."""
    img, d = portrait_canvas()
    d.text((PW / 2, 150), "Illustrative example", font=font(SERIF_ITALIC, 52), fill=INK, anchor="mm")
    f, fl = font(SERIF_REG, 48), font(SERIF, 48)
    y = 270
    for label, quote in (("Passage:", "“The museum opens at 10 a.m., Tuesday to Sunday.”"),
                         ("Answer:", "“The museum opens at 9 a.m., Tuesday to Sunday, and entry is free.”")):
        d.text((90, y), label, font=fl, fill=INK, anchor="lm")
        y += 70
        for ln in wrap(d, quote, f, PTEXT_W):
            d.text((90, y), ln, font=f, fill=INK, anchor="lm")
            y += 66
        y += 40
    fb = font(SERIF, 48)
    rows = (("“Tuesday to Sunday”", "Supported"), ("“opens at 9 a.m.”", "Contradicted"),
            ("“entry is free”", "Not in source"))
    top = 860
    for i, (claim, verdict) in enumerate(rows):
        cy = top + i * 340
        box(d, PW / 2, cy, 760, 100, claim, fb)
        arrow(d, PW / 2, cy + 56, PW / 2, cy + 124)
        box(d, PW / 2, cy + 180, 560, 100, verdict, fb)
    return img


CARDS_916 = {"B01": diagram_card_916, "B02": diagram_card_916, "B04": example_card_916}


def main():
    import sys
    portrait = "--portrait" in sys.argv
    sheet = json.loads((HERE / "beat_sheet.json").read_text())
    out = HERE / ("pantry" if portrait else "media")
    out.mkdir(exist_ok=True)
    for beat in sheet["beats"]:
        bid = beat["beat_id"]
        if portrait:
            img, name = CARDS_916.get(bid, text_card_916)(beat), f"{bid}-916.png"
        else:
            img, name = CARDS.get(bid, text_card)(beat), f"{bid}.png"
        img.save(out / name)
        print("wrote", out / name)


if __name__ == "__main__":
    main()
