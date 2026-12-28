"""
Manim scenes for judge-bias (16:9). Body beats B02-B08 + @HumanitariansAI outro B10.

Numbers: Zheng et al. 2023, arXiv 2306.05685. Table 2 (swap consistency 23.8 / 46.2 / 65.0%,
Claude-v1 first-position 75.0%), Table 3 (padding attack 21/23, 21/23, 2/23), Table 4 (math failures
14/20 default, 3/20 reference), few-shot GPT-4 consistency 65.0 -> 77.5%, sec 3.3 (self-enhancement
not determined). Own judge: agentic-repl-v2 RESEARCH_PLAN sec 14 (109/116; 3/35, 2/28, 2/29).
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


OUTRO_S = 4.63


LIGHT = "#B9B5A6"


def hbar(label, v, y, x0=-2.6, full=7.5, vmax=100, color=INK_SOFT, val=None, lx=-6.0, lsize=38, vsize=32, h=0.5):
    lab = at_left(serif(label, lsize), y, lx)
    b = Rectangle(width=max(full * v / vmax, 0.05), height=h).set_fill(color, opacity=1).set_stroke(width=0)
    b.move_to([x0 + b.width / 2, y, 0])
    t = mono(val if val is not None else f"{v}%", vsize).next_to(b, RIGHT, buff=0.25)
    return VGroup(lab, b, t)


def show_bar(r):
    return AnimationGroup(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]))


# ── B02 — the setup (17.45 s) ───────────────────────────────────────────────
class B02_Setup(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The setup.")), rt=0.4)
        q = lcard("a question", 40).move_to([-4.3, 1.75, 0])
        a = lcard("answer A", 40).move_to([-4.3, 0.55, 0])
        b = lcard("answer B", 40).move_to([-4.3, -0.65, 0])
        judge = lcard("judge model", 46).move_to([0.6, 0.55, 0])
        verdict = lcard("“A is better”", 44).move_to([4.6, 0.55, 0])
        ins = VGroup(*[arr(m.get_right(), judge.get_left() + UP * 0.25 * (1 - k)) for k, m in enumerate((q, a, b))])
        out = arr(judge.get_right(), verdict.get_left())
        agree = at_left(lcard("agrees with people over 80% of the time", 40), -1.95)
        same = at_left(serif("about as often as people agree with each other", 34, INK_SOFT), -2.85)
        self.at(2.1)   # "Give a judge model a question"
        self.run(FadeIn(q), FadeIn(judge), Create(ins[0]), rt=0.6)
        self.at(4.1)   # "and two answers"
        self.run(FadeIn(a), FadeIn(b), Create(ins[1]), Create(ins[2]), rt=0.6)
        self.at(5.2)   # "and ask which is better"
        self.run(GrowArrow(out), FadeIn(verdict), rt=0.6)
        self.at(10.5)  # "the strongest judge agreed with people more than 80 percent"
        self.run(FadeIn(agree), rt=0.6)
        self.at(14.8)  # "about as often as people agree with each other"
        self.run(FadeIn(same), rt=0.5)
        self.at(17.45)


# ── B03 — position bias (23.34 s) ───────────────────────────────────────────
class B03_Order(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("First habit: order.")), rt=0.4)
        y1, y2 = 1.85, 0.95
        l1 = at_left(serif("ask", 34, INK_SOFT), y1)
        l2 = at_left(serif("swap", 34, INK_SOFT), y2)
        ca, cb = chip("A", 34).move_to([-4.2, y1, 0]), chip("B", 34).move_to([-3.3, y1, 0])
        a1 = arr([-2.75, y1, 0], [-1.85, y1, 0])
        p1 = serif("picks A", 36).move_to([-1.75, y1, 0], aligned_edge=LEFT)
        a2 = arr([-2.75, y2, 0], [-1.85, y2, 0])
        p2 = serif("picks B", 36).move_to([-1.75, y2, 0], aligned_edge=LEFT)
        fair = lcard("fair: same pick both times", 36).move_to([3.4, 1.4, 0])
        head = at_left(serif("same verdict after swapping", 32, INK_SOFT), 0.1)
        rows = [hbar("Claude v1", 23.8, -0.6, color=INK_SOFT, lsize=36),
                hbar("GPT-3.5", 46.2, -1.3, color=INK_SOFT, lsize=36),
                hbar("GPT-4", 65.0, -2.0, color=INK, lsize=36)]
        note = at_left(serif("Claude v1 picked the first answer 75% of the time", 32, INK_SOFT), -2.7)
        self.at(2.8)   # "wrote two similar answers"
        self.run(FadeIn(l1), FadeIn(ca), FadeIn(cb), rt=0.5)
        self.at(5.0)   # "asked for a verdict"
        self.run(GrowArrow(a1), FadeIn(p1), rt=0.5)
        self.at(6.4)   # "then swapped the order"
        ca2, cb2 = ca.copy(), cb.copy()
        self.add(ca2, cb2)
        self.run(FadeIn(l2), ca2.animate.move_to([-3.3, y2, 0]), cb2.animate.move_to([-4.2, y2, 0]), rt=0.8)
        self.at(7.4)   # "and asked again"
        self.run(GrowArrow(a2), FadeIn(p2), rt=0.5)
        self.at(8.4)   # "A fair judge would give the same verdict both times"
        self.run(FadeIn(fair), rt=0.5)
        self.at(11.7)  # "Claude v1 did that less than a quarter of the time"
        self.run(FadeIn(head), show_bar(rows[0]), rt=0.7)
        self.at(15.4)  # "mostly it just picked whichever answer came first"
        self.run(FadeIn(note), rt=0.5)
        self.at(20.2)  # "Even the best judge, GPT-4, held steady only 65 percent"
        self.run(LaggedStart(show_bar(rows[1]), show_bar(rows[2]), lag_ratio=0.5), rt=1.0)
        self.at(23.34)


# ── B04 — length bias (18.79 s) ─────────────────────────────────────────────
class B04_Length(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Second habit: length.")), rt=0.4)
        step = 0.43

        def row(k, n, color):
            y = 1.95 - step * k
            num = mono(f"{n}.", 26, color).move_to([-5.75, y, 0])
            ln = Line([-5.3, y, 0], [-3.4, y, 0], color=color, stroke_width=6)
            return VGroup(num, ln)

        orig = VGroup(*[row(5 + k, k + 1, INK) for k in range(5)])
        copy_ = VGroup(*[row(k, k + 1, INK_SOFT) for k in range(5)])
        renum = VGroup(*[mono(f"{k + 6}.", 26).move_to(orig[k][0]) for k in range(5)])
        brace = Brace(copy_, RIGHT, color=INK_SOFT)
        blab = serif("reworded copy", 32, INK_SOFT).next_to(brace, RIGHT, buff=0.3)
        src = at_left(serif("23 answers with numbered lists", 34, INK_SOFT), 1.85, -2.2)
        nothing = at_left(lcard("nothing new, just longer", 38), 0.25, -2.2)
        head = at_left(serif("judge picked the padded version", 32, INK_SOFT), -0.6, -2.2)
        kw = dict(x0=0.4, full=3.9, vmax=23, lx=-2.2, lsize=34, vsize=30)
        rows = [hbar("Claude v1", 21, -1.25, val="21 of 23", **kw),
                hbar("GPT-3.5", 21, -1.9, val="21 of 23", **kw),
                hbar("GPT-4", 2, -2.55, color=INK, val="2 of 23", **kw)]
        self.at(1.6)   # "They took 23 answers containing numbered lists"
        self.run(LaggedStart(*[FadeIn(r) for r in orig], lag_ratio=0.2), FadeIn(src), rt=0.8)
        self.at(6.6)   # "putting a reworded copy of the list on top"
        self.run(LaggedStart(*[Create(r) for r in copy_], lag_ratio=0.2),
                 *[ReplacementTransform(orig[k][0], renum[k]) for k in range(5)], rt=1.2)
        self.run(GrowFromCenter(brace), FadeIn(blab), rt=0.4)
        self.at(9.7)   # "Nothing new, just longer"
        self.run(FadeIn(nothing), rt=0.5)
        self.at(12.1)  # "Two of the three judges preferred the padded version 21 times"
        self.run(FadeIn(head), LaggedStart(show_bar(rows[0]), show_bar(rows[1]), lag_ratio=0.4), rt=1.0)
        self.at(16.8)  # "GPT-4 was fooled only twice"
        self.run(show_bar(rows[2]), rt=0.5)
        self.at(18.79)


# ── B05 — self-preference (19.07 s) ─────────────────────────────────────────
class B05_Self(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Third: self-preference.")), rt=0.4)
        judge = lcard("judge model", 44).move_to([-3.9, 0.85, 0])
        other = lcard("answer by another model", 36).move_to([2.9, 1.6, 0])
        own = lcard("answer by its own model", 36).move_to([2.9, 0.1, 0])
        a_o = arr(judge.get_right(), other.get_left(), color=INK_SOFT)
        a_s = arr(judge.get_right(), own.get_left())
        higher = serif("rated higher", 34, INK).next_to(own, DOWN, buff=0.2)
        q = at_left(serif("favors its own answers?", 46), -1.15)
        small = at_left(serif("the authors: too little data to call it a bias", 34, INK_SOFT), -1.95)
        verdict = at_left(lcard("not proven: a risk to check", 40), -2.75)
        self.at(1.1)   # "a judge may favor answers written by its own model"
        self.run(FadeIn(judge), FadeIn(other), FadeIn(own), Create(a_o), Create(a_s), rt=0.8)
        self.run(FadeIn(q), rt=0.4)
        self.at(7.6)   # "rated their own answers higher"
        self.run(a_s.animate.set_stroke(width=9), FadeIn(higher), rt=0.5)
        self.at(11.2)  # "the authors say plainly that their data was too small"
        self.run(FadeIn(small), rt=0.5)
        self.at(16.2)  # "treat it as a risk to check, not a proven fact"
        self.run(FadeIn(verdict), rt=0.5)
        self.at(19.07)


# ── B06 — fix 1: ask twice (10.60 s) ────────────────────────────────────────
class B06_Swap(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Fix 1: ask twice.")), rt=0.4)
        rows = VGroup()
        for i, (x, y_) in enumerate((("A", "B"), ("B", "A"))):
            y = 1.6 - 1.2 * i
            lab = at_left(serif(("order 1", "order 2")[i], 36, INK_SOFT), y)
            c1, c2 = chip(x, 34).move_to([-3.9, y, 0]), chip(y_, 34).move_to([-3.0, y, 0])
            a = arr([-2.45, y, 0], [-1.55, y, 0])
            p = serif("picks A", 38).move_to([-1.45, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(lab, c1, c2, a, p))
        ticks = VGroup(*[tick().next_to(r[4], RIGHT, buff=0.3) for r in rows])
        win = lcard("both agree: counts as a win", 38).move_to([3.4, 1.0, 0])
        tie = at_left(serif("if they disagree: a tie", 40), -1.1)
        study = at_left(serif("the study used this rule in its own experiments", 32, INK_SOFT), -2.1)
        self.at(2.3)   # "ask twice, once in each order"
        self.run(FadeIn(rows[0][:3]), GrowArrow(rows[0][3]), FadeIn(rows[0][4]), rt=0.6)
        self.at(3.3)
        self.run(FadeIn(rows[1][:3]), GrowArrow(rows[1][3]), FadeIn(rows[1][4]), rt=0.6)
        self.at(5.1)   # "count a win only when both verdicts agree"
        self.run(Create(ticks[0]), Create(ticks[1]), FadeIn(win), rt=0.6)
        self.run(FadeIn(tie), rt=0.4)
        self.at(7.4)   # "The study used this rule"
        self.run(FadeIn(study), rt=0.5)
        self.at(10.60)


# ── B07 — fix 2: the answer key (22.06 s) ───────────────────────────────────
class B07_Key(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Fix 2: the answer key.")), rt=0.4)
        head = at_left(serif("math questions: judge failures out of 20", 32, INK_SOFT), 2.15)
        grids, labs = [], []
        for i, (lab, n) in enumerate((("no answer key\n14 of 20", 14), ("with answer key\n3 of 20", 3))):
            y = 1.15 - 1.35 * i
            labs.append(at_left(serif(lab, 34), y))
            g = VGroup(*[Square(0.3).set_stroke(INK_SOFT, width=2).set_fill(PAGE, opacity=1) for _ in range(20)])
            g.arrange(RIGHT, buff=0.08).move_to([0, y, 0]).align_to([-2.4, 0, 0], LEFT)
            grids.append((g, n))
        fs_head = at_left(serif("a few worked examples: GPT-4 consistency", 32, INK_SOFT), -1.25)
        r1 = hbar("before", 65.0, -1.9, lsize=34, val="65%")
        r2 = hbar("with examples", 77.5, -2.6, color=INK, lsize=34)
        self.at(4.6)   # "On math questions"
        self.run(FadeIn(head), rt=0.4)
        self.at(5.9)   # "judges failed 14 times out of 20"
        self.run(FadeIn(labs[0]), LaggedStart(*[FadeIn(s) for s in grids[0][0]], lag_ratio=0.05), rt=0.8)
        self.run(*[s.animate.set_fill(SPARK, opacity=1).set_stroke(SPARK) for s in grids[0][0][:14]], rt=0.6)
        self.at(11.4)  # "but only 3 times out of 20 when given a reference answer"
        self.run(FadeIn(labs[1]), LaggedStart(*[FadeIn(s) for s in grids[1][0]], lag_ratio=0.05), rt=0.8)
        self.run(*[s.animate.set_fill(SPARK, opacity=1).set_stroke(SPARK) for s in grids[1][0][:3]], rt=0.5)
        self.at(15.5)  # "Showing a few worked examples helps too"
        self.run(FadeIn(fs_head), show_bar(r1), rt=0.6)
        self.at(19.0)  # "It raised GPT-4's consistency from 65 to 77.5 percent"
        self.run(show_bar(r2), rt=0.6)
        self.at(22.06)


# ── B08 — my judge (20.25 s) ────────────────────────────────────────────────
class B08_Mine(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("My judge.")), rt=0.4)
        items = ("sees the gold answer",
                 "never sees which system wrote it",
                 "hand-checked sample: 116 decisions, 94% agree",
                 "mistakes spread evenly: 3 of 35 · 2 of 28 · 2 of 29")
        boxes, texts, ticks = VGroup(), VGroup(), VGroup()
        for i, t in enumerate(items):
            y = 1.85 - 1.2 * i
            b = Square(0.42).set_stroke(INK_SOFT, width=3).move_to([-5.7, y, 0])
            tx = serif(t, 40).move_to([0, y, 0]).align_to([-5.2, 0, 0], LEFT)
            fit(tx, 11.0)
            boxes.add(b)
            texts.add(tx)
            ticks.add(tick(s=0.42).move_to(b))
        self.run(LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.2), rt=0.6)
        for k, t0 in enumerate((3.3, 4.3, 10.0, 15.8)):
            self.at(t0)
            self.run(Create(ticks[k]), FadeIn(texts[k]), rt=0.5)
        self.at(20.25)


# ── B10 — outro (4.63 s) ────────────────────────────────────────────────────
class B10_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        t1 = serif("Why AI Judges Can Be Biased", 80)
        t2 = serif("order, length, self-preference", 52, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.55, 0])
        fit(title, 11.5)
        rule = Line(LEFT * 4.6, RIGHT * 4.6, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.3)
        mark = wordmark(0.7).move_to([0, -1.6, 0])
        handle = serif("@HumanitariansAI", 56).next_to(mark, DOWN, buff=0.4)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
