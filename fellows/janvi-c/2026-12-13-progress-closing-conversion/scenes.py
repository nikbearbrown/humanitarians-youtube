"""scenes.py — Manim scenes for "Closing the Conversion" (closing-conversion), Term 3 Week 7.

Same project as the Term 2 / Term 3 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Term3/Week6/learning-snowflake-cortex/scenes.py (itself from Week 13 + Term 3 Week 1 `flow`/`cross`).

Progress film: the ACM conversion nearing completion, compliance documentation, weekly videos, LangGraph studied.
No ACM logo in the library and no new third-party logos (Snowflake, dbt, Orama…) → text. No numbers on screen.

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
# ─────────────────────────────────────────────────────────────────────────────
#  B01_Nearly — ACM conversion: nearly complete (bar, no number) · final layout adjustments → verification pass.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Nearly(Scene):
    BID = "B01"
    FALLBACK = 8.9

    def construct(self):
        head = sans("ACM conversion", 56).move_to(UP * 2.65)
        track = RoundedRectangle(width=10.4, height=0.8, corner_radius=0.12, stroke_color=SLATE, stroke_width=4, fill_opacity=0).move_to(UP * 1.35)
        fill = Rectangle(width=9.3, height=0.56, fill_color=TEAL, fill_opacity=1, stroke_opacity=0).move_to(track.get_left() + RIGHT * (0.12 + 4.65) + UP * 0)
        lab = serif("nearly complete", 54, TEAL).move_to(UP * 0.2)
        cs, ar = flow(["final layout adjustments", "verification pass"], -1.6, size=46, gap=0.9)

        self.go(FadeIn(head), Create(track), rt=0.4)
        self.go(GrowFromEdge(fill, LEFT), FadeIn(lab), rt=0.6)
        self.cue("layout", fallback=0.45)
        self.go(Create(cs[0][0]), FadeIn(cs[0][1]), rt=0.35)
        self.cue("verification", fallback=0.65)
        self.go(Create(ar[0]), Create(cs[1][0]), FadeIn(cs[1][1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Docs — compliance documentation · weekly videos for every Term 3 week, including this one.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Docs(Scene):
    BID = "B02"
    FALLBACK = 7.0

    def construct(self):
        c1 = card(11.0, 1.9, stroke=SLATE, sw=4).move_to(UP * 1.35)
        t1 = VGroup(sans("compliance documentation", 48), serif("prepared this week", 48)).arrange(DOWN, buff=0.2).move_to(c1)
        c2 = card(11.0, 1.9, stroke=TEAL, sw=4).move_to(DOWN * 1.15)
        t2 = VGroup(sans("weekly videos", 48, TEAL), serif("for every Term 3 week, including this one", 46)).arrange(DOWN, buff=0.2).move_to(c2)

        self.cue("compliance", fallback=0.15)
        self.go(Create(c1), FadeIn(t1), rt=0.4)
        self.cue("weekly", fallback=0.5)
        self.go(Create(c2), FadeIn(t2), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_Next — studied: LangGraph, multi-agent AI workflows → this week's learning video.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Next(Scene):
    BID = "B03"
    FALLBACK = 6.9

    def construct(self):
        head = sans("also this week", 52, TEAL).move_to(UP * 2.75)
        c1 = card(11.0, 2.1, stroke=TEAL, sw=4).move_to(UP * 0.85)
        t1 = VGroup(sans("LangGraph", 56), serif("a framework for multi-agent AI workflows", 46)).arrange(DOWN, buff=0.22).move_to(c1)
        a = arrow(DOWN * 0.4, DOWN * 1.1)
        c2 = card(8.4, 1.2, stroke=SLATE, sw=4).move_to(DOWN * 1.85)
        t2 = serif("this week's learning video", 52).move_to(c2)

        self.go(FadeIn(head), Create(c1), FadeIn(t1), rt=0.5)
        self.cue("That", fallback=0.7)
        self.go(Create(a), Create(c2), FadeIn(t2), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_Term — the paper: submitted → desk rejection → new journal (ACM) → conversion;
#             studied alongside: Orama · Snowflake · Snowpark · dbt · RAG · Cortex · LangGraph (weeks 1–7 in order).
# ─────────────────────────────────────────────────────────────────────────────
class B04_Term(Scene):
    BID = "B04"
    FALLBACK = 14.8
    STEPS = ("submitted", "desk rejection", "new journal (ACM)", "conversion")
    STUDY = (("Orama", 1.55, 1.9), ("Snowflake", 4.55, 1.9), ("Snowpark", 1.55, 0.6), ("dbt", 4.55, 0.6),
             ("RAG", 1.55, -0.7), ("Cortex", 4.55, -0.7), ("LangGraph", 3.05, -2.0))

    def construct(self):
        xl = -3.3
        h1 = sans("the paper", 48).move_to(RIGHT * xl + UP * 2.9)
        ys = (1.9, 0.6, -0.7, -2.0)
        steps = [chip(s, 44, stroke=TEAL if k == 3 else SLATE).move_to(RIGHT * xl + UP * y) for k, (s, y) in enumerate(zip(self.STEPS, ys))]
        arrs = [arrow(RIGHT * xl + UP * (ys[k] - 0.43), RIGHT * xl + UP * (ys[k + 1] + 0.43)) for k in range(3)]
        div = Line(UP * 2.9 + RIGHT * 0.05, DOWN * 2.5 + RIGHT * 0.05, color=SLATE, stroke_width=3)
        h2 = serif("studied alongside", 50, TEAL).move_to(RIGHT * 3.05 + UP * 2.9)
        study = [chip(s, 44, stroke=TEAL if s == "LangGraph" else SLATE).move_to(RIGHT * x + UP * y) for s, x, y in self.STUDY]

        self.go(FadeIn(h1), rt=0.3)
        for k, w in enumerate(("submission", "desk", "journal", "conversion")):
            self.cue(w, fallback=0.08 + 0.1 * k)
            self.go(*([Create(arrs[k - 1])] if k else []), Create(steps[k][0]), FadeIn(steps[k][1]), rt=0.3)
        self.cue("Alongside", fallback=0.55)
        self.go(Create(div), FadeIn(h2), rt=0.3)
        self.cue("pieces", fallback=0.68)
        self.go(*[Create(c[0]) for c in study], *[FadeIn(c[1]) for c in study], rt=0.5)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Lesson — when a project changes direction, name what stayed the same: the findings never changed; only the venue did.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Lesson(Scene):
    BID = "B05"
    FALLBACK = 8.5

    def construct(self):
        h1 = serif("when a project changes direction,", 50).move_to(UP * 2.75)
        h2 = sans("name what stayed the same", 48, TEAL).move_to(UP * 1.85)
        c = card(11.0, 2.6, stroke=SLATE, sw=4).move_to(DOWN * 0.75)
        l1 = serif("the findings never changed.", 58).move_to(DOWN * 0.25)
        tk = tick(s=0.5).next_to(l1, LEFT, buff=0.35)
        l2 = serif("only the venue did.", 54, TEAL).move_to(DOWN * 1.3)

        self.go(FadeIn(h1), rt=0.35)
        self.cue("name", fallback=0.2)
        self.go(FadeIn(h2), rt=0.35)
        self.cue("findings", fallback=0.6)
        self.go(Create(c), FadeIn(l1), Create(tk), rt=0.4)
        self.cue("Only", fallback=0.82)
        self.go(FadeIn(l2), Create(under(l2)), rt=0.3)
        self.finish()
