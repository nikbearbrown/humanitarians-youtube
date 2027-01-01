"""scenes.py — Manim scenes for "dbt: Test Your Data Like Code" (dbt), Term 3 Week 4.

Same project as the Term 2 / Term 3 reels: the helper block and clocked Beat base (`Scene = Beat`) copied from
hai-videos/Week13/progress-ready-to-submit/scenes.py; `flow_row` (Term 3 Week 1 `flow`), chips, outline cards.

Learning film: Janvi STUDIED dbt this week. B06's automated funnel check is a design, labelled "design studied, not built".
B02 code is a 3-line illustrative excerpt of the source's model, labelled "illustrative snippet" — not Janvi's code.
No dbt or Snowflake logo (no new third-party logos) → text. The source's 71,000 claim is NOT used.
Every number on screen appears in inbox/term3-week04/term3-week4-video-content.md or the narration.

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
#  B01_ELT — older: transform → load; modern: load raw → transform inside the warehouse; dbt = the T.
# ─────────────────────────────────────────────────────────────────────────────
class B01_ELT(Scene):
    BID = "B01"
    FALLBACK = 12.7

    def construct(self):
        h1 = serif("older pipelines: transform first", 48).move_to(UP * 2.85)
        r1, a1 = flow_row(["transform", "load"], 1.95, size=52)
        h2 = serif("modern pipelines: raw data first", 48).move_to(UP * 0.75)
        r2, a2 = flow_row(["load", "transform inside the warehouse"], -0.15, size=52, gap=0.7)
        r2[1][0].set_stroke(TEAL)
        badge = chip("dbt manages this step", 48, stroke=TEAL).move_to(r2[1].get_center() + DOWN * 1.75)
        ba = arrow(badge.get_top() + UP * 0.08, r2[1].get_bottom() + DOWN * 0.1, color=TEAL)

        self.go(FadeIn(h1), *[Create(c[0]) for c in r1], *[FadeIn(c[1]) for c in r1], *[Create(a) for a in a1], rt=0.5)
        self.cue("Modern", fallback=0.4)
        self.go(FadeIn(h2), *[Create(c[0]) for c in r2], *[FadeIn(c[1]) for c in r2], *[Create(a) for a in a2], rt=0.5)
        self.cue("manages", fallback=0.85)
        self.go(Create(badge[0]), FadeIn(badge[1]), Create(ba), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02_Ref — illustrative model; ref('raw_keyword_scores') → dependency recorded.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Ref(Scene):
    BID = "B02"
    FALLBACK = 10.4

    def construct(self):
        head = sans("a model = a SQL file", 50).move_to(RIGHT * -2.6 + UP * 2.85)
        tag = serif("illustrative snippet", 40).move_to(RIGHT * 3.6 + UP * 2.85)
        x0 = -5.4
        l1 = sans("SELECT slug, definition", 40, weight="NORMAL").move_to(RIGHT * x0 + UP * 1.8, aligned_edge=LEFT)
        f = sans("FROM", 40, weight="NORMAL")
        rf = sans("{{ ref('raw_keyword_scores') }}", 40, TEAL, weight="NORMAL")
        l2 = VGroup(f, rf).arrange(RIGHT, buff=0.25).move_to(RIGHT * x0 + UP * 1.0, aligned_edge=LEFT)
        l3 = sans("WHERE action != 'junk'", 40, weight="NORMAL").move_to(RIGHT * x0 + UP * 0.2, aligned_edge=LEFT)
        bar = Line(RIGHT * (x0 - 0.3) + UP * 2.15, RIGHT * (x0 - 0.3) + DOWN * 0.15, color=SLATE, stroke_width=6)
        dep, da = flow_row(["raw_keyword_scores", "stg_keywords"], -1.9, size=42)
        dl = serif("dbt records the dependency", 42, TEAL).move_to(DOWN * 2.95)

        self.go(FadeIn(head), FadeIn(tag), Create(bar), FadeIn(l1), FadeIn(l2), FadeIn(l3), rt=0.5)
        self.cue("ref", fallback=0.55)
        self.go(Create(under(rf)), rt=0.35)
        self.cue("dependency", fallback=0.8)
        self.go(*[Create(c[0]) for c in dep], *[FadeIn(c[1]) for c in dep], *[Create(a) for a in da], FadeIn(dl), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03_DAG — raw → staging → intermediate → final; change one → downstream rebuilds.
# ─────────────────────────────────────────────────────────────────────────────
class B03_DAG(Scene):
    BID = "B03"
    FALLBACK = 13.5
    NODES = (("raw_keyword_scores", "raw data", "raw"), ("stg_keywords", "staging", "staging"),
             ("int_keyword_metrics", "intermediate", "intermediate"), ("fct_keyword_summary", "final table", "final"))

    def construct(self):
        cs, tags, ars = [], [], []
        for i, (n, t, _) in enumerate(self.NODES):
            c = chip(n, 40).move_to(RIGHT * (-5.8 + i * 1.3) + UP * (2.6 - i * 1.3), aligned_edge=LEFT)
            cs.append(c)
            tags.append(serif(t, 36).next_to(c, RIGHT, buff=0.35))
            if i:
                x = cs[i].get_left()[0] + 0.45
                ars.append(arrow(RIGHT * x + UP * (cs[i - 1].get_bottom()[1] - 0.06), RIGHT * x + UP * (c.get_top()[1] + 0.06)))
        foot = serif("change one → dbt rebuilds downstream", 42).move_to(DOWN * 2.85)

        for i, (_, _, w) in enumerate(self.NODES):
            self.cue(w, fallback=0.1 + i * 0.1)
            anims = [Create(cs[i][0]), FadeIn(cs[i][1]), FadeIn(tags[i])]
            if i:
                anims.append(Create(ars[i - 1]))
            self.go(*anims, rt=0.35)
        self.cue("Change", fallback=0.7)
        self.go(cs[1][0].animate.set_stroke(TEAL, width=6), rt=0.3)
        self.cue("downstream", fallback=0.85)
        self.go(cs[2][0].animate.set_stroke(TEAL, width=5), cs[3][0].animate.set_stroke(TEAL, width=5), FadeIn(foot), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04_Tests — slug unique · not_null · action in five accepted values; a failing test is caught before the dashboard.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Tests(Scene):
    BID = "B04"
    FALLBACK = 13.0

    def construct(self):
        head = sans("tests beside the models", 50).move_to(UP * 2.85)
        t1 = chip("slug: unique", 42).move_to(RIGHT * -2.6 + UP * 1.8)
        t2 = chip("slug: not_null", 42).move_to(RIGHT * 2.6 + UP * 1.8)
        t3 = chip("action: accepted values", 42).move_to(UP * 0.75)
        v1 = VGroup(*[chip(s, 36, stroke=TEAL) for s in ("approved", "supplementary", "too_basic")]).arrange(RIGHT, buff=0.25).move_to(DOWN * 0.3)
        v2 = VGroup(*[chip(s, 36, stroke=TEAL) for s in ("fix_definition", "junk")]).arrange(RIGHT, buff=0.25).move_to(DOWN * 1.15)
        fail = chip("a test fails → you know before a dashboard breaks", 40, stroke=CRIMSON).move_to(DOWN * 2.45)

        self.go(FadeIn(head), rt=0.35)
        self.cue("unique", fallback=0.2)
        self.go(Create(t1[0]), FadeIn(t1[1]), Create(t2[0]), FadeIn(t2[1]), rt=0.35)
        self.cue("action", fallback=0.4)
        self.go(Create(t3[0]), FadeIn(t3[1]), rt=0.35)
        self.cue("five", fallback=0.55)
        self.go(FadeIn(v1), FadeIn(v2), rt=0.4)
        self.cue("fails", fallback=0.75)
        self.go(t1[0].animate.set_stroke(CRIMSON, width=5), Create(fail[0]), FadeIn(fail[1]), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05_Incr — incremental: only new or changed rows, instead of rebuilding everything.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Incr(Scene):
    BID = "B05"
    FALLBACK = 6.9

    def construct(self):
        head = sans("incremental models", 54).move_to(UP * 2.85)

        def cells(y, new):
            return VGroup(*[Rectangle(width=0.8, height=0.55, stroke_color=(TEAL if k >= 10 - new else SLATE), stroke_width=4,
                                      fill_color=TEAL, fill_opacity=(0.85 if k >= 10 - new else 0)) for k in range(10)]).arrange(RIGHT, buff=0.12).move_to(UP * y)
        l1 = serif("process only new or changed rows", 46).move_to(UP * 1.75)
        g1 = cells(0.85, 2)
        l2 = serif("instead of rebuilding everything on every run", 42).move_to(DOWN * 0.75)
        g2 = cells(-1.65, 10)

        self.go(FadeIn(head), FadeIn(l1), FadeIn(g1), rt=0.5)
        self.cue("instead", fallback=0.6)
        self.go(FadeIn(l2), FadeIn(g2), rt=0.4)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06_Funnel — manual checks today; a dbt test could check 8,053 + 108 = 8,161 on every run. Design studied, not built.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Funnel(Scene):
    BID = "B06"
    FALLBACK = 18.0

    def construct(self):
        head = sans("our keyword funnel", 52).move_to(UP * 2.85)
        m = chip("today: careful manual checks", 44).move_to(UP * 1.8)
        eq = sans("8,053 + 108 = 8,161", 64).move_to(UP * 0.4)
        tk = tick(s=0.5).next_to(eq, RIGHT, buff=0.45)
        ev = serif("checked automatically, on every run", 46, TEAL).move_to(DOWN * 0.85)
        st = chip("design studied, not built", 48, stroke=TEAL).move_to(DOWN * 2.3)

        self.go(FadeIn(head), rt=0.35)
        self.cue("manual", fallback=0.1)
        self.go(Create(m[0]), FadeIn(m[1]), rt=0.35)
        self.cue("arithmetic", fallback=0.35)
        self.go(FadeIn(eq), rt=0.4)
        self.cue("automatically", fallback=0.65)
        self.go(Create(tk), FadeIn(ev), rt=0.35)
        self.cue("studied", fallback=0.85)
        self.go(Create(st[0]), FadeIn(st[1]), rt=0.35)
        self.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07_WhenNot — not: one-off script, a single transformation that never changes; worth it: many dependent models.
# ─────────────────────────────────────────────────────────────────────────────
class B07_WhenNot(Scene):
    BID = "B07"
    FALLBACK = 10.0

    def construct(self):
        head = sans("when not to use it", 52).move_to(UP * 2.85)
        c1 = chip("a one-off script", 46).move_to(UP * 1.75)
        c2 = chip("a single transformation that never changes", 46).move_to(UP * 0.65)
        wt = sans("worth it when", 48, TEAL).move_to(DOWN * 0.75)
        c3 = chip("many models depend on each other", 48, stroke=TEAL).move_to(DOWN * 1.9)

        self.go(FadeIn(head), rt=0.35)
        self.cue("one-off", fallback=0.2)
        self.go(Create(c1[0]), FadeIn(c1[1]), rt=0.35)
        self.cue("single", fallback=0.4)
        self.go(Create(c2[0]), FadeIn(c2[1]), rt=0.35)
        self.cue("pays", fallback=0.65)
        self.go(FadeIn(wt), Create(c3[0]), FadeIn(c3[1]), rt=0.4)
        self.finish()
