"""
Manim scenes for inside-agent/vertical: NATIVE 9:16 (frame 4.5 x 8 units).
Portrait rules: serif >= 36, mono >= 26, wrap (never shrink below the type floor).
Source: agentic-repl-v2 RESEARCH_PLAN sec. 4, sec. 14; src/arepl. No result numbers.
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
OUTRO_S = 3.09


def arr(a, b, color=INK):
    # fixed head: a short arrow's tiny head reads as sub-floor text in gate T
    return Arrow(a, b, buff=0.08, color=color, stroke_width=5, tip_length=0.2, max_tip_length_to_length_ratio=0.7)


def left(m, y):
    return m.move_to([0, y, 0]).align_to([L, 0, 0], LEFT)


def card(w, h):
    """Borderless CARD tint: at 9:16 a border near text fuses with it in gate T (8.6b)."""
    return RoundedRectangle(corner_radius=0.1, width=w, height=h).set_fill(CARD, opacity=1).set_stroke(width=0)


def chip(t, size=28):
    tx = mono(t, size)
    c = card(tx.width + 0.4, tx.height + 0.3)
    return VGroup(c, tx.move_to(c))


# ── B02 — the loop (11.39 s) ────────────────────────────────────────────────

class B02_Loop(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The loop.")), rt=0.4)
        step = mono("Step 4/15", 26, INK_SOFT).move_to([0, 2.45, 0]).align_to([1.85, 0, 0], RIGHT)
        mc = card(2.0, 0.7).move_to([0, 2.45, 0]).align_to([L, 0, 0], LEFT)
        mg = VGroup(mc, serif("model", 38).move_to(mc))
        code = VGroup(mono('hits = search(..)', 26), mono("print(hits[:3])", 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        cc = card(3.7, code.height + 0.4)
        cg = VGroup(cc, code.move_to(cc).align_to(cc, LEFT).shift(RIGHT * 0.2)).move_to([0, 1.15, 0])
        sc = card(3.7, 1.15).move_to([0, -0.35, 0])
        sg = VGroup(sc, VGroup(serif("session", 38), serif("collection, index", 36, INK_SOFT)).arrange(DOWN, buff=0.06).move_to(sc))
        a1 = arr([L + 1.0, 2.08, 0], [L + 1.0, 1.65, 0])
        a2 = arr([L + 1.0, 0.65, 0], [L + 1.0, 0.25, 0])
        back = left(serif("back: a short\nprintout only", 36, INK_SOFT), -1.55)
        never = left(serif("collection stays\nin the session", 38), -2.5)
        self.run(FadeIn(mg), FadeIn(step), FadeIn(cc), FadeIn(sc), rt=0.4)
        self.at(1.5)   # "the model writes one block of Python"
        self.run(GrowArrow(a1), FadeIn(code), rt=0.6)
        self.at(3.6)   # "It runs in a session that holds the collection"
        self.run(GrowArrow(a2), FadeIn(sg[1]), rt=0.6)
        self.at(5.2)   # leading "only a short printout comes back" (keeps the midpoint frame filled)
        self.run(FadeIn(back), rt=0.6)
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
        items = (("search", "by words"), ("grep", "exact"), ("read", "a passage"), ("llm", "a model"),
                 ("note", "a fact"), ("submit", "answer"))
        rows = VGroup()
        for i, (n, r) in enumerate(items):
            c = card(3.7, 0.66).move_to([0, 2.3 - 0.78 * i, 0])
            nm = mono(n, 30).move_to(c).align_to(c, LEFT).shift(RIGHT * 0.22)
            rl = serif(r, 36, INK_SOFT).move_to(c).align_to([0.1, 0, 0], LEFT)
            rows.add(VGroup(c, nm, rl))
        self.run(FadeIn(VGroup(*[VGroup(r[0], r[1]) for r in rows])), rt=0.4)
        self.at(1.0)   # "The session has a small toolkit"
        self.run(LaggedStart(*[FadeIn(r[2], shift=LEFT * 0.08) for r in rows], lag_ratio=0.35), rt=3.2)
        self.at(10.30)


# ── B04 — code combines tools (9.75 s) ──────────────────────────────────────

class B04_Compose(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Tools combine.")), rt=0.4)
        code = VGroup(mono('both = grep("B",', 26), mono('ids=grep("A"))', 26)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        code[1].shift(RIGHT * 0.35)
        cc = card(3.7, code.height + 0.4)
        cg = VGroup(cc, code.move_to(cc).align_to(cc, LEFT).shift(RIGHT * 0.2)).move_to([0, 2.05, 0])
        ca = Circle(radius=0.9, color=INK_SOFT, stroke_width=4).move_to([-0.55, -0.15, 0])
        cb = Circle(radius=0.9, color=INK_SOFT, stroke_width=4).move_to([0.55, -0.15, 0])
        inter = Ellipse(width=0.62, height=1.45).set_fill(SPARK, opacity=1).set_stroke(width=0).move_to([0, -0.15, 0])
        la = serif("A", 40).move_to([-1.0, -0.15, 0])
        lb = serif("B", 40).move_to([1.0, -0.15, 0])
        cap = left(serif("mention both,\nin one step", 40), -2.15)
        self.run(FadeIn(cg), Create(ca), Create(cb), FadeIn(la), FadeIn(lb), rt=0.6)
        self.at(2.2)   # "One line can find passages that mention two things at once"
        self.run(FadeIn(inter), FadeIn(cap), rt=0.6)
        self.at(9.75)


# ── B05 — a safe session (10.41 s) ──────────────────────────────────────────

class B05_Safe(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("A safe session.")), rt=0.4)
        wall = RoundedRectangle(corner_radius=0.16, width=3.7, height=2.95).set_fill(CARD, opacity=1).set_stroke(INK, width=4)
        wall.move_to([0, 1.2, 0])
        wh = serif("worker process", 38).move_to(wall.get_top() + DOWN * 0.42)
        rules = VGroup(*[VGroup(cross(s=0.24), serif(t, 36)).arrange(RIGHT, buff=0.2) for t in
                         ("no API key", "no files", "no network", "30 s timeout")]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        rules.next_to(wh, DOWN, buff=0.22).align_to([L + 0.3, 0, 0], LEFT)
        a = arr([0, wall.get_bottom()[1], 0], [0, -0.85, 0])
        hc = card(3.7, 1.15).move_to([0, -1.5, 0])
        hg = VGroup(hc, VGroup(serif("harness", 38), serif("counts every call", 36, INK_SOFT)).arrange(DOWN, buff=0.06).move_to(hc))
        self.run(FadeIn(wall), FadeIn(wh), rt=0.5)
        self.at(1.1)   # "a separate worker with no API key, and files and the network are blocked"
        self.run(LaggedStart(*[FadeIn(r) for r in rules], lag_ratio=0.35), rt=1.6)
        self.at(4.4)   # leading "Every model call goes through the harness"
        self.run(GrowArrow(a), FadeIn(hg), rt=0.6)
        self.at(10.41)


# ── B06 — citations are checked (11.31 s) ───────────────────────────────────

class B06_Check(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Citations checked.")), rt=0.4)
        ans = VGroup(serif("answer: kitchen", 38), mono("cites p3780,p6021", 26, INK_SOFT)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        ac = card(3.7, ans.height + 0.4)
        ag = VGroup(ac, ans.move_to(ac).align_to(ac, LEFT).shift(RIGHT * 0.2)).move_to([0, 2.1, 0])
        facts = (("Daniel took it", True), ("went to kitchen", True), ("no quote, back", False))
        rows = VGroup()
        for i, (f, ok) in enumerate(facts):
            mark = tick() if ok else cross(s=0.26)
            r = VGroup(mark, serif(f, 36, INK if ok else INK_SOFT)).arrange(RIGHT, buff=0.22)
            rows.add(left(r, 0.65 - 0.9 * i))
        foot = left(serif("each fact needs\nan exact quote", 36, INK_SOFT), -2.25)
        self.run(FadeIn(ag), rt=0.5)
        self.at(2.3)   # "A checker lists every fact the answer needs"
        self.run(FadeIn(rows[0]), FadeIn(foot), rt=0.4)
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
        boxes = VGroup(*[Square(0.6).set_stroke(INK_SOFT, width=3).set_fill(INK_SOFT, opacity=0) for _ in range(15)])
        boxes.arrange_in_grid(3, 5, buff=0.14).move_to([0, 1.45, 0])
        fc = card(3.7, 1.95).move_to([0, -1.25, 0])
        fg = serif("out of steps:\nanswer from notes,\none check, no retry", 36).move_to(fc).align_to(fc, LEFT).shift(RIGHT * 0.2)
        self.run(FadeIn(boxes), FadeIn(fc), rt=0.4)
        self.run(LaggedStart(*[b.animate.set_fill(INK_SOFT, opacity=1) for b in boxes], lag_ratio=0.15), rt=1.8)
        self.at(2.4)   # "If it runs out, it gives its best answer from its notes"
        self.run(FadeIn(fg), rt=0.6)
        self.at(9.30)


# ── B08 — how it was tuned (13.14 s) — verdict/artifact page ───────────────

class B08_Tuned(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("How it was tuned.")), rt=0.4)
        rule = left(serif("keep or revert, by\na rule set first", 36, INK_SOFT), 2.15)
        h1 = left(serif("change 4", 42), 1.0)
        m1 = tick().next_to(h1, RIGHT, buff=0.3)
        s1 = left(serif("kept: reading tools", 36, INK_SOFT), 0.45)
        h2 = left(serif("change 5", 42), -0.65)
        m2 = cross(s=0.3).next_to(h2, RIGHT, buff=0.3)
        s2 = left(serif("reverted: support\ndropped", 36, INK_SOFT), -1.4)
        fz = VGroup(card(3.0, 0.8), serif("agent frozen", 42)).move_to([0, -2.5, 0]).align_to([L, 0, 0], LEFT)
        fz[1].move_to(fz[0])
        # both change headings are the frame; verdicts arrive on cue
        self.run(FadeIn(rule), FadeIn(h1), FadeIn(h2), rt=0.4)
        self.at(4.6)   # leading "Better reading tools were kept"
        self.run(Create(m1), FadeIn(s1), rt=0.5)
        self.at(8.2)   # "A change to how rejections worked was reverted"
        self.run(Create(m2), FadeIn(s2), rt=0.5)
        self.at(12.3)  # "Then the agent was frozen"
        self.run(FadeIn(fz), rt=0.5)
        self.at(13.14)


# ── B09 — what's next (4.74 s) ──────────────────────────────────────────────

class B09_Next(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        c = card(3.7, 3.6).move_to([0, 0.0, 0])
        t = VGroup(serif("Results:", 82), serif("next\nvideo", 82, INK_SOFT)).arrange(DOWN, buff=0.3).move_to(c)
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
        t1 = serif("Inside\nMy Agent", 68)
        t2 = serif("code, tools,\ncitations", 44, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.4, 0])
        rule = Line(LEFT * 1.7, RIGHT * 1.7, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.25)
        mark = wordmark(0.3).move_to([0, -1.85, 0])
        handle = fit(serif("@HumanitariansAI", 42), 3.6).next_to(mark, DOWN, buff=0.35)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
