"""
Manim scenes for sandbox-checks (16:9). Body beats B02-B05 + @HumanitariansAI outro B07.

Evidence: every checker / sandbox result on screen is copied from demo/RUN-LOG.txt
(demo/ast_check.py and demo/sandbox_run.py were run on demo/candidates/*.py).
Design facts from Myelin DESIGN_SPECIFICATION.md §1, §3, §5 (initial plan).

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


# ── B02 — layer 1: read it without running it (10.99 s) ────────────────────

class B02_Tree(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Layer 1: read it.")), rt=0.4)
        code = codelines([(0, "import requests"), (0, "def f(text):"), (1, 'open("notes.txt")')], 26, 0.5)
        cc = card(code.width + 0.6, code.height + 0.6)
        codeg = VGroup(cc, code.move_to(cc))
        codeg.move_to([0, 1.55, 0]).align_to([-6.0, 0, 0], LEFT)
        root = node("Module", 26).move_to([2.6, 1.95, 0])
        imp = node("import requests", 26).move_to([0.2, 0.0, 0])
        fn = node("def f(text)", 26).move_to([4.2, 0.0, 0])
        call = node("call open(...)", 26).move_to([4.2, -1.45, 0])

        def edge(a, b):
            return Line(a.get_bottom() + DOWN * 0.08, b.get_top() + UP * 0.12, color=INK_SOFT, stroke_width=3)
        edges = VGroup(edge(root, imp), edge(root, fn), edge(fn, call))
        x1 = cross(s=0.34).next_to(imp, DOWN, buff=0.18)
        x2 = cross(s=0.34).next_to(call, DOWN, buff=0.18)
        lab = serif("AST: abstract syntax tree", 38, INK_SOFT).move_to([0, -2.55, 0]).align_to([-6.0, 0, 0], LEFT)
        self.at(0.4)   # "read the code without running it"
        self.run(FadeIn(codeg), rt=0.6)
        self.at(4.1)   # "Python turns it into a syntax tree"
        self.run(FadeIn(root), Create(edges), FadeIn(imp), FadeIn(fn), FadeIn(call), FadeIn(lab), rt=1.0)
        self.at(6.4)   # "a checker flags banned imports and calls"
        self.run(Create(x1), Create(x2), rt=0.6)
        self.at(10.99)


# ── B03 — what the checker found, real run (10.77 s) ────────────────────────

class B03_Result(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("What the checker found.")), rt=0.4)
        head = mono("$ python ast_check.py", 28, INK_SOFT)
        r1 = mono("extract_user_id.py: PASS", 30)
        r2 = mono("lookup_remote.py: REJECT", 30)
        r2b = mono("line 1: import requests", 28, INK_SOFT)
        r3 = mono("sneaky_read.py: PASS", 30)
        rows = VGroup(head, r1, r2, r2b, r3).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
        r2b.shift(RIGHT * 0.5)
        mx = rows.get_right()[0] + 0.45      # one column for the marks, inside the card
        m1 = tick().move_to([mx, r1.get_center()[1], 0])
        m2 = cross(s=0.3).move_to([mx, r2.get_center()[1], 0])
        m3 = serif("?", 52).move_to([mx, r3.get_center()[1], 0])
        body = VGroup(rows, m1, m2, m3)
        term = card(body.width + 0.7, body.height + 0.7)
        VGroup(term, body).arrange(ORIGIN)
        body.move_to(term)
        VGroup(term, body).move_to([0, 0.45, 0]).align_to([-6.0, 0, 0], LEFT)
        # the trick, on its own row under the terminal
        snip = mono('getattr(builtins, "op" + "en")', 28)
        sc = card(snip.width + 0.6, snip.height + 0.45)
        snipg = VGroup(sc, snip.move_to(sc))
        slab = serif("slipped through:", 38, INK_SOFT)
        VGroup(slab, snipg).arrange(RIGHT, buff=0.35).move_to([0, -2.4, 0]).align_to([-6.0, 0, 0], LEFT)
        self.run(FadeIn(term), FadeIn(head), rt=0.4)
        self.at(2.6)   # "The clean one passed"
        self.run(FadeIn(r1), Create(m1), rt=0.5)
        self.at(5.5)   # "One importing requests was rejected"
        self.run(FadeIn(r2), FadeIn(r2b), Create(m2), rt=0.5)
        self.at(7.4)   # "But one built the word open from two strings"
        self.run(FadeIn(r3), FadeIn(slab), FadeIn(snipg), rt=0.6)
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
        title = serif("separate process: no files, no network", 40).move_to([0, 2.05, 0]).align_to([-6.0, 0, 0], LEFT)
        wall = RoundedRectangle(corner_radius=0.2, width=6.2, height=3.0).set_fill(CARD, opacity=1).set_stroke(INK, width=4)
        wall.move_to([-2.6, -0.1, 0])
        inner = mono("sneaky_read.py", 32).move_to(wall).shift(LEFT * 0.9)
        doc = page_stack(h=1.5, w=1.15, n=2).move_to([3.9, 0.05, 0])
        dlab = mono("notes.txt", 28).next_to(doc, DOWN, buff=0.25)
        reach = Arrow(inner.get_right() + RIGHT * 0.2, doc.get_left() + LEFT * 0.15, buff=0.05,
                      color=INK, stroke_width=5, max_tip_length_to_length_ratio=0.12)
        hit = cross(s=0.5).move_to([wall.get_right()[0], reach.get_center()[1], 0])
        out = mono("BLOCKED open: 'notes.txt'", 32).move_to([0, -2.25, 0]).align_to([-6.0, 0, 0], LEFT)
        note = serif("(a demo guard, not a hardened sandbox)", 32, INK_SOFT).next_to(out, DOWN, buff=0.2).align_to(out, LEFT)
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
        self.run(FadeIn(spark_line("Layer 3: test it on the future.")), rt=0.3)
        x0, W, y = -5.9, 11.8, 1.6
        old = Rectangle(width=W * 0.7, height=0.55).set_fill(CARD, opacity=1).set_stroke(INK_SOFT, width=2)
        new = Rectangle(width=W * 0.3, height=0.55).set_fill(PAGE, opacity=1).set_stroke(INK, width=3)
        old.move_to([x0 + old.width / 2, y, 0])
        new.next_to(old, RIGHT, buff=0)
        lo = serif("oldest 70%", 38, INK_SOFT).next_to(old, DOWN, buff=0.22)
        ln = serif("newest 30%: test", 38).next_to(new, DOWN, buff=0.22)
        gate = serif("agreement ≥ 98%", 56).move_to([0, -0.35, 0]).align_to([-6.0, 0, 0], LEFT)
        ex = serif("two IDs in one message", 40).move_to([0, -1.95, 0]).align_to([-6.0, 0, 0], LEFT)
        ar = arr(ex.get_right() + RIGHT * 0.15, ex.get_right() + RIGHT * 1.35)
        uns = mono('"unsure"', 40).next_to(ar, RIGHT, buff=0.2)
        self.at(1.2)   # "the newest thirty percent of past decisions"
        self.run(FadeIn(old), FadeIn(new), FadeIn(lo), FadeIn(ln), rt=0.6)
        self.at(4.8)   # "must match the model ninety-eight percent of the time"
        self.run(FadeIn(gate), rt=0.5)
        self.at(7.2)   # "or say unsure"
        self.run(FadeIn(ex), GrowArrow(ar), FadeIn(uns), rt=0.6)
        self.at(8.45)


# ── B07 — outro (2.47 s) ────────────────────────────────────────────────────

class B07_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        t1 = serif("Checking AI-Written Code", 84)
        t2 = serif("read it · box it · test it", 56, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.55, 0])
        fit(title, 11.5)
        rule = Line(LEFT * 4.6, RIGHT * 4.6, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.3)
        mark = wordmark(0.7).move_to([0, -1.6, 0])
        handle = serif("@HumanitariansAI", 56).next_to(mark, DOWN, buff=0.4)
        self.add(t1, t2, rule, mark, handle)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(2.47)
