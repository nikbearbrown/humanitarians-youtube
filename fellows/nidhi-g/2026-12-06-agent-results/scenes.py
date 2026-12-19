"""
Manim scenes for agent-results (16:9). Body beats B02-B12 + @HumanitariansAI outro B14.

All numbers from agentic-repl-v2 RESEARCH_PLAN sec. 16 (one run per system, logs/once_runs.json):
MuSiQue 74.5/66.0/56.2/44.2; clean 59.7/48.2/31.2 (558); HotpotQA 91.5/87.8, clean 75.0/66.1;
LV-Eval 13.7/12.1; steps; citations 547/326/137; overfit 73.5/75.0/74.5; cost; DocFinQA v1/v2.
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


LIGHT = "#B9B5A6"


def hbar(label, v, y, x0=-2.6, full=7.5, vmax=100, color=INK_SOFT, val=None, lx=-6.0, lsize=38, vsize=32):
    lab = at_left(serif(label, lsize), y, lx)
    b = Rectangle(width=max(full * v / vmax, 0.05), height=0.5).set_fill(color, opacity=1).set_stroke(width=0)
    b.move_to([x0 + b.width / 2, y, 0])
    t = mono(val if val is not None else f"{v}%", vsize).next_to(b, RIGHT, buff=0.25)
    return VGroup(lab, b, t)


def show_bar(r):
    return AnimationGroup(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]))


OUTRO_S = 3.93


# ── B02 — the setup (21.23 s) ───────────────────────────────────────────────
class B02_Rules(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The setup.")), rt=0.4)
        fz = at_left(lcard("agent frozen before testing", 38), 1.75)
        base = at_left(serif("same model · same keyword index · same grading", 36, INK_SOFT), 0.75)
        specs = (("IRCoT", "searches and\nreasons, in turns"), ("retrieval", "grabs passages,\nthen answers"),
                 ("memory", "answers with\nno documents"), ("my agent", "writes code\nto search"))
        cols = VGroup()
        for i, (n, d) in enumerate(specs):
            x = -4.65 + 3.1 * i
            c = lcard(n, 40).move_to([x, -0.6, 0])
            t = serif(d, 30, INK_SOFT).next_to(c, DOWN, buff=0.25)
            cols.add(VGroup(c, t))
        self.at(1.2)   # "The agent was frozen before testing"
        self.run(FadeIn(fz), rt=0.5)
        self.at(3.8)   # "Every system used the same model"
        self.run(FadeIn(base), rt=0.5)
        for c, t in zip(cols, (10.8, 14.0, 18.4, 20.6)):
            self.at(t)
            self.run(FadeIn(c), rt=0.4)
        self.at(21.23)


# ── B03 — MuSiQue (15.79 s) ─────────────────────────────────────────────────
class B03_Musique(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("MuSiQue: 1,000 questions.")), rt=0.4)
        sub = at_left(serif("multi-step questions · judged accuracy", 32, INK_SOFT), 2.1)
        rows = [hbar("agent", 74.5, 1.1, color=INK), hbar("IRCoT", 66.0, 0.2), hbar("retrieval", 56.2, -0.7),
                hbar("memory", 44.2, -1.6, color=LIGHT)]
        gap = at_left(lcard("+8.5 points over IRCoT", 40), -2.7)
        self.run(FadeIn(sub), rt=0.4)
        self.at(5.8)   # "the agent scored 74.5%"
        self.run(show_bar(rows[0]), rt=0.6)
        self.at(7.8)   # "IRCoT scored 66, retrieval 56, and memory 44"
        self.run(LaggedStart(*[show_bar(r) for r in rows[1:]], lag_ratio=0.5), rt=2.0)
        self.at(11.3)  # "That's 8.5 points over the strongest baseline"
        self.run(FadeIn(gap), rt=0.5)
        self.at(15.79)


# ── B04 — the clean subset (11.46 s) ────────────────────────────────────────
class B04_Clean(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Could it just remember?")), rt=0.4)
        sub = at_left(serif("only questions it gets wrong with no documents: 558", 34, INK_SOFT), 2.1)
        rows = [hbar("agent", 59.7, 0.95, color=INK), hbar("IRCoT", 48.2, 0.05), hbar("retrieval", 31.2, -0.85)]
        gap = at_left(lcard("+11.5 points over IRCoT", 40), -2.2)
        self.at(3.6)   # "So I kept only the questions it gets wrong"
        self.run(FadeIn(sub), rt=0.5)
        self.at(7.0)   # "558 of them"
        self.run(LaggedStart(*[show_bar(r) for r in rows], lag_ratio=0.4), rt=1.4)
        self.at(9.5)   # "the gap grows to 11.5 points"
        self.run(FadeIn(gap), rt=0.5)
        self.at(11.46)


# ── B05 — HotpotQA and LV-Eval (17.34 s) ────────────────────────────────────
class B05_Others(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Two more test sets.")), rt=0.4)
        kw = dict(x0=-3.9, full=3.6, lsize=32, vsize=28)
        h1 = at_left(serif("HotpotQA", 36), 2.0)
        r1 = [hbar("agent", 91.5, 1.3, color=INK, **kw), hbar("retrieval", 87.8, 0.6, **kw)]
        h2 = at_left(serif("HotpotQA, clean subset", 32, INK_SOFT), -0.3)
        r2 = [hbar("agent", 75.0, -1.0, color=INK, **kw), hbar("retrieval", 66.1, -1.7, **kw)]
        kw2 = dict(x0=3.2, full=3.6, lsize=32, vsize=28, lx=1.3)
        h3 = at_left(serif("LV-Eval", 36), 2.0, 1.3)
        r3 = [hbar("agent", 13.7, 1.3, color=INK, **kw2), hbar("retrieval", 12.1, 0.6, **kw2)]
        nd = at_left(lcard("no real difference", 36), -0.4, 1.3)
        self.at(0.6)   # "On HotpotQA"
        self.run(FadeIn(h1), LaggedStart(*[show_bar(r) for r in r1], lag_ratio=0.5), rt=1.0)
        self.at(6.0)   # "and 75 to 66 on the clean subset"
        self.run(FadeIn(h2), LaggedStart(*[show_bar(r) for r in r2], lag_ratio=0.5), rt=1.0)
        self.at(9.6)   # "On LV-Eval, a very hard set"
        self.run(FadeIn(h3), LaggedStart(*[show_bar(r) for r in r3], lag_ratio=0.5), rt=1.0)
        self.at(15.2)  # "That's no real difference"
        self.run(FadeIn(nd), rt=0.5)
        self.at(17.34)


# ── B06 — by number of steps (12.46 s) ──────────────────────────────────────
class B06_Steps(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Harder questions.")), rt=0.4)
        cols = ((INK, "agent"), (INK_SOFT, "IRCoT"), (LIGHT, "retrieval"))
        leg = VGroup(*[VGroup(Square(0.26).set_fill(c, opacity=1).set_stroke(width=0), serif(n, 30, INK_SOFT)).arrange(RIGHT, buff=0.15)
                       for c, n in cols]).arrange(RIGHT, buff=0.6)
        at_left(leg, 2.15)
        data = (("two-step", 518, (405, 382, 328)), ("three-step", 316, (244, 203, 175)), ("four-step", 166, (96, 75, 59)))
        groups = VGroup()
        for g, (name, n, vals) in enumerate(data):
            y0 = 1.35 - 1.5 * g
            lab = at_left(serif(name, 36), y0 - 0.38)
            bars = VGroup()
            for k, v in enumerate(vals):
                y = y0 - 0.38 * k
                b = Rectangle(width=6.0 * v / n, height=0.3).set_fill(cols[k][0], opacity=1).set_stroke(width=0)
                b.move_to([-2.8 + b.width / 2, y, 0])
                t = mono(f"{v} of {n}", 26).next_to(b, RIGHT, buff=0.2)
                bars.add(VGroup(b, t))
            groups.add(VGroup(lab, bars))
        self.run(FadeIn(leg), rt=0.4)
        self.at(1.0)   # "The gap is much bigger on harder questions"
        self.run(LaggedStart(*[FadeIn(g) for g in groups[:2]], lag_ratio=0.4), rt=1.0)
        self.at(4.5)   # "On four-step questions"
        self.run(FadeIn(groups[2][0]), groups[0].animate.set_opacity(0.6), groups[1].animate.set_opacity(0.6), rt=0.5)
        self.at(6.8)   # "the agent got 96 of 166"
        self.run(GrowFromEdge(groups[2][1][0][0], LEFT), FadeIn(groups[2][1][0][1]), rt=0.4)
        self.at(9.4)   # "IRCoT got 75, and retrieval 59"
        self.run(LaggedStart(*[AnimationGroup(GrowFromEdge(b[0], LEFT), FadeIn(b[1])) for b in groups[2][1][1:]], lag_ratio=0.6), rt=1.2)
        self.at(12.46)


# ── B07 — citations (20.16 s) ───────────────────────────────────────────────
class B07_Cites(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Backed by citations.")), rt=0.4)
        sub = at_left(serif("correct and supported answers, MuSiQue test (1,000)", 32, INK_SOFT), 2.1)
        kw = dict(vmax=1000, full=8.0)
        rows = [hbar("agent", 547, 1.1, color=INK, val="547", **kw), hbar("IRCoT", 326, 0.2, val="326", **kw),
                hbar("retrieval", 137, -0.7, val="137", **kw)]
        cav = VGroup(serif("caveat: answers given when it runs out of steps skip the check", 34),
                     serif("322 of 1,000", 34, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        cc = card(cav.width + 0.6, cav.height + 0.45)
        cg = at_left(VGroup(cc, cav.move_to(cc)), -2.3)
        self.run(FadeIn(sub), rt=0.4)
        self.at(4.0)   # "it gave 547 answers"
        self.run(show_bar(rows[0]), rt=0.6)
        self.at(8.9)   # "against 326 for IRCoT"
        self.run(show_bar(rows[1]), rt=0.5)
        self.at(10.4)  # "and 137 for retrieval"
        self.run(show_bar(rows[2]), rt=0.5)
        self.at(12.4)  # "One caveat"
        self.run(FadeIn(cg), rt=0.5)
        self.at(20.16)


# ── B08 — overfitting check (11.22 s) ───────────────────────────────────────
class B08_Overfit(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Did tuning overfit?")), rt=0.4)
        pts = ((-3.8, 73.5, "untouched tuning\nquestions"), (0.0, 75.0, "held-out half"), (3.8, 74.5, "test"))
        line = Line([-5.0, 0.3, 0], [5.0, 0.3, 0], color=INK_SOFT, stroke_width=2).set_opacity(0.5)
        dots = VGroup()
        for x, v, name in pts:
            y = 0.3 + (v - 74.0) * 0.5
            d = Dot([x, y, 0], radius=0.14, color=INK)
            val = mono(f"{v}%", 40).next_to(d, UP, buff=0.3)
            lab = serif(name, 32, INK_SOFT).move_to([x, -1.05, 0])
            dots.add(VGroup(d, val, lab))
        verdict = serif("no sign of overfitting", 42).move_to([0, -2.5, 0])
        self.run(Create(line), rt=0.4)
        for g, t in zip(dots, (1.9, 5.8, 8.8)):
            self.at(t)
            self.run(GrowFromCenter(g[0]), FadeIn(g[1]), FadeIn(g[2]), rt=0.4)
        self.at(10.0)  # "No sign of it"
        self.run(FadeIn(verdict), rt=0.4)
        self.at(11.22)


# ── B09 — cost (7.59 s) ─────────────────────────────────────────────────────
class B09_Cost(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("It’s not free.")), rt=0.4)
        specs = (("agent", "$0.0092", None), ("IRCoT", "$0.0031", "agent ≈ 3×"), ("retrieval", "$0.0011", "agent ≈ 8×"))
        cols = VGroup()
        for i, (n, v, r) in enumerate(specs):
            x = -4.0 + 4.0 * i
            big = serif(v, 72, INK if i == 0 else INK_SOFT).move_to([x, 0.7, 0])
            lab = serif(n, 38).next_to(big, DOWN, buff=0.3)
            cost = float(v[1:])
            b = Rectangle(width=3.0 * cost / 0.0092, height=0.4).set_fill(INK if i == 0 else INK_SOFT, opacity=1).set_stroke(width=0)
            b.move_to([x - 1.5 + b.width / 2, 1.85, 0])
            g = VGroup(big, lab, b)
            if r:
                g.add(serif(r, 34, INK_SOFT).next_to(lab, DOWN, buff=0.3))
            cols.add(g)
        foot = serif("per question, at list price", 32, INK_SOFT).move_to([0, -2.6, 0])
        self.at(0.9)   # "About nine-tenths of a cent per question"
        self.run(FadeIn(cols[0][0]), FadeIn(cols[0][1]), GrowFromEdge(cols[0][2], LEFT), FadeIn(foot), rt=0.5)
        self.at(4.5)   # "three times IRCoT"
        self.run(FadeIn(VGroup(cols[1][0], cols[1][1], cols[1][3])), GrowFromEdge(cols[1][2], LEFT), rt=0.4)
        self.at(5.6)   # "and eight times plain retrieval"
        self.run(FadeIn(VGroup(cols[2][0], cols[2][1], cols[2][3])), GrowFromEdge(cols[2][2], LEFT), rt=0.4)
        self.at(7.59)


# ── B10 — the finance surprise (21.78 s) ────────────────────────────────────
class B10_Finance(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Finance reports: DocFinQA.")), rt=0.4)
        kw = dict(x0=-2.6, full=6.0)
        rows = [hbar("version 1", 58.9, 1.75, color=INK, **kw), hbar("retrieval", 58.5, 0.95, **kw)]
        tie = serif("a tie", 38, INK_SOFT).move_to([0, 1.35, 0]).align_to([3.6, 0, 0], LEFT)
        n1 = at_left(serif("version 1 was tuned only on MuSiQue", 34), -0.15)
        n2 = at_left(serif("the rule “changes must help finance too” wasn’t applied", 34, INK_SOFT), -0.75)
        steps = ("searched the\nquestion’s words", "not the table’s\nitems", "ran out\nof steps")
        flow = VGroup(*[lcard(s, 32) for s in steps]).arrange(RIGHT, buff=0.9)
        at_left(flow, -2.15)
        arrows = VGroup(*[arr([flow[i].get_right()[0], -2.15, 0], [flow[i + 1].get_left()[0], -2.15, 0]) for i in range(2)])
        self.at(1.6)   # "On DocFinQA, version 1"
        self.run(show_bar(rows[0]), rt=0.5)
        self.at(4.2)   # "tied plain retrieval"
        self.run(show_bar(rows[1]), FadeIn(tie), rt=0.5)
        self.at(7.0)   # "It was tuned only on MuSiQue"
        self.run(FadeIn(n1), rt=0.4)
        self.at(9.3)   # "My rule that changes must help finance too"
        self.run(FadeIn(n2), rt=0.4)
        self.at(14.8)  # "it searched for the question's wording"
        self.run(FadeIn(flow[0]), rt=0.4)
        self.at(17.8)  # "instead of the table's items"
        self.run(GrowArrow(arrows[0]), FadeIn(flow[1]), rt=0.4)
        self.at(20.4)  # "and ran out of steps"
        self.run(GrowArrow(arrows[1]), FadeIn(flow[2]), rt=0.4)
        self.at(21.78)


# ── B11 — version 2 (21.85 s) ───────────────────────────────────────────────
class B11_V2(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Version 2.")), rt=0.4)
        a1 = at_left(lcard("a short guide for\nnumber questions", 34), 1.35)
        a2 = at_left(lcard("a reminder at half\nthe step limit", 34), -0.25)
        tn = at_left(serif("tuned on 50 validation questions,\nconfirmed on 200 more", 30, INK_SOFT), -1.75)
        hd = at_left(serif("DocFinQA test (922)", 32, INK_SOFT), 2.0, 0.6)
        kw = dict(x0=2.5, full=3.6, lsize=32, vsize=28, lx=0.6)
        rows = [hbar("version 2", 62.1, 1.25, color=INK, **kw), hbar("version 1", 58.9, 0.5, **kw),
                hbar("retrieval", 58.5, -0.25, color=LIGHT, **kw)]
        gain = at_left(serif("+3.7 over retrieval", 36), -1.0, 0.6)
        cav = at_left(lcard("not run on MuSiQue:\nversion 1 stays the default", 32), -2.35, 0.6)
        self.at(1.0)   # "Version 2 adds a short guide for number questions"
        self.run(FadeIn(a1), rt=0.4)
        self.at(3.8)   # "and a reminder at half the step limit"
        self.run(FadeIn(a2), rt=0.4)
        self.at(7.1)   # "It was tuned on 50 validation questions"
        self.run(FadeIn(tn), rt=0.4)
        self.at(12.4)  # "Then it was tested once"
        self.run(FadeIn(hd), LaggedStart(*[show_bar(r) for r in rows], lag_ratio=0.4), rt=1.2)
        self.at(14.7)  # "3.7 points over retrieval"
        self.run(FadeIn(gain), rt=0.4)
        self.at(16.5)  # "But version 2 wasn't run on MuSiQue"
        self.run(FadeIn(cav), rt=0.5)
        self.at(21.85)


# ── B12 — still to do (9.81 s) ──────────────────────────────────────────────
class B12_Todo(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Still to do.")), rt=0.4)
        items = ("an embedding-search baseline", "a plain recursive language model comparison",
                 "a second run with another seed", "a check on a second model")
        rows = VGroup()
        for i, t in enumerate(items):
            y = 1.6 - 1.05 * i
            bx = Square(0.42).set_stroke(INK_SOFT, width=3).set_fill(PAGE, opacity=1).move_to([-5.7, y, 0])
            rows.add(VGroup(bx, serif(t, 40).next_to(bx, RIGHT, buff=0.4)))
        for r, t in zip(rows, (0.7, 2.6, 6.0, 8.1)):
            self.at(t)
            self.run(Create(r[0]), FadeIn(r[1]), rt=0.4)
        self.at(9.81)


# ── B14 — outro (3.93 s) ────────────────────────────────────────────────────
class B14_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        t1 = serif("Did My Agent Work?", 84)
        t2 = serif("results, caveats, what’s next", 56, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.55, 0])
        fit(title, 11.5)
        rule = Line(LEFT * 4.6, RIGHT * 4.6, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.3)
        mark = wordmark(0.7).move_to([0, -1.6, 0])
        handle = serif("@HumanitariansAI", 56).next_to(mark, DOWN, buff=0.4)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
