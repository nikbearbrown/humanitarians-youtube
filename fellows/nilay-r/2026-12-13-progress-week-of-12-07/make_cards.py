#!/usr/bin/env python3
"""make_cards.py — draw one card per beat, natively at 4K, in both aspect ratios.

Reads beat_sheet.json (on_screen_text = each card's headline). Every card is a
STILL slot for brutalist.art's compile.py (shot.motion = "hold").

    python3 make_cards.py              # 16:9, 3840x2160 -> media/<BID>.png
    python3 make_cards.py --portrait   # 9:16, 2160x3840 -> pantry/<BID>-916.png
                                       # (`./art vertical` uses these instead of cropping)

Layout numbers are in 1920x1080 (landscape) or 1080x1920 (portrait) units and
are drawn S = 2 times larger, so nothing is upscaled.
Cards: B01 project diagram, B02 the 74% bar + RAGTruth response 16556, B03 strict/lenient
fork + the 49-of-2,700 bar, B04 direction-review table, B05 E-prime diagram with WiCE item
test00057, B06 pilot funnel chart (counts from scripts/wice_pilot.py, estimate from
research/wice-handcheck.md), B07 next steps.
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


def segbar(c, x0, x1, y0, y1, f):
    """The 1,861 / 666 split of 2,527 subtle unsupported spans (last week's chart)."""
    split = x0 + (x1 - x0) * 1861 / 2527
    c.rect(x0, y0, split - 1, y1, fill=BLUE, radius=4)
    c.rect(split + 1, y0, x1, y1, fill=ORANGE, radius=4)
    c.text((x0 + 26, (y0 + y1) / 2), "74%", f, fill=WHITE, anchor="lm")
    c.text((split + 20, (y0 + y1) / 2), "26%", f, anchor="lm")



def project_card(c, beat):
    """B01: answer -> claims -> each checked against the cited passage -> verdict."""
    lab, bf = font(SERIF, 48), font(SERIF, 46)
    verdicts = (("Supported", "grey"), ("Contradicted", "blue"), ("Not in source", "orange"))
    note = "Each claim is checked against the passage the answer cites"
    if c.P:
        c.head(beat["on_screen_text"], 220)
        c.box(540, 560, 640, 280)
        c.text((540, 465), "AI answer with a citation", lab)
        text_bars(c, 270, 525, 540, 3)
        c.arrow(540, 710, 540, 800)
        for i, (v, t) in enumerate(verdicts):
            cy = 900 + i * 220
            c.box(270, cy, 340, 110, [f"Claim {i + 1}"], bf)
            c.arrow(450, cy, 540, cy)
            c.box(790, cy, 440, 110, [v], bf, fill=TINT[t])
        c.block(c.bwrap(note, font(SERIF_ITALIC, 46), 900), font(SERIF_ITALIC, 46), 1620)
    else:
        c.head(beat["on_screen_text"], 130)
        c.box(330, 560, 440, 320)
        c.text((330, 450), "AI answer", lab)
        text_bars(c, 150, 510, 360, 4)
        for i, (v, t) in enumerate(verdicts):
            cy = 380 + i * 180
            c.arrow(560, 560, 760, cy)
            c.box(940, cy, 320, 110, [f"Claim {i + 1}"], bf)
            c.arrow(1110, cy, 1260, cy)
            c.box(1500, cy, 440, 110, [v], bf, fill=TINT[t])
        c.block([note], font(SERIF_ITALIC, 46), 900)


EURO_Q = [("“What is the eurozone crisis in simple terms?”", None)]
EURO_A = [("“…countries within the Eurozone, which", None),
          ("use the euro as their common currency.”", "orange")]


def grayzone_card(c, beat):
    """B02: the 74% bar (last week's finding) and the real example behind it."""
    lf, bf, nf, sf = font(SERIF, 46), font(SERIF_REG, 46), font(SERIF_ITALIC, 42), font(SERIF, 56)
    bar_note = "1,861 of 2,527 subtle unsupported labels are marked true, but not in the source"
    if c.P:
        c.head(beat["on_screen_text"], 200)
        segbar(c, 90, 990, 340, 470, sf)
        c.block(c.bwrap(bar_note, font(SERIF_REG, 46), 900), font(SERIF_REG, 46), 600, gap=1.35)
        c.rect(70, 760, 1010, 1640, outline=INK)
        c.text((120, 830), "For example (RAGTruth, response 16556)", nf, anchor="lm")
        c.text((120, 920), "Question:", lf, anchor="lm")
        y = c.rich(120, 990, EURO_Q, bf, 840)
        c.text((120, y + 30), "Model’s answer (excerpt):", lf, anchor="lm")
        y = c.rich(120, y + 100, EURO_A, bf, 840)
        c.block(c.bwrap("True, but none of the passages say it", font(SERIF, 50), 840), font(SERIF, 50), y + 70)
    else:
        c.head(beat["on_screen_text"], 110)
        segbar(c, 130, 1790, 210, 320, sf)
        c.text((130, 385), bar_note, font(SERIF_REG, 44), anchor="lm")
        c.rect(110, 470, 1810, 960, outline=INK)
        c.text((160, 530), "For example (RAGTruth, response 16556)", nf, anchor="lm")
        c.text((160, 620), "Question:", lf, anchor="lm")
        c.rich(420, 620, EURO_Q, bf, 1340)
        c.text((160, 710), "Answer:", lf, anchor="lm")
        y = c.rich(420, 710, EURO_A, bf, 1340)
        c.text((420, y + 40), "True, but none of the passages say it", font(SERIF, 50), anchor="lm")


def tiny_bar(c, x0, x1, y0, y1, f, note_y, w_note):
    """2,700 responses as one bar; the 49 that change outcome as an orange sliver."""
    sl = max(6, (x1 - x0) * 49 / 2700)
    c.rect(x0, y0, x1 - sl - 2, y1, fill=GREY, radius=4)
    c.rect(x1 - sl, y0, x1, y1, fill=ORANGE, radius=2)
    c.block(c.bwrap("Responses whose outcome changes between the two rules: 49 of 2,700 "
                    "(orange sliver)", f, w_note), f, note_y, gap=1.35)


def rule_card(c, beat):
    """B03: the euro phrase forks into the strict and lenient verdicts."""
    bf, sf, nf = font(SERIF, 48), font(SERIF_ITALIC, 42), font(SERIF_REG, 44)
    claim = "“use the euro as their common currency”: true, not in the passages"
    if c.P:
        c.head(beat["on_screen_text"], 200)
        c.box(540, 420, 900, 170, c.bwrap(claim, bf, 820), bf, fill=TINT["orange"])
        c.arrow(470, 510, 300, 650)
        c.arrow(610, 510, 780, 650)
        c.box(290, 780, 440, 220, ["Strict rule:", "not in source"], bf)
        c.text((290, 930), "my primary rule", sf)
        c.box(790, 780, 440, 220, ["Lenient rule:", "supported"], bf)
        c.text((790, 930), "planned follow-up", sf)
        tiny_bar(c, 90, 990, 1200, 1290, nf, 1420, 900)
    else:
        c.head(beat["on_screen_text"], 110)
        c.box(960, 250, 1300, 100, [claim], bf, fill=TINT["orange"])
        c.arrow(880, 305, 600, 420)
        c.arrow(1040, 305, 1320, 420)
        c.box(560, 500, 560, 150, ["Strict rule:", "not in source"], bf)
        c.text((560, 615), "my primary rule", sf)
        c.box(1360, 500, 560, 150, ["Lenient rule:", "supported"], bf)
        c.text((1360, 615), "planned follow-up", sf)
        tiny_bar(c, 160, 1760, 760, 840, nf, 920, 1600)


OPTIONS = (("Current plan: truth audit + detector test", "Needs revising", None),
           ("E′: delete the evidence, change one fact", "Shortlisted", "orange"),
           ("D′: distractor passages", "Fallback", None),
           ("B: label budgets", "Alive but thin", None))
WHY = ("Why revise: detectors trained on RAGTruth’s labels, then tested on the same "
       "labels, answer the question by construction")


def review_card(c, beat):
    """B04: candidate directions and their outcome after the rubric review."""
    of, vf, sub = font(SERIF_REG, 46), font(SERIF, 46), font(SERIF_ITALIC, 46)
    if c.P:
        c.head(beat["on_screen_text"], 200)
        c.block(c.bwrap("8 alternatives · 7-criterion rubric · AI reviewers scored, I decided", sub, 900), sub, 330)
        for i, (opt, verdict, tint) in enumerate(OPTIONS):
            top = 450 + i * 270
            c.rect(70, top, 1010, top + 240, fill=TINT[tint], outline=INK)
            lines = c.wrap(opt, of, 860)
            for j, ln in enumerate(lines):
                c.text((110, top + 60 + j * 60), ln, of, anchor="lm")
            c.text((110, top + 190), verdict, vf, anchor="lm")
        c.block(c.bwrap(WHY, font(SERIF_ITALIC, 44), 900), font(SERIF_ITALIC, 44), 1650, gap=1.35)
    else:
        c.head(beat["on_screen_text"], 110)
        c.block(["8 alternatives · 7-criterion rubric · AI reviewers scored, I decided"], sub, 200)
        for i, (opt, verdict, tint) in enumerate(OPTIONS):
            cy = 320 + i * 125
            c.rect(200, cy - 52, 1720, cy + 52, fill=TINT[tint], outline=INK)
            c.text((240, cy), opt, of, anchor="lm")
            c.text((1680, cy), verdict, vf, anchor="rm")
        c.block(c.bwrap(WHY, font(SERIF_ITALIC, 44), 1500), font(SERIF_ITALIC, 44), 900, gap=1.35)


CLAIM = "The Granby Zoo eventually traded Cornelius to the San Diego Zoo in exchange for a giraffe."
DELETED = ("The Rhinoceros Party’s original leader was Cornelius I, a rhinoceros foaled in Quebec’s Granby Zoo.",
           "It was later traded to the San Diego Zoo for a giraffe.")


def struck(c, x, y, s, f, w):
    """Wrapped text with a line through each line: a deleted sentence."""
    lh = f.size / S * 1.35
    for ln in c.wrap(s, f, w):
        c.text((x, y), ln, f, anchor="lm")
        c.d.line(c._p((x - 4, y + 2, x + c.tl(ln, f) + 4, y + 2)), fill=INK, width=3 * S)
        y += lh
    return y


def eprime_card(c, beat):
    """B05: a real WiCE claim, its deleted support, and the true/changed pair."""
    lf, bf, sf, nf, vf = font(SERIF, 46), font(SERIF_REG, 44), font(SERIF_REG, 42), font(SERIF_ITALIC, 42), font(SERIF, 48)
    pair = ((["“…traded Cornelius to the", ("San Diego Zoo…”", "grey")], "True"),
            (["“…traded Cornelius to the", ("Toronto Zoo…”", "orange")], "One fact changed: false"))

    def segs(parts):
        return [(p, None) if isinstance(p, str) else p for p in parts]

    foot = "The article now supports neither version. Only one is true."
    if c.P:
        c.head(beat["on_screen_text"], 200)
        c.text((90, 350), "Claim (WiCE, item test00057):", lf, anchor="lm")
        y = c.rich(90, 420, [(CLAIM, None)], bf, 900)
        c.text((90, y + 40), "Supporting sentences in the article: deleted", lf, anchor="lm")
        y += 110
        for s in DELETED:
            y = struck(c, 90, y, s, sf, 900) + 20
        c.arrow(540, y + 10, 540, y + 90)
        y += 150
        for parts, verdict in pair:
            c.rect(70, y - 10, 1010, y + 200, outline=INK)
            c.rich(110, y + 50, segs(parts), bf, 860)
            c.text((110, y + 140), verdict, vf, anchor="lm")
            y += 250
        c.block(c.bwrap(foot, font(SERIF, 48), 900), font(SERIF, 48), y + 80)
    else:
        c.head(beat["on_screen_text"], 100)
        c.text((130, 200), "Claim (WiCE, item test00057):", lf, anchor="lm")
        c.rich(130, 260, [(CLAIM, None)], bf, 1660)
        c.text((130, 350), "Supporting sentences in the article: deleted", lf, anchor="lm")
        y = 410
        for s in DELETED:
            y = struck(c, 130, y, s, sf, 1660) + 6
        c.arrow(960, y + 4, 960, y + 64)
        for cx, (parts, verdict) in zip((560, 1360), pair):
            c.rect(cx - 390, 630, cx + 390, 860, outline=INK)
            c.rich(cx - 350, 690, segs(parts), font(SERIF_REG, 42), 720)
            c.text((cx - 350, 800), verdict, vf, anchor="lm")
        c.block([foot], font(SERIF, 48), 950)


FUNNEL = (("Supported claims (train + test)", 571),
          ("Stand alone (pronoun filter)", 420),
          ("Lose a fact when the evidence is deleted", 284),
          ("That fact was in the article (tight rule)", 233))
EST, LO, HI, BAR = 199.7, 152, 221, 200


def funnel_card(c, beat):
    """B06: the filter funnel, then the estimate with its interval and the 200 bar."""
    lf, vf, nf = font(SERIF_REG, 44), font(SERIF, 44), font(SERIF_ITALIC, 42)
    if c.P:
        c.head(beat["on_screen_text"], 200)
        x0, full, top, step, bh = 90, 760, 380, 230, 64
    else:
        c.head(beat["on_screen_text"], 100)
        x0, full, top, step, bh = 160, 1350, 200, 150, 56
    k = full / 571
    for i, (label, n) in enumerate(FUNNEL):
        y = top + i * step
        c.text((x0, y), label, lf, anchor="lm")
        c.rect(x0, y + 40, x0 + k * n, y + 40 + bh, fill=BLUE, radius=4)
        c.text((x0 + k * n + 16, y + 40 + bh / 2), f"{n}", vf, anchor="lm")
    y = top + len(FUNNEL) * step
    c.text((x0, y), "Estimated usable pairs (hand check of 25)", lf, anchor="lm")
    by = y + 40
    c.rect(x0, by, x0 + k * EST, by + bh, fill=ORANGE, radius=4)
    mid = by + bh / 2
    c.d.line(c._p((x0 + k * LO, mid, x0 + k * HI, mid)), fill=INK, width=4 * S)
    for v in (LO, HI):
        c.d.line(c._p((x0 + k * v, mid - 22, x0 + k * v, mid + 22)), fill=INK, width=4 * S)
    est = "about 200 (95% CI 152–221)" if c.P else "about 200 (95% interval 152–221)"
    c.text((x0 + k * HI + 16, mid), est, vf, anchor="lm")
    bx = x0 + k * BAR
    for yy in range(int(by - 16), int(by + bh + 24), 22):        # dashed line at the bar
        c.d.line(c._p((bx, yy, bx, yy + 12)), fill=INK, width=3 * S)
    note = ("Dashed line: my bar of 200. Preliminary: 9 of the 25 judgements "
            "are AI drafts I haven’t reviewed yet")
    if c.P:
        c.block(c.bwrap(note, nf, 900), nf, by + bh + 150, gap=1.35)
    else:
        c.text((x0, by + bh + 70), note, nf, anchor="lm")


STEPS = ("Review the last 9 judgements", "Time a 10-span audit", "Take both pilots to Prof. Brown")
TAKEAWAY = "Takeaway: test a direction with small pilots whose rules are fixed in advance"


def next_card(c, beat):
    """B07: three numbered next steps and the takeaway."""
    nf, sf, tf = font(SERIF, 72), font(SERIF_REG, 48), font(SERIF, 50)
    if c.P:
        c.head(beat["on_screen_text"], 220)
        for i, s in enumerate(STEPS):
            cy = 470 + i * 300
            c.box(540, cy, 900, 240)
            c.text((170, cy), str(i + 1), nf)
            c.block(c.bwrap(s, sf, 640), sf, cy, cx=600)
        c.box(540, 1580, 900, 280, c.bwrap(TAKEAWAY, tf, 800), tf, fill=TINT["orange"])
    else:
        c.head(beat["on_screen_text"], 130)
        for i, s in enumerate(STEPS):
            cx = 400 + i * 560
            c.box(cx, 430, 500, 300)
            c.text((cx, 340), str(i + 1), nf)
            c.block(c.bwrap(s, sf, 420), sf, 470, cx=cx)
        c.box(960, 800, 1500, 150, c.bwrap(TAKEAWAY, tf, 1400), tf, fill=TINT["orange"])


CARDS = {"B00": title_card, "B01": project_card, "B02": grayzone_card, "B03": rule_card,
         "B04": review_card, "B05": eprime_card, "B06": funnel_card, "B07": next_card}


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
