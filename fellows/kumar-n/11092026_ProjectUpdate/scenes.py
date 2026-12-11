"""
scenes.py: week-2026-11-09 (landscape 16:9) — §5.3 Current State and Evidence Gaps

  B02_TwoLists      "Supported" vs "Not yet validated"; Xi et al. joins left; two right items qualified
  B03_WhereItMoved  2x2 grid (hours/weeks x multi-modal/SERS-only); one corner fills (SCHEMATIC)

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
FOOTER = "Week of Nov 9 · Paper 2 · §5.3 Current State and Evidence Gaps"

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


def make_card(w, h, center, stroke=INK, fill=CARD, op=1.0):
    r = RoundedRectangle(corner_radius=0.1, width=w, height=h, stroke_color=stroke, stroke_width=2.5,
                         fill_color=fill, fill_opacity=op)
    return r.move_to(center)


def label_in(card, s, size=20, color=INK):
    t = Text(s, font_size=size, color=color, line_spacing=0.8)
    fit(t, card.width - 0.3)
    return t.move_to(card.get_center())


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


# B02: Two lists  (~17.6 s)
# columns: left centre x -3.2, right centre x 3.2, card w 5.6 (x -6.0..-0.4 / 0.4..6.0), h 0.5
# headers y 2.0 | rows y 1.35 / 0.75 / 0.15 / -0.45 / -1.05 | kicker top ~-2.95

ROWS = [1.35, 0.75, 0.15, -0.45, -1.05]


class B02_TwoLists(Scene):
    def construct(self):
        title, footer = opening(self, "Two Lists")
        self.play(FadeIn(label_at("Supported by evidence", -3.2, 2.0, size=26)),
                  FadeIn(label_at("Not yet field-validated", 3.2, 2.0, color=SPARK, size=26)), run_time=0.5)

        left_items = ["Lab batch classification", "Portable field Raman",
                      "Temporal ML (non-SERS data)", "Microfluidic SERS prototypes"]
        right_items = ["Validated anomaly detection in wastewater", "Drift-corrected over multiple weeks",
                       "Multi-sensor SERS networks", "Early warning vs clinical surveillance",
                       "Autonomous unattended operation"]

        left_cards = VGroup(*[make_card(5.6, 0.5, [-3.2, y, 0], stroke=SOFT) for y in ROWS[:4]])
        right_cards = VGroup(*[make_card(5.6, 0.5, [3.2, y, 0], stroke=SOFT) for y in ROWS])
        grow_from_left(self, left_cards, run_time=0.8)
        self.play(*[FadeIn(label_in(c, t)) for c, t in zip(left_cards, left_items)], run_time=0.5)
        grow_from_left(self, right_cards, run_time=0.8)
        right_labels = [label_in(c, t) for c, t in zip(right_cards, right_items)]
        self.play(*[FadeIn(l) for l in right_labels], run_time=0.5)
        self.wait(2.0)

        new = make_card(5.6, 0.5, [-3.2, ROWS[4], 0], stroke=SPARK)
        grow_from_left(self, new, run_time=0.9)
        self.play(FadeIn(label_in(new, "NEW · Xi et al. 2025 · multi-modal, not SERS-only", color=SPARK)), run_time=0.5)
        self.wait(2.5)

        self.play(right_cards[1].animate.set_stroke(color=SPARK, width=3.5),
                  Transform(right_labels[1], label_in(right_cards[1], "Multi-week drift · days measured, weeks open")),
                  run_time=0.8)
        self.wait(1.5)
        self.play(right_cards[2].animate.set_stroke(color=SPARK, width=3.5),
                  Transform(right_labels[2], label_in(right_cards[2], "SERS-only networks · multi-modal shown")),
                  run_time=0.8)
        self.wait(2.0)

        kicker = make_kicker("One item added, two qualified, nothing removed")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.4)


# B03: Where it moved  (~17.5 s)
# column headers y 1.75 at x -0.6 / 3.2 | row labels right-aligned at x -2.65, y 0.6 / -0.9
# cells w 3.6 h 1.3: x -2.4..1.2 / 1.4..5.0, y -0.05..1.25 / -1.55..-0.25 | caption y -2.1

class B03_WhereItMoved(Scene):
    def construct(self):
        title, footer = opening(self, "Where the Gap Moved")
        cols, rows = (-0.6, 3.2), (0.6, -0.9)

        cells = {(c, r): make_card(3.6, 1.3, [x, y, 0], stroke=SOFT, op=1.0)
                 for c, x in enumerate(cols) for r, y in enumerate(rows)}
        grow_from_left(self, VGroup(*cells.values()), run_time=1.0)
        self.play(FadeIn(label_at("hours to days", cols[0], 1.75, size=24)),
                  FadeIn(label_at("weeks", cols[1], 1.75, size=24)),
                  FadeIn(right_label("multi-modal", -2.65, rows[0], size=24)),
                  FadeIn(right_label("SERS-only", -2.65, rows[1], size=24)),
                  FadeIn(label_at("schematic", 5.6, -2.1, color=SOFT, size=20, slant="ITALIC")), run_time=0.5)
        cell_labels = {k: label_in(v, "open", size=22, color=SOFT) for k, v in cells.items()}
        self.play(*[FadeIn(l) for l in cell_labels.values()], run_time=0.4)
        self.wait(2.0)

        filled = make_card(3.6, 1.3, cells[(0, 0)].get_center(), stroke=SPARK, fill=SPARK, op=0.55)
        seed = filled.copy().stretch_to_fit_width(0.04).move_to(filled.get_left() + RIGHT * 0.02)
        self.add(seed)
        self.play(ReplacementTransform(seed, filled),
                  Transform(cell_labels[(0, 0)], label_in(cells[(0, 0)], "72 h lab · 24 h river", size=24, color=INK)),
                  run_time=1.0)
        self.add(cell_labels[(0, 0)])
        self.wait(3.0)

        self.play(cells[(1, 1)].animate.set_stroke(color=SPARK, width=4),
                  Transform(cell_labels[(1, 1)], label_in(cells[(1, 1)], "essentially\nunaddressed", size=22, color=SPARK)),
                  run_time=0.8)
        self.wait(3.0)

        cap = label_at("And the field run was in a river, not wastewater", 0, -2.1, size=24, maxw=9.5)
        self.play(FadeIn(cap), run_time=0.5)
        self.wait(2.5)

        kicker = make_kicker("Narrowed at one corner. Open at the other.")
        self.play(Transform(footer, kicker), run_time=0.8)
        self.wait(1.2)
