"""
Manim scenes for grade-answers (16:9). Body beats B02-B08 + @HumanitariansAI outro B10.

Grading rules from agentic-repl-v2 RESEARCH_PLAN sec. 5.1 (DocFinQA numeric rule), sec. 7.1 (judge),
sec. 14 (hand-label check 109/116; wrongly accepted 3/35, 2/28, 2/29) and the support check.
F1 examples are constructed: P=3/4 R=1 F1=0.857; P=R=2/3 F1=0.667 (normalization drops only a/an/the).
"""
import os

import numpy as np
from manim import *

HERE = os.path.dirname(os.path.abspath(__file__))
_HOME = os.environ.get("ART_HOME") or os.path.join(HERE, "..", "..", "brutalist")

try:
    import manimpango
    for _rel in ("runtime/fonts/EB_Garamond/static/EBGaramond-Regular.ttf",
                 "runtime/fonts/EB_Garamond/static/EBGaramond-Italic.ttf",
                 "runtime/fonts/PT_Mono/PTMono-Regular.ttf"):
        _p = os.path.join(_HOME, _rel)
        if os.path.isfile(_p):
            manimpango.register_font(_p)
except Exception:
    pass

PAGE = "#FAF9F5"
CARD = "#F2F0E9"
INK = "#3D3929"
INK_SOFT = "#73705F"
SPARK = "#D97757"
OK = "#5B7F4A"
SERIF = "EB Garamond"
MONO = "PT Mono"


def serif(s, size=40, color=INK):
    return Text(s, font=SERIF, font_size=size, color=color)


def mono(s, size=30, color=INK):
    return Text(s, font=MONO, font_size=size, color=color)


def fit(m, width):
    if m.width > width:
        m.scale_to_fit_width(width)
    return m


def spark_line(words):
    c = np.array([-5.85, 2.95, 0])
    arms = VGroup(*[
        Line(c + 0.2 * np.array([np.cos(a), np.sin(a), 0]),
             c - 0.2 * np.array([np.cos(a), np.sin(a), 0]),
             color=SPARK, stroke_width=6)
        for a in (0, np.pi / 3, 2 * np.pi / 3)])
    label = serif(words, 44).next_to(arms, RIGHT, buff=0.3)
    return VGroup(arms, label)


def wordmark(height):
    try:
        m = SVGMobject(os.path.join(HERE, "hai-wordmark.svg"))
        m.set_fill(INK, opacity=1).set_stroke(width=0)
        m.height = height
        return m
    except Exception:
        return serif("Humanitarians AI", int(height * 60))


def logo_bug():
    bug = wordmark(0.22)
    bug.set_fill(INK, opacity=0.4)
    return bug.move_to(np.array([4.95, -3.2, 0]))


def tick(color=OK, s=0.32):
    return VMobject(stroke_color=color, stroke_width=8).set_points_as_corners(
        [[-0.5 * s, 0, 0], [-0.1 * s, -0.4 * s, 0], [0.6 * s, 0.45 * s, 0]])


def box(w, h, fill=PAGE):
    return RoundedRectangle(corner_radius=0.14, width=w, height=h).set_fill(
        fill, opacity=1).set_stroke(INK_SOFT, width=2)


def bar(h=0.5):
    return Line(UP * h / 2, DOWN * h / 2, color=SPARK, stroke_width=8)


def _setup(self):
    self.camera.background_color = PAGE
    self.add(logo_bug())
    self.t = 0.0


def _at(self, target):
    now = getattr(self, "t", 0.0)
    if target > now:
        self.wait(target - now)
    self.t = max(now, target)


def _run(self, *anims, rt=0.6):
    self.play(*anims, run_time=rt)
    self.t = getattr(self, "t", 0.0) + rt


def cross(color=SPARK, s=0.3):
    return VGroup(Line([-s / 2, -s / 2, 0], [s / 2, s / 2, 0], color=color, stroke_width=8),
                  Line([-s / 2, s / 2, 0], [s / 2, -s / 2, 0], color=color, stroke_width=8))


def page_stack(h=4.2, w=3.0, n=5, rows=None):
    pages = VGroup(*[box(w, h).shift(RIGHT * 0.1 * i + UP * 0.1 * i) for i in range(n - 1, -1, -1)])
    front = pages[-1]
    k = rows or int((h - 0.6) / 0.3)
    lines = VGroup(*[Line(LEFT * (w / 2 - 0.3), RIGHT * (w / 2 - 0.3), color=INK_SOFT, stroke_width=3)
                     .set_opacity(0.35).move_to(front).shift(UP * (h / 2 - 0.4 - 0.3 * i)) for i in range(k)])
    return VGroup(pages, lines)


def chipbox(t, size=36, mono_=False, fill=PAGE):
    tx = mono(t, size) if mono_ else serif(t, size)
    b = box(tx.width + 0.5, tx.height + 0.4, fill=fill)
    return VGroup(b, tx.move_to(b))


def arr(a, b, color=INK):
    return Arrow(a, b, buff=0.12, color=color, stroke_width=5, max_tip_length_to_length_ratio=0.25)



def card(w, h):
    """Borderless CARD tint: a border near text fuses with it in gate T (§8.6b)."""
    return RoundedRectangle(corner_radius=0.14, width=w, height=h).set_fill(CARD, opacity=1).set_stroke(width=0)


def node(t, size=28):
    tx = mono(t, size)
    c = card(tx.width + 0.45, tx.height + 0.35)
    return VGroup(c, tx.move_to(c))


def codelines(lines, size=30, indent=0.6):
    """Text() strips leading spaces, so indentation is a shift: (depth, text) pairs."""
    g = VGroup(*[mono(t, size) for _, t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    for m, (d, _) in zip(g, lines):
        m.shift(RIGHT * indent * d)
    return g


OUTRO_S = 3.43


def ital(s, size=40, color=INK):
    return Text(s, font=SERIF, font_size=size, color=color, slant="ITALIC")


def frac(num, den, gap=0.1, color=INK):
    """Structured fraction (MATH-TYPESETTING.md): grouped numerator, a real bar, grouped denominator."""
    w = max(num.width, den.width) + 0.2
    rule = Line(LEFT * w / 2, RIGHT * w / 2, color=color, stroke_width=3)
    return VGroup(num.next_to(rule, UP, buff=gap), rule, den.next_to(rule, DOWN, buff=gap))


def chip(t, size=32):
    tx = mono(t, size)
    c = card(tx.width + 0.5, tx.height + 0.4)
    return VGroup(c, tx.move_to(c))


def lcard(text, size=40):
    tx = serif(text, size)
    c = card(tx.width + 0.6, tx.height + 0.45)
    return VGroup(c, tx.move_to(c))


def at_left(m, y, x=-6.0):
    return m.move_to([0, y, 0]).align_to([x, 0, 0], LEFT)


OUTRO_S = 5.23


# ── B02 — exact match (16.68 s) ─────────────────────────────────────────────
class B02_Exact(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Exact match.")), rt=0.4)
        rule = at_left(serif("lowercase · drop punctuation · drop “a”, “an”, “the” · compare", 32, INK_SOFT), 2.1)
        rows = VGroup()
        for i, (lab, txt, norm) in enumerate((("expected", "University of Lyon", "university of lyon"),
                                              ("model says", "University of Lyon, France", "university of lyon france"))):
            y = 0.9 - 1.85 * i
            l = at_left(serif(lab, 30, INK_SOFT), y + 0.68)
            c = at_left(lcard(txt, 40), y)
            a = arr([-5.8, y - 0.72, 0], [-5.1, y - 0.72, 0])
            n = mono(norm, 28).next_to(a, RIGHT, buff=0.2)
            rows.add(VGroup(l, c, a, n))
        x = cross(s=0.36).next_to(rows[1][3], RIGHT, buff=0.35)
        verdict = at_left(serif("not identical, so marked wrong", 38), -2.75)
        self.at(2.4)   # "Lowercase both answers"
        self.run(FadeIn(rule), rt=0.5)
        self.at(8.2)   # "The expected answer is"
        self.run(FadeIn(rows[0][0]), FadeIn(rows[0][1]), GrowArrow(rows[0][2]), FadeIn(rows[0][3]), rt=0.6)
        self.at(12.2)  # "The model says"
        self.run(FadeIn(rows[1][0]), FadeIn(rows[1][1]), GrowArrow(rows[1][2]), FadeIn(rows[1][3]), rt=0.6)
        self.at(15.2)  # "Exact match marks it wrong"
        self.run(Create(x), FadeIn(verdict), rt=0.5)
        self.at(16.68)


# ── B03 — F1 (19.20 s) ──────────────────────────────────────────────────────
class B03_F1(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Word overlap: F1.")), rt=0.4)
        num = VGroup(serif("2", 44), serif("·", 40), ital("P", 44), serif("·", 40), ital("R", 44)).arrange(RIGHT, buff=0.12)
        den = VGroup(ital("P", 44), serif("+", 40), ital("R", 44)).arrange(RIGHT, buff=0.15)
        f = VGroup(ital("F1", 44), serif("=", 44), frac(num, den, gap=0.12)).arrange(RIGHT, buff=0.25)
        at_left(f, 1.5)
        leg = VGroup(serif("P: share of the answer’s words that match", 30, INK_SOFT),
                     serif("R: share of the gold words it found", 30, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        leg.next_to(f, RIGHT, buff=0.8)
        gold = at_left(serif("gold answer: University of Lyon", 32, INK_SOFT), 0.25)
        rows = VGroup()
        for i, words in enumerate((("University", "of", "Lyon", "France"), ("University", "of", "Paris"))):
            y = -0.6 - 1.1 * i
            g = VGroup()
            for w in words:
                shared = w in ("University", "of", "Lyon")
                g.add(lcard(w, 38) if shared else serif(w, 38, INK_SOFT))
            g.arrange(RIGHT, buff=0.2)
            at_left(g, y)
            rows.add(g)
        s1 = VGroup(serif("0.86", 48), mono("P 3/4, R 3/3", 26, INK_SOFT)).arrange(RIGHT, buff=0.35)
        s1.move_to([0, rows[0].get_center()[1], 0]).align_to([2.3, 0, 0], LEFT)
        s2 = VGroup(serif("0.67", 48), mono("P 2/3, R 2/3", 26, INK_SOFT)).arrange(RIGHT, buff=0.35)
        s2.move_to([0, rows[1].get_center()[1], 0]).align_to([2.3, 0, 0], LEFT)
        x2 = cross(s=0.3).next_to(rows[1], RIGHT, buff=0.3)
        foot = at_left(serif("partial credit for a wrong answer", 36), -2.7)
        self.at(1.0)   # "It counts the words the two answers share"
        self.run(FadeIn(f), FadeIn(leg), rt=0.6)
        self.at(4.6)   # "University of Lyon, France"
        self.run(FadeIn(gold), FadeIn(rows[0]), rt=0.5)
        self.at(10.3)  # "so it scores 0.86"
        self.run(FadeIn(s1), rt=0.4)
        self.at(11.8)  # "But University of Paris"
        self.run(FadeIn(rows[1]), rt=0.4)
        self.at(15.2)  # "so it scores 0.67"
        self.run(FadeIn(s2), Create(x2), rt=0.5)
        self.at(16.6)  # "That's partial credit for a wrong answer"
        self.run(FadeIn(foot), rt=0.4)
        self.at(19.2)


# ── B04 — the AI judge (16.21 s) ────────────────────────────────────────────
class B04_Judge(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("An AI judge.")), rt=0.4)
        em = lcard("exact match?", 40).move_to([-4.2, 1.5, 0])
        yes = lcard("yes: correct, no model call", 36).move_to([0, 1.5, 0]).align_to([-1.2, 0, 0], LEFT)
        a1 = arr([em.get_right()[0], 1.5, 0], [yes.get_left()[0], 1.5, 0])
        jd = lcard("judge model", 40).move_to([-4.2, -1.0, 0])
        a2 = arr([-4.2, em.get_bottom()[1], 0], [-4.2, jd.get_top()[1], 0])
        no = serif("no", 32, INK_SOFT).next_to(a2, RIGHT, buff=0.15)
        ins = VGroup(*[serif(t, 34) for t in ("the question", "the accepted answers", "the prediction")])
        ins.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([0, -0.75, 0]).align_to([0.4, 0, 0], LEFT)
        brace = Brace(ins, LEFT, color=INK_SOFT)
        a3 = arr([brace.get_left()[0], -0.95, 0], [jd.get_right()[0], -0.95, 0])
        hid = VGroup(serif("which system wrote it", 34, INK_SOFT), cross(s=0.3)).arrange(RIGHT, buff=0.3)
        hid.move_to([0, -2.45, 0]).align_to([0.4, 0, 0], LEFT)
        out = serif("correct or incorrect", 36).move_to([-4.2, -2.45, 0])
        a4 = arr([-4.2, jd.get_bottom()[1], 0], [-4.2, out.get_top()[1] + 0.05, 0])
        self.at(1.6)   # "Exact matches are marked right"
        self.run(FadeIn(em), GrowArrow(a1), FadeIn(yes), rt=0.6)
        self.at(5.1)   # "Otherwise a separate model"
        self.run(GrowArrow(a2), FadeIn(no), FadeIn(jd), rt=0.5)
        self.at(7.6)   # "sees only the question, the accepted answers and the prediction"
        self.run(FadeIn(ins), GrowFromCenter(brace), GrowArrow(a3), rt=0.6)
        self.at(11.6)  # "It never sees which system wrote it"
        self.run(FadeIn(hid[0]), Create(hid[1]), rt=0.5)
        self.at(14.0)  # "correct or incorrect"
        self.run(GrowArrow(a4), FadeIn(out), rt=0.5)
        self.at(16.21)


# ── B05 — checking the judge (15.66 s) ──────────────────────────────────────
class B05_JudgeCheck(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Checking the judge.")), rt=0.4)
        sq = VGroup(*[Square(0.3).set_stroke(INK_SOFT, width=2).set_fill(PAGE, opacity=1) for _ in range(116)])
        sq.arrange_in_grid(rows=4, cols=29, buff=0.1).move_to([0, 1.15, 0])
        cap = at_left(serif("116 judge decisions, labeled by hand, system hidden", 32, INK_SOFT), -0.25)
        agree = at_left(serif("agreed on 109", 54), -1.25)
        pct = serif("= 94%", 54).next_to(agree, RIGHT, buff=0.4)
        track = Line([-6.0, -2.55, 0], [5.0, -2.55, 0], color=INK_SOFT, stroke_width=3).set_opacity(0.5)
        fill = Line([-6.0, -2.55, 0], [-6.0 + 11.0 * 0.94, -2.55, 0], color=INK, stroke_width=14)
        mk = Line([-6.0 + 11.0 * 0.95, -2.25, 0], [-6.0 + 11.0 * 0.95, -2.85, 0], color=SPARK, stroke_width=6)
        mkl = serif("95% bar", 30, INK_SOFT).next_to(mk, UP, buff=0.12)
        self.at(4.2)   # "I labeled 116 of its decisions by hand"
        self.run(LaggedStart(*[FadeIn(s) for s in sq], lag_ratio=0.01), FadeIn(cap), rt=1.0)
        self.at(10.1)  # "It agreed with me on 109"
        self.run(*[s.animate.set_fill(INK, opacity=1) for s in sq[:109]],
                 *[s.animate.set_fill(SPARK, opacity=1).set_stroke(SPARK) for s in sq[109:]], FadeIn(agree), rt=0.8)
        self.at(12.6)  # "That's 94%"
        self.run(FadeIn(pct), rt=0.4)
        self.at(13.9)  # "one decision below my 95% bar"
        self.run(Create(track), Create(fill), Create(mk), FadeIn(mkl), rt=0.6)
        self.at(15.66)


# ── B06 — errors spread evenly (13.55 s) ────────────────────────────────────
class B06_Fair(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Errors spread evenly.")), rt=0.4)
        sub = at_left(serif("answers the judge wrongly accepted, per system", 32, INK_SOFT), 2.1)
        data = (("agent", 3, 35), ("retrieval", 2, 28), ("memory", 2, 29))
        rows = VGroup()
        for i, (name, k, n) in enumerate(data):
            y = 1.0 - 1.0 * i
            lab = at_left(serif(name, 40), y)
            b = Rectangle(width=40 * k / n, height=0.5).set_fill(INK_SOFT, opacity=1).set_stroke(width=0)
            b.move_to([-2.6 + b.width / 2, y, 0])
            v = mono(f"{k} of {n}", 32).next_to(b, RIGHT, buff=0.3)
            rows.add(VGroup(lab, b, v))
        kept = at_left(lcard("kept, with exact match and F1 reported alongside", 38), -2.3)
        self.run(FadeIn(sub), rt=0.4)
        self.at(3.6)   # "It wrongly accepted about the same share"
        self.run(LaggedStart(*[AnimationGroup(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2])) for r in rows],
                             lag_ratio=0.35), rt=1.6)
        self.at(9.5)   # "So I kept it"
        self.run(FadeIn(kept), rt=0.5)
        self.at(13.55)


# ── B07 — numbers (12.14 s) ─────────────────────────────────────────────────
class B07_Numbers(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Numbers get their own rule.")), rt=0.4)
        rows = VGroup()
        specs = (("0.12", "12%", "a fraction can match a percent"),
                 ("24.6912", "24.69", "rounded to gold’s decimals"),
                 ("693", "688", "within 1% of each other"))
        for i, (a, b, why) in enumerate(specs):
            y = 1.5 - 1.45 * i
            ca = chip(a, 34).move_to([0, y, 0]).align_to([-6.0, 0, 0], LEFT)
            ar = arr([ca.get_right()[0] + 0.1, y, 0], [ca.get_right()[0] + 1.0, y, 0])
            cb = chip(b, 34).next_to(ar, RIGHT, buff=0.15)
            t = tick().next_to(cb, RIGHT, buff=0.4)
            w = serif(why, 34, INK_SOFT).move_to([0, y, 0]).align_to([0.6, 0, 0], LEFT)
            rows.add(VGroup(ca, ar, cb, t, w))
        lab = VGroup(serif("prediction", 28, INK_SOFT).next_to(rows[0][0], UP, buff=0.15),
                     serif("gold", 28, INK_SOFT).next_to(rows[0][2], UP, buff=0.15))
        for r, t in zip(rows, (5.3, 7.7, 10.5)):
            self.at(t)
            self.run(FadeIn(r[0]), GrowArrow(r[1]), FadeIn(r[2]), Create(r[3]), FadeIn(r[4]),
                     *([FadeIn(lab)] if t == 5.3 else []), rt=0.5)
        self.at(12.14)


# ── B08 — right for the right reason (12.78 s) ──────────────────────────────
class B08_Reason(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Right for the right reason?")), rt=0.4)
        ans = VGroup(serif("answer: the kitchen", 40), mono("cites: p3780, p6021", 28, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        ac = card(ans.width + 0.7, ans.height + 0.6)
        ag = VGroup(ac, ans.move_to(ac)).move_to([0, 1.55, 0]).align_to([-6.0, 0, 0], LEFT)
        facts = (("Daniel took the football", True), ("Daniel went to the kitchen", True))
        rows = VGroup()
        for i, (f, ok) in enumerate(facts):
            r = VGroup(tick(), serif(f, 36)).arrange(RIGHT, buff=0.3)
            r.move_to([0, -0.05 - 0.85 * i, 0]).align_to([-5.8, 0, 0], LEFT)
            q = serif("word-for-word quote found", 32, INK_SOFT).move_to([0, r.get_center()[1], 0]).align_to([1.6, 0, 0], LEFT)
            rows.add(VGroup(r, q))
        lab = at_left(lcard("right and backed: “correct and supported”", 38), -2.45)
        self.run(FadeIn(ag), rt=0.5)
        self.at(3.8)   # "My agent must back each fact"
        self.run(FadeIn(rows[0]), rt=0.4)
        self.at(5.8)   # "with a word-for-word quote"
        self.run(FadeIn(rows[1]), rt=0.4)
        self.at(9.6)   # "counts as correct and supported"
        self.run(FadeIn(lab), rt=0.5)
        self.at(12.78)


# ── B10 — outro (5.23 s) ────────────────────────────────────────────────────
class B10_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        t1 = serif("How Do You Grade an AI’s Answer?", 80)
        t2 = serif("exact match, F1, judges, citations", 52, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.55, 0])
        fit(title, 11.5)
        rule = Line(LEFT * 4.6, RIGHT * 4.6, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.3)
        mark = wordmark(0.7).move_to([0, -1.6, 0])
        handle = serif("@HumanitariansAI", 56).next_to(mark, DOWN, buff=0.4)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
