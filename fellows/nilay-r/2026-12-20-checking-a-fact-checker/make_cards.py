#!/usr/bin/env python3
"""make_cards.py — draw one card per beat, natively at 4K, in both aspect ratios.

Reads beat_sheet.json (on_screen_text = each card's headline). Every card is a
STILL slot for brutalist.art's compile.py (shot.motion = "hold").

    python3 make_cards.py              # 16:9, 3840x2160 -> media/<BID>.png
    python3 make_cards.py --portrait   # 9:16, 2160x3840 -> pantry/<BID>-916.png

Layout numbers are in 1920x1080 (landscape) or 1080x1920 (portrait) units, drawn S = 2 times larger.
Cards: B01 2x2 grid, B02 threshold scale, B03 false-alarm bars (results/tables.md),
B04 AUROC diagram, B05 AUROC bars (results/auroc.json), B06 three questions.
"""
import json
import math
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONTS = Path.home() / "Projects/brutalist.art/runtime/fonts"
SERIF = FONTS / "EB_Garamond/static/EBGaramond-Medium.ttf"
SERIF_REG = FONTS / "EB_Garamond/static/EBGaramond-Regular.ttf"
SERIF_ITALIC = FONTS / "EB_Garamond/static/EBGaramond-Italic.ttf"

S = 2
INK, CREAM, WHITE = (47, 42, 38), (243, 235, 221), (255, 255, 255)
BLUE, ORANGE = (0x25, 0x7d, 0xe0), (0xf4, 0x72, 0x30)       # same pair as last week's chart
GREY = (205, 196, 182)                                        # neutral "text line" bars
TINT = {"blue": (204, 224, 248), "orange": (252, 215, 196), "grey": (222, 214, 200), None: None}


def font(path, size):
    return ImageFont.truetype(str(path), size * S)


class Card:
    """A cream canvas plus drawing helpers that take layout units."""

    def __init__(self, portrait):
        self.P = portrait
        self.W, self.H = (1080, 1920) if portrait else (1920, 1080)
        self.img = Image.new("RGB", (self.W * S, self.H * S), CREAM)
        self.d = ImageDraw.Draw(self.img)
        self.tw = 900 if portrait else 1500          # default max text width

    def _p(self, xy):
        return tuple(v * S for v in xy)

    def text(self, xy, s, f, fill=INK, anchor="mm"):
        self.d.text(self._p(xy), s, font=f, fill=fill, anchor=anchor)

    def tl(self, s, f):
        return self.d.textlength(s, font=f) / S

    def wrap(self, s, f, w):
        """Greedy word wrap: add words until the line would be wider than w."""
        lines, cur = [], ""
        for word in s.split():
            trial = (cur + " " + word).strip()
            if self.tl(trial, f) <= w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        return lines + ([cur] if cur else [])

    def bwrap(self, s, f, w):
        """Balanced wrap: same line count as wrap(), lines as even as possible."""
        n = len(self.wrap(s, f, w))
        while w > 200 and len(self.wrap(s, f, w - 10)) == n:
            w -= 10
        return self.wrap(s, f, w)

    def block(self, lines, f, y, cx=None, gap=1.25, fill=INK):
        """Centered lines whose vertical middle sits at y."""
        cx = self.W / 2 if cx is None else cx
        lh = f.size / S * gap
        top = y - lh * len(lines) / 2 + lh / 2
        for i, ln in enumerate(lines):
            self.text((cx, top + i * lh), ln, f, fill=fill)

    def head(self, s, y, size=None):
        f = font(SERIF, size or (68 if self.P else 72))
        self.block(self.bwrap(s, f, self.tw), f, y)

    def rect(self, x0, y0, x1, y1, fill=None, outline=None, width=4, radius=14):
        self.d.rounded_rectangle(self._p((x0, y0, x1, y1)), radius=radius * S, fill=fill,
                                 outline=outline, width=round(width * S))

    def box(self, cx, cy, w, h, lines=(), f=None, fill=None, gap=1.2):
        self.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, fill=fill, outline=INK)
        if lines:
            self.block(list(lines), f, cy, cx=cx, gap=gap)

    def arrow(self, x0, y0, x1, y1):
        """Straight line plus a filled triangular head pointing at (x1, y1)."""
        self.d.line(self._p((x0, y0, x1, y1)), fill=INK, width=4 * S)
        ang = math.atan2(y1 - y0, x1 - x0)
        L, s = 22, 0.45
        p1 = (x1 - L * math.cos(ang - s), y1 - L * math.sin(ang - s))
        p2 = (x1 - L * math.cos(ang + s), y1 - L * math.sin(ang + s))
        self.d.polygon([self._p(p) for p in ((x1, y1), p1, p2)], fill=INK)

    def rich(self, x, y, segments, f, w, lh=None):
        """Left-aligned wrapped text where some phrases sit on a coloured tint.
        segments = [(text, tint_name_or_None), ...]. Returns the y after the last line."""
        lh = lh or f.size / S * 1.38
        words = [(wd, tint) for txt, tint in segments for wd in txt.split()]
        lines, cur = [], []
        for wd, tint in words:
            trial = " ".join(t for t, _ in cur + [(wd, tint)])
            if cur and self.tl(trial, f) > w:
                lines.append(cur)
                cur = []
            cur.append((wd, tint))
        lines.append(cur)
        space = self.tl(" ", f)
        for ln in lines:
            cx = x
            for i, (wd, tint) in enumerate(ln):
                ww = self.tl(wd, f)
                if TINT[tint]:
                    nxt = ln[i + 1][1] if i + 1 < len(ln) else None
                    ext = space if nxt == tint else 0     # join tints across spaces
                    self.rect(cx - 4, y - lh * 0.40, cx + ww + ext + 4, y + lh * 0.40,
                              fill=TINT[tint], radius=6)
                self.text((cx, y), wd, f, anchor="lm")
                cx += ww + space
            y += lh
        return y


def text_bars(c, x0, y0, w, n, hl=None):
    """n grey 'lines of text' inside a box; line hl is orange (the hallucination)."""
    widths = (1.0, 0.86, 0.94, 0.62, 0.9)
    for i in range(n):
        y = y0 + i * 44
        c.rect(x0, y, x0 + w * widths[i % 5], y + 18, fill=ORANGE if i == hl else GREY, radius=6)


# ── cards ──

def title_card(c, beat):
    title, sub = beat["on_screen_text"].split("\n")
    if c.P:
        tf = font(SERIF, 84)
        c.block(c.bwrap(title, tf, c.tw), tf, 760)
        c.block(sub.split(" · "), font(SERIF_REG, 52), 1120, gap=1.4)
        c.block(["Narrated with an AI voice (Kokoro)", "Script drafted with Claude Code"], font(SERIF_REG, 44), 1700, gap=1.4)
    else:
        tf = font(SERIF, 96)
        c.block(c.bwrap(title, tf, c.tw), tf, 430)
        c.block([sub], font(SERIF_REG, 52), 640)
        c.block(["Narrated with an AI voice (Kokoro) · script drafted with Claude Code"], font(SERIF_REG, 40), 940)



def wrong_card(c, beat):
    """B01: 2x2 grid, truth (rows) x checker verdict (columns)."""
    hf, cf = font(SERIF, 48), font(SERIF, 50)
    cells = {(0, 0): ("Hit", None), (0, 1): ("Miss", "orange"),
             (1, 0): ("False alarm", "orange"), (1, 1): ("Correct pass", None)}
    rows, cols = ("Really unsupported", "Really supported"), ("Flagged", "Not flagged")
    if c.P:
        c.head(beat["on_screen_text"], 220)
        c.block(["What the checker says"], font(SERIF_ITALIC, 44), 420)
        x0, y0, cw, ch = 300, 620, 340, 420
        for j, col in enumerate(cols):
            c.text((x0 + cw * j + cw / 2, y0 - 60), col, hf)
        for i, row in enumerate(rows):
            c.block(c.wrap(row, font(SERIF, 44), 200), font(SERIF, 44), y0 + ch * i + ch / 2, cx=170)
    else:
        c.head(beat["on_screen_text"], 120)
        c.block(["What the checker says"], font(SERIF_ITALIC, 44), 230, cx=1160)
        x0, y0, cw, ch = 620, 360, 540, 300
        for j, col in enumerate(cols):
            c.text((x0 + cw * j + cw / 2, y0 - 50), col, hf)
        for i, row in enumerate(rows):
            c.text((x0 - 30, y0 + ch * i + ch / 2), row, hf, anchor="rm")
    for (i, j), (label, tint) in cells.items():
        c.box(x0 + cw * j + cw / 2, y0 + ch * i + ch / 2, cw - 16, ch - 16, [label], cf, fill=TINT[tint])


DOTS = ((0.08, ORANGE), (0.21, ORANGE), (0.33, ORANGE), (0.44, ORANGE),
        (0.58, BLUE), (0.67, BLUE), (0.79, BLUE), (0.9, BLUE), (0.96, BLUE))


def threshold_card(c, beat):
    """B02: a 0-to-1 support scale, a line at 0.5, sentences as dots on both sides."""
    lf, nf, bf = font(SERIF_REG, 46), font(SERIF_ITALIC, 42), font(SERIF, 48)
    if c.P:
        c.head(beat["on_screen_text"], 230)
        x0, x1, y = 120, 960, 900
    else:
        c.head(beat["on_screen_text"], 140)
        x0, x1, y = 260, 1660, 560
    c.d.line(c._p((x0, y, x1, y)), fill=INK, width=4 * S)
    for v, lab in ((0, "0"), (0.5, "0.5"), (1, "1")):
        x = x0 + (x1 - x0) * v
        c.d.line(c._p((x, y - 16, x, y + 16)), fill=INK, width=4 * S)
        c.text((x, y + 60), lab, lf)
    xl = x0 + (x1 - x0) * 0.5
    c.d.line(c._p((xl, y - 230, xl, y + 16)), fill=ORANGE, width=6 * S)
    for v, col in DOTS:
        x = x0 + (x1 - x0) * v
        r = 22
        c.d.ellipse(c._p((x - r, y - 100 - r, x + r, y - 100 + r)), fill=col)
    c.text((x0 + (x1 - x0) * 0.25, y - 190), "Flagged", bf)
    c.text((x0 + (x1 - x0) * 0.75, y - 190), "Passed", bf)
    c.text(((x0 + x1) / 2, y + 150), "Support score", lf)
    note = "Each dot is a sentence. This project used 0.5 for every checker."
    if c.P:
        c.block(c.bwrap(note, nf, 900), nf, 1300, gap=1.35)
    else:
        c.block([note], nf, 900)


CLEAN = (("News summaries", 10.7), ("Question answering", 32.7), ("Business records", 60.0))
CLEAN_NOTE = ("MiniCheck: % of clean sentences flagged (support below 0.5). "
              "RAGTruth train, 150 clean sentences per task.")


def falsealarm_card(c, beat):
    """B03: MiniCheck's false-alarm rate on clean sentences by task."""
    vf, gf, nf = font(SERIF, 48), font(SERIF_REG, 44), font(SERIF_ITALIC, 40)
    if c.P:
        c.head(beat["on_screen_text"], 230)
        x0, full = 90, 720
        for i, (name, v) in enumerate(CLEAN):
            top = 520 + i * 300
            c.text((x0, top), name, font(SERIF, 48), anchor="lm")
            c.rect(x0, top + 60, x0 + full * v / 100, top + 150, fill=ORANGE, radius=4)
            c.text((x0 + full * v / 100 + 18, top + 105), f"{v:.1f}%", vf, anchor="lm")
        c.block(c.bwrap(CLEAN_NOTE, nf, 900), nf, 1550, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 130)
        x0, x1, y0, y1 = 330, 1700, 260, 790
        for t in (0, 25, 50, 75, 100):
            y = y1 - (y1 - y0) * t / 100
            c.d.line(c._p((x0, y, x1, y)), fill=GREY, width=2 * S)
            c.text((x0 - 20, y), f"{t}%", gf, anchor="rm")
        gw = (x1 - x0) / len(CLEAN)
        for i, (name, v) in enumerate(CLEAN):
            gx = x0 + gw * i + gw / 2
            top = y1 - (y1 - y0) * v / 100
            c.rect(gx - 110, top, gx + 110, y1, fill=ORANGE, radius=4)
            c.text((gx, top - 32), f"{v:.1f}%", vf)
            c.text((gx, y1 + 45), name, gf)
        c.block(c.bwrap(CLEAN_NOTE, nf, 1500), nf, 945, gap=1.35)


def auroc_card(c, beat):
    """B04: pick one sentence from each group; how often does the checker rank them right?"""
    bf, lf, nf = font(SERIF, 46), font(SERIF_REG, 44), font(SERIF_ITALIC, 42)
    if c.P:
        c.head(beat["on_screen_text"], 230)
        c.box(300, 520, 400, 200, ["Group A:", "should be flagged"], bf, fill=TINT["orange"])
        c.box(780, 520, 400, 200, ["Group B:", "should pass"], bf, fill=TINT["blue"])
        c.arrow(300, 625, 480, 760)
        c.arrow(780, 625, 600, 760)
        c.box(540, 880, 860, 210, c.bwrap("Pick one of each at random. Does A get the lower score?", bf, 760), bf)
        c.arrow(540, 990, 540, 1080)
        c.block(c.bwrap("AUROC = how often the answer is yes", bf, 900), bf, 1150)
        sx0, sx1, sy = 150, 930, 1400
    else:
        c.head(beat["on_screen_text"], 130)
        c.box(330, 330, 420, 170, ["Group A:", "should be flagged"], bf, fill=TINT["orange"])
        c.box(330, 560, 420, 170, ["Group B:", "should pass"], bf, fill=TINT["blue"])
        c.arrow(545, 330, 700, 430)
        c.arrow(545, 560, 700, 470)
        c.box(1180, 450, 900, 180, c.bwrap("Pick one of each at random. Does A get the lower score?", bf, 820), bf)
        c.block(["AUROC = how often the answer is yes"], bf, 640, cx=1180)
        sx0, sx1, sy = 760, 1600, 800
    c.d.line(c._p((sx0, sy, sx1, sy)), fill=INK, width=4 * S)
    for x, top, bot in ((sx0, "0.5", "coin flip"), (sx1, "1.0", "always")):
        c.d.line(c._p((x, sy - 16, x, sy + 16)), fill=INK, width=4 * S)
        c.text((x, sy - 50), top, bf)
        c.text((x, sy + 55), bot, lf)


AUROC = (("QA", 0.62), ("Summary", 0.63), ("Data2txt", 0.57))
AUROC_NOTE = ("MiniCheck AUROC, true unsupported vs other unsupported sentences, RAGTruth train. "
              "AI-run analysis, not yet verified by me.")


def mycase_card(c, beat):
    """B05: MiniCheck AUROC by task on a 0.5-1.0 axis."""
    vf, gf, nf = font(SERIF, 48), font(SERIF_REG, 44), font(SERIF_ITALIC, 40)
    if c.P:
        c.head(beat["on_screen_text"], 230)
        x0, x1 = 120, 960
        for i, (name, v) in enumerate(AUROC):
            top = 520 + i * 280
            c.text((x0, top), name, font(SERIF, 48), anchor="lm")
            w = (x1 - x0) * (v - 0.5) / 0.5
            c.rect(x0, top + 60, x0 + max(w, 6), top + 150, fill=BLUE, radius=4)
            c.text((x0 + w + 18, top + 105), f"{v:.2f}", vf, anchor="lm")
        c.text((x0, 1380), "0.5 = coin flip", gf, anchor="lm")
        c.text((x1, 1380), "1.0", gf, anchor="rm")
        c.block(c.bwrap(AUROC_NOTE, nf, 900), nf, 1560, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 130)
        x0, x1, y0, y1 = 330, 1700, 260, 790
        for t in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
            y = y1 - (y1 - y0) * (t - 0.5) / 0.5
            c.d.line(c._p((x0, y, x1, y)), fill=GREY, width=2 * S)
            c.text((x0 - 20, y), f"{t:.1f}", gf, anchor="rm")
        c.text((x0 - 20, y1 + 45), "coin flip", font(SERIF_ITALIC, 38), anchor="rm")
        gw = (x1 - x0) / len(AUROC)
        for i, (name, v) in enumerate(AUROC):
            gx = x0 + gw * i + gw / 2
            top = y1 - (y1 - y0) * (v - 0.5) / 0.5
            c.rect(gx - 110, top, gx + 110, y1, fill=BLUE, radius=4)
            c.text((gx, top - 32), f"{v:.2f}", vf)
            c.text((gx, y1 + 45), name, gf)
        c.block(c.bwrap(AUROC_NOTE, nf, 1500), nf, 945, gap=1.35)


def takeaway_card(c, beat):
    """B06: three questions, one per checked box."""
    lf = font(SERIF_REG, 50)
    qs = ("How often does it miss?", "How many false alarms, on data like mine?",
          "How well does it rank, whatever the line?")
    if c.P:
        c.head(beat["on_screen_text"], 260)
        for i, q in enumerate(qs):
            y = 560 + i * 330
            c.text((120, y), f"{i + 1}.", font(SERIF, 64), anchor="lm")
            for k, ln in enumerate(c.wrap(q, lf, 780)):
                c.text((200, y + k * 66 - 33 * (len(c.wrap(q, lf, 780)) - 1)), ln, lf, anchor="lm")
    else:
        c.head(beat["on_screen_text"], 160)
        for i, q in enumerate(qs):
            y = 380 + i * 170
            c.text((300, y), f"{i + 1}.", font(SERIF, 64), anchor="lm")
            c.text((390, y), q, lf, anchor="lm")


CARDS = {"B00": title_card, "B01": wrong_card, "B02": threshold_card, "B03": falsealarm_card,
         "B04": auroc_card, "B05": mycase_card, "B06": takeaway_card}


def main():
    portrait = "--portrait" in sys.argv
    sheet = json.loads((HERE / "beat_sheet.json").read_text())
    out = HERE / ("pantry" if portrait else "media")
    out.mkdir(exist_ok=True)
    for beat in sheet["beats"]:
        bid = beat["beat_id"]
        c = Card(portrait)
        CARDS[bid](c, beat)
        name = f"{bid}-916.png" if portrait else f"{bid}.png"
        c.img.save(out / name)
        print("wrote", out / name)


if __name__ == "__main__":
    main()
