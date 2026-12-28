"""
scenes.py: pca-spectra (landscape 16:9) — STEM series 3 of 6

  B02_OnePoint    spectra -> intensities at two wavenumbers -> one dot per spectrum
  B03_TheAxes     genuine 2-D PCA on that cloud: PC1/PC2 arrows, rotate into a score plot,
                  then the genuine 200-wavenumber PCA scores (PC1 85.5%, PC2 6.8%)
  B04_Loadings    PC1 loading drawn as a spectrum under the mean spectrum
  B05_TheCatch    per-sample baseline offsets take PC1 (93.5%), groups split only on PC2 (5.7%);
                  after baseline removal the groups split on PC1 again (84.9%)

All data SYNTHETIC (2 groups x 20 spectra, 200 points, seed 7); all PCA done with numpy SVD.
Safe area x +/-6.3, y +/-3.4. No text sits on a Line/Arrow/curve.
"""

from manim import *
import numpy as np

PAGE = "#FAF9F5"
INK = "#3D3929"
SOFT = "#7A766A"
SPARK = "#D97757"
FOOTER = "Spectral analysis · principal component analysis"

config.background_color = PAGE

# ---- synthetic dataset + genuine PCA ----
N = 200
X = np.linspace(-5, 5, N)


def _g(m, s):
    return np.exp(-0.5 * ((X - m) / s) ** 2)


_rng = np.random.default_rng(7)
COMMON = 0.5 * _g(-3.5, 0.2) + 0.6 * _g(3.2, 0.2) + 0.4 * _g(-0.5, 0.25)
W1, W2 = -2.0, 1.0
I1, I2 = int(np.argmin(abs(X - W1))), int(np.argmin(abs(X - W2)))


def _make(n, a1, a2):
    out = []
    for _ in range(n):
        sc = 1 + 0.08 * _rng.standard_normal()
        out.append(sc * (COMMON + a1 * _g(W1, 0.2) + a2 * _g(W2, 0.2)) + 0.02 * _rng.standard_normal(N))
    return np.array(out)


SA = _make(20, 1.0, 0.45)          # group A: band at W1 stronger
SB = _make(20, 0.55, 0.95)         # group B: band at W2 stronger
DATA = np.vstack([SA, SB])
LAB = np.array([0] * 20 + [1] * 20)
OFF = _rng.uniform(0, 1.0, 40)     # per-sample baseline offset (B05)
RAW = DATA + OFF[:, None]
_ends = np.r_[0:15, N - 15:N]
CORR = np.array([s - np.polyval(np.polyfit(X[_ends], s[_ends], 1), X) for s in RAW])


def pca(M):
    Mc = M - M.mean(0)
    _, s, Vt = np.linalg.svd(Mc, full_matrices=False)
    return Vt, s ** 2 / np.sum(s ** 2)


def oriented(M, ref):
    """PCA with each PC's sign fixed so that ref(Vt_row) > 0."""
    Vt, ev = pca(M)
    for k in range(Vt.shape[0]):
        if ref(k, Vt[k]) < 0:
            Vt[k] *= -1
    return (M - M.mean(0)) @ Vt.T, Vt, ev


T_FULL, V_FULL, EV_FULL = oriented(DATA, lambda k, v: v[I1] if k < 2 else 1)
T_RAW, V_RAW, EV_RAW = oriented(RAW, lambda k, v: v.mean() if k == 0 else (v[I1] if k == 1 else 1))
T_CORR, V_CORR, EV_CORR = oriented(CORR, lambda k, v: v[I1] if k < 2 else 1)
P2 = DATA[:, [I1, I2]]
_V2, EV2 = pca(P2)
if (P2 - P2.mean(0)) @ _V2[0] @ (LAB == 0) < 0:
    _V2[0] *= -1


def pct(e):
    return f"{100 * e:.1f}%"


def col(i):
    return INK if LAB[i] == 0 else SPARK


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


def grow_from_left(scene, m, run_time=0.8):
    s = m.copy()
    s.stretch_to_fit_width(0.04)
    s.move_to(m.get_left() + RIGHT * 0.02)
    scene.add(s)
    scene.play(ReplacementTransform(s, m), run_time=run_time)


def grow_lines(scene, mobs, run_time=0.6):
    """Each line/arrow grows from a near-zero copy at its start point."""
    seeds = []
    for m in mobs:
        s = m.copy().scale(0.02, about_point=m.get_start())
        scene.add(s)
        seeds.append(s)
    scene.play(*[ReplacementTransform(s, m) for s, m in zip(seeds, mobs)], run_time=run_time)


def grow_dots(scene, dots, run_time=0.8):
    seeds = VGroup(*[d.copy().scale(0.05) for d in dots])
    scene.add(seeds)
    scene.play(ReplacementTransform(seeds, dots), run_time=run_time)


def spec_curve(vals, x0, x1, base, scale, color=INK, width=2.5, opacity=0.85):
    xs = x0 + (X + 5) / 10 * (x1 - x0)
    c = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    c.set_points_as_corners([np.array([x, base + scale * v, 0]) for x, v in zip(xs, vals)])
    return c


def sx(x0, x1, w):
    return x0 + (w + 5) / 10 * (x1 - x0)


SHOW = [0, 1, 2, 20, 21, 22]   # spectra drawn in B02 (3 per group)


# B02: One spectrum, one point  (~14.6 s)
# spectra panel x -6.0..-0.8, base -1.6, scale 1.3 (top ~0.2) | scatter origin (0.9,-1.6), scale 3.6

SC_O = np.array([0.9, -1.6, 0])
SC_K = 3.6
SC_LO = np.array([0.3, 0.2])


def scatter_pt(i):
    v = P2[i] - SC_LO
    return SC_O + np.array([v[0] * SC_K, v[1] * SC_K, 0])


class B02_OnePoint(Scene):
    def construct(self):
        title, footer = opening(self, "One Spectrum, One Point")
        x0, x1, base, k = -6.0, -0.8, -1.6, 1.3
        specs = VGroup(*[spec_curve(DATA[i], x0, x1, base, k, col(i)) for i in SHOW])
        grow_from_left(self, specs, run_time=1.0)
        self.play(FadeIn(label_at("synthetic spectra · two groups", -3.4, 1.35, color=SOFT, size=20, slant="ITALIC")),
                  run_time=0.3)

        m1 = DashedLine([sx(x0, x1, W1), base, 0], [sx(x0, x1, W1), 0.45, 0], color=SOFT, stroke_width=2.5)
        m2 = DashedLine([sx(x0, x1, W2), base, 0], [sx(x0, x1, W2), 0.45, 0], color=SOFT, stroke_width=2.5)
        grow_lines(self, [m1, m2], run_time=0.6)
        self.play(FadeIn(label_at("ν₁", sx(x0, x1, W1), 0.75, size=24)),
                  FadeIn(label_at("ν₂", sx(x0, x1, W2), 0.75, size=24)), run_time=0.3)

        ax_x = Line(SC_O, SC_O + RIGHT * 5.0, color=INK, stroke_width=2.5)
        ax_y = Line(SC_O, SC_O + UP * 3.5, color=INK, stroke_width=2.5)
        grow_lines(self, [ax_x, ax_y], run_time=0.6)
        self.play(FadeIn(label_at("intensity at ν₁", 5.0, -1.95, color=SOFT, size=20, maxw=2.4)),
                  FadeIn(label_at("intensity at ν₂", 2.0, 2.2, color=SOFT, size=20, maxw=2.4)), run_time=0.3)

        first = VGroup(*[Dot(scatter_pt(i), radius=0.08, color=col(i)) for i in SHOW])
        grow_dots(self, first, run_time=0.8)
        cap = label_at("Read two intensities: each spectrum becomes one point", 0, -2.5, size=24, maxw=11.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(2.4)

        rest = VGroup(*[Dot(scatter_pt(i), radius=0.08, color=col(i)) for i in range(40) if i not in SHOW])
        grow_dots(self, rest, run_time=1.0)
        self.play(FadeIn(label_at("group A", 5.1, 1.7, size=20)),
                  FadeIn(label_at("group B", 5.1, 1.3, color=SPARK, size=20)),
                  Transform(cap, label_at("Do it for every spectrum: a cloud, and two groups", 0, -2.5, size=24, maxw=11.0)),
                  run_time=0.5)
        self.wait(2.4)

        kicker = make_kicker("All 200 wavenumbers: one point in 200 dimensions")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(3.2)


# B03: Finding the axes  (~16.9 s)
# nu-cloud axes origin (-2.2,-1.9) scale 3.6 | final score plot centred (0,-0.4)

B3_O = np.array([-2.2, -1.9, 0])
B3_CEN = np.array([0.0, -0.4, 0])


def b3_pt(i):
    v = P2[i] - SC_LO
    return B3_O + np.array([v[0] * SC_K, v[1] * SC_K, 0])


class B03_TheAxes(Scene):
    def construct(self):
        title, footer = opening(self, "Finding the Axes")
        ax_x = Line(B3_O, B3_O + RIGHT * 3.8, color=INK, stroke_width=2.5)
        ax_y = Line(B3_O, B3_O + UP * 3.4, color=INK, stroke_width=2.5)
        grow_lines(self, [ax_x, ax_y], run_time=0.6)
        lx = label_at("ν₁", 1.95, -1.9, color=SOFT, size=22)
        ly = label_at("ν₂", -2.2, 1.8, color=SOFT, size=22)
        dots = VGroup(*[Dot(b3_pt(i), radius=0.08, color=col(i)) for i in range(40)])
        self.play(FadeIn(lx), FadeIn(ly), run_time=0.3)
        grow_dots(self, dots, run_time=0.7)

        mean = np.mean([b3_pt(i) for i in range(40)], axis=0)
        d1 = np.array([_V2[0][0], _V2[0][1], 0])
        d2 = np.array([-d1[1], d1[0], 0])
        a1 = Arrow(mean - d1 * 1.6, mean + d1 * 1.6, buff=0, color=SPARK, stroke_width=5,
                   max_tip_length_to_length_ratio=0.08)
        a2 = Arrow(mean - d2 * 0.6, mean + d2 * 0.6, buff=0, color=SOFT, stroke_width=5,
                   max_tip_length_to_length_ratio=0.2)
        grow_lines(self, [a1], run_time=0.8)
        t1 = label_at("PC1", *(mean + d1 * 2.1)[:2], color=SPARK, size=24)
        self.play(FadeIn(t1), run_time=0.3)
        cap = label_at("PC1: the direction of widest spread", 3.7, 1.2, size=22, maxw=5.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.6)
        grow_lines(self, [a2], run_time=0.6)
        t2 = label_at("PC2", *(mean + d2 * 1.15)[:2], color=SOFT, size=24)
        self.play(FadeIn(t2), Transform(cap, label_at("PC2: next widest, at right angles", 3.7, 1.2, size=22, maxw=5.0)),
                  run_time=0.4)
        self.wait(1.6)

        # rotate the cloud onto the PC axes, then move it to the centre
        ang = -np.arctan2(d1[1], d1[0])
        grp = VGroup(dots, a1, a2)
        note_l = label_at("same 40 points,\nnew axes", -4.6, 1.15, color=SOFT, size=22, maxw=3.0)
        note_r = label_at("PC1 → horizontal\nPC2 → vertical", 4.3, 1.15, color=SPARK, size=22, maxw=3.4)
        self.play(FadeOut(t1), FadeOut(t2),
                  Transform(cap, label_at("Rotate the whole cloud until PC1 lies flat", 0, -2.5, size=24)),
                  run_time=0.4)
        self.play(FadeIn(note_l), FadeIn(note_r), run_time=0.3)
        self.play(Rotate(grp, angle=ang, about_point=mean), run_time=1.3)
        self.play(grp.animate.shift(B3_CEN - mean), FadeOut(lx), FadeOut(ly),
                  FadeOut(ax_x), FadeOut(ax_y), run_time=0.7)
        h = Line(B3_CEN + LEFT * 3.2, B3_CEN + RIGHT * 3.2, color=INK, stroke_width=2.5)
        v = Line(B3_CEN + DOWN * 1.5, B3_CEN + UP * 1.9, color=INK, stroke_width=2.5)
        self.play(Transform(a1, h), Transform(a2, v), run_time=0.6)
        self.play(Transform(cap, label_at("Rotate onto those axes: a score plot", 0, -2.5, size=24)), run_time=0.4)
        self.wait(1.2)

        # genuine 200-wavenumber PCA scores, equal aspect
        k = 2.6 / np.max(np.abs(T_FULL[:, 0]))
        full = VGroup(*[Dot(B3_CEN + np.array([k * T_FULL[i, 0], k * T_FULL[i, 1], 0]), radius=0.08, color=col(i))
                        for i in range(40)])
        self.play(Transform(dots, full), FadeOut(note_l), FadeOut(note_r),
                  Transform(cap, label_at("Same idea, all 200 wavenumbers", 0, -2.5, size=24)), run_time=1.1)
        self.play(FadeIn(label_at(f"PC1 · {pct(EV_FULL[0])} of variance", 4.75, -0.4, color=SPARK, size=20, maxw=2.9)),
                  FadeIn(label_at(f"PC2 · {pct(EV_FULL[1])}", 0, 1.75, color=SOFT, size=20)), run_time=0.4)
        self.wait(1.2)
        kicker = make_kicker(f"PC1 carries {pct(EV_FULL[0])} of the variance here")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.4)


# B04: Loadings  (~15.0 s)
# mean spectrum base 0.2 scale 1.3 | loading zero line y -1.3, scale 3 | x = -5.75..5.75

LX0, LX1 = -5.75, 5.75


class B04_Loadings(Scene):
    def construct(self):
        title, footer = opening(self, "What Drives the Split?")
        meanspec = spec_curve(DATA.mean(0), LX0, LX1, 0.2, 1.3, SOFT, 3, 1.0)
        grow_from_left(self, meanspec, run_time=1.0)
        self.play(FadeIn(label_at("mean spectrum", -4.9, 1.45, color=SOFT, size=20)), run_time=0.3)

        zero = Line([LX0, -1.3, 0], [LX1, -1.3, 0], color=SOFT, stroke_width=1.5)
        grow_lines(self, [zero], run_time=0.5)
        load = spec_curve(V_FULL[0], LX0, LX1, -1.3, 3.0, SPARK, 4, 1.0)
        grow_from_left(self, load, run_time=1.0)
        self.play(FadeIn(label_at("PC1 loading", -4.9, -0.65, color=SPARK, size=22)), run_time=0.3)
        cap = label_at("The loading: the PC1 direction, drawn back as a spectrum", 0, -2.55, size=24, maxw=11.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(2.2)

        xa, xb = sx(LX0, LX1, W1), sx(LX0, LX1, W2)
        ya = -1.3 + 3.0 * V_FULL[0][I1]
        yb = -1.3 + 3.0 * V_FULL[0][I2]
        ma = DashedLine([xa, ya, 0], [xa, 0.2 + 1.3 * DATA.mean(0)[I1], 0], color=INK, stroke_width=2)
        mb = DashedLine([xb, yb, 0], [xb, 0.2 + 1.3 * DATA.mean(0)[I2], 0], color=SPARK, stroke_width=2)
        da = Dot([xa, ya, 0], radius=0.11, color=INK)
        db = Dot([xb, yb, 0], radius=0.11, color=SPARK)
        grow_dots(self, VGroup(da), run_time=0.4)
        grow_lines(self, [ma], run_time=0.5)
        self.play(FadeIn(label_at("+ loading: band higher in group A", xa - 1.95, -0.2, size=20, maxw=3.6)), run_time=0.3)
        self.wait(1.3)
        grow_dots(self, VGroup(db), run_time=0.4)
        grow_lines(self, [mb], run_time=0.5)
        self.play(FadeIn(label_at("− loading: band higher in group B", xb + 1.95, -0.9, color=SPARK, size=20, maxw=3.6)),
                  run_time=0.3)
        self.play(Transform(cap, label_at("Big loadings, positive or negative, mark the bands that matter", 0, -2.55,
                                          size=24, maxw=11.0)), run_time=0.4)
        self.wait(1.8)
        kicker = make_kicker("Scores show the groups; loadings show why")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(2.6)


# B05: The catch  (~17.6 s)
# spectra panel x -6.0..-0.8 base -1.7 scale 0.85 | score axes centred (3.4,-0.5), half-width 2.4, equal aspect

B5_CEN = np.array([3.4, -0.5, 0])
SHOW5 = [0, 1, 2, 3, 4, 20, 21, 22, 23, 24]


def score_dots(T):
    k = 2.4 / np.max(np.abs(T[:, 0]))
    return VGroup(*[Dot(B5_CEN + np.array([k * T[i, 0], k * T[i, 1], 0]), radius=0.08, color=col(i))
                    for i in range(40)])


class B05_TheCatch(Scene):
    def construct(self):
        title, footer = opening(self, "The Catch")
        x0, x1, base, k = -6.0, -0.8, -1.7, 0.85
        specs = VGroup(*[spec_curve(RAW[i], x0, x1, base, k, col(i), 2, 0.8) for i in SHOW5])
        grow_from_left(self, specs, run_time=1.0)
        slab = label_at("each sample gets a different baseline offset", -3.4, 1.0, color=SOFT, size=20,
                        slant="ITALIC", maxw=5.0)
        self.play(FadeIn(slab), run_time=0.3)

        h = Line(B5_CEN + LEFT * 2.5, B5_CEN + RIGHT * 2.5, color=INK, stroke_width=2)
        v = Line(B5_CEN + DOWN * 1.5, B5_CEN + UP * 1.6, color=INK, stroke_width=2)
        grow_lines(self, [h, v], run_time=0.6)
        dots = score_dots(T_RAW)
        grow_dots(self, dots, run_time=0.8)
        stat = label_at(f"PC1 (horizontal): {pct(EV_RAW[0])} of variance", 3.4, 1.6, color=SPARK, size=20, maxw=5.0)
        self.play(FadeIn(stat), run_time=0.3)
        cap = label_at("The offset is the biggest variation, so it becomes PC1", 0, -2.5, size=24, maxw=11.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(2.6)
        self.play(Transform(cap, label_at(f"Groups overlap on PC1; the chemistry drops to PC2 ({pct(EV_RAW[1])})", 0, -2.5,
                                          color=SPARK, size=24, maxw=11.0)), run_time=0.4)
        self.wait(2.6)

        fixed = VGroup(*[spec_curve(CORR[i], x0, x1, base + 0.35, k, col(i), 2, 0.8) for i in SHOW5])
        self.play(Transform(specs, fixed), Transform(dots, score_dots(T_CORR)),
                  Transform(slab, label_at("after baseline removal", -3.4, 1.0, color=SOFT, size=20, slant="ITALIC")),
                  Transform(stat, label_at(f"PC1 (horizontal): {pct(EV_CORR[0])} of variance", 3.4, 1.6,
                                           color=SPARK, size=20, maxw=5.0)),
                  Transform(cap, label_at("Remove the baseline first: the groups split on PC1", 0, -2.5, size=24, maxw=11.0)),
                  run_time=1.5)
        self.wait(2.8)
        kicker = make_kicker("PCA ranks variation by size, not by meaning")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(2.0)
