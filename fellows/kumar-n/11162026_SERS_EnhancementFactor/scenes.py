"""
scenes.py: enhancement-factor (landscape 16:9) — STEM series 6 of 6

  B02_TheRatio        EF = (I_SERS / N_SERS) / (I_RS / N_RS) built piece by piece;
                      intensities measured, molecule counts estimated (boxed)
  B03_TheDenominator  fixed ILLUSTRATIVE intensities; three N_SERS assumptions -> EF computed
                      on a log axis (5x10^3, 5x10^5, 5x10^7)
  B04_WhichEF         three EF definitions + typical magnitudes from Le Ru et al. 2007
                      (average 10^4-10^6, max single-molecule ~10^10, quoted 10^4-10^14)

Safe area x +/-6.3, y +/-3.4. No text sits on a Line/Arrow/curve.
"""

from manim import *
import numpy as np

PAGE = "#FAF9F5"
INK = "#3D3929"
SOFT = "#7A766A"
SPARK = "#D97757"
FOOTER = "SERS · enhancement factor"

config.background_color = PAGE

SUP = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")


def sci(v):
    e = int(np.floor(np.log10(v)))
    m = v / 10 ** e
    return f"{m:.0f}×10{str(e).translate(SUP)}"


def p10(e):
    return "10" + str(e).translate(SUP)


# ---- illustrative EF computation (B03) ----
I_SERS, I_RS, N_RS = 50_000.0, 2_000.0, 2e10
ASSUME = [(1e8, "all molecules dropped on the spot"),
          (1e6, "a monolayer on the metal only"),
          (1e4, "molecules in hot spots only")]
EFS = [(I_SERS / n) / (I_RS / N_RS) for n, _ in ASSUME]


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


def grow_lines(scene, mobs, run_time=0.6):
    seeds = [m.copy().scale(0.02, about_point=m.get_start()) for m in mobs]
    scene.add(*seeds)
    scene.play(*[ReplacementTransform(s, m) for s, m in zip(seeds, mobs)], run_time=run_time)


def grow_all(scene, mobs, run_time=0.8):
    seeds = VGroup(*[m.copy().scale(0.05) for m in mobs])
    scene.add(seeds)
    scene.play(ReplacementTransform(seeds, VGroup(*mobs)), run_time=run_time)


def grow_wide(scene, m, run_time=0.6):
    s = m.copy().stretch_to_fit_width(0.05)
    scene.add(s)
    scene.play(ReplacementTransform(s, m), run_time=run_time)


def sym(main, sub, x, y, color=INK):
    a = Text(main, font_size=56, color=color, slant="ITALIC")
    b = Text(sub, font_size=26, color=color)
    b.next_to(a, DR, buff=0.04).shift(UP * 0.12)
    g = VGroup(a, b)
    return g.move_to([x, y, 0])


# B02: The ratio  (~14.6 s)
# EF= x -4.7 | left fraction x -2.3 | ÷ x -0.65 | right fraction x 1.0 | rows y 0.95 / 0.35 bar / -0.25 | panel x 4.4

class B02_TheRatio(Scene):
    def construct(self):
        title, footer = opening(self, "An Enhancement Factor Is a Ratio")
        ef = label_at("EF =", -4.7, 0.35, size=48, weight="BOLD")
        self.play(FadeIn(ef), run_time=0.4)

        isers = sym("I", "SERS", -2.3, 0.95, SPARK)
        nsers = sym("N", "SERS", -2.3, -0.25, SPARK)
        bar1 = Line([-3.25, 0.35, 0], [-1.35, 0.35, 0], color=INK, stroke_width=4)
        grow_lines(self, [bar1], run_time=0.5)
        self.play(FadeIn(isers), FadeIn(nsers), run_time=0.4)
        cap = label_at("SERS signal per molecule…", 0, -2.3, size=24)
        self.play(FadeIn(cap), run_time=0.3)
        self.wait(1.3)

        div = label_at("÷", -0.65, 0.35, size=56)
        irs = sym("I", "RS", 1.0, 0.95)
        nrs = sym("N", "RS", 1.0, -0.25)
        bar2 = Line([0.2, 0.35, 0], [1.8, 0.35, 0], color=INK, stroke_width=4)
        self.play(FadeIn(div), run_time=0.3)
        grow_lines(self, [bar2], run_time=0.5)
        self.play(FadeIn(irs), FadeIn(nrs),
                  Transform(cap, label_at("…divided by normal Raman signal per molecule", 0, -2.3, size=24)), run_time=0.4)
        self.wait(1.6)

        u1 = Line(isers.get_corner(DL) + DOWN * 0.08, isers.get_corner(DR) + DOWN * 0.08, color=INK, stroke_width=4)
        u2 = Line(irs.get_corner(DL) + DOWN * 0.08, irs.get_corner(DR) + DOWN * 0.08, color=INK, stroke_width=4)
        grow_lines(self, [u1, u2], run_time=0.5)
        self.play(FadeIn(label_at("I: intensity,\nmeasured on the\nspectrometer", 4.4, 1.1, size=22, maxw=3.4)),
                  Transform(cap, label_at("The two intensities come straight off the instrument", 0, -2.3, size=24)),
                  run_time=0.4)
        self.wait(1.6)

        b1 = SurroundingRectangle(nsers, color=SPARK, stroke_width=4, buff=0.12)
        b2 = SurroundingRectangle(nrs, color=SPARK, stroke_width=4, buff=0.12)
        grow_all(self, [b1, b2], run_time=0.6)
        self.play(FadeIn(label_at("N: molecules probed,\nestimated", 4.4, -0.35, color=SPARK, size=22, maxw=3.4)),
                  Transform(cap, label_at("The two molecule counts are estimates", 0, -2.3, color=SPARK, size=24)),
                  run_time=0.4)
        self.wait(1.4)
        self.play(b1.animate.set_stroke(width=8), b2.animate.set_stroke(width=2), run_time=0.5)
        self.play(Transform(cap, label_at("Hardest of all: molecules actually on the enhancing surface", 0, -2.3,
                                          color=SPARK, size=24, maxw=11.0)), run_time=0.4)
        self.wait(1.2)
        kicker = make_kicker("Measured on top, estimated underneath")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.2)


# B03: The denominator  (~17.4 s)
# data panel x -3.6 (y 1.75/1.3/0.85) | assumption x 3.3 y 1.6 | EF readout x 3.3 y 0.7
# log axis y -1.0, exponents 2..10 -> x -5.6..5.6 | bar y -1.0..-0.6

AX_Y = -1.0


def ex(e):
    return -5.6 + (e - 2) * 1.4


def ef_bar(v):
    x1 = ex(np.log10(v))
    return Rectangle(width=x1 - ex(2), height=0.4, stroke_width=0, fill_color=SPARK, fill_opacity=1.0) \
        .move_to([(ex(2) + x1) / 2, AX_Y + 0.22, 0])


class B03_TheDenominator(Scene):
    def construct(self):
        title, footer = opening(self, "Same Spectra, Different Count")
        data = VGroup(label_at(f"I(SERS) = {I_SERS:,.0f} counts", -3.6, 1.75, size=22, maxw=4.6),
                      label_at(f"I(RS) = {I_RS:,.0f} counts", -3.6, 1.3, size=22, maxw=4.6),
                      label_at(f"N(RS) = {sci(N_RS)} molecules", -3.6, 0.85, size=22, maxw=4.6))
        self.play(FadeIn(data), FadeIn(label_at("illustrative numbers, held fixed", -3.6, 0.35, color=SOFT, size=18,
                                                slant="ITALIC")), run_time=0.5)
        axis = Line([ex(2), AX_Y, 0], [ex(10), AX_Y, 0], color=INK, stroke_width=2.5)
        grow_lines(self, [axis], run_time=0.6)
        ticks = VGroup(*[Line([ex(e), AX_Y - 0.08, 0], [ex(e), AX_Y - 0.2, 0], color=INK, stroke_width=2)
                         for e in range(2, 11, 2)])
        grow_lines(self, list(ticks), run_time=0.3)
        self.play(FadeIn(VGroup(*[label_at(p10(e), ex(e), AX_Y - 0.45, color=SOFT, size=20) for e in range(2, 11, 2)])),
                  FadeIn(label_at("enhancement factor (log scale)", 0, AX_Y - 0.85, color=SOFT, size=20)), run_time=0.4)
        cap = label_at("Only the molecule count N(SERS) changes", 0, -2.5, size=24)
        self.play(FadeIn(cap), run_time=0.3)
        self.wait(1.0)

        bar, ro, asm = None, None, None
        for k, ((n, desc), v) in enumerate(zip(ASSUME, EFS)):
            new_asm = label_at(f"N(SERS) = {sci(n)}\n{desc}", 3.3, 1.55, color=SPARK, size=22, maxw=5.4)
            new_ro = label_at(f"EF ≈ {sci(v)}", 3.3, 0.55, size=40, weight="BOLD")
            new_bar = ef_bar(v)
            if bar is None:
                bar, ro, asm = new_bar, new_ro, new_asm
                self.play(FadeIn(asm), run_time=0.4)
                grow_wide(self, bar, run_time=0.8)
                self.play(FadeIn(ro), run_time=0.3)
            else:
                self.play(Transform(asm, new_asm), run_time=0.4)
                self.play(Transform(bar, new_bar), Transform(ro, new_ro), run_time=0.9)
            self.wait(2.2)

        self.play(Transform(cap, label_at("Same data, four orders of magnitude apart", 0, -2.5, color=SPARK, size=24)),
                  run_time=0.4)
        self.wait(1.2)
        kicker = make_kicker("The count you assume sets the EF you report")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.6)


# B04: Which EF?  (~18.4 s)
# cards x -3.1 (w 5.6), y 1.3 / 0.05 / -1.2 | vertical log axis x 1.6, e 4..14 -> y -1.8..1.8 | labels x 4.25

VX = 1.6


def vy(e):
    return -1.8 + (e - 4) * 0.36


def card(y, color):
    return Rectangle(width=5.6, height=1.0, stroke_color=color, stroke_width=3).move_to([-3.1, y, 0])


class B04_WhichEF(Scene):
    def construct(self):
        title, footer = opening(self, "Which Enhancement Factor?")
        defs = [(1.3, "Substrate EF", "averaged over the whole surface", INK),
                (0.05, "Analytical EF", "signal per concentration, no molecule count", INK),
                (-1.2, "Single-molecule EF", "one molecule, at one spot", SPARK)]
        cap = label_at("There is more than one enhancement factor", 0, -2.55, size=24)
        self.play(FadeIn(cap), run_time=0.3)
        for y, name, desc, c in defs:
            cd = card(y, c)
            grow_wide(self, cd, run_time=0.5)
            self.play(FadeIn(label_at(name, -3.1, y + 0.2, color=c, size=24, weight="BOLD", maxw=5.2)),
                      FadeIn(label_at(desc, -3.1, y - 0.22, color=SOFT, size=20, maxw=5.2)), run_time=0.3)
            self.wait(1.8)

        ax = Line([VX, vy(4), 0], [VX, vy(14), 0], color=INK, stroke_width=2.5)
        grow_lines(self, [ax], run_time=0.5)
        self.play(FadeIn(VGroup(*[label_at(p10(e), VX - 0.55, vy(e), color=SOFT, size=18) for e in range(4, 15, 2)])),
                  Transform(cap, label_at("Typical sizes (Le Ru et al., 2007)", 0, -2.55, size=24)), run_time=0.4)

        band = Rectangle(width=0.36, height=vy(6) - vy(4), stroke_width=0, fill_color=INK, fill_opacity=1.0) \
            .move_to([VX + 0.35, (vy(4) + vy(6)) / 2, 0])
        grow_all(self, [band], run_time=0.5)
        self.play(FadeIn(label_at(f"typical average\n{p10(4)}–{p10(6)}", 4.25, vy(5), size=20, maxw=3.4)), run_time=0.3)
        self.wait(2.0)
        sm = Dot([VX + 0.35, vy(10), 0], radius=0.14, color=SPARK)
        grow_all(self, [sm], run_time=0.4)
        self.play(FadeIn(label_at(f"max single-molecule\n~{p10(10)}", 4.25, vy(10), color=SPARK, size=20, maxw=3.4)),
                  run_time=0.3)
        self.wait(2.0)
        rng = Rectangle(width=0.16, height=vy(14) - vy(4), stroke_color=SOFT, stroke_width=3) \
            .move_to([VX + 0.85, (vy(4) + vy(14)) / 2, 0])
        grow_all(self, [rng], run_time=0.5)
        self.play(FadeIn(label_at(f"quoted in papers\n{p10(4)} to {p10(14)}", 4.35, vy(13.2), color=SOFT, size=20,
                                  maxw=3.2)),
                  Transform(cap, label_at("Comparing an average with a maximum misleads by orders of magnitude", 0,
                                          -2.55, color=SPARK, size=24, maxw=11.5)), run_time=0.4)
        self.wait(2.8)
        kicker = make_kicker("Name the EF, then compare like with like")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.6)
