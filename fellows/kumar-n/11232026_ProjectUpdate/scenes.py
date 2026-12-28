"""
scenes.py: week-2026-11-23 (landscape 16:9) — whole-paper review + Overleaf submission draft

  B02_FourReasons      Accuracy / Consistency / Readability / Completeness cards
  B03_SourceDisagreed  "draft said -> source says" rows
  B04_TiersEven        Huang's 66,000 spectra shrink to Tier 3; Dong approaches Tier 2 (SCHEMATIC)
  B05_DocsToOverleaf   Google Docs page with [U-xx] codes -> LaTeX page checklist (SCHEMATIC)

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
FOOTER = "Week of Nov 23 · Paper 2 · full review and submission draft"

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


def label_at(s, x, y, color=INK, size=24, maxw=8.8, slant="NORMAL", weight="NORMAL"):
    c = Text(s, font_size=size, color=color, slant=slant, weight=weight, line_spacing=0.8)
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
    return Polygon([cx - w0 / 2, y0, 0], [cx + w0 / 2, y0, 0], [cx + w1 / 2, y1, 0], [cx - w1 / 2, y1, 0],
                   stroke_color=INK, stroke_width=2, fill_color=color, fill_opacity=op)


# B02: Four reasons  (~14.6 s)
# cards w 5.6 h 1.6 at (+/-3.2, 0.95) and (+/-3.2, -0.85) -> y 0.15..1.75 / -1.65..-0.05

REASONS = [("Accuracy", "Cited studies checked against the originals"),
           ("Consistency", "The paper's own tiers applied evenly"),
           ("Readability", "Terms defined for chemists; notes removed"),
           ("Completeness", "Abstract, conclusion, declarations added")]


class B02_FourReasons(Scene):
    def construct(self):
        title, footer = opening(self, "Four Reasons for Every Change")
        for (head, ex), (x, y) in zip(REASONS, [(-3.2, 0.95), (3.2, 0.95), (-3.2, -0.85), (3.2, -0.85)]):
            c = make_card(5.6, 1.6, [x, y, 0], stroke=SPARK)
            grow_from_left(self, c, run_time=0.6)
            self.play(FadeIn(label_at(head, x, y + 0.35, color=SPARK, size=28, weight="BOLD", maxw=5.0)),
                      FadeIn(label_at(ex, x, y - 0.3, size=20, maxw=5.0)), run_time=0.4)
            self.wait(2.1)
        kicker = make_kicker("Same argument. Stronger footing.")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.6)


# B03: When the source disagreed  (~16.0 s)
# headers y 2.0 at x -3.2 / 3.2 | rows y 1.2 / 0.3 / -0.6 / -1.5
# left cards x -5.7..-0.7, right cards x 0.7..5.7 (w 5.0 h 0.65) | arrows x -0.55..0.55

FIXES = [("[U-51] cited as Hajikhani et al.", "Actually Hegde et al."),
         ("[U-23] used as a PCA-LDA example", "Actually an SVM study"),
         ("Ho et al. used as a SERS example", "Conventional Raman, not SERS"),
         ("Russo et al.: missed anomalies shown", "The authors' hypothesis, not shown")]


class B03_SourceDisagreed(Scene):
    def construct(self):
        title, footer = opening(self, "When the Source Disagreed")
        self.play(FadeIn(label_at("Draft said", -3.2, 2.0, color=SOFT, size=26)),
                  FadeIn(label_at("Source says", 3.2, 2.0, color=SPARK, size=26)), run_time=0.4)
        for (old, new), y in zip(FIXES, (1.2, 0.3, -0.6, -1.5)):
            lc = make_card(5.0, 0.65, [-3.2, y, 0], stroke=SOFT)
            grow_from_left(self, lc, run_time=0.5)
            self.play(FadeIn(label_in(lc, old, 20, SOFT)), run_time=0.3)
            arrow = Arrow([-0.55, y, 0], [0.55, y, 0], buff=0, color=SPARK, stroke_width=4)
            self.play(GrowArrow(arrow), run_time=0.4)
            rc = make_card(5.0, 0.65, [3.2, y, 0], stroke=SPARK)
            grow_from_left(self, rc, run_time=0.5)
            self.play(FadeIn(label_in(rc, new, 20)), run_time=0.3)
            self.wait(1.25)
        kicker = make_kicker("Every reference reread against the original paper")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.4)


# B04: Tiers, applied evenly  (~16.2 s)
# left: Huang bar y 1.2 (x from -5.8), label (-3.3, 1.75)
# pyramid cx 3.6: Tier 3 -1.3..-0.5 (w 4.4->3.4), Tier 2 -0.5..0.3 (3.4->2.4), Tier 1 0.3..1.1 (2.4->1.4)
# chips: Dong (0.3, -0.1), Huang (0.3, -0.9) | caption y -1.95

class B04_TiersEven(Scene):
    def construct(self):
        title, footer = opening(self, "Tiers, Applied Evenly")
        X0 = -5.8

        def hb(w, color):
            return Rectangle(width=w, height=0.4, stroke_width=0, fill_color=color, fill_opacity=0.85).move_to([X0 + w / 2, 1.2, 0])

        bar = hb(5.0, SOFT)
        grow_from_left(self, bar, run_time=0.8)
        lab = label_at("Huang et al.: 66,000 spectra", -3.3, 1.75, size=24, maxw=5.0)
        self.play(FadeIn(lab), run_time=0.4)
        self.wait(1.5)
        self.play(Transform(bar, hb(0.6, SPARK)),
                  Transform(lab, label_at("mostly augmented: few independent samples", -3.3, 1.75, size=22, maxw=5.0,
                                          color=SPARK)), run_time=1.0)
        self.wait(1.6)

        t3 = tier_block(-1.3, -0.5, 4.4, 3.4, 3.6, SOFT, 0.45)
        t2 = tier_block(-0.5, 0.3, 3.4, 2.4, 3.6, CARD, 1.0)
        t1 = tier_block(0.3, 1.1, 2.4, 1.4, 3.6, CARD, 1.0)
        grow_from_left(self, VGroup(t3, t2, t1), run_time=0.8)
        for t, s in ((t3, "Tier 3 · < 100"), (t2, "Tier 2 · ≥ 100"), (t1, "Tier 1 · ≥ 200")):
            self.add(label_at(s, 3.6, t.get_center()[1], size=18, maxw=1.7 if t is t1 else 2.6))
        self.add(label_at("independent samples per class", 3.6, 1.45, color=SOFT, size=18, maxw=3.6))
        self.wait(1.2)

        huang = make_card(2.2, 0.5, [-3.3, 0.4, 0], stroke=SPARK)
        hl = label_in(huang, "Huang et al.", 20)
        grow_from_point(self, huang, run_time=0.4)
        self.add(hl)
        self.play(VGroup(huang, hl).animate.move_to([0.3, -0.9, 0]), run_time=0.9)
        self.wait(1.2)

        dong = make_card(2.2, 0.5, [0.3, -0.1, 0], stroke=INK)
        grow_from_point(self, dong, run_time=0.4)
        self.play(FadeIn(label_in(dong, "Dong et al. · near", 20)), run_time=0.3)
        self.wait(1.2)

        self.play(FadeIn(label_at("Of the studies tabulated: one approaches Tier 2, none meets Tier 1", 0, -1.95,
                                  size=22, maxw=10.5)), run_time=0.5)
        self.wait(1.8)
        kicker = make_kicker("Count independent samples, not spectra")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.6)


# B05: Google Docs -> Overleaf  (~13.5 s)
# pages w 4.4 h 4.4: left centre (-3.5, -0.1) -> x -5.7..-1.3, y -2.3..2.1; right centre (3.5, -0.1)
# page headers y 1.75 | left bars x -5.3..-2.9, rows y 1.1..-1.7; code chips at x -2.1
# arrow y -0.1, x -1.0..1.0 | right checklist rows y 1.05 .. -1.55

class B05_DocsToOverleaf(Scene):
    def construct(self):
        title, footer = opening(self, "From Google Docs to Overleaf")

        left = make_card(4.4, 4.4, [-3.5, -0.1, 0], stroke=SOFT)
        grow_from_left(self, left)
        self.play(FadeIn(label_at("Google Docs draft", -3.5, 1.75, color=SOFT, size=22)), run_time=0.3)
        rows = (1.1, 0.5, -0.1, -0.7, -1.3)
        bars = VGroup(*[Rectangle(width=2.4, height=0.14, stroke_width=0, fill_color=SOFT, fill_opacity=0.5)
                        .move_to([-4.1, y, 0]) for y in rows])
        grow_from_left(self, bars, run_time=0.8)
        codes = VGroup(*[label_at(c, -2.1, y, color=SPARK, size=20)
                         for c, y in zip(("[U-05]", "[U-48]", "[U-29]", "[U-55]", "[U-20]"), rows)])
        self.play(FadeIn(codes), run_time=0.5)
        self.wait(1.5)

        arrow = Arrow([-1.0, -0.1, 0], [1.0, -0.1, 0], buff=0, color=SPARK, stroke_width=5)
        self.play(GrowArrow(arrow), run_time=0.5)
        right = make_card(4.4, 4.4, [3.5, -0.1, 0], stroke=SPARK)
        grow_from_left(self, right)
        self.play(FadeIn(label_at("Overleaf · LaTeX", 3.5, 1.75, color=SPARK, size=22)), run_time=0.3)

        items = ["61 numbered ACS references", "Title page · affiliations", "Abstract and keywords",
                 "Numbered sections, three tables", "Linked cross-references"]
        for it, y in zip(items, (1.05, 0.4, -0.25, -0.9, -1.55)):
            dot = Circle(radius=0.1, stroke_width=0, fill_color=SPARK, fill_opacity=0.95).move_to([1.75, y, 0])
            grow_from_point(self, dot, run_time=0.25)
            self.play(FadeIn(Text(it, font_size=20, color=INK).move_to([0, y, 0]).align_to([2.0, 0, 0], LEFT)),
                      run_time=0.3)
            self.wait(0.45)

        self.play(codes.animate.set_opacity(0.35), bars.animate.set_fill(opacity=0.4), run_time=0.5)
        kicker = make_kicker("Submission draft, ready for Prof. Brown")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(0.4)
