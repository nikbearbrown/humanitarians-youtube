"""
scenes.py: raman-laser-choice (landscape 16:9)

  B02_TwoLights      sharp Raman peaks, then a broad fluorescence hump buries them (ILLUSTRATIVE)
  B03_FourthPower    relative Raman signal at 532 / 785 / 1064 nm from lambda^-4 only
  B04_ThreeLasers    stacked spectra at three wavelengths; 785 highlighted (ILLUSTRATIVE)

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
FOOTER = "Raman basics · picking a laser"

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


def right_label(s, x_right, y, size=24, color=INK):
    return Text(s, font_size=size, color=color).move_to([0, y, 0]).align_to([x_right, 0, 0], RIGHT)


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


def g(x, mu, s):
    return np.exp(-0.5 * ((x - mu) / s) ** 2)


PEAKS = [(-3.2, 0.12, 0.9), (-1.6, 0.1, 0.6), (-0.4, 0.14, 1.0), (1.3, 0.1, 0.7), (2.9, 0.12, 0.8)]


def peaks(x, scale=1.0):
    return scale * sum(a * g(x, mu, s) for mu, s, a in PEAKS)


def curve_from(fn, x0, x1, base, color=INK, width=3, n=500):
    xs = np.linspace(x0, x1, n)
    c = VMobject(color=color, stroke_width=width)
    c.set_points_as_corners([np.array([x, base + fn(x), 0]) for x in xs])
    return c


def hump_area(fn, x0, x1, base, color=SPARK, op=0.45, n=200):
    xs = np.linspace(x0, x1, n)
    pts = [np.array([x, base + fn(x), 0]) for x in xs] + [np.array([x1, base, 0]), np.array([x0, base, 0])]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=op)


# B02: Two kinds of light  (~14.0 s)
# axis y -1.2, x -5..5 | peaks up to ~-0.2 | with hump (amp 2.0, sigma 2.6, mu 0.5) up to ~1.8
# caption y -1.75 | tag (5.4, -1.75)

class B02_TwoLights(Scene):
    def construct(self):
        title, footer = opening(self, "Two Kinds of Light")
        BASE = -1.2
        axis = Line([-5, BASE, 0], [5, BASE, 0], color=SOFT, stroke_width=3)
        grow_from_left(self, axis, run_time=0.6)
        self.play(FadeIn(label_at("illustrative", 5.4, -1.75, color=SOFT, size=20, slant="ITALIC")), run_time=0.3)

        spec = curve_from(lambda x: peaks(x), -5, 5, BASE)
        grow_from_left(self, spec, run_time=1.2)
        spec.set_z_index(1)
        cap = label_at("Raman: sharp, narrow peaks, the molecular fingerprint", 0, -1.75, size=24, maxw=9.5)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(2.6)

        hump = lambda x: 2.0 * g(x, 0.5, 2.6)
        area = hump_area(hump, -5, 5, BASE, op=0.65)
        flat = area.copy().stretch(0.02, 1).move_to([0, BASE, 0])
        self.add(flat)
        self.play(ReplacementTransform(flat, area),
                  Transform(spec, curve_from(lambda x: peaks(x) + hump(x), -5, 5, BASE)),
                  Transform(cap, label_at("Fluorescence: a broad glow that can be far stronger", 0, -1.75,
                                          color=SPARK, size=24, maxw=9.5)),
                  run_time=1.8)
        self.wait(3.0)

        kicker = make_kicker("The background can bury the fingerprint")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.9)


# B03: The fourth-power rule  (~14.5 s)
# formula y 2.0 | tracks h 3.0 from base -1.3 (top 1.7) at x -3 / 0 / 3, w 1.4
# values y 2.0? no: values placed inside/above bars below formula (y <= 1.85) | wavelength labels y -1.65
# note (3.0, 0.6)

class B03_FourthPower(Scene):
    def construct(self):
        title, footer = opening(self, "The Fourth-Power Rule")
        BASE, H = -1.3, 2.7
        self.play(FadeIn(label_at("Raman signal ∝ 1 / λ⁴", -2.6, 1.95, size=30)),
                  FadeIn(label_at("λ⁻⁴ rule only", 4.4, 1.95, color=SOFT, size=20, slant="ITALIC")), run_time=0.5)

        xs = (-3.0, 0.0, 3.0)
        tracks = VGroup(*[Rectangle(width=1.4, height=H, stroke_color=SOFT, stroke_width=1.5, fill_opacity=0)
                          .move_to([x, BASE + H / 2, 0]) for x in xs])
        grow_from_left(self, tracks, run_time=0.6)
        self.play(*[FadeIn(label_at(f"{w} nm", x, -1.65, size=24)) for w, x in zip((532, 785, 1064), xs)], run_time=0.4)
        self.wait(0.8)

        vals = [1.0, (532 / 785) ** 4, (532 / 1064) ** 4]
        texts = ["1.00", "≈ 0.21", "≈ 0.06"]
        for x, v, t in zip(xs, vals, texts):
            h = max(H * v, 0.04)
            bar = Rectangle(width=1.4, height=h, stroke_width=0, fill_color=SPARK if v < 1 else INK,
                            fill_opacity=0.9).move_to([x, BASE + h / 2, 0])
            seed = bar.copy().stretch_to_fit_height(0.02).move_to([x, BASE, 0])
            self.add(seed)
            self.play(ReplacementTransform(seed, bar), run_time=0.8)
            ty = min(BASE + h + 0.3, 1.35) if v < 1 else 1.0
            self.play(FadeIn(label_at(t, x, ty, color=CARD if v == 1 else INK, size=26)), run_time=0.3)
            self.wait(1.6)

        self.play(FadeIn(label_at("+ a less sensitive\nInGaAs detector", 5.15, 0.2, color=SPARK, size=20, maxw=2.1)),
                  run_time=0.4)
        self.wait(1.6)
        kicker = make_kicker("Redder light: less background, but much less Raman")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.4)


# B04: Three lasers, one sample  (~15.0 s)
# rows: base 1.15 / -0.05 / -1.25, curves x -2.6..4.0 | labels right-aligned at x -2.9
# verdicts at x 5.15 | caption y -1.85? (kept clear of row 3: row 3 max ~-0.9) | box around row 2

ROWS = [(1.15, 0.35, 0.65, 0.0, "532 nm", "buried"),
        (-0.05, 0.35, 0.08, 0.0, "785 nm", "clear"),
        (-1.25, 0.12, 0.0, 0.03, "1064 nm", "faint")]


class B04_ThreeLasers(Scene):
    def construct(self):
        title, footer = opening(self, "Three Lasers, One Sample")
        rng = np.random.default_rng(4)
        curves = []
        for base, pk, hp, noise, name, verdict in ROWS:
            n = rng.normal(0, noise, 400) if noise else np.zeros(400)
            xs = np.linspace(-2.6, 4.0, 400)
            fn_vals = [pk * peaks((x - 0.7) * 1.4) + hp * g(x, 0.8, 1.8) + n[i] for i, x in enumerate(xs)]
            c = VMobject(color=INK, stroke_width=2.5)
            c.set_points_as_corners([np.array([x, base + v, 0]) for x, v in zip(xs, fn_vals)])
            grow_from_left(self, c, run_time=0.8)
            self.play(FadeIn(right_label(name, -2.9, base + 0.25, size=24)), run_time=0.3)
            self.wait(0.9)
            curves.append(c)
        self.play(FadeIn(label_at("illustrative", -4.5, -1.85, color=SOFT, size=20, slant="ITALIC")), run_time=0.3)

        for (base, *_rest), (_, _, _, _, _, verdict), color in zip(ROWS, ROWS, (SPARK, INK, SOFT)):
            self.play(FadeIn(label_at(verdict, 5.15, base + 0.25, color=color, size=24)), run_time=0.3)
            self.wait(0.7)

        box = SurroundingRectangle(curves[1], color=SPARK, buff=0.15, stroke_width=3)
        seed = box.copy().stretch_to_fit_width(0.04).move_to(box.get_left() + RIGHT * 0.02)
        self.add(seed)
        self.play(ReplacementTransform(seed, box), run_time=0.7)
        self.play(FadeIn(label_at("1064 nm: InGaAs detector, longer exposures", 1.3, -1.85, size=20, maxw=6.5)),
                  run_time=0.4)
        self.wait(1.6)

        kicker = make_kicker("785 nm: the most common compromise")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.2)
