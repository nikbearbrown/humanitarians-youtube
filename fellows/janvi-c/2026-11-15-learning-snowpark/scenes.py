"""scenes.py — Manim scenes for "Snowpark: Python Where the Data Lives" (snowpark), Term 3 Week 3.

Same project as the Term 2 / Term 3 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Week13/progress-ready-to-submit/scenes.py; `flow_row` (Term 3 Week 1 `flow`), chips, outline cards, Week 9 checkrow.

Learning film: Janvi STUDIED Snowpark this week. The Snowflake pipeline in B06 is an idea, labelled "idea studied, not built".
B03 code is a 4-line illustrative excerpt of the source's example, labelled "illustrative snippet" — not Janvi's code.
No Snowflake logo (no new third-party logos) → text. Python, pandas and Supabase marks from the library, in plain ink.
Every number on screen appears in inbox/term3-week03/term3-week3-video-content.md or the narration.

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




def flow_row(items, y, size=42, gap=0.8, stroke=SLATE):
    """Row of serif chips joined by fixed-coordinate arrows, centred on x = 0 (Term 3 Week 1 `flow`)."""
    cs = [chip(t, size, stroke=stroke) for t in items]
    total = sum(c.width for c in cs) + gap * (len(cs) - 1)
    x = -total / 2
    ars = []
    for k, c in enumerate(cs):
        c.move_to(RIGHT * (x + c.width / 2) + UP * y)
        if k:
            ars.append(arrow(RIGHT * (x - gap + 0.1) + UP * y, RIGHT * (x - 0.1) + UP * y))
        x += c.width + gap
    return cs, ars


# ─────────────────────────────────────────────────────────────────────────────
#  B01_Pull — warehouse → pull with SQL → your machine (pandas) → push back; at scale, transfer = bottleneck.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Pull(Scene):
    BID = "B01"
    FALLBACK = 14.0

    def construct(self):
        head = sans("the usual way", 54).move_to(UP * 2.85)
        wh = card(3.6, 2.2, stroke=SLATE, sw=4).move_to(RIGHT * -4.0 + UP * 0.8)
        wt = sans("warehouse", 38).move_to(wh)
        lp = card(3.6, 2.2, stroke=SLATE, sw=4).move_to(RIGHT * 4.0 + UP * 0.8)
        lt = serif("your machine", 44).move_to(lp).shift(UP * 0.45)
        pd = VGroup(ink_logo("pandas", 0.5), serif("pandas", 44)).arrange(RIGHT, buff=0.2).move_to(lp).shift(DOWN * 0.45)
        a1 = arrow(LEFT * 2.0 + UP * 1.35, RIGHT * 2.0 + UP * 1.35)
        l1 = serif("pull with SQL", 42).move_to(UP * 1.9)
        a2 = arrow(RIGHT * 2.0 + UP * 0.25, LEFT * 2.0 + UP * 0.25)
        l2 = serif("push results back", 42).move_to(DOWN * 0.3)
        b1 = Arrow(LEFT * 2.0 + UP * 1.35, RIGHT * 2.0 + UP * 1.35, buff=0, color=CRIMSON, stroke_width=14, max_stroke_width_to_length_ratio=20)
        b2 = Arrow(RIGHT * 2.0 + UP * 0.25, LEFT * 2.0 + UP * 0.25, buff=0, color=CRIMSON, stroke_width=14, max_stroke_width_to_length_ratio=20)
        bn = sans("bottleneck", 56).move_to(DOWN * 1.6)
        sub = serif("at scale, moving the data", 46).move_to(DOWN * 2.55)

        self.go(FadeIn(head), rt=0.35)
        self.cue("pull", fallback=0.15)
        self.go(Create(wh), FadeIn(wt), Create(a1), FadeIn(l1), rt=0.4)
        self.cue("machine", fallback=0.3)
        self.go(Create(lp), FadeIn(lt), rt=0.35)
        self.cue("pandas", fallback=0.42)
        self.go(FadeIn(pd), rt=0.3)
        self.cue("push", fallback=0.55)
        self.go(Create(a2), FadeIn(l2), rt=0.35)
        self.cue("scale", fallback=0.72)
        self.go(Transform(a1, b1), Transform(a2, b2), FadeIn(bn), FadeIn(sub), rt=0.6)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Inside — the Python code moves INSIDE Snowflake; the data stays put; results stay there.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Inside(Scene):
    BID = "B02"
    FALLBACK = 8.0

    def construct(self):
        box = card(11.0, 4.0, stroke=TEAL, sw=5).move_to(DOWN * 0.75)
        bl = sans("inside Snowflake", 46, TEAL).move_to(RIGHT * -2.3 + UP * 0.5)
        data = VGroup(*[Rectangle(width=2.2, height=0.45, stroke_color=SLATE, stroke_width=4) for _ in range(3)]).arrange(DOWN, buff=0.08).move_to(RIGHT * -2.9 + DOWN * 0.9)
        dl = serif("the data stays put", 42).move_to(RIGHT * -2.9 + DOWN * 2.2)
        code = VGroup(ink_logo("python", 0.55), serif("Python code", 46)).arrange(RIGHT, buff=0.25)
        cb = RoundedRectangle(width=code.width + 0.5, height=1.0, corner_radius=0.16, stroke_color=SLATE, stroke_width=4).move_to(code)
        cg = VGroup(cb, code).move_to(RIGHT * 3.3 + UP * 2.7)
        res = chip("results stay here", 44, stroke=TEAL).move_to(RIGHT * 2.6 + DOWN * 2.1)

        self.go(Create(box), FadeIn(bl), *[Create(d) for d in data], FadeIn(dl), FadeIn(cg), rt=0.5)
        self.cue("runs", fallback=0.3)
        self.go(cg.animate.move_to(RIGHT * 2.6 + DOWN * 0.55), rt=0.7)
        self.cue("results", fallback=0.75)
        self.go(Create(res[0]), FadeIn(res[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_Lazy — illustrative snippet; each line adds a step to a query plan; runs only at .show().
# ─────────────────────────────────────────────────────────────────────────────
class B03_Lazy(Scene):
    BID = "B03"
    FALLBACK = 16.0
    CODE = ['df = session.table("keywords")', '    .filter(...)', '    .select(...)', '    .show()']

    def construct(self):
        head = sans("lazy DataFrames", 52).move_to(RIGHT * -2.6 + UP * 2.85)
        tag = serif("illustrative snippet", 42).move_to(RIGHT * 3.4 + UP * 2.85)
        code = [sans(s, 40, weight="NORMAL").move_to(RIGHT * -5.5 + UP * (1.85 - k * 0.8), aligned_edge=LEFT) for k, s in enumerate(self.CODE)]
        bar = Line(RIGHT * -5.8 + UP * 2.2, RIGHT * -5.8 + DOWN * 0.75, color=SLATE, stroke_width=6)
        ph = sans("query plan", 44, TEAL).move_to(RIGHT * 3.4 + UP * 1.05)
        steps = [chip(s, 44).move_to(RIGHT * 3.4 + UP * y) for s, y in (("+ filter", 0.2), ("+ select", -0.7))]
        run = chip("show · collect · write → optimizer runs the whole plan", 42, stroke=TEAL).move_to(DOWN * 2.3)

        self.go(FadeIn(head), FadeIn(tag), Create(bar), FadeIn(code[0]), rt=0.45)
        self.cue("filter", fallback=0.3)
        self.go(FadeIn(code[1]), FadeIn(ph), Create(steps[0][0]), FadeIn(steps[0][1]), rt=0.35)
        self.cue("select", fallback=0.38)
        self.go(FadeIn(code[2]), Create(steps[1][0]), FadeIn(steps[1][1]), rt=0.35)
        self.cue("show", fallback=0.6)
        self.go(FadeIn(code[3]), rt=0.3)
        self.cue("optimizer", fallback=0.82)
        self.go(Create(run[0]), FadeIn(run[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_UDF — your Python function, called from SQL.
# ─────────────────────────────────────────────────────────────────────────────
class B04_UDF(Scene):
    BID = "B04"
    FALLBACK = 6.5

    def construct(self):
        head = VGroup(sans("UDF", 60, TEAL), serif("user-defined function", 50)).arrange(RIGHT, buff=0.45).move_to(UP * 2.6)
        q = chip("SQL query", 48).move_to(RIGHT * -3.8 + UP * 0.6)
        a = arrow(RIGHT * -2.2 + UP * 0.6, RIGHT * -0.9 + UP * 0.6)
        fn = VGroup(ink_logo("python", 0.55), serif("your Python function", 48)).arrange(RIGHT, buff=0.25)
        fb = RoundedRectangle(width=fn.width + 0.5, height=1.05, corner_radius=0.16, stroke_color=TEAL, stroke_width=5).move_to(fn)
        fg = VGroup(fb, fn).move_to(RIGHT * 2.45 + UP * 0.6)
        foot = serif("custom logic, run as part of the query", 48).move_to(DOWN * 1.6)

        self.go(FadeIn(head), Create(q[0]), FadeIn(q[1]), rt=0.45)
        self.cue("custom", fallback=0.35)
        self.go(Create(a), Create(fb), FadeIn(fn), rt=0.4)
        self.cue("part", fallback=0.7)
        self.go(FadeIn(foot), Create(under(foot)), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Sproc — a multi-step workflow (a whole pipeline stage), run inside Snowflake.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Sproc(Scene):
    BID = "B05"
    FALLBACK = 8.0

    def construct(self):
        head = sans("stored procedure", 56).move_to(UP * 2.8)
        sub = serif("a multi-step workflow", 48).move_to(UP * 1.95)
        box = card(11.0, 3.4, stroke=TEAL, sw=5).move_to(DOWN * 0.95)
        cs, ars = flow_row(["step", "step", "step"], -0.55, size=48, gap=1.1)
        bl = serif("a whole pipeline stage, run inside Snowflake", 46).move_to(DOWN * 1.95)

        self.go(FadeIn(head), rt=0.35)
        self.cue("multi", fallback=0.2)
        self.go(FadeIn(sub), *[Create(c[0]) for c in cs], *[FadeIn(c[1]) for c in cs], *[Create(x) for x in ars], rt=0.5)
        self.cue("pipeline", fallback=0.5)
        self.go(Create(box), FadeIn(bl), rt=0.45)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06_Idea — today: Supabase → outside LLM APIs → Supabase · idea: Snowflake → stored procedure → Snowflake.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Idea(Scene):
    BID = "B06"
    FALLBACK = 16.0

    def construct(self):
        t1 = VGroup(sans("today", 46), ink_logo("supabase", 0.45)).arrange(RIGHT, buff=0.3).move_to(UP * 2.75)
        r1, a1 = flow_row(["Supabase", "outside LLM APIs", "Supabase"], 1.8, size=44)
        t2 = sans("an idea", 46, TEAL).move_to(UP * 0.55)
        r2, a2 = flow_row(["Snowflake", "stored procedure", "Snowflake"], -0.4, size=44, stroke=TEAL)
        st = chip("idea studied, not built", 48).move_to(DOWN * 2.2)

        self.cue("reads", fallback=0.05)
        self.go(FadeIn(t1), *[Create(c[0]) for c in r1], *[FadeIn(c[1]) for c in r1], *[Create(x) for x in a1], rt=0.5)
        self.cue("principle", fallback=0.42)
        self.go(FadeIn(t2), *[Create(c[0]) for c in r2], *[FadeIn(c[1]) for c in r2], *[Create(x) for x in a2], rt=0.5)
        self.cue("studied", fallback=0.85)
        self.go(Create(st[0]), FadeIn(st[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07_WhenNot — small data (~10,000 keywords) → a plain script is simpler; worth it when transfer is the bottleneck or governance/audit.
# ─────────────────────────────────────────────────────────────────────────────
class B07_WhenNot(Scene):
    BID = "B07"
    FALLBACK = 14.0

    def construct(self):
        head = sans("when not to bother", 52).move_to(UP * 2.85)
        c1 = chip("small data: our ~10,000 keywords", 46).move_to(UP * 1.75)
        a = arrow(UP * 1.15, UP * 0.6)
        c2 = chip("a plain Python script is simpler", 46, stroke=TEAL).move_to(UP * 0.0)
        wt = sans("worth it when", 46, TEAL).move_to(DOWN * 1.05)
        r1 = checkrow("moving data is the bottleneck", None, -1.85, xl=-4.4, ls=42)
        r2 = checkrow("you need governance and audit", None, -2.65, xl=-4.4, ls=42)

        self.go(FadeIn(head), rt=0.35)
        self.cue("small", fallback=0.1)
        self.go(Create(c1[0]), FadeIn(c1[1]), rt=0.35)
        self.cue("plain", fallback=0.35)
        self.go(Create(a), Create(c2[0]), FadeIn(c2[1]), rt=0.35)
        self.cue("pays", fallback=0.55)
        self.go(FadeIn(wt), FadeIn(r1[1]), Create(r1[0]), rt=0.35)
        self.cue("governance", fallback=0.8)
        self.go(FadeIn(r2[1]), Create(r2[0]), rt=0.35)
        self.finish()
