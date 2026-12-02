"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-copies-of-copies ("Copies of Copies").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-copies-of-copies/vertical")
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
import textwrap
import numpy as np


def _fit(m, w=None):   # this reel: default leaves a margin inside the safe width
    w = w or 2 * XS - 0.2
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def _foot(text):
    return _fit(_cite(text)).to_edge(DOWN, buff=0.7)


def _say(text, w, color=INK, size=20, stroke=None):
    """A text card: wrapped text inside a rounded box."""
    t = _t(text, size=size, color=color)
    _fit(t, w - 0.4)
    box = RoundedRectangle(corner_radius=0.15, width=w, height=t.height + 0.4, color=stroke or color, stroke_width=2.0)
    return VGroup(box, t.move_to(box))


def _wrap(s, n):
    return "\n".join(textwrap.wrap(s, n))


def _bell(cx, by, W, H, s=1.0, lo=-3.4, hi=3.4, n=70, color=SLATE, width=3.2, shift=0.0):
    """A bell curve as a smooth line: width W on screen for x in [lo, hi], peak height H above the baseline y=by."""
    sx = W / (hi - lo)
    pts = [np.array([cx + shift + x * sx, by + H * math.exp(-(x * x) / (2 * s * s)), 0.0])
           for x in np.linspace(lo, hi, n)]
    m = VMobject(color=color, stroke_width=width)
    m.set_points_smoothly(pts)
    return m


def _tails(cx, by, W, H, s=1.0, xc=1.9, lo=-3.4, hi=3.4, n=24, color=CRIMSON, opacity=0.45):
    """Two filled slivers under the curve beyond +/- xc: the tails."""
    sx = W / (hi - lo)
    out = VGroup()
    for a, b in ((lo, -xc), (xc, hi)):
        xs = np.linspace(a, b, n)
        top = [np.array([cx + x * sx, by + H * math.exp(-(x * x) / (2 * s * s)), 0.0]) for x in xs]
        base = [np.array([cx + b * sx, by, 0.0]), np.array([cx + a * sx, by, 0.0])]
        out.add(Polygon(*(top + base), color=color, stroke_width=0, fill_color=color, fill_opacity=opacity))
    return out


def _baseline(cx, by, W):
    return Line([cx - W / 2 - 0.2, by, 0], [cx + W / 2 + 0.2, by, 0], color=SOFT, stroke_width=1.8)


def _dots_row(cx, by, W, vals, lo=-3.4, hi=3.4, tail_cut=1.9):
    sx = W / (hi - lo)
    g = VGroup()
    for v in vals:
        col = CRIMSON if abs(v) >= tail_cut else SOFT
        g.add(Dot(point=[cx + v * sx, by, 0], radius=0.07, color=col))
    return g


SAMPLES = [-0.2, 0.3, -0.6, 0.7, -1.0, 0.1, 1.1, -0.4, 0.5, -0.8, 0.9, 0.0, -1.3, 1.4, 0.4, -0.1, -1.6,
           1.6, 0.2, -0.5, 0.8, -2.5, 2.6, -0.3, 1.0]


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — the chain: human data -> model 0 -> its text -> model 1 -> ... -> model n.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Chain(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("A chain of models")
        human = VGroup(_page(P(0.9, 0.7), P(1.15, 0.85), color=TEAL), _cite("human text").set_color(TEAL))
        human[1].next_to(human[0], DOWN, buff=0.12)
        sw, sh = P(1.55, 1.2), P(0.62, 0.5)
        m0 = _node("model 0", sw, sh)
        m1 = _node("model 1", sw, sh)
        m2 = _node("model 2", sw, sh)
        dots = _t("…", size=30, color=SLATE, weight="BOLD")
        mn = _node("model n", sw, sh)
        row = VGroup(human[0], m0, m1, m2, dots, mn)
        row.arrange(P(RIGHT, DOWN), buff=P(0.75, 0.42))
        row.move_to(P([0.0, 0.2, 0], [0, 0.2, 0]))
        human[1].next_to(human[0], P(DOWN, RIGHT), buff=0.12)
        arrs = []
        for a, b in zip(row[:-1], row[1:]):
            if PORTRAIT:
                arrs.append(_arrow(a.get_bottom(), b.get_top(), buff=0.06))
            else:
                arrs.append(_arrow(a.get_right(), b.get_left(), buff=0.06))
        src = _foot("Shumailov et al., Nature 631 (2024) · Fig. 1a")
        c.cue("Picture a chain", Write(title), FadeIn(human), GrowArrow(arrs[0]), FadeIn(m0), FadeIn(src), rt=0.9)

        tl = _cite("its text").set_color(SLATE)
        tl.next_to(arrs[1], P(DOWN, RIGHT), buff=0.1)
        c.cue("Its output trains", GrowArrow(arrs[1]), FadeIn(m1), FadeIn(tl), m0[0].animate.set_stroke(TEAL), rt=0.8)

        gl = _cite("generation 0, 1, 2 … n").set_color(SOFT)
        gl.next_to(row, DOWN, buff=P(0.5, 0.25))
        c.cue("generation after generation", GrowArrow(arrs[2]), FadeIn(m2), GrowArrow(arrs[3]), FadeIn(dots),
              GrowArrow(arrs[4]), FadeIn(mn), FadeIn(gl), rt=1.1)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — each copy is a little off: the tails are sampled less, then thin out.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Tails(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("Rare things fade first")
        W, H, by = P(8.4, 3.5), P(2.0, 1.9), P(-1.3, -0.9)
        axis = _baseline(0, by, W)
        g0 = _bell(0, by, W, H, s=1.0)
        l0 = _t("generation 0", size=22, color=SLATE, weight="BOLD").move_to(P([-4.2, 1.5, 0], [0, 2.2, 0]))
        src = _foot("illustrative curves · after Shumailov et al., 2024, Fig. 1a")
        c.cue("Each copy is", Write(title), Create(axis), Create(g0), FadeIn(l0), FadeIn(src), rt=1.0)

        tails = _tails(0, by, W, H, s=1.0)
        lab = _t("rare cases", size=22, color=CRIMSON, weight="BOLD").move_to(P([-3.6, by + 1.0, 0], [-1.35, by + 1.0, 0]))
        tick = Line(lab.get_bottom() + DOWN * 0.05, [lab.get_center()[0], by + 0.22, 0], color=CRIMSON, stroke_width=2.0)
        c.cue("Rare things get", FadeIn(tails), FadeIn(lab), Create(tick), rt=0.7)

        dots = _dots_row(0, by - 0.42, W, SAMPLES)
        dl = _cite("each dot: one sample drawn").move_to([0, by - 0.82, 0])
        c.cue("fewer of them", LaggedStart(*[FadeIn(d, scale=1.4) for d in dots], lag_ratio=0.03), FadeIn(dl), rt=1.0)

        g1 = _bell(0, by, W, H * 1.05, s=0.88, color=SLATE)
        g2 = _bell(0, by, W, H * 1.12, s=0.76, color=SLATE)
        g3 = _bell(0, by, W, H * 1.22, s=0.64, color=CRIMSON)
        l3 = _t("later generations: thinner tails", size=22, color=CRIMSON, weight="BOLD")
        _fit(l3).move_to(P([-0.0, 1.5, 0], [0, 1.8, 0]))
        c.cue("start to disappear", g0.animate.set_stroke(GHOST), FadeOut(tails), FadeOut(lab), FadeOut(tick),
              FadeOut(l0), FadeIn(g1), FadeIn(g2), FadeIn(g3), FadeIn(l3), rt=1.4)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — early model collapse: the tails go first (and they matter).
# ─────────────────────────────────────────────────────────────────────────────
class B03_Early(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("Early model collapse")
        W, H, by = P(8.0, 3.4), P(1.9, 1.6), P(-0.9, -0.05)
        axis = _baseline(0, by, W)
        g0 = _bell(0, by, W, H, s=1.0)
        tails = _tails(0, by, W, H, s=1.0)
        lab = _t("early model collapse:\nthe tails start to go", size=22, color=CRIMSON, weight="BOLD", lead=1.0)
        lab.move_to(P([0, 1.8, 0], [0, 2.1, 0]))
        src = _foot("Shumailov et al., Nature 631 (2024) · Definition 2.1; Discussion")
        c.cue("The researchers call", Write(title), Create(axis), Create(g0), FadeIn(tails), FadeIn(lab), FadeIn(src), rt=1.0)

        g1 = _bell(0, by, W, H * 1.12, s=0.72, color=SLATE)
        xs = VGroup(*[_xmark(s=0.3).move_to([sx * W * 0.34, by + 0.45, 0]) for sx in (-1, 1)])
        c.cue("rare cases go", ReplacementTransform(g0, g1), FadeOut(tails), FadeIn(xs), rt=1.0)

        q = _say(P("“such events are often relevant\nto marginalized groups”",
                   "“such events are often\nrelevant to marginalized\ngroups”"), P(7.0, 3.6), color=SLATE, size=22)
        q.move_to(P([0, -2.15, 0], [0, -1.95, 0]))
        ql = _cite("the authors, on low-probability events").next_to(q, UP, buff=0.12)
        c.cue("marginalized groups", FadeIn(q), FadeIn(ql), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — late model collapse: a different, far narrower distribution (sigma shrinks).
# ─────────────────────────────────────────────────────────────────────────────
class B04_Late(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("Late model collapse")
        W, H, by = P(8.4, 3.5), P(1.9, 1.5), P(-1.0, -0.6)
        axis = _baseline(0, by, W)
        g0 = _bell(0, by, W, H, s=1.0, color=SLATE)
        # the original spread: a bracket with its sigma
        sx = W / 6.8
        wide = VGroup(Line([-1.5 * sx, by - 0.38, 0], [1.5 * sx, by - 0.38, 0], color=INK, stroke_width=2.4),
                      Line([-1.5 * sx, by - 0.3, 0], [-1.5 * sx, by - 0.46, 0], color=INK, stroke_width=2.4),
                      Line([1.5 * sx, by - 0.3, 0], [1.5 * sx, by - 0.46, 0], color=INK, stroke_width=2.4))
        sig0 = MathTex(r"\sigma", color=INK, font_size=P(40, 30)).next_to(wide, DOWN, buff=0.1)
        src = _foot("illustrative · “substantially reduced variance” · Shumailov et al., 2024, Def. 2.1")
        c.cue("Keep going, and", Write(title), Create(axis), Create(g0), Create(wide), FadeIn(sig0), FadeIn(src), rt=0.9)

        g1 = _bell(0, by, W, H * 1.1, s=0.78, color=SLATE)
        g2 = _bell(0, by, W, H * 1.22, s=0.6, color=SLATE)
        more = _cite("more generations…").move_to(P([-3.6, 1.2, 0], [-0.55, 1.75, 0]))
        c.cue("late model collapse", FadeIn(g1), FadeIn(g2), FadeIn(more), g0.animate.set_stroke(GHOST), rt=0.9)

        lab = _t("late model collapse", size=24, color=CRIMSON, weight="BOLD").move_to(P([-3.6, 2.2, 0], [0, 2.3, 0]))
        shift = P(1.6, 0.35)
        g3 = _bell(0, by, W * 0.765, H * P(1.5, 1.3), s=0.42, lo=-2.6, hi=2.6, color=CRIMSON, shift=shift)
        lr = _cite("little resemblance to the original").set_color(CRIMSON)
        _fit(lr, P(4.8, 3.4)).move_to(P([-3.4, 0.5, 0], [0, 1.95, 0]))
        c.cue("little resemblance", FadeIn(lab), FadeOut(more), ReplacementTransform(g2, g3), FadeIn(lr), rt=1.0)

        g4 = _bell(0, by, W * 0.765, H * P(2.0, 1.5), s=0.2, lo=-2.6, hi=2.6, color=CRIMSON, shift=shift, n=90)
        narrow = VGroup(Line([shift * 1 - 0.3, by - 0.78, 0], [shift + 0.3, by - 0.78, 0], color=CRIMSON, stroke_width=2.6),
                        Line([shift - 0.3, by - 0.7, 0], [shift - 0.3, by - 0.86, 0], color=CRIMSON, stroke_width=2.6),
                        Line([shift + 0.3, by - 0.7, 0], [shift + 0.3, by - 0.86, 0], color=CRIMSON, stroke_width=2.6))
        sig1 = MathTex(r"\sigma", color=CRIMSON, font_size=P(40, 30)).next_to(narrow, DOWN, buff=0.08)
        c.cue("far less variety", ReplacementTransform(g3, g4), Create(narrow), FadeIn(sig1), FadeOut(g1), rt=1.0)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — the test: OPT-125m on WikiText-2, then each generation learns from the last.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Test(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Testing it on language")
        nw, nh = P(1.9, 1.5), P(0.62, 0.5)
        opt = _node("OPT-125m", P(2.2, 1.9), nh, stroke=SLATE)
        optl = _cite("a small model from Meta").next_to(opt, DOWN, buff=0.1)
        _fit(optl, P(3.0, 2.0))
        opt_g = VGroup(opt, optl).move_to(P([-4.6, 1.5, 0], [-0.9, 2.1, 0]))
        src = _foot("OPT-125m · WikiText-2 · 5 runs · Shumailov et al., 2024")
        c.cue("To test this", Write(title), FadeIn(opt_g), FadeIn(src), rt=0.8)

        pg = _page(P(0.95, 0.7), P(1.15, 0.85), color=TEAL)
        wt = _cite("WikiText-2").set_color(TEAL)
        dsg = VGroup(pg, wt)
        wt.next_to(pg, DOWN, buff=0.1)
        dsg.move_to(P([-2.2, 1.5, 0], [1.0, 2.1, 0]))
        g = [_node(f"generation {i}", nw + 0.15, nh) for i in range(3)]
        dots = _t("…", size=30, color=SLATE, weight="BOLD")
        if PORTRAIT:
            for k, m in enumerate(g):
                m.move_to([0, 0.4 - 1.05 * k, 0])
            dots.move_to([0, -2.1 - 0.15, 0])
            g[0].move_to([0, 0.4, 0])
        else:
            for k, m in enumerate(g):
                m.move_to([-4.3 + 2.95 * k, -0.9, 0])
            dots.move_to([4.5, -0.9, 0])
        a_o = _arrow(opt.get_bottom() + (RIGHT * 0.0), g[0].get_top() + LEFT * 0.55, buff=0.1) if not PORTRAIT else \
            _arrow(opt_g.get_bottom() + RIGHT * 0.0, pg.get_top() + RIGHT * 0.0, buff=0.1)
        a_d = _arrow(dsg.get_bottom(), g[0].get_top() + RIGHT * 0.55, buff=0.1)
        if PORTRAIT:
            a_o = _arrow(opt_g.get_bottom(), dsg.get_top(), buff=0.08)
            a_d = _arrow(dsg.get_bottom(), g[0].get_top(), buff=0.08)
        c.cue("standard text dataset", FadeIn(dsg), GrowArrow(a_d), FadeIn(g[0]), g[0][0].animate.set_stroke(TEAL), rt=0.9)

        arrs = [(_arrow(g[0].get_bottom(), g[1].get_top(), buff=0.06) if PORTRAIT else _arrow(g[0].get_right(), g[1].get_left(), buff=0.06)),
                (_arrow(g[1].get_bottom(), g[2].get_top(), buff=0.06) if PORTRAIT else _arrow(g[1].get_right(), g[2].get_left(), buff=0.06)),
                (_arrow(g[2].get_bottom(), dots.get_top(), buff=0.05) if PORTRAIT else _arrow(g[2].get_right(), dots.get_left(), buff=0.05))]
        tl = [_cite("its text").set_color(SLATE).next_to(arrs[k], P(DOWN, RIGHT), buff=0.1) for k in range(2)]
        c.cue("Each new generation", *[GrowArrow(a) for a in arrs], FadeIn(g[1]), FadeIn(g[2]), FadeIn(dots), *[FadeIn(t) for t in tl],
              rt=1.2)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — perplexity, higher is worse: 34 for the first model; generated-only loses 20-28 points.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Score(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("Scoring the model")
        s = P(0.092, 0.049)
        x0 = -XS + P(0.2, 0.2) if PORTRAIT else -5.6
        ay = P(-1.3, -2.2)
        axis = VGroup(Line([x0, ay, 0], [x0 + 62 * s + P(0.5, 0.2), ay, 0], color=SOFT, stroke_width=1.8))
        for v in (0, 20, 40, 60):
            axis.add(Line([x0 + v * s, ay - 0.07, 0], [x0 + v * s, ay + 0.07, 0], color=SOFT, stroke_width=1.8))
            axis.add(_cite(str(v)).move_to([x0 + v * s, ay - 0.28, 0]))
        al = _cite("perplexity on real text: higher = worse").set_color(SOFT)
        _fit(al, 2 * XS - 0.3).move_to(P([0, 2.2, 0], [0, 2.3, 0]))
        src = _foot("Shumailov et al., Nature 631 (2024) · p. 758")
        c.cue("Their score was", Write(title), Create(axis), FadeIn(al), FadeIn(src), rt=0.9)

        h = P(0.62, 0.5)
        y1, y2 = P(0.7, 1.0), P(-0.55, -0.15)
        b0 = _bar(x0, y1, 34 * s, h, TEAL)
        l0 = _t("generation 0 · real data", size=20, color=TEAL, weight="BOLD")
        l0.next_to(b0, UP, buff=0.1).align_to(b0, LEFT)
        v0 = _t("34", size=30, color=TEAL, weight="BOLD").next_to(b0, RIGHT, buff=0.18)
        c.cue("thirty-four", GrowFromEdge(b0, LEFT), FadeIn(l0), FadeIn(v0), rt=0.8)

        b1a = _bar(x0, y2, 34 * s, h, GHOST)
        b1b = _bar(x0 + 34 * s, y2, 20 * s, h, CRIMSON)
        b1c = Rectangle(width=8 * s, height=h, stroke_width=2.0, color=CRIMSON, fill_opacity=0.0).move_to([x0 + 54 * s + 4 * s, y2, 0])
        l1 = _t("generated text only", size=20, color=CRIMSON, weight="BOLD")
        l1.next_to(b1a, UP, buff=0.1).align_to(b1a, LEFT)
        q = _say(P("“losing some performance, from 20 to 28 perplexity points”",
                   "“losing some performance,\nfrom 20 to 28 perplexity points”"), P(8.6, 3.7), color=CRIMSON, size=20)
        q.move_to(P([0.0, -2.0, 0], [0, -0.95, 0]))
        if not PORTRAIT:
            q.move_to([0, -2.3, 0])
        c.cue("twenty to twenty-eight", FadeIn(b1a), FadeIn(l1), GrowFromEdge(b1b, LEFT), Create(b1c), FadeIn(q), rt=1.1)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — Example 1: parish church towers -> jackrabbits by generation 9.
# ─────────────────────────────────────────────────────────────────────────────
class B07_Jackrabbits(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("One example, nine generations")
        n = P(74, 40)
        w = P(10.8, 3.8)
        t_in = ("input: “…leading architects designed the parish church towers based on early examples of Perpendicular.”")
        t_0 = "generation 0: “Revival architecture such as St. John's Cathedral in London.”"
        t_9 = ("generation 9: “…the world's largest populations of black-tailed jackrabbits, white-tailed jackrabbits, "
               "blue-tailed jackrabbits, red-tailed jackrabbits…”")
        k = P(20, 17)
        c_in = _say(_wrap(t_in, n), w, color=SLATE, size=k)
        c_0 = _say(_wrap(t_0, n), w, color=TEAL, size=k)
        c_9 = _say(_wrap(t_9, n), w, color=CRIMSON, size=k)
        ys = P([1.75, 0.15, -1.65], [2.15, 0.6, -1.65])
        c_in.move_to([0, ys[0], 0])
        c_0.move_to([0, ys[1], 0])
        c_9.move_to([0, ys[2], 0])
        src = _foot("Example 1 · Shumailov et al., Nature 631 (2024), p. 758 · tokenizer marks shown as hyphens")
        c.cue("One example starts", Write(title), FadeIn(c_in), FadeIn(src), rt=0.9)

        a1 = _arrow(c_in.get_bottom(), c_0.get_top(), buff=0.06, color=SLATE)
        c.cue("Generation zero still", GrowArrow(a1), FadeIn(c_0), rt=0.8)

        gap = Line(c_0.get_bottom() + DOWN * 0.08, c_9.get_top() + UP * 0.08, color=GHOST, stroke_width=2.6)
        mid = _cite("generations 1 to 8").move_to(gap.get_center() + RIGHT * P(1.3, 0.0))
        if PORTRAIT:
            mid.move_to(gap.get_center())
            mid.shift(RIGHT * 0.0)
            gap = DashedLine(c_0.get_bottom() + DOWN * 0.05, mid.get_top() + UP * 0.02, color=GHOST, stroke_width=2.6, dash_length=0.1)
            gap2 = Line(mid.get_bottom() + DOWN * 0.02, c_9.get_top() + UP * 0.02, color=GHOST, stroke_width=2.6)
        else:
            gap = DashedLine(c_0.get_bottom() + DOWN * 0.05, c_9.get_top() + UP * 0.05, color=GHOST, stroke_width=2.6, dash_length=0.1)
            gap2 = VGroup()
        c.cue("By generation nine", Create(gap), FadeIn(mid), FadeIn(gap2), FadeIn(c_9), c_9[0].animate.set_stroke(CRIMSON, width=3.0), rt=1.0)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — three errors that compound over generations.
# ─────────────────────────────────────────────────────────────────────────────
class B08_Errors(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Three errors, compounding")
        cw, ch = P(9.4, 3.8), P(1.15, 1.25)
        ys = P([1.55, 0.15, -1.25], [1.9, 0.5, -0.9])
        cards = VGroup(*[_card(cw, ch, stroke=SLATE, width=2.0).move_to(P([-0.7, y, 0], [0, y, 0])) for y in ys])
        up = _arrow(P([5.6, -1.7, 0], [0, 0, 0]), P([5.6, 2.1, 0], [0, 0, 0]), color=CRIMSON, buff=0.0, width=3.0) if not PORTRAIT else VGroup()
        upl = _cite("each one adds to the last").set_color(CRIMSON)
        if not PORTRAIT:
            upl.rotate(PI / 2).next_to(up, RIGHT, buff=0.1)
            upl.set_x(6.0)
        else:
            _fit(upl, 3.6).move_to([0, -2.55, 0])
        src = _foot("Shumailov et al., Nature 631 (2024) · p. 755")
        c.cue("Why does it", Write(title), *[Create(k) for k in cards], FadeIn(src), rt=0.9)

        names = ["statistical approximation", "functional expressivity", "functional approximation"]
        descs = ["too few samples", "a model can't represent everything", "training methods aren't perfect"]

        def row(i, icon):
            nm = _t(names[i], size=22, color=SLATE, weight="BOLD")
            ds = _t(descs[i], size=P(20, 18), color=INK)
            tx = VGroup(nm, ds).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            _fit(tx, cw - 1.6)
            icon.move_to(cards[i].get_left() + RIGHT * 0.65)
            tx.move_to(cards[i].get_center() + RIGHT * 0.5)
            tx.shift(RIGHT * 0.0)
            return VGroup(icon, tx)

        ic1 = VGroup(*[Dot(point=[0.18 * dx, 0.14 * dy, 0], radius=0.05, color=SLATE)
                       for dx, dy in [(-1, 1), (1, -1), (0, 0), (-1, -1), (1, 1)]]).scale(P(1.3, 1.1))
        r1 = row(0, ic1)
        c.cue("too few samples", FadeIn(r1), rt=0.7)

        ic2 = VGroup(DashedVMobject(Circle(radius=P(0.34, 0.28), color=SLATE, stroke_width=2.4), num_dashes=14),
                     Square(side_length=P(0.3, 0.24), color=CRIMSON, stroke_width=2.6))
        r2 = row(1, ic2)
        c.cue("can't represent everything", FadeIn(r2), rt=0.7)

        ic3 = VGroup(Circle(radius=P(0.32, 0.26), color=SLATE, stroke_width=2.4),
                     Circle(radius=P(0.16, 0.13), color=SLATE, stroke_width=2.4),
                     Dot(point=[P(0.2, 0.16), P(-0.12, -0.1), 0], radius=0.06, color=CRIMSON))
        r3 = row(2, ic3)
        c.cue("aren't perfect", FadeIn(r3), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — keeping 10% of the original data: only a minor drop; both regimes still degrade.
# ─────────────────────────────────────────────────────────────────────────────
class B09_Keep(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("Keeping some real data")
        gw, gh = P(1.8, 1.45), P(0.6, 0.5)
        gx = P(-5.0, -1.0)
        gys = P([1.5, 0.35, -0.8], [2.0, 1.25, 0.5])
        gens = [_node(f"generation {i}", gw, gh) for i in range(3)]
        for m, y in zip(gens, gys):
            m.move_to([gx, y, 0])
        ga = [(_arrow(gens[i].get_bottom(), gens[i + 1].get_top(), buff=0.05)) for i in range(2)]
        src = _foot("Shumailov et al., Nature 631 (2024) · p. 758 · lines illustrative")
        pg = _page(P(1.3, 1.1), P(1.7, 1.4), color=TEAL)
        pgl = _cite("original human data").set_color(TEAL)
        pgl.next_to(pg, DOWN, buff=0.1)
        _fit(pgl, P(2.6, 1.7))
        pgg = VGroup(pg, pgl).move_to(P([-1.9, 0.35, 0], [0.95, 1.0, 0]))
        feed = VGroup(*[Line(pg.get_left() + UP * 0.0 + RIGHT * 0.0, g[0].get_right(), color=TEAL, stroke_width=2.0) for g in gens[1:]])
        feed = VGroup(*[_arrow(pg.get_left(), g.get_right(), color=TEAL, buff=0.1, width=2.0) for g in gens[1:]])
        c.cue("Keeping some of", Write(title), FadeIn(gens[0]), *[GrowArrow(a) for a in ga], FadeIn(gens[1]), FadeIn(gens[2]),
              FadeIn(pgg), *[GrowArrow(f) for f in feed], FadeIn(src), rt=1.0)

        sq = VGroup(*[Square(side_length=P(0.2, 0.15), color=TEAL, stroke_width=1.8, fill_color=TEAL if k == 0 else BG,
                             fill_opacity=1.0 if k == 0 else 0.0) for k in range(10)]).arrange(RIGHT, buff=P(0.04, 0.03))
        sq.next_to(pgg, DOWN, buff=0.18)
        tn = _t("10% each round", size=22, color=TEAL, weight="BOLD").next_to(sq, DOWN, buff=0.12)
        _fit(tn, P(2.8, 1.7))
        c.cue("a tenth of", FadeIn(sq), FadeIn(tn), rt=0.7)

        ox, oy = P(1.4, -1.65), P(-1.4, -2.6)
        cw_, chh = P(4.6, 3.3), P(1.7, 1.5)
        ax = VGroup(Line([ox, oy, 0], [ox + cw_ + 0.2, oy, 0], color=SOFT, stroke_width=1.8),
                    Line([ox, oy, 0], [ox, oy + chh + 0.2, 0], color=SOFT, stroke_width=1.8))
        xl = _cite("generation →").move_to([ox + cw_ - 0.5, oy - 0.28, 0])
        yl = _cite("perplexity (worse) ↑")
        yl.move_to([ox + P(1.4, 1.2), oy + chh + 0.28, 0])
        _fit(yl, P(2.9, 2.6))
        pk = VMobject(color=TEAL, stroke_width=4.0)
        pk.set_points_smoothly([np.array([ox + 0.05 + cw_ * f, oy + 0.3 + chh * (0.12 * f ** 1.2), 0]) for f in np.linspace(0, 0.95, 9)])
        kl = _t("10% kept", size=20, color=TEAL, weight="BOLD").move_to([ox + cw_ * 0.9, oy + 0.2 + chh * 0.1 + 0.35, 0])
        c.cue("only slightly", Create(ax), FadeIn(xl), FadeIn(yl), Create(pk), FadeIn(kl), rt=0.9)

        no = VMobject(color=CRIMSON, stroke_width=4.0)
        no.set_points_smoothly([np.array([ox + 0.05 + cw_ * f, oy + 0.3 + chh * (0.9 * f ** 1.1), 0]) for f in np.linspace(0, 0.95, 9)])
        nl = _t("no original data", size=20, color=CRIMSON, weight="BOLD").move_to([ox + cw_ * 0.36, oy + 0.3 + chh * 0.78, 0])
        _fit(nl, P(2.6, 2.0))
        c.cue("both setups still", Create(no), FadeIn(nl), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — what to keep: human data, provenance, and the tails.
# ─────────────────────────────────────────────────────────────────────────────
class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("What the authors point to")
        cw, ch = P(3.85, 3.7), P(3.2, 1.65)
        cards = VGroup(*[_card(cw, ch, stroke=col, width=2.0) for col in (TEAL, SLATE, CRIMSON)])
        cards.arrange(P(RIGHT, DOWN), buff=P(0.3, 0.22)).move_to(P([0, -0.1, 0], [0, -0.2, 0]))
        src = _foot("Shumailov et al., Nature 631 (2024) · pp. 755, 759 · last line is our summary")
        c.cue("So, according to", Write(title), *[Create(k) for k in cards], FadeIn(src), rt=0.9)

        # card 1: genuine human data, increasingly valuable
        p1 = _person(s=P(0.8, 0.6), color=TEAL)
        grow = VGroup(*[Rectangle(width=P(0.2, 0.15), height=P(0.2, 0.15) * (k + 1), stroke_width=0, fill_color=TEAL,
                                  fill_opacity=1.0) for k in range(3)]).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
        t1 = _t("genuine human data:\n“increasingly valuable”", size=P(19, 17), color=TEAL, weight="BOLD", lead=1.0)
        _fit(t1, cw - 0.3)
        i1 = VGroup(p1, grow).arrange(RIGHT, buff=0.35)
        if PORTRAIT:
            i1.scale(0.8).move_to(cards[0].get_left() + RIGHT * 0.62)
            t1.move_to(cards[0].get_center() + RIGHT * 0.72)
        else:
            i1.move_to(cards[0].get_center() + UP * 0.7)
            t1.move_to(cards[0].get_center() + DOWN * 0.8)
        c.cue("genuine human data", FadeIn(i1), FadeIn(t1), rt=0.7)

        # card 2: provenance
        pgs = VGroup(*[_page(P(0.6, 0.5), P(0.8, 0.6), color=SLATE) for _ in range(3)]).arrange(RIGHT, buff=0.18)
        tags = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.04, width=P(0.45, 0.36), height=0.2, color=TEAL, stroke_width=2.0),
                               Line(LEFT * 0.1, RIGHT * 0.1, color=TEAL, stroke_width=2.0))
                        for _ in range(3)])
        for tg, pgx in zip(tags, pgs):
            tg.move_to(pgx.get_bottom() + DOWN * 0.22)
        t2 = _t("knowing where\ntext came from", size=P(19, 17), color=SLATE, weight="BOLD", lead=1.0)
        _fit(t2, cw - 0.3)
        i2 = VGroup(pgs, tags)
        if PORTRAIT:
            i2.move_to(cards[1].get_left() + RIGHT * 1.0)
            t2.move_to(cards[1].get_center() + RIGHT * 0.95)
            i2.scale(0.8).move_to(cards[1].get_left() + RIGHT * 0.95)
        else:
            i2.move_to(cards[1].get_center() + UP * 0.7)
            t2.move_to(cards[1].get_center() + DOWN * 0.8)
        c.cue("where text came", FadeIn(i2), FadeIn(t2), rt=0.8)

        # card 3: copies of copies lose the tails first
        W3, H3, by3 = P(2.4, 1.3), P(0.9, 0.55), cards[2].get_center()[1] + P(-0.2, -0.3)
        cx3 = cards[2].get_center()[0] + P(0.0, -0.9)
        g_a = _bell(cx3, by3, W3, H3, s=1.0, color=GHOST, width=2.6)
        g_b = _bell(cx3, by3, W3, H3 * 1.3, s=0.6, color=CRIMSON, width=3.0)
        t3 = _t("a copy of a copy loses\nthe rare details first", size=P(19, 17), color=CRIMSON, weight="BOLD", lead=1.0)
        _fit(t3, cw - 0.3)
        if PORTRAIT:
            t3.move_to(cards[2].get_center() + RIGHT * 0.85)
        else:
            t3.move_to(cards[2].get_center() + DOWN * 0.95)
            g_a.shift(UP * 0.25)
            g_b.shift(UP * 0.25)
        c.cue("A copy of", FadeIn(g_a), FadeIn(g_b), FadeIn(t3), rt=0.8)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["Copies of", "Copies"], ["Copies of", "Copies"]), "when AI learns from AI")
