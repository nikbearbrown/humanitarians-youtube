#!/usr/bin/env python3
"""make_cards.py — draw one card per beat, natively at 4K, in both aspect ratios.

Reads beat_sheet.json (on_screen_text = each card's headline). Every card is a
STILL slot for brutalist.art's compile.py (shot.motion = "hold").

    python3 make_cards.py              # 16:9, 3840x2160 -> media/<BID>.png
    python3 make_cards.py --portrait   # 9:16, 2160x3840 -> pantry/<BID>-916.png

Layout numbers are in 1920x1080 (landscape) or 1080x1920 (portrait) units, drawn S = 2 times larger.
Cards: B01 question diagram, B02 built-then-checked list, B03 flag-rate bars
(results/tables.md), B04 true-or-subtle fork, B05 60 label verdicts, B06 swap test and yield.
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



def question_card(c, beat):
    """B01: source -> AI model -> answer with one orange line: true, but not in the source."""
    lab, note, cred = font(SERIF, 48), font(SERIF_REG, 46), font(SERIF_ITALIC, 44)
    cap = "True, but not in the source"
    if c.P:
        c.head(beat["on_screen_text"], 250)
        c.block(["RAGTruth label: implicit_true"], cred, 400)
        c.box(540, 690, 640, 300)
        c.text((540, 590), "Source passages", lab)
        text_bars(c, 270, 650, 540, 4)
        c.arrow(540, 850, 540, 930)
        c.box(540, 1000, 400, 120, ["AI model"], lab)
        c.arrow(540, 1070, 540, 1150)
        c.box(540, 1360, 640, 360)
        c.text((540, 1240), "Answer", lab)
        text_bars(c, 270, 1300, 540, 5, hl=2)
        c.rect(150, 1645, 190, 1685, fill=ORANGE, radius=4)
        c.text((215, 1665), cap, note, anchor="lm")
        c.block(["Annotators judged it correct"], cred, 1760)
    else:
        c.head(beat["on_screen_text"], 150)
        c.block(["RAGTruth label: implicit_true"], cred, 245)
        c.box(330, 580, 440, 320)
        c.text((330, 470), "Source passages", lab)
        text_bars(c, 150, 530, 360, 4)
        c.arrow(560, 580, 680, 580)
        c.box(810, 580, 240, 120, ["AI model"], lab)
        c.arrow(940, 580, 1060, 580)
        c.box(1430, 580, 700, 380)
        c.text((1430, 440), "Answer", lab)
        text_bars(c, 1120, 500, 620, 5, hl=2)
        c.rect(560, 880, 600, 920, fill=ORANGE, radius=4)
        c.text((625, 900), cap + ": annotators judged it correct", note, anchor="lm")


def tick(c, x, y):
    """A checked box, top-left at (x, y), 56 units square."""
    c.rect(x, y, x + 56, y + 56, outline=INK, width=4, radius=8)
    c.d.line([c._p(p) for p in ((x + 12, y + 30), (x + 24, y + 44), (x + 46, y + 14))], fill=BLUE, width=7 * S)


def checked_card(c, beat):
    """B02: who built it, then the three checks Nilay ran."""
    bf, lf, nf = font(SERIF, 50), font(SERIF_REG, 48), font(SERIF_ITALIC, 42)
    items = ("Numbers re-run", "Predictions committed before results", "Demo tested")
    built = "Built and run by an AI agent, on RAGTruth train"
    foot = "Train split only. The test split is kept for my blind audit."
    if c.P:
        c.head(beat["on_screen_text"], 230)
        c.box(540, 470, 900, 200, c.bwrap(built, bf, 800), bf, fill=TINT["grey"])
        c.arrow(540, 575, 540, 680)
        c.text((90, 760), "Then checked by me:", bf, anchor="lm")
        for i, it in enumerate(items):
            y = 880 + i * 170
            tick(c, 110, y)
            c.text((200, y + 28), it, lf, anchor="lm")
        c.block(c.bwrap(foot, nf, 900), nf, 1560, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 130)
        c.box(960, 290, 1300, 110, [built], bf, fill=TINT["grey"])
        c.arrow(960, 350, 960, 430)
        c.text((420, 490), "Then checked by me:", bf, anchor="lm")
        for i, it in enumerate(items):
            y = 570 + i * 105
            tick(c, 440, y)
            c.text((530, y + 28), it, lf, anchor="lm")
        c.block([foot], nf, 930)


FLAGS = (("MiniCheck", "QA", 66.0, 82.7), ("MiniCheck", "Summary", 49.6, 68.7),
         ("FactCG", "QA", 77.3, 87.3), ("FactCG", "Summary", 65.2, 82.7))
FLAG_NOTE = ("% of sentences flagged (support below 0.5). Two checkers not trained on RAGTruth; "
             "RAGTruth train split. 95% intervals in the report.")


def legend2(c, x, y, f, vertical=False):
    for i, (col, name) in enumerate(((ORANGE, "True, not in source"), (BLUE, "Other unsupported"))):
        lx, ly = (x, y + i * 70) if vertical else (x + i * 520, y)
        c.rect(lx, ly - 20, lx + 40, ly + 20, fill=col, radius=4)
        c.text((lx + 60, ly), name, f, anchor="lm")


def result_card(c, beat):
    """B03: flag rates, implicit_true vs other unsupported, MiniCheck and FactCG in QA and Summary."""
    vf, gf, nf, lf = font(SERIF, 44), font(SERIF_REG, 44), font(SERIF_ITALIC, 40), font(SERIF_REG, 44)
    if c.P:
        c.head(beat["on_screen_text"], 220)
        legend2(c, 90, 380, lf, vertical=True)
        x0, full = 90, 760
        for i, (chk, task, imp, oth) in enumerate(FLAGS):
            top = 560 + i * 270
            c.text((x0, top), f"{chk} · {task}", font(SERIF, 46), anchor="lm")
            for j, (v, col) in enumerate(((imp, ORANGE), (oth, BLUE))):
                y = top + 55 + j * 70
                c.rect(x0, y, x0 + full * v / 100, y + 56, fill=col, radius=4)
                c.text((x0 + full * v / 100 + 16, y + 28), f"{v:.1f}%", vf, anchor="lm")
        c.block(c.bwrap(FLAG_NOTE, nf, 900), nf, 1700, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 120)
        legend2(c, 760, 220, lf)
        x0, x1, y0, y1 = 230, 1780, 300, 790
        for t in (0, 25, 50, 75, 100):
            y = y1 - (y1 - y0) * t / 100
            c.d.line(c._p((x0, y, x1, y)), fill=GREY, width=2 * S)
            c.text((x0 - 20, y), f"{t}%", gf, anchor="rm")
        gw = (x1 - x0) / len(FLAGS)
        for i, (chk, task, imp, oth) in enumerate(FLAGS):
            gx = x0 + gw * i + gw / 2
            for j, (v, col) in enumerate(((imp, ORANGE), (oth, BLUE))):
                bx = gx - 125 + j * 130
                top = y1 - (y1 - y0) * v / 100
                c.rect(bx, top, bx + 120, y1, fill=col, radius=4)
                c.text((bx + 60, top - 30), f"{v:.1f}", vf)
            c.text((gx, y1 + 45), f"{chk} · {task}", gf)
        c.block(c.bwrap(FLAG_NOTE, nf, 1600), nf, 945, gap=1.35)


def catch_card(c, beat):
    """B04: lower flag rate -> true? or subtle? and the 84 controls."""
    bf, big, cap = font(SERIF, 50), font(SERIF, 140), font(SERIF_REG, 46)
    note = "subtle unsupported spans in QA and summaries that are not marked true"
    if c.P:
        c.head(beat["on_screen_text"], 230)
        c.box(540, 470, 700, 130, ["Lower flag rate"], bf, fill=TINT["orange"])
        c.arrow(470, 540, 300, 700)
        c.arrow(610, 540, 780, 700)
        c.box(290, 830, 440, 220, ["Because it’s", "true?"], bf)
        c.box(790, 830, 440, 220, ["Because it’s", "subtle?"], bf)
        c.text((540, 1250), "Only 84", big)
        c.block(c.bwrap(note, cap, 860), cap, 1440, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 130)
        c.box(560, 300, 600, 120, ["Lower flag rate"], bf, fill=TINT["orange"])
        c.arrow(480, 365, 330, 560)
        c.arrow(640, 365, 790, 560)
        c.box(320, 680, 400, 220, ["Because it’s", "true?"], bf)
        c.box(800, 680, 400, 220, ["Because it’s", "subtle?"], bf)
        c.text((1460, 520), "Only 84", big)
        c.block(c.bwrap(note, cap, 620), cap, 720, cx=1460, gap=1.35)


LABELS = ((24, "True, not in source", BLUE, WHITE), (15, "Nothing to check", GREY, INK),
          (9, "Actually in the source", TINT["blue"], INK), (5, "False", ORANGE, WHITE),
          (7, "Couldn’t check", TINT["grey"], INK))


def labels_card(c, beat):
    """B05: the 60 label verdicts as one segmented bar plus a legend."""
    nf, lf, tf = font(SERIF, 46), font(SERIF_REG, 46), font(SERIF_ITALIC, 42)
    tag = "AI-judged: two AI raters, 60 RAGTruth train spans. Not yet verified by me."

    def bar(x0, x1, y0, y1):
        x = x0
        for n, _, col, txt in LABELS:
            w = (x1 - x0) * n / 60
            c.rect(x + 2, y0, x + w - 2, y1, fill=col, radius=4)
            c.text((x + w / 2, (y0 + y1) / 2), str(n), nf, fill=txt)
            x += w

    if c.P:
        c.head(beat["on_screen_text"], 230)
        bar(90, 990, 420, 560)
        for i, (n, name, col, _) in enumerate(LABELS):
            y = 700 + i * 120
            c.rect(110, y - 26, 162, y + 26, fill=col, outline=INK, width=2, radius=4)
            c.text((190, y), f"{name}: {n} of 60", lf, anchor="lm")
        c.block(c.bwrap(tag, tf, 900), tf, 1450, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 130)
        bar(130, 1790, 270, 400)
        for i, (n, name, col, _) in enumerate(LABELS):
            cx, y = (330 if i < 3 else 1130), 520 + (i % 3) * 100
            c.rect(cx - 26, y - 26, cx + 26, y + 26, fill=col, outline=INK, width=2, radius=4)
            c.text((cx + 50, y), f"{name}: {n} of 60", lf, anchor="lm")
        c.block([tag], tf, 920)


def swap_card(c, beat):
    """B06: one sentence, one fact swapped, plus the 85 -> 29 yield against the gate of 60."""
    qf, bf, lf, tf = font(SERIF_REG, 46), font(SERIF, 48), font(SERIF, 46), font(SERIF_ITALIC, 42)
    true_s = [("“The museum opened in", None), ("1998.”", "blue")]
    false_s = [("“The museum opened in", None), ("1989.”", "orange")]
    tag = "Pairs built by an AI agent; not yet verified by me. Example sentence made up."
    if c.P:
        c.head(beat["on_screen_text"], 220)
        c.text((90, 400), "True version", lf, anchor="lm")
        c.rich(90, 470, true_s, qf, 900)
        c.text((90, 580), "False version", lf, anchor="lm")
        c.rich(90, 650, false_s, qf, 900)
        c.arrow(540, 720, 540, 800)
        c.box(540, 870, 500, 120, ["Same checker"], bf)
        c.box(540, 1130, 760, 120, ["85 candidate pairs"], bf)
        c.arrow(540, 1195, 540, 1275)
        c.box(540, 1340, 760, 120, ["29 usable pairs"], bf, fill=TINT["orange"])
        c.block(["Gate set in advance: 60", "so the test didn’t run"], bf, 1530, gap=1.3)
        c.block(c.bwrap(tag, tf, 900), tf, 1740, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 130)
        c.text((130, 300), "True version", lf, anchor="lm")
        c.rich(130, 370, true_s, qf, 760)
        c.text((130, 480), "False version", lf, anchor="lm")
        c.rich(130, 550, false_s, qf, 760)
        c.arrow(430, 610, 430, 690)
        c.box(430, 760, 460, 120, ["Same checker"], bf)
        c.box(1400, 330, 640, 120, ["85 candidate pairs"], bf)
        c.arrow(1400, 395, 1400, 475)
        c.box(1400, 540, 640, 120, ["29 usable pairs"], bf, fill=TINT["orange"])
        c.block(["Gate set in advance: 60,", "so the test didn’t run"], bf, 720, cx=1400, gap=1.3)
        c.block([tag], tf, 940)


CARDS = {"B00": title_card, "B01": question_card, "B02": checked_card, "B03": result_card,
         "B04": catch_card, "B05": labels_card, "B06": swap_card}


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
