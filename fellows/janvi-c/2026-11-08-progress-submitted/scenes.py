"""scenes.py — Manim scenes for "Submitted to JBI" (submitted), Term 3 Week 2.

Same project as the Term 2 / Term 3 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Week13/progress-ready-to-submit/scenes.py; envelope + stamp (B01), teal outline cards (B02, B03, B05, B06),
Week 9 checkrow (B06), Term 3 Week 1 "next" layout (B05).

Every number on screen appears in inbox/term3-week02/term3-week2-video-content.md or Janvi's pre-approved narration.
Only Professor Brown, Professor Gultepe and Jash Shah are ever named. Elsevier and Northeastern: no library logo → text.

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
#  B01_Submitted — Elsevier's editorial system → manuscript number JBI-26-4650.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Submitted(Scene):
    BID = "B01"
    FALLBACK = 10.4

    def construct(self):
        head = sans("submitted", 58).move_to(UP * 2.8)
        c1 = card(11.2, 1.6, stroke=SLATE, sw=4).move_to(UP * 1.25)
        env = envelope(1.0, 0.66)
        t1 = VGroup(env, sans("Elsevier's editorial system", 42)).arrange(RIGHT, buff=0.45).move_to(c1)
        a = arrow(UP * 0.35, DOWN * 0.45)
        lab = serif("manuscript number", 46).move_to(DOWN * 0.95)
        st = stamp("JBI-26-4650", 6.4, color=TEAL, size=60, angle=-4).move_to(DOWN * 2.3)

        self.go(FadeIn(head), rt=0.4)
        self.cue("Elsevier", fallback=0.3)
        self.go(Create(c1), Create(env), FadeIn(t1[1]), rt=0.45)
        self.cue("received", fallback=0.6)
        self.go(Create(a), FadeIn(lab), rt=0.35)
        self.cue("manuscript", fallback=0.75)
        self.go(Create(st[0]), FadeIn(st[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Upload — eight uploads, ticked in two columns (Week 9 checkrow).
# ─────────────────────────────────────────────────────────────────────────────
class B02_Upload(Scene):
    BID = "B02"
    FALLBACK = 12.3
    ITEMS = [("manuscript", "manuscript"), ("8 figures", "eight"), ("supplementary materials", "supplementary"),
             ("data workbook", "data"), ("graphical abstract", "graphical"), ("Statement of Significance", "Statement"),
             ("cover letter", "cover"), ("author metadata", "metadata")]

    def construct(self):
        head = sans("uploaded", 54).move_to(UP * 2.85)
        rows = []
        for k, (t, w) in enumerate(self.ITEMS):
            b = card(5.6, 1.2, stroke=TEAL, sw=4).move_to(RIGHT * (-2.95 if k < 4 else 2.95) + UP * (1.8 - (k % 4) * 1.32))
            parts = {"supplementary materials": ("supplementary", "materials"), "Statement of Significance": ("Statement of", "Significance")}.get(t, (t,))
            txt = VGroup(*[serif(x, 42 if len(parts) > 1 else 46) for x in parts]).arrange(DOWN, buff=0.04).move_to(b)
            rows.append((VGroup(b, txt), w))
        fbs = (0.1, 0.18, 0.28, 0.4, 0.52, 0.64, 0.78, 0.86)

        self.go(FadeIn(head), rt=0.3)
        for (r, w), fb in zip(rows, fbs):
            self.cue(w, fallback=fb)
            self.go(Create(r[0]), FadeIn(r[1]), rt=0.3)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_NoFee — no publication fee, under Northeastern's agreement. (6.1 s: at once.)
# ─────────────────────────────────────────────────────────────────────────────
class B03_NoFee(Scene):
    BID = "B03"
    FALLBACK = 6.1

    def construct(self):
        head = sans("publication fee", 54).move_to(UP * 2.6)
        c = card(10.4, 2.0, stroke=TEAL, sw=5).move_to(UP * 0.6)
        t = VGroup(sans("no publication fee", 60), tick(s=0.5)).arrange(RIGHT, buff=0.5).move_to(c)
        sub = VGroup(serif("under Northeastern's agreement", 48), serif("with the publisher", 48)).arrange(DOWN, buff=0.15).move_to(DOWN * 1.75)

        self.go(FadeIn(head), Create(c), FadeIn(t[0]), rt=0.5)
        self.cue("Northeastern", fallback=0.55)
        self.go(FadeIn(sub), Create(t[1]), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_Review — drafts and revisions collapse into one Submit button; status: in review. (7.0 s)
# ─────────────────────────────────────────────────────────────────────────────
class B04_Review(Scene):
    BID = "B04"
    FALLBACK = 7.0

    def construct(self):
        head = VGroup(sans("13 weeks", 56), serif("of drafting and revision", 48)).arrange(RIGHT, buff=0.35, aligned_edge=DOWN).move_to(UP * 2.75)
        pages = VGroup(*[Rectangle(width=1.1, height=1.45, stroke_color=SLATE, stroke_width=4, fill_opacity=0)
                         for _ in range(7)]).arrange(RIGHT, buff=0.38).move_to(UP * 0.7)
        btn = RoundedRectangle(width=4.6, height=1.5, corner_radius=0.3, stroke_color=TEAL, stroke_width=6, fill_opacity=0).move_to(UP * 0.7)
        bt = sans("Submit", 60).move_to(btn)
        status = VGroup(serif("status:", 50), sans("in review", 54, TEAL)).arrange(RIGHT, buff=0.35).move_to(DOWN * 1.7)

        self.go(FadeIn(head), *[Create(p) for p in pages], rt=0.5)
        self.cue("one", fallback=0.4)
        self.go(ReplacementTransform(pages, btn), rt=0.6)
        self.go(FadeIn(bt), rt=0.25)
        self.cue("journal's", fallback=0.75)
        self.go(FadeIn(status), Create(under(status[1])), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Next — next: studying Snowflake's architecture → this week's learning video (Week 1 B06 layout).
# ─────────────────────────────────────────────────────────────────────────────
class B05_Next(Scene):
    BID = "B05"
    FALLBACK = 8.6

    def construct(self):
        head = sans("next", 56, TEAL).move_to(UP * 2.8)
        c1 = card(10.6, 2.3, stroke=TEAL, sw=4).move_to(UP * 0.85)
        t1 = VGroup(sans("Snowflake's architecture", 48), serif("studying the data side of my role", 46)).arrange(DOWN, buff=0.25).move_to(c1)
        a = arrow(DOWN * 0.4, DOWN * 1.25)
        c2 = card(8.4, 1.35, stroke=SLATE, sw=4).move_to(DOWN * 2.0)
        t2 = serif("this week's learning video", 48).move_to(c2)

        self.go(FadeIn(head), rt=0.3)
        self.cue("data", fallback=0.3)
        self.go(Create(c1), FadeIn(t1), rt=0.45)
        self.cue("learning", fallback=0.85)
        self.go(Create(a), Create(c2), FadeIn(t2), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06_Agree — a submission is a stack of files; every one agrees: same numbers, names, figures.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Agree(Scene):
    BID = "B06"
    FALLBACK = 9.0
    FILES = ["manuscript", "figures", "data workbook", "cover letter"]

    def construct(self):
        head = sans("every file has to agree", 52).move_to(UP * 2.85)
        files = []
        for k, f in enumerate(self.FILES):
            b = card(5.0, 0.85, stroke=SLATE, sw=3).move_to(RIGHT * -3.3 + UP * (1.55 - k * 1.05))
            files.append(VGroup(b, serif(f, 42).move_to(b)))
        br = VMobject(stroke_color=TEAL, stroke_width=6).set_points_as_corners(
            [RIGHT * -0.65 + UP * 1.95, RIGHT * -0.35 + UP * 1.95, RIGHT * -0.35 + DOWN * 1.98, RIGHT * -0.65 + DOWN * 1.98])
        same = [checkrow(t, None, y, xl=0.75, ls=44) for t, y in (("same numbers", 1.05), ("same names", 0.0), ("same figures", -1.05))]

        self.go(FadeIn(head), rt=0.35)
        self.cue("stack", fallback=0.15)
        self.go(*[Create(f[0]) for f in files], *[FadeIn(f[1]) for f in files], rt=0.5)
        self.cue("agree", fallback=0.45)
        self.go(Create(br), rt=0.3)
        for r, w, fb in zip(same, ("numbers", "names", "figures"), (0.65, 0.72, 0.8)):
            self.cue(w, fallback=fb)
            self.go(FadeIn(r[1]), Create(r[0]), rt=0.25)
        self.finish()
