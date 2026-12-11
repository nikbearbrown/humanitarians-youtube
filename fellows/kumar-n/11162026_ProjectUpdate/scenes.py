"""
scenes.py: week-2026-11-16 (landscape 16:9) — §6 Conclusion

  B02_TheAnswer     balance tips from "algorithm" to "evidence"; then tier pyramid (SCHEMATIC)
  B03_SixPractices  six practice cards tick in
  B04_WhoCloses     routine lab practices feed the upper tiers (SCHEMATIC)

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
FOOTER = "Week of Nov 16 · Paper 2 · §6 Conclusion"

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


def make_card(w, h, center, stroke=INK, fill=CARD, op=1.0):
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h, stroke_color=stroke, stroke_width=2.5,
                         fill_color=fill, fill_opacity=op)
    return r.move_to(center)


def label_in(card, s, size=22, color=INK, pad=0.3):
    t = Text(s, font_size=size, color=color, line_spacing=0.8)
    fit(t, card.width - pad)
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


def tier_block(y0, y1, w0, w1, cx, color, op):
    """Trapezoid from bottom width w0 at y0 to top width w1 at y1."""
    return Polygon([cx - w0 / 2, y0, 0], [cx + w0 / 2, y0, 0], [cx + w1 / 2, y1, 0], [cx - w1 / 2, y1, 0],
                   stroke_color=INK, stroke_width=2, fill_color=color, fill_opacity=op)


# B02: The answer  (~17.0 s)
# phase 1: pivot (0, 0.9); beam w 8 h 0.12; pans (+/-3.6, 0.2) w 2.6 h 0.7; fulcrum below pivot
#          total tilt -18 deg -> right pan ~ -1.0, left pan ~ 1.4 | caption y -2.0
# phase 2: pyramid x centre 0: bottom y -1.4..-0.4, mid -0.4..0.6, top 0.6..1.6 | caption y -2.0

class B02_TheAnswer(Scene):
    def construct(self):
        title, footer = opening(self, "Algorithm or Evidence?")
        pivot = np.array([0, 0.9, 0])

        beam = Rectangle(width=8.0, height=0.12, stroke_width=0, fill_color=INK, fill_opacity=0.9).move_to(pivot)
        lp = make_card(2.6, 0.7, [-3.6, 0.2, 0], stroke=SOFT)
        rp = make_card(2.6, 0.7, [3.6, 0.2, 0], stroke=SPARK)
        fulcrum = Polygon([0, 0.84, 0], [-0.45, 0.0, 0], [0.45, 0.0, 0], stroke_width=0,
                          fill_color=SOFT, fill_opacity=0.9)
        grow_from_left(self, beam, run_time=0.7)
        grow_from_point(self, fulcrum, run_time=0.4)
        grow_from_point(self, VGroup(lp, rp), run_time=0.5)
        ll, rl = label_in(lp, "algorithm", 26), label_in(rp, "evidence", 26, SPARK)
        self.play(FadeIn(ll), FadeIn(rl), run_time=0.3)
        arm = VGroup(beam, lp, rp, ll, rl)
        self.wait(0.6)

        findings = ["§3 · Classical methods stay competitive at typical sample sizes",
                    "§4 · No general advantage shown for transformers",
                    "§5 · Monitoring shown only short-term, in multi-modal systems"]
        cap = None
        for f in findings:
            new = label_at(f, 0, -2.0, size=24, maxw=10.5)
            anims = [Rotate(arm, angle=-6 * DEGREES, about_point=pivot)]
            anims.append(FadeIn(new) if cap is None else Transform(cap, new))
            self.play(*anims, run_time=0.9)
            if cap is None:
                cap = new
            self.wait(1.4)

        self.play(FadeOut(arm), FadeOut(fulcrum), FadeOut(cap), run_time=0.5)
        t3 = tier_block(-1.4, -0.4, 7.0, 5.4, 0, SOFT, 0.45)
        t2 = tier_block(-0.4, 0.6, 5.4, 3.8, 0, CARD, 1.0)
        t1 = tier_block(0.6, 1.6, 3.8, 2.2, 0, CARD, 1.0)
        for t, lab in ((t3, "Tier 3 · most studies"), (t2, "Tier 2 · a few"), (t1, "Tier 1\nnone in this review")):
            grow_from_left(self, t, run_time=0.5)
            self.add(label_at(lab, 0, t.get_center()[1], size=20 if "\n" in lab else 22, maxw=2.0 if "\n" in lab else 3.4))
        self.play(t1.animate.set_stroke(color=SPARK, width=4), run_time=0.4)
        self.play(FadeIn(label_at("Accuracies above 90% show promise, not deployment readiness", 0, -2.0,
                                  size=24, maxw=10.5)), run_time=0.5)
        self.wait(1.4)

        kicker = make_kicker("The bottleneck is evidence, not algorithms")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.0)


# B03: Six practices  (~16.6 s)
# cards w 5.6 h 0.65: left x -3.2 (x -6.0..-0.4), right x 3.2 (0.4..6.0); rows y 1.45 / 0.55 / -0.35
# check dots at card-left + 0.35 | text offset right | caption y -1.35

PRACTICES = ["Fit preprocessing on training data only",
             "Split by sample, not by spectrum",
             "Hold out a substrate batch and instrument",
             "Report preprocessing parameters",
             "Compare against a tuned classical baseline",
             "State the validation tier of every claim"]


class B03_SixPractices(Scene):
    def construct(self):
        title, footer = opening(self, "Six Practices")
        rows = (1.45, 0.55, -0.35)
        for i, text in enumerate(PRACTICES):
            cx = -3.2 if i < 3 else 3.2
            y = rows[i % 3]
            card = make_card(5.6, 0.65, [cx, y, 0], stroke=SOFT)
            grow_from_left(self, card, run_time=0.45)
            dot = Circle(radius=0.13, stroke_width=0, fill_color=SPARK, fill_opacity=0.95).move_to([cx - 2.45, y, 0])
            lab = Text(f"{i + 1}. {text}", font_size=20, color=INK)
            fit(lab, 4.6)
            lab.move_to([cx + 0.25, y, 0])
            self.play(FadeIn(lab), run_time=0.3)
            grow_from_point(self, dot, run_time=0.3)
            self.wait(0.95)

        cap = label_at("Most need no new methods", 0, -1.35, color=SPARK, size=28)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(1.4)

        kicker = make_kicker("Better evidence is mostly a matter of practice")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.4)


# B04: Who can close it  (~14.6 s)
# headers y 2.0 at x -3.6 / 3.4 | lab cards w 4.6 h 0.6 at x -3.6 (x -5.9..-1.3), rows y 1.35/0.55/-0.25/-1.05
# arrow y 0.15, x -1.1..1.4 | pyramid cx 3.4: bottom -1.3..-0.5 (w 4.0->3.0), mid -0.5..0.3, top 0.3..1.1
# caption y -2.0

class B04_WhoCloses(Scene):
    def construct(self):
        title, footer = opening(self, "Who Can Close the Gap")
        self.play(FadeIn(label_at("Routine lab practice", -3.6, 2.0, size=24)),
                  FadeIn(label_at("What higher tiers need", 3.4, 2.0, size=24)), run_time=0.4)

        items = ["Independent substrate batches", "Samples over extended periods",
                 "Reference concentrations, independent method", "Documented acquisition conditions"]
        for t, y in zip(items, (1.35, 0.55, -0.25, -1.05)):
            c = make_card(4.6, 0.6, [-3.6, y, 0], stroke=SOFT)
            grow_from_left(self, c, run_time=0.45)
            self.play(FadeIn(label_in(c, t, 20)), run_time=0.3)
            self.wait(0.5)

        t3 = tier_block(-1.3, -0.5, 4.0, 3.0, 3.4, SOFT, 0.45)
        t2 = tier_block(-0.5, 0.3, 3.0, 2.0, 3.4, CARD, 1.0)
        t1 = tier_block(0.3, 1.1, 2.0, 1.0, 3.4, CARD, 1.0)
        grow_from_left(self, VGroup(t3, t2, t1), run_time=0.8)
        for t, lab in ((t3, "Tier 3"), (t2, "Tier 2"), (t1, "Tier 1")):
            self.add(label_at(lab, 3.4, t.get_center()[1], size=20))
        self.wait(0.6)

        arrow = Arrow([-1.1, 0.15, 0], [1.4, 0.15, 0], buff=0, color=SPARK, stroke_width=5)
        self.play(GrowArrow(arrow), run_time=0.6)
        self.play(t2.animate.set_fill(color=SPARK, opacity=0.5), run_time=0.6)
        self.play(t1.animate.set_fill(color=SPARK, opacity=0.5), run_time=0.6)
        self.wait(1.2)

        self.play(FadeIn(label_at("Chemists already have these skills", 0, -2.0, size=26)), run_time=0.5)
        self.wait(1.2)

        kicker = make_kicker("The people who can close the gap are already in the lab")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.8)
