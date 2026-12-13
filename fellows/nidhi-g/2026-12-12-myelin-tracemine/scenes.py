"""
Manim scenes for myelin-tracemine (16:9). Body beats B02-B08 + @HumanitariansAI outro B10.

Myelin: insights/remeasure_v2.csv (full context, all runs): user_id 42/42 and 102/102;
reservation_id 37/38 = 97.4%, 85/87 = 97.7%, coverage 38.7-50%; EMPIRICAL_FINDINGS.md (IDs copied
from earlier tool output). tracemine CLI on gpt-4o-airline: variants --split dev -> 120 traces,
67 variants; sources --tool get_reservation_details -> n=377, tool 73%, user 27%.
EVALUATION.md sec 3 transfer ladder. Process graph in B05 is illustrative.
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


OUTRO_S = 4.84


LIGHT = "#B9B5A6"


def hbar(label, v, y, x0=-2.6, full=7.5, vmax=100, color=INK_SOFT, val=None, lx=-6.0, lsize=38, vsize=32, h=0.5):
    lab = at_left(serif(label, lsize), y, lx)
    b = Rectangle(width=max(full * v / vmax, 0.05), height=h).set_fill(color, opacity=1).set_stroke(width=0)
    b.move_to([x0 + b.width / 2, y, 0])
    t = mono(val if val is not None else f"{v}%", vsize).next_to(b, RIGHT, buff=0.25)
    return VGroup(lab, b, t)


def show_bar(r):
    return AnimationGroup(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]))


# ── B02 — what Myelin found (13.99 s) ───────────────────────────────────────
class B02_Found(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("What Myelin found.")), rt=0.4)
        cap = at_left(serif("two hand-written functions · customer-service traces · two models", 32, INK_SOFT), 2.1)
        r1l = at_left(serif("user ID", 40), 1.1, -5.3)
        r1v = at_left(serif("42 of 42 · 102 of 102 correct", 34), 1.1, -1.7)
        r1m = tick(s=0.45).move_to([-5.8, 1.1, 0])
        r2l = at_left(serif("reservation ID", 40), 0.0, -5.3)
        r2v = at_left(serif("answered 39–50% · agreed 97.4%, 97.7%", 34), 0.0, -1.7)
        r2m = cross(s=0.36).move_to([-5.8, 0.0, 0])
        x = lambda p: -4.5 + 9.0 * (p - 96.0) / 4.0
        track = Line([x(96), -1.8, 0], [x(100), -1.8, 0], color=INK_SOFT, stroke_width=4)
        labs = VGroup(*[mono(f"{p}%", 28, INK_SOFT).move_to([x(p), -2.4, 0]) for p in (96, 100)])
        gate = Line([x(98), -1.35, 0], [x(98), -2.25, 0], color=SPARK, stroke_width=7)
        gl = serif("98% bar", 34).next_to(gate, UP, buff=0.1)
        dots = VGroup(Dot([x(97.4), -1.8, 0], radius=0.11, color=INK), Dot([x(97.7), -1.8, 0], radius=0.11, color=INK))
        dl = mono("97.4  97.7", 28).move_to([x(97.55), -2.4, 0])
        self.run(FadeIn(cap), Create(track), FadeIn(labs), rt=0.6)
        self.at(4.6)   # "Pulling the user ID worked every time"
        self.run(FadeIn(r1l), FadeIn(r1v), Create(r1m), rt=0.6)
        self.at(7.3)   # "Pulling the reservation ID answered under half the time"
        self.run(FadeIn(r2l), FadeIn(r2v), Create(r2m), rt=0.6)
        self.at(11.2)  # "and fell just short of the 98 percent bar"
        self.run(Create(gate), FadeIn(gl), GrowFromCenter(dots[0]), GrowFromCenter(dots[1]), FadeIn(dl), rt=0.6)
        self.at(13.99)


# ── B03 — the surprise (7.47 s) ─────────────────────────────────────────────
class B03_Surprise(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The surprise.")), rt=0.4)
        cust = lcard("customer’s message", 40).move_to([-4.2, 1.3, 0])
        tool = lcard("earlier tool result", 40).move_to([-4.2, -1.1, 0])
        call = node("get_reservation_details( ID )", 28).move_to([2.7, 0.1, 0])
        a1 = DashedLine(cust.get_right(), call.get_left() + UP * 0.15, color=INK_SOFT, stroke_width=4)
        c1 = cross(s=0.34).move_to(a1.get_center() + UP * 0.35)
        q = serif("typed by the customer?", 36, INK_SOFT).next_to(cust, DOWN, buff=0.25).align_to([-5.9, 0, 0], LEFT)
        a2 = arr(tool.get_right(), call.get_left() + DOWN * 0.15)
        t2 = tick(s=0.45).move_to(a2.get_center() + DOWN * 0.45)
        ans = at_left(lcard("copied from an earlier tool result", 40), -2.55)
        self.run(FadeIn(cust), FadeIn(tool), FadeIn(call), rt=0.6)
        self.at(1.2)   # "most reservation IDs weren't typed by the customer"
        self.run(FadeIn(q), Create(a1), rt=0.6)
        self.run(Create(c1), rt=0.3)
        self.at(4.9)   # "The agent copied them from an earlier tool result"
        self.run(GrowArrow(a2), Create(t2), FadeIn(ans), rt=0.6)
        self.at(7.47)


# ── B04 — the stall and the wider scope (13.33 s) ───────────────────────────
class B04_Scope(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("A pause, then a wider scope.")), rt=0.4)
        prog = Line([-6.0, 1.6, 0], [-3.4, 1.6, 0], color=INK, stroke_width=10)
        flat = DashedLine([-3.4, 1.6, 0], [-0.8, 1.6, 0], color=INK_SOFT, stroke_width=6)
        st = at_left(serif("stalled", 40), 0.95, -3.4)
        why1 = at_left(serif("no clear direction", 38, INK_SOFT), 0.05)
        why2 = at_left(serif("limited Claude access", 38, INK_SOFT), -0.7)
        core = lcard("one agent, two habits", 36).move_to([3.3, 0.45, 0])
        ring = RoundedRectangle(corner_radius=0.3, width=5.6, height=3.6).set_stroke(INK_SOFT, width=3).move_to([3.3, 0.45, 0])
        pts = [(1.2, 1.75), (3.3, 1.85), (5.4, 1.75), (1.2, -0.85), (3.3, -0.95), (5.4, -0.85)]
        agents = VGroup(*[Circle(radius=0.2).set_fill(INK_SOFT, opacity=1).set_stroke(width=0).move_to([a, b, 0]) for a, b in pts])
        wide = serif("any agent, any tool", 40).move_to([3.3, -1.75, 0])
        gen = serif("beyond one benchmark", 34, INK_SOFT).move_to([3.3, -2.55, 0])
        self.run(Create(prog), rt=0.6)
        self.at(1.0)   # "Then the project stalled for a while"
        self.run(Create(flat), FadeIn(st), rt=0.6)
        self.at(2.9)   # "I lacked a clear direction"
        self.run(FadeIn(why1), rt=0.4)
        self.at(4.9)   # "and my access to Claude was limited"
        self.run(FadeIn(why2), FadeIn(core), rt=0.5)
        self.at(7.6)   # "I widened the scope"
        self.run(Create(ring), LaggedStart(*[GrowFromCenter(a) for a in agents], lag_ratio=0.15), rt=1.0)
        self.at(9.5)   # "so the work would apply to more agents"
        self.run(FadeIn(wide), rt=0.5)
        self.at(11.4)  # "and generalize beyond one benchmark"
        self.run(FadeIn(gen), rt=0.5)
        self.at(13.33)


# ── B05 — what tracemine is (15.55 s) ───────────────────────────────────────
class B05_Tracemine(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("tracemine: process mining for AI agents.")), rt=0.4)
        logs = page_stack(h=2.0, w=1.5, n=4, rows=5).move_to([-5.1, 0.45, 0])
        ll = serif("agent logs", 34, INK_SOFT).next_to(logs, DOWN, buff=0.2)
        a0 = arr([-4.1, 0.4, 0], [-3.2, 0.4, 0])
        P = {"look up": (-2.0, 0.4), "change": (0.3, 1.4), "cancel": (0.3, -0.6), "confirm": (3.0, 1.4), "done": (5.4, 0.4)}
        nodes = {k: node(k, 30).move_to([x, y, 0]) for k, (x, y) in P.items()}

        def edge(a, b, color=INK, dashed=False):
            s, e = nodes[a].get_right(), nodes[b].get_left()
            if dashed:
                return DashedLine(s, e, color=color, stroke_width=5, buff=0.1)
            return arr(s, e, color=color)

        e_ok = VGroup(edge("look up", "change"), edge("change", "confirm"), edge("confirm", "done"))
        e_bad = VGroup(edge("look up", "cancel", SPARK), edge("cancel", "done", SPARK, dashed=True))
        fails = serif("which paths fail", 34).move_to([3.2, -1.05, 0])
        skip = serif("skips “confirm”: breaks the procedure", 34).move_to([2.2, -1.7, 0])
        badge = at_left(lcard("counts and statistics, not a model’s summary", 38), -2.55)
        self.at(3.5)   # "Point it at any agent's logs"
        self.run(FadeIn(logs), FadeIn(ll), GrowArrow(a0), rt=0.6)
        self.at(5.3)   # "it shows the workflows the agent follows"
        self.run(*[FadeIn(n) for n in nodes.values()], *[Create(e) for e in e_ok], rt=0.8)
        self.run(Create(e_bad[0]), Create(e_bad[1]), rt=0.4)
        self.at(7.9)   # "which ones fail"
        self.run(FadeIn(fails), Indicate(nodes["cancel"], color=SPARK), rt=0.6)
        self.at(10.1)  # "where they break the written procedure"
        self.run(FadeIn(skip), rt=0.5)
        self.at(12.5)  # "It uses counts and statistics"
        self.run(FadeIn(badge), rt=0.5)
        self.at(15.55)


# ── B06 — first results (13.76 s) ───────────────────────────────────────────
class B06_First(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("First results.")), rt=0.4)
        cap = at_left(serif("airline traces, practice tasks", 32, INK_SOFT), 2.1)
        conv = at_left(serif("120 conversations", 40), 1.3)
        src = np.array([-5.6, -0.5, 0])
        fan = VGroup(*[Line(src, [-2.0, y, 0], color=INK_SOFT, stroke_width=2).set_opacity(0.8)
                       for y in np.linspace(0.75, -2.65, 67)])
        hub = Dot(src, radius=0.09, color=INK)
        paths = serif("67\npaths", 40).move_to([-1.2, -0.95, 0])
        head = at_left(serif("reservation IDs: first seen in", 34, INK_SOFT), 1.3, 0.6)
        X0, W = 0.6, 5.4
        b1 = Rectangle(width=W * 0.73, height=0.7).set_fill(INK, opacity=1).set_stroke(width=0).move_to([X0 + W * 0.73 / 2, 0.4, 0])
        b2 = Rectangle(width=W * 0.27, height=0.7).set_fill(LIGHT, opacity=1).set_stroke(width=0).move_to([X0 + W * 0.73 + W * 0.27 / 2, 0.4, 0])
        l1 = at_left(serif("tool result 73%", 38), -0.4, X0)
        l2 = serif("customer 27%", 38).move_to([0, -1.1, 0]).align_to([X0 + W, 0, 0], RIGHT)
        n = at_left(serif("377 lookups", 34, INK_SOFT), -1.9, X0)
        self.run(FadeIn(cap), rt=0.4)
        self.at(2.5)   # "120 conversations"
        self.run(FadeIn(conv), GrowFromCenter(hub), rt=0.4)
        self.at(4.2)   # "took 67 different paths"
        self.run(LaggedStart(*[Create(l) for l in fan], lag_ratio=0.02), FadeIn(paths), rt=1.2)
        self.at(7.5)   # "Myelin's surprise is now one command"
        self.run(FadeIn(head), rt=0.4)
        self.at(8.9)   # "73 percent of reservation IDs first appeared in a tool result"
        self.run(GrowFromEdge(b1, LEFT), FadeIn(l1), rt=0.6)
        self.run(GrowFromEdge(b2, LEFT), FadeIn(l2), FadeIn(n), rt=0.5)
        self.at(13.76)


# ── B07 — the generalization ladder (9.56 s) ────────────────────────────────
class B07_Ladder(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Does it generalize?")), rt=0.4)
        plan = at_left(lcard("test plan written before any tuning", 38), 2.0)
        names = ("new tasks", "new model", "new domain", "new dataset")
        steps, texts = VGroup(), VGroup()
        for k, t in enumerate(names):
            c = card(2.6, 0.8).move_to([-4.6 + 2.9 * k, -2.2 + 0.85 * k, 0])
            steps.add(c)
            texts.add(serif(t, 38).move_to(c))
        links = VGroup(*[arr(steps[k].get_right(), steps[k + 1].get_left() + DOWN * 0.1) for k in range(3)])
        self.at(2.1)   # "the test plan was written before any tuning"
        self.run(FadeIn(plan), LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.2), rt=0.8)
        for k, t0 in enumerate((6.4, 7.2, 8.0, 8.8)):
            self.at(t0)
            anims = [FadeIn(texts[k])] + ([GrowArrow(links[k - 1])] if k else [])
            self.run(*anims, rt=0.4)
        self.at(9.56)


# ── B08 — next (6.21 s) ─────────────────────────────────────────────────────
class B08_Next(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Where it stands.")), rt=0.3)
        items = (("paths, with confidence intervals", True), ("where arguments come from", True),
                 ("the full workflow", False), ("checks against written policies", False), ("more datasets", False))
        rows = VGroup()
        for i, (t, done) in enumerate(items):
            y = 1.95 - 1.0 * i
            b = Square(0.42).set_stroke(INK_SOFT, width=3).move_to([-5.7, y, 0])
            tx = serif(t, 40, INK if done else INK_SOFT).move_to([0, y, 0]).align_to([-5.2, 0, 0], LEFT)
            mk = tick(s=0.42).move_to(b) if done else VGroup()
            rows.add(VGroup(b, tx, mk))
        nxt = serif("next", 34, INK_SOFT).move_to([3.6, -0.05, 0])
        self.run(*[Create(r[0]) for r in rows], FadeIn(rows[0][1]), FadeIn(rows[1][1]), Create(rows[0][2]), Create(rows[1][2]), rt=0.6)
        for k, t0 in ((2, 1.1), (3, 2.6), (4, 5.0)):
            self.at(t0)
            self.run(FadeIn(rows[k][1]), rt=0.4)
        self.at(6.21)


# ── B10 — outro (4.84 s) ────────────────────────────────────────────────────
class B10_Outro(Scene):
    at = _at
    run = _run

    def setup(self):
        self.camera.background_color = PAGE
        self.t = 0.0

    def construct(self):
        t1 = serif("From Myelin to tracemine", 80)
        t2 = serif("map the work, then automate", 52, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.55, 0])
        fit(title, 11.5)
        rule = Line(LEFT * 4.6, RIGHT * 4.6, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.3)
        mark = wordmark(0.7).move_to([0, -1.6, 0])
        handle = serif("@HumanitariansAI", 56).next_to(mark, DOWN, buff=0.4)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
