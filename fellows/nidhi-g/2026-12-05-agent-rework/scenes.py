"""
Manim scenes for agent-rework (16:9). Body beats B02-B10 + @HumanitariansAI outro B12.

Evidence: version 1 scorecards and committed prompt (agentic_search_pi/evals, agent/prompts.py);
LongBench v2 paper (arXiv 2412.15204); agentic-repl-v2 RESEARCH_PLAN.md. No version 2 results.

Claude palette: cream ground, warm ink, terracotta as the one accent (shapes only).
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




def scard(head, big, sub, x):
    c = card(5.6, 3.1).move_to([x, 0.45, 0])
    g = VGroup(serif(head, 42), serif(big, 104), serif(sub, 34, INK_SOFT)).arrange(DOWN, buff=0.15).move_to(c)
    return VGroup(c, g)


# ── B02 — version 1's scores (9.90 s) ───────────────────────────────────────

class B02_V1(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Version 1's scores.")), rt=0.4)
        lb = scard("LongBench v2", "55.3%", "503 questions", -3.05)
        bb = scard("BABILong", "93%", "200 questions", 3.05)
        ref = serif("human experts: 53.7% (15 minutes)", 34, INK_SOFT).next_to(lb, DOWN, buff=0.3).align_to(lb, LEFT)
        self.at(0.9)   # "Version one scored fifty-five percent on LongBench v2"
        self.run(FadeIn(lb), rt=0.6)
        self.at(3.4)   # "slightly above human experts"
        self.run(FadeIn(ref), rt=0.5)
        self.at(7.3)   # "and ninety-three percent on BABILong"
        self.run(FadeIn(bb), rt=0.6)
        self.at(9.90)


# ── B03 — problem 1: guessing (9.47 s) ──────────────────────────────────────

class B03_Guess(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Problem 1: guessing.")), rt=0.4)
        opts = VGroup()
        for i, t in enumerate("ABCD"):
            c = card(1.35, 1.35)
            opts.add(VGroup(c, serif(t, 64).move_to(c)).move_to([-5.15 + 1.6 * i, 0.85, 0]))
        dot = Dot(radius=0.14, color=SPARK).next_to(opts[2], DOWN, buff=0.25)
        chance = serif("chance = 25%", 60).move_to([3.2, 0.85, 0])
        x = cross(s=0.5)
        base = serif("no-document baseline: never run", 44)
        bg = VGroup(x, base).arrange(RIGHT, buff=0.35).move_to([0, -1.65, 0]).align_to([-6.0, 0, 0], LEFT)
        self.run(FadeIn(opts), rt=0.5)
        self.at(1.0)   # "four-option multiple choice"
        self.run(FadeIn(dot, scale=0.5), rt=0.3)
        self.at(2.6)   # "guessing alone gets a quarter right"
        self.run(FadeIn(chance), rt=0.5)
        self.at(5.4)   # "And I never measured"
        self.run(FadeIn(base), Create(x), rt=0.6)
        self.at(9.47)


# ── B04 — problem 2: the test was used up (10.58 s) ─────────────────────────

class B04_Used(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Problem 2: the test was used up.")), rt=0.4)
        cols, n, s, p = 26, 503, 0.16, 0.22
        tiles = VGroup(*[Square(s).set_stroke(INK_SOFT, width=1.5).set_fill(INK_SOFT, opacity=0) for _ in range(n)])
        for k, t in enumerate(tiles):
            t.move_to([-5.9 + s / 2 + p * (k % cols), 2.05 - p * (k // cols), 0])
        lab = serif("503 questions,\nall used while building", 42).move_to([3.2, 0.9, 0])
        x = cross(s=0.42)
        unfair = serif("a rerun is not a fair test", 40)
        ug = VGroup(x, unfair).arrange(RIGHT, buff=0.3).move_to([3.2, -1.05, 0])
        self.run(FadeIn(tiles), rt=0.5)
        self.at(1.7)   # "I'd already run the agent on every one"
        self.run(LaggedStart(*[t.animate.set_fill(INK_SOFT, opacity=1) for t in tiles], lag_ratio=0.004), FadeIn(lab), rt=2.6)
        self.at(6.3)   # "With nothing unseen left"
        self.run(FadeIn(unfair), Create(x), rt=0.6)
        self.at(10.58)


# ── B05 — problem 3: fragile scoring (12.57 s) ──────────────────────────────

class B05_Fragile(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Problem 3: fragile scoring.")), rt=0.4)
        ans = serif("“...it could be option B,\nor perhaps option D.”", 38)
        ac = card(5.0, ans.height + 0.6)
        ansg = VGroup(ac, ans.move_to(ac)).move_to([0, 1.25, 0]).align_to([-6.0, 0, 0], LEFT)
        rx = mono("regex -> B", 30)
        rc = card(rx.width + 0.6, rx.height + 0.45)
        rxg = VGroup(rc, rx.move_to(rc)).move_to([0, 1.25, 0]).align_to([5.95, 0, 0], RIGHT)
        a1 = arr([-0.85, 1.25, 0], [2.4, 1.25, 0])
        c1 = serif("112 answers named 2+ options", 44).move_to([0, -0.45, 0]).align_to([-6.0, 0, 0], LEFT)
        c2 = serif("41 of them scored as correct", 40, INK_SOFT).next_to(c1, DOWN, buff=0.2).align_to(c1, LEFT)
        c3 = serif("same 50 questions, rerun: 14 answers changed", 40).move_to([0, -2.35, 0]).align_to([-6.0, 0, 0], LEFT)
        self.run(FadeIn(ansg), rt=0.5)
        self.at(1.6)   # "A pattern pulled the answer letter out of free text"
        self.run(GrowArrow(a1), FadeIn(rxg), rt=0.6)
        self.at(4.2)   # "In 112 answers that named two or more options"
        self.run(FadeIn(c1), rt=0.5)
        self.at(6.6)   # "it still picked one"
        self.run(FadeIn(c2), rt=0.5)
        self.at(8.8)   # "rerunning the same 50 questions changed 14 answers"
        self.run(FadeIn(c3), rt=0.5)
        self.at(12.57)


# ── B06 — problem 4: a hint in the prompt (10.90 s) ─────────────────────────

class B06_Hint(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Problem 4: a hint in the prompt.")), rt=0.4)
        lines = VGroup(mono("system prompt:", 26, INK_SOFT), mono("...", 26, INK_SOFT),
                       mono("1,407: grabbed milk", 26), mono("18,101: dropped milk", 26),
                       mono("28,227: journeyed to bedroom", 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        pc = card(lines.width + 0.9, lines.height + 0.7)
        pg = VGroup(pc, lines.move_to(pc).shift(RIGHT * 0.15)).move_to([0, 0.35, 0]).align_to([-6.0, 0, 0], LEFT)
        mark = Line(lines[2].get_corner(UL) + LEFT * 0.22 + UP * 0.05, lines[4].get_corner(DL) + LEFT * 0.22 + DOWN * 0.05,
                    color=SPARK, stroke_width=7)
        lab = serif("a worked example in BABILong's own style", 34, INK_SOFT).next_to(pg, DOWN, buff=0.3).align_to(pg, LEFT)
        s1 = serif("93%", 68)
        ar = Arrow(LEFT * 0.45, RIGHT * 0.45, buff=0, color=INK, stroke_width=6, max_tip_length_to_length_ratio=0.3)
        s2 = serif("88%", 68)
        sc = VGroup(s1, ar, s2).arrange(RIGHT, buff=0.25).move_to([3.95, 0.6, 0])
        cap = serif("without the hint", 38, INK_SOFT).next_to(sc, DOWN, buff=0.3)
        self.run(FadeIn(pg), rt=0.5)
        self.at(1.9)   # "my prompt included a worked example"
        self.run(Create(mark), FadeIn(lab), rt=0.6)
        self.at(5.2)   # "So part of that ninety-three percent was the hint"
        self.run(FadeIn(s1), rt=0.4)
        self.at(9.3)   # "Without it, the score fell to eighty-eight"
        self.run(GrowArrow(ar), FadeIn(s2), FadeIn(cap), rt=0.6)
        self.at(10.90)


# ── B07 — reworking the agent (12.52 s) ─────────────────────────────────────

class B07_Rebuild(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Reworking the agent.")), rt=0.4)
        mc = card(2.2, 1.2).move_to([-4.85, 0.55, 0])
        mg = VGroup(mc, serif("model", 44).move_to(mc))
        sc = card(7.6, 3.2).move_to([1.85, 0.55, 0])
        sh = serif("sandboxed session", 40).move_to(sc.get_top() + DOWN * 0.5)
        chips = VGroup(*[node(t, 30) for t in ("search", "grep", "read", "llm", "note", "submit")]).arrange_in_grid(2, 3, buff=(0.55, 0.4))
        chips.next_to(sh, DOWN, buff=0.4)
        a = arr(mc.get_right(), sc.get_left())
        al = serif("Python", 34).next_to(a, UP, buff=0.12)
        stamp = VGroup(tick(), serif("every fact must quote a cited passage", 42)).arrange(RIGHT, buff=0.25)
        stamp.move_to([0, -2.35, 0]).align_to([-6.0, 0, 0], LEFT)
        self.run(FadeIn(mg), FadeIn(sc), rt=0.5)
        self.at(1.4)   # "Version two writes Python in a sandboxed session"
        self.run(GrowArrow(a), FadeIn(al), FadeIn(sh), rt=0.6)
        self.at(4.6)   # "with keyword search, exact matching, notes and model calls"
        self.run(LaggedStart(*[FadeIn(c, scale=0.9) for c in chips], lag_ratio=0.2), rt=1.8)
        self.at(8.9)   # "every fact in an answer must quote a cited passage"
        self.run(FadeIn(stamp), rt=0.5)
        self.at(12.52)


# ── B08 — better, more varied tests (13.97 s) ───────────────────────────────

class B08_Tests(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Better, more varied tests.")), rt=0.4)
        items = (("MuSiQue", "multi-step, blocks shortcuts"), ("HotpotQA", "two-step questions"),
                 ("LV-Eval", "up to ~7,300 pages, with decoys"), ("DocFinQA", "financial reports, as a guard"))
        cards = VGroup()
        for i, (h, sub) in enumerate(items):
            c = card(5.75, 1.55)
            g = VGroup(serif(h, 42), serif(sub, 32, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            cards.add(VGroup(c, g.move_to(c).align_to(c, LEFT).shift(RIGHT * 0.3)).move_to([-2.98 + 5.96 * (i % 2), 1.2 - 1.75 * (i // 2), 0]))
        tag = serif("short answers, so no letter guessing", 42).move_to([0, -2.35, 0])
        self.run(FadeIn(VGroup(*[c[0] for c in cards])), rt=0.4)
        for i, t in enumerate((3.4, 5.0, 6.4, 9.0)):
            self.at(t)
            self.run(FadeIn(cards[i][1]), rt=0.4)
        self.at(10.9)  # "All short answers, so no letter guessing"
        self.run(FadeIn(tag), rt=0.5)
        self.at(13.97)


# ── B09 — testing honestly (15.47 s) — verdict/artifact page ───────────────

class B09_Honest(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Testing honestly.")), rt=0.4)
        cols = (("tuning set", "no shared\nsub-questions"), ("sealed tests", "run once"),
                ("baselines", "no document\nkeyword search\nIRCoT"))
        cards = VGroup()
        for i, (h, sub) in enumerate(cols):
            c = card(3.75, 2.75)
            g = VGroup(serif(h, 42), serif(sub, 36, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
            cards.add(VGroup(c, g.move_to(c).align_to(c, LEFT).align_to(c, UP).shift(RIGHT * 0.3 + DOWN * 0.35)).move_to([-3.95 + 3.95 * i, 0.55, 0]))
        tag = serif("no question is ever seen twice", 44).move_to([0, -1.95, 0])
        self.run(FadeIn(VGroup(*[c[0] for c in cards])), rt=0.4)
        self.at(0.8)   # "Tuning used a separate set"
        self.run(FadeIn(cards[0][1]), rt=0.5)
        self.at(5.6)   # "The test sets are sealed and run once"
        self.run(FadeIn(cards[1][1]), rt=0.5)
        self.at(7.6)   # "so no question is ever seen twice"
        self.run(FadeIn(tag), rt=0.5)
        self.at(9.8)   # "with a no-document run ... keyword search and IRCoT"
        self.run(FadeIn(cards[2][1]), rt=0.5)
        self.at(15.47)


# ── B10 — what's next (3.37 s) ──────────────────────────────────────────────

class B10_Next(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        c = card(10.4, 4.0).move_to([0, 0.0, 0])
        t = VGroup(serif("The results:", 96), serif("next video", 96, INK_SOFT)).arrange(DOWN, buff=0.3).move_to(c)
        self.run(FadeIn(spark_line("What's next.")), FadeIn(c), FadeIn(t), rt=0.5)
        self.at(3.37)


# ── B12 — outro (1.81 s) ────────────────────────────────────────────────────

class B12_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        t1 = serif("When the Score Lies", 92)
        t2 = serif("rebuilding the agent", 56, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.55, 0])
        fit(title, 11.5)
        rule = Line(LEFT * 4.6, RIGHT * 4.6, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.3)
        mark = wordmark(0.7).move_to([0, -1.6, 0])
        handle = serif("@HumanitariansAI", 56).next_to(mark, DOWN, buff=0.4)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.5)
        self.at(1.81)
