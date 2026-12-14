"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-lost-middle ("The Middle Gets Lost").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-lost-middle/vertical")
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



import numpy as np

# ── shared for this reel: the accuracy-by-position chart (data: Liu et al., Table 6) ──────────
POS = [1, 5, 10, 15, 20]
GPT35 = [75.8, 57.2, 53.8, 55.4, 63.2]
CLOSED = 56.1


class _Chart:
    """Accuracy (%) against the answer's position. Labels sit outside the plot, never on a line."""

    def __init__(self, x0, x1, y0, y1, lo=40, hi=80):
        self.x0, self.x1, self.y0, self.y1, self.lo, self.hi = x0, x1, y0, y1, lo, hi
        xa = Line([x0, y0, 0], [x1, y0, 0], color=SOFT, stroke_width=1.8)
        ya = Line([x0, y0, 0], [x0, y1, 0], color=SOFT, stroke_width=1.8)
        self.axes = VGroup(xa, ya)
        for p in POS:
            x = self.x(p)
            self.axes.add(Line([x, y0 - 0.07, 0], [x, y0 + 0.07, 0], color=SOFT, stroke_width=1.8))
            self.axes.add(_cite(str(p)).move_to([x, y0 - 0.28, 0]))
        for v in (lo, (lo + hi) // 2, hi):
            y = self.y(v)
            self.axes.add(Line([x0 - 0.07, y, 0], [x0 + 0.07, y, 0], color=SOFT, stroke_width=1.8))
            self.axes.add(_cite(f"{v}%").next_to([x0 - 0.1, y, 0], LEFT, buff=0.06))
        self.xlab = _cite("position of the answer, out of 20").next_to([0.5 * (x0 + x1), y0 - 0.28, 0], DOWN, buff=0.22)

    def x(self, p):
        return self.x0 + 0.55 + (self.x1 - self.x0 - 1.0) * (p - 1) / 19

    def y(self, v):
        return self.y0 + (self.y1 - self.y0) * (v - self.lo) / (self.hi - self.lo)

    def pt(self, p, v):
        return np.array([self.x(p), self.y(v), 0])

    def dots(self, vals, color=SLATE, r=0.075):
        return VGroup(*[Dot(self.pt(p, v), radius=r, color=color) for p, v in zip(POS, vals)])

    def curve(self, vals, color=TEAL, width=3.5):
        return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
            [self.pt(p, v) for p, v in zip(POS, vals)])


def _tile(w, h, num=None, stroke=INK):
    card = RoundedRectangle(corner_radius=0.06, width=w, height=h, color=stroke, stroke_width=1.6, fill_opacity=0.0)
    if num is None:
        lines = _bars(3, w * 0.62, h=0.05, gap=h * 0.13, color=GHOST, widths=[1.0, 0.75, 0.9]).move_to(card)
        return VGroup(card, lines)
    return VGroup(card, _t(str(num), size=17, color=SOFT).move_to(card))


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — the test: one question, twenty documents, one holds the answer.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Test(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("The test")
        q = _node("a question", P(4.2, 3.2), P(0.75, 0.55), stroke=SLATE, size=24).move_to(P(UP * 1.85, UP * 2.3))
        src = _cite("Liu et al., 2023 · Lost in the Middle (TACL)").to_edge(DOWN, buff=P(0.65, 0.65))
        c.cue("In a study", Write(title), FadeIn(q), FadeIn(src), rt=0.8)

        tiles = VGroup(*[_tile(P(0.92, 0.7), P(1.05, 0.66)) for _ in range(20)])
        tiles.arrange_in_grid(rows=P(2, 5), cols=P(10, 4), buff=P(0.2, 0.13)).move_to(P(DOWN * 0.3, DOWN * 0.35))
        c.cue("twenty documents", LaggedStart(*[FadeIn(t, shift=DOWN * 0.15) for t in tiles], lag_ratio=0.04), rt=1.0)

        k = P(13, 9)
        ans = tiles[k]
        al = _t("the answer", size=20, color=TEAL, weight="BOLD").next_to(tiles, DOWN, buff=0.22)
        al.set_x(ans.get_x())
        c.cue("Only one document", ans[0].animate.set_stroke(color=TEAL, width=4), ans[1].animate.set_color(TEAL),
              FadeIn(al), rt=0.6)

        others = VGroup(*[t for i, t in enumerate(tiles) if i != k])
        dl = _cite("19 distractors: on topic, no answer").next_to(tiles, DOWN, buff=0.22)
        dl.align_to(tiles, RIGHT if not PORTRAIT else LEFT)
        if PORTRAIT:
            al.next_to(tiles, DOWN, buff=0.18).align_to(tiles, RIGHT)
            dl.next_to(al, DOWN, buff=0.1).align_to(tiles, RIGHT)
        c.cue("other nineteen", *[t[0].animate.set_stroke(SOFT, 1.4) for t in others], FadeIn(dl), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — move the answer: position 1, 5, 10, 15, 20; nothing else changes.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Move(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("Move the answer")
        q = _node("same question", P(4.0, 3.2), P(0.7, 0.55), stroke=SLATE, size=22).move_to(P(UP * 1.75, UP * 2.3))
        tiles = VGroup(*[_tile(P(0.5, 0.62), P(0.72, 0.62), num=i + 1) for i in range(20)])
        tiles.arrange_in_grid(rows=P(1, 4), cols=P(20, 5), buff=P(0.09, 0.14)).move_to(P(UP * 0.2, UP * 0.1))
        leg = _cite("teal = the document with the answer").to_edge(DOWN, buff=P(0.65, 0.7))
        c.cue("Then they moved", Write(title), FadeIn(q), LaggedStart(*[FadeIn(t) for t in tiles], lag_ratio=0.03),
              FadeIn(leg), rt=0.9)

        hl = RoundedRectangle(corner_radius=0.08, width=tiles[0].width + 0.12, height=tiles[0].height + 0.12,
                              color=TEAL, stroke_width=5).move_to(tiles[0])
        c.cue("First in the", Create(hl), tiles[0][1].animate.set_color(TEAL), rt=0.5)
        prev = 0
        for word, n, nxt in (("fifth", 4, "tenth"), ("tenth", 9, "fifteenth"), ("fifteenth", 14, "and last"),
                             ("and last", 19, "Only the position")):
            c.cue(word, hl.animate.move_to(tiles[n]), tiles[prev][1].animate.set_color(SOFT),
                  tiles[n][1].animate.set_color(TEAL), rt=0.4, until=nxt)
            prev = n

        only = _t("only the position changes", size=26, color=TEAL, weight="BOLD")
        _fit(only).next_to(tiles, DOWN, buff=P(0.55, 0.5))
        ul = Line(only.get_corner(DL) + DOWN * 0.1, only.get_corner(DR) + DOWN * 0.1, color=TEAL, stroke_width=2.5)
        c.cue("Only the position", FadeIn(only, shift=UP * 0.2), Create(ul), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — first vs. middle: 75.8% vs. 53.8% (GPT-3.5-Turbo, 20 documents).
# ─────────────────────────────────────────────────────────────────────────────
class B03_Result(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("First vs. middle")
        x0, x1 = P(-2.6, -1.75), P(5.6, 1.6)
        unit = (x1 - x0) / 100
        ys = P([0.85, -0.65], [1.0, -0.6])
        bh = P(0.6, 0.42)
        tracks = VGroup(*[Rectangle(width=x1 - x0, height=bh, color=GHOST, stroke_width=1.6)
                          .move_to([0.5 * (x0 + x1), y, 0]) for y in ys])
        labs = VGroup(_t("answer first", size=24, color=INK), _t("answer in the middle", size=24, color=INK))
        for lab, y in zip(labs, ys):
            if PORTRAIT:
                lab.next_to([x0, y + bh / 2, 0], UP, buff=0.12, aligned_edge=LEFT)
            else:
                lab.next_to([x0, y, 0], LEFT, buff=0.25)
        ax = _axis(x0, x1, P(-1.65, -1.55), [(x0 + unit * v, f"{v}%") for v in (0, 25, 50, 75, 100)])
        src = _cite("GPT-3.5-Turbo · 20 documents · Liu et al., 2023").to_edge(DOWN, buff=P(0.65, 0.7))
        _fit(src)
        c.cue("With the answer", Write(title), Create(tracks), FadeIn(labs), Create(ax), FadeIn(src), rt=0.8)

        b1 = _bar(x0, ys[0], unit * 75.8, bh, TEAL)
        v1 = _t("75.8%", size=26, color=BG, weight="BOLD").move_to(b1.get_right() + LEFT * P(0.75, 0.55))
        c.cue("three times in four", GrowFromEdge(b1, LEFT), FadeIn(v1), rt=0.8)

        b2 = _bar(x0, ys[1], unit * 53.8, bh, CRIMSON)
        v2 = _t("53.8%", size=26, color=BG, weight="BOLD").move_to(b2.get_right() + LEFT * P(0.75, 0.55))
        c.cue("just over half", GrowFromEdge(b2, LEFT), FadeIn(v2), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — the U: accuracy at positions 1, 5, 10, 15, 20.
# ─────────────────────────────────────────────────────────────────────────────
class B04_UShape(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("Accuracy by position")
        ch = _Chart(P(-4.6, -1.35), P(4.6, 1.9), P(-1.9, -1.55), P(1.95, 2.0))
        dots = ch.dots(GPT35)
        src = _cite("GPT-3.5-Turbo · 20 documents · Liu et al., 2023").to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("Plot every position", Write(title), Create(ch.axes), FadeIn(ch.xlab), FadeIn(dots), FadeIn(src), rt=0.9)

        cv = ch.curve(GPT35)
        c.cue("make a U", Create(cv), rt=0.8)

        r1 = Circle(radius=0.17, color=TEAL, stroke_width=3).move_to(dots[0])
        l1 = _t("75.8%", size=22, color=TEAL, weight="BOLD").next_to(r1, UP, buff=0.08).shift(RIGHT * 0.22)
        c.cue("Strongest at the", Create(r1), FadeIn(l1), rt=0.5)

        r5 = Circle(radius=0.17, color=TEAL, stroke_width=3).move_to(dots[4])
        l5 = _t("63.2%", size=22, color=TEAL, weight="BOLD").next_to(r5, UP, buff=0.08)
        c.cue("better again", Create(r5), FadeIn(l5), rt=0.5)

        mid = DashedVMobject(RoundedRectangle(corner_radius=0.1, width=ch.x(15) - ch.x(5) + 0.55,
                                              height=ch.y(60) - ch.y(51)), num_dashes=36).set_stroke(CRIMSON, 2.4)
        mid.move_to([ch.x(10), 0.5 * (ch.y(60) + ch.y(51)), 0])
        ml = _t("the middle sags", size=22, color=CRIMSON, weight="BOLD").next_to(mid, DOWN, buff=0.1)
        c.cue("a sag", Create(mid), FadeIn(ml), VGroup(dots[1], dots[2], dots[3]).animate.set_color(CRIMSON), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — worse than nothing: no documents 56.1% vs. answer in the middle 53.8%.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Worse(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Worse than no documents")
        ch = _Chart(P(-4.6, -1.35), P(4.6, 1.9), P(-1.6, -1.15), P(2.05, 2.1))
        dots = ch.dots(GPT35, color=GHOST)
        cv = ch.curve(GPT35, color=GHOST, width=3)
        c.cue("Here's the strange", Write(title), Create(ch.axes), FadeIn(ch.xlab), Create(cv), FadeIn(dots), rt=0.8)

        y = ch.y(CLOSED)
        dl = DashedLine([ch.x0, y, 0], [ch.x1, y, 0], color=SLATE, stroke_width=3, dash_length=0.12)
        sw = DashedLine(ORIGIN, RIGHT * 0.6, color=SLATE, stroke_width=3, dash_length=0.12)
        lt = _t("no documents, from memory alone", size=21, color=SLATE)
        leg = VGroup(sw, lt).arrange(RIGHT, buff=0.15)
        _fit(leg, 2 * XS - 0.3).next_to(ch.xlab, DOWN, buff=P(0.3, 0.35)).set_x(0)
        c.cue("no documents at", Create(dl), FadeIn(leg), rt=0.7)

        val = _t("56.1%", size=24, color=SLATE, weight="BOLD").next_to(leg, RIGHT if not PORTRAIT else DOWN, buff=0.2)
        c.cue("fifty-six percent", FadeIn(val, scale=1.2), rt=0.5)

        md = Dot(ch.pt(10, 53.8), radius=0.12, color=CRIMSON)
        ml = _t("answer in the middle: 53.8%", size=22, color=CRIMSON, weight="BOLD")
        _fit(ml, 2 * XS - 0.4).next_to(md, DOWN, buff=0.18)
        if PORTRAIT:
            ml.next_to(val, DOWN, buff=0.15).set_x(0)
        c.cue("did worse than", FadeIn(md, scale=1.6), FadeIn(ml), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — not one model: four models dip; long-input versions overlap the originals.
# ─────────────────────────────────────────────────────────────────────────────
MODELS = [("GPT-3.5-Turbo", [75.8, 57.2, 53.8, 55.4, 63.2], [75.7, 57.3, 54.1, 55.4, 63.1], "16K version"),
          ("Claude-1.3", [59.9, 55.9, 56.8, 57.2, 60.1], [59.8, 55.9, 57.0, 57.4, 60.0], "100K version"),
          ("MPT-30B-Instruct", [53.7, 51.8, 52.2, 52.7, 56.3], None, None),
          ("LongChat-13B (16K)", [68.6, 57.4, 55.3, 52.5, 55.0], None, None)]


class B06_Models(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("Not just one model")
        fw, fh = P(2.75, 1.78), P(2.5, 1.85)
        frames = VGroup(*[_card(fw, fh, stroke=SOFT, width=1.4) for _ in MODELS])
        frames.arrange_in_grid(rows=P(1, 2), cols=P(4, 2), buff=P(0.32, (0.2, 0.75))).move_to(P(DOWN * 0.15, DOWN * 0.15))
        names = VGroup(*[_fit(_t(n, size=19, color=INK, weight="BOLD"), fw) .next_to(f, UP, buff=0.1)
                         for (n, *_), f in zip(MODELS, frames)])
        src = _cite("20 documents · Liu et al., 2023, Table 6").to_edge(DOWN, buff=P(0.65, 0.65))
        c.cue("It wasn't just", Write(title), LaggedStart(*[Create(f) for f in frames], lag_ratio=0.15), FadeIn(names),
              FadeIn(src), rt=0.9)

        def mini(f, vals, color, width):
            l, r = f.get_left()[0] + 0.25, f.get_right()[0] - 0.25
            b, t = f.get_bottom()[1] + 0.25, f.get_top()[1] - 0.25
            pts = [[l + (r - l) * (p - 1) / 19, b + (t - b) * (v - 50) / 28, 0] for p, v in zip(POS, vals)]
            return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)

        curves = VGroup(*[mini(f, v, TEAL, 3.2) for f, (_, v, *_) in zip(frames, MODELS)])
        c.cue("dipped in the", LaggedStart(*[Create(cv) for cv in curves], lag_ratio=0.2), rt=1.0)

        longs, tags = VGroup(), VGroup()
        for f, (_, _, lv, tag) in zip(frames, MODELS):
            if lv:
                longs.add(DashedVMobject(mini(f, lv, CRIMSON, 2.4), num_dashes=22))
                tags.add(_fit(_cite(tag), fw - 0.2).next_to(f, DOWN, buff=0.1))
        c.cue("versions built", LaggedStart(*[Create(x) for x in longs], lag_ratio=0.3), FadeIn(tags), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — people too: the serial position effect.
# ─────────────────────────────────────────────────────────────────────────────
class B07_People(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("People do this too")
        items = ["apple", "river", "candle", "mirror", "garden", "pencil", "window", "ladder", "button"]
        words = VGroup(*[_node(w, P(1.2, 1.5), P(0.62, 0.37), stroke=INK, size=19) for w in items])
        words.arrange(P(RIGHT, DOWN), buff=P(0.14, 0.07)).move_to(P(UP * 1.3, [-0.95, 0.3, 0]))
        lab = _cite("a list to remember").next_to(words, UP, buff=0.12)
        mem = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=P(7.0, 1.75), height=P(1.0, 2.3)),
                             num_dashes=60).set_stroke(GHOST, 2)
        mem.move_to(P([0.9, -0.85, 0], [1.05, 0.3, 0]))
        pers = _person(P(0.75, 0.5)).next_to(mem, LEFT if not PORTRAIT else UP, buff=P(0.35, 0.25))
        meml = _cite("recalled").next_to(mem, DOWN, buff=0.1)
        c.cue("The authors point", Write(title), LaggedStart(*[FadeIn(w) for w in words], lag_ratio=0.06), FadeIn(lab),
              Create(mem), FadeIn(pers), FadeIn(meml), rt=0.9)

        first, last = words[0].copy(), words[-1].copy()
        for w in (first, last):
            w[0].set_stroke(TEAL, 3); w[1].set_color(TEAL)
        tgt = VGroup(first.copy(), last.copy()).arrange(P(RIGHT, DOWN), buff=0.3).move_to(mem)
        c.cue("first and", Transform(first, tgt[0]), Transform(last, tgt[1]),
              VGroup(*words[1:-1]).animate.set_color(SOFT),
              words[0][0].animate.set_stroke(TEAL, 3), words[-1][0].animate.set_stroke(TEAL, 3), rt=0.9)

        name = _t("the serial position effect", size=28, color=TEAL, weight="BOLD")
        _fit(name).to_edge(DOWN, buff=P(1, 1.15))
        src = _cite("Murdock, 1962 · cited by Liu et al., 2023").next_to(name, DOWN, buff=0.12)
        c.cue("serial position effect", FadeIn(name, shift=UP * 0.2), FadeIn(src), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — why it matters: long inputs are ordinary; use is uneven.
# ─────────────────────────────────────────────────────────────────────────────
def _stack(s, color=INK):
    return VGroup(*[_card(s, s * 0.32, stroke=color, width=1.4).shift(DOWN * i * s * 0.4) for i in range(3)])


def _folder(s, color=INK):
    body = Rectangle(width=s, height=s * 0.62, color=color, stroke_width=1.6)
    tab = Rectangle(width=s * 0.38, height=s * 0.12, color=color, stroke_width=1.6)
    tab.next_to(body, UP, buff=0).align_to(body, LEFT)
    return VGroup(body, tab)


class B08_Matters(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Long prompts are ordinary")
        model = _node("model", P(2.4, 1.6), P(1.0, 0.7), stroke=SLATE, size=24).move_to(P([4.0, 1.1, 0], [0, 0.55, 0]))
        n = 10
        bw = P(1.05, 0.36)
        segs = VGroup(*[Rectangle(width=bw, height=P(0.5, 0.4), color=SLATE, stroke_width=1.4) for _ in range(n)])
        segs.arrange(RIGHT, buff=0.02).move_to(P(DOWN * 1.55, DOWN * 1.15))
        st = _cite("start").next_to(segs, DOWN, buff=0.12).align_to(segs, LEFT)
        en = _cite("end").next_to(segs, DOWN, buff=0.12).align_to(segs, RIGHT)
        cap = _cite("how well each part of the prompt is used").next_to(segs, UP, buff=0.12)
        _fit(cap)
        c.cue("That matters", Write(title), FadeIn(model), Create(segs), FadeIn(st), FadeIn(en), FadeIn(cap), rt=0.8)

        s = P(1.0, 0.7)
        icons = [_stack(s), _page(s * 0.8, s * 1.05), _folder(s)]
        names = ["search results", "a contract", "notes"]
        xs = P([-4.9, -2.6, -0.3], [-1.35, 0.0, 1.35])
        y = P(1.2, 2.25)
        grp = VGroup()
        for anchor, ic, nm, x in zip(("search results", "a contract", "folder full"), icons, names, xs):
            ic.move_to([x, y, 0])
            lb = _cite(nm).next_to(ic, DOWN, buff=0.12)
            grp.add(VGroup(ic, lb))
            c.cue(anchor, FadeIn(ic, shift=DOWN * 0.2), FadeIn(lb), rt=0.4)

        if PORTRAIT:
            arr = _arrow(grp.get_bottom() + DOWN * 0.02, model.get_top(), buff=0.08)
        else:
            arr = _arrow([grp.get_right()[0] + 0.1, y, 0], model.get_left(), buff=0.08)
        c.cue("takes in all", GrowArrow(arr), model[0].animate.set_stroke(TEAL, 2.6), rt=0.6)

        strength = [1.0, 0.75, 0.4, 0.25, 0.2, 0.2, 0.3, 0.45, 0.6, 0.85]
        fills = [sg.animate.set_fill(TEAL if v > 0.5 else (CRIMSON if v < 0.3 else SLATE), opacity=0.25 + 0.6 * v)
                 for sg, v in zip(segs, strength)]
        c.cue("equally well", *fills, rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — one fix: ask before as well as after (query-aware contextualization).
# ─────────────────────────────────────────────────────────────────────────────
class B09_Fix(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("Ask first, too")
        docs = VGroup(*[_tile(P(0.7, 0.62), P(0.82, 0.6)) for _ in range(5)]).arrange(P(RIGHT, RIGHT), buff=0.1)
        docs.move_to(P(UP * 1.25, UP * 1.55))
        q2 = _node("question", P(1.7, 1.45), P(0.62, 0.48), stroke=SLATE, size=20)
        q1 = q2.copy().set_color(TEAL)
        if PORTRAIT:
            q2.next_to(docs, DOWN, buff=0.2); q1.next_to(docs, UP, buff=0.2)
        else:
            q2.next_to(docs, RIGHT, buff=0.3); q1.next_to(docs, LEFT, buff=0.3)
        ry = P([-0.75, -1.85], [-0.55, -1.75])
        rl = VGroup(_t("simple lookup task", size=22), _t("harder questions", size=22))
        slots = VGroup(*[Circle(radius=0.22, color=GHOST, stroke_width=2) for _ in ry])
        for lab, sl, yy in zip(rl, slots, ry):
            if PORTRAIT:
                lab.move_to([-1.9 + lab.width / 2, yy + 0.38, 0]); sl.move_to([-1.6, yy - 0.12, 0])
            else:
                lab.move_to([-1.6 - lab.width / 2, yy, 0]); sl.move_to([-0.9, yy, 0])
        src = _cite("query-aware contextualization · Liu et al., 2023").to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("One change helped", Write(title), FadeIn(docs), FadeIn(q2), FadeIn(rl), Create(slots), FadeIn(src), rt=0.8)

        c.cue("before the documents", FadeIn(q1, shift=RIGHT * 0.3 if not PORTRAIT else DOWN * 0.2), rt=0.6)

        tk = _tick(0.36).move_to(slots[0])
        r1 = _t("nearly perfect", size=24, color=TEAL, weight="BOLD").next_to(slots[0], RIGHT, buff=0.3)
        c.cue("nearly perfect", Create(tk), slots[0].animate.set_stroke(TEAL), FadeIn(r1), rt=0.6)

        dash = Line(LEFT * 0.14, RIGHT * 0.14, color=SOFT, stroke_width=4).move_to(slots[1])
        r2 = _t("little change", size=24, color=SOFT, weight="BOLD").next_to(slots[1], RIGHT, buff=0.3)
        c.cue("helped much less", Create(dash), slots[1].animate.set_stroke(SOFT), FadeIn(r2), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — in practice: put what matters at the start or the end; ask up front.
# ─────────────────────────────────────────────────────────────────────────────
class B10_Practice(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("In practice")
        fw, fh = P(7.4, 2.3), P(4.3, 4.6)
        frame = _card(fw, fh, stroke=INK, width=1.8).move_to(P([-1.7, -0.25, 0], [-0.75, -0.2, 0]))
        top = Rectangle(width=fw - 0.3, height=P(0.7, 0.75), color=GHOST, stroke_width=2).move_to(frame.get_top() + DOWN * P(0.55, 0.6))
        bot = Rectangle(width=fw - 0.3, height=P(0.7, 0.75), color=GHOST, stroke_width=2).move_to(frame.get_bottom() + UP * P(0.55, 0.6))
        midb = _bars(5, fw * 0.75, h=0.08, gap=P(0.28, 0.42), color=GHOST).move_to(frame)
        fl = _cite("a long prompt").next_to(frame, UP, buff=0.1).align_to(frame, LEFT)
        base = _cite("from Liu et al., 2023").to_edge(DOWN, buff=0.65)
        c.cue("So when it", Write(title), Create(frame), Create(top), Create(bot), FadeIn(midb), FadeIn(fl), FadeIn(base), rt=0.8)

        lx = frame.get_right()[0] + P(0.4, 0.15)
        t1 = _t("what matters", size=22, color=TEAL, weight="BOLD")
        t2 = t1.copy()
        if PORTRAIT:
            t1 = _fit(_t("what\nmatters", size=22, color=TEAL, weight="BOLD")); t2 = t1.copy()
        t1.move_to([lx + t1.width / 2, top.get_y(), 0]); t2.move_to([lx + t2.width / 2, bot.get_y(), 0])
        c.cue("start or the", top.animate.set_stroke(TEAL, 3), bot.animate.set_stroke(TEAL, 3), FadeIn(t1), FadeIn(t2), rt=0.6)

        qc = _node("your question", fw - 0.7, P(0.45, 0.48), stroke=TEAL, size=19).move_to(top)
        c.cue("asking up front", FadeIn(qc, shift=DOWN * 0.15), rt=0.6)

        note = _cite("the study tested 2023 models; newer ones may dip less").to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(note)
        c.cue("Newer ones", ReplacementTransform(base, note), rt=0.6)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["The Middle Gets Lost"], ["The Middle", "Gets Lost"]),
               "why AI misses what sits in the middle of a long prompt")
