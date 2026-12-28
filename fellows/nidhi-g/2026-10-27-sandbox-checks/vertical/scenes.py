"""
Manim scenes for sandbox-checks/vertical: NATIVE 9:16 (frame 4.5 x 8 units).
Portrait rules: serif >= 36, mono >= 26, wrap (never shrink below the type floor).
Body beats B02-B05 + @HumanitariansAI outro B07.

Evidence: checker / sandbox results are from demo/RUN-LOG.txt (ran). File names are shown as
function names without .py so a portrait line stays above the type floor.
Design facts from Myelin DESIGN_SPECIFICATION.md (initial plan).

Claude palette: cream ground, warm ink, terracotta as the one accent (shapes only).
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
    return Arrow(a, b, buff=0.08, color=color, stroke_width=5, max_tip_length_to_length_ratio=0.3)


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


# ── B02 — layer 1: read it without running it (10.99 s) ────────────────────

class B02_Tree(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Layer 1: read it.")), rt=0.4)
        code = codelines([(0, "import requests"), (0, "def f(text):"), (1, 'open("x.txt")')])
        cc = card(3.7, code.height + 0.45)
        codeg = VGroup(cc, code.move_to(cc).align_to(cc, LEFT).shift(RIGHT * 0.2)).move_to([0, 1.95, 0])
        # the syntax tree as an indented outline: connector column on the left
        rows = [(0, "Module"), (1, "import requests"), (1, "def f(text)"), (2, "call open()")]
        ys = (0.65, -0.05, -0.75, -1.45)
        nodes = VGroup(*[mono(t, 26).move_to([0, y, 0]).align_to([L + 0.45 * d + 0.35, 0, 0], LEFT)
                         for (d, t), y in zip(rows, ys)])
        trunk1 = Line([L + 0.12, ys[0] - 0.22, 0], [L + 0.12, ys[2], 0], color=INK_SOFT, stroke_width=3)
        trunk2 = Line([L + 0.57, ys[2] - 0.22, 0], [L + 0.57, ys[3], 0], color=INK_SOFT, stroke_width=3)
        twigs = VGroup(*[Line([L + 0.12 + 0.45 * (d - 1), y, 0], [L + 0.45 * d + 0.18, y, 0], color=INK_SOFT, stroke_width=3)
                         for (d, _), y in zip(rows[1:], ys[1:])])
        # banned marks sit on the connector column, clear of the node text
        x1 = cross(s=0.26).move_to([L + 0.12, ys[1], 0])
        x2 = cross(s=0.26).move_to([L + 0.57, ys[3], 0])
        lab = left(serif("AST: abstract\nsyntax tree", 38, INK_SOFT), -2.6)
        self.at(0.4)   # "read the code without running it"
        self.run(FadeIn(codeg), rt=0.6)
        self.at(4.1)   # "Python turns it into a syntax tree"
        self.run(FadeIn(nodes), Create(trunk1), Create(trunk2), Create(twigs), FadeIn(lab), rt=1.0)
        self.at(6.4)   # "a checker flags banned imports and calls"
        self.run(Create(x1), Create(x2), rt=0.6)
        self.at(10.99)


# ── B03 — what the checker found, real run (10.77 s) ────────────────────────

class B03_Result(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("What it found.")), rt=0.4)
        items = (("extract_user_id", "PASS"), ("lookup_remote", "REJECT"), ("sneaky_read", "PASS"))
        rows = VGroup()
        for name, verdict in items:
            rows.add(VGroup(mono(name, 26), mono(verdict, 26, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.08))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        for r in rows:
            r[1].shift(RIGHT * 0.35)
        term = card(3.7, rows.height + 0.5)
        VGroup(term, rows)
        rows.move_to(term).align_to(term, LEFT).shift(RIGHT * 0.2)
        termg = VGroup(term, rows).move_to([0, 1.25, 0])
        mx = 1.55
        m1 = tick().move_to([mx, rows[0][1].get_center()[1], 0])
        m2 = cross(s=0.26).move_to([mx, rows[1][1].get_center()[1], 0])
        m3 = serif("?", 44).move_to([mx, rows[2][1].get_center()[1], 0])
        slab = left(serif("slipped through:", 38, INK_SOFT), -1.15)
        snip = codelines([(0, "getattr("), (1, "builtins,"), (1, '"op"+"en")')])
        sc = card(3.7, snip.height + 0.4)
        snipg = VGroup(sc, snip.move_to(sc).align_to(sc, LEFT).shift(RIGHT * 0.2)).move_to([0, -2.3, 0])
        # frame first (names + empty snippet card), verdicts on cue: no half-empty midpoint
        self.run(FadeIn(term), FadeIn(VGroup(*[r[0] for r in rows])), FadeIn(slab), FadeIn(sc), rt=0.4)
        self.at(2.6)   # "The clean one passed"
        self.run(FadeIn(rows[0][1]), Create(m1), rt=0.5)
        self.at(5.5)   # "One importing requests was rejected"
        self.run(FadeIn(rows[1][1]), Create(m2), rt=0.5)
        self.at(7.4)   # "But one built the word open from two strings"
        self.run(FadeIn(rows[2][1]), FadeIn(snip), rt=0.6)
        self.at(9.4)   # "and slipped through"
        self.run(FadeIn(m3), rt=0.4)
        self.at(10.77)


# ── B04 — layer 2: box it (7.36 s) ──────────────────────────────────────────

class B04_Sandbox(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Layer 2: box it.")), rt=0.3)
        title = left(serif("separate process:\nno files,\nno network", 38), 2.05)
        wall = RoundedRectangle(corner_radius=0.16, width=3.7, height=1.25).set_fill(CARD, opacity=1).set_stroke(INK, width=4)
        wall.move_to([0, 0.35, 0])
        inner = mono("sneaky_read", 30).move_to(wall)
        doc = page_stack(h=0.95, w=0.75, n=2).move_to([-1.0, -1.15, 0])
        dlab = mono("notes.txt", 28).next_to(doc, RIGHT, buff=0.3)
        reach = Arrow(inner.get_bottom() + DOWN * 0.1 + LEFT * 1.0, doc.get_top() + UP * 0.05, buff=0.02,
                      color=INK, stroke_width=5, max_tip_length_to_length_ratio=0.2)
        hit = cross(s=0.36).move_to([-1.0, wall.get_bottom()[1], 0])
        out = left(mono("BLOCKED: open", 30), -2.1)
        note = left(serif("demo guard, not a\nhardened sandbox", 36, INK_SOFT), -2.8)
        self.at(0.4)
        self.run(FadeIn(wall), FadeIn(inner), FadeIn(doc), FadeIn(dlab), rt=0.6)
        self.at(1.9)   # "runs code in a separate process"
        self.run(FadeIn(title), rt=0.5)
        self.at(4.2)   # "blocks files and the network as they happen"
        self.run(GrowArrow(reach), rt=0.6)
        self.run(Create(hit), rt=0.3)
        self.at(5.9)   # "It caught the sneaky one"
        self.run(FadeIn(out), FadeIn(note), rt=0.5)
        self.at(7.36)


# ── B05 — layer 3: test it on the future (8.45 s) — verdict/artifact page ───

class B05_Heldout(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Layer 3: test it.")), rt=0.3)
        W, y = 3.7, 2.35
        old = Rectangle(width=W * 0.7, height=0.45).set_fill(CARD, opacity=1).set_stroke(INK_SOFT, width=2)
        new = Rectangle(width=W * 0.3, height=0.45).set_fill(PAGE, opacity=1).set_stroke(INK, width=3)
        old.move_to([L + old.width / 2, y, 0])
        new.next_to(old, RIGHT, buff=0)
        lo = left(serif("oldest 70%", 38, INK_SOFT), 1.7)
        ln = left(serif("newest 30%: test", 38), 1.15)
        gate = left(serif("agreement\n≥ 98%", 46), -0.05)
        exc = card(3.7, 1.85).move_to([0, -2.3, 0])
        ex = serif("two IDs in one\nmessage", 38).move_to(exc).align_to(exc, LEFT).shift(RIGHT * 0.2 + UP * 0.3)
        uns = mono('→ "unsure"', 34).next_to(ex, DOWN, buff=0.15).align_to(ex, LEFT)
        # frame first (bar, labels, empty example card), contents on cue
        # the CARD tint is too faint to count as fill, so the gate and example text arrive early
        self.run(FadeIn(old), FadeIn(new), FadeIn(lo), FadeIn(ln), FadeIn(exc), rt=0.5)
        self.at(3.0)   # leading "must match the model ninety-eight percent"
        self.run(FadeIn(gate), rt=0.5)
        self.at(3.6)
        self.run(FadeIn(ex), rt=0.5)
        self.at(7.2)   # "or say unsure"
        self.run(FadeIn(uns), rt=0.5)
        self.at(8.45)


# ── B07 — outro (2.47 s) ────────────────────────────────────────────────────

class B07_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        # no hyphenated display words at 9:16: a lone hyphen reads as a sub-floor text run (gate T)
        t1 = serif("Read it.\nBox it.\nTest it.", 76)
        t2 = serif("then trust it", 44, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.45, 0])
        rule = Line(LEFT * 1.7, RIGHT * 1.7, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.25)
        mark = wordmark(0.3).move_to([0, -1.85, 0])
        handle = fit(serif("@HumanitariansAI", 42), 3.6).next_to(mark, DOWN, buff=0.35)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(2.47)
