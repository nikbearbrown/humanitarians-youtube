"""scenes.py — Manim scenes for why-more-data-doesnt-always-mean-a-better-model (cli-explainer).
8 Manim beats (B01, B04, B05, B06, B09, B10, B11, B12); the other 7 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent marks the
model that memorises (the unlimited tree), its misses on new patients, and the noise.
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every number, every patient point and both fitted curves on screen are read at render
time from the real script output in `py/*.out` (data, fit_bmi, more_data). Quotes are constants
below, each traced in FACTCHECK.md.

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
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-30-why-more-data-doesnt-always-mean-a-better-model")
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
N_PAT, N_MEAS = int(_d["patients"]), int(_d["measurements"])
Y_LO, Y_HI = (float(v) for v in _d["score range"].split())
assert (N_PAT, N_MEAS, Y_LO, Y_HI) == (442, 10, 25.0, 346.0)

# fit_bmi.out: scores, curves (200 BMI values, 18 → 42.2), and every point
_fb = out_text("fit_bmi.out")
N_TR, N_TE = (int(v) for v in re.match(r"train (\d+) held back (\d+)", _fb).groups())
PIC = {}
for m in re.finditer(r"^(.+?): train miss ([\d.]+) \| new-patient miss ([\d.]+)\n  curve (.+)$", _fb, re.M):
    PIC[m.group(1)] = {"tr": float(m.group(2)), "te": float(m.group(3)),
                       "curve": [float(v) for v in m.group(4).split()]}
GRID = [18 + (42.2 - 18) * i / 199 for i in range(200)]


def _pts(tag):
    line = re.search(rf"^{tag} (.+)$", _fb, re.M).group(1)
    return [tuple(float(v) for v in p.split(",")) for p in line.split()]


TRAIN_PTS, TEST_PTS = _pts("train points"), _pts("held-back points")
SAME_BMI = 27.0
SAME = sorted([s for b, s in TRAIN_PTS if b == SAME_BMI], reverse=True)
LINE, TREE, TREE3 = PIC["straight line"], PIC["tree, no limit"], PIC["tree, 3 levels"]
assert (N_TR, N_TE) == (30, 412) and len(TRAIN_PTS) == 30 and len(TEST_PTS) == 412
assert (LINE["tr"], LINE["te"], TREE["tr"], TREE["te"]) == (53.0, 52.1, 10.7, 70.5)
assert sorted(SAME) == [67.0, 109.0, 277.0] and all(len(v["curve"]) == 200 for v in PIC.values())

# more_data.out: the single split (seed 6) and the medians of 50 splits
_md = out_text("more_data.out")
ONE, MED = {}, {}
for m in re.finditer(r"^(\d+) patients \| (.+?): train ([\d.]+) \| new ([\d.]+)$", _md, re.M):
    ONE[(int(m.group(1)), m.group(2))] = (float(m.group(3)), float(m.group(4)))
for m in re.finditer(r"^median of 50 \| (\d+) \| (.+?): train ([\d.]+) \| new ([\d.]+)$", _md, re.M):
    MED[(int(m.group(1)), m.group(2))] = (float(m.group(3)), float(m.group(4)))
SIZES = [30, 100, 300]
L_, T_, T3 = "straight line", "tree, no limit", "tree, 3 levels"
assert ONE[(30, T_)] == (0.0, 71.4)
assert [MED[(n, T_)] for n in SIZES] == [(0.0, 65.8), (0.0, 63.6), (0.0, 63.4)]
assert [MED[(n, L_)][1] for n in SIZES] == [55.1, 46.3, 44.6]
assert [MED[(n, T3)][1] for n in SIZES] == [61.7, 54.0, 50.2]
assert MED[(300, T_)][1] > MED[(30, L_)][1]          # the catch

# quotes (FACTCHECK.md S2, S3, S4)
ISLR = "picking up some patterns that are just caused by random chance"
SKL_CV = "would have a perfect score but would fail to predict anything useful on yet-unseen data"
SKL_TREE = "setting the maximum depth of the tree [is] necessary to avoid this problem"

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
SAME_ORDER = [s for b, s in TRAIN_PTS if b == SAME_BMI]          # as listed: 277, 67, 109


def left(m, y, x=LX):
    """Place m with its left edge at x and its centre at height y."""
    return m.move_to([0, y, 0]).align_to([x, 0, 0], LEFT)


class Plot:
    """BMI (18–42.2) across, progression score (0–350) up, inside a box on screen."""

    def __init__(self, x0, x1, y0, y1):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1

    def p(self, bmi, score):
        return [self.x0 + (bmi - 18) / (42.2 - 18) * (self.x1 - self.x0),
                self.y0 + score / 350 * (self.y1 - self.y0), 0]

    def axes(self, size=18):
        g = VGroup(Line([self.x0, self.y0, 0], [self.x1, self.y0, 0], color=SEC, stroke_width=2),
                   Line([self.x0, self.y0, 0], [self.x0, self.y1, 0], color=SEC, stroke_width=2))
        for b in (20, 25, 30, 35, 40):
            g.add(stext(str(b), size, SEC).move_to(self.p(b, 0)).shift(DOWN * 0.22))
        for s in (100, 200, 300):
            g.add(stext(str(s), size, SEC).next_to(self.p(18, s), LEFT, buff=0.1))
        g.add(stext("BMI", size, SEC, weight="BOLD").next_to(self.p(42.2, 0), RIGHT, buff=0.15))
        g.add(stext("progression score", size, SEC, weight="BOLD").next_to(self.p(18, 350), UP, buff=0.12).align_to(
            Point(self.p(18, 0)), LEFT))
        return g

    def dots(self, pts, r, color):
        return VGroup(*[Dot(self.p(b, s), radius=r, color=color) for b, s in pts])

    def curve(self, ys, color, w):
        pts = [self.p(b, min(max(s, 0), 350)) for b, s in zip(GRID, ys)]
        return VMobject(stroke_color=color, stroke_width=w).set_points_as_corners(pts)


def card(title, a, b, color, w=3.9):
    """'learned from → new' score card for one model."""
    t = Text(title, color=color, font_size=28, weight="BOLD")
    r1 = VGroup(stext("on the 30 it learned from", 20, SEC), Text(f"{a:.1f}", color=INK, font_size=34, weight="BOLD"))
    r2 = VGroup(stext(f"on {N_TE} new patients", 20, SEC), Text(f"{b:.1f}", color=color, font_size=34, weight="BOLD"))
    for r in (r1, r2):
        r.arrange(RIGHT, buff=0.3)
    g = VGroup(t, r1, r2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    return g


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_PerfectThenWrong(Scene):
    """PROBLEM — perfect on the 30 it learned from, 71.4 off on new patients."""

    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("data.out", "SCIKIT-LEARN DIABETES DATA · EFRON ET AL. 2004"))
        head = left(Text(f"{N_PAT} real patients · {N_MEAS} measurements · score {Y_LO:.0f}–{Y_HI:.0f} a year later",
                         color=INK, font_size=30, weight="BOLD"), 2.15)
        c.run(FadeIn(head), rt=0.6)
        tr, te = ONE[(30, T_)]

        def big(label, value, color, x):
            g = VGroup(stext(label, 26, SEC), Text("average miss", color=SEC, font_size=24),
                       Text(f"{value:.1f}", color=color, font_size=96, weight="BOLD")).arrange(DOWN, buff=0.12)
            frame = SurroundingRectangle(g, color=color, stroke_width=4, buff=0.3, corner_radius=0.1)
            return VGroup(frame, g).move_to([x, 0.0, 0])

        a = big("on the 30 patients it learned from", tr, INK, -3.0)
        b = big(f"on {N_TE} patients it hasn't seen", te, TERRACOTTA, 3.0)
        note = left(stext("one model (a tree with no limit), all ten measurements", 22, SEC), -2.55)
        c.until("predicts their scores perfectly")
        c.run(Create(a[0]), FadeIn(a[1]), rt=0.6)
        c.until("On patients it hasn't seen")
        c.run(Create(b[0]), FadeIn(b[1]), FadeIn(note), rt=0.6)
        c.pad()


# ── B04 — OUTPUT, cycle 1: the real picture ───────────────────────────────────

class B04_ThePicture(Scene):
    """OUTPUT, cycle 1 — the real fitted line and staircase over 30 patients; then the 412 held back."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("fit_bmi.out", "REAL FITS · BMI ONLY · 30 TO LEARN FROM"))
        P = Plot(-5.3, 0.9, -2.6, 2.1)
        ax = P.axes()
        tr = P.dots(TRAIN_PTS, 0.07, INK)
        te = P.dots(TEST_PTS, 0.03, SEC)
        line = P.curve(LINE["curve"], INK, 5)
        stair = P.curve(TREE["curve"], TERRACOTTA, 4)
        c.run(Create(ax[:2]), FadeIn(ax[2:]), FadeIn(tr), rt=0.8)
        c.until("The line follows the trend")
        c.run(Create(line), rt=0.7)
        c.until("the unlimited tree is a staircase")
        c.run(Create(stair), rt=1.0)

        l = card("straight line", LINE["tr"], LINE["te"], INK)
        t = card("tree, no limit", TREE["tr"], TREE["te"], TERRACOTTA)
        VGroup(l, t).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([0, 0.1, 0]).align_to([1.8, 0, 0], LEFT)
        c.until("On its own thirty patients")
        c.run(FadeIn(l[0]), FadeIn(l[1]), FadeIn(t[0]), FadeIn(t[1]), rt=0.6)
        c.until("On four hundred twelve new patients")
        c.run(FadeIn(te, lag_ratio=0.002), rt=0.8)
        c.run(FadeIn(l[2]), FadeIn(t[2]), rt=0.5)
        key = left(stext(f"● the {N_TR} it learned from   · the {N_TE} held back", 20, SEC), -3.2, -5.3)
        c.run(FadeIn(key), rt=0.3)
        c.pad()


# ── B05 — noise ───────────────────────────────────────────────────────────────

class B05_Noise(Scene):
    """Same BMI (27.0), scores 277 · 67 · 109: noise. A flexible model learns it as a rule."""

    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("fit_bmi.out", "THREE REAL PATIENTS"))
        P = Plot(-5.3, 0.4, -2.6, 2.1)
        ax = P.axes()
        tr = P.dots(TRAIN_PTS, 0.07, INK)
        stair = P.curve(TREE["curve"], TERRACOTTA, 3)
        c.run(Create(ax[:2]), FadeIn(ax[2:]), FadeIn(tr), FadeIn(stair), rt=0.8)

        c.until("exactly the same BMI")
        rings = VGroup(*[Circle(radius=0.17, color=TERRACOTTA, stroke_width=4).move_to(P.p(SAME_BMI, s))
                         for s in SAME_ORDER])
        labs = VGroup(*[Text(f"{s:.0f}", color=TERRACOTTA, font_size=26, weight="BOLD").next_to(r, RIGHT, buff=0.1)
                        for s, r in zip(SAME_ORDER, rings)])
        c.run(Create(rings), rt=0.5)
        c.until("scores of two hundred")
        c.run(FadeIn(labs), rt=0.5)
        same = left(Text(f"same BMI ({SAME_BMI:.1f}): " + " · ".join(f"{s:.0f}" for s in SAME_ORDER),
                         color=INK, font_size=25, weight="BOLD"), 1.7, 1.1)
        c.run(FadeIn(same), rt=0.4)

        c.until("BMI can't explain that")
        n1 = left(Text("BMI can't explain that: noise", color=TERRACOTTA, font_size=25, weight="BOLD"), 0.85, 1.1)
        c.run(FadeIn(n1), rt=0.4)
        c.until("A flexible enough model")
        n2 = left(VGroup(stext("a flexible model learns the noise as a rule;", 20, INK),
                         stext("new patients don't follow it", 20, INK)).arrange(DOWN, buff=0.06, aligned_edge=LEFT), -0.15, 1.1)
        c.run(FadeIn(n2), rt=0.5)
        c.until("That's overfitting")
        q = VGroup(Text("That's overfitting.", color=INK, font_size=36, weight="BOLD"),
                   itext("“…picking up some patterns that are", 20, INK),
                   itext("just caused by random chance”", 20, INK),
                   chip("ISLR (James et al.), p. 32")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        left(q, -1.65, 1.1)
        c.run(FadeIn(q), rt=0.5)
        c.pad()


# ── B06 — the honest test ─────────────────────────────────────────────────────

class B06_HonestTest(Scene):
    """The honest test: patients the model never saw. Training score = memory."""

    def construct(self):
        c = Clock(self, "B06")
        self.add(receipt("fit_bmi.out", "TWO PILES OF PATIENTS"))

        def pile(n, cols, color, title, sub, x):
            dots = VGroup(*[Dot(radius=0.045, color=color) for _ in range(n)])
            dots.arrange_in_grid(cols=cols, buff=0.07)
            frame = SurroundingRectangle(dots, color=color, stroke_width=3, buff=0.2, corner_radius=0.08)
            t = VGroup(Text(title, color=color, font_size=28, weight="BOLD"), stext(sub, 22, color)).arrange(DOWN, buff=0.08)
            t.next_to(frame, UP, buff=0.2)
            return VGroup(frame, dots, t).move_to([x, 0.35, 0])

        a = pile(N_TR, 6, INK, f"the {N_TR} it learned from", "scoring here measures memory", -3.7)
        b = pile(N_TE, 28, TERRACOTTA, f"the {N_TE} it never saw", "scoring here measures skill", 2.4)
        c.run(Create(a[0]), FadeIn(a[1:]), rt=0.6)
        c.until("the only honest test")
        c.run(Create(b[0]), FadeIn(b[1:]), rt=0.6)
        c.until("A score on its own")
        q = VGroup(itext(f"“…{SKL_CV}.”", 22, INK), chip("scikit-learn User Guide, 3.1")).arrange(
            DOWN, buff=0.1, aligned_edge=LEFT)
        left(q, -2.7)
        c.run(FadeIn(q), rt=0.5)
        c.pad()


# ── B09 — OUTPUT, cycle 2: more data ──────────────────────────────────────────

class B09_MoreData(Scene):
    """OUTPUT, cycle 2 — medians of 50 splits at 30 / 100 / 300 patients."""

    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("more_data.out", "ALL TEN MEASUREMENTS · MIDDLE OF 50 SPLITS"))
        X0, W, VMAX = -2.2, 6.2, 70.0
        ys = {30: 1.3, 100: -0.1, 300: -1.5}
        hdr = VGroup(stext("patients to learn from", 22, SEC, weight="BOLD").move_to([0, 2.3, 0]).align_to([LX, 0, 0], LEFT),
                     stext("average miss on new patients", 22, SEC, weight="BOLD").move_to([0, 2.3, 0]).align_to([X0, 0, 0], LEFT))
        rows = {}
        for n, y in ys.items():
            lab = Text(str(n), color=INK, font_size=40, weight="BOLD").move_to([0, y, 0]).align_to([LX, 0, 0], LEFT)
            tz = stext(f"tree on its own patients: {MED[(n, T_)][0]:.1f}", 20, SEC).move_to([0, y + 0.02, 0]).align_to([-4.85, 0, 0], LEFT)
            tb = bar(MED[(n, T_)][1], VMAX, W, TERRACOTTA, h=0.3).move_to([0, y + 0.22, 0]).align_to([X0, 0, 0], LEFT)
            tn = Text(f"{MED[(n, T_)][1]:.1f}  tree", color=TERRACOTTA, font_size=24, weight="BOLD").next_to(tb, RIGHT, buff=0.15)
            lb = bar(MED[(n, L_)][1], VMAX, W, INK, h=0.3).move_to([0, y - 0.22, 0]).align_to([X0, 0, 0], LEFT)
            ln = Text(f"{MED[(n, L_)][1]:.1f}  line", color=INK, font_size=24, weight="BOLD").next_to(lb, RIGHT, buff=0.15)
            tz.next_to(lab, DOWN, buff=0.08).align_to(lab, LEFT)
            rows[n] = (lab, tz, tb, tn, lb, ln)
        c.run(FadeIn(hdr), *[FadeIn(r[0]) for r in rows.values()], rt=0.6)
        c.until("perfect on its own patients")
        c.run(*[FadeIn(r[1]) for r in rows.values()], rt=0.5)
        c.until("On new patients")
        c.run(*[GrowFromEdge(r[2], LEFT) for r in rows.values()], *[FadeIn(r[3]) for r in rows.values()], rt=0.8)
        c.until("The straight line")
        c.run(*[GrowFromEdge(r[4], LEFT) for r in rows.values()], *[FadeIn(r[5]) for r in rows.values()], rt=0.8)
        c.pad()


# ── B10 — the catch ───────────────────────────────────────────────────────────

class B10_TheCatch(Scene):
    """Ten times the data: about 2 points better, and still worse than the line with 30."""

    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("more_data.out", "MIDDLE OF 50 SPLITS"))
        a, b = MED[(30, T_)][1], MED[(300, T_)][1]
        l30 = MED[(30, L_)][1]
        s1 = left(VGroup(Text("tree, no limit: 30 → 300 patients", color=INK, font_size=32, weight="BOLD"),
                         Text(f"{a:.1f}  →  {b:.1f}", color=TERRACOTTA, font_size=60, font=MONO, weight="BOLD"),
                         stext(f"ten times the data: {a - b:.1f} points better", 26, INK)
                         ).arrange(DOWN, buff=0.15, aligned_edge=LEFT), 1.25)
        c.until("Ten times the data")
        c.run(FadeIn(s1), rt=0.6)
        s2 = left(VGroup(Text(f"tree with 300 patients: {b:.1f}", color=TERRACOTTA, font_size=34, weight="BOLD"),
                         Text(f"straight line with 30: {l30:.1f}", color=INK, font_size=34, weight="BOLD")
                         ).arrange(DOWN, buff=0.12, aligned_edge=LEFT), -1.45)
        st = stamp("still worse", 30, -4).next_to(s2, RIGHT, buff=0.6)
        c.until("and it still missed")
        c.run(FadeIn(s2), rt=0.5)
        c.run(FadeIn(st, scale=1.2), rt=0.4)
        c.pad()


# ── B11 — why, and the fix ────────────────────────────────────────────────────

class B11_TheFix(Scene):
    """The line's gap closes with data; the unlimited tree's doesn't. Limit the tree: 50.2."""

    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("more_data.out", "GAP: OWN PATIENTS VS NEW PATIENTS"))
        W, VMAX = 3.6, 70.0

        def gap(name, n, color, y, x):
            trv, tev = MED[(n, name)]
            t = stext(f"{name}, {n} patients", 22, color, weight="BOLD")
            b1 = bar(max(trv, 0.4), VMAX, W, SEC, h=0.26)
            n1 = stext(f"own {trv:.1f}", 20, SEC).next_to(b1, RIGHT, buff=0.1)
            b2 = bar(tev, VMAX, W, color, h=0.26)
            n2 = stext(f"new {tev:.1f}", 20, color, weight="BOLD").next_to(b2, RIGHT, buff=0.1)
            g = VGroup(t, VGroup(b1, n1), VGroup(b2, n2)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            return left(g, y, x)

        lg = VGroup(gap(L_, 30, INK, 1.55, LX), gap(L_, 300, INK, 0.15, LX))
        tg = VGroup(gap(T_, 30, TERRACOTTA, 1.55, 0.5), gap(T_, 300, TERRACOTTA, 0.15, 0.5))
        c.until("The line can't memorize")
        c.run(FadeIn(lg), rt=0.7)
        c.until("The unlimited tree memorizes")
        c.run(FadeIn(tg), rt=0.7)
        c.until("The fix is to limit it")
        f = left(VGroup(Text("the fix: limit it to 3 levels  →  " + " → ".join(f"{MED[(n, T3)][1]:.1f}" for n in SIZES),
                             color=INK, font_size=30, weight="BOLD"),
                        VGroup(itext(f"“…{SKL_TREE}”", 20, INK), chip("scikit-learn User Guide, 1.10")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
                        ).arrange(DOWN, buff=0.15, aligned_edge=LEFT), -2.1)
        c.run(FadeIn(f), rt=0.6)
        c.pad()


# ── B12 — SUMMARY ─────────────────────────────────────────────────────────────

class B12_JudgeOnNew(Scene):
    """SUMMARY — three lines."""

    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("more_data.out", "WHAT TO TAKE AWAY"))
        l1 = left(Text("Judge a model on data it hasn't seen.", color=INK, font_size=40, weight="BOLD"), 1.5)
        l2 = left(Text("More data helps a model that has to find the pattern.", color=INK, font_size=32), 0.2)
        l3 = left(Text("A model that can memorize everything mostly memorizes more.", color=TERRACOTTA, font_size=32,
                       weight="BOLD"), -0.75)
        ev = left(stext(f"line {MED[(30, L_)][1]:.1f} → {MED[(300, L_)][1]:.1f} · unlimited tree "
                        f"{MED[(30, T_)][1]:.1f} → {MED[(300, T_)][1]:.1f} (30 → 300 patients)", 22, SEC), -1.75)
        c.until("So judge a model")
        c.run(FadeIn(l1), rt=0.5)
        c.until("More data helps")
        c.run(FadeIn(l2), rt=0.5)
        c.until("A model that can memorize")
        c.run(FadeIn(l3), FadeIn(ev), rt=0.5)
        ul = Line(l1.get_corner(DL) + DOWN * 0.1, l1.get_corner(DR) + DOWN * 0.1, color=INK, stroke_width=3)
        c.run(Create(ul), rt=0.3)
        c.pad()
