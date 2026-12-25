"""
Manim scenes for agent-rework/vertical: NATIVE 9:16 (frame 4.5 x 8 units).
Portrait rules: serif >= 36, mono >= 26, wrap (never shrink below the type floor).
Body beats B02-B10 + @HumanitariansAI outro B12. No version 2 results.

Evidence: version 1 scorecards and committed prompt; LongBench v2 paper; version 2 plan.
Claude palette; terracotta for shapes only.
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




def node(t, size=26):
    tx = mono(t, size)
    c = card(tx.width + 0.4, tx.height + 0.3)
    return VGroup(c, tx.move_to(c))


def tcard(head, sub, y, h, sub_color=INK_SOFT):
    """Portrait card: a heading line and a sub line, left-aligned inside a borderless tint."""
    c = card(3.7, h).move_to([0, y, 0])
    hd = serif(head, 40)
    sb = serif(sub, 36, sub_color)
    g = VGroup(hd, sb).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    g.move_to(c).align_to(c, LEFT).shift(RIGHT * 0.2)
    return VGroup(c, hd, sb)


# ── B02 — version 1's scores (9.90 s) ───────────────────────────────────────

class B02_V1(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Version 1's scores.")), rt=0.4)

        def score(head, big, sub, y):
            c = card(3.7, 1.85).move_to([0, y, 0])
            h, b, s = serif(head, 38), serif(big, 80), serif(sub, 36, INK_SOFT)
            VGroup(h, b, s).arrange(DOWN, buff=0.05).move_to(c)
            return VGroup(c, h, b, s)
        lb = score("LongBench v2", "55.3%", "503 questions", 1.55)
        ref = left(serif("human experts:\n53.7% in 15 min", 36, INK_SOFT), 0.05)
        bb = score("BABILong", "93%", "200 questions", -1.8)
        self.run(FadeIn(lb[0]), FadeIn(bb[0]), FadeIn(bb[1]), FadeIn(bb[3]), rt=0.4)
        self.at(0.9)   # "Version one scored fifty-five percent on LongBench v2"
        self.run(FadeIn(VGroup(lb[1], lb[2], lb[3])), rt=0.6)
        self.at(3.4)   # "slightly above human experts"
        self.run(FadeIn(ref), rt=0.5)
        self.at(7.3)   # "and ninety-three percent on BABILong"
        self.run(FadeIn(bb[2]), rt=0.5)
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
            c = card(0.82, 0.82)
            opts.add(VGroup(c, serif(t, 50).move_to(c)).move_to([-1.42 + 0.95 * i, 1.85, 0]))
        dot = Dot(radius=0.1, color=SPARK).next_to(opts[2], DOWN, buff=0.18)
        chance = left(serif("chance = 25%", 48), 0.45)
        x = cross(s=0.36).move_to([L + 0.2, -1.05, 0])
        base = serif("no-document\nbaseline:\nnever run", 40).move_to([0, -1.55, 0]).align_to([L + 0.6, 0, 0], LEFT)
        self.run(FadeIn(opts), rt=0.5)
        self.at(1.0)   # "four-option multiple choice"
        self.run(FadeIn(dot, scale=0.5), rt=0.3)
        self.at(2.6)   # "guessing alone gets a quarter right"
        self.run(FadeIn(chance), rt=0.5)
        self.at(4.0)   # leading "And I never measured" (keeps the midpoint frame filled)
        self.run(FadeIn(base), Create(x), rt=0.5)
        self.at(9.47)


# ── B04 — problem 2: the test was used up (10.58 s) ─────────────────────────

class B04_Used(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Problem 2: used up.")), rt=0.4)
        # cells touch (pitch = size), so the lattice reads as one shape, not 503 sub-floor marks
        cols, n, s = 20, 503, 0.16
        tiles = VGroup(*[Square(s).set_stroke(INK_SOFT, width=1.5).set_fill(INK_SOFT, opacity=0) for _ in range(n)])
        x0, y0 = -cols * s / 2 + s / 2, 2.5
        for k, t in enumerate(tiles):
            t.move_to([x0 + s * (k % cols), y0 - s * (k // cols), 0])
        # everything stays above gate T's portrait title-safe line (~-2.88)
        lab = left(serif("all 503 used", 42), -1.95)
        x = cross(s=0.34).move_to([L + 0.18, -2.55, 0])
        unfair = serif("rerun: not fair", 40).move_to([0, -2.55, 0]).align_to([L + 0.55, 0, 0], LEFT)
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
        self.run(FadeIn(spark_line("Problem 3: scoring.")), rt=0.4)
        ans = serif("“...it could be\noption B, or\nmaybe option D.”", 36)
        ac = card(3.7, ans.height + 0.4)
        ansg = VGroup(ac, ans.move_to(ac).align_to(ac, LEFT).shift(RIGHT * 0.2)).move_to([0, 1.95, 0])
        rx = mono("regex -> B", 28)
        rc = card(rx.width + 0.5, rx.height + 0.35)
        rxg = VGroup(rc, rx.move_to(rc)).move_to([0, 0.45, 0]).align_to([L, 0, 0], LEFT)
        a1 = arr([L + 0.5, 1.05, 0], [L + 0.5, 0.75, 0])
        c1 = left(serif("112 answers\nnamed 2+ options", 38), -0.55)
        c2 = left(serif("41 scored correct", 36, INK_SOFT), -1.4)
        c3 = left(serif("rerun of 50:\n14 changed", 38), -2.45)
        self.run(FadeIn(ansg), rt=0.5)
        self.at(1.6)   # "A pattern pulled the answer letter out of free text"
        self.run(GrowArrow(a1), FadeIn(rxg), rt=0.6)
        self.at(4.2)   # "In 112 answers that named two or more options"
        self.run(FadeIn(c1), rt=0.5)
        self.at(6.0)   # "it still picked one"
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
        self.run(FadeIn(spark_line("Problem 4: a hint.")), rt=0.4)
        lines = VGroup(mono("system prompt:", 26, INK_SOFT), mono("grabbed milk", 26), mono("dropped milk", 26),
                       mono("journeyed to", 26), mono("bedroom", 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        lines[4].shift(RIGHT * 0.35)
        pc = card(3.7, lines.height + 0.4)
        lines.move_to(pc).align_to(pc, LEFT).shift(RIGHT * 0.45)
        pg = VGroup(pc, lines).move_to([0, 1.55, 0])
        mark = Line(lines[1].get_corner(UL) + LEFT * 0.2 + UP * 0.04, lines[4].get_corner(DL) + LEFT * 0.55 + DOWN * 0.04,
                    color=SPARK, stroke_width=6)
        mark.put_start_and_end_on(lines[1].get_corner(UL) + LEFT * 0.2 + UP * 0.04,
                                  [float(lines[1].get_left()[0]) - 0.2, float(lines[4].get_bottom()[1]) - 0.04, 0])
        lab = left(serif("BABILong-style\nexample", 36, INK_SOFT), -0.15)
        s1 = serif("93%", 60)
        ar = Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=INK, stroke_width=5, max_tip_length_to_length_ratio=0.35)
        s2 = serif("88%", 60)
        sc = VGroup(s1, ar, s2).arrange(RIGHT, buff=0.2)
        left(sc, -1.45)
        cap = left(serif("without the hint", 36, INK_SOFT), -2.3)
        self.run(FadeIn(pg), rt=0.5)
        self.at(1.9)   # "my prompt included a worked example"
        self.run(Create(mark), FadeIn(lab), rt=0.6)
        self.at(5.0)   # "So part of that ninety-three percent was the hint"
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
        self.run(FadeIn(spark_line("The rebuilt agent.")), rt=0.4)
        mc = card(1.7, 0.7).move_to([0, 2.3, 0]).align_to([L, 0, 0], LEFT)
        mg = VGroup(mc, serif("model", 38).move_to(mc))
        a = arr([L + 0.85, 1.92, 0], [L + 0.85, 1.55, 0])
        al = serif("Python", 36).next_to(mc, RIGHT, buff=0.35)
        sc = card(3.7, 3.05).move_to([0, -0.0, 0])
        sh = serif("sandboxed session", 36).move_to(sc.get_top() + DOWN * 0.4)
        chips = VGroup(*[node(t, 26) for t in ("search", "grep", "read", "llm", "note", "submit")]).arrange_in_grid(3, 2, buff=(0.35, 0.2))
        chips.next_to(sh, DOWN, buff=0.25)
        stamp = VGroup(tick(), serif("every fact quotes\na cited passage", 36)).arrange(RIGHT, buff=0.18)
        left(stamp, -2.5)
        self.run(FadeIn(mg), FadeIn(sc), rt=0.5)
        self.at(1.4)   # "Version two writes Python in a sandboxed session"
        self.run(GrowArrow(a), FadeIn(al), FadeIn(sh), rt=0.6)
        self.at(4.0)   # "with keyword search, exact matching, notes and model calls"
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
        self.run(FadeIn(spark_line("Better tests.")), rt=0.4)
        items = (("MuSiQue", "multi-step chains"), ("HotpotQA", "two-step, linked"),
                 ("LV-Eval", "huge, with decoys"), ("DocFinQA", "finance (guard)"))
        cards = [tcard(h, s, 1.95 - 1.2 * i, 1.12) for i, (h, s) in enumerate(items)]
        tag = left(serif("short answers only", 38), -2.6)
        # dataset names are the frame; each description arrives on cue
        self.run(FadeIn(VGroup(*[VGroup(c[0], c[1]) for c in cards])), rt=0.4)
        for i, t in enumerate((3.4, 5.0, 6.4, 9.0)):
            self.at(t)
            self.run(FadeIn(cards[i][2]), rt=0.4)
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
        c1 = tcard("tuning set", "shares no\nsub-questions", 1.75, 1.65)
        c2 = tcard("sealed tests", "run once", 0.2, 1.15)
        c3 = tcard("baselines", "no document,\nkeyword, IRCoT", -1.25, 1.65)
        # gate T's portrait title-safe box ends ~1.1 units above the bottom edge
        tag = left(serif("nothing seen twice", 38), -2.6)
        self.run(FadeIn(VGroup(c1[0], c2[0], c3[0])), rt=0.4)
        self.at(0.8)   # "Tuning used a separate set"
        self.run(FadeIn(VGroup(c1[1], c1[2])), rt=0.5)
        self.at(5.6)   # "The test sets are sealed and run once"
        self.run(FadeIn(VGroup(c2[1], c2[2])), rt=0.5)
        self.at(7.4)   # "so no question is ever seen twice"
        self.run(FadeIn(tag), rt=0.5)
        self.at(9.8)   # "with a no-document run ... keyword search and IRCoT"
        self.run(FadeIn(VGroup(c3[1], c3[2])), rt=0.5)
        self.at(15.47)


# ── B10 — what's next (3.37 s) ──────────────────────────────────────────────

class B10_Next(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        c = card(3.7, 3.6).move_to([0, 0.0, 0])
        t = VGroup(serif("Results:", 80), serif("next\nvideo", 80, INK_SOFT)).arrange(DOWN, buff=0.3).move_to(c)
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
        t1 = serif("When the\nScore Lies", 76)
        t2 = serif("rebuilding\nthe agent", 44, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.4, 0])
        fit(title, 3.6)
        rule = Line(LEFT * 1.7, RIGHT * 1.7, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.25)
        mark = wordmark(0.3).move_to([0, -1.85, 0])
        handle = fit(serif("@HumanitariansAI", 42), 3.6).next_to(mark, DOWN, buff=0.35)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.5)
        self.at(1.81)
