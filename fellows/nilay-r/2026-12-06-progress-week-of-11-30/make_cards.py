#!/usr/bin/env python3
"""make_cards.py — draw one 3840x2160 (native 4K) card per beat into media/<BID>.png.

Reads beat_sheet.json (on_screen_text per beat). Each card becomes a STILL slot
for brutalist.art's compile.py (shot.motion = "hold"), so no beat is a slate.
Text cards, plus B02 (segmented bar chart) and B03 (two papers side by side).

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


def draw_block(draw, lines, f, y_center, gap=1.25):
    """Draw centered lines so the block's vertical middle sits at y_center."""
    lh = f.size / S * gap                # line height back in layout units
    y = y_center - lh * len(lines) / 2 + lh / 2
    for ln in lines:
        draw.text((W / 2, y), ln, font=f, fill=INK, anchor="mm")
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


BLUE, ORANGE, WHITE = (0x25, 0x7d, 0xe0), (0xf4, 0x72, 0x30), (255, 255, 255)


def chart_card(beat):
    """B02: one tall segmented bar, 1,861 marked true vs 666 other, of 2,527.
    Colors validated with the dataviz palette script on the cream surface."""
    img = Image.new("RGB", (W * S, H * S), CREAM)
    d = Scaled(img)
    head = font(SERIF, 66)
    draw_block(d, wrap(d, "74% of subtle unsupported labels are marked true, but not in the source", head, 1600), head, 200)
    true_n, other_n = 1861, 666
    x0, x1, y0, y1, gap = 160, 1760, 470, 590, 2
    split = x0 + (x1 - x0) * true_n / (true_n + other_n)
    d.rounded_rectangle((x0, y0, split - gap / 2, y1), radius=4, fill=BLUE)
    d.rounded_rectangle((split + gap / 2, y0, x1, y1), radius=4, fill=ORANGE)
    share = font(SERIF, 60)
    d.text((x0 + 30, (y0 + y1) / 2), "74%", font=share, fill=WHITE, anchor="lm")
    d.text((split + 30, (y0 + y1) / 2), "26%", font=share, fill=INK, anchor="lm")
    leg = font(SERIF_REG, 46)
    for i, (col, label) in enumerate(((BLUE, "Marked true, not in source: 1,861"), (ORANGE, "Other: 666"))):
        y = 700 + i * 80
        d.rounded_rectangle((160, y - 18, 196, y + 18), radius=4, fill=col)
        d.text((226, y), label, font=leg, fill=INK, anchor="lm")
    d.text((1760, 940), "2,527 subtle unsupported spans, all splits", font=font(SERIF_ITALIC, 40), fill=INK, anchor="rm")
    return img


def papers_card(beat):
    """B03: two related papers side by side, then the dropped plan. Wording kept
    as vague as the narration (VeriGray details not yet checked)."""
    img = Image.new("RGB", (W * S, H * S), CREAM)
    d = Scaled(img)
    draw_block(d, ["Two closely related papers"], font(SERIF, 66), 150)
    fh, fb = font(SERIF, 52), font(SERIF_REG, 44)
    for cx, name, body in ((560, "Cao et al. 2022", "Some hallucinations in summaries are factual"),
                           (1360, "VeriGray 2025", "Similar question, also on summaries")):
        d.rounded_rectangle((cx - 360, 260, cx + 360, 600), radius=14, outline=INK, width=4)
        d.text((cx, 340), name, font=fh, fill=INK, anchor="mm")
        lines = wrap(d, body, fb, 620)
        for j, ln in enumerate(lines):
            d.text((cx, 440 + j * 60), ln, font=fb, fill=INK, anchor="mm")
    draw_block(d, ["Paraphrase plan: dropped"], font(SERIF, 62), 760)
    draw_block(d, ["RAGTruth doesn't have the cases it needs"], font(SERIF_ITALIC, 46), 860)
    return img


CARDS = {"B02": chart_card, "B03": papers_card}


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
