"""scenes.py — Manim scenes for "How RAG Finds the Right Page" (how-rag-works), Term 3 Week 5.

Same project as the Term 2 / Term 3 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Week13/progress-ready-to-submit/scenes.py; `flow`/`cross` and the embedding strip from Term 3 Week 1 (hybrid search).

Learning film: Janvi STUDIED RAG this week; nothing on screen implies it was built.
B02 is an "illustrative sketch": no cosine values are shown (the source's 0.92 / 0.45 / 0.05 are illustrative, not measurements).
No LangChain or Pinecone logo (no new third-party logos) → text; the OpenAI mark from the library in plain ink. No code on screen.
Every number on screen (1,536) appears in inbox/term3-week05/term3-week5-video-content.md and the narration.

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
#  B01_Embed — "apoptosis" → vector [ … 1,536 numbers … ] (text-embedding-3-small); similar meaning → similar vectors.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Embed(Scene):
    BID = "B01"
    FALLBACK = 14.1
    H = [0.55, 0.3, 0.75, 0.45, 0.2, 0.65, 0.4, 0.8, 0.25, 0.5, 0.7, 0.35, 0.6, 0.3]  # abstract strip, not data

    def construct(self):
        head = sans("an embedding", 52).move_to(UP * 2.85)
        p = chip("apoptosis", 48).move_to(RIGHT * -4.6 + UP * 1.6)
        a = arrow(RIGHT * -3.1 + UP * 1.6, RIGHT * -2.4 + UP * 1.6)
        strip = VGroup(*[Rectangle(width=0.16, height=h, fill_color=SLATE, fill_opacity=1, stroke_opacity=0)
                         for h in self.H]).arrange(RIGHT, buff=0.1).move_to(RIGHT * -0.25 + UP * 1.6)
        vec = sans("a vector", 48, TEAL).move_to(RIGHT * 3.6 + UP * 1.6)
        model = VGroup(ink_logo("openai", 0.55), serif("text-embedding-3-small", 48)).arrange(RIGHT, buff=0.3).move_to(UP * 0.2)
        n = sans("[ … 1,536 numbers … ]", 52).move_to(DOWN * 1.0)
        sim = serif("similar meaning → similar vectors", 50, TEAL).move_to(DOWN * 2.4)

        self.go(FadeIn(head), Create(p[0]), FadeIn(p[1]), rt=0.4)
        self.cue("numbers", fallback=0.2)
        self.go(Create(a), FadeIn(strip), rt=0.4)
        self.cue("vector", fallback=0.3)
        self.go(FadeIn(vec), rt=0.3)
        self.cue("OpenAI's", fallback=0.4)
        self.go(FadeIn(model), rt=0.35)
        self.cue("uses", fallback=0.55)
        self.go(FadeIn(n), rt=0.35)
        self.cue("similar", fallback=0.8)
        self.go(FadeIn(sim), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Cosine — illustrative 2-D sketch: angle = cosine similarity; close / farther / far. No values shown.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Cosine(Scene):
    BID = "B02"
    FALLBACK = 13.3
    O = RIGHT * -5.6 + DOWN * 2.7

    def vec(self, deg, ln, color=SLATE):
        import numpy as np
        tip = self.O + ln * np.array([np.cos(deg * DEGREES), np.sin(deg * DEGREES), 0])
        return Arrow(self.O, tip, buff=0, color=color, stroke_width=5, max_tip_length_to_length_ratio=0.06), tip

    def construct(self):
        tag = serif("illustrative sketch", 44).move_to(RIGHT * 3.8 + UP * 2.9)
        va, ta = self.vec(14, 6.4, TEAL)
        vp, tp = self.vec(26, 6.3, TEAL)
        vr, tr = self.vec(50, 5.1)
        vf, tf = self.vec(84, 4.7)
        la = sans("apoptosis", 46, TEAL).next_to(ta, RIGHT, buff=0.2)
        lp = serif("programmed cell death", 44).next_to(tp, RIGHT, buff=0.2)
        lr = serif("cellular respiration", 44).next_to(tr, RIGHT, buff=0.2)
        lf = serif("French cooking", 44).next_to(tf, RIGHT, buff=0.25)
        arc = Arc(radius=1.6, start_angle=14 * DEGREES, angle=12 * DEGREES, arc_center=self.O, color=TEAL, stroke_width=6)
        arc._qc_intentional = True
        cos = VGroup(serif("the angle:", 44), sans("cosine similarity", 46, TEAL)).arrange(DOWN, buff=0.15).move_to(RIGHT * 2.6 + DOWN * 2.3)

        self.go(FadeIn(tag), GrowArrow(va), FadeIn(la), rt=0.45)
        self.cue("angle", fallback=0.15)
        self.go(GrowArrow(vp), FadeIn(lp), Create(arc), FadeIn(cos), rt=0.45)
        self.cue("respiration", fallback=0.65)
        self.go(GrowArrow(vr), FadeIn(lr), rt=0.35)
        self.cue("French", fallback=0.85)
        self.go(GrowArrow(vf), FadeIn(lf), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_Why — models hallucinate and don't know your documents → RAG: retrieve → put in prompt → answer.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Why(Scene):
    BID = "B03"
    FALLBACK = 11.8

    def construct(self):
        h1 = sans("language models", 48).move_to(RIGHT * -3.1 + UP * 2.6)
        pc = card(5.6, 3.6, stroke=CRIMSON, sw=4).move_to(RIGHT * -3.1 + DOWN * 0.15)
        pt = VGroup(serif("can hallucinate", 48), serif("and don't know", 48), serif("your documents", 48)).arrange(DOWN, buff=0.3).move_to(pc)
        h2 = sans("RAG", 58, TEAL).move_to(RIGHT * 3.2 + UP * 2.6)
        steps = [chip(s, 46, stroke=TEAL).move_to(RIGHT * 3.2 + UP * y) for s, y in (("find the passages", 1.35), ("put in the prompt", -0.15), ("answer from them", -1.65))]
        ars = [arrow(RIGHT * 3.2 + UP * 0.9, RIGHT * 3.2 + UP * 0.3), arrow(RIGHT * 3.2 + DOWN * 0.6, RIGHT * 3.2 + DOWN * 1.2)]

        self.go(FadeIn(h1), Create(pc), FadeIn(pt), rt=0.5)
        self.cue("RAG", fallback=0.35)
        self.go(FadeIn(h2), rt=0.3)
        self.cue("find", fallback=0.5)
        self.go(Create(steps[0][0]), FadeIn(steps[0][1]), rt=0.3)
        self.cue("put", fallback=0.65)
        self.go(Create(ars[0]), Create(steps[1][0]), FadeIn(steps[1][1]), rt=0.3)
        self.cue("answer", fallback=0.85)
        self.go(Create(ars[1]), Create(steps[2][0]), FadeIn(steps[2][1]), rt=0.3)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_Index — indexing (once, or on change): load → split into chunks → embed each chunk → store vectors (e.g. Pinecone).
# ─────────────────────────────────────────────────────────────────────────────
class B04_Index(Scene):
    BID = "B04"
    FALLBACK = 11.0

    def construct(self):
        head = VGroup(sans("indexing", 52, TEAL), serif("once, or when content changes", 46)).arrange(RIGHT, buff=0.5).move_to(UP * 2.85)
        ys = (1.75, 0.45, -0.85, -2.15)
        steps = [chip(s, 48).move_to(RIGHT * -2.6 + UP * y) for s, y in zip(("load the documents", "split into chunks", "embed each chunk", "store the vectors"), ys)]
        ars = [arrow(RIGHT * -2.6 + UP * (ys[k] - 0.42), RIGHT * -2.6 + UP * (ys[k + 1] + 0.42)) for k in range(3)]
        eg = serif("for example, in Pinecone", 46, TEAL).next_to(steps[3], RIGHT, buff=0.4)
        cues = ("Load", "split", "embed", "store")

        self.go(FadeIn(head), rt=0.4)
        for k, w in enumerate(cues):
            self.cue(w, fallback=0.3 + k * 0.15)
            self.go(*([Create(ars[k - 1])] if k else []), Create(steps[k][0]), FadeIn(steps[k][1]), rt=0.3)
        self.cue("Pinecone", fallback=0.9)
        self.go(FadeIn(eg), rt=0.3)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Overlap — a textbook won't fit in one prompt; overlapping chunks keep a boundary-crossing fact in both.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Overlap(Scene):
    BID = "B05"
    FALLBACK = 9.0

    def construct(self):
        head = serif("a whole textbook won't fit in one prompt", 50).move_to(UP * 2.85)
        a = Rectangle(width=6.6, height=1.1, stroke_color=SLATE, stroke_width=4).move_to(RIGHT * -2.2 + UP * 1.2)
        b = Rectangle(width=6.6, height=1.1, stroke_color=SLATE, stroke_width=4).move_to(RIGHT * 2.2 + DOWN * 0.4)
        la = serif("chunk 1", 46).move_to(RIGHT * -4.3 + UP * 1.2)
        lb = serif("chunk 2", 46).move_to(RIGHT * 4.3 + DOWN * 0.4)
        band = Rectangle(width=2.2, height=2.9, stroke_opacity=0, fill_color=TEAL, fill_opacity=0.22).move_to(UP * 0.4)
        fa = chip("the fact", 42, stroke=TEAL).move_to(UP * 1.2)
        fb = chip("the fact", 42, stroke=TEAL).move_to(DOWN * 0.4)
        foot = sans("overlap: the fact is in both", 46, TEAL).move_to(DOWN * 2.3)

        self.go(FadeIn(head), Create(a), FadeIn(la), Create(b), FadeIn(lb), rt=0.5)
        self.cue("Overlap", fallback=0.5)
        self.go(FadeIn(band), rt=0.3)
        self.cue("fact", fallback=0.65)
        self.go(Create(fa[0]), FadeIn(fa[1]), Create(fb[0]), FadeIn(fb[1]), FadeIn(foot), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06_Query — question → embed (same model) → closest chunks → model answers; MMR: relevant but not repetitive.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Query(Scene):
    BID = "B06"
    FALLBACK = 13.9
    NODES = (("the question", "question"), ("embed it, same model", "embed"), ("closest chunks", "retrieve"), ("model answers from them", "pass"))

    def construct(self):
        head = sans("question time", 52, TEAL).move_to(RIGHT * 3.4 + UP * 2.85)
        cs, ars = [], []
        for i, (t, _) in enumerate(self.NODES):
            c = chip(t, 46).move_to(RIGHT * (-5.8 + i * 1.4) + UP * (2.25 - i * 1.25), aligned_edge=LEFT)
            if i:
                x = c.get_left()[0] + 0.45
                ars.append(arrow(RIGHT * x + UP * (cs[-1].get_bottom()[1] - 0.05), RIGHT * x + UP * (c.get_top()[1] + 0.05)))
            cs.append(c)
        mmr = chip("MMR: relevant, but not repetitive", 46, stroke=TEAL).move_to(RIGHT * 0.4 + DOWN * 2.75)

        self.go(FadeIn(head), rt=0.3)
        for i, (_, w) in enumerate(self.NODES):
            self.cue(w, fallback=0.1 + i * 0.15)
            self.go(*([Create(ars[i - 1])] if i else []), Create(cs[i][0]), FadeIn(cs[i][1]), rt=0.3)
        self.cue("Maximal", fallback=0.7)
        self.go(Create(mmr[0]), FadeIn(mmr[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07_Compare — Medhavy today: Orama local hybrid search vs Pinecone: server-side, flexible; RAG isn't a cure.
# ─────────────────────────────────────────────────────────────────────────────
class B07_Compare(Scene):
    BID = "B07"
    FALLBACK = 17.1

    def construct(self):
        l = card(5.8, 2.5, stroke=TEAL, sw=4).move_to(RIGHT * -3.0 + UP * 1.6)
        lt = VGroup(sans("Medhavy today", 44, TEAL), serif("Orama", 48), serif("local hybrid search", 46)).arrange(DOWN, buff=0.15).move_to(l)
        r = card(5.8, 2.5, stroke=SLATE, sw=4).move_to(RIGHT * 3.0 + UP * 1.6)
        rt_ = VGroup(sans("Pinecone pipeline", 42), serif("server-side", 48), serif("more flexible retrieval", 46)).arrange(DOWN, buff=0.15).move_to(r)
        cure = sans("RAG isn't a cure", 50).move_to(DOWN * 0.45)
        warn = chip("retrieval misses the right chunk → wrong answer", 44, stroke=CRIMSON).move_to(DOWN * 1.6)
        gr = serif("grounded in the wrong text", 48).move_to(DOWN * 2.7)

        self.go(Create(l), FadeIn(lt), rt=0.45)
        self.cue("Pinecone", fallback=0.25)
        self.go(Create(r), FadeIn(rt_), rt=0.45)
        self.cue("cure", fallback=0.55)
        self.go(FadeIn(cure), rt=0.3)
        self.cue("misses", fallback=0.7)
        self.go(Create(warn[0]), FadeIn(warn[1]), rt=0.35)
        self.cue("grounded", fallback=0.9)
        self.go(FadeIn(gr), rt=0.3)
        self.finish()
