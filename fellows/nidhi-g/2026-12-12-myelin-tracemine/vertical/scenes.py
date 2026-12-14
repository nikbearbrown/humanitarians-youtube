"""
Manim scenes for myelin-tracemine/vertical: NATIVE 9:16 (frame 4.5 x 8 units).
Portrait rules: serif >= 36, mono >= 26, wrap (never shrink below the type floor).
Sources as in ../scenes.py.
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


OUTRO_S = 4.84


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
    c = card(tx.width + 0.4, tx.height + 0.3)
    return VGroup(c, tx.move_to(c))


LIGHT = "#B9B5A6"


def ibar(label, v, y, vmax=100, x0=-0.4, full=1.4, color=INK_SOFT, val=None):
    """Label and bar on one line (compact portrait rows)."""
    lab = left(serif(label, 36), y)
    b = Rectangle(width=max(full * v / vmax, 0.05), height=0.3).set_fill(color, opacity=1).set_stroke(width=0)
    b.move_to([x0 + b.width / 2, y, 0])
    t = mono(val if val is not None else f"{v}%", 26).next_to(b, RIGHT, buff=0.12)
    return VGroup(lab, b, t)


def show_bar(r):
    return AnimationGroup(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]))


def node(t, size=26):
    tx = mono(t, size)
    c = card(tx.width + 0.35, tx.height + 0.3)
    return VGroup(c, tx.move_to(c))


# ── B02 — what Myelin found (13.99 s) ───────────────────────────────────────
class B02_Found(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("What Myelin found.")), rt=0.4)
        cap = left(serif("two functions,\ntwo models", 36, INK_SOFT), 2.15)
        r1m = tick(s=0.34).move_to([-1.68, 1.2, 0])
        r1l = serif("user ID", 40).move_to([0, 1.2, 0]).align_to([-1.35, 0, 0], LEFT)
        r1v = left(serif("42/42 · 102/102", 36), 0.7)
        r2m = cross(s=0.28).move_to([-1.68, 0.0, 0])
        r2l = serif("reservation ID", 40).move_to([0, 0.0, 0]).align_to([-1.35, 0, 0], LEFT)
        r2v = left(serif("answered 39–50%\nagreed 97.4%\nand 97.7%", 36), -1.0)
        x = lambda p: -1.55 + 3.1 * (p - 96.0) / 4.0
        track = Line([x(96), -2.3, 0], [x(100), -2.3, 0], color=INK_SOFT, stroke_width=4)
        labs = VGroup(*[mono(f"{p}%", 26, INK_SOFT).move_to([x(p), -2.7, 0]) for p in (96, 100)])
        gate = Line([x(98), -2.02, 0], [x(98), -2.58, 0], color=SPARK, stroke_width=7)
        gl = mono("98%", 26).move_to([x(98), -2.7, 0])
        dots = VGroup(Dot([x(97.4), -2.3, 0], radius=0.09, color=INK), Dot([x(97.7), -2.3, 0], radius=0.09, color=INK))
        self.run(FadeIn(cap), Create(track), FadeIn(labs), rt=0.6)
        self.at(4.6)   # "Pulling the user ID worked every time"
        self.run(Create(r1m), FadeIn(r1l), FadeIn(r1v), rt=0.6)
        self.at(7.3)   # "Pulling the reservation ID answered under half the time"
        self.run(Create(r2m), FadeIn(r2l), FadeIn(r2v), rt=0.6)
        self.at(11.2)  # "and fell just short of the 98 percent bar"
        self.run(Create(gate), FadeIn(gl), GrowFromCenter(dots[0]), GrowFromCenter(dots[1]), rt=0.6)
        self.at(13.99)


# ── B03 — the surprise (7.47 s) ─────────────────────────────────────────────
class B03_Surprise(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("The surprise.")), rt=0.4)
        cust = left(lcard("customer’s\nmessage", 36), 2.05)
        tool = left(lcard("earlier\ntool result", 36), 0.9)
        call = left(node("get_reservation_\ndetails( ID )", 26), -0.85)
        p1 = np.array(cust.get_right()) + RIGHT * 0.12
        p2 = np.array(call.get_right()) + RIGHT * 0.12 + UP * 0.2
        a1 = DashedLine(p1, p2, color=INK_SOFT, stroke_width=4)
        c1 = cross(s=0.3).move_to(0.5 * p1 + 0.5 * p2 + RIGHT * 0.3)
        tx_ = tool.get_center()[0]
        a2 = arr([tx_, tool.get_bottom()[1], 0], [tx_, call.get_top()[1], 0])
        t2 = tick(s=0.3).next_to(a2, RIGHT, buff=0.12)
        ans = left(lcard("copied from an\nearlier tool result", 36), -2.3)
        self.run(FadeIn(cust), FadeIn(tool), FadeIn(call), rt=0.6)
        self.at(1.2)   # "most reservation IDs weren't typed by the customer"
        self.run(Create(a1), rt=0.6)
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
        self.run(FadeIn(spark_line("A pause, then wider.")), rt=0.4)
        prog = Line([L, 2.3, 0], [-0.2, 2.3, 0], color=INK, stroke_width=9)
        flat = DashedLine([-0.2, 2.3, 0], [1.85, 2.3, 0], color=INK_SOFT, stroke_width=5)
        st = serif("stalled", 36).move_to([0, 1.85, 0]).align_to([1.85, 0, 0], RIGHT)
        why1 = left(serif("no clear direction", 36, INK_SOFT), 1.25)
        why2 = left(serif("limited Claude\naccess", 36, INK_SOFT), 0.45)
        ring = RoundedRectangle(corner_radius=0.25, width=3.7, height=1.6).set_stroke(INK_SOFT, width=3).move_to([0, -0.95, 0])
        core = lcard("one agent,\ntwo habits", 36).move_to([0, -0.95, 0])
        pts = [(-1.5, -0.45), (1.5, -0.45), (-1.5, -1.45), (1.5, -1.45)]
        agents = VGroup(*[Circle(radius=0.13).set_fill(INK_SOFT, opacity=1).set_stroke(width=0).move_to([a, b, 0]) for a, b in pts])
        wide = left(serif("any agent, any tool", 36), -2.15)
        gen = left(serif("beyond one\nbenchmark", 36), -2.4)
        self.run(Create(prog), rt=0.6)
        self.at(1.0)   # "Then the project stalled for a while"
        self.run(Create(flat), FadeIn(st), rt=0.6)
        self.at(2.9)   # "I lacked a clear direction"
        self.run(FadeIn(why1), rt=0.4)
        self.at(4.9)   # "and my access to Claude was limited"
        self.run(FadeIn(why2), FadeIn(core), rt=0.5)
        self.at(7.6)   # "I widened the scope"
        self.run(LaggedStart(*[GrowFromCenter(a) for a in agents], lag_ratio=0.15), rt=1.0)
        self.at(9.5)   # "so the work would apply to more agents"
        self.run(FadeIn(wide), rt=0.5)
        self.at(11.4)  # "and generalize beyond one benchmark"
        self.run(ReplacementTransform(wide, gen), rt=0.5)
        self.at(13.33)


# ── B05 — what tracemine is (15.55 s) ───────────────────────────────────────
class B05_Tracemine(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("tracemine.")), rt=0.4)
        logs = page_stack(h=0.85, w=0.7, n=3).move_to([-1.4, 2.2, 0])
        ll = serif("agent logs", 36, INK_SOFT).next_to(logs, RIGHT, buff=0.3)
        P = {"look up": (0, 1.15), "change": (-0.95, 0.3), "cancel": (0.95, 0.3), "confirm": (-0.95, -0.55), "done": (0, -1.4)}
        nodes = {k: node(k).move_to([x, y, 0]) for k, (x, y) in P.items()}
        a0 = arr(logs.get_bottom() + RIGHT * 0.05, nodes["look up"].get_left() + UP * 0.05)

        def edge(a, b, color=INK, dashed=False):
            s, e = nodes[a].get_bottom(), nodes[b].get_top()
            if a == "confirm":
                e = nodes[b].get_left()
            if a == "cancel":
                e = nodes[b].get_right()
            if dashed:
                return DashedLine(s, e, color=color, stroke_width=5, buff=0.06)
            return arr(s, e, color=color)

        e_ok = VGroup(edge("look up", "change"), edge("change", "confirm"), edge("confirm", "done"))
        e_bad = VGroup(edge("look up", "cancel", INK), edge("cancel", "done", INK_SOFT, dashed=True))
        fails = left(serif("which paths fail", 36), -2.0)
        skip = left(serif("skips “confirm”", 36), -2.0)
        badge = left(lcard("counts, not a\nmodel’s summary", 36), -2.35)
        self.at(3.5)   # "Point it at any agent's logs"
        self.run(FadeIn(logs), FadeIn(ll), rt=0.5)
        self.at(5.3)   # "it shows the workflows the agent follows"
        self.run(GrowArrow(a0), *[FadeIn(n) for n in nodes.values()], *[Create(e) for e in e_ok], rt=0.8)
        self.run(Create(e_bad[0]), Create(e_bad[1]), rt=0.4)
        self.at(7.9)   # "which ones fail"
        self.run(FadeIn(fails), Indicate(nodes["cancel"], color=INK), rt=0.6)
        self.at(10.1)  # "where they break the written procedure"
        self.run(ReplacementTransform(fails, skip), rt=0.5)
        self.at(12.5)  # "It uses counts and statistics"
        self.run(FadeOut(skip), FadeIn(badge), rt=0.5)
        self.at(15.55)


# ── B06 — first results (13.76 s) ───────────────────────────────────────────
class B06_First(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("First results.")), rt=0.4)
        conv = left(serif("120 conversations", 36), 2.3)
        src = np.array([-1.6, 1.0, 0])
        fan = Polygon(src, [0.5, 1.9, 0], [0.5, 0.1, 0]).set_fill(INK_SOFT, opacity=1).set_stroke(width=0)
        hub = Dot(src, radius=0.08, color=INK)
        paths = serif("67\npaths", 36).move_to([1.3, 1.0, 0])
        head = left(serif("377 reservation IDs,\nfirst seen in:", 36, INK_SOFT), -0.55)
        X0, W = L, 3.7
        b1 = Rectangle(width=W * 0.73, height=0.5).set_fill(INK, opacity=1).set_stroke(width=0).move_to([X0 + W * 0.73 / 2, -1.5, 0])
        b2 = Rectangle(width=W * 0.27, height=0.5).set_fill(LIGHT, opacity=1).set_stroke(width=0).move_to([X0 + W * 0.73 + W * 0.27 / 2, -1.5, 0])
        l1 = left(serif("tool result 73%", 36), -2.1)
        l2 = serif("customer 27%", 36).move_to([0, -2.6, 0]).align_to([1.85, 0, 0], RIGHT)
        self.at(1.2)   # "On the same airline traces"
        self.run(FadeIn(conv), GrowFromCenter(hub), rt=0.4)
        self.at(4.2)   # "took 67 different paths"
        self.run(GrowFromPoint(fan, src), FadeIn(paths), rt=1.0)
        self.at(5.9)   # "Myelin's surprise is now one command"
        self.run(FadeIn(head), rt=0.4)
        self.at(8.9)   # "73 percent of reservation IDs first appeared in a tool result"
        self.run(GrowFromEdge(b1, LEFT), FadeIn(l1), rt=0.6)
        self.run(GrowFromEdge(b2, LEFT), FadeIn(l2), rt=0.5)
        self.at(13.76)


# ── B07 — the generalization ladder (9.56 s) ────────────────────────────────
class B07_Ladder(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Does it generalize?")), rt=0.4)
        plan = left(lcard("test plan written\nbefore any tuning", 36), 1.75)
        names = ("new tasks", "new model", "new domain", "new dataset")
        steps, texts = VGroup(), VGroup()
        for k, t in enumerate(names):
            c = card(2.6, 0.58).move_to([-0.55 + 0.3 * k, -2.5 + 0.95 * k, 0])
            steps.add(c)
            texts.add(serif(t, 36).move_to(c))
        links = VGroup(*[arr(steps[k].get_top(), steps[k + 1].get_bottom()) for k in range(3)])
        self.at(2.1)   # "the test plan was written before any tuning"
        self.run(FadeIn(plan), LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.2), *[GrowArrow(l) for l in links], rt=0.8)
        for k, t0 in enumerate((6.4, 7.2, 8.0, 8.8)):
            self.at(t0)
            anims = [FadeIn(texts[k])]
            self.run(*anims, rt=0.4)
        self.at(9.56)


# ── B08 — next (6.21 s) ─────────────────────────────────────────────────────
class B08_Next(Scene):
    setup = _setup
    at = _at
    run = _run

    def construct(self):
        self.run(FadeIn(spark_line("Where it stands.")), rt=0.3)
        items = (("paths, with\nconfidence\nintervals", True), ("where arguments\ncome from", True),
                 ("the full workflow", False), ("checks against\nwritten policies", False), ("more datasets", False))
        rows = VGroup()
        top = 2.6
        for t, done in items:
            tx = serif(t, 36, INK if done else INK_SOFT)
            tx.move_to([0, top - tx.height / 2, 0]).align_to([-1.3, 0, 0], LEFT)
            b = Square(0.3).set_stroke(INK_SOFT, width=3).move_to([-1.67, tx.get_top()[1] - 0.18, 0])
            mk = tick(s=0.3).move_to(b) if done else VGroup()
            rows.add(VGroup(b, tx, mk))
            top = tx.get_bottom()[1] - 0.3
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
        t1 = serif("From Myelin\nto tracemine", 46)
        t2 = serif("map the work,\nthen automate", 40, INK_SOFT)
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 1.35, 0])
        rule = Line(LEFT * 1.7, RIGHT * 1.7, color=SPARK, stroke_width=4).next_to(title, DOWN, buff=0.25)
        mark = wordmark(0.3).move_to([0, -1.85, 0])
        handle = fit(serif("@HumanitariansAI", 42), 3.6).next_to(mark, DOWN, buff=0.35)
        self.run(FadeIn(VGroup(t1, t2, rule, mark, handle)), rt=0.6)
        self.at(OUTRO_S)
