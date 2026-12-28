"""
Manim scenes for bm25-search/vertical: NATIVE 9:16 (frame 4.5 x 8 units).
Portrait rules: serif >= 36, mono >= 26, wrap (never shrink below the type floor).
BM25 per Robertson & Zaragoza (2009); numbers from agentic-repl-v2 RESEARCH_PLAN sec. 4.2.
Formula: structured layout (real fraction bars); length term defined on its own line.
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


OUTRO_S = 3.43


def ital(s, size=40, color=INK):
    return Text(s, font=SERIF, font_size=size, color=color, slant="ITALIC")


def frac(num, den, gap=0.08, color=INK):
    """Structured fraction (MATH-TYPESETTING.md): grouped numerator, a real bar, grouped denominator."""
    w = max(num.width, den.width) + 0.16
    rule = Line(LEFT * w / 2, RIGHT * w / 2, color=color, stroke_width=3)
    return VGroup(num.next_to(rule, UP, buff=gap), rule, den.next_to(rule, DOWN, buff=gap))


def chip(t, size=30):
    tx = mono(t, size)
    c = card(tx.width + 0.4, tx.height + 0.3)
    return VGroup(c, tx.move_to(c))


# ── B02 — the inverted index (10.05 s) ──────────────────────────────────────

class B02_Index(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("First, an index.")), rt=0.4)
        texts = ("Daniel took\nthe football.", "Mary went to\nthe kitchen.", "The football is\nin the kitchen.")
        cards = VGroup()
        for i, t in enumerate(texts):
            c = card(3.7, 0.98)
            g = VGroup(mono(f"p{i + 1}", 26, INK_SOFT), serif(t, 36)).arrange(RIGHT, buff=0.25)
            cards.add(VGroup(c, g.move_to(c).align_to(c, LEFT).shift(RIGHT * 0.2)).move_to([0, 2.15 - 1.1 * i, 0]))
        # drawn arrows: a mono "→" glyph renders as a lone sub-floor blob in gate T at 9:16
        rows = VGroup()
        for i, (w, ids) in enumerate((("football", "p1,p3"), ("kitchen", "p2,p3"), ("daniel", "p1"), ("mary", "p2"))):
            y = -1.0 - 0.5 * i
            rows.add(VGroup(left(mono(w, 26), y), arr([L + 1.72, y, 0], [L + 2.32, y, 0]),
                            mono(ids, 26).move_to([0, y, 0]).align_to([L + 2.42, 0, 0], LEFT)))
        self.run(FadeIn(cards), rt=0.5)
        self.at(1.0)   # "For every word, it lists the passages that contain it"
        self.run(LaggedStart(*[FadeIn(r, shift=LEFT * 0.1) for r in rows], lag_ratio=0.3), rt=1.6)
        self.at(7.2)   # "A search only touches the passages on those lists"
        self.run(Indicate(rows[0], color=INK, scale_factor=1.08), Indicate(cards[0], color=INK, scale_factor=1.03),
                 Indicate(cards[2], color=INK, scale_factor=1.03), rt=0.8)
        self.at(10.05)


# ── B03 — rare words count more (11.37 s) ───────────────────────────────────

class B03_Rare(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Rare words matter.")), rt=0.4)
        q = chip("the football", 30)
        q.move_to([0, 2.35, 0]).align_to([L, 0, 0], LEFT)

        def row(word, note, w, y, color):
            lab = left(serif(word, 44), y)
            nt = left(serif(note, 36, INK_SOFT), y - 0.62)
            b = Rectangle(width=w, height=0.38).set_fill(color, opacity=1).set_stroke(width=0)
            b.move_to([L + w / 2, y - 1.25, 0])
            return VGroup(lab, nt, b)
        r1 = row("“the”", "in almost every passage" if False else "in almost all", 0.3, 1.45, INK_SOFT)
        r2 = row("“football”", "in only a few", 3.5, -0.85, INK)
        self.run(FadeIn(q), rt=0.4)
        self.at(0.9)   # "Rare words count more than common ones"
        self.run(FadeIn(r1[0]), FadeIn(r1[1]), GrowFromEdge(r1[2], LEFT), rt=0.6)
        self.at(5.0)   # leading "Football appears in only a few places"
        self.run(FadeIn(r2[0]), FadeIn(r2[1]), GrowFromEdge(r2[2], LEFT), rt=0.8)
        self.at(11.37)


# ── B04 — repeats and length (8.23 s) ───────────────────────────────────────

class B04_Length(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Repeats, length.")), rt=0.3)
        o = np.array([-1.7, -0.05, 0])
        xax = Line(o, o + RIGHT * 3.4, color=INK_SOFT, stroke_width=3)
        yax = Line(o, o + UP * 2.05, color=INK_SOFT, stroke_width=3)
        yl = serif("score", 36, INK_SOFT).next_to(yax, UP, buff=0.1).align_to(yax, LEFT)
        xl = left(serif("repeats", 36, INK_SOFT), -0.5)
        curve = VMobject(color=INK, stroke_width=6).set_points_smoothly(
            [o + [0.1, 0.1, 0], o + [0.7, 1.05, 0], o + [1.5, 1.55, 0], o + [2.5, 1.8, 0], o + [3.3, 1.87, 0]])
        sc = VGroup(card(2.0, 0.75), serif("short", 36)).move_to([0, -1.25, 0]).align_to([L, 0, 0], LEFT)
        sc[1].move_to(sc[0])
        lc = VGroup(card(3.7, 0.75), serif("long, discounted", 36)).move_to([0, -2.2, 0])
        lc[1].move_to(lc[0])
        self.run(Create(xax), Create(yax), FadeIn(yl), FadeIn(xl), rt=0.4)
        self.run(Create(curve), rt=1.4)
        self.at(3.3)   # "And long passages are discounted"
        self.run(FadeIn(sc), FadeIn(lc), rt=0.5)
        self.at(8.23)


# ── B05 — the BM25 formula (12.37 s) ────────────────────────────────────────

class B05_Formula(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("BM25.")), rt=0.3)
        l1 = VGroup(ital("score", 42), serif("=", 42)).arrange(RIGHT, buff=0.2)
        left(l1, 2.3)
        sig = VGroup(serif("Σ", 64), ital("q", 30)).arrange(DOWN, buff=0.04)
        l2 = VGroup(sig, ital("IDF(q)", 36), serif("·", 36)).arrange(RIGHT, buff=0.15)
        left(l2, 1.25)
        r1 = serif("rarity", 36, INK_SOFT).next_to(l2, RIGHT, buff=0.3)
        num = VGroup(ital("f", 38), serif("·", 36), serif("(", 38), ital("k₁", 38), serif("+ 1)", 38)).arrange(RIGHT, buff=0.08)
        den = VGroup(ital("f", 38), serif("+", 36), ital("k₁", 38), serif("·(1 −", 38), ital("b", 38),
                     serif("+", 36), ital("b", 38), serif("·", 36), ital("ℓ", 38), serif(")", 38)).arrange(RIGHT, buff=0.08)
        main = frac(num, den, gap=0.1)
        main.move_to([0, -0.1, 0]).align_to([L, 0, 0], LEFT)
        r2 = serif("repeats", 36, INK_SOFT).next_to(main, UP, buff=0.05).align_to([1.85, 0, 0], RIGHT)
        ldef = VGroup(ital("ℓ", 40), serif("=", 40), frac(ital("|D|", 34), ital("avgdl", 34))).arrange(RIGHT, buff=0.2)
        left(ldef, -1.55)
        r3 = serif("length", 36, INK_SOFT).next_to(ldef, RIGHT, buff=0.35)
        sets = left(mono("k₁ = 1.5, b = 0.75", 26), -2.6)
        self.at(1.2)   # "Put together, that's BM25"
        self.run(FadeIn(l1), FadeIn(l2), FadeIn(main), FadeIn(ldef), rt=0.8)
        self.at(3.6)   # "Rarity, repeats and length combine"
        self.run(FadeIn(r1), rt=0.4)
        self.run(FadeIn(r2), rt=0.4)
        self.run(FadeIn(r3), rt=0.4)
        self.at(8.2)   # "with two settings"
        self.run(FadeIn(sets), rt=0.5)
        self.at(12.37)


# ── B06 — words need care (11.65 s) ─────────────────────────────────────────

class B06_Words(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Words need care.")), rt=0.4)
        # drawn arrows: a mono "→" glyph renders as a lone sub-floor blob in gate T at 9:16
        rows = (("directed", "direct", "endings trimmed"), ("5,830.5", "5830.5", "kept whole"),
                ("Vitamin D", None, "its D is kept"), ("Blair's", "blair", "possessive dropped"))
        groups = VGroup()
        for i, (a, b, why) in enumerate(rows):
            y = 2.3 - 1.25 * i
            m = left(mono(a, 26), y)
            out = VGroup()
            if b:
                x0 = L + m.width + 0.12
                out.add(arr([x0, y, 0], [x0 + 0.6, y, 0]),
                        mono(b, 26).move_to([0, y, 0]).align_to([x0 + 0.72, 0, 0], LEFT))
            groups.add(VGroup(m, left(serif(why, 36, INK_SOFT), y - 0.55), out))
        self.run(FadeIn(groups[0][0]), FadeIn(groups[1][0]), FadeIn(groups[2][0]), FadeIn(groups[3][0]), rt=0.4)
        for g, t in zip(groups, (1.7, 5.3, 7.0, 9.6)):
            self.at(t)
            anims = [FadeIn(g[1])] + ([GrowArrow(g[2][0]), FadeIn(g[2][1])] if len(g[2]) else [])
            self.run(*anims, rt=0.4)
        self.at(11.65)


# ── B07 — blind spots (9.22 s) ──────────────────────────────────────────────

class B07_Fails(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Blind spots.")), rt=0.3)
        a, b = chip("spouse", 30), chip("wife", 30)
        VGroup(a, b).arrange(RIGHT, buff=0.75).move_to([0, 1.9, 0]).align_to([L, 0, 0], LEFT)
        x1 = cross(s=0.3).next_to(a, RIGHT, buff=0.22)
        n1 = left(serif("same meaning,\nno shared word", 36, INK_SOFT), 0.85)
        c, d = chip("The Who", 30), chip("who", 30)
        VGroup(c, d).arrange(RIGHT, buff=0.55).move_to([0, -0.55, 0]).align_to([L, 0, 0], LEFT)
        a2 = arr(c.get_right(), d.get_left())
        n2 = left(serif("a common word\ndropped", 36, INK_SOFT), -1.6)
        self.run(FadeIn(a), FadeIn(b), FadeIn(c), FadeIn(d), rt=0.4)
        self.at(3.0)   # "spouse and wife mean the same thing"
        self.run(Create(x1), FadeIn(n1), rt=0.5)
        self.at(4.2)   # "and dropping common words can break names" (keeps the midpoint frame filled)
        self.run(GrowArrow(a2), FadeIn(n2), rt=0.6)
        self.at(9.22)


# ── B08 — one search vs one per step (14.23 s) ──────────────────────────────

class B08_Measured(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Once, or per step?")), rt=0.4)
        sub = left(serif("found in the top 5,\n700 questions", 36, INK_SOFT), 2.15)
        rows = (("one search", 42), ("one per step", 82))
        full = 2.7
        groups = VGroup()
        for i, (name, v) in enumerate(rows):
            y = 0.75 - 1.35 * i
            lab = left(serif(name, 40), y)
            b = Rectangle(width=full * v / 100, height=0.45).set_fill(INK if v == 82 else INK_SOFT, opacity=1).set_stroke(width=0)
            b.move_to([L + b.width / 2, y - 0.6, 0])
            val = mono(f"{v}%", 30).next_to(b, RIGHT, buff=0.18)
            groups.add(VGroup(lab, b, val))
        foot = left(serif("per-step row is\nan upper bound", 36, INK_SOFT), -2.35)
        self.run(FadeIn(sub), FadeIn(groups[0][0]), FadeIn(groups[1][0]), rt=0.4)
        self.at(3.6)   # "searching once with the whole question"
        self.run(GrowFromEdge(groups[0][1], LEFT), FadeIn(groups[0][2]), rt=0.7)
        self.at(11.0)  # "One search per step found eighty-two percent"
        self.run(GrowFromEdge(groups[1][1], LEFT), FadeIn(groups[1][2]), FadeIn(foot), rt=0.7)
        self.at(14.23)


# ── B09 — speed (6.19 s) — verdict/artifact page ───────────────────────────

class B09_Speed(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("And it's fast.")), rt=0.3)
        s1 = VGroup(serif("0.7 ms", 96), serif("per search", 38, INK_SOFT)).arrange(DOWN, buff=0.12).move_to([0, 1.5, 0])
        div = Line(LEFT * 1.5, RIGHT * 1.5, color=INK_SOFT, stroke_width=3).move_to([0, 0.1, 0])
        s2 = VGroup(serif("4 s", 96), serif("index build", 38, INK_SOFT)).arrange(DOWN, buff=0.12).move_to([0, -1.25, 0])
        cap = serif("~16,600 passages", 38, INK_SOFT).move_to([0, -2.55, 0])
        self.run(FadeIn(s1), rt=0.5)
        self.run(Create(div), FadeIn(s2), rt=0.5)
        self.at(4.6)   # "one search took under a millisecond"
        self.run(FadeIn(cap), Indicate(s1[0], color=INK, scale_factor=1.06), rt=0.8)
        self.at(6.19)


# ── B11 — outro ─────────────────────────────────────────────────────────────

class B11_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        # sized to fit, not scaled down: fit() would push the subtitle under the type floor
        t1 = serif("How Keyword\nSearch Works", 46)
        t2 = serif("index, score,\nwords", 44, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.4, 0])
        rule = Line(LEFT * 1.7, RIGHT * 1.7, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.25)
        mark = wordmark(0.3).move_to([0, -1.85, 0])
        handle = fit(serif("@HumanitariansAI", 42), 3.6).next_to(mark, DOWN, buff=0.35)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
