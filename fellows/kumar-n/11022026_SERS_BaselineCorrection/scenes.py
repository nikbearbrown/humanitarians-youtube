"""
scenes.py: baseline-correction (landscape 16:9) — STEM series 2 of 6

  B02_TheProblem   peaks on a sloping background; a symmetric smooth fit is pulled into the peaks
  B03_Asymmetry    real ALS iterations (p = 0.01, lambda = 1e3); dots dim above / bright below
  B04_TheKnob      lambda too small (eats peaks) / too large (misses curvature) / just right

All baselines are computed with genuine asymmetric least squares (Eilers & Boelens) on a
SYNTHETIC spectrum (200 points). Values chosen by prototyping: lambda 1e1 rises ~0.31 into
peaks; 1e3 max error ~0.04; 1e8 max error ~0.49.
Lessons baked in: string weights, footer->kicker from t=0, helper-built labels,
fills >= 0.4 opacity, wide content early, scene ~1 s under audio (~3.3 words/s).
Safe area x +/-6.3, y +/-3.4. No text sits on a Line/Arrow/curve.
"""

from manim import *
import numpy as np

PAGE = "#FAF9F5"
INK = "#3D3929"
SOFT = "#7A766A"
SPARK = "#D97757"
FOOTER = "Spectral preprocessing · baseline correction"

config.background_color = PAGE

# ---- synthetic spectrum + genuine ALS ----
N = 200
X = np.linspace(-5, 5, N)


def _g(m, s):
    return np.exp(-0.5 * ((X - m) / s) ** 2)


BG = 0.6 + 0.12 * X + 0.7 * _g(-1.0, 2.6)
PK = 0.9 * _g(-3, 0.15) + 0.7 * _g(-1.2, 0.2) + 1.0 * _g(0.6, 0.15) + 0.6 * _g(2.2, 0.25) + 0.8 * _g(3.6, 0.15)
Y = BG + PK
_D = np.diff(np.eye(N), 2, axis=0)
_DD = _D.T @ _D


def als(lam, p, iters):
    """Return the list of baselines after each ALS iteration."""
    w = np.ones(N)
    out = []
    for _ in range(iters):
        z = np.linalg.solve(np.diag(w) + lam * _DD, w * Y)
        out.append(z)
        w = np.where(Y > z, p, 1 - p)
    return out


BASE = -1.6


def to_curve(vals, color=INK, width=3):
    c = VMobject(color=color, stroke_width=width)
    c.set_points_as_corners([np.array([x, BASE + v, 0]) for x, v in zip(X, vals)])
    return c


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


def grow_from_left(scene, m, run_time=0.8):
    s = m.copy()
    s.stretch_to_fit_width(0.04)
    s.move_to(m.get_left() + RIGHT * 0.02)
    scene.add(s)
    scene.play(ReplacementTransform(s, m), run_time=run_time)


def opening(scene, title_text):
    title = make_title(title_text)
    footer = make_kicker(FOOTER)
    scene.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(footer), run_time=0.8)
    return title, footer


def spectrum(scene):
    spec = to_curve(Y, INK, 3)
    grow_from_left(scene, spec, run_time=1.0)
    scene.play(FadeIn(label_at("synthetic spectrum", 4.7, 1.9, color=SOFT, size=20, slant="ITALIC")), run_time=0.3)
    return spec


# B02: The problem  (~12.4 s)  | curves y -1.4..0.65 | caption y -2.05

class B02_TheProblem(Scene):
    def construct(self):
        title, footer = opening(self, "The Problem")
        spectrum(self)
        cap = label_at("Peaks sitting on a broad, sloping background", 0, -2.05, size=24)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(2.0)

        sym = to_curve(als(1e5, 0.5, 1)[0], SOFT, 4)
        grow_from_left(self, sym, run_time=1.0)
        self.play(Transform(cap, label_at("A plain smooth fit gets pulled up into the peaks", 0, -2.05, color=SPARK, size=24)),
                  run_time=0.5)
        self.wait(2.6)

        kicker = make_kicker("Subtract that, and you cut into real peaks")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(2.8)


# B03: The asymmetry trick  (~16.9 s)
# legend left (-3.0, 1.9 / 1.45) | knobs right (3.6, 1.45) | dots every 5th point | caption y -2.05

class B03_Asymmetry(Scene):
    def construct(self):
        title, footer = opening(self, "The Asymmetry Trick")
        spectrum(self)
        zs = als(1e3, 0.01, 5)

        base = to_curve(zs[0], SPARK, 4)
        grow_from_left(self, base, run_time=0.8)
        idx = list(range(2, N, 5))

        def dots_for(z):
            return VGroup(*[Dot([X[i], BASE + Y[i], 0], radius=0.07,
                                color=SOFT if Y[i] > z[i] else INK).set_opacity(0.3 if Y[i] > z[i] else 1.0)
                            for i in idx])

        dots = dots_for(zs[0])
        self.play(FadeIn(dots), run_time=0.5)
        self.play(FadeIn(label_at("above the curve: tiny weight (likely peak)", -2.6, 1.9, color=SOFT, size=20, maxw=6.0)),
                  FadeIn(label_at("below the curve: full weight", -2.6, 1.45, size=20, maxw=6.0)), run_time=0.5)
        cap = label_at("Round 1", 0, -2.05, size=24)
        self.play(FadeIn(cap), run_time=0.3)
        self.wait(2.2)

        for k in (1, 2, 4):
            self.play(Transform(base, to_curve(zs[k], SPARK, 4)), Transform(dots, dots_for(zs[k])),
                      Transform(cap, label_at(f"Round {k + 1}: refit with new weights", 0, -2.05, size=24)),
                      run_time=1.1)
            self.wait(1.3)

        self.play(Transform(cap, label_at("The curve settles under the peaks and hugs the background", 0, -2.05,
                                          color=SPARK, size=24, maxw=10.0)), run_time=0.5)
        self.play(FadeIn(label_at("λ: stiffness   ·   p: asymmetry", 3.6, 1.45, color=SPARK, size=22, maxw=4.4)),
                  run_time=0.4)
        self.wait(1.6)
        kicker = make_kicker("Trust points below the curve; distrust points above it")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.5)


# B04: The knob  (~15.0 s)

class B04_TheKnob(Scene):
    def construct(self):
        title, footer = opening(self, "The Knob That Matters")
        spectrum(self)
        settings = [(1e1, "λ too small: the baseline bends up and eats the peaks", SPARK),
                    (1e8, "λ too large: it can't follow the background's curve", SPARK),
                    (1e3, "In between: hugs the background, leaves the peaks", INK)]
        curve, cap = None, None
        for lam, text, col in settings:
            z = to_curve(als(lam, 0.01, 8)[-1], SPARK, 4)
            new_cap = label_at(text, 0, -2.05, color=col, size=24, maxw=10.5)
            if curve is None:
                curve = z
                grow_from_left(self, curve, run_time=0.9)
                cap = new_cap
                self.play(FadeIn(cap), run_time=0.4)
            else:
                self.play(Transform(curve, z), Transform(cap, new_cap), run_time=1.1)
            self.wait(2.2)

        self.play(FadeIn(label_at("same p = 0.01, three λ values", -3.0, 1.9, color=SOFT, size=20, maxw=5.0)), run_time=0.4)
        self.wait(1.0)
        kicker = make_kicker("Choose λ and p deliberately, and report them")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.2)
