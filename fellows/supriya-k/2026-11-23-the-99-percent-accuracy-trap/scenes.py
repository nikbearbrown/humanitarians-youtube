"""scenes.py — Manim scenes for the-99-percent-accuracy-trap (cli-explainer).
8 Manim beats (B01, B04, B05, B06, B09, B10, B11, B12); the other 7 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent marks the
fraud: the rare cases, every missed fraud, and every failure stamp.
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every count and percentage on screen is read at render time from the real script
output in `py/*.out` (data, baseline, model). Quotes are constants below, each traced in FACTCHECK.md.

Every scene carries the "Supriya" corner handle (PM requirement 4 / LOGO LAW).

TIMING: DUR is read from beat_sheet.json — `actual_duration_s` once audio exists,
`estimated_duration_s` before. Narration cues are placed by the cue phrase's word
position in that beat's narration_text, scaled to DUR, so regenerated audio
re-times the scenes without hand edits. Never hand-trim an mp4.
"""
from manim import *
from pathlib import Path
import json
import re

# The reel folder holds the data (py/) and the timing (beat_sheet.json). run.sh's Gate A/W
# pre-flights execute an ISOLATED COPY of scenes.py in a temp dir, so fall back to the
# reel's real location for those.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-23-the-99-percent-accuracy-trap")
HERE = Path(__file__).resolve().parent
if not (HERE / "py").is_dir():
    HERE = _REEL
CREAM = "#FAF9F5"; INK = "#3D3929"; TERRACOTTA = "#D97757"
SEC = "#6B6357"; RULE_C = "#D9D4C7"; PALE = "#E8E3D6"
MONO = "PT Mono"

# ── data: the real outputs ────────────────────────────────────────────────────


def out_text(name):
    return (HERE / "py" / name).read_text().strip()


_d = dict(l.split(": ", 1) for l in out_text("data.out").splitlines())
N_ALL, N_FRAUD = int(_d["transactions"]), int(_d["fraud"])
SHARE = _d["fraud share"]                          # "0.173%"
N_TEST, N_TEST_FRAUD = int(_d["test transactions"]), int(_d["test fraud"])
assert (N_ALL, N_FRAUD, N_TEST, N_TEST_FRAUD) == (284807, 492, 85443, 148)

_ROW = re.compile(r"^(.*?): accuracy ([\d.]+)% \| recall ([\d.]+)% \| precision (.*)\n"
                  r"  caught (\d+) of (\d+) fraud; missed (\d+); (\d+) false alarms; (\d+) legit passed$", re.M)


def _runs(name):
    out = []
    for m in _ROW.finditer(out_text(name)):
        pr = m.group(4)
        out.append({"name": m.group(1), "acc": float(m.group(2)), "rec": float(m.group(3)),
                    "prec": None if pr.startswith("undefined") else float(pr.rstrip("%")),
                    "TP": int(m.group(5)), "of": int(m.group(6)), "FN": int(m.group(7)),
                    "FP": int(m.group(8)), "TN": int(m.group(9))})
    return out


BASE = _runs("baseline.out")[0]
CUTS = _runs("model.out")
for r in CUTS:
    r["cut"] = float(r["name"].split()[-1])
assert BASE["acc"] == 99.83 and BASE["TP"] == 0 and BASE["FN"] == 148 and BASE["prec"] is None
assert BASE["TN"] == 85295 and BASE["FP"] == 0
assert [r["cut"] for r in CUTS] == [0.9, 0.5, 0.1, 0.01]
assert [r["TP"] for r in CUTS] == [70, 89, 114, 124] and [r["FP"] for r in CUTS] == [7, 11, 30, 178]
assert [r["acc"] for r in CUTS] == [99.90, 99.92, 99.93, 99.76]
BEST = CUTS[-1]                                    # catches the most fraud …
assert BEST["acc"] < BASE["acc"]                   # … at lower accuracy than catching none

# quotes (FACTCHECK.md S2, S3)
GOOGLE = "would score 99% on accuracy, despite being useless"
ULB = "an artifact of the class imbalance"
INVERSE = "precision and recall often show an inverse relationship"


def pct(x, d=0):
    return f"{x:.{d}f}%"

# ── timing: from the beat sheet ───────────────────────────────────────────────

BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}


def dur(bid):
    b = BEATS[bid]
    return float(b.get("actual_duration_s") or b["estimated_duration_s"])


def _w(s):
    return s.strip(".,:;?!\"'").lower()


def cue(bid, phrase):
    """Seconds into the beat where `phrase` starts, by word position in the narration."""
    words = BEATS[bid]["narration_text"].split()
    target = phrase.split()
    for i in range(len(words) - len(target) + 1):
        if [_w(w) for w in words[i:i + len(target)]] == [_w(t) for t in target]:
            return dur(bid) * i / len(words)
    raise ValueError(f"{bid}: cue phrase not in narration: {phrase!r}")


class Clock:
    """A beat's running clock. Scenes stay plain `(Scene)` subclasses — run.sh finds them
    by regex on the class line — and each opens with `c = Clock(self, "B0X")`."""

    def __init__(self, scene, bid):
        self.s, self.bid, self.t = scene, bid, 0.0
        self.DUR = dur(bid)
        scene.camera.background_color = CREAM
        handle(scene)

    def run(self, *anims, rt=0.6):
        self.s.play(*anims, run_time=rt); self.t += rt

    def until(self, phrase):
        at = cue(self.bid, phrase)
        if at > self.t:
            self.s.wait(at - self.t); self.t = at

    def pad(self):
        self.s.wait(max(0.4, self.DUR - self.t - 0.2))


def handle(scene):
    """Visible author handle, lower-right inside the safe area, on from frame 0."""
    h = Text("Supriya", color=SEC, font_size=26, weight="BOLD").set_opacity(0.8)
    h.to_corner(DR, buff=0.9)
    scene.add(h)
    return h


# ── shared visuals ────────────────────────────────────────────────────────────

_REAL_MANIM = getattr(Text, "__module__", "").startswith("manim.mobject")


def stext(s, size, color=SEC, **kw):
    """Small upright Text built at 3× and scaled down (Pango mis-spaces small Text at 4K).
    Gate A's stand-in Manim has a no-op scale(), so it gets the true size directly."""
    if not _REAL_MANIM:
        return Text(s, color=color, font_size=size, **kw)
    return Text(s, color=color, font_size=size * 3, **kw).scale(1 / 3)


def itext(s, size, color=SEC):
    """Italic Text built at 3× and scaled down (same Pango issue, italics worst)."""
    if not _REAL_MANIM:
        return Text(s, color=color, font_size=size, slant="ITALIC")
    return Text(s, color=color, font_size=size * 3, slant="ITALIC").scale(1 / 3)


def title(s, sub=None):
    t = Text(s, color=INK, font_size=40, weight="BOLD").move_to([0, 2.95, 0])
    if sub is None:
        return VGroup(t)
    return VGroup(t, stext(sub, 22, SEC, font=MONO).next_to(t, DOWN, buff=0.16))


def stamp(word, size=36, angle=5):
    t = Text(word, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=5, buff=0.13, corner_radius=0.08)
    return VGroup(b, t).rotate(angle * DEGREES)


def chip(s, size=20):
    t = stext(s, size, TERRACOTTA, font=MONO, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=3, buff=0.1, corner_radius=0.06)
    return VGroup(b, t)


def receipt(fname, label):
    f = stext(fname, 24, SEC, font=MONO)
    return VGroup(f, chip(label)).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.9)


def bar(value, vmax, width, color, h=0.42):
    return Rectangle(width=max(0.04, width * value / vmax), height=h, stroke_width=0,
                     fill_color=color, fill_opacity=1)




def tile(s, size=40, fill=PALE, color=INK, pad=0.16):
    t = Text(s, color=color, font_size=size, font=MONO, weight="BOLD")
    ref = Text("bdy", font_size=size, font=MONO, weight="BOLD").height
    b = RoundedRectangle(width=max(t.width + 2 * pad, 0.55), height=ref + 2 * pad + 0.1,
                         corner_radius=0.1, stroke_color=INK, stroke_width=3,
                         fill_color=fill, fill_opacity=0)
    t.move_to(b)
    return VGroup(b, t)


def tiles(parts, size=40, buff=0.14):
    return VGroup(*[tile(p.replace(" ", "␣"), size) for p in parts]).arrange(RIGHT, buff=buff)



LX = -6.0   # left text edge


def left(m, y, x=LX):
    """Place m with its left edge at x and its centre at height y."""
    return m.move_to([0, y, 0]).align_to([x, 0, 0], LEFT)


def box(label, value, color=INK, w=3.6, h=1.35):
    """One box of the four: a label and its count, outline only."""
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, stroke_width=4,
                         fill_opacity=0)
    v = Text(f"{value:,}", color=color, font_size=46, weight="BOLD")
    l = stext(label, 22, color)
    VGroup(v, l).arrange(DOWN, buff=0.1).move_to(r)
    return VGroup(r, v, l)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_NeverSaysFraud(Scene):
    """PROBLEM — 284,807 real transactions, 492 fraud; a model that never says fraud is 99.83% accurate."""

    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("data.out", "ULB / WORLDLINE · REAL CARD TRANSACTIONS · SEPT 2013"))
        head = left(VGroup(Text(f"{N_ALL:,} transactions", color=INK, font_size=36, weight="BOLD"),
                           Text(f"{N_FRAUD} fraud", color=TERRACOTTA, font_size=36, weight="BOLD")
                           ).arrange(RIGHT, buff=0.5), 2.15)
        c.run(FadeIn(head[0]), rt=0.5)

        # 600 squares, each about N_ALL/600 transactions; fraud is about one square of them
        cols, rows, s, g = 50, 12, 0.17, 0.06
        n = cols * rows
        n_fraud = max(1, round(n * N_FRAUD / N_ALL))
        grid = VGroup(*[Square(s, stroke_color=SEC, stroke_width=1.5, fill_opacity=0) for _ in range(n)])
        grid.arrange_in_grid(rows=rows, cols=cols, buff=g).move_to([0, 0.45, 0])
        for sq in grid[-n_fraud:]:
            sq.set_fill(TERRACOTTA, opacity=1).set_stroke(TERRACOTTA, width=1.5)
        key = left(stext(f"each square ≈ {N_ALL // n:,} transactions · fraud ≈ {n_fraud} square "
                         f"(about {SHARE[:4]}%)", 22, SEC), -1.25)
        c.until("four hundred ninety-two")
        c.run(FadeIn(head[1]), FadeIn(grid, lag_ratio=0.002), rt=1.0)
        c.run(FadeIn(key), rt=0.3)

        c.until("A model that never says fraud")
        m = left(Text("a model that never says fraud:", color=INK, font_size=32), -2.05)
        acc = Text(f"{BASE['acc']}% accurate", color=INK, font_size=48, weight="BOLD").next_to(m, RIGHT, buff=0.4)
        c.run(FadeIn(m), rt=0.4)
        c.until("ninety-nine point eight three")
        c.run(FadeIn(acc, scale=1.2), rt=0.5)
        ul = Line(acc.get_corner(DL) + DOWN * 0.1, acc.get_corner(DR) + DOWN * 0.1, color=INK, stroke_width=4)
        c.run(Create(ul), rt=0.3)
        c.until("It catches none")
        st = stamp(f"caught {BASE['TP']} of {BASE['of']}", 32, -4)
        st.move_to([0, -2.95, 0]).align_to([LX + 0.3, 0, 0], LEFT)
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.pad()


# ── B04 — OUTPUT, cycle 1: the four boxes ─────────────────────────────────────

class B04_FourBoxes(Scene):
    """OUTPUT, cycle 1 — the confusion matrix: 85,295 passed · 0 false alarms · 0 caught · 148 missed."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("baseline.out", f"TEST SET: {N_TEST:,} TRANSACTIONS · {N_TEST_FRAUD} FRAUD"))
        X1, X2, Y1, Y2 = -0.2, 3.6, 1.0, -0.6
        tl = box("legit, passed", BASE["TN"]).move_to([X1, Y1, 0])
        tr = box("false alarms", BASE["FP"]).move_to([X2, Y1, 0])
        bl = box("fraud, missed", BASE["FN"], TERRACOTTA).move_to([X1, Y2, 0])
        br = box("fraud, caught", BASE["TP"]).move_to([X2, Y2, 0])
        h1 = stext("model said: legit", 24, SEC, weight="BOLD").next_to(tl, UP, buff=0.18)
        h2 = stext("model said: fraud", 24, SEC, weight="BOLD").next_to(tr, UP, buff=0.18)
        r1 = Text("really legit", color=SEC, font_size=26, weight="BOLD").move_to([0, Y1, 0]).align_to([LX, 0, 0], LEFT)
        r2 = Text("really fraud", color=TERRACOTTA, font_size=26, weight="BOLD").move_to([0, Y2, 0]).align_to([LX, 0, 0], LEFT)
        lab = stext("the four boxes: a “confusion matrix”", 22, SEC).move_to([0, 2.45, 0]).align_to([LX, 0, 0], LEFT)
        c.run(FadeIn(lab), FadeIn(h1), FadeIn(h2), FadeIn(r1), FadeIn(r2), rt=0.6)
        c.until("Over eighty-five thousand")
        c.run(Create(tl[0]), FadeIn(tl[1:]), rt=0.5)
        c.until("Zero false alarms")
        c.run(Create(tr[0]), FadeIn(tr[1:]), rt=0.4)
        c.until("Zero frauds caught")
        c.run(Create(br[0]), FadeIn(br[1:]), rt=0.4)
        c.until("And a hundred forty-eight")
        c.run(Create(bl[0]), FadeIn(bl[1:]), rt=0.5)
        st = stamp("every one let through", 30, -3).move_to([0, -2.3, 0]).align_to([X1 - 1.8, 0, 0], LEFT)
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.pad()


# ── B05 — why accuracy hides it ───────────────────────────────────────────────

class B05_WhyItHides(Scene):
    """Accuracy = right ÷ all. The legit majority is almost the whole score."""

    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("baseline.out", "THE DO-NOTHING MODEL"))
        f1 = left(Text("accuracy = right answers ÷ all answers", color=INK, font_size=36, weight="BOLD"), 2.1)
        c.run(FadeIn(f1), rt=0.6)
        f2 = left(VGroup(Text(f"({BASE['TN']:,} + {BASE['TP']})", color=INK, font_size=34, font=MONO, weight="BOLD"),
                         Text(f"÷ {N_TEST:,}", color=INK, font_size=34, font=MONO, weight="BOLD"),
                         Text(f"= {BASE['acc']}%", color=INK, font_size=34, font=MONO, weight="BOLD")
                         ).arrange(RIGHT, buff=0.3), 1.15)
        c.until("divided by all answers")
        c.run(FadeIn(f2), rt=0.5)

        c.until("Ninety-nine point eight percent")
        W, X0, Y = 11.0, LX, 0.0
        legit = bar(BASE["TN"], N_TEST, W, INK, h=0.55).move_to([0, Y, 0]).align_to([X0, 0, 0], LEFT)
        ll = stext(f"the score: {BASE['TN']:,} legit passed, out of {N_TEST:,} — almost all of it", 22, INK)
        ll.next_to(legit, DOWN, buff=0.15).align_to(legit, LEFT)
        c.run(GrowFromEdge(legit, LEFT), FadeIn(ll), rt=0.6)
        fr = stext(f"all {BASE['FN']} frauds, missed: just {BASE['FN'] / N_TEST:.2%} of the answers", 24, TERRACOTTA,
                   weight="BOLD")
        left(fr, -1.15)
        c.until("so getting those right")
        c.run(FadeIn(fr), rt=0.4)
        ul = Line(fr.get_corner(DL) + DOWN * 0.08, fr.get_corner(DR) + DOWN * 0.08, color=TERRACOTTA, stroke_width=3)
        c.run(Create(ul), rt=0.3)

        c.until("Accuracy never asks")
        q = VGroup(itext("“…a model that predicts negative 100% of the time", 22, INK),
                   itext(f"{GOOGLE}.”", 22, INK),
                   chip("Google, Machine Learning Crash Course")).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        left(q, -2.45)
        c.run(FadeIn(q), rt=0.5)
        c.pad()


# ── B06 — the two questions ───────────────────────────────────────────────────

class B06_TwoQuestions(Scene):
    """Recall 0 of 148; precision undefined (no alarms)."""

    def construct(self):
        c = Clock(self, "B06")
        self.add(receipt("baseline.out", "TWO QUESTIONS ACCURACY DOESN'T ASK"))

        def card(name, q, f, res, y, color):
            n = Text(name, color=color, font_size=40, weight="BOLD")
            qq = Text(q, color=INK, font_size=28)
            ff = Text(f, color=INK, font_size=30, font=MONO, weight="BOLD")
            rr = Text(res, color=TERRACOTTA, font_size=34, weight="BOLD")
            g = VGroup(n, qq, VGroup(ff, rr).arrange(RIGHT, buff=0.4)).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            return left(g, y)

        rec = card("Recall", "of the real frauds, how many did it catch?",
                   f"caught ÷ real fraud = {BASE['TP']} ÷ {BASE['of']}", f"= {BASE['rec']:.0f}%", 1.35, INK)
        pre = card("Precision", "of its alarms, how many were real fraud?",
                   f"real fraud ÷ alarms = {BASE['TP']} ÷ {BASE['TP'] + BASE['FP']}", "= undefined (no alarms)",
                   -1.45, INK)
        c.until("Recall")
        c.run(FadeIn(rec[0]), FadeIn(rec[1]), rt=0.5)
        c.until("Zero of a hundred")
        c.run(FadeIn(rec[2]), rt=0.4)
        c.until("Precision")
        c.run(FadeIn(pre[0]), FadeIn(pre[1]), rt=0.5)
        c.until("It raised none")
        c.run(FadeIn(pre[2]), rt=0.4)
        c.pad()


# ── B09 — OUTPUT, cycle 2: four cutoffs ───────────────────────────────────────

class B09_FourCutoffs(Scene):
    """OUTPUT, cycle 2 — four cutoffs: accuracy nearly frozen; caught 70→124; false alarms 7→178."""

    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("model.out", "LOGISTIC REGRESSION · SAME TEST SET"))
        XC, XA, XB, XF = LX, -3.9, -0.9, 3.0          # columns: cutoff, accuracy, caught, false alarms
        WB, WF = 2.6, 2.2
        ys = [1.35, 0.45, -0.45, -1.35]
        heads = VGroup(stext("cutoff", 22, SEC, weight="BOLD").move_to([0, 2.2, 0]).align_to([XC, 0, 0], LEFT),
                       stext("accuracy", 22, SEC, weight="BOLD").move_to([0, 2.2, 0]).align_to([XA, 0, 0], LEFT),
                       stext(f"frauds caught (of {N_TEST_FRAUD})", 22, SEC, weight="BOLD").move_to([0, 2.2, 0]).align_to([XB, 0, 0], LEFT),
                       stext("false alarms", 22, SEC, weight="BOLD").move_to([0, 2.2, 0]).align_to([XF, 0, 0], LEFT))
        rows = []
        for r, y in zip(CUTS, ys):
            cut = Text(f"{r['cut'] * 100:g}%", color=INK, font_size=30, weight="BOLD").move_to([0, y, 0]).align_to([XC, 0, 0], LEFT)
            acc = Text(f"{r['acc']:.2f}%", color=INK, font_size=30, font=MONO, weight="BOLD").move_to([0, y, 0]).align_to([XA, 0, 0], LEFT)
            b1 = bar(r["TP"], N_TEST_FRAUD, WB, INK, h=0.36).move_to([0, y, 0]).align_to([XB, 0, 0], LEFT)
            n1 = Text(str(r["TP"]), color=INK, font_size=28, weight="BOLD").next_to(b1, RIGHT, buff=0.15)
            b2 = bar(r["FP"], CUTS[-1]["FP"], WF, TERRACOTTA, h=0.36).move_to([0, y, 0]).align_to([XF, 0, 0], LEFT)
            n2 = Text(str(r["FP"]), color=TERRACOTTA, font_size=28, weight="BOLD").next_to(b2, RIGHT, buff=0.15)
            rows.append((cut, acc, b1, n1, b2, n2))
        c.run(FadeIn(heads), *[FadeIn(r[0]) for r in rows], rt=0.6)
        c.until("Accuracy barely moves")
        c.run(*[FadeIn(r[1]) for r in rows], rt=0.6)
        frz = stext(f"{min(r['acc'] for r in CUTS):.2f}–{max(r['acc'] for r in CUTS):.2f}%: barely moves", 22,
                    INK, weight="BOLD").move_to([0, -2.2, 0]).align_to([XA, 0, 0], LEFT)
        c.run(FadeIn(frz), rt=0.3)
        c.until("But frauds caught climb")
        c.run(*[GrowFromEdge(r[2], LEFT) for r in rows], *[FadeIn(r[3]) for r in rows], rt=0.8)
        c.until("and false alarms")
        c.run(*[GrowFromEdge(r[4], LEFT) for r in rows], *[FadeIn(r[5]) for r in rows], rt=0.8)
        c.pad()


# ── B10 — the twist ───────────────────────────────────────────────────────────

class B10_TheTwist(Scene):
    """Most fraud caught (124/148) at lower accuracy than catching none (99.76% < 99.83%)."""

    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("model.out + baseline.out", "THE SAME TEST SET"))

        def card(title, r, color, x):
            g = VGroup(Text(title, color=INK, font_size=30, weight="BOLD"),
                       Text(f"accuracy {r['acc']:.2f}%", color=INK, font_size=34, font=MONO, weight="BOLD"),
                       Text(f"caught {r['TP']} of {r['of']}", color=color, font_size=40, weight="BOLD")
                       ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            frame = SurroundingRectangle(g, color=color, stroke_width=4, buff=0.3, corner_radius=0.1)
            return VGroup(frame, g).move_to([x, 0.75, 0])

        a = card("never says fraud", BASE, TERRACOTTA, -3.1)
        b = card(f"real model, cutoff {BEST['cut'] * 100:g}%", BEST, INK, 3.0)
        c.run(Create(a[0]), FadeIn(a[1]), rt=0.6)
        c.until("The setting that catches")
        c.run(Create(b[0]), FadeIn(b[1]), rt=0.6)
        c.until("scores lower accuracy")
        cmp_ = Text(f"{BASE['acc']:.2f}%  >  {BEST['acc']:.2f}%", color=INK, font_size=36, font=MONO,
                    weight="BOLD").move_to([0, -0.85, 0])
        c.run(FadeIn(cmp_), rt=0.5)
        c.until("By accuracy, the useless")
        st = stamp("accuracy ranks this one higher", 28, -3).move_to([0, -1.8, 0]).align_to(a, LEFT)
        q = VGroup(itext(f"“{ULB} of the dataset”", 22, INK), chip("ULB Fraud Detection Handbook"))
        q.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        left(q, -2.85)
        c.run(FadeIn(st, scale=1.2), FadeIn(q), rt=0.6)
        c.pad()


# ── B11 — the trade-off ───────────────────────────────────────────────────────

class B11_TradeOff(Scene):
    """Recall up, precision down across the four cutoffs; the costs decide."""

    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("model.out", "THE SAME FOUR CUTOFFS"))
        X0, W, Y0, H = -4.6, 6.6, -0.75, 2.9          # plot box: x from X0, y from Y0 (0%) to Y0+H (100%)
        xs = [X0 + W * k / 3 for k in range(4)]
        axis = VGroup(Line([X0, Y0, 0], [X0 + W, Y0, 0], color=SEC, stroke_width=2),
                      Line([X0, Y0, 0], [X0, Y0 + H, 0], color=SEC, stroke_width=2))
        ticks = VGroup(*[stext(f"{r['cut'] * 100:g}%", 20, SEC).move_to([x, Y0 - 0.3, 0]) for r, x in zip(CUTS, xs)])
        xl = stext("cutoff (lower = flags more)", 20, SEC).move_to([X0 + W / 2, Y0 - 0.7, 0])
        yl = VGroup(stext("100%", 18, SEC).move_to([X0 - 0.45, Y0 + H, 0]), stext("0%", 18, SEC).move_to([X0 - 0.35, Y0, 0]))

        def series(key, color):
            pts = [[x, Y0 + H * r[key] / 100, 0] for r, x in zip(CUTS, xs)]
            line = VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(pts)
            dots = VGroup(*[Dot(p, radius=0.07, color=color) for p in pts])
            return line, dots, pts

        rl, rd, rp = series("rec", INK)
        pl, pd, pp = series("prec", TERRACOTTA)
        rlab = stext(f"recall: {CUTS[0]['rec']:.0f}% → {CUTS[-1]['rec']:.0f}%", 24, INK, weight="BOLD").next_to(rd[-1], RIGHT, buff=0.25)
        plab = stext(f"precision: {CUTS[0]['prec']:.0f}% → {CUTS[-1]['prec']:.0f}%", 24, TERRACOTTA, weight="BOLD").next_to(pd[-1], RIGHT, buff=0.25)
        c.run(Create(axis), FadeIn(ticks), FadeIn(xl), FadeIn(yl), rt=0.6)
        c.until("Catching more fraud")
        c.run(Create(rl), FadeIn(rd), FadeIn(rlab), rt=0.7)
        c.until("and precision falls")
        c.run(Create(pl), FadeIn(pd), FadeIn(plab), rt=0.7)

        c.until("Which cutoff is right")
        costs = VGroup(Text("missed fraud", color=TERRACOTTA, font_size=30, weight="BOLD"),
                       Text("⇄", color=SEC, font_size=34),
                       Text("blocked honest customer", color=INK, font_size=30, weight="BOLD")).arrange(RIGHT, buff=0.35)
        src = VGroup(itext(f"“{INVERSE}”", 20, INK), chip("Google, ML Crash Course")).arrange(RIGHT, buff=0.3)
        g = VGroup(costs, src).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        left(g, -2.55)
        c.run(FadeIn(g), rt=0.6)
        c.pad()


# ── B12 — SUMMARY ─────────────────────────────────────────────────────────────

class B12_TwoQuestionsAgain(Scene):
    """SUMMARY — for rare events, ask the two questions; accuracy answers neither."""

    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("baseline.out + model.out", "FOR RARE EVENTS"))
        q1 = VGroup(Text("How many of the real cases did it catch?", color=INK, font_size=34, weight="BOLD"),
                    stext("recall = caught ÷ real cases", 24, SEC, font=MONO))
        q2 = VGroup(Text("How many of its alarms were real?", color=INK, font_size=34, weight="BOLD"),
                    stext("precision = real ÷ alarms", 24, SEC, font=MONO))
        for q in (q1, q2):
            q.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        left(q1, 1.6)
        left(q2, 0.1)
        acc = VGroup(Text("Accuracy answers neither.", color=TERRACOTTA, font_size=40, weight="BOLD"),
                     stext(f"never says fraud: {BASE['acc']}% accurate, caught {BASE['TP']} of {BASE['of']}", 24, SEC))
        acc.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        left(acc, -1.85)
        c.until("how many of the real cases")
        c.run(FadeIn(q1), rt=0.5)
        c.until("and how many of its alarms")
        c.run(FadeIn(q2), rt=0.5)
        c.until("Accuracy answers neither")
        c.run(FadeIn(acc, shift=UP * 0.1), rt=0.5)
        c.pad()
