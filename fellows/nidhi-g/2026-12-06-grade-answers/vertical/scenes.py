"""
Manim scenes for grade-answers/vertical: NATIVE 9:16 (frame 4.5 x 8 units).
Portrait rules: serif >= 36, mono >= 26, wrap (never shrink below the type floor).
Sources as in ../scenes.py (RESEARCH_PLAN sec. 5.1, 7.1, 14). F1 examples constructed: 0.857, 0.667.
"""
import os

import numpy as np
from manim import *

config.frame_height = 8.0
config.frame_width = 4.5

HERE = os.path.dirname(os.path.abspath(__file__))
_HOME = os.environ.get("ART_HOME") or os.path.join(HERE, "..", "..", "..", "brutalist")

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
    c = np.array([-1.75, 3.05, 0])
    arms = VGroup(*[
        Line(c + 0.15 * np.array([np.cos(a), np.sin(a), 0]),
             c - 0.15 * np.array([np.cos(a), np.sin(a), 0]),
             color=SPARK, stroke_width=6)
        for a in (0, np.pi / 3, 2 * np.pi / 3)])
    label = fit(serif(words, 36), 3.25).next_to(arms, RIGHT, buff=0.22)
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
    bug = wordmark(0.13)
    bug.set_fill(INK, opacity=0.4)
    return bug.move_to(np.array([1.2, -3.42, 0]))


def tick(color=OK, s=0.26):
    return VMobject(stroke_color=color, stroke_width=8).set_points_as_corners(
        [[-0.5 * s, 0, 0], [-0.1 * s, -0.4 * s, 0], [0.6 * s, 0.45 * s, 0]])


def box(w, h, fill=PAGE):
    # portrait: borderless card fill. At 9:16 a border sits too close to its text and gate T
    # reads the pair as one fused run (§8.6b), so grouping comes from the CARD tint instead.
    return RoundedRectangle(corner_radius=0.1, width=w, height=h).set_fill(
        CARD, opacity=1).set_stroke(width=0)


def bar(h=0.5):
    return Line(UP * h / 2, DOWN * h / 2, color=SPARK, stroke_width=8)



def wrap(text, size=37, maxw=3.4, color=INK):
    """Greedy word-wrap to a max width; returns left-aligned lines (never shrinks type)."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if cur and serif(trial, size).width > maxw:
            lines.append(cur)
            cur = w
        else:
            cur = trial
    lines.append(cur)
    # one multi-line Text: a fixed baseline pitch, so lines without descenders are not crammed
    return Text("\n".join(lines), font=SERIF, font_size=size, color=color)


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


def cross(color=SPARK, s=0.24):
    return VGroup(Line([-s / 2, -s / 2, 0], [s / 2, s / 2, 0], color=color, stroke_width=7),
                  Line([-s / 2, s / 2, 0], [s / 2, -s / 2, 0], color=color, stroke_width=7))


def page_stack(h=2.6, w=2.0, n=4):
    pages = VGroup(*[box(w, h).shift(RIGHT * 0.07 * i + UP * 0.07 * i) for i in range(n - 1, -1, -1)])
    front = pages[-1]
    k = int((h - 0.4) / 0.2)
    lines = VGroup(*[Line(LEFT * (w / 2 - 0.2), RIGHT * (w / 2 - 0.2), color=INK_SOFT, stroke_width=2)
                     .set_opacity(0.35).move_to(front).shift(UP * (h / 2 - 0.28 - 0.2 * i)) for i in range(k)])
    return VGroup(pages, lines)


L = -1.85   # left text edge


L = -1.85   # left text edge


def chipbox(t, size=38, mono_=False, fill=PAGE):
    tx = mono(t, size) if mono_ else serif(t, size)
    b = box(tx.width + 0.4, tx.height + 0.3, fill=fill)
    return VGroup(b, tx.move_to(b))


def arr(a, b, color=INK):
    # fixed head size: Manim scales heads with length, and a short arrow's tiny head reads as
    # sub-floor text in gate T (72 px at 9:16 4K), so short arrows get a fuller head
    return Arrow(a, b, buff=0.08, color=color, stroke_width=5, tip_length=0.2, max_tip_length_to_length_ratio=0.7)


def left(m, y):
    return m.move_to([0, y, 0]).align_to([L, 0, 0], LEFT)




def card(w, h):
    """Borderless CARD tint: at 9:16 a border near text fuses with it in gate T (§8.6b)."""
    return RoundedRectangle(corner_radius=0.1, width=w, height=h).set_fill(CARD, opacity=1).set_stroke(width=0)


def codelines(lines, size=26, indent=0.4):
    """Text() strips leading spaces, so indentation is a shift: (depth, text) pairs."""
    g = VGroup(*[mono(t, size) for _, t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    for m, (d, _) in zip(g, lines):
        m.shift(RIGHT * indent * d)
    return g


OUTRO_S = 5.23


def ital(s, size=40, color=INK):
    return Text(s, font=SERIF, font_size=size, color=color, slant="ITALIC")


def frac(num, den, gap=0.08, color=INK):
    """Structured fraction (MATH-TYPESETTING.md): grouped numerator, a real bar, grouped denominator."""
    w = max(num.width, den.width) + 0.16
    rule = Line(LEFT * w / 2, RIGHT * w / 2, color=color, stroke_width=3)
    return VGroup(num.next_to(rule, UP, buff=gap), rule, den.next_to(rule, DOWN, buff=gap))


def chip(t, size=28):
    tx = mono(t, size)
    c = card(tx.width + 0.3, tx.height + 0.28)
    return VGroup(c, tx.move_to(c))


def lcard(text, size=36):
    tx = serif(text, size)
    c = card(tx.width + 0.4, tx.height + 0.3)
    return VGroup(c, tx.move_to(c))


# ── B02 — exact match (16.68 s) ─────────────────────────────────────────────
class B02_Exact(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Exact match.")), rt=0.4)
        rule = left(serif("lowercase, drop\npunctuation, “the”", 36, INK_SOFT), 2.35)
        l1 = left(serif("expected", 36, INK_SOFT), 1.58)
        c1 = left(lcard("University\nof Lyon", 40), 0.68)
        l2 = left(serif("model says", 36, INK_SOFT), -0.32)
        c2 = left(lcard("University of\nLyon, France", 40), -1.28)
        x = cross(s=0.3)
        v = serif("not identical:\nmarked wrong", 36)
        vg = left(VGroup(x, v).arrange(RIGHT, buff=0.25), -2.45)
        self.at(2.4)   # "Lowercase both answers" (both labels frame the comparison from here)
        self.run(FadeIn(rule), FadeIn(l1), FadeIn(l2), rt=0.5)
        self.at(7.4)   # leading "The expected answer is" (keeps the midpoint frame filled)
        self.run(FadeIn(c1), FadeIn(c2), rt=0.5)
        self.at(12.2)  # "The model says"
        self.run(Indicate(c2, color=INK, scale_factor=1.06), rt=0.6)
        self.at(15.2)  # "Exact match marks it wrong"
        self.run(Create(x), FadeIn(v), rt=0.5)
        self.at(16.68)


# ── B03 — F1 (19.20 s) ──────────────────────────────────────────────────────
class B03_F1(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Word overlap: F1.")), rt=0.4)
        num = VGroup(serif("2", 40), serif("·", 36), ital("P", 40), serif("·", 36), ital("R", 40)).arrange(RIGHT, buff=0.1)
        den = VGroup(ital("P", 40), serif("+", 36), ital("R", 40)).arrange(RIGHT, buff=0.12)
        f = left(VGroup(ital("F1", 40), serif("=", 40), frac(num, den, gap=0.1)).arrange(RIGHT, buff=0.2), 2.05)
        leg = left(serif("P, R: shares of\nwords that match", 36, INK_SOFT), 1.0)
        gl = left(serif("gold answer", 36, INK_SOFT), 0.2)
        gm = left(mono("University of Lyon", 26), -0.25)

        def example(words, score, pr):
            a = VGroup(*[lcard(w, 36) if w in ("University", "of", "Lyon") else serif(w, 36, INK_SOFT) for w in words])
            l1 = VGroup(*a[:2]).arrange(RIGHT, buff=0.15)
            l2 = VGroup(*a[2:]).arrange(RIGHT, buff=0.18)
            left(l1, -0.95)
            left(l2, -1.7)
            s = left(VGroup(serif(score, 48), mono(pr, 26, INK_SOFT)).arrange(RIGHT, buff=0.2), -2.45)
            return VGroup(l1, l2, s)

        e1 = example(("University", "of", "Lyon", "France"), "0.86", "P 3/4, R 1")
        e2 = example(("University", "of", "Paris"), "0.67", "P 2/3, R 2/3")
        x2 = cross(s=0.28).next_to(e2[1], RIGHT, buff=0.3)
        self.at(1.0)   # "It counts the words the two answers share"
        self.run(FadeIn(f), FadeIn(leg), rt=0.6)
        self.at(4.6)   # "University of Lyon, France"
        self.run(FadeIn(gl), FadeIn(gm), FadeIn(e1[0]), FadeIn(e1[1]), rt=0.5)
        self.at(10.3)  # "so it scores 0.86"
        self.run(FadeIn(e1[2]), rt=0.4)
        self.at(11.8)  # "But University of Paris"
        self.run(ReplacementTransform(e1[0], e2[0]), ReplacementTransform(e1[1], e2[1]), FadeOut(e1[2]), rt=0.6)
        self.at(15.2)  # "so it scores 0.67"
        self.run(FadeIn(e2[2]), Create(x2), rt=0.5)
        self.at(19.2)


# ── B04 — the AI judge (16.21 s) ────────────────────────────────────────────
class B04_Judge(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("An AI judge.")), rt=0.4)
        em = left(lcard("exact match?", 40), 2.2)
        yes = left(VGroup(tick(), serif("yes: correct,\nno model call", 36)).arrange(RIGHT, buff=0.25), 1.15)
        jd = left(lcard("no: judge model", 40), -0.05)
        sees = left(serif("sees the question,\ngold, prediction", 36, INK_SOFT), -1.05)
        hid = left(VGroup(cross(s=0.26), serif("never the system", 36)).arrange(RIGHT, buff=0.25), -1.9)
        out = left(serif("says: right or wrong", 36), -2.55)
        self.at(1.6)   # "Exact matches are marked right"
        self.run(FadeIn(em), FadeIn(yes[1]), Create(yes[0]), rt=0.6)
        self.at(5.1)   # "Otherwise a separate model"
        self.run(FadeIn(jd), rt=0.5)
        self.at(7.6)   # "sees only the question"
        self.run(FadeIn(sees), rt=0.5)
        self.at(11.6)  # "It never sees which system wrote it"
        self.run(Create(hid[0]), FadeIn(hid[1]), rt=0.5)
        self.at(14.0)  # "correct or incorrect"
        self.run(FadeIn(out), rt=0.5)
        self.at(16.21)


# ── B05 — checking the judge (15.66 s) ──────────────────────────────────────
class B05_JudgeCheck(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Checking the judge.")), rt=0.4)
        sq = VGroup(*[Square(0.22).set_stroke(INK_SOFT, width=2).set_fill(PAGE, opacity=1) for _ in range(116)])
        sq.arrange_in_grid(rows=10, cols=12, buff=0.08)
        left(sq, 1.1)
        cap = left(serif("116 decisions,\nlabeled by hand", 36, INK_SOFT), -0.95)
        agree = left(serif("109 agree: 94%", 48), -1.85)
        track = Line([L, -2.55, 0], [1.1, -2.55, 0], color=INK_SOFT, stroke_width=3).set_opacity(0.5)
        fill = Line([L, -2.55, 0], [L + 2.95 * 0.94, -2.55, 0], color=INK, stroke_width=12)
        mk = Line([L + 2.95 * 0.95, -2.35, 0], [L + 2.95 * 0.95, -2.75, 0], color=SPARK, stroke_width=6)
        mkl = mono("95%", 26, INK_SOFT).next_to(track, RIGHT, buff=0.15)
        self.at(4.2)   # "I labeled 116 of its decisions by hand"
        self.run(LaggedStart(*[FadeIn(s) for s in sq], lag_ratio=0.01), FadeIn(cap), rt=1.0)
        self.at(10.1)  # "It agreed with me on 109"
        self.run(*[s.animate.set_fill(INK, opacity=1) for s in sq[:109]],
                 *[s.animate.set_fill(SPARK, opacity=1).set_stroke(SPARK) for s in sq[109:]], FadeIn(agree), rt=0.8)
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
        sub = left(serif("wrongly accepted,\nper system", 36, INK_SOFT), 2.15)
        rows = VGroup()
        for i, (name, k, n) in enumerate((("agent", 3, 35), ("retrieval", 2, 28), ("memory", 2, 29))):
            y = 1.15 - 1.05 * i
            lab = left(serif(name, 40), y)
            b = Rectangle(width=24 * k / n, height=0.36).set_fill(INK_SOFT, opacity=1).set_stroke(width=0)
            b.move_to([L + b.width / 2, y - 0.5, 0])
            v = mono(f"{k} of {n}", 26).next_to(b, RIGHT, buff=0.2)
            rows.add(VGroup(lab, b, v))
        kept = left(lcard("kept, with exact\nmatch and F1 too", 36), -2.3)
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
        self.run(FadeIn(spark_line("Numbers: own rule.")), rt=0.4)
        specs = (("0.12", "12%", "fraction, percent"), ("24.6912", "24.69", "gold’s decimals"), ("693", "688", "within 1%"))
        rows = VGroup()
        for i, (a, b, why) in enumerate(specs):
            y = 2.05 - 1.5 * i
            ca = left(chip(a, 26), y)
            ar = arr([ca.get_right()[0] + 0.03, y, 0], [ca.get_right()[0] + 0.53, y, 0])
            cb = chip(b, 26).next_to(ar, RIGHT, buff=0.06)
            w = left(VGroup(tick(), serif(why, 36, INK_SOFT)).arrange(RIGHT, buff=0.22), y - 0.7)
            rows.add(VGroup(ca, ar, cb, w))
        foot = left(serif("prediction, gold", 36, INK_SOFT), -2.5)
        for r, t in zip(rows, (5.3, 7.7, 10.5)):
            self.at(t)
            self.run(FadeIn(r[0]), GrowArrow(r[1]), FadeIn(r[2]), Create(r[3][0]), FadeIn(r[3][1]),
                     *([FadeIn(foot)] if t == 5.3 else []), rt=0.5)
        self.at(12.14)


# ── B08 — right for the right reason (12.78 s) ──────────────────────────────
class B08_Reason(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The right reason?")), rt=0.4)
        ans = VGroup(serif("answer: kitchen", 40), mono("cites p3780,p6021", 26, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        ac = card(ans.width + 0.4, ans.height + 0.35)
        ag = left(VGroup(ac, ans.move_to(ac)), 2.05)
        r1 = left(VGroup(tick(), serif("Daniel took it", 38)).arrange(RIGHT, buff=0.25), 0.75)
        r2 = left(VGroup(tick(), serif("went to kitchen", 38)).arrange(RIGHT, buff=0.25), -0.1)
        q = left(serif("each with a word-\nfor-word quote", 36, INK_SOFT), -1.05)
        lab = left(lcard("correct and\nsupported", 42), -2.25)
        self.run(FadeIn(ag), rt=0.5)
        self.at(3.8)   # "My agent must back each fact"
        self.run(FadeIn(r1[1]), Create(r1[0]), rt=0.4)
        self.at(5.8)   # "with a word-for-word quote"
        self.run(FadeIn(r2[1]), Create(r2[0]), FadeIn(q), rt=0.4)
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
        t1 = serif("How Do You\nGrade an AI’s\nAnswer?", 46)
        t2 = serif("match, F1,\njudges, citations", 40, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.35, 0])
        rule = Line(LEFT * 1.7, RIGHT * 1.7, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.25)
        mark = wordmark(0.3).move_to([0, -1.85, 0])
        handle = fit(serif("@HumanitariansAI", 42), 3.6).next_to(mark, DOWN, buff=0.35)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
