"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-look-it-up ("Look It Up First").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-look-it-up/vertical")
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


def _loop_arcs(ctr, r, half_m, half_c, color=GHOST):
    """The loop as two arcs that stop at each node's edge (Gate B: no label on a line).

    Landscape nodes sit at 9 and 3 o'clock, so the circle meets them travelling
    vertically and the gap is set by each node's half-HEIGHT; portrait nodes sit
    at 12 and 6, so it is set by half-WIDTH. half_m / half_c are those extents
    for the model node and the checker-side node.
    """
    gm = math.asin(min(0.98, (half_m + 0.1) / r))
    gc = math.asin(min(0.98, (half_c + 0.1) / r))
    span = PI - gm - gc
    if PORTRAIT:
        a1 = Arc(radius=r, start_angle=-PI / 2 + gc, angle=span, arc_center=ctr)
        a2 = Arc(radius=r, start_angle=PI / 2 + gm, angle=span, arc_center=ctr)
    else:
        a1 = Arc(radius=r, start_angle=gc, angle=span, arc_center=ctr)
        a2 = Arc(radius=r, start_angle=PI + gm, angle=span, arc_center=ctr)
    return VGroup(a1, a2).set_stroke(color, 3.0)


def _loop_paths(ctr, r, half_m, half_c):
    """Motion paths along the drawn arcs, gap edge to gap edge — so a travelling
    dot never parks on a node's label (it did: 'MO●DEL', and Gate B caught it).
    Returns (go: model -> checker, back: checker -> model), both clockwise."""
    gm = math.asin(min(0.98, (half_m + 0.1) / r))
    gc = math.asin(min(0.98, (half_c + 0.1) / r))
    span = PI - gm - gc
    if PORTRAIT:   # model at 12 o'clock, checker at 6: down the right, up the left
        go = Arc(radius=r, start_angle=PI / 2 - gm, angle=-span, arc_center=ctr)
        back = Arc(radius=r, start_angle=-PI / 2 - gc, angle=-span, arc_center=ctr)
    else:          # model at 9, checker at 3: over the top, under the bottom
        go = Arc(radius=r, start_angle=PI - gm, angle=-span, arc_center=ctr)
        back = Arc(radius=r, start_angle=-gc, angle=-span, arc_center=ctr)
    return go, back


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

# ── shared shapes for reels 5-6 (shapes only; labels are separate Text) ─────────
def _wave(w, h, n=40, color=SLATE, seed=3, gaps=()):
    """A waveform drawn as bars, centred on the origin. gaps: (start, end) fractions left silent."""
    import random
    rnd = random.Random(seed)
    bw = w / n
    bars = VGroup()
    for i in range(n):
        f = (i + 0.5) / n
        if any(a <= f < b for a, b in gaps):
            continue
        hh = h * (0.25 + 0.75 * rnd.random())
        bars.add(Rectangle(width=bw * 0.6, height=hh, stroke_width=0, fill_color=color, fill_opacity=1.0)
                 .move_to([-w / 2 + (i + 0.5) * bw, 0, 0]))
    return bars


def _bar(x0, y, w, h, color):
    """A filled bar whose LEFT edge sits at x0."""
    return Rectangle(width=max(w, 0.01), height=h, stroke_width=0, fill_color=color,
                     fill_opacity=1.0).move_to([x0 + max(w, 0.01) / 2, y, 0])


def _axis(x0, x1, y, marks, color=SOFT):
    """A horizontal axis with tick marks; marks = [(x, label)]."""
    g = VGroup(Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=1.8))
    for x, lab in marks:
        g.add(Line([x, y - 0.07, 0], [x, y + 0.07, 0], color=color, stroke_width=1.8))
        if lab:
            g.add(_cite(lab).move_to([x, y - 0.28, 0]))
    return g


def _eye(s, color=INK):
    return VGroup(Ellipse(width=s, height=s * 0.5, color=color, stroke_width=2.4),
                  Circle(radius=s * 0.13, color=color, stroke_width=0, fill_color=color, fill_opacity=1.0))


def _magnifier(s, color=SLATE):
    ring = Circle(radius=s * 0.35, color=color, stroke_width=3)
    handle = Line([s * 0.25, -s * 0.25, 0], [s * 0.55, -s * 0.55, 0], color=color, stroke_width=5)
    return VGroup(ring, handle)


def _page(w, h, color=INK):
    card = _card(w, h, stroke=color, width=1.5)
    lines = _bars(4, w * 0.7, h=0.07, gap=h * 0.12, color=GHOST).move_to(card.get_center())
    return VGroup(card, lines)


def _stopwatch(r, color=INK):
    face = Circle(radius=r, color=color, stroke_width=2.4)
    knob = Rectangle(width=r * 0.35, height=r * 0.22, color=color, stroke_width=2.0).next_to(face, UP, buff=0.02)
    hand = Line(ORIGIN, UP * r * 0.75, color=CRIMSON, stroke_width=3)
    return VGroup(face, knob, hand)


def _clockface(r, color=TEAL):
    face = Circle(radius=r, color=color, stroke_width=2.6)
    h1 = Line(ORIGIN, UP * r * 0.6, color=color, stroke_width=3)
    h2 = Line(ORIGIN, RIGHT * r * 0.45, color=color, stroke_width=3)
    return VGroup(face, h1, h2)


def _outro(c, title_lines, subtitle):
    ax_, ay_ = XS - 0.15, 3.28
    anchors = VGroup(*[Dot(point=[sx * ax_, sy * ay_, 0], radius=0.022, color=GHOST)
                       for sx in (-1, 1) for sy in (-1, 1)])
    eyebrow = _t("HUMANITARIANS AI", size=19, color=TEAL, weight="BOLD").move_to(UP * P(2.35, 2.35))
    c.hold(FadeIn(anchors), FadeIn(eyebrow), rt=0.6)
    size = P(44, 36)
    lines = [_t(s, size=size, weight="BOLD") for s in title_lines]
    dot = _t(".", size=size, color=CRIMSON, weight="BOLD")
    dot.next_to(lines[-1], RIGHT, buff=0.04).align_to(lines[-1], DOWN)
    head = VGroup(*lines[:-1], VGroup(lines[-1], dot)).arrange(DOWN, buff=0.2).move_to(UP * P(1.0, 1.15))
    sub = _fit(_cite(subtitle, size=20), 2 * XS - 0.2)
    sub.next_to(head, DOWN, buff=0.35)
    c.hold(FadeIn(head, shift=UP * 0.25), FadeIn(sub), rt=1.0)
    rule = Line(LEFT * P(1.6, 1.1), RIGHT * P(1.6, 1.1), stroke_width=2.6, color=CRIMSON).move_to(DOWN * P(0.75, 0.6))
    handle = _t("@HumanitariansAI", size=32, color=INK).move_to(DOWN * P(1.7, 1.45))
    disc = _cite("Narration: AI voice (Kokoro am_onyx)").move_to(DOWN * P(2.7, 2.45))
    c.hold(Create(rule), rt=0.6)
    c.hold(FadeIn(handle), FadeIn(disc), rt=0.7)
    c.finish()

def _pipeline(labels, w, h, gap, vertical, strokes=None):
    """Boxes in a row (or column) with arrows between edges, never across labels."""
    strokes = strokes or [SLATE] * len(labels)
    boxes = VGroup(*[_node(l, w, h, stroke=s, size=20) for l, s in zip(labels, strokes)])
    boxes.arrange(DOWN if vertical else RIGHT, buff=gap)
    arrows = VGroup(*[_arrow(boxes[i].get_bottom() if vertical else boxes[i].get_right(),
                             boxes[i + 1].get_top() if vertical else boxes[i + 1].get_left(), buff=0.06)
                      for i in range(len(labels) - 1)])
    return boxes, arrows



import math
import numpy as np


def _fit(m, w=None):   # this reel: default leaves a margin inside the safe width
    w = w or 2 * XS - 0.2
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def _foot(text):
    return _fit(_cite(text)).to_edge(DOWN, buff=0.7)


def _shelf(rows, cols, pw, ph, gap, color=SLATE):
    return VGroup(*[_page(pw, ph, color) for _ in range(rows * cols)]).arrange_in_grid(rows, cols, buff=gap)


def _hbars(rows, vmax, y0, gap, h, x0, x1, size=22, fmt="{:.1f}%"):
    """rows = [(label, value, color)]. Landscape: label left of the track. Portrait: label above it.
    Returns (labels, tracks, bars, values); values sit right of the track, never on a bar."""
    u = (x1 - x0) / vmax
    labs, tracks, bars, vals = VGroup(), VGroup(), VGroup(), VGroup()
    for k, (lab, v, col) in enumerate(rows):
        y = y0 - k * gap
        l = _t(lab, size=size, color=INK, weight="BOLD")
        if PORTRAIT:
            _fit(l, x1 - x0).move_to([x0 + l.width / 2, y + h / 2 + 0.2, 0])
        else:
            _fit(l, x0 + XS - 0.3).move_to([x0 - 0.3 - l.width / 2, y, 0])
        labs.add(l)
        tracks.add(Rectangle(width=x1 - x0, height=h, color=GHOST, stroke_width=1.4).move_to([(x0 + x1) / 2, y, 0]))
        bars.add(_bar(x0, y, u * v, h, col))
        t = _t(fmt.format(v), size=size, color=SOFT if col == GHOST else col, weight="BOLD")
        vals.add(t.move_to([x1 + 0.12 + t.width / 2, y, 0]))
    return labs, tracks, bars, vals


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — what a model knows lives in its parameters, set in training.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Memory(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("Memory, set in training")
        cell = P(0.42, 0.3)
        grid = VGroup(*[Square(side_length=cell, color=SLATE, stroke_width=1.6) for _ in range(25)])
        grid.arrange_in_grid(5, 5, buff=P(0.08, 0.06)).move_to(P([-3.3, 0.0, 0], [0, 1.45, 0]))
        lock = Rectangle(width=grid.width + 0.3, height=grid.height + 0.3, color=INK, stroke_width=2.6).move_to(grid)
        gl = _t("the model's memory", size=22, color=SLATE, weight="BOLD").next_to(lock, UP, buff=0.15)
        pl = _fit(_cite("parameters: numbers inside the model")).next_to(lock, DOWN, buff=0.15)
        src = _foot("Lewis et al., 2020 · Retrieval-Augmented Generation")
        c.cue("Everything a model", Write(title), Create(grid), FadeIn(gl), FadeIn(pl), FadeIn(src), rt=0.9)

        c.cue("set during training", *[s.animate.set_fill(SLATE, opacity=1.0) for s in grid], Create(lock), rt=0.8)

        fact = _node("a new fact", P(3.2, 2.6), P(0.8, 0.62), stroke=TEAL)
        fact.move_to(P([3.0, 1.1, 0], [0, -0.8, 0]))
        a1 = _arrow(fact.get_left() if not PORTRAIT else fact.get_top(), lock.get_right() if not PORTRAIT else pl.get_bottom(),
                    color=CRIMSON, buff=0.12)
        n1 = _cite("can't easily be added").next_to(fact, DOWN, buff=0.12)
        c.cue("add to that", FadeIn(fact), GrowArrow(a1), FadeIn(n1), rt=0.8)

        ans = _node("an answer", P(3.2, 2.6), P(0.8, 0.62), stroke=INK).move_to(P([3.0, -1.3, 0], [0, -2.15, 0]))
        q = _t("source: ?", size=22, color=CRIMSON, weight="BOLD").next_to(ans, DOWN, buff=0.15)
        c.cue("show where an", FadeIn(ans), FadeIn(q), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — RAG adds a second memory: a library of 21M Wikipedia passages.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Library(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("A second memory")
        name = _t(P("retrieval-augmented generation (RAG)", "retrieval-augmented\ngeneration (RAG)"), size=26, color=TEAL,
                  weight="BOLD")
        _fit(name).move_to(P(UP * 2.15, UP * 2.35))
        model = _node("model", P(2.6, 2.2), P(1.0, 0.75), stroke=SLATE).move_to(P([-4.2, -0.1, 0], [0, 1.25, 0]))
        ml = _cite("memory 1: parameters").next_to(model, DOWN, buff=0.15)
        src = _foot("Lewis et al., 2020 · Wikipedia, December 2018 dump")
        c.cue("The fix is", Write(title), FadeIn(name), FadeIn(model), FadeIn(ml), FadeIn(src), rt=0.9)

        lib = _card(P(6.6, 3.6), P(2.7, 2.2), stroke=TEAL, width=2.0).move_to(P([2.1, -0.1, 0], [0, -0.95, 0]))
        lt = _cite("memory 2: a library").next_to(lib, DOWN, buff=0.15)
        plus = _t("+", size=36, color=INK, weight="BOLD").move_to(P([-1.95, -0.1, 0], [0, 0.35, 0]))
        c.cue("a second memory", Create(lib), FadeIn(lt), FadeIn(plus), rt=0.7)

        pages = _shelf(3, P(8, 4), P(0.55, 0.42), P(0.7, 0.52), P(0.16, 0.1), color=SLATE).move_to(lib)
        c.cue("a library of", LaggedStart(*[FadeIn(p) for p in pages], lag_ratio=0.04), rt=0.9)

        big = _t("21 million passages · 100 words each", size=24, color=TEAL, weight="BOLD")
        _fit(big).next_to(lt, DOWN, buff=0.2)
        c.cue("twenty-one million", FadeIn(big), *[p[0].animate.set_stroke(TEAL, width=2.0) for p in pages[::3]], rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — search: question → numbers → the closest passages → keep a handful.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Search(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("Search first")
        q = _node("“Who is the President of Peru?”", P(4.6, 3.8), P(0.8, 0.62), stroke=INK, size=20)
        q.move_to(P([-4.0, 1.4, 0], [0, 2.3, 0]))
        src = _foot("question template from the paper · retriever: DPR")
        c.cue("When a question", Write(title), FadeIn(q), FadeIn(src), rt=0.8)

        hs = [0.5, 0.9, 0.3, 0.75, 0.55, 0.95, 0.4, 0.7]
        code = VGroup(*[Rectangle(width=P(0.22, 0.18), height=P(0.75, 0.5) * f, stroke_width=0, fill_color=SLATE, fill_opacity=1.0)
                        for f in hs]).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
        code.move_to(P([-4.0, -0.4, 0], [0, 1.15, 0]))
        a1 = _arrow(q.get_bottom(), code.get_top(), color=INK, buff=0.12)
        cl = _cite("the question, as numbers").next_to(code, DOWN, buff=0.15)
        c.cue("list of numbers", GrowArrow(a1), LaggedStart(*[GrowFromEdge(b, DOWN) for b in code], lag_ratio=0.08), FadeIn(cl), rt=0.8)

        lib = _shelf(3, P(5, 4), P(0.5, 0.42), P(0.66, 0.52), P(0.18, 0.12)).move_to(P([1.9, 0.4, 0], [0, -0.55, 0]))
        hit = [1, 7, 13] if not PORTRAIT else [1, 6, 10]
        c.cue("closest match", FadeIn(lib), *[lib[i][0].animate.set_stroke(TEAL, width=3.2) for i in hit], rt=0.8)

        keep = VGroup(*[_page(P(0.5, 0.42), P(0.66, 0.52), TEAL) for _ in hit]).arrange(P(DOWN, RIGHT), buff=P(0.18, 0.25))
        keep.move_to(P([5.6, 0.4, 0], [0, -2.2, 0]))
        for p in keep:
            p[0].set_stroke(TEAL, width=3.2)
        kl = _cite("kept: the closest few").next_to(keep, DOWN if not PORTRAIT else RIGHT, buff=0.15)
        kl.next_to(keep, DOWN, buff=0.12)
        if not PORTRAIT:
            kl.align_to(keep, RIGHT)
        c.cue("just a handful", *[TransformFromCopy(lib[i], k) for i, k in zip(hit, keep)], FadeIn(kl), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — the writer reads the question with those passages and answers from them.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Read(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("Then it writes")
        writer = _node("writer (language model)", P(3.6, 3.2), P(1.0, 0.8), stroke=SLATE, size=20).move_to(P(ORIGIN, UP * 0.15))
        src = _foot("generator: BART · Lewis et al., 2020")
        c.cue("Then a writer", Write(title), FadeIn(writer), FadeIn(src), rt=0.8)

        q = _node("question", P(2.4, 1.6), P(0.7, 0.55), stroke=INK, size=20)
        pages = VGroup(*[_page(P(0.5, 0.4), P(0.66, 0.5), TEAL) for _ in range(3)]).arrange(RIGHT, buff=0.15)
        ins = VGroup(q, pages).arrange(DOWN if not PORTRAIT else RIGHT, buff=0.3).move_to(P([-4.7, 0.0, 0], [0, 2.1, 0]))
        a1 = _arrow(ins.get_right() if not PORTRAIT else ins.get_bottom(), writer.get_left() if not PORTRAIT else writer.get_top(),
                    buff=0.15)
        c.cue("together with those", FadeIn(ins), GrowArrow(a1), rt=0.8)

        ans = _node("answer", P(2.4, 2.2), P(0.8, 0.62), stroke=TEAL).move_to(P([4.6, 0.6, 0], [0, -1.65, 0]))
        a2 = _arrow(writer.get_right() if not PORTRAIT else writer.get_bottom(), ans.get_left() if not PORTRAIT else ans.get_top(),
                    buff=0.15)
        refs = VGroup(*[_page(P(0.36, 0.3), P(0.46, 0.38), TEAL) for _ in range(3)]).arrange(RIGHT, buff=0.1)
        refs.next_to(ans, DOWN, buff=0.25)
        rl = _cite("from these passages").next_to(refs, DOWN, buff=0.1)
        c.cue("writes its answer", GrowArrow(a2), FadeIn(ans), FadeIn(refs), FadeIn(rl), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — Natural Questions, exact match: RAG 44.5% vs memory-only 11B 36.6%.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Result(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Real search questions, exactly right")
        rows = [("RAG · 626M parameters", 44.5, TEAL), ("memory only · 11B", 36.6, SLATE)]
        labs, tracks, bars, vals = _hbars(rows, 50, P(0.8, 1.3), P(1.5, 1.7), P(0.55, 0.45), P(-0.8, -1.7), P(5.0, 1.0))
        ax = _axis(P(-0.8, -1.7), P(5.0, 1.0), P(-1.3, -1.35), [(P(-0.8, -1.7) + k * (P(5.8, 2.7)) / 5, f"{k * 10}%")
                                                                for k in range(6)])
        src = _foot("Natural Questions, exact match · Lewis et al., 2020, Table 1")
        c.cue("On real", Write(title), Create(tracks), FadeIn(ax), FadeIn(labs[0]), FadeIn(src), rt=0.9)
        c.cue("forty-four and", GrowFromEdge(bars[0], LEFT), FadeIn(vals[0]), rt=0.8)
        c.cue("eighteen times as", FadeIn(labs[1]), rt=0.5)
        c.cue("under thirty-seven", GrowFromEdge(bars[1], LEFT), FadeIn(vals[1]), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — people judged factuality: RAG more factual 42.7%, memory-only 7.1%.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Factual(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("Which is more factual?")
        pa = _page(P(1.6, 1.2), P(1.9, 1.4), TEAL)
        pb = _page(P(1.6, 1.2), P(1.9, 1.4), SLATE)
        VGroup(pa, pb).arrange(RIGHT, buff=P(3.0, 1.2)).move_to(P(UP * 1.1, UP * 1.55))
        la = _cite("RAG").next_to(pa, UP, buff=0.1)
        lb = _cite("memory only").next_to(pb, UP, buff=0.1)
        vs = _t("?", size=36, color=INK, weight="BOLD").move_to(VGroup(pa, pb))
        src = _foot("Jeopardy question writing · RAG vs BART · Lewis et al., 2020, Table 4")
        x0, x1, y, h = -P(5.4, 1.9), P(5.4, 1.9), P(-1.15, -0.6), P(0.6, 0.5)
        track = Rectangle(width=x1 - x0, height=h, color=GHOST, stroke_width=1.4).move_to([(x0 + x1) / 2, y, 0])
        c.cue("On a writing", Write(title), FadeIn(pa), FadeIn(pb), FadeIn(la), FadeIn(lb), FadeIn(vs), Create(track),
              FadeIn(src), rt=0.9)

        u = (x1 - x0) / 100
        ra = _bar(x0, y, u * 42.7, h, TEAL)
        rl = _t("RAG more factual: 42.7%", size=20, color=TEAL, weight="BOLD")
        _fit(rl).next_to([x0, y - h / 2, 0], DOWN, buff=0.18, aligned_edge=LEFT)
        c.cue("more factual in", GrowFromEdge(ra, LEFT), FadeIn(rl), pa[0].animate.set_stroke(TEAL, width=3.2), rt=0.8)

        rb = _bar(x1 - u * 7.1, y, u * 7.1, h, SLATE)
        bl = _t("memory only: 7.1%", size=20, color=SLATE, weight="BOLD")
        _fit(bl).next_to(rl, DOWN, buff=0.12).align_to(track, RIGHT)
        mid = _cite("the rest: ties or no majority").next_to(track, UP, buff=0.12)
        c.cue("in just seven", GrowFromEdge(rb, RIGHT), FadeIn(bl), FadeIn(mid), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 / B08 — two libraries (2016, 2018) and 82 world leaders who changed.
# ─────────────────────────────────────────────────────────────────────────────
def _libs():
    a = _shelf(2, 3, P(0.5, 0.36), P(0.64, 0.46), P(0.14, 0.1), color=SLATE)
    b = _shelf(2, 3, P(0.5, 0.36), P(0.64, 0.46), P(0.14, 0.1), color=TEAL)
    a.move_to(P([-3.6, -1.0, 0], [-1.0, -0.9, 0])); b.move_to(P([3.6, -1.0, 0], [1.0, -0.9, 0]))
    la = _t("Wikipedia 2016", size=20, color=SLATE, weight="BOLD").next_to(a, UP, buff=0.15)
    lb = _t("Wikipedia 2018", size=20, color=TEAL, weight="BOLD").next_to(b, UP, buff=0.15)
    return VGroup(a, la), VGroup(b, lb)


class B07_Swap(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("Swap the library")
        A, B = _libs()
        src = _foot("index hot-swapping · Lewis et al., 2020, §4.5")
        c.cue("The library can", Write(title), FadeIn(A), FadeIn(B), FadeIn(src), rt=0.9)

        dots = VGroup(*[Dot(radius=P(0.07, 0.055), color=INK) for _ in range(82)])
        dots.arrange_in_grid(P(6, 9), P(14, 10), buff=P(0.17, 0.13)).move_to(P(UP * 1.55, UP * 1.75))
        dl = _cite("82 world leaders who changed between 2016 and 2018").next_to(dots, DOWN, buff=0.15)
        _fit(dl)
        c.cue("eighty-two world leaders", LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.01), FadeIn(dl), rt=0.9)

        ra = _t("2016 leaders: 70%", size=22, color=SLATE, weight="BOLD").next_to(A, DOWN, buff=0.25)
        rb = _t("2018 leaders: 68%", size=22, color=TEAL, weight="BOLD").next_to(B, DOWN, buff=0.25)
        _fit(ra, P(5.0, 1.8)); _fit(rb, P(5.0, 1.8))
        ta, tb = _tick(color=SLATE).next_to(ra, DOWN, buff=0.12), _tick(color=TEAL).next_to(rb, DOWN, buff=0.12)
        c.cue("matching library", FadeIn(ra), FadeIn(rb), Create(ta), Create(tb), rt=0.8)
        c.finish()


class B08_Mismatch(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("The wrong year's library")
        A, B = _libs()
        for g in (A, B):
            g.shift(UP * P(1.35, 1.95))
        src = _foot("Lewis et al., 2020, §4.5")
        pa, pb = A.get_center(), B.get_center()
        self.add(A, B)
        c.cue("Give it the", Write(title), A.animate.move_to(pb), B.animate.move_to(pa), FadeIn(src), rt=1.0)

        ra = _t("2016 leaders: 12%", size=22, color=CRIMSON, weight="BOLD").next_to([pa[0], pa[1] - P(1.05, 0.9), 0], DOWN, buff=0)
        rb = _t("2018 leaders: 4%", size=22, color=CRIMSON, weight="BOLD").next_to([pb[0], pb[1] - P(1.05, 0.9), 0], DOWN, buff=0)
        _fit(ra, P(5.0, 1.7)); _fit(rb, P(5.0, 1.7))
        xa, xb = _xmark().next_to(ra, DOWN, buff=0.12), _xmark().next_to(rb, DOWN, buff=0.12)
        c.cue("twelve percent", FadeIn(ra), Create(xa), rt=0.5, until="and four")
        c.cue("and four", FadeIn(rb), Create(xb), rt=0.5)

        old = _page(P(0.7, 0.55), P(0.9, 0.7), SLATE).move_to(P([-2.2, -2.05, 0], [-1.4, -1.95, 0]))
        ol = _cite("2016 passage").next_to(old, LEFT if not PORTRAIT else UP, buff=0.12)
        ans = _node("an out-of-date answer", P(3.6, 2.0), P(0.72, 0.6), stroke=CRIMSON, size=18).move_to(P([2.4, -2.05, 0], [0.75, -1.95, 0]))
        a1 = _arrow(old.get_right(), ans.get_left(), color=CRIMSON, buff=0.12)
        c.cue("out of date", FadeIn(old), FadeIn(ol), GrowArrow(a1), FadeIn(ans), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — only as good as the search and the library.
# ─────────────────────────────────────────────────────────────────────────────
class B09_Limits(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("Only as good as what it finds")
        boxes, arrows = _pipeline(["search", "library", "answer"], P(2.8, 2.0), P(1.0, 0.75), P(1.2, 0.6), PORTRAIT)
        g = VGroup(boxes, arrows).move_to(P([0, 0.75, 0], [-0.75, 0.45, 0]))
        src = _foot("Lewis et al., 2020 · Broader Impact")
        c.cue("So retrieval is", Write(title), FadeIn(boxes), *[GrowArrow(a) for a in arrows], FadeIn(src), rt=0.9)

        def note(box, text, color):
            t = _cite(text) if PORTRAIT else _t(text, size=20, color=color, weight="BOLD")
            if PORTRAIT:
                t.set_color(color)
                return _fit(t, 1.3).next_to(box, RIGHT, buff=0.15)
            return t.next_to(box, DOWN, buff=0.35)

        miss = _page(P(0.55, 0.36), P(0.7, 0.46), TEAL)
        n1 = note(boxes[0], "right passage, missed", CRIMSON)
        miss.next_to(n1, DOWN, buff=0.15) if not PORTRAIT else miss.next_to(n1, DOWN, buff=0.08)
        c.cue("isn't found", FadeIn(n1), FadeIn(miss), boxes[0][0].animate.set_stroke(CRIMSON), rt=0.7)
        n2 = note(boxes[1], "wrong or biased source", CRIMSON)
        c.cue("wrong or biased", FadeIn(n2), boxes[1][0].animate.set_stroke(CRIMSON), rt=0.7)
        n3 = note(boxes[2], "a wrong answer", CRIMSON)
        xm = _xmark().next_to(n3, DOWN, buff=0.15)
        c.cue("can be too", FadeIn(n3), Create(xm), boxes[2][0].animate.set_stroke(CRIMSON), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — an answer is only as current and reliable as its sources: check them.
# ─────────────────────────────────────────────────────────────────────────────
class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("Check the sources")
        ans = _node("answer", P(4.2, 2.6), P(1.0, 0.7), stroke=INK).move_to(P(UP * 1.55, UP * 1.9))
        srcs = VGroup(*[_page(P(1.25, 0.6), P(1.55, 0.78), SLATE) for _ in range(3)]).arrange(RIGHT, buff=P(2.5, 0.35))
        srcs.move_to(P(DOWN * 0.55, DOWN * 0.1))
        links = VGroup(*[Arrow(s.get_top(), ans.get_bottom() + RIGHT * P(1.4, 0.55) * (k - 1), buff=0.12, color=SLATE, stroke_width=2.0,
                           tip_length=0.18, max_tip_length_to_length_ratio=0.2) for k, s in enumerate(srcs)])
        foot = _foot("Lewis et al., 2020 · the answer follows its sources")
        tags = VGroup(_cite("current?"), _cite("reliable?"), _cite("on topic?"))
        for t, s in zip(tags, srcs):
            t.next_to(s, DOWN, buff=0.15)
        c.cue("When an AI", Write(title), FadeIn(ans), FadeIn(srcs), *[GrowArrow(a) for a in links], FadeIn(tags), FadeIn(foot), rt=0.9)

        c.cue("as reliable", *[s[0].animate.set_stroke(TEAL, width=3.0) for s in srcs], *[t.animate.set_color(TEAL) for t in tags], rt=0.8)

        mag = _magnifier(P(1.3, 0.9), color=TEAL).next_to(srcs, RIGHT if not PORTRAIT else DOWN, buff=P(0.4, 0.55))
        if PORTRAIT:
            mag.next_to(tags, DOWN, buff=0.3)
        msg = _t("check what it found", size=26, color=TEAL, weight="BOLD")
        _fit(msg).next_to(foot, UP, buff=P(0.35, 0.3))
        c.cue("Check what it", Create(mag), FadeIn(msg), rt=0.8)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), ["Look It Up First"], "how AI answers from sources")
