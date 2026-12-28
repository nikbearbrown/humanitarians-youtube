#!/usr/bin/env python3
"""make_cards.py — draw one card per beat, natively at 4K, in both aspect ratios.

Reads beat_sheet.json (on_screen_text = each card's headline). Every card is a
STILL slot for brutalist.art's compile.py (shot.motion = "hold").

    python3 make_cards.py              # 16:9, 3840x2160 -> media/<BID>.png
    python3 make_cards.py --portrait   # 9:16, 2160x3840 -> pantry/<BID>-916.png

Layout numbers are in 1920x1080 (landscape) or 1080x1920 (portrait) units, drawn S = 2 times larger.
Cards: B01 three scoring rules, B02 AUROC bars, B03 separation ranges (lenient-auroc-results.md),
B04 test counts and verdicts, B05 checklist.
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
        c.block(CREDIT, font(SERIF_REG, 44), 1700, gap=1.4)
    else:
        tf = font(SERIF, 96)
        c.block(c.bwrap(title, tf, c.tw), tf, 430)
        c.block([sub], font(SERIF_REG, 52), 640)
        c.block([" · ".join(CREDIT)], font(SERIF_REG, 40), 940)


def mark(c, x, y, state):
    """A 56-unit box: 'yes' = blue tick, 'no' = orange cross, 'todo' = empty."""
    c.rect(x, y, x + 56, y + 56, outline=INK, width=4, radius=8)
    if state == "yes":
        c.d.line([c._p(p) for p in ((x + 12, y + 30), (x + 24, y + 44), (x + 46, y + 14))], fill=BLUE, width=7 * S)
    elif state == "no":
        for a, b in (((x + 14, y + 14), (x + 42, y + 42)), ((x + 42, y + 14), (x + 14, y + 42))):
            c.d.line([c._p(a), c._p(b)], fill=ORANGE, width=7 * S)


def accent(c, cx, cy, w, h, lines, f, tint, gap=1.2):
    """A box whose colour is a thick border, not a fill (keeps text contrast high)."""
    col = {"orange": ORANGE, "blue": BLUE}.get(tint, INK)
    c.rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, outline=col, width=4 if col == INK else 10)
    c.block(list(lines), f, cy, cx=cx, gap=gap)


def foot(c, s, y):
    f = font(SERIF_ITALIC, 42)
    c.block(c.bwrap(s, f, 900 if c.P else 1550), f, y, gap=1.35)


CREDIT = ["Narrated with an AI voice (Kokoro)", "Script drafted with Claude Code"]


def question_card(c, beat):
    """B01: one kind of sentence, three ways to score it."""
    bf = font(SERIF, 50)
    opts = ((["Strict:", "a hallucination"], "orange"), (["Lenient:", "supported"], "blue"), (["Left out:", "not scored"], None))
    if c.P:
        c.head(beat["on_screen_text"], 230)
        c.box(540, 480, 860, 150, ["“True, but not in the source”"], bf)
        c.arrow(540, 560, 540, 660)
        for i, (t, tint) in enumerate(opts):
            accent(c, 540, 790 + i * 290, 700, 220, t, bf, tint)
    else:
        c.head(beat["on_screen_text"], 150)
        c.box(960, 340, 900, 130, ["“True, but not in the source”"], bf)
        for i, (t, tint) in enumerate(opts):
            x = 370 + i * 590
            c.arrow(960 + (i - 1) * 260, 410, x, 545)
            accent(c, x, 670, 480, 230, t, bf, tint)


SCORES = (("LettuceDetect", 0.957, 0.963), ("HHEM", 0.894, 0.901), ("MiniCheck", 0.794, 0.830))
SCORE_NOTE = ("AUROC on question answering, RAGTruth train (0.5 = coin flip). In summaries, two checkers "
              "are too close to rank. AI-run analysis, not yet verified by me.")


def legend2(c, x, y, f, vertical=False):
    for i, (col, name) in enumerate(((ORANGE, "Counted as hallucination"), (BLUE, "Left out"))):
        lx, ly = (x, y + i * 70) if vertical else (x + i * 600, y)
        c.rect(lx, ly - 20, lx + 40, ly + 20, fill=col, radius=4)
        c.text((lx + 60, ly), name, f, anchor="lm")


def result_card(c, beat):
    """B02: strict vs left-out AUROC, QA, on a 0.5-1.0 axis."""
    vf, gf = font(SERIF, 46), font(SERIF_REG, 44)
    if c.P:
        c.head(beat["on_screen_text"], 220)
        legend2(c, 110, 380, gf, vertical=True)
        x0, full = 110, 700
        for i, (name, a, b) in enumerate(SCORES):
            top = 600 + i * 300
            c.text((x0, top), name, vf, anchor="lm")
            for j, (v, col) in enumerate(((a, ORANGE), (b, BLUE))):
                y, w = top + 55 + j * 76, full * (v - 0.5) / 0.5
                c.rect(x0, y, x0 + w, y + 60, fill=col, radius=4)
                c.text((x0 + w + 16, y + 30), f"{v:.3f}", vf, anchor="lm")
        foot(c, SCORE_NOTE, 1600)
    else:
        c.head(beat["on_screen_text"], 120)
        legend2(c, 560, 215, gf)
        x0, x1, y0, y1 = 330, 1700, 310, 790
        for t in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0):
            y = y1 - (y1 - y0) * (t - 0.5) / 0.5
            c.d.line(c._p((x0, y, x1, y)), fill=GREY, width=2 * S)
            c.text((x0 - 20, y), f"{t:.1f}", gf, anchor="rm")
        gw = (x1 - x0) / len(SCORES)
        for i, (name, a, b) in enumerate(SCORES):
            gx = x0 + gw * i + gw / 2
            for j, (v, col) in enumerate(((a, ORANGE), (b, BLUE))):
                bx, top = gx - 155 + j * 160, y1 - (y1 - y0) * (v - 0.5) / 0.5
                c.rect(bx, top, bx + 150, y1, fill=col, radius=4)
                c.text((bx + 75, top + 36), f"{v:.3f}", vf, fill=INK if col == ORANGE else WHITE)
            c.text((gx, y1 + 45), name, gf)
        foot(c, SCORE_NOTE, 945)


def gap_card(c, beat):
    """B03: the 0.5-1.0 separation scale with the two measured ranges."""
    lf, bf = font(SERIF_REG, 46), font(SERIF, 50)
    if c.P:
        c.head(beat["on_screen_text"], 230)
        x0, x1, ys, axis, fy = 130, 950, (620, 980), 1240, 1550
    else:
        c.head(beat["on_screen_text"], 140)
        x0, x1, ys, axis, fy = 260, 1660, (370, 570), 720, 925
    X = lambda v: x0 + (x1 - x0) * (v - 0.5) / 0.5
    for y, lo, hi, col, name in ((ys[0], 0.56, 0.66, ORANGE, "Flagged vs other unsupported"),
                                 (ys[1], 0.80, 0.98, BLUE, "Other unsupported vs clean")):
        c.text((x0, y - 75), name, bf, anchor="lm")
        c.d.line(c._p((x0, y, x1, y)), fill=GREY, width=3 * S)
        c.rect(X(lo), y - 26, X(hi), y + 26, fill=col, radius=8)
        w = c.tl(f"{lo:.2f}–{hi:.2f}", bf)
        gx = X(hi) + 10 if lo < 0.7 else X(lo) - 30 - w
        c.rect(gx, y - 26, gx + w + 20, y + 26, fill=CREAM, radius=2)      # clear the line behind the number
        c.text((X(hi) + 20, y) if lo < 0.7 else (X(lo) - 20, y), f"{lo:.2f}–{hi:.2f}", bf, anchor="lm" if lo < 0.7 else "rm")
    c.d.line(c._p((x0, axis, x1, axis)), fill=INK, width=4 * S)
    for v, a, b in ((0.5, "0.5", "coin flip"), (1.0, "1.0", "perfect")):
        c.d.line(c._p((X(v), axis - 14, X(v), axis + 14)), fill=INK, width=4 * S)
        c.text((X(v), axis + 48), a, bf)
        c.text((X(v), axis + 104), b, lf)
    foot(c, "Four checkers, RAGTruth train. AI raters judged only about a third of the flagged ones true. Not yet verified by me.", fy)


COUNTS = (("46", "question answering"), ("44", "data to text"), ("11", "summaries"))
VERDICTS = ("In the source", "Contradicted by the source", "Nothing to check", "True, not in the source", "False", "Can’t be verified")


def audit_card(c, beat):
    """B04: test counts and the six verdicts in the order they are asked."""
    big, lf, bf = font(SERIF, 84), font(SERIF_REG, 48), font(SERIF, 50)
    if c.P:
        c.head(beat["on_screen_text"], 230)
        for i, (n, name) in enumerate(COUNTS):
            c.text((250, 430 + i * 120), n, big, anchor="rm")
            c.text((290, 435 + i * 120), name, lf, anchor="lm")
        c.text((130, 860), "Six verdicts, in order:", bf, anchor="lm")
        for i, v in enumerate(VERDICTS):
            c.text((130, 970 + i * 105), f"{i + 1}.  {v}", lf, anchor="lm")
    else:
        c.head(beat["on_screen_text"], 140)
        for i, (n, name) in enumerate(COUNTS):
            c.text((330, 390 + i * 170), n, big, anchor="rm")
            c.text((370, 396 + i * 170), name, lf, anchor="lm")
        c.text((1000, 310), "Six verdicts, in order:", bf, anchor="lm")
        for i, v in enumerate(VERDICTS):
            c.text((1000, 405 + i * 92), f"{i + 1}.  {v}", lf, anchor="lm")


def next_card(c, beat):
    """B05: done / to do."""
    lf = font(SERIF_REG, 54)
    items = (("yes", "Judging rules fixed"), ("yes", "Predictions committed (AI-assisted)"),
             ("todo", "Timed pilot: 10 spans"), ("todo", "Audit the other 91"))
    x, y0, dy = (110, 560, 220) if c.P else (480, 340, 145)
    c.head(beat["on_screen_text"], 260 if c.P else 160)
    for i, (st, t) in enumerate(items):
        y = y0 + i * dy
        mark(c, x, y, st)
        for k, ln in enumerate(ls := c.wrap(t, lf, 760 if c.P else 1200)):
            c.text((x + 95, y + 28 + (k - (len(ls) - 1) / 2) * 68), ln, lf, anchor="lm")


CARDS = {"B00": title_card, "B01": question_card, "B02": result_card, "B03": gap_card,
         "B04": audit_card, "B05": next_card}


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
