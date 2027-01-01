"""scenes.py — Manim scenes for "LangGraph: Loops and Agents" (langgraph), Term 3 Week 7.

Same project as the Term 2 / Term 3 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Term3/Week6/learning-snowflake-cortex/scenes.py (itself from Week 13 + Term 3 Week 1 `flow`/`cross`);
new this week: `pause_icon`, `elbow` (fixed-coordinate return arrow).

Learning film: Janvi STUDIED LangGraph this week; nothing LangGraph-based was built. B06 is a design idea for Medhavy,
labelled "design idea, not built" (today: a single model + Orama search). No code, no numbers on screen.
No LangGraph, LangChain or Orama logo (no new third-party logos) → text.

Channel @HumanitariansAI · humanitarians palette (brands/hai.md). Type: EB Garamond + Montserrat.
"""
from manim import *
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOGOS = HERE / "assets" / "logos"

# ── palette (humanitarians tokens) ──────────────────────────────────────────
CREAM = "#F3EBDD"
INK = "#2F2A26"
TEAL = "#1F4E5F"
CRIMSON = "#E4572E"
SLATE = "#29335C"
GOLD = "#F3A712"
SAGE = "#A8C686"
WHITE = "#FFFFFF"
MUTED = "#6B625A"

SERIF = "EB Garamond"
SANS = "Montserrat"


def beat_seconds(bid, fallback):
    """Measured narration length for a beat (the master clock)."""
    try:
        return float(json.loads((HERE / "mp3" / "timings.json").read_text())[bid])
    except Exception:
        return fallback


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def word_frac(bid, word, nth=1, fallback=0.5):
    """Fraction of the beat at which the nth spoken word starting with `word` begins."""
    try:
        d = json.loads((HERE / "mp3" / "words.json").read_text())
        fps = d.get("fps", 24)
        total = beat_seconds(bid, 0) * fps
        hits = [w for w in d["beats"][bid] if _norm(w["text"]).startswith(_norm(word))]
        return min(0.97, hits[nth - 1]["startFrame"] / total)
    except Exception:
        return fallback


def serif(s, size=36, color=INK, sliceable=False, **kw):
    """sliceable=True disables ligatures so glyph i == char i (needed only for span())."""
    # typeset at 3x and scale down: Pango's glyph positioning rounds badly at small sizes
    return Text(s, font=SERIF, font_size=size * 3, color=color, disable_ligatures=sliceable,
                **kw).scale(1 / 3)


def sans(s, size=28, color=INK, weight="BOLD", **kw):
    return Text(s, font=SANS, font_size=size * 3, color=color, weight=weight, **kw).scale(1 / 3)


def span(t, line, word):
    """Glyphs of `word` inside Text `t` built from `line` (ligatures disabled)."""
    i = line.index(word)
    return t[i:i + len(word)]


def logo(name, height):
    m = SVGMobject(str(LOGOS / f"{name}.svg"))
    m.set(height=height)
    m.set_stroke(opacity=0)
    return m


def strike(mob, color=CRIMSON, width=6):
    ln = Line(mob.get_left() + LEFT * 0.04, mob.get_right() + RIGHT * 0.04,
              color=color, stroke_width=width)
    ln._qc_intentional = True
    return ln


def highlight(mob, color=GOLD, opacity=0.55):
    r = Rectangle(width=mob.width + 0.12, height=mob.height + 0.14,
                  fill_color=color, fill_opacity=opacity, stroke_opacity=0)
    r.move_to(mob)
    return r


def card(w, h, stroke=SLATE, sw=2.5):
    """Outline card on the cream ground (no fill: keeps the frame's ink dark, GATE V)."""
    return RoundedRectangle(width=w, height=h, corner_radius=0.18, fill_opacity=0,
                            stroke_color=stroke, stroke_width=sw)


def chip(label, size=30, stroke=SLATE):
    t = serif(label, size)
    box = RoundedRectangle(width=t.width + 0.45, height=t.height + 0.32,
                           corner_radius=0.16, fill_opacity=0,
                           stroke_color=stroke, stroke_width=2.5)
    t.move_to(box)
    return VGroup(box, t)


def tick(color=TEAL, s=0.32):
    """A drawn check mark (no glyph, so no font fallback)."""
    return VMobject(stroke_color=color, stroke_width=6).set_points_as_corners(
        [LEFT * s * 0.5 + UP * s * 0.05, DOWN * s * 0.4 + LEFT * s * 0.1, RIGHT * s * 0.6 + UP * s * 0.5])


class Beat(Scene):
    """Clocked scene: events land at fractions of the measured beat length."""
    BID = "B00"
    FALLBACK = 20.0

    def boot(self):
        """Clock + ground + HAI corner bug (LOGO LAW). Lazy: runs on first use."""
        if getattr(self, "_booted", False):
            return
        self._booted = True
        self.camera.background_color = CREAM
        self.D = beat_seconds(self.BID, self.FALLBACK)
        self.t = 0.0
        bug = logo("humanitarians", 0.32)
        bug.set_fill(INK, opacity=0.45)
        bug.move_to(RIGHT * 6.0 + DOWN * 3.18)
        self.add(bug)

    def at(self, frac):
        self.boot()
        target = frac * self.D
        if target - self.t > 1 / 24:
            self.wait(target - self.t)
            self.t = target

    def cue(self, word, nth=1, fallback=0.5):
        """Wait until the nth spoken word starting with `word`."""
        self.at(word_frac(self.BID, word, nth, fallback))

    def go(self, *anims, rt=0.8):
        self.boot()
        self.play(*anims, run_time=rt)
        self.t += rt

    def finish(self):
        self.boot()
        if self.D - self.t > 1 / 24:
            self.wait(self.D - self.t)
            self.t = self.D


# run.sh discovers scenes only when declared with the literal base "Scene", so every beat
# scene below is declared `(Scene)`; the name is rebound to the clocked Beat base here.
Scene = Beat


def counter(target, fmt, size, color, pos, tracker, start=0):
    """Text counter that runs start → target as `tracker` goes 0 → 1."""
    def build():
        v = start + tracker.get_value() * (target - start)
        return sans(fmt(v), size, color).move_to(pos)
    return always_redraw(build)


def arrow(a, b, color=SLATE):
    """Fixed-coordinate arrow (GATE A stub-safe)."""
    return Arrow(a, b, buff=0, color=color, stroke_width=4)


def lines(texts, size=36, color=INK, buff=0.08):
    return VGroup(*[serif(t, size, color) for t in texts]).arrange(DOWN, aligned_edge=LEFT, buff=buff)


def ink_logo(name, h):
    return logo(name, h).set_fill(INK, opacity=1)


def under(t):
    """Teal underline (Week 4: replaces multi-line gold highlights, GATE V contrast)."""
    return Line(t.get_corner(DL) + DOWN * 0.08, t.get_corner(DR) + DOWN * 0.08, color=TEAL, stroke_width=5)




def vbar(pct, K, x0, y, color, h=0.6):
    """Horizontal bar from the axis at x0 (Week 7 B02 queue bars)."""
    b = Rectangle(width=max(pct * K, 0.02), height=h, fill_color=color, fill_opacity=1, stroke_opacity=0)
    return b.move_to(RIGHT * x0 + UP * y, aligned_edge=LEFT)


def checkrow(label, value, y, xl=-5.0, xv=-1.4, ls=34, vs=34):
    """Tick + sans label + serif value on one row (consistency checklist)."""
    t = tick(s=0.34).move_to(RIGHT * (xl - 0.55) + UP * y)
    l = sans(label, ls).move_to(RIGHT * xl + UP * y, aligned_edge=LEFT)
    v = serif(value, vs).move_to(RIGHT * xv + UP * y, aligned_edge=LEFT) if value else VGroup()
    return VGroup(t, l, v)


def stamp(text, w, color=CRIMSON, size=42, angle=-6):
    """Rotated outline stamp (Week 9 learning B01)."""
    s = VGroup(RoundedRectangle(width=w, height=1.0, corner_radius=0.12, stroke_color=color, stroke_width=5),
               sans(text, size))
    s[1].move_to(s[0])
    return s.rotate(angle * DEGREES)


# Week 9–10 GATE T lesson: in dense cards keep serif ≥ 42 and sans ≥ 40; never strike serif text.


def envelope(w=0.95, h=0.62, color=SLATE):
    return VGroup(Rectangle(width=w, height=h, stroke_color=color, stroke_width=3, fill_opacity=0),
                  VMobject(stroke_color=color, stroke_width=3).set_points_as_corners(
                      [LEFT * w / 2 + UP * h / 2, DOWN * h * 0.08, RIGHT * w / 2 + UP * h / 2]))




def cross(color=CRIMSON, s=0.3):
    """A drawn ✗ (no glyph): two strokes, marked intentional for the curve-strict audit."""
    a = Line(UL * s, DR * s, color=color, stroke_width=6)
    b = Line(UR * s, DL * s, color=color, stroke_width=6)
    a._qc_intentional = True
    b._qc_intentional = True
    return VGroup(a, b)


def xrow(label, y, xl=-4.9, ls=44):
    """Cross + sans label on one row (the ✗ twin of checkrow)."""
    c = cross(s=0.2).move_to(RIGHT * (xl - 0.55) + UP * y)
    l = sans(label, ls).move_to(RIGHT * xl + UP * y, aligned_edge=LEFT)
    return VGroup(c, l)


def flow(items, y, size=42, gap=0.9, stroke=SLATE, sans_=False):
    """Row of chips joined by fixed-coordinate arrows, centred on x = 0."""
    chips_ = [chip(t, size, stroke=stroke) if not sans_ else VGroup() for t in items]
    widths = [c.width for c in chips_]
    total = sum(widths) + gap * (len(items) - 1)
    x = -total / 2
    arrows = []
    for k, c in enumerate(chips_):
        c.move_to(RIGHT * (x + widths[k] / 2) + UP * y)
        if k:
            arrows.append(arrow(RIGHT * (x - gap + 0.12) + UP * y, RIGHT * (x - 0.12) + UP * y))
        x += widths[k] + gap
    return chips_, arrows



# ─────────────────────────────────────────────────────────────────────────────
#  B01_TwoWays — usually: extract → outside API → load back; Cortex: SQL calls the model inside Snowflake.
# ─────────────────────────────────────────────────────────────────────────────
def pause_icon(h=0.7, color=SLATE):
    """Two drawn bars (no glyph): the pause sign."""
    return VGroup(*[Rectangle(width=h * 0.28, height=h, fill_color=color, fill_opacity=1, stroke_opacity=0).shift(RIGHT * dx * h)
                    for dx in (-0.25, 0.25)])


def elbow(pts, color=SLATE):
    """Polyline whose last leg is an arrow (fixed coordinates; GATE A stub-safe)."""
    legs = VGroup(*[Line(pts[k], pts[k + 1], color=color, stroke_width=4) for k in range(len(pts) - 2)])
    return VGroup(legs, Arrow(pts[-2], pts[-1], buff=0, color=color, stroke_width=4))


# ─────────────────────────────────────────────────────────────────────────────
#  B01_Chain — a chain: A → B → C; a loop: answer → something missing → search again → back to answer.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Chain(Scene):
    BID = "B01"
    FALLBACK = 12.0

    def construct(self):
        h1 = sans("a chain", 50).move_to(RIGHT * -4.4 + UP * 2.4)
        c1, a1 = flow(["A", "B", "C"], 2.4, size=52, gap=1.2)
        for g in (*c1, *a1):
            g.shift(RIGHT * 1.2)
        h2 = sans("a real workflow loops back", 50, TEAL).move_to(UP * 0.75)
        c2, a2 = flow(["answer", "something missing", "search again"], -0.65, size=42, gap=0.8, stroke=TEAL)
        # fixed coordinates (measured: chip centres x −4.63 / 4.06, bottoms y −0.94 / −1.10) — GATE A stub can't read positions
        back = elbow([RIGHT * 4.06 + DOWN * 1.18, RIGHT * 4.06 + DOWN * 2.3,
                      LEFT * 4.63 + DOWN * 2.3, LEFT * 4.63 + DOWN * 1.02], color=TEAL)

        self.go(FadeIn(h1), rt=0.3)
        for k, w in enumerate(("A", "B", "C")):
            self.cue(w, nth={"A": 3, "B": 1, "C": 2}[w], fallback=0.12 + 0.07 * k)
            self.go(*([Create(a1[k - 1])] if k else []), Create(c1[k][0]), FadeIn(c1[k][1]), rt=0.25)
        self.cue("Real", fallback=0.45)
        self.go(FadeIn(h2), rt=0.3)
        for k, w in enumerate(("answer", "notice", "search")):
            self.cue(w, fallback=0.58 + 0.1 * k)
            self.go(*([Create(a2[k - 1])] if k else []), Create(c2[k][0]), FadeIn(c2[k][1]), rt=0.3)
        self.cue("then", nth=3, fallback=0.88)
        self.go(Create(back), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Graph — nodes are functions around one shared state; edges decide what runs next.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Graph(Scene):
    BID = "B02"
    FALLBACK = 8.5

    def construct(self):
        head = sans("the workflow as a graph", 50).move_to(UP * 2.9)
        nodes = [chip(s, 46).move_to(p) for s, p in (("retrieve", LEFT * 4.2 + UP * 1.1), ("generate", RIGHT * 4.2 + UP * 1.1), ("check quality", DOWN * 2.5))]
        nl = serif("node = a function", 42).move_to(LEFT * 4.0 + DOWN * 0.75)
        st = card(2.8, 1.1, stroke=TEAL, sw=5).move_to(DOWN * 0.35)
        stt = sans("state", 50, TEAL).move_to(st)
        links = [DashedLine(a, b, color=TEAL, stroke_width=3) for a, b in
                 ((LEFT * 3.2 + UP * 0.65, LEFT * 1.45 + DOWN * 0.1), (RIGHT * 3.2 + UP * 0.65, RIGHT * 1.45 + DOWN * 0.1), (DOWN * 2.05, DOWN * 0.95))]
        e1 = arrow(LEFT * 2.75 + UP * 1.1, RIGHT * 2.75 + UP * 1.1)
        e2 = arrow(RIGHT * 4.2 + UP * 0.65, RIGHT * 2.0 + DOWN * 2.2)
        el = serif("edges decide what runs next", 42).move_to(UP * 1.8)

        self.go(FadeIn(head), rt=0.35)
        self.cue("node", fallback=0.35)
        self.go(*[Create(n[0]) for n in nodes], *[FadeIn(n[1]) for n in nodes], FadeIn(nl), rt=0.4)
        self.cue("share", fallback=0.55)
        self.go(Create(st), FadeIn(stt), *[Create(l) for l in links], rt=0.4)
        self.cue("edges", fallback=0.75)
        self.go(Create(e1), Create(e2), FadeIn(el), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_Cond — conditional edges: check quality → "good" → END · "retry" → back to retrieve.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Cond(Scene):
    BID = "B03"
    FALLBACK = 10.0

    def construct(self):
        head = sans("conditional edges", 52).move_to(UP * 2.85)
        row, ar = flow(["retrieve", "generate", "check quality"], 1.3, size=46, gap=1.0)
        # fixed coordinates (measured: check quality x 3.34, left edge 1.50; retrieve x −4.07; chip bottoms y 0.82)
        qx, xr, rx = 3.34, 2.0, -4.07
        end = chip("END", 46, stroke=TEAL).move_to(RIGHT * qx + DOWN * 1.0)
        good = arrow(RIGHT * qx + UP * 0.75, RIGHT * qx + DOWN * 0.55, color=TEAL)
        gl = serif("good", 46, TEAL).move_to(RIGHT * (qx + 0.75) + UP * 0.15)
        retry = elbow([RIGHT * xr + UP * 0.75, RIGHT * xr + DOWN * 2.45, RIGHT * rx + DOWN * 2.45, RIGHT * rx + UP * 0.75])
        rl = serif("retry: back to retrieval", 46).move_to(RIGHT * ((xr + rx) / 2) + DOWN * 1.95)

        self.go(FadeIn(head), rt=0.3)
        self.cue("output", fallback=0.2)
        self.go(*[Create(c[0]) for c in row], *[FadeIn(c[1]) for c in row], *[Create(a) for a in ar], rt=0.45)
        self.cue("quality", fallback=0.55)
        self.go(Create(good), FadeIn(gl), Create(end[0]), FadeIn(end[1]), rt=0.35)
        self.cue("back", fallback=0.75)
        self.go(Create(retry), FadeIn(rl), rt=0.45)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_Human — the graph pauses at "human review" (before an approval or a quality gate), then continues.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Human(Scene):
    BID = "B04"
    FALLBACK = 7.5

    def construct(self):
        head = sans("pause for a human", 52).move_to(UP * 2.85)
        row, ar = flow(["generate", "human review", "continue"], 0.9, size=48, gap=1.1)
        hr = row[1]
        pi = pause_icon(0.6).next_to(hr, UP, buff=0.3)
        w = serif("the graph waits here", 44, TEAL).next_to(hr, DOWN, buff=0.35)
        why = serif("before an approval or a quality gate", 48).move_to(DOWN * 1.9)
        tk = tick(s=0.45).next_to(row[2], UP, buff=0.3)

        self.go(FadeIn(head), Create(row[0][0]), FadeIn(row[0][1]), rt=0.35)
        self.cue("human", fallback=0.2)
        self.go(Create(ar[0]), Create(hr[0]), FadeIn(hr[1]), FadeIn(pi), FadeIn(w), rt=0.4)
        self.cue("approval", fallback=0.5)
        self.go(FadeIn(why), Create(under(why)), rt=0.35)
        self.cue("continue", fallback=0.75)
        self.go(Create(ar[1]), Create(row[2][0]), FadeIn(row[2][1]), Create(tk), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Super — a supervisor routes each request to a specialist with its own tools and prompt.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Super(Scene):
    BID = "B05"
    FALLBACK = 7.0

    def construct(self):
        req = chip("request", 46).move_to(LEFT * 4.4 + UP * 2.3)
        sup = chip("supervisor", 48, stroke=TEAL).move_to(UP * 2.3)
        a0 = arrow(LEFT * 3.0 + UP * 2.3, LEFT * 1.55 + UP * 2.3)
        xs = (-3.9, 0.0, 3.9)
        cards = [card(3.5, 2.3, stroke=SLATE, sw=4).move_to(RIGHT * x + DOWN * 1.0) for x in xs]
        txt = [VGroup(sans("specialist", 40), serif("own tools", 42), serif("own prompt", 42)).arrange(DOWN, buff=0.15).move_to(c) for c in cards]
        routes = [arrow(UP * 1.8 + RIGHT * x * 0.12, UP * 0.2 + RIGHT * x * 0.9, color=TEAL) for x in xs]

        self.go(Create(req[0]), FadeIn(req[1]), rt=0.3)
        self.cue("supervisor", fallback=0.3)
        self.go(Create(a0), Create(sup[0]), FadeIn(sup[1]), rt=0.35)
        self.cue("routes", fallback=0.45)
        self.go(*[Create(r) for r in routes], *[Create(c) for c in cards], *[FadeIn(t[0]) for t in txt], rt=0.4)
        self.cue("tools", fallback=0.75)
        self.go(*[FadeIn(t[1:]) for t in txt], rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06_Medhavy — design idea, not built: definition question → definition agent (keyword data) ·
#                content question → retrieval agent (textbook) · every question → analytics log; today: single model + Orama search.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Medhavy(Scene):
    BID = "B06"
    FALLBACK = 20.0
    ROWS = (("definition question", "definition agent", "our keyword data", 1.55),
            ("content question", "retrieval agent", "the textbook", 0.15),
            ("every question", "analytics log", "for professors", -1.25))

    def construct(self):
        head = serif("Medhavy: one sketch", 50).move_to(LEFT * 3.2 + UP * 2.9)
        tag = VGroup(RoundedRectangle(width=5.35, height=0.95, corner_radius=0.12, stroke_color=SLATE, stroke_width=5),
                     serif("design idea, not built", 44)).move_to(RIGHT * 3.15 + UP * 2.9)
        rows = []
        for q, ag, sub, y in self.ROWS:
            qt = serif(q, 44).move_to(RIGHT * -1.0 + UP * y, aligned_edge=RIGHT)
            a = arrow(RIGHT * -0.75 + UP * y, RIGHT * 0.15 + UP * y)
            at = sans(ag, 40, TEAL).move_to(RIGHT * 0.45 + UP * (y + 0.22), aligned_edge=LEFT)
            st = serif(sub, 42).move_to(RIGHT * 0.45 + UP * (y - 0.38), aligned_edge=LEFT)
            rows.append(VGroup(qt, a, at, st))
        today = card(10.6, 0.95, stroke=SLATE, sw=4).move_to(DOWN * 2.6)
        tt = serif("today: a single model + Orama search", 46).move_to(today)

        self.go(FadeIn(head), rt=0.35)
        for (q, *_), r, w in zip(self.ROWS, rows, ("definition", "content", "every")):
            self.cue(w, fallback=0.2)
            self.go(FadeIn(r[0]), Create(r[1]), FadeIn(r[2]), FadeIn(r[3]), rt=0.4)
        self.cue("Today", fallback=0.68)
        self.go(Create(today), FadeIn(tt), rt=0.35)
        self.cue("design", fallback=0.85)
        self.go(Create(tag[0]), FadeIn(tag[1]), rt=0.3)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07_WhenNot — when NOT: straight-line workflow → a simple chain; every loop and agent adds failure points.
# ─────────────────────────────────────────────────────────────────────────────
class B07_WhenNot(Scene):
    BID = "B07"
    FALLBACK = 11.5

    def construct(self):
        head = sans("when not to use it", 52).move_to(UP * 2.85)
        c1 = card(11.0, 2.3, stroke=TEAL, sw=4).move_to(UP * 0.85)
        l1, a1 = flow(["straight-line workflow", "a simple chain"], 1.25, size=46, gap=1.0, stroke=TEAL)
        s1 = serif("easier to build, test and debug", 44).move_to(UP * 0.2)
        c2 = card(11.4, 1.5, stroke=SLATE, sw=4).move_to(DOWN * 1.65)
        x = cross(s=0.22).move_to(LEFT * 4.85 + DOWN * 1.65)
        t2 = serif("every loop and agent adds failure points", 43).move_to(RIGHT * 0.35 + DOWN * 1.65)

        self.go(FadeIn(head), rt=0.3)
        self.cue("straight", fallback=0.2)
        self.go(Create(c1), *[Create(c[0]) for c in l1], *[FadeIn(c[1]) for c in l1], Create(a1[0]), rt=0.4)
        self.cue("easier", fallback=0.45)
        self.go(FadeIn(s1), rt=0.3)
        self.cue("Every", fallback=0.7)
        self.go(Create(c2), Create(x), FadeIn(t2), rt=0.4)
        self.finish()
