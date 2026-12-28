"""
Manim scenes for bm25-search (16:9). Body beats B02-B09 + @HumanitariansAI outro B11.

BM25 per Robertson & Zaragoza (2009); settings, text processing and the retrieval check
(42% vs 82% top-5, 700 questions, no model) from agentic-repl-v2 RESEARCH_PLAN sec. 4.2.
The formula is a structured layout (real fraction bars, italic variables); no LaTeX here.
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


# ── B02 — the inverted index (10.05 s) ──────────────────────────────────────

class B02_Index(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("First, an index.")), rt=0.4)
        texts = (("p1", "Daniel took the football."), ("p2", "Mary went to the kitchen."),
                 ("p3", "The football is in the kitchen."))
        cards = VGroup()
        for i, (pid, t) in enumerate(texts):
            c = card(6.1, 0.85)
            g = VGroup(mono(pid, 28, INK_SOFT), serif(t, 32)).arrange(RIGHT, buff=0.3).move_to(c).align_to(c, LEFT).shift(RIGHT * 0.3)
            cards.add(VGroup(c, g).move_to([-2.95, 1.3 - 1.1 * i, 0]))
        ih = serif("the index", 36, INK_SOFT).move_to([3.7, 1.75, 0])
        rows = VGroup(*[mono(t, 30) for t in ("football -> p1, p3", "kitchen  -> p2, p3", "daniel   -> p1", "mary     -> p2")])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(ih, DOWN, buff=0.35)
        q = mono('search("football")', 30).move_to([0, -2.35, 0]).align_to([-6.0, 0, 0], LEFT)
        dots = VGroup(*[Dot(radius=0.11, color=SPARK).next_to(cards[i], RIGHT, buff=0.15) for i in (0, 2)])
        self.run(FadeIn(cards), rt=0.5)
        self.at(1.0)   # "For every word, it lists the passages that contain it"
        self.run(FadeIn(ih), LaggedStart(*[FadeIn(r, shift=LEFT * 0.1) for r in rows], lag_ratio=0.3), rt=1.6)
        self.at(7.2)   # "A search only touches the passages on those lists"
        self.run(FadeIn(q), Indicate(rows[0], color=INK, scale_factor=1.08), FadeIn(dots, scale=0.5), rt=0.8)
        self.at(10.05)


# ── B03 — rare words count more (11.37 s) ───────────────────────────────────

class B03_Rare(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Rare words count more.")), rt=0.4)
        q = mono('search("the football")', 34).move_to([0, 1.85, 0]).align_to([-6.0, 0, 0], LEFT)

        def row(word, note, w, y, color):
            lab = VGroup(serif(word, 46), serif(note, 32, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            lab.move_to([0, y, 0]).align_to([-6.0, 0, 0], LEFT)
            b = Rectangle(width=w, height=0.5).set_fill(color, opacity=1).set_stroke(width=0)
            b.move_to([-0.6 + w / 2, y, 0])
            return VGroup(lab, b)
        r1 = row("“the”", "in almost every passage", 0.35, 0.45, INK_SOFT)
        r2 = row("“football”", "in only a few passages", 5.6, -1.1, INK)
        wl = serif("weight", 32, INK_SOFT).move_to([2.2, 1.0, 0])
        self.run(FadeIn(q), rt=0.4)
        self.at(0.9)   # "Rare words count more than common ones"
        self.run(FadeIn(wl), FadeIn(r1[0]), GrowFromEdge(r1[1], LEFT), rt=0.6)
        self.at(6.4)   # "Football appears in only a few places"
        self.run(FadeIn(r2[0]), GrowFromEdge(r2[1], LEFT), rt=0.8)
        self.at(11.37)


# ── B04 — repeats and length (8.23 s) ───────────────────────────────────────

class B04_Length(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Repeats and length.")), rt=0.3)
        o = np.array([-5.6, -1.7, 0])
        xax = Line(o, o + RIGHT * 4.9, color=INK_SOFT, stroke_width=3)
        yax = Line(o, o + UP * 3.4, color=INK_SOFT, stroke_width=3)
        xl = serif("times the word appears", 32, INK_SOFT).next_to(xax, DOWN, buff=0.18).align_to(xax, LEFT)
        yl = serif("score", 32, INK_SOFT).next_to(yax, UP, buff=0.12).align_to(yax, LEFT)
        curve = VMobject(color=INK, stroke_width=6).set_points_smoothly(
            [o + [0.1, 0.1, 0], o + [0.9, 1.7, 0], o + [2.0, 2.5, 0], o + [3.5, 2.85, 0], o + [4.7, 2.95, 0]])
        short = VGroup(card(3.0, 0.9), serif("short passage", 34)).move_to([2.9, 1.0, 0])
        short[1].move_to(short[0])
        long_ = VGroup(card(4.8, 0.9), serif("long passage", 34)).move_to([3.5, -0.4, 0]).align_to(short, LEFT)
        long_[1].move_to(long_[0])
        disc = serif("discounted for length", 34, INK_SOFT).next_to(long_, DOWN, buff=0.3).align_to(long_, LEFT)
        self.run(Create(xax), Create(yax), FadeIn(xl), FadeIn(yl), rt=0.4)
        self.run(Create(curve), rt=1.4)
        self.at(3.3)   # "And long passages are discounted"
        self.run(FadeIn(short), FadeIn(long_), rt=0.5)
        self.run(FadeIn(disc), rt=0.4)
        self.at(8.23)


# ── B05 — the BM25 formula (12.37 s) ────────────────────────────────────────

class B05_Formula(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("BM25.")), rt=0.3)
        lhs = VGroup(ital("score", 44), serif("=", 44)).arrange(RIGHT, buff=0.25)
        sig = VGroup(serif("Σ", 84), ital("q in query", 26)).arrange(DOWN, buff=0.05)
        idf = ital("IDF(q)", 44)
        dot = serif("·", 44)
        num = VGroup(ital("f", 44), serif("·", 40), serif("(", 44), ital("k₁", 44), serif("+ 1)", 44)).arrange(RIGHT, buff=0.12)
        ell = frac(ital("|D|", 36), ital("avgdl", 36), gap=0.06)
        den = VGroup(ital("f", 44), serif("+", 40), ital("k₁", 44), serif("·", 40), serif("(1 −", 44), ital("b", 44),
                     serif("+", 40), ital("b", 44), serif("·", 40), ell, serif(")", 44)).arrange(RIGHT, buff=0.12)
        main = frac(num, den, gap=0.14)
        formula = VGroup(lhs, sig, idf, dot, main).arrange(RIGHT, buff=0.3).move_to([0, 0.75, 0])
        fit(formula, 11.6)
        b1 = Brace(idf, DOWN, color=INK_SOFT)
        l1 = serif("rarity", 34, INK_SOFT).next_to(b1, DOWN, buff=0.1)
        b2 = Brace(num, UP, color=INK_SOFT)
        l2 = serif("repeats", 34, INK_SOFT).next_to(b2, UP, buff=0.1)
        b3 = Brace(ell, DOWN, color=INK_SOFT)
        l3 = serif("length", 34, INK_SOFT).next_to(b3, DOWN, buff=0.1)
        sets = mono("k₁ = 1.5   b = 0.75", 32).move_to([0, -2.4, 0]).align_to([-6.0, 0, 0], LEFT)
        note = serif("f: times q appears in passage D", 30, INK_SOFT).next_to(sets, RIGHT, buff=0.8)
        self.at(1.2)   # "Put together, that's BM25"
        self.run(FadeIn(formula), rt=0.8)
        self.at(3.6)   # "Rarity, repeats and length combine"
        self.run(GrowFromCenter(b1), FadeIn(l1), rt=0.5)
        self.run(GrowFromCenter(b2), FadeIn(l2), rt=0.5)
        self.run(GrowFromCenter(b3), FadeIn(l3), rt=0.5)
        self.at(8.2)   # "with two settings"
        self.run(FadeIn(sets), FadeIn(note), rt=0.5)
        self.at(12.37)


# ── B06 — words need care (11.65 s) ─────────────────────────────────────────

class B06_Words(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Words need care.")), rt=0.4)
        pairs = (("directed", "direct", "endings trimmed"), ("5,830.5", "5830.5", "numbers kept whole"),
                 ("Vitamin D", "vitamin d", "single letters kept"), ("Blair's", "blair", "possessives dropped"))
        rows = VGroup()
        for i, (a, b, why) in enumerate(pairs):
            y = 1.55 - 1.05 * i
            ca = chip(a).move_to([0, y, 0]).align_to([-6.0, 0, 0], LEFT)
            cb = chip(b).move_to([0, y, 0]).align_to([-1.3, 0, 0], LEFT)
            ar = arr(ca.get_right(), cb.get_left())
            w = serif(why, 34, INK_SOFT).move_to([0, y, 0]).align_to([2.2, 0, 0], LEFT)
            rows.add(VGroup(ca, ar, cb, w))
        for r, t in zip(rows, (1.7, 5.3, 7.0, 9.6)):
            self.at(t)
            self.run(FadeIn(r[0]), GrowArrow(r[1]), FadeIn(r[2]), FadeIn(r[3]), rt=0.5)
        self.at(11.65)


# ── B07 — blind spots (9.22 s) ──────────────────────────────────────────────

class B07_Fails(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Blind spots.")), rt=0.3)
        a, b = chip("spouse", 40), chip("wife", 40)
        VGroup(a, b).arrange(RIGHT, buff=2.2).move_to([0, 1.25, 0]).align_to([-6.0, 0, 0], LEFT)
        x1 = cross(s=0.45).next_to(a, RIGHT, buff=0.85)
        n1 = serif("same meaning, no shared word", 36, INK_SOFT).next_to(VGroup(a, b), DOWN, buff=0.3).align_to(a, LEFT)
        c, d = chip("The Who", 40), chip("who", 40)
        VGroup(c, d).arrange(RIGHT, buff=2.2).move_to([0, -1.05, 0]).align_to([-6.0, 0, 0], LEFT)
        a2 = arr(c.get_right(), d.get_left())
        n2 = serif("a common word dropped from a name", 36, INK_SOFT).next_to(VGroup(c, d), DOWN, buff=0.3).align_to(c, LEFT)
        self.run(FadeIn(a), FadeIn(b), rt=0.4)
        self.at(3.0)   # "spouse and wife mean the same thing"
        self.run(Create(x1), FadeIn(n1), rt=0.5)
        self.at(6.0)   # leading "names like The Who"
        self.run(FadeIn(c), GrowArrow(a2), FadeIn(d), FadeIn(n2), rt=0.6)
        self.at(9.22)


# ── B08 — one search vs one per step (14.23 s) ──────────────────────────────

class B08_Measured(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Once, or one search per step?")), rt=0.4)
        sub = serif("needed passages in the top 5 · 700 questions · no model", 32, INK_SOFT)
        sub.move_to([0, 2.2, 0]).align_to([-6.0, 0, 0], LEFT)
        rows = (("whole question, once", 42), ("one search per step", 82))
        full, x0 = 6.0, -1.2
        groups = VGroup()
        for i, (name, v) in enumerate(rows):
            y = 0.9 - 1.3 * i
            lab = serif(name, 40).move_to([0, y, 0]).align_to([-6.0, 0, 0], LEFT)
            b = Rectangle(width=full * v / 100, height=0.6).set_fill(INK if v == 82 else INK_SOFT, opacity=1).set_stroke(width=0)
            b.move_to([x0 + b.width / 2, y, 0])
            val = mono(f"{v}%", 36).next_to(b, RIGHT, buff=0.25)
            groups.add(VGroup(lab, b, val))
        foot = serif("per-step row: a perfect breakdown of each question (an upper bound)", 30, INK_SOFT)
        foot.move_to([0, -2.55, 0]).align_to([-6.0, 0, 0], LEFT)
        self.run(FadeIn(sub), rt=0.4)
        self.at(3.6)   # "searching once with the whole question"
        self.run(FadeIn(groups[0][0]), GrowFromEdge(groups[0][1], LEFT), FadeIn(groups[0][2]), rt=0.7)
        self.at(11.0)  # "One search per step found eighty-two percent"
        self.run(FadeIn(groups[1][0]), GrowFromEdge(groups[1][1], LEFT), FadeIn(groups[1][2]), FadeIn(foot), rt=0.7)
        self.at(14.23)


# ── B09 — speed (6.19 s) — verdict/artifact page ───────────────────────────

class B09_Speed(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("And it's fast.")), rt=0.3)

        def stat(big, small, x):
            g = VGroup(serif(big, 110), serif(small, 38, INK_SOFT)).arrange(DOWN, buff=0.2)
            return g.move_to([x, 0.5, 0])
        s1 = stat("0.7 ms", "per search", -2.9)
        s2 = stat("4 s", "to build the index", 3.1)
        cap = serif("on a collection of about 16,600 passages", 36, INK_SOFT).move_to([0, -1.9, 0])
        div = Line(UP * 1.3, DOWN * 1.3, color=INK_SOFT, stroke_width=3).move_to([0.15, 0.5, 0])
        self.run(FadeIn(s1), rt=0.5)
        self.run(Create(div), FadeIn(s2), rt=0.5)
        self.at(4.6)   # "one search took under a millisecond"
        self.run(FadeIn(cap), Indicate(s1[0], color=INK, scale_factor=1.06), rt=0.8)
        self.at(6.19)


# ── B11 — outro (≈3.6 s) ────────────────────────────────────────────────────

class B11_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        t1 = serif("How Keyword Search Works", 84)
        t2 = serif("index, score, words", 56, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.55, 0])
        fit(title, 11.5)
        rule = Line(LEFT * 4.6, RIGHT * 4.6, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.3)
        mark = wordmark(0.7).move_to([0, -1.6, 0])
        handle = serif("@HumanitariansAI", 56).next_to(mark, DOWN, buff=0.4)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
