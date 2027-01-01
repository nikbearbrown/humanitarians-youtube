"""scenes.py — Manim scenes for "A Good Paper, the Wrong Journal" (wrong-journal), Term 3 Week 3.

Same project as the Term 2 / Term 3 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Week13/progress-ready-to-submit/scenes.py; stamp (B01), chips and outline cards, Term 3 "next" layout (B05).

Every number on screen appears in inbox/term3-week03/term3-week3-video-content.md or Janvi's pre-approved narration.
Only Professor Brown, Professor Gultepe and Jash Shah are ever named. JBI / ACM: no library logo → text.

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




# ─────────────────────────────────────────────────────────────────────────────
#  B01_Desk — JBI-26-4650: desk rejection, before peer review.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Desk(Scene):
    BID = "B01"
    FALLBACK = 13.4

    def construct(self):
        head = serif("Journal of Biomedical Informatics", 50).move_to(UP * 2.8)
        ms = chip("JBI-26-4650", 52).move_to(UP * 1.45)
        st = stamp("desk rejection", 7.2, color=CRIMSON, size=60, angle=-5).move_to(DOWN * 0.35)
        note = serif("the editor decided before peer review", 48).move_to(DOWN * 2.3)

        self.go(FadeIn(head), rt=0.4)
        self.cue("rejected", fallback=0.15)
        self.go(Create(ms[0]), FadeIn(ms[1]), rt=0.4)
        self.cue("desk", fallback=0.55)
        self.go(Create(st[0]), FadeIn(st[1]), rt=0.4)
        self.cue("before", fallback=0.8)
        self.go(FadeIn(note), Create(under(note)), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Scope — outside scope: methodology too general; a computing method, not specifically biomedical informatics.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Scope(Scene):
    BID = "B02"
    FALLBACK = 9.6

    def construct(self):
        head = sans("the reason: scope", 54).move_to(UP * 2.8)
        c = card(10.4, 1.3, stroke=SLATE, sw=4).move_to(UP * 1.45)
        n = serif("editor: the methodology is too general", 46).move_to(c)
        c1 = chip("a computing method", 48, stroke=TEAL).move_to(DOWN * 0.15)
        mid = serif("not specifically", 44).move_to(DOWN * 1.2)
        c2 = chip("a biomedical informatics advance", 46).move_to(DOWN * 2.25)

        self.go(FadeIn(head), rt=0.35)
        self.cue("editor", fallback=0.25)
        self.go(Create(c), FadeIn(n), rt=0.4)
        self.cue("computing", fallback=0.6)
        self.go(Create(c1[0]), FadeIn(c1[1]), rt=0.35)
        self.cue("specifically", fallback=0.75)
        self.go(FadeIn(mid), Create(c2[0]), FadeIn(c2[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_Split — core contribution (ensemble verification method) | application (cancer textbook glossary).
# ─────────────────────────────────────────────────────────────────────────────
class B03_Split(Scene):
    BID = "B03"
    FALLBACK = 14.3

    def construct(self):
        head = sans("looking back: fair", 54).move_to(UP * 2.8)
        l = card(5.85, 2.9, stroke=TEAL, sw=5).move_to(RIGHT * -3.0 + UP * 0.5)
        lt = VGroup(sans("core contribution", 40, TEAL), serif("ensemble", 48), serif("verification method", 46)).arrange(DOWN, buff=0.15).move_to(l)
        r = card(5.85, 2.9, stroke=SLATE, sw=4).move_to(RIGHT * 3.0 + UP * 0.5)
        rt_ = VGroup(sans("application", 40), serif("cancer textbook", 48), serif("glossary", 48)).arrange(DOWN, buff=0.15).move_to(r)
        foot = serif("a good paper for the wrong journal", 50).move_to(DOWN * 2.2)

        self.go(FadeIn(head), rt=0.35)
        self.cue("core", fallback=0.2)
        self.go(Create(l), FadeIn(lt), rt=0.4)
        self.cue("cancer", fallback=0.4)
        self.go(Create(r), FadeIn(rt_), rt=0.4)
        self.cue("wrong", fallback=0.65)
        self.go(FadeIn(foot), Create(under(foot)), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_Target — shared with the team → Professor Gultepe proposes ACM Transactions on Computing for Healthcare → researching requirements.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Target(Scene):
    BID = "B04"
    FALLBACK = 11.2

    def construct(self):
        c0 = chip("shared with the team", 48).move_to(UP * 2.65)
        a1 = arrow(UP * 2.05, UP * 1.6)
        c = card(10.8, 2.5, stroke=TEAL, sw=5).move_to(UP * 0.25)
        t = VGroup(serif("Professor Gultepe proposed", 46), sans("ACM Transactions on", 46), sans("Computing for Healthcare", 46)).arrange(DOWN, buff=0.15).move_to(c)
        a2 = arrow(DOWN * 1.1, DOWN * 1.65)
        c2 = chip("researching its requirements", 48).move_to(DOWN * 2.3)

        self.cue("shared", fallback=0.05)
        self.go(Create(c0[0]), FadeIn(c0[1]), rt=0.4)
        self.cue("Professor", fallback=0.3)
        self.go(Create(a1), Create(c), FadeIn(t), rt=0.45)
        self.cue("researching", fallback=0.8)
        self.go(Create(a2), Create(c2[0]), FadeIn(c2[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Next — studied: Snowpark for Python → this week's learning video.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Next(Scene):
    BID = "B05"
    FALLBACK = 6.6

    def construct(self):
        head = sans("also this week", 52, TEAL).move_to(UP * 2.8)
        c1 = card(10.6, 2.3, stroke=TEAL, sw=4).move_to(UP * 0.85)
        t1 = VGroup(sans("Snowpark for Python", 50), serif("Python running inside Snowflake", 46)).arrange(DOWN, buff=0.25).move_to(c1)
        a = arrow(DOWN * 0.4, DOWN * 1.25)
        c2 = card(8.4, 1.35, stroke=SLATE, sw=4).move_to(DOWN * 2.0)
        t2 = serif("this week's learning video", 48).move_to(c2)

        self.go(FadeIn(head), Create(c1), FadeIn(t1), rt=0.5)
        self.cue("learning", fallback=0.75)
        self.go(Create(a), Create(c2), FadeIn(t2), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06_Fit — scope ≠ quality; a scope rejection is information about fit. (5.0 s: at once.)
# ─────────────────────────────────────────────────────────────────────────────
class B06_Fit(Scene):
    BID = "B06"
    FALLBACK = 5.0

    def construct(self):
        row = VGroup(sans("scope", 64), serif("≠", 72), sans("quality", 64)).arrange(RIGHT, buff=0.6).move_to(UP * 1.4)
        sub = serif("a rejection on scope is", 50).move_to(DOWN * 0.5)
        fit = sans("information about fit", 58, TEAL).move_to(DOWN * 1.6)

        self.go(FadeIn(row), FadeIn(sub), rt=0.5)
        self.cue("information", fallback=0.6)
        self.go(FadeIn(fit), Create(under(fit)), rt=0.35)
        self.finish()
