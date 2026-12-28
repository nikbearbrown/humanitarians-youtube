"""
scenes.py: week-2026-10-26 (landscape 16:9) — §5.1 Continuous Monitoring

  B02_NeedsMemory    one-off spike vs sustained rise; per-spectrum vs temporal model (ILLUSTRATIVE)
  B03_DriftMeasured  3-channel chip; timeline 72 h lab -> 24 h river -> weeks untested (NOT TO SCALE)
  B04_EdgeProcess    1,440 spectra/day -> edge computer (31 ms, <12 W) -> alerts only

Lessons baked in: string weights, footer->kicker from t=0, helper-built labels,
fills >= 0.4 opacity, wide content early, scene ~1 s under audio (~3.1 words/s).
Safe area x +/-6.3, y +/-3.4. No text sits on a Line/Arrow/curve.
"""

from manim import *
import numpy as np

PAGE = "#FAF9F5"
INK = "#3D3929"
SOFT = "#7A766A"
SPARK = "#D97757"
CARD = "#FFFFFF"
FOOTER = "Week of Oct 26 · Paper 2 · §5.1 Continuous Monitoring"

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


# B02: Why monitoring needs memory  (~16.7 s; narration ~55 words ≈ 17.7 s)
# ILLUSTRATIVE. row 1 baseline y 0.7 (spike to ~1.5 at x 0) | row 2 baseline y -1.2 (rises to -0.4)
# labels (-4.2, 1.85) / (-4.2, 0.05) | caption y -1.85 | tag (5.4, -1.85)

XS = np.arange(-5.0, 5.0001, 0.1)


def _series(fn):
    c = VMobject(color=INK, stroke_width=3)
    c.set_points_as_corners([np.array([x, fn(x), 0]) for x in XS])
    return c


class B02_NeedsMemory(Scene):
    def construct(self):
        title, footer = opening(self, "Why Monitoring Needs Memory")
        rng = np.random.default_rng(5)
        n1 = rng.normal(0, 0.04, len(XS))
        n2 = rng.normal(0, 0.04, len(XS))
        idx = {round(x, 1): i for i, x in enumerate(XS)}

        spike = lambda x: 0.7 + n1[idx[round(x, 1)]] + 0.8 * np.exp(-0.5 * (x / 0.12) ** 2)
        rise = lambda x: -1.2 + n2[idx[round(x, 1)]] + 0.8 / (1 + np.exp(-(x - 0.3) * 4))

        r1 = _series(spike)
        grow_from_left(self, r1, run_time=1.0)
        self.play(FadeIn(label_at("one-off noise spike", -4.2, 1.85, size=22, maxw=3.4)), run_time=0.4)
        r2 = _series(rise)
        grow_from_left(self, r2, run_time=1.0)
        self.play(FadeIn(label_at("real, sustained event", -4.2, 0.05, size=22, maxw=3.4)),
                  FadeIn(label_at("illustrative", 5.4, -1.85, color=SOFT, size=20, slant="ITALIC")), run_time=0.4)
        self.wait(2.0)

        d1 = Dot([0, 1.5, 0], radius=0.14, color=SPARK)
        d2 = Dot([0.6, -0.55, 0], radius=0.14, color=SPARK)
        cap = label_at("Per-spectrum model: flags both", 0, -1.85)
        self.play(GrowFromCenter(d1), GrowFromCenter(d2), FadeIn(cap), run_time=0.5)
        self.wait(2.5)

        box = SurroundingRectangle(VGroup(*[Dot([x, rise(x), 0]) for x in np.arange(0.3, 5.0, 0.1)]),
                                   color=SPARK, buff=0.15, stroke_width=3)
        seed = box.copy().stretch_to_fit_width(0.04).move_to(box.get_left() + RIGHT * 0.02)
        self.add(seed)
        self.play(d1.animate.scale(0.3).set_color(SOFT), ReplacementTransform(seed, box),
                  Transform(cap, label_at("Temporal model: ignores the blip, keeps the trend", 0, -1.85)),
                  run_time=1.0)
        self.wait(3.5)

        kicker = make_kicker("Memory separates real events from one-off noise")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(2.3)


# B03: Drift, now measured  (~19.0 s; narration ~62 words ≈ 20 s)
# source label y 2.05 | chips y 1.3 (h 0.6) at x -3.6 / 0 / 3.6 (w 2.8)
# track y -0.4 (h 0.3): lab x -5.5..-2.5, river -2.5..0.0, weeks 0.0..5.5
# labels: lab (-4.0, 0.2), river (-1.25, -1.0), weeks (2.75, 0.2) | caption y -1.85 | tag (5.4, -1.85)

class B03_DriftMeasured(Scene):
    def construct(self):
        title, footer = opening(self, "Drift: Now Measured")
        self.play(FadeIn(label_at("Xi, Nicolas & Wei, 2025 · Water", 0, 2.05, color=SOFT, size=22)), run_time=0.4)

        chips = []
        for x, name, stroke in ((-3.6, "Graphene FET", SOFT), (0.0, "SERS", SPARK), (3.6, "Quantum dots", SOFT)):
            c = make_card(2.8, 0.6, [x, 1.3, 0], stroke=stroke)
            grow_from_left(self, c, run_time=0.6)
            chips.append((c, name))
        self.play(*[FadeIn(label_in(c, n, size=22)) for c, n in chips], run_time=0.5)
        self.wait(1.5)

        def seg(x0, x1, color, op):
            return Rectangle(width=x1 - x0, height=0.3, stroke_color=color, stroke_width=2,
                             fill_color=color, fill_opacity=op).move_to([(x0 + x1) / 2, -0.4, 0])

        lab = seg(-5.5, -2.5, INK, 0.85)
        grow_from_left(self, lab, run_time=0.9)
        self.play(FadeIn(label_at("72 h lab test: SERS changed < 1.6%", -4.0, 0.2, size=22, maxw=3.0)), run_time=0.4)
        self.wait(2.5)

        river = seg(-2.5, 0.0, INK, 0.6)
        grow_from_left(self, river, run_time=0.8)
        self.play(FadeIn(label_at("24 h in a real river", -1.25, -1.0, size=22, maxw=2.5)), run_time=0.4)
        self.wait(2.0)

        weeks = seg(0.0, 5.5, SPARK, 0.4)
        grow_from_left(self, weeks, run_time=0.9)
        self.play(FadeIn(label_at("weeks, as wastewater needs: untested", 2.75, 0.2, color=SPARK, size=22, maxw=5.0)),
                  run_time=0.4)
        self.wait(2.5)

        self.play(chips[1][0].animate.set_stroke(width=5),
                  FadeIn(label_at("SERS is one of three channels in this system", 0, -1.85)),
                  FadeIn(label_at("not to scale", 5.4, -1.85, color=SOFT, size=20, slant="ITALIC")),
                  run_time=0.5)
        self.wait(1.5)

        kicker = make_kicker("Measured for days. Weeks are still untested.")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.4)


# B04: Process at the edge  (~15.3 s; narration ~50 words ≈ 16 s)
# spectra squares x -5.5..-2.6, y 0.3 | label (-4.0, 1.25)
# edge card x -1.6..1.6, y -0.5..1.1 | cloud card x 3.0..5.6, y -0.3..0.9
# arrows y 0.3 | "alerts only" (2.3, 1.5) | caption y -1.85

class B04_EdgeProcess(Scene):
    def construct(self):
        title, footer = opening(self, "Process at the Edge")

        spectra = VGroup(*[Square(side_length=0.18, stroke_width=0, fill_color=SOFT, fill_opacity=0.9)
                           .move_to([-5.5 + 0.26 * i, 0.3, 0]) for i in range(12)])
        grow_from_left(self, spectra, run_time=1.0)
        self.play(FadeIn(label_at("1,440 spectra / day / site", -4.0, 1.25, size=22, maxw=3.4)), run_time=0.4)
        self.wait(1.2)

        edge = make_card(3.2, 1.6, [0, 0.3, 0], stroke=SPARK)
        grow_from_left(self, edge)
        self.play(FadeIn(label_in(edge, "Edge computer\n31 ms · < 12 W", size=24)), run_time=0.5)
        a1 = Arrow([-2.45, 0.3, 0], [-1.7, 0.3, 0], buff=0, color=SOFT, stroke_width=4)
        self.play(GrowArrow(a1), run_time=0.5)
        self.wait(1.5)

        self.play(spectra.animate.scale(0.1).move_to([-1.4, 0.3, 0]).set_opacity(0), run_time=1.2)

        cloud = make_card(2.6, 1.2, [4.3, 0.3, 0])
        grow_from_left(self, cloud)
        self.play(FadeIn(label_in(cloud, "Central\nsystem", size=24)), run_time=0.4)
        a2 = Arrow([1.7, 0.3, 0], [2.9, 0.3, 0], buff=0, color=SPARK, stroke_width=4)
        self.play(GrowArrow(a2), FadeIn(label_at("alerts only", 2.3, 1.5, color=SPARK, size=22)), run_time=0.5)

        alerts = VGroup(Dot([1.75, 0.3, 0], radius=0.09, color=SPARK), Dot([1.95, 0.3, 0], radius=0.09, color=SPARK))
        self.add(alerts)
        self.play(alerts.animate.move_to([3.1, 0.3, 0]).set_opacity(0), run_time=1.2)
        self.wait(1.5)

        self.play(FadeIn(label_at("Xi et al.: CNN-LSTM ran on a small onboard computer, on battery", 0, -1.85,
                                  size=24, maxw=10.5)), run_time=0.5)
        self.wait(1.0)

        kicker = make_kicker("Process locally. Send only what matters.")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.3)
