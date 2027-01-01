"""scenes.py — Manim scenes for "Five Items Before We Submit" (five-items), Term 3 Week 1.

Same project as the Term 2 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Week13/progress-ready-to-submit/scenes.py (Week 1–13 lineage); Week 9 tick checklist (B02),
Week 4–13 outline cards (B01, B03, B04, B06), Week 7 bars (B05).

Every number on screen appears in inbox/term3-week01/term3-week1-video-content.md (or Janvi's pre-approved narration).
Only Professor Brown, Professor Gultepe and Jash Shah are ever named. Short beats show their key text at once.

Channel @HumanitariansAI · humanitarians palette (brands/hai.md): cream ground,
warm ink text, petrol teal = kept/good, burnt orange = struck/bad (never text),
navy slate = structure, amber gold = highlighter fill only (never text).
Type: EB Garamond (serif body) + Montserrat (sans headers). Logos in plain ink.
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
#  B01_Term3 — Term 3 begins · new PM Jash Shah · week 1 goal: ready to submit to JBI.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Term3(Scene):
    BID = "B01"
    FALLBACK = 10.8

    def construct(self):
        head = sans("Term 3 begins", 58).move_to(UP * 2.75)
        c1 = card(10.6, 1.55, stroke=TEAL, sw=4).move_to(UP * 1.05)
        t1 = VGroup(serif("new project manager:", 46), sans("Jash Shah", 52)).arrange(RIGHT, buff=0.4).move_to(c1)
        c2 = card(10.6, 2.45, stroke=TEAL, sw=4).move_to(DOWN * 1.45)
        g = VGroup(sans("week 1 goal: ready to submit", 48),
                   serif("Journal of Biomedical Informatics (JBI)", 46)).arrange(DOWN, buff=0.3).move_to(c2)

        self.go(FadeIn(head), rt=0.4)
        self.cue("project", fallback=0.2)
        self.go(Create(c1), FadeIn(t1), rt=0.45)
        self.cue("goal", fallback=0.5)
        self.go(Create(c2), FadeIn(g[0]), rt=0.45)
        self.cue("Journal", fallback=0.75)
        self.go(FadeIn(g[1]), Create(under(g[1])), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Five — five items beyond the manuscript, ticked (Week 9 checkrow).
# ─────────────────────────────────────────────────────────────────────────────
class B02_Five(Scene):
    BID = "B02"
    FALLBACK = 18.4
    ROWS = [("Statement of Significance", "Statement", 2.0), ("graphical abstract", "graphical", 1.15),
            ("cover letter", "cover", 0.3), ("co-author info", "co-author", -0.55),
            ("generative AI declaration", "declaration", -2.05)]

    def construct(self):
        head = sans("five items beyond the manuscript", 46).move_to(UP * 2.95)
        rows = [(checkrow(t, None, y, xl=-4.9, ls=44), w) for t, w, y in self.ROWS]
        sub = serif("ORCIDs, affiliations, competing interests", 42).move_to(RIGHT * -4.9 + DOWN * 1.17, aligned_edge=LEFT)
        done = chip("all five done", 46, stroke=TEAL).move_to(RIGHT * 3.6 + DOWN * 2.9)

        self.go(FadeIn(head), rt=0.4)
        for (r, w), fb in zip(rows, (0.2, 0.3, 0.38, 0.5, 0.8)):
            self.cue(w, fallback=fb)
            extra = [FadeIn(sub)] if w == "co-author" else []
            self.go(FadeIn(r[1]), Create(r[0]), *extra, rt=0.35)
        self.cue("completed", fallback=0.88)
        self.go(FadeIn(done), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_Questions — the Statement of Significance answers three questions. (7.6 s: cards at once.)
# ─────────────────────────────────────────────────────────────────────────────
class B03_Questions(Scene):
    BID = "B03"
    FALLBACK = 7.6
    Q = [("1", ("the problem",)), ("2", ("what was", "already known")), ("3", ("what this", "paper adds"))]

    def construct(self):
        head = sans("Statement of Significance", 52).move_to(UP * 2.75)
        sub = serif("answers three questions", 46).move_to(UP * 1.95)
        cards, texts = [], []
        for k, (n, ls) in enumerate(self.Q):
            b = card(3.7, 3.1, stroke=TEAL, sw=4).move_to(RIGHT * (k - 1) * 4.0 + DOWN * 0.75)
            t = VGroup(sans(n, 56, TEAL), *[serif(s, 44) for s in ls]).arrange(DOWN, buff=0.18).move_to(b)
            cards.append(b)
            texts.append(t)

        self.go(FadeIn(head), FadeIn(sub), Create(cards[0]), FadeIn(texts[0]), rt=0.5)
        for b, t, (w, nth), fb in zip(cards[1:], texts[1:], (("known", 1), ("this", 1)), (0.55, 0.8)):
            self.cue(w, nth, fallback=fb - 0.05)
            self.go(Create(b), FadeIn(t), rt=0.3)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_Abstract — graphical abstract: 10,049 keywords in → 8,968 curated definitions → 74.0% detection.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Abstract(Scene):
    BID = "B04"
    FALLBACK = 15.9
    S = [("10,049", ("keywords in",), "10"), ("8,968", ("curated", "definitions"), "8"),
         ("74.0%", ("detection on", "planted errors"), "74")]

    def construct(self):
        head = sans("graphical abstract", 54).move_to(UP * 2.8)
        sub = serif("the two-phase pipeline in one picture", 46).move_to(UP * 2.0)
        boxes = []
        for k, (num, ls, w) in enumerate(self.S):
            b = card(3.3, 3.0, stroke=TEAL if k == 2 else SLATE, sw=4).move_to(RIGHT * (k - 1) * 4.2 + DOWN * 0.7)
            t = VGroup(sans(num, 60, TEAL if k == 2 else INK), *[serif(s, 42) for s in ls]).arrange(DOWN, buff=0.15).move_to(b)
            boxes.append((b, t, w))
        arrows = [arrow(RIGHT * x + DOWN * 0.7, RIGHT * (x + 0.75) + DOWN * 0.7) for x in (-2.5, 1.75)]
        cap = serif("shipped", 44).move_to(RIGHT * 0.0 + DOWN * 2.75)

        self.go(FadeIn(head), rt=0.4)
        self.cue("two", fallback=0.25)
        self.go(FadeIn(sub), rt=0.35)
        for k, ((b, t, w), fb) in enumerate(zip(boxes, (0.45, 0.62, 0.8))):
            self.cue(w, fallback=fb)
            anims = [Create(b), FadeIn(t)] + ([Create(arrows[k - 1])] if k else [])
            if k == 1:
                anims.append(FadeIn(cap))
            self.go(*anims, rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Trim — body ~7,600 → ~7,000 words (two honest bars; no running counter, so no unsourced number). 5.6 s.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Trim(Scene):
    BID = "B05"
    FALLBACK = 5.6
    K = 1.0  # units per thousand words

    def construct(self):
        head = sans("body word count", 54).move_to(UP * 2.7)
        n1 = sans("~7,600", 64).move_to(RIGHT * -5.7 + UP * 1.0, aligned_edge=LEFT)
        b1 = vbar(7.6, self.K, -2.3, 1.0, SLATE, h=0.8)
        n2 = sans("~7,000", 64, TEAL).move_to(RIGHT * -5.7 + DOWN * 0.9, aligned_edge=LEFT)
        b2 = vbar(7.0, self.K, -2.3, -0.9, TEAL, h=0.8)
        foot = serif("a word count trim pass", 46).move_to(DOWN * 2.55)

        self.go(FadeIn(head), FadeIn(n1), GrowFromEdge(b1, LEFT), FadeIn(foot), rt=0.5)
        self.cue("about", 2, fallback=0.72)
        self.go(FadeIn(n2), GrowFromEdge(b2, LEFT), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06_Next — next: studying Orama hybrid search (already inside Medhavy) → this week's learning video.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Next(Scene):
    BID = "B06"
    FALLBACK = 7.8

    def construct(self):
        head = sans("next", 56, TEAL).move_to(UP * 2.8)
        c1 = card(10.6, 2.3, stroke=TEAL, sw=4).move_to(UP * 0.85)
        t1 = VGroup(sans("studying Orama hybrid search", 42), serif("already inside Medhavy", 46)).arrange(DOWN, buff=0.25).move_to(c1)
        a = arrow(DOWN * 0.4, DOWN * 1.25)
        c2 = card(8.4, 1.35, stroke=SLATE, sw=4).move_to(DOWN * 2.0)
        t2 = serif("this week's learning video", 48).move_to(c2)

        self.go(FadeIn(head), rt=0.3)
        self.cue("studying", fallback=0.15)
        self.go(Create(c1), FadeIn(t1), rt=0.45)
        self.cue("learning", fallback=0.8)
        self.go(Create(a), Create(c2), FadeIn(t2), rt=0.4)
        self.finish()
