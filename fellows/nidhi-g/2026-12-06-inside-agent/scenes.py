"""
Manim scenes for inside-agent (16:9). Body beats B02-B09 + @HumanitariansAI outro B11.

Source: agentic-repl-v2 RESEARCH_PLAN sec. 4 (system) and sec. 14 (change log), and
src/arepl (repl/worker.py tools, agent/loop.py final answer). No result numbers here.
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


OUTRO_S = 3.09


def chip(t, size=30):
    tx = mono(t, size)
    c = card(tx.width + 0.5, tx.height + 0.4)
    return VGroup(c, tx.move_to(c))


def tool(name, role):
    c = card(3.75, 1.35)
    g = VGroup(mono(name, 34), serif(role, 32, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    return VGroup(c, g.move_to(c).align_to(c, LEFT).shift(RIGHT * 0.3))


# ── B02 — the loop (11.39 s) ────────────────────────────────────────────────

class B02_Loop(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The loop.")), rt=0.4)
        step = mono("Step 4 / 15", 30, INK_SOFT).move_to([4.7, 2.95, 0])
        mc = card(1.95, 1.1).move_to([-5.1, 0.9, 0])
        mg = VGroup(mc, serif("model", 42).move_to(mc))
        code = codelines([(0, 'hits = search("football")'), (0, "print(hits[:3])")], 26, 0.5)
        cc = card(code.width + 0.6, code.height + 0.5)
        cg = VGroup(cc, code.move_to(cc)).move_to([-0.35, 0.9, 0])
        sc = card(2.9, 1.6).move_to([4.6, 0.9, 0])
        sg = VGroup(sc, VGroup(serif("session", 38), serif("collection + index", 30, INK_SOFT)).arrange(DOWN, buff=0.1).move_to(sc))
        a1 = arr(mc.get_right(), cc.get_left())
        a2 = arr(cc.get_right(), sc.get_left())
        back = Arrow([4.6, -0.05, 0], [-5.1, -0.05, 0], buff=0.0, color=INK_SOFT, stroke_width=4, max_tip_length_to_length_ratio=0.03)
        bl = serif("a short printout, at most ~3,000 characters", 34, INK_SOFT).next_to(back, DOWN, buff=0.25)
        never = serif("the collection never enters the model's context", 38).move_to([0, -2.3, 0])
        self.run(FadeIn(mg), FadeIn(step), rt=0.4)
        self.at(1.5)   # "the model writes one block of Python"
        self.run(GrowArrow(a1), FadeIn(cg), rt=0.6)
        self.at(3.6)   # "It runs in a session that holds the collection"
        self.run(GrowArrow(a2), FadeIn(sg), rt=0.6)
        self.at(6.5)   # "only a short printout comes back"
        self.run(GrowArrow(back), FadeIn(bl), rt=0.7)
        self.at(8.6)   # "The collection never enters the model's context"
        self.run(FadeIn(never), rt=0.5)
        self.at(11.39)


# ── B03 — the tools (10.30 s) ───────────────────────────────────────────────

class B03_Tools(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The toolkit.")), rt=0.4)
        items = (("search", "keyword search"), ("grep", "exact text"), ("read", "one passage"),
                 ("llm", "a small model call"), ("note", "a fact + its source"), ("submit", "answer + citations"))
        tools = VGroup(*[tool(n, r) for n, r in items]).arrange_in_grid(2, 3, buff=(0.3, 0.35)).move_to([0, 0.15, 0])
        self.run(FadeIn(VGroup(*[t[0] for t in tools])), rt=0.3)
        self.at(1.0)   # "The session has a small toolkit"
        self.run(LaggedStart(*[FadeIn(t[1], shift=UP * 0.08) for t in tools], lag_ratio=0.35), rt=3.2)
        self.at(10.30)


# ── B04 — code combines tools (9.75 s) ──────────────────────────────────────

class B04_Compose(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Code combines tools.")), rt=0.4)
        code = mono('both = grep("B", ids=grep("A"))', 32)
        cc = card(code.width + 0.6, code.height + 0.5)
        cg = VGroup(cc, code.move_to(cc)).move_to([0, 1.3, 0]).align_to([-6.0, 0, 0], LEFT)
        ca = Circle(radius=1.15, color=INK_SOFT, stroke_width=4).move_to([2.9, -0.95, 0])
        cb = Circle(radius=1.15, color=INK_SOFT, stroke_width=4).move_to([4.3, -0.95, 0])
        # the overlap as a lens (Intersection is unavailable to the gate-A stub)
        inter = Ellipse(width=0.82, height=1.78).set_fill(SPARK, opacity=1).set_stroke(width=0).move_to([3.6, -0.95, 0])
        la = serif("A", 44).move_to([2.3, -0.95, 0])
        lb = serif("B", 44).move_to([4.9, -0.95, 0])
        cap = serif("passages that mention\nboth, in one step", 40).move_to([0, -0.95, 0]).align_to([-6.0, 0, 0], LEFT)
        self.run(FadeIn(cg), rt=0.5)
        self.at(2.2)   # "One line can find passages that mention two things at once"
        self.run(Create(ca), Create(cb), FadeIn(la), FadeIn(lb), rt=0.6)
        self.run(FadeIn(inter), FadeIn(cap), rt=0.5)
        self.at(9.75)


# ── B05 — a safe session (10.41 s) ──────────────────────────────────────────

class B05_Safe(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("A safe session.")), rt=0.4)
        wall = RoundedRectangle(corner_radius=0.2, width=6.0, height=3.4).set_fill(CARD, opacity=1).set_stroke(INK, width=4)
        wall.move_to([-2.85, 0.3, 0])
        wh = serif("worker process", 40).move_to(wall.get_top() + DOWN * 0.55)
        rules = VGroup(*[VGroup(cross(s=0.28), serif(t, 36)).arrange(RIGHT, buff=0.25) for t in
                         ("no API key", "no files, no network", "30-second timeout")]).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        rules.next_to(wh, DOWN, buff=0.35)
        hc = card(3.6, 1.6).move_to([4.15, 0.3, 0])
        hg = VGroup(hc, VGroup(serif("harness", 40), serif("counts every call", 32, INK_SOFT)).arrange(DOWN, buff=0.12).move_to(hc))
        a = arr(wall.get_right(), hc.get_left())
        al = mono("llm()", 28).next_to(a, UP, buff=0.12)
        self.run(FadeIn(wall), FadeIn(wh), rt=0.5)
        self.at(1.1)   # "a separate worker with no API key, and files and the network are blocked"
        self.run(LaggedStart(*[FadeIn(r) for r in rules], lag_ratio=0.4), rt=1.6)
        self.at(5.7)   # "Every model call goes through the harness"
        self.run(GrowArrow(a), FadeIn(al), FadeIn(hg), rt=0.6)
        self.at(10.41)


# ── B06 — citations are checked (11.31 s) ───────────────────────────────────

class B06_Check(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Citations are checked.")), rt=0.4)
        ans = VGroup(serif("answer: the kitchen", 40), mono("cites: p3780, p6021", 28, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        ac = card(ans.width + 0.7, ans.height + 0.6)
        ag = VGroup(ac, ans.move_to(ac)).move_to([0, 1.55, 0]).align_to([-6.0, 0, 0], LEFT)
        facts = (("Daniel took the football", True), ("Daniel went to the kitchen", True), ("a fact with no quote", False))
        rows = VGroup()
        for i, (f, ok) in enumerate(facts):
            mark = tick() if ok else cross(s=0.3)
            t = serif(f, 36, INK if ok else INK_SOFT)
            q = serif("quote found" if ok else "sent back", 32, INK_SOFT)
            r = VGroup(mark, t).arrange(RIGHT, buff=0.3)
            r.move_to([0, -0.15 - 0.85 * i, 0]).align_to([-5.8, 0, 0], LEFT)
            q.move_to([0, r.get_center()[1], 0]).align_to([2.6, 0, 0], LEFT)
            rows.add(VGroup(r, q))
        self.run(FadeIn(ag), rt=0.5)
        self.at(2.3)   # "A checker lists every fact the answer needs"
        self.run(FadeIn(rows[0]), rt=0.4)
        self.at(5.8)   # "code confirms a word-for-word quote"
        self.run(FadeIn(rows[1]), rt=0.4)
        self.at(9.4)   # "Otherwise, it's sent back"
        self.run(FadeIn(rows[2]), rt=0.4)
        self.at(11.31)


# ── B07 — limits (9.30 s) ───────────────────────────────────────────────────

class B07_Limits(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Fifteen steps.")), rt=0.3)
        boxes = VGroup(*[Square(0.62).set_stroke(INK_SOFT, width=3).set_fill(INK_SOFT, opacity=0) for _ in range(15)])
        boxes.arrange(RIGHT, buff=0.14).move_to([0, 1.2, 0])
        nums = VGroup(mono("1", 28, INK_SOFT).next_to(boxes[0], UP, buff=0.15), mono("15", 28, INK_SOFT).next_to(boxes[14], UP, buff=0.15))
        fc = card(7.6, 1.8).move_to([0, -1.2, 0]).align_to([-6.0, 0, 0], LEFT)
        fg = VGroup(serif("out of steps: answer from notes", 40), serif("one citation check, no second chance", 36, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        fg.move_to(fc).align_to(fc, LEFT).shift(RIGHT * 0.35)
        self.run(FadeIn(boxes), FadeIn(nums), rt=0.4)
        self.run(LaggedStart(*[b.animate.set_fill(INK_SOFT, opacity=1) for b in boxes], lag_ratio=0.15), rt=1.8)
        self.at(2.4)   # "If it runs out, it gives its best answer from its notes"
        self.run(FadeIn(fc), FadeIn(fg), rt=0.6)
        self.at(9.30)


# ── B08 — how it was tuned (13.14 s) — verdict/artifact page ───────────────

class B08_Tuned(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("How it was tuned.")), rt=0.4)
        rule = serif("each change: keep or revert, by a rule set beforehand", 36, INK_SOFT).move_to([0, 2.1, 0]).align_to([-6.0, 0, 0], LEFT)
        r1 = VGroup(tick(), serif("change 4: better reading tools", 40), serif("kept", 36, INK_SOFT)).arrange(RIGHT, buff=0.35)
        r2 = VGroup(cross(s=0.32), serif("change 5: how rejections worked", 40), serif("reverted", 36, INK_SOFT)).arrange(RIGHT, buff=0.35)
        r1.move_to([0, 0.85, 0]).align_to([-6.0, 0, 0], LEFT)
        r2.move_to([0, -0.15, 0]).align_to([-6.0, 0, 0], LEFT)
        why = serif("citation support dropped", 34, INK_SOFT).next_to(r2, DOWN, buff=0.18).align_to(r2[1], LEFT)
        fz = VGroup(card(4.2, 1.0), serif("agent frozen", 46)).move_to([0, -2.1, 0]).align_to([-6.0, 0, 0], LEFT)
        fz[1].move_to(fz[0])
        self.at(1.9)   # "Every change was tested against rules set beforehand"
        self.run(FadeIn(rule), rt=0.5)
        self.at(5.2)   # "Better reading tools were kept"
        self.run(FadeIn(r1), rt=0.5)
        self.at(8.2)   # "A change to how rejections worked was reverted"
        self.run(FadeIn(r2), FadeIn(why), rt=0.5)
        self.at(12.3)  # "Then the agent was frozen"
        self.run(FadeIn(fz), rt=0.5)
        self.at(13.14)


# ── B09 — what's next (4.74 s) ──────────────────────────────────────────────

class B09_Next(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        c = card(10.4, 4.0).move_to([0, 0.0, 0])
        t = VGroup(serif("Results + a finance surprise:", 64), serif("next video", 80, INK_SOFT)).arrange(DOWN, buff=0.35).move_to(c)
        fit(t, 9.8)
        self.run(FadeIn(spark_line("What's next.")), FadeIn(c), FadeIn(t), rt=0.5)
        self.at(4.74)


# ── B11 — outro ─────────────────────────────────────────────────────────────

class B11_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        t1 = serif("Inside My Agent", 112)
        t2 = serif("code, tools, citations", 62, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.55, 0])
        rule = Line(LEFT * 4.6, RIGHT * 4.6, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.3)
        mark = wordmark(0.7).move_to([0, -1.6, 0])
        handle = serif("@HumanitariansAI", 56).next_to(mark, DOWN, buff=0.4)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
