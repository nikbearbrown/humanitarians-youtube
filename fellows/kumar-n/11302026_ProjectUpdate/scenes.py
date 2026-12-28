"""
scenes.py: week-2026-11-30 (landscape 16:9) — feedback received; a fork in the road

  B02_CrowdedField  "This review" among generic prior-review cards; distinctive idea vs evidence (SCHEMATIC)
  B03_TheFork       narrative review vs systematic audit
  B04_FixList       eight fix categories; one done (email), the rest pending

Kept deliberately general at the author's request: no journal names, no named prior reviews.
Lessons baked in: string weights, footer->kicker from t=0, helper-built labels,
fills >= 0.4 opacity, wide content early, scene ~1 s under audio (~3.3 words/s).
Safe area x +/-6.3, y +/-3.4. No text sits on a Line/Arrow/curve.
"""

from manim import *

PAGE = "#FAF9F5"
INK = "#3D3929"
SOFT = "#7A766A"
SPARK = "#D97757"
CARD = "#FFFFFF"
FOOTER = "Week of Nov 30 · Paper 2 · feedback and next steps"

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


def label_at(s, x, y, color=INK, size=24, maxw=8.8, weight="NORMAL"):
    c = Text(s, font_size=size, color=color, weight=weight, line_spacing=0.8)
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


# B02: A crowded field  (~14.9 s)
# prior cards w 2.6 h 0.6 at x +/-4.5, y 1.4 / 0.3 / -0.8 | centre card (0, 0.3) w 3.4 h 1.0
# caption y -1.75

class B02_CrowdedField(Scene):
    def construct(self):
        title, footer = opening(self, "A Crowded Field")
        priors = [make_card(2.6, 0.6, [x, y, 0], stroke=SOFT) for x in (-4.5, 4.5) for y in (1.4, 0.3, -0.8)]
        grow_from_left(self, VGroup(*priors), run_time=0.8)
        self.play(*[FadeIn(label_in(c, "prior review", 20, SOFT)) for c in priors], run_time=0.3)
        self.wait(1.5)

        me = make_card(3.4, 1.0, [0, 0.3, 0], stroke=INK)
        grow_from_point(self, me, run_time=0.6)
        self.play(FadeIn(label_in(me, "This review", 26)), run_time=0.3)
        self.wait(1.2)
        self.play(me.animate.set_stroke(color=SPARK, width=4), run_time=0.5)

        cap = label_at("Distinctive: an evidence-tier framework focused on leakage", 0, -1.75, size=24, maxw=10.5)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(3.0)
        self.play(Transform(cap, label_at("Applied to a small, hand-picked set: an opinion, not yet a finding", 0, -1.75,
                                          color=SPARK, size=24, maxw=10.5)), run_time=0.6)
        self.wait(3.0)
        kicker = make_kicker("Say clearly what this review adds")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.0)


# B03: The fork  (~15.5 s)
# top card (0, 1.45) w 3.4 h 0.7 | arrows from (+/-0.6, 1.05) to (+/-2.6, 0.65)
# path cards w 5.0 h 1.5 at (+/-3.3, -0.15) -> y -0.9..0.6 | detail lines y -1.4

class B03_TheFork(Scene):
    def construct(self):
        title, footer = opening(self, "A Fork in the Road")
        top = make_card(3.4, 0.7, [0, 1.45, 0])
        grow_from_left(self, top, run_time=0.6)
        self.play(FadeIn(label_in(top, "Next version of the paper", 22)), run_time=0.3)
        self.wait(0.8)

        a_l = Arrow([-0.6, 1.05, 0], [-2.6, 0.65, 0], buff=0, color=SOFT, stroke_width=4)
        a_r = Arrow([0.6, 1.05, 0], [2.6, 0.65, 0], buff=0, color=SOFT, stroke_width=4)
        self.play(GrowArrow(a_l), GrowArrow(a_r), run_time=0.6)

        left = make_card(5.0, 1.5, [-3.3, -0.15, 0], stroke=SOFT)
        grow_from_left(self, left, run_time=0.6)
        self.play(FadeIn(label_at("Narrative review", -3.3, 0.2, size=26, weight="BOLD", maxw=4.6)),
                  FadeIn(label_at("sharper, positioned against earlier reviews", -3.3, -0.45, size=20, maxw=4.6)),
                  run_time=0.4)
        self.wait(2.5)

        right = make_card(5.0, 1.5, [3.3, -0.15, 0], stroke=SPARK)
        grow_from_left(self, right, run_time=0.6)
        self.play(FadeIn(label_at("Systematic audit", 3.3, 0.2, color=SPARK, size=26, weight="BOLD", maxw=4.6)),
                  FadeIn(label_at("code a random sample of published studies", 3.3, -0.45, size=20, maxw=4.6)),
                  run_time=0.4)
        self.wait(2.5)

        self.play(FadeIn(label_at("a review article", -3.3, -1.4, color=SOFT, size=22)), run_time=0.4)
        self.play(FadeIn(label_at("a research article: does weaker validation", 3.3, -1.3, color=SPARK, size=20, maxw=5.0)),
                  FadeIn(label_at("go with higher reported accuracy?", 3.3, -1.65, color=SPARK, size=20, maxw=5.0)),
                  run_time=0.4)
        self.wait(2.6)
        kicker = make_kicker("Same framework. Two very different papers.")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.2)


# B04: The fix list  (~16.1 s)
# cards w 5.6 h 0.6: left x -3.2, right x 3.2; rows y 1.5 / 0.75 / 0.0 / -0.75 | caption y -1.6

FIXES = ["Corresponding-author email updated",
         "Author contributions and competing interests",
         "Paragraph positioning against earlier reviews",
         "A clear rule for assigning tiers",
         "Preprocessing table vs 'not a checklist'",
         "Two leakage gaps to close",
         "A tighter scope for the monitoring section",
         "Stronger evidence in one subsection"]


class B04_FixList(Scene):
    def construct(self):
        title, footer = opening(self, "The Fix List")
        rows = (1.5, 0.75, 0.0, -0.75)
        for i, text in enumerate(FIXES):
            cx = -3.2 if i < 4 else 3.2
            y = rows[i % 4]
            done = i == 0
            card = make_card(5.6, 0.6, [cx, y, 0], stroke=SPARK if done else SOFT)
            grow_from_left(self, card, run_time=0.4)
            self.play(FadeIn(fit(Text(text, font_size=19, color=INK), 4.9).move_to([0, y, 0])
                             .align_to([cx - 2.3, 0, 0], LEFT)), run_time=0.25)
            dot = Circle(radius=0.12, stroke_color=SPARK, stroke_width=2.5,
                         fill_color=SPARK, fill_opacity=0.95 if done else 0.0).move_to([cx - 2.55, y, 0])
            grow_from_point(self, dot, run_time=0.25)
            self.wait(0.65)

        self.play(FadeIn(label_at("Done: 1 of 8 · the rest wait on the meeting", 0, -1.6, color=SPARK, size=26)),
                  run_time=0.5)
        self.wait(1.0)
        kicker = make_kicker("Status: waiting on the decision")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.6)
