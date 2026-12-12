"""
Manim scenes for agent-results/vertical: NATIVE 9:16 (frame 4.5 x 8 units).
Portrait rules: serif >= 36, mono >= 26, wrap (never shrink below the type floor).
All numbers from agentic-repl-v2 RESEARCH_PLAN sec. 16, as in ../scenes.py.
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


OUTRO_S = 3.93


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
    c = card(tx.width + 0.4, tx.height + 0.26)
    return VGroup(c, tx.move_to(c))


LIGHT = "#B9B5A6"


def vbar(label, v, y, vmax=100, full=2.6, color=INK_SOFT, val=None, lsize=38):
    """Label on its own line, bar under it (portrait column)."""
    lab = left(serif(label, lsize), y)
    b = Rectangle(width=max(full * v / vmax, 0.05), height=0.34).set_fill(color, opacity=1).set_stroke(width=0)
    b.move_to([L + b.width / 2, y - 0.45, 0])
    t = mono(val if val is not None else f"{v}%", 26).next_to(b, RIGHT, buff=0.18)
    return VGroup(lab, b, t)


def ibar(label, v, y, full=1.1, color=INK_SOFT):
    """Label and bar on one line (compact rows)."""
    lab = left(serif(label, 36), y)
    b = Rectangle(width=full * v / 100, height=0.3).set_fill(color, opacity=1).set_stroke(width=0)
    b.move_to([-0.1 + b.width / 2, y, 0])
    t = mono(f"{v}", 26).next_to(b, RIGHT, buff=0.12)
    return VGroup(lab, b, t)


def show_bar(r):
    return AnimationGroup(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]))


# ── B02 — the setup (21.23 s) ───────────────────────────────────────────────
class B02_Rules(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The setup.")), rt=0.4)
        fz = left(lcard("agent frozen\nbefore testing", 38), 2.1)
        base = left(serif("same model, index\nand grading", 36, INK_SOFT), 0.85)
        cards = [left(lcard(n, 38), -0.1 - 0.74 * i) for i, n in enumerate(("IRCoT", "retrieval", "memory", "my agent"))]
        self.at(1.2)   # "The agent was frozen before testing"
        self.run(FadeIn(fz), rt=0.5)
        self.at(3.8)   # "Every system used the same model"
        self.run(FadeIn(base), rt=0.5)
        for c, t in zip(cards, (10.8, 14.0, 18.4, 20.6)):
            self.at(t)
            self.run(FadeIn(c), rt=0.4)
        self.at(21.23)


# ── B03 — MuSiQue (15.79 s) ─────────────────────────────────────────────────
class B03_Musique(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("MuSiQue: 1,000 Qs.")), rt=0.4)
        sub = left(serif("multi-step,\njudged accuracy", 36, INK_SOFT), 2.15)
        rows = [vbar("agent", 74.5, 1.2, color=INK), vbar("IRCoT", 66.0, 0.2), vbar("retrieval", 56.2, -0.8),
                vbar("memory", 44.2, -1.8, color=LIGHT)]
        gap = left(lcard("+8.5 over IRCoT", 36), 2.15)
        self.run(FadeIn(sub), rt=0.4)
        self.at(5.8)   # "the agent scored 74.5%"
        self.run(show_bar(rows[0]), rt=0.6)
        self.at(7.8)   # "IRCoT scored 66, retrieval 56, and memory 44"
        self.run(LaggedStart(*[show_bar(r) for r in rows[1:]], lag_ratio=0.5), rt=2.0)
        self.at(11.3)  # "That's 8.5 points over the strongest baseline"
        self.run(ReplacementTransform(sub, gap), rt=0.5)
        self.at(15.79)


# ── B04 — the clean subset (11.46 s) ────────────────────────────────────────
class B04_Clean(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Just remembering?")), rt=0.4)
        sub = left(serif("only questions it\nmisses with no\ndocuments: 558", 36, INK_SOFT), 1.95)
        rows = [vbar("agent", 59.7, 0.75, color=INK), vbar("IRCoT", 48.2, -0.25), vbar("retrieval", 31.2, -1.25)]
        gap = left(lcard("+11.5 over IRCoT", 36), -2.45)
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
        h1 = left(serif("HotpotQA", 40), 2.25)
        r1 = [ibar("agent", 91.5, 1.65, color=INK), ibar("retrieval", 87.8, 1.1)]
        h2 = left(serif("clean subset", 36, INK_SOFT), 0.45)
        r2 = [ibar("agent", 75.0, -0.1, color=INK), ibar("retrieval", 66.1, -0.65)]
        h3 = left(serif("LV-Eval", 40), -1.35)
        h3b = left(serif("LV-Eval: a tie", 40), -1.35)
        r3 = [ibar("agent", 13.7, -1.9, color=INK), ibar("retrieval", 12.1, -2.45)]
        self.at(0.6)   # "On HotpotQA"
        self.run(FadeIn(h1), LaggedStart(*[show_bar(r) for r in r1], lag_ratio=0.5), rt=1.0)
        self.at(6.0)   # "and 75 to 66 on the clean subset"
        self.run(FadeIn(h2), LaggedStart(*[show_bar(r) for r in r2], lag_ratio=0.5), rt=1.0)
        self.at(9.6)   # "On LV-Eval, a very hard set"
        self.run(FadeIn(h3), LaggedStart(*[show_bar(r) for r in r3], lag_ratio=0.5), rt=1.0)
        self.at(15.2)  # "That's no real difference"
        self.run(ReplacementTransform(h3, h3b), rt=0.5)
        self.at(17.34)


# ── B06 — by number of steps (12.46 s) ──────────────────────────────────────
class B06_Steps(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Harder questions.")), rt=0.4)
        sub = left(serif("the gap grows\nwith more steps", 36, INK_SOFT), 2.15)
        hd = left(serif("four-step: 166", 42), 1.1)
        rows = [vbar("agent", 96, 0.4, vmax=166, color=INK, val="96"), vbar("IRCoT", 75, -0.6, vmax=166, val="75"),
                vbar("retrieval", 59, -1.6, vmax=166, color=LIGHT, val="59")]
        self.at(1.0)   # "The gap is much bigger on harder questions"
        self.run(FadeIn(sub), rt=0.5)
        self.at(4.5)   # "On four-step questions"
        self.run(FadeIn(hd), rt=0.4)
        self.at(6.8)   # "the agent got 96 of 166"
        self.run(show_bar(rows[0]), rt=0.4)
        self.at(9.4)   # "IRCoT got 75, and retrieval 59"
        self.run(LaggedStart(*[show_bar(r) for r in rows[1:]], lag_ratio=0.6), rt=1.2)
        self.at(12.46)


# ── B07 — citations (20.16 s) ───────────────────────────────────────────────
class B07_Cites(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Backed by citations.")), rt=0.4)
        sub = left(serif("correct and\nsupported, of 1,000", 36, INK_SOFT), 2.15)
        kw = dict(vmax=1000, full=4.4)
        rows = [vbar("agent", 547, 1.1, color=INK, val="547", **kw), vbar("IRCoT", 326, 0.1, val="326", **kw),
                vbar("retrieval", 137, -0.9, val="137", **kw)]
        cav = left(lcard("out of steps:\nunchecked, 322", 36), -2.35)
        self.run(FadeIn(sub), rt=0.4)
        self.at(4.0)   # "it gave 547 answers"
        self.run(show_bar(rows[0]), rt=0.6)
        self.at(8.9)   # "against 326 for IRCoT"
        self.run(show_bar(rows[1]), rt=0.5)
        self.at(10.4)  # "and 137 for retrieval"
        self.run(show_bar(rows[2]), rt=0.5)
        self.at(12.4)  # "One caveat"
        self.run(FadeIn(cav), rt=0.5)
        self.at(20.16)


# ── B08 — overfitting check (11.22 s) ───────────────────────────────────────
class B08_Overfit(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Did tuning overfit?")), rt=0.4)
        pts = ((2.0, 73.5, "fresh tuning"), (0.6, 75.0, "held-out half"), (-0.8, 74.5, "test"))
        line = Line([-1.55, 2.3, 0], [-1.55, -1.3, 0], color=INK_SOFT, stroke_width=2).set_opacity(0.5)
        dots = VGroup()
        for y, v, name in pts:
            d = Dot([-1.55 + (v - 74.0) * 0.35, y, 0], radius=0.12, color=INK)
            val = mono(f"{v}%", 30).move_to([0, y + 0.02, 0]).align_to([-0.95, 0, 0], LEFT)
            lab = serif(name, 36, INK_SOFT).move_to([0, y - 0.45, 0]).align_to([-0.95, 0, 0], LEFT)
            dots.add(VGroup(d, val, lab))
        verdict = left(serif("no sign of\noverfitting", 44), -2.25)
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
        specs = (("agent", "$0.0092", ""), ("IRCoT", "$0.0031", "agent ≈ 3×"), ("retrieval", "$0.0011", "agent ≈ 8×"))
        rows = VGroup()
        for i, (n, v, r) in enumerate(specs):
            y = 2.0 - 1.55 * i
            big = left(serif(v, 60, INK if i == 0 else INK_SOFT), y)
            cost = float(v[1:])
            b = Rectangle(width=3.6 * cost / 0.0092, height=0.2).set_fill(INK if i == 0 else INK_SOFT, opacity=1).set_stroke(width=0)
            b.move_to([L + b.width / 2, y - 0.5, 0])
            lab = left(serif(n + ("" if not r else ": " + r), 36, INK_SOFT), y - 0.88)
            rows.add(VGroup(big, b, lab))
        foot = left(serif("per question", 36, INK_SOFT), -2.55)
        self.at(0.9)   # "About nine-tenths of a cent per question"
        self.run(FadeIn(rows[0][0]), GrowFromEdge(rows[0][1], LEFT), FadeIn(rows[0][2]), FadeIn(foot), rt=0.5)
        self.at(4.5)   # "three times IRCoT"
        self.run(FadeIn(rows[1][0]), GrowFromEdge(rows[1][1], LEFT), FadeIn(rows[1][2]), rt=0.4)
        self.at(5.6)   # "and eight times plain retrieval"
        self.run(FadeIn(rows[2][0]), GrowFromEdge(rows[2][1], LEFT), FadeIn(rows[2][2]), rt=0.4)
        self.at(7.59)


# ── B10 — the finance surprise (21.78 s) ────────────────────────────────────
class B10_Finance(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Finance: DocFinQA.")), rt=0.4)
        rows = [ibar("version 1", 58.9, 2.2, full=1.3, color=INK), ibar("retrieval", 58.5, 1.65, full=1.3)]
        tie = left(serif("a tie", 40, INK_SOFT), 1.0)
        n1 = left(serif("tuned only on\nMuSiQue; finance\nrule not applied", 36), -0.15)
        steps = ("searched the\nquestion’s words", "missed the\ntable’s items", "ran out of steps")
        flow = VGroup(*[left(lcard(s, 36), y) for s, y in zip(steps, (-1.25, -1.25, -1.25))])
        self.at(1.6)   # "On DocFinQA, version 1"
        self.run(show_bar(rows[0]), rt=0.5)
        self.at(4.2)   # "tied plain retrieval"
        self.run(show_bar(rows[1]), FadeIn(tie), rt=0.5)
        self.at(7.0)   # "It was tuned only on MuSiQue"
        self.run(FadeIn(n1), rt=0.5)
        a1 = left(lcard("audit: searched\nthe question’s\nwords", 36), -2.0)
        a2 = left(lcard("audit: missed\nthe table’s\nitems", 36), -2.0)
        a3 = left(lcard("audit: ran out\nof steps", 36), -2.0)
        self.at(14.8)  # "it searched for the question's wording"
        self.run(FadeIn(a1), rt=0.4)
        self.at(17.8)  # "instead of the table's items"
        self.run(ReplacementTransform(a1, a2), rt=0.4)
        self.at(20.4)  # "and ran out of steps"
        self.run(ReplacementTransform(a2, a3), rt=0.4)
        self.at(21.78)


# ── B11 — version 2 (21.85 s) ───────────────────────────────────────────────
class B11_V2(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Version 2.")), rt=0.4)
        a1 = left(lcard("number-question\nguide", 36), 2.15)
        a2 = left(lcard("halfway reminder", 36), 1.05)
        tn = left(serif("tuned on 50,\nconfirmed on 200", 36, INK_SOFT), 0.15)
        rows = [ibar("version 2", 62.1, -0.75, full=1.3, color=INK), ibar("version 1", 58.9, -1.25, full=1.3),
                ibar("retrieval", 58.5, -1.75, full=1.3, color=LIGHT)]
        cav = left(serif("not on MuSiQue;\nv1 is default", 36, INK_SOFT), -2.4)
        gain = left(serif("+3.7 over retrieval", 36), 0.15)
        self.at(1.0)   # "Version 2 adds a short guide for number questions"
        self.run(FadeIn(a1), rt=0.4)
        self.at(3.8)   # "and a reminder at half the step limit"
        self.run(FadeIn(a2), rt=0.4)
        self.at(7.1)   # "It was tuned on 50 validation questions"
        self.run(FadeIn(tn), rt=0.4)
        self.at(12.4)  # "Then it was tested once"
        self.run(LaggedStart(*[show_bar(r) for r in rows], lag_ratio=0.4), rt=1.2)
        self.at(14.7)  # "3.7 points over retrieval"
        self.run(ReplacementTransform(tn, gain), rt=0.4)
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
        items = ("embedding\nbaseline", "RLM-style\ncomparison", "a second seed", "a second model")
        rows = VGroup()
        for i, t in enumerate(items):
            y = 2.0 - 1.25 * i
            bx = Square(0.32).set_stroke(INK_SOFT, width=3).set_fill(PAGE, opacity=1)
            tx = serif(t, 38)
            r = VGroup(bx, tx).arrange(RIGHT, buff=0.3, aligned_edge=UP)
            rows.add(left(r, y))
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
        t1 = serif("Did My\nAgent Work?", 54)
        t2 = serif("results, caveats,\nwhat’s next", 40, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.35, 0])
        rule = Line(LEFT * 1.7, RIGHT * 1.7, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.25)
        mark = wordmark(0.3).move_to([0, -1.85, 0])
        handle = fit(serif("@HumanitariansAI", 42), 3.6).next_to(mark, DOWN, buff=0.35)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
