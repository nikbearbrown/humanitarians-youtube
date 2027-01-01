"""scenes.py — Manim scenes for "Why Snowflake Separates Storage and Compute" (snowflake-architecture), Term 3 Week 2.

Same project as the Term 2 / Term 3 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Week13/progress-ready-to-submit/scenes.py; outline cards and chips; `dial` (new: half-circle gauge).

Learning film: Janvi STUDIED Snowflake this week; nothing here presents it as her build or her account.
Micro-partitions shown as ~50–500 MB BEFORE compression (Janvi's brief corrects the source's "compressed").
No Snowflake logo (prompt: no new third-party logos) → text. Supabase and PostgreSQL marks from the library, in plain ink.
Every number on screen appears in inbox/term3-week02/term3-week2-video-content.md or the narration.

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




def dial(label, x, y, r=0.85):
    """Half-circle gauge + needle (needle starts pointing left = low)."""
    arc = Arc(radius=r, start_angle=0, angle=PI, color=SLATE, stroke_width=6).move_arc_center_to(RIGHT * x + UP * y)
    needle = Line(RIGHT * x + UP * y, RIGHT * (x - r * 0.8) + UP * y, color=TEAL, stroke_width=7)
    needle._qc_intentional = True
    hub = Dot(RIGHT * x + UP * y, radius=0.09, color=TEAL)
    lab = serif(label, 44).move_to(RIGHT * x + UP * (y - 0.55))
    return VGroup(arc, needle, hub, lab)


# ─────────────────────────────────────────────────────────────────────────────
#  B01_Layers — three independent layers: cloud services · virtual warehouses · storage.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Layers(Scene):
    BID = "B01"
    FALLBACK = 8.0
    L = [("cloud services", "services", 1.45), ("virtual warehouses", "warehouses", 0.0), ("storage", "storage", -1.45)]

    def construct(self):
        head = sans("three independent layers", 52).move_to(UP * 2.85)
        rows = []
        for t, w, y in self.L:
            b = card(10.6, 1.15, stroke=TEAL, sw=4).move_to(UP * y)
            rows.append((VGroup(b, sans(t, 50).move_to(b)), w))

        self.go(FadeIn(head), rt=0.4)
        for (g, w), fb in zip(rows, (0.4, 0.6, 0.8)):
            self.cue(w, fallback=fb)
            self.go(Create(g[0]), FadeIn(g[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Brain — cloud services, the brain: login · access control · query optimization · metadata.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Brain(Scene):
    BID = "B02"
    FALLBACK = 6.5

    def construct(self):
        top = card(10.6, 1.3, stroke=TEAL, sw=5).move_to(UP * 2.1)
        tt = VGroup(sans("cloud services", 50), serif("the brain", 48)).arrange(RIGHT, buff=0.5).move_to(top)
        cs = [chip(t, 48) for t in ("login", "access control", "query optimization", "metadata")]
        for c, (x, y) in zip(cs, ((-2.95, 0.15), (2.95, 0.15), (-2.95, -1.55), (2.95, -1.55))):
            c.move_to(RIGHT * x + UP * y)

        self.go(Create(top), FadeIn(tt), rt=0.45)
        self.cue("login", fallback=0.35)
        self.go(Create(cs[0][0]), FadeIn(cs[0][1]), rt=0.3)
        self.cue("access", fallback=0.48)
        self.go(Create(cs[1][0]), FadeIn(cs[1][1]), rt=0.3)
        self.cue("query", fallback=0.62)
        self.go(*[Create(c[0]) for c in cs[2:]], *[FadeIn(c[1]) for c in cs[2:]], rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_Warehouses — compute clusters of different sizes; start · stop · resize; two teams side by side.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Warehouses(Scene):
    BID = "B03"
    FALLBACK = 15.0

    def construct(self):
        head = VGroup(sans("virtual warehouses", 50), serif("the compute", 48)).arrange(RIGHT, buff=0.45).move_to(UP * 2.85)
        boxes = VGroup(*[Square(side_length=s, stroke_color=SLATE, stroke_width=5, fill_opacity=0) for s in (0.8, 1.25, 1.75)]
                       ).arrange(RIGHT, buff=0.5, aligned_edge=DOWN).move_to(RIGHT * -2.9 + UP * 0.95)
        ctrl = VGroup(*[chip(t, 46) for t in ("start", "stop", "resize")]).arrange(RIGHT, buff=0.35).move_to(RIGHT * 2.95 + UP * 0.95)
        lanes = []
        for k, t in enumerate(("heavy queries", "loading jobs")):
            x = -2.95 if k == 0 else 2.95
            b = card(5.5, 1.7, stroke=TEAL, sw=4).move_to(RIGHT * x + DOWN * 1.75)
            lab = sans(t, 44).move_to(RIGHT * x + DOWN * 1.4)
            track = Line(RIGHT * (x - 2.2) + DOWN * 2.15, RIGHT * (x + 2.2) + DOWN * 2.15, color=SLATE, stroke_width=3)
            bar = Rectangle(width=0.02, height=0.22, fill_color=TEAL, fill_opacity=1, stroke_opacity=0).move_to(RIGHT * (x - 2.2) + DOWN * 2.15, aligned_edge=LEFT)
            lanes.append((b, lab, track, bar, x))

        self.go(FadeIn(head), rt=0.4)
        self.cue("several", fallback=0.3)
        self.go(*[Create(b) for b in boxes], rt=0.5)
        self.cue("start", fallback=0.45)
        self.go(*[Create(c[0]) for c in ctrl], *[FadeIn(c[1]) for c in ctrl], rt=0.4)
        self.go(boxes[0].animate.scale(1.25, about_edge=DOWN), rt=0.4)
        self.cue("team's", fallback=0.65)
        self.go(*[Create(l[0]) for l in lanes], *[FadeIn(l[1]) for l in lanes], *[Create(l[2]) for l in lanes],
                *[FadeIn(l[3]) for l in lanes], rt=0.4)
        self.go(*[l[3].animate.stretch_to_fit_width(4.4).move_to(RIGHT * (l[4] - 2.2) + DOWN * 2.15, aligned_edge=LEFT) for l in lanes], rt=1.2)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_Partitions — micro-partitions: compressed, columnar, immutable, ~50–500 MB before compression;
#  min · max per column lets a query skip partitions that can't match.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Partitions(Scene):
    BID = "B04"
    FALLBACK = 21.0

    def construct(self):
        head = VGroup(sans("storage", 52), serif("cloud object storage", 46)).arrange(RIGHT, buff=0.45).move_to(UP * 2.85)
        cells = VGroup(*[Rectangle(width=0.9, height=0.55, stroke_color=SLATE, stroke_width=4, fill_opacity=0) for _ in range(20)]
                       ).arrange_in_grid(rows=4, cols=5, buff=0.15).move_to(RIGHT * -3.2 + UP * 0.7)
        glab = serif("micro-partitions", 46).move_to(RIGHT * -3.2 + DOWN * 1.2)
        props = VGroup(*[serif(t, 46) for t in ("compressed", "columnar", "immutable")]).arrange(DOWN, aligned_edge=LEFT, buff=0.15
                       ).move_to(RIGHT * 0.9 + UP * 1.35, aligned_edge=LEFT)
        size = VGroup(sans("~50–500 MB", 50, TEAL), serif("before compression", 44)).arrange(DOWN, aligned_edge=LEFT, buff=0.15
                      ).move_to(RIGHT * 0.9 + DOWN * 0.45, aligned_edge=LEFT)
        mm = chip("min · max per column", 44, stroke=TEAL).move_to(RIGHT * -3.3 + DOWN * 2.35)
        q = chip("skip what can't match", 44).move_to(RIGHT * 3.3 + DOWN * 2.35)
        skip = [cells[i] for i in (0, 1, 3, 5, 7, 8, 10, 13, 14, 16, 18, 19)]

        self.go(FadeIn(head), rt=0.4)
        self.cue("split", fallback=0.12)
        self.go(*[Create(c) for c in cells], FadeIn(glab), rt=0.6)
        self.cue("compressed", fallback=0.28)
        self.go(FadeIn(props), rt=0.4)
        self.cue("50", fallback=0.4)
        self.go(FadeIn(size), rt=0.4)
        self.cue("minimum", fallback=0.65)
        self.go(cells[11].animate.set_stroke(TEAL, width=8), Create(mm[0]), FadeIn(mm[1]), rt=0.4)
        self.cue("skip", fallback=0.85)
        self.go(*[c.animate.set_stroke(opacity=0.45) for c in skip], Create(q[0]), FadeIn(q[1]), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Dials — traditional: storage + compute grow together · Snowflake: two separate dials.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Dials(Scene):
    BID = "B05"
    FALLBACK = 11.0

    def construct(self):
        lc = card(5.5, 3.9, stroke=SLATE, sw=4).move_to(RIGHT * -2.95 + UP * 0.55)
        lt = sans("traditional", 46).move_to(RIGHT * -2.95 + UP * 2.05)
        box = chip("storage + compute", 44).move_to(RIGHT * -2.95 + UP * 0.9)
        up = arrow(RIGHT * -2.95 + DOWN * 0.65, RIGHT * -2.95 + UP * 0.35)
        gt = serif("grow together", 44).move_to(RIGHT * -2.95 + DOWN * 1.05)
        rc = card(5.5, 3.9, stroke=TEAL, sw=4).move_to(RIGHT * 2.95 + UP * 0.55)
        rt_ = sans("Snowflake", 46).move_to(RIGHT * 2.95 + UP * 2.05)
        d1 = dial("storage", 1.75, 0.35)
        d2 = dial("compute", 4.15, 0.35)
        foot = serif("a terabyte stored · compute only when you query", 44).move_to(DOWN * 2.35)

        self.go(Create(lc), FadeIn(lt), rt=0.4)
        self.cue("traditional", fallback=0.05)
        self.go(Create(box[0]), FadeIn(box[1]), rt=0.35)
        self.cue("together", fallback=0.3)
        self.go(FadeIn(gt), rt=0.3)
        self.go(Create(up), rt=0.3)
        self.cue("separately", fallback=0.45)
        self.go(Create(rc), FadeIn(rt_), FadeIn(d1), FadeIn(d2), rt=0.45)
        self.cue("terabyte", fallback=0.6)
        self.go(Rotate(d1[1], angle=-PI * 0.75, about_point=d1[2].get_center()), FadeIn(foot), rt=0.5)
        self.cue("query", fallback=0.85)
        self.go(Rotate(d2[1], angle=-PI * 0.75, about_point=d2[2].get_center()), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06_Features — from immutable partitions: Time Travel (90 days on Enterprise, UNDROP) · zero-copy clone.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Features(Scene):
    BID = "B06"
    FALLBACK = 18.0

    def construct(self):
        head = serif("two features from immutable partitions", 48).move_to(UP * 2.85)
        lc = card(5.6, 4.3, stroke=TEAL, sw=4).move_to(RIGHT * -2.95 + DOWN * 0.3)
        lt = sans("Time Travel", 48).move_to(RIGHT * -2.95 + UP * 1.3)
        l1 = serif("query the past", 44).move_to(RIGHT * -2.95 + UP * 0.4)
        l2 = VGroup(sans("up to 90 days", 46, TEAL), serif("on Enterprise", 44)).arrange(DOWN, buff=0.1).move_to(RIGHT * -2.95 + DOWN * 0.75)
        l3 = serif("UNDROP a table", 44).move_to(RIGHT * -2.95 + DOWN * 1.9)
        rc = card(5.6, 4.3, stroke=TEAL, sw=4).move_to(RIGHT * 2.95 + DOWN * 0.3)
        rt_ = sans("zero-copy clone", 44).move_to(RIGHT * 2.95 + UP * 1.3)
        r1 = serif("instant copy", 44).move_to(RIGHT * 2.95 + UP * 0.4)
        sq = VGroup(*[Square(side_length=0.5, stroke_color=SLATE, stroke_width=4) for _ in range(3)]).arrange(RIGHT, buff=0.15).move_to(RIGHT * 2.95 + DOWN * 0.55)
        r2 = VGroup(serif("shares partitions until", 42), serif("either side changes", 42)).arrange(DOWN, buff=0.08).move_to(RIGHT * 2.95 + DOWN * 1.65)

        self.go(FadeIn(head), rt=0.4)
        self.cue("Time", fallback=0.2)
        self.go(Create(lc), FadeIn(lt), FadeIn(l1), rt=0.4)
        self.cue("90", fallback=0.35)
        self.go(FadeIn(l2), rt=0.35)
        self.cue("undrop", fallback=0.5)
        self.go(FadeIn(l3), rt=0.35)
        self.cue("Zero", fallback=0.68)
        self.go(Create(rc), FadeIn(rt_), FadeIn(r1), rt=0.4)
        self.cue("shares", fallback=0.8)
        self.go(*[Create(s) for s in sq], FadeIn(r2), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07_WhenNot — small data + simple queries → an ordinary database is enough; our ~10,000 keywords: Supabase (Postgres).
# ─────────────────────────────────────────────────────────────────────────────
class B07_WhenNot(Scene):
    BID = "B07"
    FALLBACK = 11.0

    def construct(self):
        head = sans("when it isn't worth it", 52).move_to(UP * 2.85)
        c1 = chip("small data + simple queries", 48).move_to(UP * 1.5)
        a = arrow(UP * 0.85, UP * 0.2)
        c2 = chip("an ordinary database is enough", 48, stroke=TEAL).move_to(DOWN * 0.45)
        ours = card(10.0, 1.75, stroke=SLATE, sw=4).move_to(DOWN * 2.15)
        lg = VGroup(ink_logo("supabase", 0.7), ink_logo("postgresql", 0.7)).arrange(RIGHT, buff=0.3)
        ot = VGroup(serif("our ~10,000 keywords:", 44), serif("Supabase (Postgres)", 44)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        row = VGroup(lg, ot).arrange(RIGHT, buff=0.4).move_to(ours)

        self.go(FadeIn(head), rt=0.4)
        self.cue("small", fallback=0.2)
        self.go(Create(c1[0]), FadeIn(c1[1]), rt=0.35)
        self.cue("doesn't", fallback=0.35)
        self.go(Create(a), Create(c2[0]), FadeIn(c2[1]), rt=0.35)
        self.cue("Our", fallback=0.6)
        self.go(Create(ours), FadeIn(row), rt=0.45)
        self.finish()
