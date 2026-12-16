"""
scenes.py: week-2026-11-02 (landscape 16:9) — §5.2 Ensemble Approaches for Monitoring Robustness

  B02_WindowTradeoff  raw signal -> short-window vs long-window averages (ILLUSTRATIVE)
  B03_FailDifferently single-channel vs fused MAE (Xi et al. 2025) + independence condition
  B04_FlagUnknown     classifier forces a novel spectrum into a known class; autoencoder flags it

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
CARD = "#FFFFFF"
FOOTER = "Week of Nov 2 · Paper 2 · §5.2 Ensembles for Monitoring"

config.background_color = PAGE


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


def right_label(s, x_right, y, size=22, color=INK, maxw=3.8):
    t = Text(s, font_size=size, color=color)
    fit(t, maxw)
    return t.move_to([0, y, 0]).align_to([x_right, 0, 0], RIGHT)


def make_card(w, h, center, stroke=INK):
    r = RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=stroke, stroke_width=2.5,
                         fill_color=CARD, fill_opacity=1)
    return r.move_to(center)


def label_in(card, s, size=24, color=INK):
    t = Text(s, font_size=size, color=color, line_spacing=0.8)
    fit(t, card.width - 0.4)
    return t.move_to(card.get_center())


def grow_from_left(scene, m, run_time=0.8):
    s = m.copy()
    s.stretch_to_fit_width(0.04)
    s.move_to(m.get_left() + RIGHT * 0.02)
    scene.add(s)
    scene.play(ReplacementTransform(s, m), run_time=run_time)


def grow_from_point(scene, m, run_time=0.5):
    s = m.copy().scale(0.04)
    scene.add(s)
    scene.play(ReplacementTransform(s, m), run_time=run_time)


def opening(scene, title_text):
    title = make_title(title_text)
    footer = make_kicker(FOOTER)
    scene.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(footer), run_time=0.8)
    return title, footer


# B02: The averaging window  (~17.4 s)
# ILLUSTRATIVE. curves x -4.5..5.0; rows: raw base 1.2 (max ~1.85), short base 0.0, long base -1.2
# row labels (-3.6, 2.05) / (-3.6, 0.8) / (-3.6, -0.4) | caption y -2.0 | tag (5.4, -2.0)

GRID = np.linspace(-4.5, 5.0, 381)


def _raw():
    rng = np.random.default_rng(3)
    y = rng.normal(0, 0.05, GRID.size)
    y += 0.6 * np.exp(-0.5 * ((GRID + 2.0) / 0.08) ** 2)     # one-off blip
    y += np.where(GRID > 1.5, 0.6, 0.0)                         # real, sustained step
    return y


def _smooth(y, n):
    k = np.ones(n) / n
    pad = np.concatenate([np.full(n - 1, y[0]), y])
    return np.convolve(pad, k, mode="valid")                    # trailing (causal) average


def _curve(vals, base, color=INK, width=3):
    c = VMobject(color=color, stroke_width=width)
    c.set_points_as_corners([np.array([x, base + v, 0]) for x, v in zip(GRID, vals)])
    return c


class B02_WindowTradeoff(Scene):
    def construct(self):
        title, footer = opening(self, "The Averaging Window")
        raw = _raw()

        r = _curve(raw, 1.1, SOFT, 2.5)
        grow_from_left(self, r, run_time=1.0)
        self.play(FadeIn(label_at("raw predictions: one blip, one real step", -2.4, 2.15, size=22, maxw=5.2)),
                  FadeIn(label_at("illustrative", 5.4, -2.0, color=SOFT, size=20, slant="ITALIC")), run_time=0.4)
        self.wait(1.2)

        s = _curve(_smooth(raw, 6), 0.0, INK)
        grow_from_left(self, s, run_time=1.0)
        self.play(FadeIn(label_at("short window", -3.6, 0.8, size=22)), run_time=0.3)
        blip_box = Rectangle(width=0.9, height=0.9, stroke_color=SPARK, stroke_width=3).move_to([-1.85, 0.25, 0])
        grow_from_point(self, blip_box, run_time=0.5)
        cap = label_at("Short: fast on the step, but the blip gets through", 0, -2.0)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(2.5)

        l = _curve(_smooth(raw, 60), -1.2, INK)
        grow_from_left(self, l, run_time=1.0)
        self.play(FadeIn(label_at("long window", -3.6, -0.4, size=22)), run_time=0.3)
        lag_box = Rectangle(width=1.7, height=0.9, stroke_color=SPARK, stroke_width=3).move_to([2.35, -0.9, 0])
        self.play(ReplacementTransform(blip_box.copy(), lag_box),
                  Transform(cap, label_at("Long: blip suppressed, but the step arrives late", 0, -2.0)), run_time=0.8)
        self.wait(2.8)

        self.play(Transform(cap, label_at("Set the window from real sensor noise and required response time", 0, -2.0,
                                          size=22, maxw=9.0)), run_time=0.6)
        self.wait(1.6)
        kicker = make_kicker("Neither window is free")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.4)


# B03: Fail differently  (~17.0 s)
# header y 2.05 | rows y 1.3 / 0.3 / -0.7; pair offsets +/-0.18 (h 0.3); bars from x -1.6
# fused length 3.0 (=1.0x MAE); single 3.9 / 3.6 / 4.2 -> right end <= 2.6 | values at x 2.8+
# row labels right-aligned at x -1.8 | caption y -1.65 | legend (4.6, 2.05)

class B03_FailDifferently(Scene):
    def construct(self):
        title, footer = opening(self, "Fail Differently")
        X0, U = -1.6, 3.0
        self.play(FadeIn(label_at("Error (MAE): one sensor channel vs all three fused", -0.8, 2.05, size=24, maxw=8.0)),
                  FadeIn(label_at("Xi et al. 2025", 4.9, 2.05, color=SOFT, size=20)), run_time=0.5)

        rows = [("Pb²⁺ · graphene FET only", 1.3, 1.3, "+30%"),
                ("Atrazine · SERS only", 0.3, 1.2, "+20%"),
                ("Nanoplastics · QD only", -0.7, 1.4, "+40%")]

        def hb(length, y, color, op=0.9):
            return Rectangle(width=length, height=0.3, stroke_width=0, fill_color=color,
                             fill_opacity=op).move_to([X0 + length / 2, y, 0])

        fused = VGroup(*[hb(U, y - 0.18, INK) for _, y, _, _ in rows])
        grow_from_left(self, fused, run_time=0.8)
        self.play(*[FadeIn(right_label(n, X0 - 0.2, y, size=20)) for n, y, _, _ in rows],
                  FadeIn(label_at("fused", X0 + U + 0.45, rows[2][1] - 0.18, size=18, color=INK)), run_time=0.5)
        self.wait(1.0)

        for n, y, mult, pct in rows:
            b = hb(U * mult, y + 0.18, SPARK)
            grow_from_left(self, b, run_time=0.6)
            self.play(FadeIn(Text(pct, font_size=22, color=SPARK).move_to([0, y + 0.18, 0])
                             .align_to([X0 + U * mult + 0.2, 0, 0], LEFT)), run_time=0.3)
        self.wait(2.0)

        cap = label_at("Fusion beat every single channel, but fusion is not model disagreement", 0, -1.65,
                       size=22, maxw=10.5)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(2.5)
        self.play(Transform(cap, label_at("Combine sources only when they fail independently (as in §3.3)", 0, -1.65,
                                          size=24, maxw=10.5)), run_time=0.6)
        self.wait(2.0)

        kicker = make_kicker("Extra models help only if their mistakes differ")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(2.3)


# B04: Flag the unknown  (~18.4 s)
# classifier card (-3.6, 0.4) w 4.0 h 2.4 -> x -5.6..-1.6, y -0.8..1.6
# autoencoder card (3.6, 0.4) same size -> x 1.6..5.6 | novel dot (0, 0.4) | "new spectrum" (0, 1.1)
# result captions y -1.3 | centre caption y -2.0

class B04_FlagUnknown(Scene):
    def construct(self):
        title, footer = opening(self, "Flag the Unknown")

        clf = make_card(4.0, 2.4, [-3.6, 0.4, 0])
        ae = make_card(4.0, 2.4, [3.6, 0.4, 0])
        grow_from_left(self, clf)
        self.play(FadeIn(label_at("Classifier", -3.6, 1.25, size=24)), run_time=0.3)
        classes = []
        for x, n in ((-4.8, "A"), (-3.6, "B"), (-2.4, "C")):
            c = make_card(0.9, 0.7, [x, 0.1, 0], stroke=SOFT)
            grow_from_point(self, c, run_time=0.3)
            self.add(label_in(c, n, size=24))
            classes.append(c)
        self.play(FadeIn(label_at("knows only trained classes", -3.6, -0.5, color=SOFT, size=20, maxw=3.6)), run_time=0.3)
        self.wait(0.8)

        grow_from_left(self, ae)
        self.play(FadeIn(label_at("Autoencoder", 3.6, 1.25, size=24)), run_time=0.3)
        track = Rectangle(width=3.2, height=0.35, stroke_color=SOFT, stroke_width=2, fill_opacity=0).move_to([3.6, 0.2, 0])
        grow_from_left(self, track, run_time=0.5)
        self.play(FadeIn(label_at("reconstruction error", 3.6, -0.4, color=SOFT, size=20)), run_time=0.3)
        self.wait(0.8)

        dot = Dot([0, 0.4, 0], radius=0.16, color=SPARK)
        grow_from_point(self, dot, run_time=0.5)
        self.play(FadeIn(label_at("new contaminant", 0, 1.1, color=SPARK, size=20, maxw=2.6)), run_time=0.3)
        a_l = Arrow([-0.25, 0.4, 0], [-1.55, 0.25, 0], buff=0, color=SPARK, stroke_width=4)
        a_r = Arrow([0.25, 0.4, 0], [1.55, 0.25, 0], buff=0, color=SPARK, stroke_width=4)
        self.play(GrowArrow(a_l), GrowArrow(a_r), run_time=0.6)

        self.play(classes[1].animate.set_stroke(color=SPARK, width=4),
                  FadeIn(label_at("forced into class B", -3.6, -1.3, color=SPARK, size=22)), run_time=0.6)
        self.wait(1.2)
        fill = Rectangle(width=2.9, height=0.35, stroke_width=0, fill_color=SPARK, fill_opacity=0.9).move_to([3.45, 0.2, 0])
        grow_from_left(self, fill, run_time=0.8)
        self.play(FadeIn(label_at("flagged as unusual", 3.6, -1.3, color=SPARK, size=22)), run_time=0.4)
        self.wait(1.6)

        cap = label_at("For SERS spectra: still not validated", 0, -2.0, color=SPARK, size=24)
        self.play(FadeIn(cap), run_time=0.4)
        self.wait(1.6)
        self.play(Transform(cap, label_at("Precedent: Russo et al. 2020 · sewer sensor data, not spectra", 0, -2.0,
                                          size=22, maxw=10.0)), run_time=0.6)
        self.wait(1.8)

        kicker = make_kicker("Detect the unexpected, but SERS validation is still missing")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.5)
