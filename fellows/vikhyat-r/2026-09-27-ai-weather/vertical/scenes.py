"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-ai-weather ("The Forecast Nobody Noticed").

WORD-SYNCED. Every visual event is keyed to the word it illustrates. `Clock`
reads mp3/words.json (written by align.py from the real narration) and holds
each animation until its anchor word is spoken, then pads the scene to the
beat's exact frame-rounded length, so compile.py has nothing to stretch. Every
cue's scheduled time and actual start are written to _sync/<beat>-<w>x<h>.json
so the sync can be checked rather than assumed.

ONE FILE, TWO COMPOSITIONS. PORTRAIT is False here; vertical/scenes.py is this
file with PORTRAIT = True and the 4.5 x 8.0 frame forced. Every scene has an
explicit portrait layout via P(landscape, portrait) — a rewrite, not a crop.

Carried over from the last two reels' gate failures:
  - _title buff 0.65 (0.55 overshoots Gate B's 3.4 safe edge by 0.05)
  - cards OUTLINE ONLY (white fill on cream fails Gate V contrast)
  - content inside x +/-6.3 (portrait +/-1.95, as Gate B measures it), y +/-3.4
  - structure lands in the first half of each beat (Gate V samples at 50%)
  - every scene changes shape, not just text (Gate A)
  - GOLD never used; GHOST only for shapes, never text (Gate W)
  - check and cross marks are drawn as lines, not glyphs
Nothing in this file lives in the toolkit tree; it belongs to the reel.
"""
from manim import *

# ── PORTRAIT FRAME — load-bearing, do not remove ──
config.frame_width = 4.5
config.frame_height = 8.0
import json
import math
import re
from pathlib import Path

PORTRAIT = True
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-ai-weather/vertical")
FPS = 24

# ── Humanitarians palette ────────────────────────────────────────────────────
BG      = ManimColor("#F3EBDD")   # cream ground
INK     = ManimColor("#2F2A26")   # warm ink — body text
TEAL    = ManimColor("#1F4E5F")   # checked / true / works
CRIMSON = ManimColor("#E4572E")   # wrong / no key / fails
SLATE   = ManimColor("#29335C")   # structure
SOFT    = ManimColor("#6E675E")   # secondary text, citations
GHOST   = ManimColor("#B6AE9F")   # dimmed shapes only

XS = 1.95 if PORTRAIT else 6.3    # safe half-width
K = 0.74 if PORTRAIT else 1.0     # text scale


def P(land, port):
    return port if PORTRAIT else land


def _t(text, size=24, color=None, weight=None, lead=0.9):
    kw = {"font_size": size * K, "color": color or INK, "line_spacing": lead}
    if weight:
        kw["weight"] = weight
    return Text(text, **kw)


def _cite(text, size=16):
    return Text(text, font_size=max(size * K, 12.5), color=SOFT, line_spacing=0.85)


def _fit(m, w=None):
    w = w or 2 * XS
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def _title(text, size=32):
    return _fit(_t(text, size=size, weight="BOLD")).to_edge(UP, buff=0.65)


def _card(w, h, stroke=INK, width=1.6):
    return Rectangle(width=w, height=h, color=stroke, stroke_width=width, fill_opacity=0.0)


def _node(label, w, h, stroke=SLATE, size=22):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=h, color=stroke,
                           stroke_width=2.0, fill_opacity=0.0)
    txt = _fit(_t(label, size=size, color=stroke, weight="BOLD"), w - 0.2)
    return VGroup(box, txt.move_to(box.get_center()))


def _arrow(a, b, color=INK, buff=0.15, width=2.0):
    return Arrow(a, b, buff=buff, stroke_width=width, color=color,
                 max_tip_length_to_length_ratio=P(0.18, 0.3))


def _tick(s=0.28, color=TEAL, width=4):
    a = Line(LEFT * s * 0.5 + UP * 0.02, DOWN * s * 0.45 + LEFT * s * 0.05, color=color, stroke_width=width)
    b = Line(DOWN * s * 0.45 + LEFT * s * 0.05, RIGHT * s * 0.6 + UP * s * 0.55, color=color, stroke_width=width)
    return VGroup(a, b)


def _xmark(s=0.26, color=CRIMSON, width=4):
    return VGroup(Line(UL * s * 0.5, DR * s * 0.5, color=color, stroke_width=width),
                  Line(UR * s * 0.5, DL * s * 0.5, color=color, stroke_width=width))


def _bars(n, w, h=0.12, gap=0.16, color=GHOST, widths=None):
    widths = widths or [1.0, 0.8, 0.92, 0.66, 0.85, 0.72][:n]
    g = VGroup(*[Rectangle(width=w * f, height=h, color=color, stroke_width=0,
                           fill_color=color, fill_opacity=1.0) for f in widths])
    g.arrange(DOWN, buff=gap, aligned_edge=LEFT)
    return g


def _person(s=0.3, color=SOFT):
    head = Circle(radius=s * 0.28, color=color, stroke_width=2.4).shift(UP * s * 0.42)
    body = Arc(radius=s * 0.5, start_angle=0, angle=PI, color=color, stroke_width=2.4).shift(DOWN * s * 0.35)
    return VGroup(head, body)


# ── the word clock ───────────────────────────────────────────────────────────
def _norm(w):
    return re.sub(r"[^a-z0-9]", "", str(w).lower())


def _q(x):
    return max(1, round(x * FPS)) / FPS


def _load(bid):
    here = Path(__file__).resolve().parent
    for base in (Path.cwd(), here, REEL):
        sheet = base / "beat_sheet.json"
        if not sheet.is_file():
            continue
        beats = {b["beat_id"]: b for b in json.loads(sheet.read_text(encoding="utf-8"))["beats"]}
        beat = beats.get(bid) or {}
        dur = beat.get("render_duration_s") or beat.get("actual_duration_s") or beat.get("estimated_duration_s")
        words = None
        for wj in (base / "mp3" / "words.json", base.parent / "mp3" / "words.json"):
            if wj.is_file():
                words = json.loads(wj.read_text(encoding="utf-8"))["beats"].get(bid)
                if words:
                    break
        return words, (math.ceil(float(dur) * FPS - 1e-8) / FPS if dur else None), base
    return None, None, None


class Clock:
    """Holds each animation until its anchor word, then pads to the beat length."""

    def __init__(self, scene, bid):
        self.s, self.bid = scene, bid
        self.words, self.dur, self.base = _load(bid)
        self.toks = [_norm(w["text"]) for w in (self.words or [])]
        self.log = []

    def now(self):
        return float(getattr(getattr(self.s, "renderer", None), "time", 0.0) or 0.0)

    def at(self, phrase):
        want = [t for t in (_norm(x) for x in phrase.split()) if t]
        if not self.toks:
            return None
        for i in range(len(self.toks) - len(want) + 1):
            if self.toks[i:i + len(want)] == want:
                return self.words[i]["startFrame"] / FPS
        raise KeyError(f"{self.bid}: anchor '{phrase}' is not in the narration")

    def cue(self, phrase, *anims, rt=0.6, until=None, add=()):
        t = self.at(phrase)
        if t is not None:
            gap = t - self.now()
            if gap >= 0.5 / FPS:
                self.s.wait(_q(gap))
            if until:
                rt = max(3 / FPS, min(rt, self.at(until) - t - 1 / FPS))
        if add:   # objects that must not exist on screen before their word (e.g. a label riding a moving dot)
            self.s.add(*add)
        start = self.now()
        self.s.play(*anims, run_time=_q(rt))
        self.log.append({"anchor": phrase, "word_s": None if t is None else round(t, 3),
                         "start_s": round(start, 3),
                         "lag_s": None if t is None else round(start - t, 3)})

    def hold(self, *anims, rt=0.6):
        """Un-anchored motion (before the first word, or silent beats)."""
        self.s.play(*anims, run_time=_q(rt))

    def finish(self):
        if self.dur:
            rest = self.dur - self.now()
            if rest >= 0.5 / FPS:
                self.s.wait(_q(rest))
        if type(getattr(self.s, "renderer", None)).__name__ == "_Renderer" or not self.base:
            return   # Gate A's stub, or no reel on this machine: log nothing
        out = self.base / "_sync"
        try:
            out.mkdir(exist_ok=True)
            (out / f"{self.bid}-{config.pixel_width}x{config.pixel_height}.json").write_text(
                json.dumps({"beat": self.bid, "target_s": self.dur, "end_s": round(self.now(), 3),
                            "cues": self.log}, indent=1), encoding="utf-8")
        except OSError:
            pass

# ── weather icons (shapes only; every label is separate Text) ────────────────
def _globe(r, color=SLATE):
    g = VGroup(Circle(radius=r, color=color, stroke_width=2.2))
    for k in (0.35, 0.72):
        g.add(Ellipse(width=2 * r * math.sqrt(1 - k * k), height=0.18 * r, color=color, stroke_width=1.2)
              .shift(UP * k * r), Ellipse(width=2 * r * math.sqrt(1 - k * k), height=0.18 * r, color=color,
                                          stroke_width=1.2).shift(DOWN * k * r))
    for k in (0.45, 0.85):
        g.add(Ellipse(width=2 * r * k, height=2 * r, color=color, stroke_width=1.2))
    g.add(Line(LEFT * r, RIGHT * r, color=color, stroke_width=1.2))
    return g


def _rack(w, h, color=INK):
    units = VGroup(*[Rectangle(width=w, height=h / 5.6, color=color, stroke_width=1.8) for _ in range(5)])
    units.arrange(DOWN, buff=h * 0.035)
    leds = VGroup(*[Dot(u.get_right() + LEFT * w * 0.12, radius=w * 0.035, color=TEAL) for u in units])
    return VGroup(units, leds)


def _desktop(s, color=INK):
    screen = RoundedRectangle(corner_radius=0.05 * s, width=1.6 * s, height=1.0 * s, color=color, stroke_width=2.2)
    neck = Line(screen.get_bottom(), screen.get_bottom() + DOWN * 0.25 * s, color=color, stroke_width=2.2)
    foot = Line(LEFT * 0.4 * s, RIGHT * 0.4 * s, color=color, stroke_width=2.2).move_to(neck.get_end())
    return VGroup(screen, neck, foot)


def _stopwatch(r, color=INK):
    face = Circle(radius=r, color=color, stroke_width=2.4)
    knob = Rectangle(width=r * 0.35, height=r * 0.22, color=color, stroke_width=2.0).next_to(face, UP, buff=0.02)
    hand = Line(ORIGIN, UP * r * 0.75, color=CRIMSON, stroke_width=3)
    return VGroup(face, knob, hand)


def _cells(n=10, cell=0.3, gap=0.06, color=GHOST):
    g = VGroup(*[Square(side_length=cell, color=color, stroke_width=1.2, fill_opacity=0.0) for _ in range(n * n)])
    g.arrange_in_grid(rows=n, cols=n, buff=gap)
    return g


def _dots(n=10, r=0.12, gap=0.12, color=GHOST):
    g = VGroup(*[Circle(radius=r, color=color, stroke_width=1.6, fill_opacity=0.0) for _ in range(n * n)])
    g.arrange_in_grid(rows=n, cols=n, buff=gap)
    return g


def _storm(s, color=CRIMSON):
    eye = Circle(radius=0.12 * s, color=color, stroke_width=2.4)
    a1 = Arc(radius=0.34 * s, start_angle=0, angle=PI * 0.8, color=color, stroke_width=2.4)
    a2 = Arc(radius=0.34 * s, start_angle=PI, angle=PI * 0.8, color=color, stroke_width=2.4)
    return VGroup(eye, a1, a2)


def _net(s, color=TEAL):
    pts = [LEFT * 0.5 * s + UP * 0.3 * s, LEFT * 0.5 * s + DOWN * 0.3 * s, ORIGIN,
           RIGHT * 0.5 * s + UP * 0.3 * s, RIGHT * 0.5 * s + DOWN * 0.3 * s]
    edges = VGroup(*[Line(pts[a], pts[b], color=color, stroke_width=1.6) for a, b in
                     ((0, 2), (1, 2), (2, 3), (2, 4))])
    nodes = VGroup(*[Dot(p, radius=0.07 * s, color=color) for p in pts])
    return VGroup(edges, nodes)


def _energy(width, y_top, label_size=20):
    """IFS bar vs AIFS bar, drawn to scale (AIFS = width / 1000)."""
    left = -width / 2 + P(0.9, 0.35)
    lbl_i = _t("IFS", size=label_size, color=SLATE, weight="BOLD")
    lbl_a = _t("AIFS", size=label_size, color=TEAL, weight="BOLD")
    bar_i = Rectangle(width=width, height=P(0.34, 0.24), stroke_width=0, fill_color=SLATE, fill_opacity=1.0)
    bar_a = Rectangle(width=width / 1000, height=P(0.34, 0.24), stroke_width=0, fill_color=TEAL, fill_opacity=1.0)
    bar_i.move_to([left + width / 2, y_top, 0])
    bar_a.move_to([left + width / 2000, y_top - P(0.62, 0.5), 0])
    lbl_i.next_to(bar_i, LEFT, buff=0.18)
    lbl_a.move_to([lbl_i.get_center()[0], bar_a.get_center()[1], 0])
    ptr = Arrow([left + P(1.6, 0.9), bar_a.get_center()[1], 0], [left + 0.04, bar_a.get_center()[1], 0],
                buff=0.02, color=TEAL, stroke_width=2.4, max_tip_length_to_length_ratio=P(0.2, 0.3))
    note = _t("≈ 1/1000 — to scale", size=label_size, color=TEAL, weight="BOLD").next_to(ptr, RIGHT, buff=0.15)
    return VGroup(lbl_i, lbl_a), bar_i, bar_a, VGroup(ptr, note)


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — ECMWF, Feb 2025: AI runs beside physics; ~1000x less energy per forecast.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Operational(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        date = _t("25 FEB 2025", size=20, color=SOFT, weight="BOLD").to_edge(UP, buff=0.65)
        if not PORTRAIT:
            date.to_edge(LEFT, buff=0.95)
        eng = _cite("energy used to make one forecast").move_to(P(DOWN * 1.55 + LEFT * 3.2, DOWN * 1.35))
        if not PORTRAIT:
            eng.align_to([-XS + 0.35, 0, 0], LEFT)
        labels, bar_i, bar_a, ptr = _energy(P(9.0, 3.3), P(-2.15, -1.95))
        c.cue("February 2025", FadeIn(date), FadeIn(eng), FadeIn(labels), rt=0.7)

        name = VGroup(_t("ECMWF", size=36, weight="BOLD"),
                      _cite("European Centre for Medium-Range Weather Forecasts"))
        name.arrange(DOWN, buff=0.12).move_to(P(UP * 2.55, UP * 2.45))
        _fit(name)
        c.cue("E C M W F", FadeIn(name, shift=DOWN * 0.15), rt=0.6)

        pw, ph = P(5.4, 3.7), P(1.75, 1.15)
        pan_i = _card(pw, ph, stroke=SLATE).move_to(P(LEFT * 3.05 + UP * 0.35, UP * 1.0))
        pan_a = _card(pw, ph, stroke=TEAL).move_to(P(RIGHT * 3.05 + UP * 0.35, DOWN * 0.3))
        ic_i = _globe(P(0.55, 0.36)).move_to(pan_i.get_center() + LEFT * P(1.7, 1.2))
        ic_a = _net(P(1.2, 0.8)).move_to(pan_a.get_center() + LEFT * P(1.7, 1.2))
        tx_i = VGroup(_t("IFS", size=26, color=SLATE, weight="BOLD"), _cite("physics-based")).arrange(DOWN, buff=0.08)
        tx_a = VGroup(_t("AIFS", size=26, color=TEAL, weight="BOLD"), _cite("machine learning")).arrange(DOWN, buff=0.08)
        tx_i.move_to(pan_i.get_center() + RIGHT * P(0.55, 0.45))
        tx_a.move_to(pan_a.get_center() + RIGHT * P(0.55, 0.45))
        c.cue("side by side", Create(pan_i), Create(pan_a), FadeIn(ic_i), FadeIn(ic_a), FadeIn(tx_i), FadeIn(tx_a),
              rt=0.8)

        c.cue("thousand times less", GrowFromEdge(bar_i, LEFT), FadeIn(bar_a), GrowArrow(ptr[0]), FadeIn(ptr[1]),
              rt=1.0)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — physics forecasting: equations, a global grid, time steps, a machine, a team.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Physics(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        head = _title("Numerical weather prediction", size=30)
        eq = _fit(_t("∂u/∂t = −(u·∇)u − ∇p/ρ − 2Ω×u + g", size=26, color=SLATE))
        eq.next_to(head, DOWN, buff=P(0.35, 0.3))
        c.cue("Traditional forecasting", Write(head), FadeIn(eq), rt=0.8)

        gr_, gc_ = P(1.7, 1.15), P(LEFT * 3.3 + DOWN * 0.45, UP * 0.55)
        gl = _globe(gr_).move_to(gc_)
        c.cue("on a grid", Create(gl), rt=0.8)

        # from the known radius: Gate A's stub doubles an Ellipse's height, so asking the group lies
        base, gx0, gx1 = gc_[1] - gr_ - P(0.45, 0.35), gc_[0] - gr_, gc_[0] + gr_
        tl = _arrow([gx0, base, 0], [gx1, base, 0], color=SOFT)
        ts = VGroup(*[_t(s, size=20, color=INK, weight="BOLD") for s in ("t", "t+1", "t+2")])
        for i, s in enumerate(ts):
            s.move_to([gx0 + (i + 0.5) * 2 * gr_ / 3, base - 0.3, 0])
        c.cue("step by step", GrowArrow(tl), LaggedStart(*[FadeIn(s) for s in ts], lag_ratio=0.4), rt=1.0,
              until="on a supercomputer")

        rack = _rack(P(1.7, 1.0), P(2.2, 1.35)).move_to(P(RIGHT * 1.9 + DOWN * 0.3, LEFT * 0.95 + DOWN * 2.3))
        rl = _cite("supercomputer").next_to(rack, DOWN, buff=0.15)
        c.cue("on a supercomputer", FadeIn(rack, shift=UP * 0.2), FadeIn(rl), rt=0.7)

        team = VGroup(*[_person(P(0.5, 0.32)) for _ in range(8)]).arrange_in_grid(rows=2, cols=4, buff=P(0.22, 0.1))
        team.move_to(P(RIGHT * 4.75 + DOWN * 0.3, RIGHT * 0.95 + DOWN * 2.3))
        tlb = _cite("a large team").next_to(team, DOWN, buff=0.15)
        tlb.match_y(rl)
        c.cue("large team", LaggedStart(*[FadeIn(p) for p in team], lag_ratio=0.1), FadeIn(tlb), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — the learned approach: past weather in, a 10-day forecast out, in under a minute.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Learned(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        head = _title("The learned approach", size=30)
        eq = _fit(_t("∂u/∂t = −(u·∇)u − ∇p/ρ − 2Ω×u + g", size=26, color=SLATE), 2 * XS - 0.7)
        eq.next_to(head, DOWN, buff=P(0.35, 0.3)).shift(LEFT * 0.3)
        tiles = VGroup(*[Square(side_length=P(0.62, 0.42), color=GHOST, stroke_width=1.4) for _ in range(10)])
        tiles.arrange_in_grid(rows=2, cols=5, buff=P(0.12, 0.08))
        tiles.move_to(P(RIGHT * 4.1 + DOWN * 0.55, DOWN * 1.35))
        self.add(head, eq, tiles)
        # greyed out with a cross beside it — a line THROUGH the text fails Gate B (label on a line)
        strike = _xmark(P(0.34, 0.24)).next_to(eq, RIGHT, buff=0.2)
        c.cue("doesn't solve", Create(strike), eq.animate.set_color(SOFT), rt=0.6)

        stack = VGroup(*[_card(P(1.9, 1.3), P(1.2, 0.8), stroke=INK if i == 4 else SOFT, width=1.4)
                         .shift((UP + RIGHT) * i * 0.11) for i in range(5)])
        stack.move_to(P(LEFT * 4.5 + DOWN * 0.55, UP * 1.1))
        swirl = _globe(P(0.42, 0.27), color=SOFT).move_to(stack[4].get_center())
        sl = _cite("the historical record").next_to(stack, DOWN, buff=0.18)
        c.cue("historical record", LaggedStart(*[FadeIn(s) for s in stack], lag_ratio=0.15), FadeIn(swirl), FadeIn(sl),
              rt=0.9)

        model = _node("model", P(2.4, 1.9), P(1.0, 0.7), stroke=TEAL).move_to(P(DOWN * 0.55, UP * 1.1 + RIGHT * 0.0))
        if PORTRAIT:
            stack.shift(LEFT * 0.95)
            swirl.move_to(stack[4].get_center())
            sl.next_to(stack, DOWN, buff=0.12)
            model.move_to(RIGHT * 1.05 + UP * 1.1)
        a1 = _arrow(stack.get_right(), model.get_left(), color=INK)
        a2 = _arrow([model.get_center()[0], model.get_bottom()[1], 0] if PORTRAIT else model.get_right(),
                    [tiles.get_center()[0], tiles.get_top()[1], 0] if PORTRAIT else tiles.get_left(), color=INK)
        c.cue("tends to do next", GrowArrow(a1), FadeIn(model), rt=0.7)

        gc = _t("GraphCast", size=22, color=TEAL, weight="BOLD").move_to(model[1])
        by = _cite("Google DeepMind · Science, 2023").next_to(model, DOWN, buff=0.15)
        if PORTRAIT:   # under the stack, clear of the model→tiles arrow and the right edge
            _fit(by, 2.0).next_to(sl, DOWN, buff=0.1).align_to(sl, LEFT)
        c.cue("GraphCast", Transform(model[1], gc), FadeIn(by), rt=0.5)

        nums = VGroup(*[_t(str(i + 1), size=18, color=TEAL, weight="BOLD").move_to(t) for i, t in enumerate(tiles)])
        tl = _cite("a ten-day global forecast").next_to(tiles, P(UP, DOWN), buff=P(0.18, 0.12))
        c.cue("ten day", GrowArrow(a2), *[t.animate.set_stroke(color=TEAL, width=2.0) for t in tiles],
              LaggedStart(*[FadeIn(n) for n in nums], lag_ratio=0.1), FadeIn(tl), rt=0.9)

        sw = _stopwatch(P(0.42, 0.3)).move_to(P(LEFT * 1.0 + DOWN * 2.75, LEFT * 1.1 + DOWN * 2.95))
        swl = _t(P("under a minute · one machine", "under a minute\none machine"), size=24, weight="BOLD")
        _fit(swl, P(7.0, 2.6)).next_to(sw, RIGHT, buff=0.3)   # fit first, then place
        c.cue("under a minute", FadeIn(sw), Rotate(sw[2], angle=-TAU * 0.95, about_point=sw[0].get_center()),
              FadeIn(swl), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — the scores: 90% of 1,380 targets; 97.2% of 1,320.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Scores(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        cell = P(0.28, 0.19)
        gl, gr = _cells(cell=cell, gap=P(0.05, 0.035)), _cells(cell=cell, gap=P(0.05, 0.035))
        gl.move_to(P(LEFT * 3.25 + DOWN * 0.1, LEFT * 0.8 + UP * 1.4))
        gr.move_to(P(RIGHT * 3.25 + DOWN * 0.1, LEFT * 0.8 + DOWN * 1.75))
        hl = VGroup(_t("GraphCast", size=26, color=SLATE, weight="BOLD"),
                    _cite("vs the leading deterministic system")).arrange(DOWN, buff=0.08)
        hr = VGroup(_t("GenCast", size=26, color=SLATE, weight="BOLD"),
                    _cite("vs Europe's ensemble forecast")).arrange(DOWN, buff=0.08)
        _fit(hl); _fit(hr)
        hl.next_to(gl, UP, buff=0.25)
        hr.next_to(gr, UP, buff=0.25)
        if PORTRAIT:
            hl.move_to([0, 3.0, 0]); hr.move_to([0, -0.1, 0])
        c.cue("It wasn't", LaggedStart(Create(gl), Create(gr), lag_ratio=0.3), FadeIn(hl), FadeIn(hr), rt=0.9)

        def big(txt, grid):
            m = _t(txt, size=P(40, 30), color=TEAL, weight="BOLD")
            if PORTRAIT:
                return m.next_to(grid, RIGHT, buff=0.22).shift(UP * 0.25)
            return m.next_to(grid, DOWN, buff=0.3)

        n90 = big("90%", gl)
        c.cue("ninety percent", LaggedStart(*[gl[i].animate.set_fill(TEAL, opacity=1.0).set_stroke(TEAL)
                                               for i in range(90)], lag_ratio=0.02),
              FadeIn(n90), rt=1.2, until="three hundred and eighty")

        of1 = _cite("of 1,380 targets").next_to(n90, DOWN, buff=0.1)
        if PORTRAIT:
            _fit(of1, 1.3).next_to(n90, DOWN, buff=0.1).align_to(n90, LEFT)
        c.cue("three hundred and eighty", FadeIn(of1), rt=0.5)

        c.cue("GenCast", Indicate(hr[0], color=TEAL, scale_factor=1.08), rt=0.6)

        n97 = big("97.2%", gr)
        part = Rectangle(width=cell * 0.2, height=cell, stroke_width=0, fill_color=TEAL, fill_opacity=1.0)
        part.align_to(gr[97], LEFT).align_to(gr[97], UP)
        c.cue("ninety seven point two", LaggedStart(*[gr[i].animate.set_fill(TEAL, opacity=1.0).set_stroke(TEAL)
                                                       for i in range(97)], lag_ratio=0.02),
              GrowFromEdge(part, LEFT), FadeIn(n97), rt=1.2, until="three hundred and twenty")

        of2 = _cite("of 1,320 targets").next_to(n97, DOWN, buff=0.1)
        if PORTRAIT:
            _fit(of2, 1.3).next_to(n97, DOWN, buff=0.1).align_to(n97, LEFT)
        src = _cite("Science, 2023 · Nature, 2024").to_edge(DOWN, buff=0.65)
        c.cue("three hundred and twenty", FadeIn(of2), FadeIn(src), rt=0.5)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — Humberto: the AI model was the best track model 12–48 h (schematic).
# ─────────────────────────────────────────────────────────────────────────────
def _track_pts():
    if PORTRAIT:
        return [[-1.2, 1.85, 0], [-0.9, 0.9, 0], [-0.2, -0.1, 0], [0.4, -0.9, 0], [0.9, -1.8, 0], [1.3, -2.55, 0]]
    return [[-5.0, -2.2, 0], [-3.0, -1.6, 0], [-1.0, -0.8, 0], [0.9, 0.0, 0], [2.9, 0.7, 0], [4.8, 1.25, 0]]


class B05_Humberto(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        card = VGroup(_t("US National Hurricane Center", size=26, weight="BOLD"),
                      _cite("with a Google DeepMind cyclone model · 2025")).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        _fit(card).move_to(P(LEFT * 3.25 + UP * 2.75, UP * 3.0))
        sea = _card(P(11.6, 3.7), P(4.6, 5.0), stroke=GHOST, width=1.4).move_to(P(DOWN * 0.55, DOWN * 0.35))
        tag = _cite("schematic — not the real track")
        if PORTRAIT:
            tag.next_to(sea, DOWN, buff=0.1)
        else:
            tag.next_to(sea.get_corner(DR), UL, buff=0.12)
        c.cue("In 2025", FadeIn(card), Create(sea), FadeIn(tag), rt=0.8)

        obs = VMobject(color=INK, stroke_width=4).set_points_smoothly(_track_pts())
        marks = VGroup()
        for hrs in (12, 48, 72, 120):
            p = obs.point_from_proportion(hrs / 120)
            m = VGroup(Dot(p, radius=P(0.07, 0.05), color=INK))
            if hrs != 120:   # the end point carries the "observed track" label instead
                m.add(_cite(f"{hrs} h").next_to(p, P(DR, RIGHT), buff=0.08))
            marks.add(m)
        olbl = _cite("observed track")
        if PORTRAIT:
            olbl.next_to(obs.get_end(), LEFT, buff=0.2)
        else:
            olbl.next_to(obs.get_end(), DOWN, buff=0.3).align_to(obs.get_end(), RIGHT)
        c.cue("Atlantic season", Create(obs), LaggedStart(*[FadeIn(m) for m in marks], lag_ratio=0.2),
              FadeIn(olbl), rt=1.2)

        st = _storm(P(1.0, 0.7)).move_to(obs.get_start())
        sl = _t("Hurricane Humberto", size=22, color=CRIMSON, weight="BOLD")
        if PORTRAIT:   # left-aligned to the sea frame so it cannot clip the frame edge
            sl.next_to(st, UP, buff=0.15).align_to(sea, LEFT).shift(RIGHT * 0.08)
        else:
            sl.move_to([-4.3, -1.2, 0])   # above the track's first leg, clear of the line and band
        c.cue("Hurricane Humberto", FadeIn(st, scale=0.6), Rotate(st, angle=TAU / 3), FadeIn(sl), rt=0.8)

        pts = _track_pts()
        drift = [0.0, 0.03, 0.08, 0.25, 0.5, 0.8]
        ai_pts = [[x + d * P(0.0, 0.4), y + d * P(0.55, 0.0), 0] for (x, y, _), d in zip(pts, drift)]
        ai = DashedVMobject(VMobject(stroke_width=3.5).set_points_smoothly(ai_pts), num_dashes=46).set_stroke(TEAL, 3.5)
        al = _t("AI forecast", size=20, color=TEAL, weight="BOLD").move_to(P([1.3, 1.2, 0], [1.25, -0.5, 0]))
        c.cue("best performing", Create(ai), FadeIn(al), rt=1.1)

        band = VMobject().pointwise_become_partial(obs, 12 / 120, 48 / 120)
        band.set_stroke(TEAL, width=22, opacity=0.28)
        bl = VGroup(_t("best track model", size=22, color=TEAL, weight="BOLD"), _cite("12–48 h · NHC report"))
        bl.arrange(DOWN, buff=0.06)
        bl.move_to(P([-1.6, -2.25, 0], [0.95, 0.9, 0]))
        c.cue("forty eight hours", Create(band), FadeIn(bl), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — not best everywhere: GFS 60–120 h; AI sometimes late; so, alongside.
# ─────────────────────────────────────────────────────────────────────────────
class B06_NotEverywhere(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        L = P(10.8, 4.0)
        if PORTRAIT:
            a, b = UP * 2.6 + LEFT * 1.25, UP * 2.6 + LEFT * 1.25 + DOWN * L
        else:
            a, b = LEFT * L / 2 + UP * 1.05, RIGHT * L / 2 + UP * 1.05

        def at(h):
            f = (h - 12) / 108
            return a + (b - a) * f

        axis = Line(a, b, color=INK, stroke_width=2.4)
        ticks = VGroup()
        for h in (12, 24, 48, 60, 72, 96, 120):
            p = at(h)
            tk = Line(p + P(DOWN, LEFT) * 0.1, p + P(UP, RIGHT) * 0.1, color=INK, stroke_width=2)
            lb = _cite(f"{h} h").next_to(p, P(DOWN, LEFT), buff=0.18)
            ticks.add(tk, lb)

        def band(h0, h1, color):
            p0, p1 = at(h0), at(h1)
            if PORTRAIT:
                return Rectangle(width=0.42, height=abs(p1[1] - p0[1]), stroke_width=0, fill_color=color,
                                 fill_opacity=0.85).move_to((p0 + p1) / 2 + RIGHT * 0.36)
            return Rectangle(width=abs(p1[0] - p0[0]), height=0.42, stroke_width=0, fill_color=color,
                             fill_opacity=0.85).move_to((p0 + p1) / 2 + UP * 0.36)

        b_ai, b_gfs = band(12, 48, TEAL), band(60, 120, SLATE)
        l_ai = _t("AI model best", size=22, color=TEAL, weight="BOLD")
        l_gfs = VGroup(_t("GFS best", size=22, color=SLATE, weight="BOLD"), _cite("physics-based"))
        l_gfs.arrange(DOWN, buff=0.05)
        if PORTRAIT:
            l_ai.next_to(b_ai, RIGHT, buff=0.18); l_gfs.next_to(b_gfs, RIGHT, buff=0.18)
        else:
            l_ai.next_to(b_ai, UP, buff=0.15); l_gfs.next_to(b_gfs, UP, buff=0.15)

        # the lateness row, drawn as a skeleton up front so the frame is full at the halfway mark
        ry = P(-1.3, -2.1)
        run = Line([P(-3.4, -1.7), ry, 0], [P(2.2, 1.9), ry, 0], color=GHOST, stroke_width=2.4)
        dl_x, dh = P(0.2, 0.75), P(0.45, 0.3)
        dead = DashedLine([dl_x, ry + dh, 0], [dl_x, ry - dh, 0], color=INK, stroke_width=2.4, dash_length=0.08)
        dlb = _cite("forecast deadline").next_to(dead, P(UP, DOWN), buff=0.08)
        head = _title("Not best everywhere", size=P(30, 26))
        c.cue("wasn't best everywhere", Write(head), Create(axis), FadeIn(ticks), FadeIn(b_ai), FadeIn(l_ai),
              Create(run), Create(dead), FadeIn(dlb), rt=0.9)

        c.cue("sixty to a hundred", GrowFromEdge(b_gfs, P(LEFT, UP)), FadeIn(l_gfs), rt=0.8)

        clk = _stopwatch(P(0.38, 0.26)).move_to([P(-4.3, -1.35), ry, 0])
        dot = Dot([P(-3.3, -1.6), ry, 0], radius=P(0.12, 0.09), color=TEAL)
        dl = _t("AI run", size=20, color=TEAL, weight="BOLD").next_to(dot, DOWN, buff=0.12)
        late = _t(P("sometimes late", "AI run: sometimes late"), size=22, color=CRIMSON, weight="BOLD")
        late.next_to(run, P(RIGHT, UP), buff=0.25)
        if PORTRAIT:   # above the run line, right of the "120 h" label; the dot's own label is dropped for width
            _fit(late, 2.5).move_to([0.6, ry + 0.48, 0])
        c.cue("not ready early enough", FadeIn(clk), FadeIn(dot), *([] if PORTRAIT else [FadeIn(dl)]), rt=0.4)
        self.play(dot.animate.move_to([P(1.4, 1.35), ry, 0]),
                  *([] if PORTRAIT else [dl.animate.shift(RIGHT * 4.7)]), FadeIn(late), run_time=_q(0.9))

        pa = _node("AI", P(1.6, 1.0), P(0.8, 0.55), stroke=TEAL)
        pp = _node("physics", P(1.9, 1.3), P(0.8, 0.55), stroke=SLATE)
        plus = _t("+", size=30, weight="BOLD")
        duo = VGroup(pa, plus, pp).arrange(RIGHT, buff=0.3).move_to(P(DOWN * 2.85 + RIGHT * 0.0, DOWN * 3.05))
        c.cue("alongside physics", FadeIn(duo, shift=UP * 0.2), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — reanalysis = observations + physics; Aardvark drops the physics input.
# ─────────────────────────────────────────────────────────────────────────────
class B07_Reanalysis(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        head = _title("How they learn", size=30)
        model = _node("model", P(2.3, 1.8), P(0.95, 0.7), stroke=TEAL).move_to(P(DOWN * 0.6, UP * 0.2))
        tiles = VGroup(*[Square(side_length=P(0.5, 0.32), color=TEAL, stroke_width=1.6) for _ in range(6)])
        tiles.arrange_in_grid(rows=2, cols=3, buff=P(0.1, 0.07)).move_to(P(RIGHT * 4.5 + DOWN * 0.6, DOWN * 1.55))
        tl = _cite("forecast").next_to(tiles, DOWN, buff=0.12)
        a_out = _arrow(model.get_right() if not PORTRAIT else model.get_bottom(),
                       tiles.get_left() if not PORTRAIT else tiles.get_top(), color=INK)
        c.cue("There's a catch", Write(head), FadeIn(model), GrowArrow(a_out), Create(tiles), FadeIn(tl), rt=0.9)

        src = _node("REANALYSIS", P(3.2, 2.6), P(1.3, 0.72), stroke=SLATE, size=22).move_to(P(LEFT * 4.35 + DOWN * 0.6, UP * 2.05))
        a_in = _arrow(src.get_right() if not PORTRAIT else src.get_bottom(),
                      model.get_left() if not PORTRAIT else model.get_top(), color=INK)
        c.cue("reanalysis", FadeIn(src), GrowArrow(a_in), rt=0.6)

        obs = _node("observations", P(3.2, 1.6), P(0.75, 0.6), stroke=SLATE, size=20)
        phy = _node("physics models", P(3.2, 1.6), P(0.75, 0.6), stroke=SLATE, size=20)
        pair = VGroup(obs, phy).arrange(P(DOWN, RIGHT), buff=P(0.25, 0.35)).move_to(src)
        plus = _t("+", size=26, weight="BOLD").move_to(pair.get_center())
        c.cue("combining observations", ReplacementTransform(src, pair), FadeIn(plus), rt=0.7)

        ark = _t("Aardvark", size=22, color=TEAL, weight="BOLD").move_to(model[1])
        cite = _cite("Allen et al., Nature 2025 · no physics-model input").to_edge(DOWN, buff=0.65)
        _fit(cite)
        c.cue("went further", FadeOut(phy, shift=P(DOWN, UP) * 0.5), FadeOut(plus),
              obs.animate.move_to(src.get_center()), Transform(model[1], ark), FadeIn(cite), rt=0.9)

        pulse = Dot(a_in.get_start(), radius=P(0.1, 0.07), color=TEAL)
        self.add(pulse)
        c.cue("raw observations in", MoveAlongPath(pulse, Line(a_in.get_start(), a_in.get_end())),
              Indicate(tiles, color=TEAL, scale_factor=1.06), rt=0.8)
        self.remove(pulse)

        dk = _desktop(P(0.7, 0.55)).next_to(model, P(DOWN, LEFT), buff=0.3)
        if PORTRAIT:   # right of the tiles, clear of their "forecast" label
            dk.move_to(RIGHT * 1.3 + DOWN * 1.45)
        dkl = _cite(P("minutes, on a desktop", "minutes,\non a desktop")).next_to(dk, DOWN, buff=0.12)
        c.cue("desktop computer", FadeIn(dk, shift=UP * 0.2), FadeIn(dkl), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — who has early warning: 60% of countries, 43% of small island states.
# ─────────────────────────────────────────────────────────────────────────────
class B08_EarlyWarning(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        r, gap = P(0.1, 0.065), P(0.1, 0.065)
        gl, gr = _dots(r=r, gap=gap), _dots(r=r, gap=gap)
        gl.move_to(P(LEFT * 3.6 + UP * 0.1, LEFT * 0.85 + UP * 1.55))
        gr.move_to(P(RIGHT * 3.6 + UP * 0.1, LEFT * 0.85 + DOWN * 1.1))
        hl = _t("all countries", size=24, color=SLATE, weight="BOLD").next_to(gl, UP, buff=0.25)
        hr = _t("small island developing states", size=24, color=SLATE, weight="BOLD")
        _fit(hr, P(5.8, 3.7)).next_to(gr, UP, buff=0.25)
        key = _cite("each dot = 1% · a multi-hazard early warning system reported").to_edge(DOWN, buff=0.65)
        _fit(key)
        if PORTRAIT:
            hl.next_to(gl, UP, buff=0.12).align_to(gl, LEFT)
            hr.next_to(gr, UP, buff=0.12).align_to(gr, LEFT)
        # both populations laid out up front; each fills on its own number
        c.cue("Here's why this", Create(gl), FadeIn(hl), Create(gr), FadeIn(hr), FadeIn(key), rt=0.8)

        def big(txt, g):
            m = _t(txt, size=P(40, 28), color=TEAL, weight="BOLD")
            return m.next_to(g, RIGHT, buff=0.2) if PORTRAIT else m.next_to(g, DOWN, buff=0.3)

        n60 = big("60%", gl)
        c.cue("sixty percent", LaggedStart(*[gl[i].animate.set_fill(TEAL, opacity=1.0).set_stroke(TEAL)
                                              for i in range(60)], lag_ratio=0.02), FadeIn(n60), rt=1.1,
              until="small island states")

        c.cue("small island states", Indicate(hr, color=TEAL, scale_factor=1.06), rt=0.6, until="forty three percent")
        n43 = big("43%", gr)
        src = _cite("WMO, November 2025").next_to(n43, DOWN, buff=0.1)
        if PORTRAIT:
            _fit(src, 1.35).next_to(n43, DOWN, buff=0.1).align_to(n43, LEFT)
        c.cue("forty three percent", LaggedStart(*[gr[i].animate.set_fill(TEAL, opacity=1.0).set_stroke(TEAL)
                                                    for i in range(43)], lag_ratio=0.02), FadeIn(n43), FadeIn(src),
              rt=1.0)

        dk = _desktop(P(0.8, 0.5)).move_to(P(DOWN * 0.1, RIGHT * 1.35 + DOWN * 0.1))
        dkl = _cite("a forecast that\nruns on a desktop").next_to(dk, DOWN, buff=0.12)
        if PORTRAIT:   # beside the top grid, above the small-island heading
            dk.move_to(RIGHT * 1.3 + UP * 0.95)
            dkl = _fit(_cite("runs on a desktop"), 1.25).next_to(dk, DOWN, buff=0.06)
        c.cue("runs on a desktop", FadeIn(dk, shift=UP * 0.2), FadeIn(dkl), rt=0.6)

        ring = Circle(radius=0.2, color=TEAL, stroke_width=3).move_to(dk.get_center())
        c.cue("developing countries", ring.animate.scale(P(14, 9)).set_stroke(opacity=0.0),
              LaggedStart(*[gl[i].animate.set_stroke(CRIMSON) for i in range(60, 100)], lag_ratio=0.01),
              LaggedStart(*[gr[i].animate.set_stroke(CRIMSON) for i in range(43, 100)], lag_ratio=0.01), rt=1.3)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — not a chatbot; cheaper to run; reaching people is up to people.
# ─────────────────────────────────────────────────────────────────────────────
class B09_UpToPeople(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        people = _dots(n=5, r=P(0.13, 0.09), gap=P(0.14, 0.09), color=SOFT)
        people = VGroup(*people[:20])   # 4 rows of 5, unfilled: places without early warning
        people.arrange_in_grid(rows=4, cols=5, buff=P(0.14, 0.09))
        people.move_to(P(RIGHT * 3.2 + DOWN * 1.6, DOWN * 1.7))
        self.add(people)

        bubble = RoundedRectangle(corner_radius=0.3, width=P(3.2, 2.2), height=P(1.5, 1.0), color=SOFT, stroke_width=2)
        tail = Polygon([-0.3, 0, 0], [0.1, 0, 0], [-0.45, -0.4, 0], color=SOFT, stroke_width=2)
        bubble.move_to(P(LEFT * 4.1 + UP * 1.5, UP * 2.45))
        tail.scale(P(1.0, 0.7)).next_to(bubble, DOWN, buff=-0.02).align_to(bubble, LEFT).shift(RIGHT * 0.5)
        dots3 = VGroup(*[Dot(radius=0.07, color=SOFT) for _ in range(3)]).arrange(RIGHT, buff=0.2).move_to(bubble)
        no = _xmark(P(0.9, 0.6), color=CRIMSON, width=5).move_to(bubble)
        nlb = _t("not a chatbot", size=22, color=SOFT, weight="BOLD").next_to(tail, DOWN, buff=0.15)
        c.cue("isn't a chatbot", Create(bubble), Create(tail), FadeIn(dots3), Create(no), FadeIn(nlb), rt=0.8)

        labels, bar_i, bar_a, ptr = _energy(P(5.2, 3.0), P(1.75, 0.55))
        grp = VGroup(labels, bar_i, bar_a, ptr)
        if not PORTRAIT:
            grp.shift(RIGHT * 2.6)
        el = _cite("energy per forecast").next_to(bar_i, UP, buff=0.15).align_to(bar_i, LEFT)
        c.cue("costs far less", FadeIn(labels), GrowFromEdge(bar_i, LEFT), FadeIn(bar_a), GrowArrow(ptr[0]),
              FadeIn(ptr[1]), FadeIn(el), rt=0.9)

        pl = _cite("places still without early warning").next_to(people, DOWN, buff=0.15)
        c.cue("places that need it", LaggedStart(*[p.animate.set_stroke(CRIMSON, width=2.4) for p in people],
                                                 lag_ratio=0.04), FadeIn(pl), rt=0.8)

        start = bar_a.get_center() + DOWN * 0.3
        end = people.get_top() + UP * 0.12
        link = CubicBezier(start, start + DOWN * 0.9 + LEFT * 1.2, end + UP * 1.0 + LEFT * 1.0, end,
                           color=TEAL, stroke_width=3.5)
        up = _t("up to people", size=P(30, 24), color=INK, weight="BOLD")
        up.move_to(P(LEFT * 3.2 + DOWN * 1.6, LEFT * 0.0 + DOWN * 0.35))
        if PORTRAIT:   # below the dots, away from the connecting line
            up.next_to(pl, DOWN, buff=0.2)
        c.cue("up to people", Create(link), FadeIn(up, shift=UP * 0.15), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — outro card (silent, 7 s).
# ─────────────────────────────────────────────────────────────────────────────
class B10_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        ax_, ay_ = XS - 0.15, 3.28
        anchors = VGroup(*[Dot(point=[sx * ax_, sy * ay_, 0], radius=0.022, color=GHOST)
                           for sx in (-1, 1) for sy in (-1, 1)])
        eyebrow = _t("HUMANITARIANS AI", size=19, color=TEAL, weight="BOLD").move_to(UP * P(2.35, 2.35))
        c.hold(FadeIn(anchors), FadeIn(eyebrow), rt=0.6)

        size = P(44, 36)
        lines = [_t(s, size=size, weight="BOLD") for s in P(["The Forecast Nobody Noticed"],
                                                            ["The Forecast", "Nobody Noticed"])]
        dot = _t(".", size=size, color=CRIMSON, weight="BOLD")
        dot.next_to(lines[-1], RIGHT, buff=0.04).align_to(lines[-1], DOWN)
        head = VGroup(*lines[:-1], VGroup(lines[-1], dot)).arrange(DOWN, buff=0.2).move_to(UP * P(1.0, 1.15))
        sub = _fit(_cite("how AI quietly changed weather prediction", size=20), 2 * XS - 0.2)
        sub.next_to(head, DOWN, buff=0.35)
        c.hold(FadeIn(head, shift=UP * 0.25), FadeIn(sub), rt=1.0)

        rule = Line(LEFT * P(1.6, 1.1), RIGHT * P(1.6, 1.1), stroke_width=2.6, color=CRIMSON).move_to(DOWN * P(0.75, 0.6))
        handle = _t("@HumanitariansAI", size=32, color=INK).move_to(DOWN * P(1.7, 1.45))
        disc = _cite("Narration: AI voice (Kokoro am_onyx)").move_to(DOWN * P(2.7, 2.45))
        c.hold(Create(rule), rt=0.6)
        c.hold(FadeIn(handle), FadeIn(disc), rt=0.7)
        c.finish()
