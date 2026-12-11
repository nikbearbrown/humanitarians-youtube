"""
scenes.py: accuracy-not-enough (landscape 16:9) — STEM series 5 of 6

  B02_TheTrap       100 samples, 5 contaminated; "always clean" = 95% accuracy, 0 of 5 caught
  B03_TheMatrix     confusion matrix of a working detector (threshold 1.0): 41/9/154/796
  B04_TheThreshold  score distributions; threshold 1.0 -> 2.5 -> 0.5 with live counts
  B05_ROC           ROC curve from every threshold; AUC; precision at threshold 1.0

Synthetic detector scores (numpy seed 11): 950 clean ~ N(0,1), 50 contaminated ~ N(2,1).
All counts, rates, ROC points and AUC computed here. Safe area x +/-6.3, y +/-3.4.
No text sits on a Line/Arrow/curve.
"""

from manim import *
import numpy as np

PAGE = "#FAF9F5"
INK = "#3D3929"
SOFT = "#7A766A"
SPARK = "#D97757"
FOOTER = "Model evaluation · beyond accuracy"

config.background_color = PAGE

# ---- synthetic detector + genuine metrics ----
_r = np.random.default_rng(11)
NEG = _r.normal(0, 1, 950)
POS = _r.normal(2.0, 1, 50)


def counts(t):
    tp = int((POS >= t).sum())
    fp = int((NEG >= t).sum())
    return tp, 50 - tp, fp, 950 - fp


def pct(a):
    return f"{100 * a:.0f}%"


_ts = np.r_[np.inf, np.sort(np.r_[NEG, POS])[::-1], -np.inf]
TPR = np.array([(POS >= t).mean() for t in _ts])
FPR = np.array([(NEG >= t).mean() for t in _ts])
AUC = float(np.trapezoid(TPR, FPR)) if hasattr(np, "trapezoid") else float(np.trapz(TPR, FPR))

TRAP_POS = [7, 23, 48, 61, 86]


# ---- helpers ----
def fit(m, maxw):
    if m.width > maxw:
        m.scale_to_fit_width(maxw)
    return m


def make_title(s):
    t = Text(s, font_size=40, color=INK, weight="BOLD")
    fit(t, 11.5)
    return t.to_edge(UP, buff=0.75)


def make_kicker(s, color=INK):
    k = Text(s, font_size=28, color=color)
    fit(k, 11.5)
    return k.to_edge(DOWN, buff=0.65)


def label_at(s, x, y, color=INK, size=24, maxw=8.8, slant="NORMAL", weight="NORMAL"):
    c = Text(s, font_size=size, color=color, slant=slant, weight=weight, line_spacing=0.8)
    fit(c, maxw)
    return c.move_to([x, y, 0])


def opening(scene, title_text):
    title = make_title(title_text)
    footer = make_kicker(FOOTER)
    scene.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(footer), run_time=0.8)
    return title, footer


def grow_all(scene, mobs, run_time=0.8):
    seeds = VGroup(*[m.copy().scale(0.05) for m in mobs])
    scene.add(seeds)
    scene.play(ReplacementTransform(seeds, VGroup(*mobs)), run_time=run_time)


def grow_lines(scene, mobs, run_time=0.6):
    seeds = [m.copy().scale(0.02, about_point=m.get_start()) for m in mobs]
    scene.add(*seeds)
    scene.play(*[ReplacementTransform(s, m) for s, m in zip(seeds, mobs)], run_time=run_time)


def grow_from_left(scene, m, run_time=0.8):
    s = m.copy()
    s.stretch_to_fit_width(0.04)
    s.move_to(m.get_left() + RIGHT * 0.02)
    scene.add(s)
    scene.play(ReplacementTransform(s, m), run_time=run_time)


# B02: The trap  (~15.4 s)
# grid 10x10 pitch 0.38 centred (-3.4,-0.16): x -5.11..-1.69, y 1.55..-1.87 | panel x 2.6

GP = 0.38


def gpos(i):
    return np.array([-3.4 + (i % 10 - 4.5) * GP, -0.16 + (4.5 - i // 10) * GP, 0])


class B02_TheTrap(Scene):
    def construct(self):
        title, footer = opening(self, "The Do-Nothing Detector")
        dots = VGroup(*[Dot(gpos(i), radius=0.12, color=SOFT) for i in range(100)])
        grow_all(self, list(dots), run_time=0.9)
        cap = label_at("100 samples", 0, -2.5, size=24)
        self.play(FadeIn(cap), run_time=0.3)
        self.wait(0.6)
        self.play(Transform(dots, VGroup(*[Dot(gpos(i), radius=0.12, color=SPARK if i in TRAP_POS else INK)
                                           for i in range(100)])),
                  FadeIn(label_at("clean (95)", 2.0, 1.55, size=22)),
                  FadeIn(label_at("contaminated (5)", 2.3, 1.1, color=SPARK, size=22)),
                  Transform(cap, label_at("5 of them contaminated", 0, -2.5, size=24)), run_time=0.8)
        self.wait(1.6)

        self.play(FadeIn(label_at("Model: call every sample “clean”", 2.6, 0.2, size=24, maxw=6.0)),
                  Transform(cap, label_at("A detector that does nothing", 0, -2.5, size=24)), run_time=0.4)
        self.wait(1.6)
        self.play(FadeIn(label_at("Right 95 times of 100 → accuracy 95%", 2.6, -0.45, size=24, maxw=6.4)), run_time=0.4)
        self.wait(1.8)
        boxes = VGroup(*[Square(side_length=0.36, stroke_color=SPARK, stroke_width=4).move_to(gpos(i)) for i in TRAP_POS])
        grow_all(self, list(boxes), run_time=0.6)
        self.play(FadeIn(label_at("Contaminated caught: 0 of 5", 2.6, -1.1, color=SPARK, size=26, maxw=6.0,
                                  weight="BOLD")),
                  Transform(cap, label_at("95% accurate, and it missed every case that mattered", 0, -2.5, color=SPARK,
                                          size=24, maxw=11.0)), run_time=0.5)
        self.wait(2.0)
        kicker = make_kicker("High accuracy, zero detection")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(2.6)


# B03: The confusion matrix  (~16.6 s)
# cells 2.2 x 1.3 centred x -2.2 / 0.0, y 0.75 / -0.65 | row heads x -4.75 | panel x 3.85

T_MAIN = 1.0
CX = (-2.2, 0.0)
CY = (0.75, -0.65)


def mcell(i, j, color):
    return Rectangle(width=2.1, height=1.2, stroke_color=color, stroke_width=4).move_to([CX[j], CY[i], 0])


class B03_TheMatrix(Scene):
    def construct(self):
        title, footer = opening(self, "Split It by What Really Happened")
        tp, fn, fp, tn = counts(T_MAIN)
        cols = [[SPARK, SPARK], [INK, INK]]
        cells = [mcell(i, j, SOFT).set_stroke(width=2) for i in range(2) for j in range(2)]
        grow_all(self, cells, run_time=0.8)
        self.play(FadeIn(label_at("flagged", CX[0], 1.75, color=SOFT, size=22)),
                  FadeIn(label_at("cleared", CX[1], 1.75, color=SOFT, size=22)),
                  FadeIn(label_at("contaminated\n(50)", -4.75, CY[0], color=SPARK, size=22, maxw=2.0)),
                  FadeIn(label_at("clean\n(950)", -4.75, CY[1], size=22, maxw=2.0)), run_time=0.4)
        cap = label_at("A working detector on synthetic data: 1,000 samples, 50 contaminated", 0, -2.5, size=24,
                       maxw=11.5)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(2.4)

        nums = [(tp, "caught", SPARK), (fn, "missed", SPARK), (fp, "false alarms", INK), (tn, "correctly cleared", INK)]
        for k, (n, word, c) in enumerate(nums):
            i, j = divmod(k, 2)
            self.play(Transform(cells[k], mcell(i, j, cols[i][j])),
                      FadeIn(label_at(f"{n}\n{word}", CX[j], CY[i], color=c, size=24, maxw=1.8)), run_time=0.4)
        self.wait(0.6)
        rowbox = Rectangle(width=4.6, height=1.45, stroke_color=SPARK, stroke_width=6).move_to([-1.1, CY[0], 0])

        sens = label_at(f"sensitivity = {tp}/50 = {pct(tp / 50)}", 3.85, 1.2, color=SPARK, size=24, maxw=4.4)
        spec = label_at(f"specificity = {tn}/950 = {pct(tn / 950)}", 3.85, 0.5, size=24, maxw=4.4)
        rb_seed = rowbox.copy().stretch_to_fit_width(0.05)
        self.add(rb_seed)
        self.play(ReplacementTransform(rb_seed, rowbox), FadeIn(sens),
                  Transform(cap, label_at("Sensitivity: the share of contaminated samples caught",
                                          0, -2.5, size=24, maxw=11.5)), run_time=0.5)
        self.wait(1.8)
        self.play(rowbox.animate.move_to([-1.1, CY[1], 0]).set_stroke(color=INK), FadeIn(spec),
                  Transform(cap, label_at("Specificity: the share of clean samples cleared",
                                          0, -2.5, size=24, maxw=11.5)), run_time=0.6)
        self.wait(3.0)
        acc = (tp + tn) / 1000
        self.play(FadeIn(label_at(f"accuracy = {pct(acc)}\ndo-nothing = 95%", 3.85, -0.5, color=SOFT, size=24, maxw=4.4)),
                  Transform(cap, label_at("Lower accuracy than doing nothing, and far more useful", 0, -2.5,
                                          color=SPARK, size=24, maxw=11.5)), run_time=0.4)
        self.play(rowbox.animate.stretch_to_fit_width(0.05).set_stroke(opacity=0), run_time=0.5)
        self.remove(rowbox)
        self.wait(2.0)
        kicker = make_kicker("Report sensitivity and specificity, not just accuracy")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.6)


# B04: The threshold  (~17.6 s)
# score s in [-3,5] -> x = -6 + (s+3)*7/8 ; densities base -1.4, peak height 2.6 | readout x 3.85

DB, DH = -1.4, 2.6
SS = np.linspace(-3, 5, 200)


def sx(s):
    return -6 + (s + 3) * 7 / 8


def kde(v, bw=0.35):
    d = np.exp(-0.5 * ((SS[:, None] - v[None, :]) / bw) ** 2).sum(1)
    return d / d.max()


def dens_curve(v, color):
    c = VMobject(stroke_color=color, stroke_width=4)
    c.set_points_as_corners([np.array([sx(s), DB + DH * h, 0]) for s, h in zip(SS, kde(v))])
    return c


def thr_line(t):
    return DashedLine([sx(t), DB, 0], [sx(t), 1.6, 0], color=INK, stroke_width=3)


def readout(t):
    tp, fn, fp, tn = counts(t)
    return VGroup(
        label_at(f"threshold = {t:.1f}", 3.85, 1.35, size=24, weight="BOLD"),
        label_at(f"caught {tp} of 50 · sensitivity {pct(tp / 50)}", 3.85, 0.6, color=SPARK, size=22, maxw=4.5),
        label_at(f"false alarms {fp} of 950 · specificity {pct(tn / 950)}", 3.85, 0.0, size=22, maxw=4.5),
        label_at(f"accuracy {pct((tp + tn) / 1000)}", 3.85, -0.6, color=SOFT, size=22, maxw=4.5),
    )


class B04_TheThreshold(Scene):
    def construct(self):
        title, footer = opening(self, "The Threshold Is a Choice")
        axis = Line([-6.0, DB, 0], [1.0, DB, 0], color=SOFT, stroke_width=2)
        grow_lines(self, [axis], run_time=0.4)
        cn, cp = dens_curve(NEG, INK), dens_curve(POS, SPARK)
        grow_from_left(self, cn, run_time=0.8)
        grow_from_left(self, cp, run_time=0.8)
        self.play(FadeIn(label_at("clean", -4.9, 0.9, size=22)),
                  FadeIn(label_at("contaminated", 0.25, 0.9, color=SPARK, size=22)),
                  FadeIn(label_at("detector score →", -2.5, -1.75, color=SOFT, size=20)),
                  FadeIn(label_at("each curve scaled to its own peak", -2.5, 2.2, color=SOFT, size=18, slant="ITALIC")),
                  run_time=0.4)
        line = thr_line(1.0)
        grow_lines(self, [line], run_time=0.5)
        ro = readout(1.0)
        cap = label_at("Score above the line → flagged", 0, -2.5, size=24)
        self.play(FadeIn(ro), FadeIn(cap), run_time=0.4)
        self.wait(2.2)

        self.play(Transform(line, thr_line(2.5)), Transform(ro, readout(2.5)),
                  Transform(cap, label_at("Raise it: accuracy climbs, sensitivity collapses", 0, -2.5, color=SPARK,
                                          size=24)), run_time=1.4)
        self.wait(2.6)
        self.play(Transform(line, thr_line(0.5)), Transform(ro, readout(0.5)),
                  Transform(cap, label_at("Lower it: more caught, more false alarms", 0, -2.5, size=24)), run_time=1.4)
        self.wait(2.6)
        kicker = make_kicker("Every threshold trades sensitivity for specificity")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.6)


# B05: ROC  (~18.4 s)
# ROC square origin (-5.2,-1.7), side 3.6 | panel x 2.6

RO = np.array([-5.2, -1.7, 0])
RS = 3.6


def rpt(fpr, tpr):
    return RO + np.array([fpr * RS, tpr * RS, 0])


class B05_ROC(Scene):
    def construct(self):
        title, footer = opening(self, "Every Threshold at Once")
        ax = Line(RO, RO + RIGHT * RS, color=INK, stroke_width=2.5)
        ay = Line(RO, RO + UP * RS, color=INK, stroke_width=2.5)
        diag = DashedLine(RO, RO + np.array([RS, RS, 0]), color=SOFT, stroke_width=2)
        grow_lines(self, [ax, ay, diag], run_time=0.6)
        self.play(FadeIn(label_at("contaminated caught (sensitivity)", -4.0, 2.2, color=SPARK, size=20, maxw=4.0)),
                  FadeIn(label_at("clean falsely flagged (1 − specificity)", -3.4, -2.05, size=20, maxw=4.2)),
                  FadeIn(label_at("1", -5.45, 1.9, color=SOFT, size=18)),
                  FadeIn(label_at("1", -1.6, -2.0, color=SOFT, size=18)), run_time=0.4)
        cap = label_at("Sweep the threshold from high to low", 0, -2.65, size=24)
        self.play(FadeIn(cap), run_time=0.3)

        step = max(1, len(FPR) // 250)
        idx = list(range(0, len(FPR), step)) + [len(FPR) - 1]
        roc = VMobject(stroke_color=SPARK, stroke_width=5)
        roc.set_points_as_corners([rpt(FPR[i], TPR[i]) for i in idx])
        grow_from_left(self, roc, run_time=2.0)
        self.wait(2.4)

        z = Dot(RO, radius=0.12, color=INK)
        grow_all(self, [z], run_time=0.4)
        self.play(FadeIn(label_at("← do-nothing detector", -3.55, -1.5, size=20)),
                  Transform(cap, label_at("Calling everything clean sits at the corner: nothing caught", 0, -2.65,
                                          size=24, maxw=11.0)), run_time=0.4)
        self.wait(2.2)

        tp, fn, fp, tn = counts(T_MAIN)
        mk = Dot(rpt(fp / 950, tp / 50), radius=0.12, color=INK)
        grow_all(self, [mk], run_time=0.4)
        self.play(FadeIn(label_at("threshold 1.0", -3.35, 1.3, size=20)), run_time=0.3)
        self.play(FadeIn(label_at(f"AUC = {AUC:.2f}", 2.6, 1.3, color=SPARK, size=40, weight="BOLD")),
                  FadeIn(label_at("area under the curve · 0.5 = chance (dashed)", 2.6, 0.65, color=SOFT, size=20,
                                  maxw=5.4)),
                  Transform(cap, label_at("The area under the curve summarises every threshold", 0, -2.65, size=24,
                                          maxw=11.0)), run_time=0.5)
        self.wait(2.0)
        self.play(FadeIn(label_at(f"At {pct(tp / 50)} sensitivity:\n{tp} real of {tp + fp} alarms\n"
                                  f"precision = {pct(tp / (tp + fp))}", 2.6, -0.75, size=24, maxw=5.0)),
                  Transform(cap, label_at("Rare positives: most alarms can still be false", 0, -2.65, color=SPARK,
                                          size=24)), run_time=0.5)
        self.wait(3.0)
        kicker = make_kicker("Report the curve, the threshold, and precision")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(2.4)
