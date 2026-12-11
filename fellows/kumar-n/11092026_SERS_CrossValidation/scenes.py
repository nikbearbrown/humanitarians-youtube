"""
scenes.py: cross-validation (landscape 16:9) — STEM series 4 of 6

  B02_TheSplit   12 samples x 5 replicate spectra; random 5-fold puts samples on both sides
                 (leaky columns boxed); grouped split keeps whole samples together
  B03_TheLeak    genuine 1-nearest-neighbour accuracy, random vs grouped folds,
                 averaged over 30 synthetic datasets
  B04_Nested     outer/inner loop diagram; on datasets with NO group difference,
                 best-of-20 settings vs nested CV (genuine, averaged over 30 datasets)

All data SYNTHETIC; all classifiers and CV loops in plain numpy (computed at import).
Safe area x +/-6.3, y +/-3.4. No text sits on a Line/Arrow/curve.
"""

from manim import *
import numpy as np

PAGE = "#FAF9F5"
INK = "#3D3929"
SOFT = "#7A766A"
SPARK = "#D97757"
FOOTER = "Model evaluation · cross-validation"

config.background_color = PAGE

# ---- synthetic data + genuine CV (numpy only) ----
NW = 120
XW = np.linspace(-5, 5, NW)
NS, REPS = 12, 5


def _g(m, s):
    return np.exp(-0.5 * ((XW - m) / s) ** 2)


def make(seed, cls_amp=0.5, samp_sd=0.3, noise=0.03):
    """12 samples (alternating class) x 5 replicates; each sample has its own band fingerprint."""
    r = np.random.default_rng(seed)
    base = 0.8 * _g(-3, 0.3) + 0.6 * _g(0, 0.3) + 0.9 * _g(3, 0.3)
    S, y, grp = [], [], []
    for s in range(NS):
        c = s % 2
        sig = sum(samp_sd * r.standard_normal() * _g(m, 0.3) for m in (-4, -2, -1, 1, 2, 4))
        for _ in range(REPS):
            S.append(base + c * cls_amp * _g(1.5, 0.3) + sig + noise * r.standard_normal(NW))
            y.append(c)
            grp.append(s)
    return np.array(S), np.array(y), np.array(grp)


def nn1(Xtr, ytr, Xte):
    d = ((Xte[:, None, :] - Xtr[None, :, :]) ** 2).sum(-1)
    return ytr[d.argmin(1)]


def centroid(Xtr, ytr, Xte):
    c0, c1 = Xtr[ytr == 0].mean(0), Xtr[ytr == 1].mean(0)
    return (((Xte - c1) ** 2).sum(1) < ((Xte - c0) ** 2).sum(1)).astype(int)


def cv(S, y, folds, clf):
    return float(np.mean([(clf(S[folds != f], y[folds != f], S[folds == f]) == y[folds == f]).mean()
                          for f in np.unique(folds)]))


def random_folds(n, k, r):
    f = np.arange(n) % k
    r.shuffle(f)
    return f


def group_folds(grp, k, r):
    u = np.unique(grp)
    r.shuffle(u)
    m = {g: i % k for i, g in enumerate(u)}
    return np.array([m[g] for g in grp])


REPEATS = 30
_lk = []
for _s in range(REPEATS):
    S_, y_, g_ = make(_s)
    r_ = np.random.default_rng(100 + _s)
    _lk.append((cv(S_, y_, random_folds(len(y_), 5, r_), nn1), cv(S_, y_, group_folds(g_, 6, r_), nn1)))
ACC_RANDOM, ACC_GROUPED = np.mean(_lk, axis=0)

_ns = []
for _s in range(REPEATS):
    S_, y_, g_ = make(_s, cls_amp=0.0)          # NO real group difference
    r_ = np.random.default_rng(100 + _s)
    rs = np.random.default_rng(999 + _s)
    sets = [np.sort(rs.choice(NW, 8, replace=False)) for _ in range(20)]
    gf = group_folds(g_, 6, r_)
    best = max(cv(S_[:, f], y_, gf, centroid) for f in sets)
    outer = []
    for f in range(6):
        te = gf == f
        tr = ~te
        ig = group_folds(g_[tr], 5, np.random.default_rng(7 + f))
        fs = sets[int(np.argmax([cv(S_[tr][:, q], y_[tr], ig, centroid) for q in sets]))]
        outer.append((centroid(S_[tr][:, fs], y_[tr], S_[te][:, fs]) == y_[te]).mean())
    _ns.append((best, np.mean(outer)))
ACC_BEST20, ACC_NESTED = np.mean(_ns, axis=0)


def p0(a):
    return f"{100 * a:.0f}%"


# fold layout for the B02 grid (one example split)
_r = np.random.default_rng(3)
RAND_F = random_folds(NS * REPS, 5, _r).reshape(NS, REPS)      # [sample, replicate]
GRP_F = group_folds(np.repeat(np.arange(NS), REPS), 6, _r).reshape(NS, REPS)
RAND_TEST = RAND_F == 0
GRP_TEST = GRP_F == 0
LEAKY = [s for s in range(NS) if 0 < RAND_TEST[s].sum() < REPS]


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


def label_at(s, x, y, color=INK, size=24, maxw=8.8, slant="NORMAL"):
    c = Text(s, font_size=size, color=color, slant=slant, line_spacing=0.8)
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


def bar(x, base, h, w, color):
    return Rectangle(width=w, height=max(h, 0.02), stroke_width=0, fill_color=color, fill_opacity=1.0) \
        .move_to([x, base + max(h, 0.02) / 2, 0])


def grow_bar(scene, b, base, run_time=0.8):
    s = b.copy().stretch_to_fit_height(0.02).move_to([b.get_x(), base + 0.01, 0])
    scene.add(s)
    scene.play(ReplacementTransform(s, b), run_time=run_time)


# B02: The split  (~15.6 s)
# grid 12 cols x 5 rows, pitch 0.62, x -3.41..3.41, rows y 1.2..-1.28 | sample labels y 1.75 | caption y -2.45

GP = 0.62
GX0 = -GP * (NS - 1) / 2
GY0 = 1.2


def cell(s, k, color):
    return Square(side_length=0.5, stroke_width=0, fill_color=color, fill_opacity=1.0) \
        .move_to([GX0 + s * GP, GY0 - k * GP, 0])


def grid(test):
    return VGroup(*[cell(s, k, SPARK if test[s, k] else INK) for s in range(NS) for k in range(REPS)])


def col_box(s):
    return Rectangle(width=0.6, height=GP * (REPS - 1) + 0.62, stroke_color=SPARK, stroke_width=4) \
        .move_to([GX0 + s * GP, GY0 - GP * (REPS - 1) / 2, 0])


class B02_TheSplit(Scene):
    def construct(self):
        title, footer = opening(self, "Splitting the Data")
        cells = VGroup(*[cell(s, k, SOFT) for s in range(NS) for k in range(REPS)])
        grow_all(self, list(cells), run_time=0.9)
        self.play(FadeIn(VGroup(*[label_at(f"S{s + 1}", GX0 + s * GP, 1.75, color=SOFT, size=18) for s in range(NS)])),
                  FadeIn(label_at("5 spectra\nper sample", -5.0, -0.05, color=SOFT, size=22, maxw=1.9)), run_time=0.4)
        cap = label_at("12 samples, 5 replicate spectra each", 0, -2.45, size=24)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.6)

        key_tr = Square(side_length=0.32, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([4.45, 0.45, 0])
        key_te = Square(side_length=0.32, stroke_width=0, fill_color=SPARK, fill_opacity=1).move_to([4.45, -0.15, 0])
        self.play(Transform(cells, grid(RAND_TEST)), ReplacementTransform(key_tr.copy().scale(0.05), key_tr),
                  ReplacementTransform(key_te.copy().scale(0.05), key_te),
                  Transform(cap, label_at("Random 5-fold: shuffle individual spectra", 0, -2.45, size=24)), run_time=1.0)
        self.play(FadeIn(label_at("train", 5.2, 0.45, size=22)), FadeIn(label_at("test", 5.15, -0.15, color=SPARK, size=22)),
                  run_time=0.3)
        self.wait(1.4)

        boxes = VGroup(*[col_box(s) for s in LEAKY])
        grow_all(self, list(boxes), run_time=0.7)
        self.play(Transform(cap, label_at(f"{len(LEAKY)} of 12 samples sit on both sides of the split", 0, -2.45,
                                          color=SPARK, size=24)), run_time=0.4)
        self.wait(2.4)

        self.play(Transform(cells, grid(GRP_TEST)), boxes.animate.scale(0.02).set_stroke(opacity=0),
                  Transform(cap, label_at("Grouped: every spectrum of a sample stays in one fold", 0, -2.45, size=24,
                                          maxw=11.0)), run_time=1.0)
        self.remove(boxes)
        self.wait(1.8)
        kicker = make_kicker("Split by sample, not by spectrum")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.2)


# B03: The leak  (~16.6 s)
# axis x -3.4, base y -1.6, 100% = 3.4 | bars x -2.0 / 0.8, w 1.6 | note x 4.4

B3_BASE = -1.6
B3_K = 3.4


class B03_TheLeak(Scene):
    def construct(self):
        title, footer = opening(self, "Does It Matter?")
        axis = Line([-3.4, B3_BASE, 0], [2.0, B3_BASE, 0], color=INK, stroke_width=2.5)
        yax = Line([-3.4, B3_BASE, 0], [-3.4, B3_BASE + B3_K, 0], color=INK, stroke_width=2.5)
        s1, s2 = axis.copy().scale(0.02, about_point=axis.get_start()), yax.copy().scale(0.02, about_point=yax.get_start())
        self.add(s1, s2)
        self.play(ReplacementTransform(s1, axis), ReplacementTransform(s2, yax), run_time=0.6)
        ticks = VGroup(label_at("100%", -4.0, B3_BASE + B3_K, color=SOFT, size=20),
                       label_at("50%", -3.95, B3_BASE + B3_K / 2, color=SOFT, size=20),
                       label_at("0%", -3.9, B3_BASE, color=SOFT, size=20))
        chance = DashedLine([-3.4, B3_BASE + B3_K / 2, 0], [2.0, B3_BASE + B3_K / 2, 0], color=SOFT, stroke_width=2)
        sc = chance.copy().scale(0.02, about_point=chance.get_start())
        self.add(sc)
        self.play(FadeIn(ticks), ReplacementTransform(sc, chance), run_time=0.5)
        self.play(FadeIn(label_at("1-nearest-neighbour classifier\naverage of 30 synthetic datasets\n"
                                  "dashed line = chance", 4.35, 1.55, color=SOFT, size=20, maxw=3.7, slant="ITALIC")),
                  run_time=0.4)

        br = bar(-2.0, B3_BASE, B3_K * ACC_RANDOM, 1.6, SPARK)
        grow_bar(self, br, B3_BASE, run_time=1.0)
        self.play(FadeIn(label_at(p0(ACC_RANDOM), -2.0, B3_BASE + B3_K * ACC_RANDOM + 0.3, color=SPARK, size=28)),
                  FadeIn(label_at("random folds", -2.0, -1.95, size=22)), run_time=0.4)
        cap = label_at("Random folds: a test spectrum's nearest match is its own replicate", 0, -2.5, size=24, maxw=11.5)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(2.8)

        bg = bar(0.8, B3_BASE, B3_K * ACC_GROUPED, 1.6, INK)
        grow_bar(self, bg, B3_BASE, run_time=1.0)
        self.play(FadeIn(label_at(p0(ACC_GROUPED), 0.8, B3_BASE + B3_K * ACC_GROUPED + 0.3, size=28)),
                  FadeIn(label_at("grouped folds", 0.8, -1.95, size=22)),
                  Transform(cap, label_at("Split by sample: the accuracy new samples will actually see", 0, -2.5,
                                          size=24, maxw=11.5)), run_time=0.5)
        self.wait(1.8)
        self.play(FadeIn(label_at("same model,\nsame data,\ndifferent split", 4.35, -0.55, color=SPARK, size=24,
                                  maxw=3.4)), run_time=0.4)
        self.wait(1.4)
        kicker = make_kicker(f"{p0(ACC_RANDOM)} vs {p0(ACC_GROUPED)}: the gap is leakage")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(2.0)


# B04: Nested CV  (~17.6 s)
# strips x -5.76..-0.48 (pitch 0.48): outer y 1.1, inner y -0.4 | bars x 2.0 / 4.6, base -1.6, 100% = 3.0

SP = 0.48
SX0 = -5.76
OUT_TEST = (4, 9)
INNER_VAL = [(0, 7), (2, 11), (5, 10)]
B4_BASE = -1.6
B4_K = 3.0


def block(i, y, color):
    return Rectangle(width=0.42, height=0.55, stroke_width=0, fill_color=color, fill_opacity=1.0) \
        .move_to([SX0 + i * SP, y, 0])


def inner_row(val):
    return VGroup(*[block(i, -0.4, SOFT if i in val else INK) for i in range(NS) if i not in OUT_TEST])


class B04_Nested(Scene):
    def construct(self):
        title, footer = opening(self, "The Second Leak: Tuning")
        outer = VGroup(*[block(i, 1.1, INK) for i in range(NS)])
        grow_all(self, list(outer), run_time=0.8)
        self.play(FadeIn(label_at("outer loop: 12 samples", -3.12, 1.75, color=SOFT, size=20)), run_time=0.3)
        self.play(Transform(outer, VGroup(*[block(i, 1.1, SPARK if i in OUT_TEST else INK) for i in range(NS)])),
                  run_time=0.6)
        cap = label_at("Outer loop: hold out whole samples for testing", 0, -2.6, size=24)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.2)

        inner = inner_row(INNER_VAL[0])
        grow_all(self, list(inner), run_time=0.7)
        self.play(FadeIn(label_at("inner loop: training samples only", -3.12, 0.25, color=SOFT, size=20)),
                  Transform(cap, label_at("Inner loop: try the 20 settings, pick one, never touching the test samples",
                                          0, -2.6, size=24, maxw=11.5)), run_time=0.4)
        for val in INNER_VAL[1:]:
            self.play(Transform(inner, inner_row(val)), run_time=0.6)
            self.wait(0.6)
        self.wait(0.8)

        self.play(FadeIn(label_at("Datasets with NO real group difference", 3.3, 1.75, color=SOFT, size=20, maxw=4.6,
                                  slant="ITALIC")), run_time=0.3)
        ax = Line([0.9, B4_BASE, 0], [5.7, B4_BASE, 0], color=INK, stroke_width=2.5)
        ch = DashedLine([0.9, B4_BASE + B4_K / 2, 0], [5.7, B4_BASE + B4_K / 2, 0], color=SOFT, stroke_width=2)
        sa, sc = ax.copy().scale(0.02, about_point=ax.get_start()), ch.copy().scale(0.02, about_point=ch.get_start())
        self.add(sa, sc)
        self.play(ReplacementTransform(sa, ax), ReplacementTransform(sc, ch), run_time=0.5)
        b1 = bar(2.0, B4_BASE, B4_K * ACC_BEST20, 1.5, SPARK)
        grow_bar(self, b1, B4_BASE, run_time=0.8)
        self.play(FadeIn(label_at(p0(ACC_BEST20), 2.0, B4_BASE + B4_K * ACC_BEST20 + 0.3, color=SPARK, size=28)),
                  FadeIn(label_at("best of 20\n(same folds)", 2.0, -2.0, size=20)),
                  Transform(cap, label_at("Keep the best of 20 scores: biased upward", 0, -2.6, color=SPARK, size=24)),
                  run_time=0.5)
        self.wait(1.8)
        b2 = bar(4.6, B4_BASE, B4_K * ACC_NESTED, 1.5, INK)
        grow_bar(self, b2, B4_BASE, run_time=0.8)
        self.play(FadeIn(label_at(p0(ACC_NESTED), 4.6, B4_BASE + B4_K * ACC_NESTED + 0.3, size=28)),
                  FadeIn(label_at("nested\nCV", 4.6, -2.0, size=20)),
                  Transform(cap, label_at("Nested CV: about chance, the truth here (dashed line = 50%)", 0, -2.6,
                                          size=24, maxw=11.5)), run_time=0.5)
        self.wait(1.8)
        kicker = make_kicker("Tune inside, test outside")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.6)
