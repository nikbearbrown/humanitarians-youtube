#!/usr/bin/env python3
"""make_cards.py — draw one card per beat, natively at 4K, in both aspect ratios.

Reads beat_sheet.json (on_screen_text = each card's headline). Every card is a
STILL slot for brutalist.art's compile.py (shot.motion = "hold").

    python3 make_cards.py              # 16:9, 3840x2160 -> media/<BID>.png
    python3 make_cards.py --portrait   # 9:16, 2160x3840 -> pantry/<BID>-916.png
                                       # (`./art vertical` uses these instead of cropping)

Layout numbers are in 1920x1080 (landscape) or 1080x1920 (portrait) units and
are drawn S = 2 times larger, so nothing is upscaled.
Cards: B01 definition diagram, B02 two-kinds diagram, B03 illustrative example,
B04 grouped bar chart (Maynez et al. 2020, Table 2), B05 the paper's "2016" case,
B06 RAGTruth response 16556 + the 74% bar, B07 strict/lenient fork, B08 2x2 grid.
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


# ── cards ────────────────────────────────────────────────────────────────

def title_card(c, beat):
    title, sub = beat["on_screen_text"].split("\n")
    if c.P:
        tf = font(SERIF, 84)
        c.block(c.bwrap(title, tf, c.tw), tf, 760)
        c.block(sub.split(" · "), font(SERIF_REG, 52), 1120, gap=1.4)
        c.block(["Narrated with an AI voice (Kokoro)"], font(SERIF_REG, 44), 1720)
    else:
        tf = font(SERIF, 96)
        c.block(c.bwrap(title, tf, c.tw), tf, 430)
        c.block([sub], font(SERIF_REG, 52), 640)
        c.block(["Narrated with an AI voice (Kokoro)"], font(SERIF_REG, 40), 940)


def definition_card(c, beat):
    """B01: source document -> model -> output with one orange (unsupported) line."""
    lab, note, cred = font(SERIF, 48), font(SERIF_REG, 46), font(SERIF_ITALIC, 44)
    if c.P:
        c.head(beat["on_screen_text"], 250)
        c.block(["Maynez et al., ACL 2020"], cred, 400)
        c.box(540, 690, 640, 300)
        c.text((540, 590), "Source document", lab)
        text_bars(c, 270, 650, 540, 4)
        c.arrow(540, 850, 540, 930)
        c.box(540, 1000, 400, 120, ["AI model"], lab)
        c.arrow(540, 1070, 540, 1150)
        c.box(540, 1360, 640, 360)
        c.text((540, 1240), "Output", lab)
        text_bars(c, 270, 1300, 540, 5, hl=2)
        c.rect(150, 1645, 190, 1685, fill=ORANGE, radius=4)
        lines = c.wrap("Not supported by the source = hallucination", note, 800)
        for i, ln in enumerate(lines):
            c.text((215, 1665 + i * 62), ln, note, anchor="lm")
    else:
        c.head(beat["on_screen_text"], 150)
        c.block(["Maynez et al., ACL 2020"], cred, 245)
        c.box(330, 580, 440, 320)
        c.text((330, 470), "Source document", lab)
        text_bars(c, 150, 530, 360, 4)
        c.arrow(560, 580, 680, 580)
        c.box(810, 580, 240, 120, ["AI model"], lab)
        c.arrow(940, 580, 1060, 580)
        c.box(1430, 580, 700, 380)
        c.text((1430, 440), "Output", lab)
        text_bars(c, 1120, 500, 620, 5, hl=2)
        c.rect(640, 880, 680, 920, fill=ORANGE, radius=4)
        c.text((705, 900), "Not supported by the source = hallucination", note, anchor="lm")


def kinds_card(c, beat):
    """B02: two panels, intrinsic and extrinsic, each with a source -> output pair."""
    tf, sf, lf, qf = font(SERIF, 64), font(SERIF_ITALIC, 46), font(SERIF_ITALIC, 42), font(SERIF_REG, 46)
    src = [("“The talk is on Monday; the workshop is on", None), ("Tuesday.”", "grey")]
    panels = (("Intrinsic", "Misuses what’s in the source", BLUE,
               [("“The talk is on", None), ("Tuesday.”", "blue")]),
              ("Extrinsic", "Adds what the source never says", ORANGE,
               [("“The talk is on Monday,", None), ("and it’s free.”", "orange")]))
    if c.P:
        c.head(beat["on_screen_text"], 190)
        tops = (320, 1080)
        for top, (name, sub, col, out) in zip(tops, panels):
            c.rect(90, top, 990, top + 700, outline=INK)
            c.text((540, top + 80), name, tf)
            c.rect(440, top + 125, 640, top + 135, fill=col, radius=4)
            c.text((540, top + 195), sub, sf)
            c.text((150, top + 290), "Source", lf, anchor="lm")
            y = c.rich(150, top + 360, src, qf, 780)
            c.arrow(540, y - 20, 540, y + 50)
            c.text((150, y + 100), "Output", lf, anchor="lm")
            c.rich(150, y + 170, out, qf, 780)
    else:
        c.head(beat["on_screen_text"], 140)
        for cx, (name, sub, col, out) in zip((515, 1405), panels):
            x0 = cx - 400
            c.rect(x0, 240, cx + 400, 960, outline=INK)
            c.text((cx, 320), name, tf)
            c.rect(cx - 100, 365, cx + 100, 375, fill=col, radius=4)
            c.text((cx, 430), sub, sf)
            c.text((x0 + 50, 530), "Source", lf, anchor="lm")
            y = c.rich(x0 + 50, 600, src, qf, 700)
            c.arrow(cx, y - 20, cx, y + 40)
            c.text((x0 + 50, y + 90), "Output", lf, anchor="lm")
            c.rich(x0 + 50, y + 160, out, qf, 700)


def example_card(c, beat):
    """B03: passage and answer with tinted phrases, then phrase -> verdict rows."""
    f, fl, fb = font(SERIF_REG, 46), font(SERIF, 46), font(SERIF, 44)
    passage = [("“The library opened in 1998, after a fire in", None), ("1989", "grey"),
               ("destroyed the old one. It holds", None), ("40,000 books.”", "grey")]
    answer = [("“The library opened in", None), ("1989,", "blue"), ("holds", None),
              ("40,000 books,", "grey"), ("and is", None), ("the largest in the city.”", "orange")]
    rows = (("“40,000 books”", "grey", "Supported"),
            ("“opened in 1989”", "blue", "Intrinsic: wrong event"),
            ("“the largest in the city”", "orange", "Extrinsic: not in the source"))
    if c.P:
        c.text((540, 150), beat["on_screen_text"], font(SERIF_ITALIC, 52))
        y = 260
        for label, segs in (("Passage:", passage), ("Answer:", answer)):
            c.text((90, y), label, fl, anchor="lm")
            y = c.rich(90, y + 72, segs, f, 900) + 30
        for i, (phrase, tint, verdict) in enumerate(rows):
            cy = 900 + i * 300
            c.box(540, cy, 820, 100, [phrase], fb, fill=TINT[tint])
            c.arrow(540, cy + 56, 540, cy + 124)
            c.box(540, cy + 180, 820, 100, [verdict], fb)
    else:
        c.text((130, 100), beat["on_screen_text"], font(SERIF_ITALIC, 44), anchor="lm")
        y = 200
        for label, segs in (("Passage:", passage), ("Answer:", answer)):
            c.text((130, y), label, fl, anchor="lm")
            y = c.rich(330, y, segs, f, 1460) + 24
        for i, (phrase, tint, verdict) in enumerate(rows):
            cy = 530 + i * 160
            c.box(560, cy, 680, 110, [phrase], fb, fill=TINT[tint])
            c.arrow(912, cy, 1108, cy)
            c.box(1420, cy, 580, 110, [verdict], fb)


TABLE2 = (("PTGen", 19.9, 63.3), ("TConvS2S", 17.7, 71.5), ("TranS2S", 19.1, 68.1),
          ("BertS2S", 16.9, 64.1), ("Human-written", 7.4, 73.1))
T2_NOTE = ("% of one-sentence BBC summaries (XSum) with at least one hallucination of each kind. "
           "Maynez et al., ACL 2020, Table 2")


def legend(c, x, y, f, vertical=False):
    for i, (col, name) in enumerate(((BLUE, "Intrinsic"), (ORANGE, "Extrinsic"))):
        lx, ly = (x, y + i * 70) if vertical else (x + i * 300, y)
        c.rect(lx, ly - 20, lx + 40, ly + 20, fill=col, radius=4)
        c.text((lx + 60, ly), name, f, anchor="lm")


def chart_card(c, beat):
    """B04: intrinsic vs extrinsic, four models and the human-written summaries."""
    vf, gf, nf, lf = font(SERIF, 44), font(SERIF_REG, 44), font(SERIF_ITALIC, 40), font(SERIF_REG, 44)
    if c.P:
        c.head(beat["on_screen_text"], 220)
        legend(c, 90, 400, lf)
        x0, full = 90, 720                         # bar length for 100%
        for i, (name, intr, extr) in enumerate(TABLE2):
            top = 520 + i * 230
            c.text((x0, top), name, font(SERIF, 46), anchor="lm")
            for j, (v, col) in enumerate(((intr, BLUE), (extr, ORANGE))):
                y = top + 55 + j * 66
                c.rect(x0, y, x0 + full * v / 100, y + 52, fill=col, radius=4)
                c.text((x0 + full * v / 100 + 16, y + 26), f"{v:.1f}%", vf, anchor="lm")
        c.block(c.bwrap(T2_NOTE, nf, 900), nf, 1700, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 120)
        legend(c, 1240, 230, lf)
        x0, x1, y0, y1 = 230, 1780, 310, 800       # plot area; y0 = 100%
        for t in (0, 25, 50, 75, 100):
            y = y1 - (y1 - y0) * t / 100
            c.d.line(c._p((x0, y, x1, y)), fill=GREY, width=2 * S)
            c.text((x0 - 20, y), f"{t}%", gf, anchor="rm")
        gw = (x1 - x0) / len(TABLE2)
        for i, (name, intr, extr) in enumerate(TABLE2):
            gx = x0 + gw * i + gw / 2
            for j, (v, col) in enumerate(((intr, BLUE), (extr, ORANGE))):
                bx = gx - 105 + j * 110
                top = y1 - (y1 - y0) * v / 100
                c.rect(bx, top, bx + 100, y1, fill=col, radius=4)
                c.text((bx + 50, top - 30), f"{v:.1f}", vf)
            c.text((gx, y1 + 45), name, gf)
        c.block(c.bwrap(T2_NOTE, nf, 1600), nf, 945, gap=1.35)


def twist_card(c, beat):
    """B05: the paper's Figure 1 case ('2016') and the >90% erroneous figure."""
    lf, bf, vf, nf = font(SERIF, 46), font(SERIF_REG, 46), font(SERIF, 50), font(SERIF_ITALIC, 42)
    big, cap = font(SERIF, 150), font(SERIF_REG, 50)

    def panel(x0, y0, w):
        c.text((x0, y0), "Example from the paper (Figure 1)", nf, anchor="lm")
        c.text((x0, y0 + 90), "Article:", lf, anchor="lm")
        y = c.rich(x0, y0 + 160, [("a London mayoral election; the year is never given", None)], bf, w)
        c.text((x0, y + 30), "Model’s summary:", lf, anchor="lm")
        y = c.rich(x0, y + 100, [("adds the year", None), ("2016", "orange")], bf, w)
        c.text((x0, y + 50), "Not in the article, but correct", vf, anchor="lm")

    if c.P:
        c.head(beat["on_screen_text"], 220)
        c.rect(70, 340, 1010, 1100, outline=INK)
        panel(120, 410, 840)
        c.text((540, 1330), "Over 90%", big)
        c.block(c.bwrap("of extrinsic hallucinations in the study were wrong", cap, 860), cap, 1510)
        c.text((540, 1660), "Maynez et al., ACL 2020", nf)
    else:
        c.head(beat["on_screen_text"], 130)
        c.rect(110, 240, 1130, 900, outline=INK)
        panel(160, 310, 920)
        c.text((1520, 470), "Over 90%", big)
        c.block(c.bwrap("of extrinsic hallucinations in the study were wrong", cap, 560), cap, 640, cx=1520)
        c.text((1520, 800), "Maynez et al., ACL 2020", nf)


def segbar(c, x0, x1, y0, y1, f):
    """The 1,861 / 666 split of 2,527 subtle unsupported spans (last week's chart)."""
    split = x0 + (x1 - x0) * 1861 / 2527
    c.rect(x0, y0, split - 1, y1, fill=BLUE, radius=4)
    c.rect(split + 1, y0, x1, y1, fill=ORANGE, radius=4)
    c.text((x0 + 26, (y0 + y1) / 2), "74%", f, fill=WHITE, anchor="lm")
    c.text((split + 20, (y0 + y1) / 2), "26%", f, anchor="lm")


def rag_card(c, beat):
    """B06: RAGTruth response 16556 (real), then the 74% bar across RAGTruth."""
    lf, bf, nf, sf = font(SERIF, 46), font(SERIF_REG, 46), font(SERIF_ITALIC, 42), font(SERIF, 56)
    answer = [("“…countries within the Eurozone, which", None),
              ("use the euro as their common currency.”", "orange")]
    bar_note = "Across RAGTruth: 1,861 of 2,527 subtle unsupported spans are marked true, but not in the source"
    if c.P:
        c.head(beat["on_screen_text"], 200)
        c.text((90, 340), "Question:", lf, anchor="lm")
        y = c.rich(90, 410, [("“What is the eurozone crisis in simple terms?”", None)], bf, 900)
        c.text((90, y + 30), "Model’s answer (excerpt):", lf, anchor="lm")
        y = c.rich(90, y + 100, answer, bf, 900)
        c.block(c.bwrap("True, but none of the passages say it", font(SERIF, 50), 900), font(SERIF, 50), y + 60)
        c.text((540, y + 150), "RAGTruth, response 16556", nf)
        segbar(c, 90, 990, 1300, 1430, sf)
        c.block(c.bwrap(bar_note, font(SERIF_REG, 46), 900), font(SERIF_REG, 46), 1580, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 120)
        c.text((130, 240), "Question:", lf, anchor="lm")
        c.rich(400, 240, [("“What is the eurozone crisis in simple terms?”", None)], bf, 1400)
        c.text((130, 330), "Answer:", lf, anchor="lm")
        y = c.rich(400, 330, answer, bf, 1400)
        c.text((400, y + 30), "True, but none of the passages say it", font(SERIF, 50), anchor="lm")
        c.text((1790, y + 30), "RAGTruth, response 16556", nf, anchor="rm")
        segbar(c, 130, 1790, 620, 740, sf)
        c.text((130, 830), bar_note, font(SERIF_REG, 44), anchor="lm")


def fork_card(c, beat):
    """B07: one true-but-unsupported claim, two rules, two verdicts."""
    bf, qf = font(SERIF, 50), font(SERIF_ITALIC, 46)
    quote = "“There is no consensus in the research community” (Maynez et al. 2020)"
    if c.P:
        c.head(beat["on_screen_text"], 230)
        c.box(540, 560, 900, 200, c.bwrap("A true claim the source doesn’t give", bf, 800), bf, fill=TINT["orange"])
        c.arrow(470, 665, 300, 880)
        c.arrow(610, 665, 780, 880)
        c.box(290, 1010, 420, 220, ["Strict rule:", "hallucination"], bf)
        c.box(790, 1010, 420, 220, ["Lenient rule:", "fine"], bf)
        c.block(c.bwrap(quote, qf, 900), qf, 1450, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 140)
        c.box(960, 330, 900, 120, ["A true claim the source doesn’t give"], bf, fill=TINT["orange"])
        c.arrow(880, 395, 600, 580)
        c.arrow(1040, 395, 1320, 580)
        c.box(560, 680, 560, 180, ["Strict rule:", "hallucination"], bf)
        c.box(1360, 680, 560, 180, ["Lenient rule:", "fine"], bf)
        c.block([quote], qf, 930)


def grid_card(c, beat):
    """B08: 'does the source say it?' x 'is it true?' — a claim can pass one, fail the other."""
    hf, cf = font(SERIF, 48), font(SERIF_REG, 46 if c.P else 44)
    cells = {("yes", "true"): ("Supported and true", None),
             ("no", "true"): ("True, but not in the source: the gray zone", "orange"),
             ("yes", "false"): ("Supported, but the source is wrong", None),
             ("no", "false"): ("Not in the source, and false", None)}
    if c.P:
        c.head(beat["on_screen_text"], 210)
        c.block(["Does the source say it?"], hf, 400)
        x0, y0, cw, ch, lx = 220, 540, 400, 440, 130
    else:
        c.head(beat["on_screen_text"], 110)
        c.block(["Does the source say it?"], hf, 230, cx=1180)
        x0, y0, cw, ch, lx = 540, 360, 640, 300, 330
    for j, col in enumerate(("Yes", "No")):
        c.text((x0 + cw * j + cw / 2, y0 - 50), col, hf)
    c.text((lx, y0 - 50), "Is it true?", font(SERIF_ITALIC, 44))
    for i, row in enumerate(("true", "false")):
        c.text((lx, y0 + ch * i + ch / 2), "True" if row == "true" else "False", hf)
        for j, src in enumerate(("yes", "no")):
            label, tint = cells[(src, row)]
            cx, cy = x0 + cw * j + cw / 2, y0 + ch * i + ch / 2
            c.box(cx, cy, cw - 16, ch - 16, c.bwrap(label, cf, cw - 70), cf, fill=TINT[tint])


CARDS = {"B00": title_card, "B01": definition_card, "B02": kinds_card, "B03": example_card,
         "B04": chart_card, "B05": twist_card, "B06": rag_card, "B07": fork_card, "B08": grid_card}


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
