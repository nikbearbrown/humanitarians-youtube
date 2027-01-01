"""scenes.py — Manim scenes for "Hybrid Search: Keywords Plus Meaning" (hybrid-search), Term 3 Week 1.

Same project as the Term 2 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Week13/progress-ready-to-submit/scenes.py (Week 1–13 lineage), plus `cross`/`xrow` (✗ twin of
`checkrow`) and `flow` (chip row with fixed-coordinate arrows). Week 9 checklist (B07), outline cards and chips.

Learning film: Janvi STUDIED Orama hybrid search this week; nothing here presents it as her build.
B06 code is a short illustrative snippet (3 settings, large type), labelled as such.
Per Janvi's brief: no claim that Orama runs "in the browser" or needs no API call at query time.
Every number on screen appears in inbox/term3-week01/term3-week1-video-content.md or the narration.
Passage letters in B04 are placeholders, not data. The bar strip in B03 is abstract, not values.

Channel @HumanitariansAI · humanitarians palette (brands/hai.md). Type: EB Garamond + Montserrat. Logos in plain ink.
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
#  B01_Need — student question → find the right textbook passages → AI tutor; two classic ways to search.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Need(Scene):
    BID = "B01"
    FALLBACK = 9.0

    def construct(self):
        head = sans("when a student asks", 50).move_to(UP * 2.8)
        cs, ars = flow(["question", "find the right passages", "AI tutor"], 1.2, size=42, gap=0.75)
        sub = serif("two classic ways to search", 48).move_to(DOWN * 0.75)
        two = VGroup(chip("text search", 46), chip("vector search", 46)).arrange(RIGHT, buff=1.6).move_to(DOWN * 2.0)

        self.go(FadeIn(head), Create(cs[0][0]), FadeIn(cs[0][1]), rt=0.45)
        self.cue("find", fallback=0.25)
        self.go(Create(ars[0]), Create(cs[1][0]), FadeIn(cs[1][1]), rt=0.4)
        self.cue("textbook", fallback=0.45)
        self.go(Create(ars[1]), Create(cs[2][0]), FadeIn(cs[2][1]), rt=0.4)
        self.cue("two", fallback=0.7)
        self.go(FadeIn(sub), *[Create(c[0]) for c in two], *[FadeIn(c[1]) for c in two], rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Text — text search (BM25-style): word frequency × rarity; "cell death" misses "apoptosis".
# ─────────────────────────────────────────────────────────────────────────────
class B02_Text(Scene):
    BID = "B02"
    FALLBACK = 16.0

    def construct(self):
        head = sans("text search (BM25-style)", 50).move_to(UP * 2.85)
        f = VGroup(chip("word frequency", 46, stroke=TEAL).move_to(RIGHT * -3.0 + UP * 1.65), sans("×", 56).move_to(UP * 1.65),
                   chip("rarity", 46, stroke=TEAL).move_to(RIGHT * 3.0 + UP * 1.65))
        l1 = serif("often in this passage", 42).move_to(RIGHT * -3.0 + UP * 0.85)
        l2 = serif("rare across the textbook", 42).move_to(RIGHT * 3.0 + UP * 0.85)
        fast = VGroup(tick(s=0.4), serif("fast and precise", 46)).arrange(RIGHT, buff=0.3).move_to(DOWN * 0.35)
        q = chip("query: cell death", 46).move_to(RIGHT * -3.5 + DOWN * 1.85)
        a = arrow(RIGHT * -1.0 + DOWN * 1.85, RIGHT * 0.2 + DOWN * 1.85)
        ch = VGroup(serif("a passage that only", 42), serif("says “apoptosis”", 42)).arrange(DOWN, aligned_edge=LEFT, buff=0.1
                    ).move_to(RIGHT * 0.5 + DOWN * 1.85, aligned_edge=LEFT)
        x = cross(s=0.3).move_to(RIGHT * -3.2 + DOWN * 2.95)
        miss = serif("missed", 44).next_to(x, RIGHT, buff=0.3)

        self.go(FadeIn(head), rt=0.4)
        self.cue("often", fallback=0.2)
        self.go(Create(f[0][0]), FadeIn(f[0][1]), FadeIn(l1), rt=0.4)
        self.cue("rare", fallback=0.35)
        self.go(FadeIn(f[1]), Create(f[2][0]), FadeIn(f[2][1]), FadeIn(l2), rt=0.4)
        self.cue("fast", fallback=0.5)
        self.go(Create(fast[0]), FadeIn(fast[1]), rt=0.35)
        self.cue("cell", fallback=0.68)
        self.go(Create(q[0]), FadeIn(q[1]), Create(a), FadeIn(ch), rt=0.4)
        self.cue("miss", fallback=0.8)
        self.go(Create(x), FadeIn(miss), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_Vector — text → embedding (text-embedding-3-small, 1,536 numbers); cell death ≈ apoptosis; can blur exact terms.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Vector(Scene):
    BID = "B03"
    FALLBACK = 19.0
    H = [0.55, 0.3, 0.75, 0.45, 0.2, 0.65, 0.4, 0.8, 0.25, 0.5, 0.7, 0.35, 0.6, 0.3]  # abstract strip, not data

    def construct(self):
        head = sans("vector search", 52).move_to(UP * 2.85)
        p = chip("passage", 46).move_to(RIGHT * -4.9 + UP * 1.7)
        a = arrow(RIGHT * -3.75 + UP * 1.7, RIGHT * -3.15 + UP * 1.7)
        strip = VGroup(*[Rectangle(width=0.16, height=h, fill_color=SLATE, fill_opacity=1, stroke_opacity=0)
                         for h in self.H]).arrange(RIGHT, buff=0.07).move_to(RIGHT * -1.4 + UP * 1.7)
        dots = sans("…", 46).next_to(strip, RIGHT, buff=0.15)
        n = sans("1,536 numbers", 48, TEAL).move_to(RIGHT * 3.75 + UP * 1.7)
        model = VGroup(ink_logo("openai", 0.5), serif("text-embedding-3-small", 46)).arrange(RIGHT, buff=0.3).move_to(UP * 0.6)
        space = card(6.8, 2.6, stroke=SLATE, sw=3).move_to(RIGHT * -2.5 + DOWN * 1.75)
        d1 = Dot(RIGHT * -5.3 + DOWN * 1.25, radius=0.12, color=TEAL)
        d2 = Dot(RIGHT * -5.0 + DOWN * 2.2, radius=0.12, color=TEAL)
        t1 = serif("cell death", 44).next_to(d1, RIGHT, buff=0.25)
        t2 = serif("apoptosis", 44).next_to(d2, RIGHT, buff=0.25)
        near = VGroup(serif("close in", 42), serif("meaning", 42)).arrange(DOWN, buff=0.1).move_to(RIGHT * -0.6 + DOWN * 1.75)
        blur = chip("can blur exact terms", 42).move_to(RIGHT * 3.6 + DOWN * 1.75)

        self.go(FadeIn(head), rt=0.4)
        self.cue("embedding", fallback=0.12)
        self.go(Create(p[0]), FadeIn(p[1]), Create(a), FadeIn(strip), FadeIn(dots), rt=0.5)
        self.cue("OpenAI", fallback=0.3)
        self.go(FadeIn(model), rt=0.4)
        self.cue("1536", fallback=0.42)
        self.go(FadeIn(n), rt=0.35)
        self.cue("Similar", fallback=0.58)
        self.go(Create(space), FadeIn(d1), FadeIn(t1), FadeIn(d2), FadeIn(t2), rt=0.45)
        self.cue("apoptosis", fallback=0.75)
        self.go(FadeIn(near), rt=0.35)
        self.cue("But", fallback=0.85)
        self.go(Create(blur[0]), FadeIn(blur[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_Merge — two result lists merge their scores; the passage matching both ranks top. (Short: lists at once.)
# ─────────────────────────────────────────────────────────────────────────────
class B04_Merge(Scene):
    BID = "B04"
    FALLBACK = 7.5
    COLS = [("words", ["passage A", "passage B", "passage C"], -4.5),
            ("meaning", ["passage B", "passage D", "passage E"], -1.25)]

    def construct(self):
        head = sans("hybrid search", 52).move_to(UP * 2.85)
        cols = []
        for title, items, x in self.COLS:
            g = VGroup(sans(title, 44, TEAL), *[chip(s, 42) for s in items]).arrange(DOWN, buff=0.3).move_to(RIGHT * x + DOWN * 0.15)
            cols.append(g)
        a = arrow(RIGHT * 0.45 + DOWN * 0.15, RIGHT * 1.65 + DOWN * 0.15)
        merged = VGroup(sans("merged", 44, TEAL), chip("passage B", 42, stroke=TEAL), chip("passage A", 42), chip("passage D", 42)
                        ).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.7 + DOWN * 0.15)
        top = merged[1][0].copy().set_stroke(TEAL, width=7)
        note = serif("top: matches both", 44).move_to(RIGHT * 3.7 + DOWN * 2.75)

        self.go(FadeIn(head), FadeIn(cols[0]), FadeIn(cols[1]), rt=0.45)
        self.cue("merges", fallback=0.3)
        self.go(Create(a), FadeIn(merged), rt=0.45)
        self.cue("matches", fallback=0.6)
        self.go(Create(top), FadeIn(note), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Lanes — build time: chunk → text entry + embedding · question time: search both ways → top passages → AI tutor.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Lanes(Scene):
    BID = "B05"
    FALLBACK = 16.0

    def construct(self):
        head = sans("Orama in Medhavy", 52).move_to(UP * 2.9)
        h1 = VGroup(sans("build time", 46, TEAL), serif("when the site is built", 44)).arrange(RIGHT, buff=0.4).move_to(UP * 1.95)
        c1, a1 = flow(["textbook chunk", "text entry + embedding"], 1.05, size=44, gap=1.0)
        rule = Line(LEFT * 5.6 + UP * 0.15, RIGHT * 5.6 + UP * 0.15, color=SLATE, stroke_width=2)
        h2 = sans("question time", 46, TEAL).move_to(DOWN * 0.7)
        c2, a2 = flow(["search both ways", "top passages", "AI tutor"], -1.65, size=44, gap=0.9)
        ctx = serif("as context", 44).next_to(c2[2], DOWN, buff=0.3)

        self.go(FadeIn(head), rt=0.4)
        self.cue("builds", fallback=0.1)
        self.go(FadeIn(h1), rt=0.35)
        self.cue("chunk", fallback=0.25)
        self.go(Create(c1[0][0]), FadeIn(c1[0][1]), rt=0.35)
        self.cue("entry", fallback=0.35)
        self.go(Create(a1[0]), Create(c1[1][0]), FadeIn(c1[1][1]), rt=0.4)
        self.cue("question", fallback=0.55)
        self.go(Create(rule), FadeIn(h2), rt=0.35)
        self.cue("searched", fallback=0.65)
        self.go(Create(c2[0][0]), FadeIn(c2[0][1]), rt=0.35)
        self.cue("top", fallback=0.75)
        self.go(Create(a2[0]), Create(c2[1][0]), FadeIn(c2[1][1]), rt=0.35)
        self.cue("AI", fallback=0.85)
        self.go(Create(a2[1]), Create(c2[2][0]), FadeIn(c2[2][1]), FadeIn(ctx), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06_Config — three settings (illustrative snippet, ≤ 6 lines, large type).
# ─────────────────────────────────────────────────────────────────────────────
class B06_Config(Scene):
    BID = "B06"
    FALLBACK = 7.0
    R = [(("LOCAL_ORAMA_HYBRID=1",), "→ hybrid mode", "hybrid", 1.75),
         (("LOCAL_ORAMA_VECTOR_DIM=1536",), "→ vector size 1,536", "vector", 0.35),
         (("OPENAI_EMBEDDINGS_MODEL=", "text-embedding-3-small"), "→ embedding model name", "embedding", -1.05)]

    def construct(self):
        head = sans("three settings", 52).move_to(LEFT * 2.6 + UP * 2.9)
        tag = serif("illustrative snippet", 42).move_to(RIGHT * 3.4 + UP * 2.9)
        rows = []
        for code, meaning, w, y in self.R:
            c = VGroup(*[sans(s, 40, weight="NORMAL") for s in code]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            c.move_to(RIGHT * -5.3 + UP * y, aligned_edge=UL)
            m = serif(meaning, 42, TEAL).next_to(c, DOWN, buff=0.15, aligned_edge=LEFT)
            bar = Line(RIGHT * -5.65 + UP * (y + 0.05), RIGHT * -5.65 + (m.get_bottom()[1] - 0.05) * UP, color=SLATE, stroke_width=6)
            rows.append((VGroup(bar, c, m), w))

        self.go(FadeIn(head), FadeIn(tag), rt=0.4)
        for (g, w), fb in zip(rows, (0.15, 0.45, 0.7)):
            self.cue(w, fallback=fb)
            self.go(Create(g[0]), FadeIn(g[1]), FadeIn(g[2]), rt=0.3)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07_Tradeoff — ✓ no external search service · ✗ rebuild when content changes · ✗ whole index loaded at once.
# ─────────────────────────────────────────────────────────────────────────────
class B07_Tradeoff(Scene):
    BID = "B07"
    FALLBACK = 14.0

    def construct(self):
        head = sans("the trade-off", 52).move_to(UP * 2.85)
        r1 = checkrow("no external search service", None, 1.85, xl=-4.9, ls=44)
        r2 = xrow("rebuild when content changes", 0.95)
        r3 = xrow("whole index loaded at once", 0.05)
        c1 = card(4.4, 1.5, stroke=TEAL, sw=4).move_to(RIGHT * -3.55 + DOWN * 1.85)
        t1 = VGroup(serif("one textbook", 46), tick(s=0.42)).arrange(RIGHT, buff=0.35).move_to(c1)
        c2 = card(6.8, 1.5, stroke=SLATE, sw=4).move_to(RIGHT * 2.25 + DOWN * 1.85)
        t2 = VGroup(serif("millions of documents", 42), cross(s=0.2)).arrange(RIGHT, buff=0.3).move_to(c2)

        self.go(FadeIn(head), rt=0.4)
        self.cue("external", fallback=0.12)
        self.go(FadeIn(r1[1]), Create(r1[0]), rt=0.35)
        self.cue("rebuilt", fallback=0.3)
        self.go(FadeIn(r2[1]), Create(r2[0]), rt=0.35)
        self.cue("whole", fallback=0.5)
        self.go(FadeIn(r3[1]), Create(r3[0]), rt=0.35)
        self.cue("fits", fallback=0.7)
        self.go(Create(c1), FadeIn(t1[0]), Create(t1[1]), rt=0.4)
        self.cue("wouldn't", fallback=0.85)
        self.go(Create(c2), FadeIn(t2[0]), Create(t2[1]), rt=0.4)
        self.finish()
