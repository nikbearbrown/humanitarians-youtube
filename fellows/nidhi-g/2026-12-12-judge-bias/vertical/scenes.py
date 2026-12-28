"""
Manim scenes for judge-bias/vertical: NATIVE 9:16 (frame 4.5 x 8 units).
Portrait rules: serif >= 36, mono >= 26, wrap (never shrink below the type floor).
Sources as in ../scenes.py (Zheng et al. 2023, arXiv 2306.05685; RESEARCH_PLAN sec 14).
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


OUTRO_S = 4.63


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


LIGHT = "#B9B5A6"


def ibar(label, v, y, vmax=100, x0=-0.4, full=1.4, color=INK_SOFT, val=None):
    """Label and bar on one line (compact portrait rows)."""
    lab = left(serif(label, 36), y)
    b = Rectangle(width=max(full * v / vmax, 0.05), height=0.3).set_fill(color, opacity=1).set_stroke(width=0)
    b.move_to([x0 + b.width / 2, y, 0])
    t = mono(val if val is not None else f"{v}%", 26).next_to(b, RIGHT, buff=0.12)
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
        q = left(lcard("a question", 36), 2.5)
        a = left(lcard("answer A", 36), 1.78)
        b = left(lcard("answer B", 36), 1.06)
        judge = left(lcard("judge model", 40), 0.18)
        bx = VGroup(q, a, b).get_right()[0] + 0.25
        ins = VGroup(arr([bx, 1.78, 0], [bx, judge.get_top()[1], 0]))
        verdict = left(lcard("“A is better”", 36), -0.9)
        out = arr([judge.get_center()[0], judge.get_bottom()[1], 0], [judge.get_center()[0], verdict.get_top()[1], 0])
        agree = left(lcard("agrees with people\nmore than 80%", 36), -1.9)
        same = left(serif("same as people do", 36, INK_SOFT), -2.7)
        self.at(2.1)   # "Give a judge model a question"
        self.run(FadeIn(q), FadeIn(judge), rt=0.6)
        self.at(4.1)   # "and two answers"
        self.run(FadeIn(a), FadeIn(b), GrowArrow(ins[0]), rt=0.6)
        self.at(5.2)   # "and ask which is better"
        self.run(GrowArrow(out), FadeIn(verdict), rt=0.6)
        self.at(8.2)   # "in one 2023 study the strongest judge agreed with people"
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
        y1, y2 = 2.4, 1.75
        ca, cb = chip("A", 30).move_to([-1.6, y1, 0]), chip("B", 30).move_to([-1.0, y1, 0])
        a1 = arr([-0.6, y1, 0], [-0.05, y1, 0])
        p1 = serif("picks A", 36).move_to([0.05, y1, 0], aligned_edge=LEFT)
        a2 = arr([-0.6, y2, 0], [-0.05, y2, 0])
        p2 = serif("picks B", 36).move_to([0.05, y2, 0], aligned_edge=LEFT)
        fair = left(lcard("fair: same pick\nboth times", 36), -2.2)
        head = left(serif("same verdict\nafter swapping", 36, INK_SOFT), 0.95)
        rows = [ibar("Claude v1", 23.8, 0.15, x0=0.1, full=1.1), ibar("GPT-3.5", 46.2, -0.4, x0=0.1, full=1.1),
                ibar("GPT-4", 65.0, -0.95, x0=0.1, full=1.1, color=INK)]
        note = left(wrap("Claude v1 picked the first answer 75% of the time", 36, 3.6, INK_SOFT), -2.2)
        self.at(2.8)   # "wrote two similar answers"
        self.run(FadeIn(ca), FadeIn(cb), rt=0.5)
        self.at(5.0)   # "asked for a verdict"
        self.run(GrowArrow(a1), FadeIn(p1), rt=0.5)
        self.at(6.4)   # "then swapped the order"
        ca2, cb2 = ca.copy(), cb.copy()
        self.add(ca2, cb2)
        self.run(ca2.animate.move_to([-1.0, y2, 0]), cb2.animate.move_to([-1.6, y2, 0]), rt=0.8)
        self.at(7.4)   # "and asked again"
        self.run(GrowArrow(a2), FadeIn(p2), rt=0.5)
        self.at(8.4)   # "A fair judge would give the same verdict both times"
        self.run(FadeIn(fair), rt=0.5)
        self.at(11.7)  # "Claude v1 did that less than a quarter of the time"
        self.run(FadeIn(head), show_bar(rows[0]), rt=0.7)
        self.at(15.4)  # "mostly it just picked whichever answer came first"
        self.run(FadeOut(fair), FadeIn(note), rt=0.5)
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
        step = 0.29

        def row(k, n, color):
            y = 2.4 - step * k
            num = Dot([-1.62, y, 0], radius=0.05, color=color)
            ln = Line([-1.3, y, 0], [-0.55, y, 0], color=color, stroke_width=5)
            return VGroup(num, ln)

        orig = VGroup(*[row(5 + k, k + 1, INK) for k in range(5)])
        copy_ = VGroup(*[row(k, k + 1, INK_SOFT) for k in range(5)])
        brace = Brace(copy_, RIGHT, color=INK_SOFT)
        blab = serif("reworded\ncopy", 36, INK_SOFT).next_to(brace, RIGHT, buff=0.2)
        src = serif("23 answers\nwith lists", 36, INK_SOFT).move_to([0, orig.get_center()[1], 0]).align_to([-0.35, 0, 0], LEFT)
        nothing = left(lcard("nothing new,\njust longer", 36), -1.6)
        head = left(serif("picked the\npadded version", 36, INK_SOFT), -0.95)
        kw = dict(vmax=23, x0=0.1, full=0.75)
        rows = [ibar("Claude v1", 21, -1.8, val="21/23", **kw), ibar("GPT-3.5", 21, -2.3, val="21/23", **kw),
                ibar("GPT-4", 2, -2.8, color=INK, val="2/23", **kw)]
        self.at(1.6)   # "They took 23 answers containing numbered lists"
        self.run(LaggedStart(*[FadeIn(r) for r in orig], lag_ratio=0.2), FadeIn(src), rt=0.8)
        self.at(6.6)   # "putting a reworded copy of the list on top"
        self.run(LaggedStart(*[Create(r) for r in copy_], lag_ratio=0.2), rt=1.2)
        self.run(GrowFromCenter(brace), FadeIn(blab), rt=0.4)
        self.at(9.1)   # "Nothing new, just longer"
        self.run(FadeIn(nothing), rt=0.5)
        self.at(12.1)  # "Two of the three judges preferred the padded version 21 times"
        self.run(FadeOut(nothing), FadeIn(head), LaggedStart(show_bar(rows[0]), show_bar(rows[1]), lag_ratio=0.4), rt=1.0)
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
        judge = lcard("judge model", 40).move_to([0, 2.3, 0])
        other = lcard("another\nmodel", 36).move_to([-0.95, 0.85, 0])
        own = lcard("its own\nmodel", 36).move_to([0.95, 0.85, 0])
        a_o = arr(judge.get_bottom() + LEFT * 0.3, other.get_top(), color=INK_SOFT)
        a_s = arr(judge.get_bottom() + RIGHT * 0.3, own.get_top())
        higher = serif("rated higher", 36).next_to(own, DOWN, buff=0.18).align_to([1.9, 0, 0], RIGHT)
        q = left(serif("favors its own\nanswers?", 40), -0.8)
        small = left(wrap("the authors: too little data to call it a bias", 36, 3.6, INK_SOFT), -2.05)
        verdict = left(lcard("not proven:\na risk to check", 36), -2.05)
        self.at(1.1)   # "a judge may favor answers written by its own model"
        self.run(FadeIn(judge), FadeIn(other), FadeIn(own), GrowArrow(a_o), GrowArrow(a_s), rt=0.8)
        self.run(FadeIn(q), rt=0.4)
        self.at(7.6)   # "rated their own answers higher"
        self.run(a_s.animate.set_stroke(width=9), FadeIn(higher), rt=0.5)
        self.at(11.2)  # "their data was too small"
        self.run(FadeIn(small), rt=0.5)
        self.at(16.2)  # "treat it as a risk to check, not a proven fact"
        self.run(ReplacementTransform(small, verdict), rt=0.6)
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
            y = 2.35 - 0.75 * i
            c1, c2 = chip(x, 30).move_to([-1.6, y, 0]), chip(y_, 30).move_to([-1.0, y, 0])
            a = arr([-0.6, y, 0], [-0.05, y, 0])
            p = serif("picks A", 36).move_to([0.05, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(c1, c2, a, p))
        ticks = VGroup(*[tick().next_to(r[3], RIGHT, buff=0.15) for r in rows])
        win = left(lcard("both agree:\ncounts as a win", 36), 0.35)
        tie = left(serif("disagree: a tie", 36), -0.85)
        study = left(serif("the study used\nthis rule itself", 36, INK_SOFT), -2.0)
        self.at(2.3)   # "ask twice, once in each order"
        self.run(FadeIn(rows[0][:2]), GrowArrow(rows[0][2]), FadeIn(rows[0][3]), rt=0.6)
        self.at(3.3)
        self.run(FadeIn(rows[1][:2]), GrowArrow(rows[1][2]), FadeIn(rows[1][3]), rt=0.6)
        self.at(4.6)   # "count a win only when both verdicts agree"
        self.run(Create(ticks[0]), Create(ticks[1]), FadeIn(win), FadeIn(tie), rt=0.6)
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
        head = left(serif("math questions:\njudge failures", 36, INK_SOFT), 2.3)
        grids, labs = [], []
        for i, (lab, n) in enumerate((("no key: 14 of 20", 14), ("with key: 3 of 20", 3))):
            y = 1.4 - 1.35 * i
            labs.append(left(serif(lab, 36), y))
            g = VGroup(*[Square(0.26).set_stroke(INK_SOFT, width=2).set_fill(PAGE, opacity=1) for _ in range(20)])
            g.arrange_in_grid(rows=2, cols=10, buff=0.08)
            left(g, y - 0.6)
            grids.append(g)
        fs_head = left(serif("worked examples:\nGPT-4 consistency", 36, INK_SOFT), -1.6)
        r1 = ibar("before", 65.0, -2.3, x0=-0.5, val="65%")
        r2 = ibar("after", 77.5, -2.8, x0=-0.5, color=INK)
        self.at(4.6)   # "On math questions"
        self.run(FadeIn(head), rt=0.4)
        self.at(5.9)   # "judges failed 14 times out of 20"
        self.run(FadeIn(labs[0]), LaggedStart(*[FadeIn(s) for s in grids[0]], lag_ratio=0.05),
                 LaggedStart(*[FadeIn(s) for s in grids[1]], lag_ratio=0.05), rt=0.8)
        self.run(*[s.animate.set_fill(SPARK, opacity=1).set_stroke(SPARK) for s in grids[0][:14]], rt=0.6)
        self.at(11.4)  # "only 3 times out of 20 when given a reference answer"
        self.run(FadeIn(labs[1]), rt=0.5)
        self.run(*[s.animate.set_fill(SPARK, opacity=1).set_stroke(SPARK) for s in grids[1][:3]], rt=0.5)
        self.at(15.5)  # "Showing a few worked examples helps too"
        self.run(FadeIn(fs_head), show_bar(r1), rt=0.6)
        self.at(19.0)  # "from 65 to 77.5 percent"
        self.run(show_bar(r2), rt=0.6)
        self.at(22.06)


# ── B08 — my judge (20.25 s) ────────────────────────────────────────────────
class B08_Mine(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("My judge.")), rt=0.4)
        items = ("sees the gold\nanswer",
                 "never sees which\nsystem wrote it",
                 "sample of 116\nchecked by hand:\n94% agree",
                 "mistakes spread\nevenly: 3/35,\n2/28, 2/29")
        texts = VGroup(*[serif(t, 36) for t in items])
        top = 2.6
        boxes, ticks = VGroup(), VGroup()
        for tx in texts:
            tx.move_to([0, top - tx.height / 2, 0]).align_to([-1.3, 0, 0], LEFT)
            b = Square(0.3).set_stroke(INK_SOFT, width=3).move_to([-1.67, tx.get_top()[1] - 0.2, 0])
            boxes.add(b)
            ticks.add(tick(s=0.3).move_to(b))
            top = tx.get_bottom()[1] - 0.28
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
        t1 = serif("Why AI Judges\nCan Be Biased", 46)
        t2 = serif("order, length,\nself-preference", 40, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.35, 0])
        rule = Line(LEFT * 1.7, RIGHT * 1.7, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.25)
        mark = wordmark(0.3).move_to([0, -1.85, 0])
        handle = fit(serif("@HumanitariansAI", 42), 3.6).next_to(mark, DOWN, buff=0.35)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
