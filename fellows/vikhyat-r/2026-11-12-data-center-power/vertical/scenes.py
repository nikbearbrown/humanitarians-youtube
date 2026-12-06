"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-data-center-power ("How Much Power, Really?").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-data-center-power/vertical")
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


def _pill(text, color=INK, size=20, h=None):
    t = _t(text, size=size, color=color, weight="BOLD")
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.4, height=h or P(0.55, 0.5), color=color, stroke_width=2.2)
    return VGroup(box, t.move_to(box))


def _poly(pts, color=SLATE, width=4.0):
    m = VMobject(color=color, stroke_width=width)
    m.set_points_as_corners([np.array([x, y, 0.0]) for x, y in pts])
    return m


class _Chart:
    """years y0..y1 across screen x xl..xr; TWh 0..ymax up screen y bl..bt."""

    def __init__(self, y0, y1, ymax, xl, xr, bl, bt):
        self.y0, self.y1, self.ymax, self.xl, self.xr, self.bl, self.bt = y0, y1, ymax, xl, xr, bl, bt

    def X(self, yr):
        return self.xl + (yr - self.y0) / (self.y1 - self.y0) * (self.xr - self.xl)

    def Y(self, twh):
        return self.bl + twh / self.ymax * (self.bt - self.bl)

    def pt(self, yr, twh):
        return (self.X(yr), self.Y(twh))

    def axes(self, xticks, yticks, unit=True):
        g = VGroup(Line([self.xl, self.bl, 0], [self.xr + 0.1, self.bl, 0], color=SOFT, stroke_width=1.8),
                   Line([self.xl, self.bl, 0], [self.xl, self.bt + 0.1, 0], color=SOFT, stroke_width=1.8))
        for yr in xticks:
            g.add(Line([self.X(yr), self.bl - 0.07, 0], [self.X(yr), self.bl + 0.07, 0], color=SOFT, stroke_width=1.8))
            g.add(_cite(str(yr)).move_to([self.X(yr), self.bl - 0.3, 0]))
        for v in yticks:
            g.add(Line([self.xl - 0.07, self.Y(v), 0], [self.xl + 0.07, self.Y(v), 0], color=SOFT, stroke_width=1.8))
            g.add(_cite(str(v)).move_to([self.xl - 0.3 - P(0.1, 0.0), self.Y(v), 0]))
        if unit:
            g.add(_cite("TWh a year").move_to([self.xl + P(0.4, 0.35), self.bt + P(0.35, 0.3), 0]))
        return g


def _chart_for(y0, y1, ymax):
    if PORTRAIT:
        return _Chart(y0, y1, ymax, -1.3, 1.7, -2.2, 1.9)
    return _Chart(y0, y1, ymax, -4.9, 5.6, -2.2, 1.7)


def _bar_row(name, val, x0, y, w, h, color, name_color=INK):
    """name above the bar, number at its right end (or on the name line if it would leave the frame)."""
    b = _bar(x0, y, w, h, color)
    nm = _t(name, size=P(19, 17), color=name_color, weight="BOLD")
    nm.move_to([x0, y + h / 2 + 0.22, 0])
    nm.align_to(b, LEFT)
    v = _t(val, size=P(24, 20), color=name_color, weight="BOLD")
    v.next_to(b, RIGHT, buff=0.15)
    if x0 + w + 0.15 + v.width > XS - 0.05:
        v.move_to([XS - 0.1 - v.width / 2, nm.get_center()[1], 0])
    return b, nm, v


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — the two reports.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Sources(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("Two primary sources")
        cw, ch = P(5.6, 3.7), P(3.0, 2.55)
        cards = VGroup(_card(cw, ch, stroke=SLATE, width=2.0), _card(cw, ch, stroke=TEAL, width=2.0))
        cards.arrange(P(RIGHT, DOWN), buff=P(0.6, 0.4)).move_to(P([0, 0.0, 0], [0, -0.2, 0]))
        bars = [_bars(3, cw * 0.55, h=0.08, gap=0.16, color=GHOST).move_to(k.get_top() + DOWN * P(0.75, 0.55)) for k in cards]
        src = _foot("LBNL-2001637, Dec 2024 · IEA, Energy and AI, Apr 2025")
        c.cue("Here are two", Write(title), *[Create(k) for k in cards], *[FadeIn(b) for b in bars], FadeIn(src), rt=0.9)

        def txt(head, body, tail, color, card):
            h = _t(head, size=P(25, 20), color=color, weight="BOLD")
            b = _cite(body, size=P(18, 16))
            t = _t(tail, size=P(21, 18), color=INK)
            g = VGroup(h, b, t).arrange(DOWN, buff=0.14)
            _fit(g, cw - 0.4)
            return g.move_to(card.get_center() + DOWN * P(0.55, 0.4))

        t1 = txt("Berkeley Lab (LBNL)", "2024 United States Data Center\nEnergy Usage Report", "United States · Dec 2024", SLATE, cards[0])
        t2 = txt("International Energy Agency", "Energy and AI\n(World Energy Outlook special report)", "World · Apr 2025", TEAL, cards[1])
        u1 = Line(t1[0].get_corner(DL) + DOWN * 0.08, t1[0].get_corner(DR) + DOWN * 0.08, color=SLATE, stroke_width=4.0)
        u2 = Line(t2[0].get_corner(DL) + DOWN * 0.08, t2[0].get_corner(DR) + DOWN * 0.08, color=TEAL, stroke_width=4.0)
        c.cue("Berkeley Lab on", FadeIn(t1), Create(u1), cards[0].animate.set_stroke(SLATE, width=3.4), rt=0.8)
        c.cue("International Energy Agency", FadeIn(t2), Create(u2), cards[1].animate.set_stroke(TEAL, width=3.4), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — 2014-2016: about 60 TWh a year, nearly flat, held there by efficiency.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Flat(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("Flat, for a while")
        ch = _chart_for(2010, 2020, 200)
        ax = ch.axes([2010, 2014, 2016, 2020], [0, 100, 200])
        mk = DashedLine([ch.X(2014), ch.bl, 0], [ch.X(2014), ch.Y(110), 0], color=SOFT, stroke_width=2.0, dash_length=0.1)
        ml = _cite("2014").set_color(SLATE).move_to([ch.X(2014), ch.Y(110) + 0.25, 0])
        src = _foot("US data centers · LBNL 2024 report · estimates, not meter readings")
        c.cue("From twenty fourteen", Write(title), Create(ax), Create(mk), FadeIn(ml), FadeIn(src), rt=0.9)

        line = _poly([ch.pt(2014, 60), ch.pt(2016, 60)], color=SLATE, width=7.0)
        vl = _t("about 60 TWh a year", size=22, color=SLATE, weight="BOLD")
        _fit(vl, P(4.2, 2.9)).move_to([ch.X(2015) + P(1.0, 0.1), ch.Y(60) + P(-0.45, 0.55), 0])
        if PORTRAIT:
            vl = _t("about 60 TWh\na year", size=20, color=SLATE, weight="BOLD").move_to([0.9, ch.Y(60) - 0.5, 0])
        c.cue("about sixty terawatt-hours", Create(line), FadeIn(vl), rt=0.8)

        back = DashedLine([ch.X(2010), ch.Y(60), 0], [ch.X(2014), ch.Y(60), 0], color=SOFT, stroke_width=4.0, dash_length=0.12)
        bl_ = _cite(P("minimal growth since about 2010", "minimal\ngrowth since\nabout 2010"))
        _fit(bl_, P(3.4, 2.6)).move_to(P([ch.X(2012), ch.Y(60) - 0.5, 0], [ch.X(2012) - 0.05, ch.Y(60) + 0.4, 0]))
        c.cue("nearly flat", Create(back), FadeIn(bl_), rt=0.8)

        p1 = _pill("better cooling", TEAL, size=P(20, 18))
        p2 = _pill("busier servers", TEAL, size=P(20, 18))
        pg = VGroup(p1, p2).arrange(P(RIGHT, DOWN), buff=P(0.3, 0.18))
        pg.move_to([ch.X(2017.3) + P(0.2, -0.45), ch.Y(150) + P(0.0, -0.1), 0])
        if PORTRAIT:
            pg.move_to([ch.X(2016.0) + 0.55, ch.Y(150), 0])
        ar = _arrow(pg.get_bottom(), [ch.X(2015.6), ch.Y(60) + 0.1, 0], color=TEAL, buff=0.08)
        c.cue("better cooling", FadeIn(pg), GrowArrow(ar), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — AI servers add up: 76 TWh in 2018, 176 TWh in 2023 (4.4%).
# ─────────────────────────────────────────────────────────────────────────────
class B03_Rise(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("Then it bends up")
        ch = _chart_for(2014, 2024, 200)
        ax = ch.axes([2014, 2018, 2023], [0, 100, 200])
        flat = _poly([ch.pt(2014, 60), ch.pt(2016, 60)], color=SLATE, width=6.0)
        mk = DashedLine([ch.X(2017), ch.bl, 0], [ch.X(2017), ch.Y(150), 0], color=SOFT, stroke_width=2.0, dash_length=0.1)
        ml = _cite(P("2017: GPU AI servers\nadd up", "2017:\nGPU AI servers\nadd up"), size=P(17, 15)).set_color(SLATE)
        _fit(ml, 1.3 if PORTRAIT else 2.4)
        if PORTRAIT:
            mk = DashedLine([ch.X(2017), ch.bl, 0], [ch.X(2017), ch.Y(95), 0], color=SOFT, stroke_width=2.0, dash_length=0.1)
            ml.move_to([0.1, 1.05, 0])
        else:
            ml.move_to([ch.X(2017) - 0.15 - ml.width / 2, ch.Y(150) + 0.3, 0])
        up1 = _poly([ch.pt(2016, 60), ch.pt(2018, 76)], color=SLATE, width=6.0)
        d18 = Dot(point=[ch.X(2018), ch.Y(76), 0], radius=0.09, color=SLATE)
        l18 = _t("2018: ~76", size=20, color=SLATE, weight="BOLD")
        l18.next_to(d18, DOWN, buff=0.25).shift(RIGHT * P(0.35, 0.45))
        src = _foot("US data centers · LBNL 2024 report · straight lines join reported years")
        c.cue("Then AI servers", Write(title), Create(ax), Create(flat), Create(mk), FadeIn(ml), Create(up1), FadeIn(d18), FadeIn(l18),
              FadeIn(src), rt=1.0)

        up2 = _poly([ch.pt(2018, 76), ch.pt(2023, 176)], color=SLATE, width=6.0)
        d23 = Dot(point=[ch.X(2023), ch.Y(176), 0], radius=0.11, color=CRIMSON)
        l23 = _t("2023: 176 TWh", size=22, color=CRIMSON, weight="BOLD")
        l23.next_to(d23, UP, buff=0.18).shift(LEFT * P(0.9, 0.55))
        _fit(l23, P(3.0, 2.2))
        c.cue("seventy-six terawatt-hours", Create(up2), FadeIn(d23), FadeIn(l23), rt=0.7)

        card = _say("4.4% of all US\nelectricity, 2023", P(3.2, 2.0), color=CRIMSON, size=P(22, 18))
        card.move_to(P([3.6, -0.9, 0], [1.0, -1.7, 0]))
        c.cue("four point four", FadeIn(card), d23.animate.scale(1.5), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — 176 TWh is an estimate: built up from equipment; IEA: "modelled estimates, not measured data".
# ─────────────────────────────────────────────────────────────────────────────
class B04_Estimate(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("An estimate, not a meter")
        num = _t("US, 2023: 176 TWh", size=36, color=INK, weight="BOLD")
        _fit(num).move_to(P([-1.9, 1.95, 0], [0, 2.1, 0]))
        stamp = VGroup(Rectangle(width=P(2.2, 1.9), height=P(0.62, 0.5), color=CRIMSON, stroke_width=3.2),
                       _t("estimate", size=P(26, 22), color=CRIMSON, weight="BOLD"))
        stamp[1].move_to(stamp[0])
        stamp.next_to(num, P(RIGHT, DOWN), buff=P(0.45, 0.25))
        src = _foot("LBNL 2024 report · IEA, Energy and AI (2025)")
        c.cue("But even that's", Write(title), FadeIn(num), FadeIn(stamp, scale=1.3), FadeIn(src), rt=0.9)

        names = ["servers", "storage", "network", "infrastructure"]
        bw, bh = P(2.15, 1.75), P(0.7, 0.55)
        boxes = VGroup(*[_node(n, bw, bh, stroke=SLATE, size=P(21, 19)) for n in names])
        total = _node("total", P(1.7, 1.5), P(0.9, 0.62), stroke=CRIMSON, size=P(23, 21))
        if PORTRAIT:
            boxes.arrange_in_grid(rows=2, cols=2, buff=0.25).move_to([0, 0.1, 0])
            total.move_to([0, -1.15, 0])
            arrs = VGroup(*[_arrow(b.get_bottom() + DOWN * 0.0, total.get_top() + RIGHT * (0.35 if k % 2 else -0.35), buff=0.1,
                                   color=SLATE) for k, b in enumerate(boxes) if k >= 2])
            arrs = VGroup(_arrow(boxes[2].get_bottom(), total.get_top() + LEFT * 0.4, buff=0.08, color=SLATE),
                          _arrow(boxes[3].get_bottom(), total.get_top() + RIGHT * 0.4, buff=0.08, color=SLATE))
        else:
            boxes.arrange(RIGHT, buff=0.3)
            tot_row = VGroup(boxes, total).arrange(RIGHT, buff=1.0).move_to([0, 0.15, 0])
            arrs = VGroup(*[_arrow(b.get_bottom(), b.get_bottom() + DOWN * 0.5, buff=0.0, color=SLATE) for b in boxes])
            arrs = VGroup(_arrow(boxes.get_right(), total.get_left(), buff=0.15, color=SLATE))
        bl = _cite("built up from the equipment installed").set_color(SLATE)
        _fit(bl, 2 * XS - 0.4)
        bl.next_to(boxes, UP, buff=0.18)
        c.cue("built up from", LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.2), FadeIn(bl), GrowArrow(arrs[0]),
              *([GrowArrow(arrs[1])] if PORTRAIT else []), FadeIn(total), rt=1.3)

        q = _say(P("“modelled estimates, not measured data”", "“modelled estimates,\nnot measured data”"), P(8.2, 3.7), color=CRIMSON, size=24)
        q.move_to(P([0, -1.85, 0], [0, -2.4, 0]))
        ql = _cite("IEA, on all past figures").next_to(q, UP, buff=0.12)
        c.cue("modeled estimates", FadeIn(q), FadeIn(ql), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — 2028 (projected): about 325 to 580 TWh, 6.7 to 12.0 percent.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Range(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("A range for 2028")
        ch = _chart_for(2014, 2028, 600)
        ax = ch.axes([2014, 2018, 2023, 2028], [0, 200, 400, 600])
        past = _poly([ch.pt(2014, 60), ch.pt(2016, 60), ch.pt(2018, 76), ch.pt(2023, 176)], color=SLATE, width=6.0)
        d23 = Dot(point=[ch.X(2023), ch.Y(176), 0], radius=0.09, color=SLATE)
        l23 = _cite("2023: 176 (estimated)").set_color(SLATE)
        l23.move_to([ch.X(2020.2) - P(0.0, 0.2), ch.Y(176) + P(0.35, 0.65), 0])
        _fit(l23, P(2.9, 1.8))
        src = _foot("US data centers · LBNL 2024 report · 2028 is projected")
        c.cue("For twenty twenty-eight", Write(title), Create(ax), Create(past), FadeIn(d23), FadeIn(l23), FadeIn(src), rt=1.0)

        p_lo, p_hi = (ch.X(2028), ch.Y(325)), (ch.X(2028), ch.Y(580))
        fan = Polygon([ch.X(2023), ch.Y(176), 0], [p_lo[0], p_lo[1], 0], [p_hi[0], p_hi[1], 0], color=TEAL, stroke_width=0,
                      fill_color=TEAL, fill_opacity=0.16)
        e1 = DashedLine([ch.X(2023), ch.Y(176), 0], [p_lo[0], p_lo[1], 0], color=TEAL, stroke_width=3.0, dash_length=0.12)
        e2 = DashedLine([ch.X(2023), ch.Y(176), 0], [p_hi[0], p_hi[1], 0], color=TEAL, stroke_width=3.0, dash_length=0.12)
        band = Rectangle(width=0.3, height=p_hi[1] - p_lo[1], color=TEAL, stroke_width=3.0, fill_color=TEAL, fill_opacity=0.5)
        band.move_to([ch.X(2028) - 0.15, (p_lo[1] + p_hi[1]) / 2, 0])
        c.cue("gives a range", FadeIn(fan), Create(e1), Create(e2), FadeIn(band), rt=0.9)

        k1 = _say("about 325 to 580 TWh", P(3.4, 3.0), color=TEAL, size=P(22, 19))
        k1.move_to([ch.X(2018.2) - P(0.2, 0.0), ch.Y(500) + P(0.0, 0.1), 0])
        if PORTRAIT:
            k1 = _say("about 325\nto 580 TWh", 2.3, color=TEAL, size=19).move_to([-0.1, 1.6, 0])
        c.cue("five hundred eighty terawatt-hours", FadeIn(k1), rt=0.7)

        k2 = _say(P("6.7% to 12.0% of forecast\nUS electricity", "6.7% to 12.0%\nof forecast\nUS electricity"), P(3.6, 2.3), color=TEAL, size=P(20, 17))
        k2.next_to(k1, DOWN, buff=0.2)
        c.cue("six point seven", FadeIn(k2), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — why so wide: the levers; the high end is ~1.8 x the low.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Why(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("Why so wide?")
        x0, s = P(-6.0, -XS + 0.1), P(0.0075, 0.0058)
        hh = P(0.55, 0.42)
        ylo, yhi = P(0.75, 1.6), P(-0.35, 0.65)
        lo = _bar(x0, ylo, 325 * s, hh, TEAL)
        hi_a = _bar(x0, yhi, 325 * s, hh, TEAL)
        hi_b = _bar(x0 + 325 * s, yhi, 255 * s, hh, CRIMSON)
        nlo = _t("low end: ~325 TWh", size=P(21, 18), color=TEAL, weight="BOLD").move_to([x0, ylo + hh / 2 + 0.22, 0]).align_to(lo, LEFT)
        nhi = _t("high end: ~580 TWh", size=P(21, 18), color=CRIMSON, weight="BOLD").move_to([x0, yhi + hh / 2 + 0.22, 0]).align_to(lo, LEFT)
        hdr = _cite("US, 2028 (projected)").set_color(SOFT).move_to(P([-3.9, 1.95, 0], [0, 2.55, 0]))
        src = _foot("LBNL 2024 report · scenario range")
        c.cue("Why so wide", Write(title), FadeIn(hdr), FadeIn(lo), FadeIn(hi_a), FadeIn(hi_b), FadeIn(nlo), FadeIn(nhi), FadeIn(src), rt=1.0)

        cw, chh = P(5.9, 3.8), P(1.05, 0.7)
        cx = P(3.1, 0.0)
        ys = P([1.45, 0.2, -1.05], [-0.8, -1.6, -2.4])

        def lever(i, text, icon, color):
            box = _card(cw, chh, stroke=color, width=2.0).move_to([cx, ys[i], 0])
            icon.move_to(box.get_left() + RIGHT * 0.55)
            tt = _t(text, size=P(20, 18), color=INK, weight="BOLD")
            _fit(tt, cw - 1.3)
            tt.move_to(box.get_center() + RIGHT * 0.45)
            return VGroup(box, icon, tt)

        chip = VGroup(Square(side_length=P(0.36, 0.3), color=SLATE, stroke_width=2.6),
                      *[Line([dx * P(0.22, 0.18), dy * P(0.1, 0.08), 0], [dx * P(0.32, 0.26), dy * P(0.1, 0.08), 0], color=SLATE, stroke_width=2.4)
                        for dx in (-1, 1) for dy in (-1, 1)])
        runb = VGroup(*[Rectangle(width=0.12, height=P(0.16, 0.13) * (k + 2), stroke_width=0, fill_color=SLATE, fill_opacity=1.0)
                        for k in range(3)]).arrange(RIGHT, buff=0.06, aligned_edge=DOWN)
        cool = VGroup(Circle(radius=P(0.26, 0.21), color=TEAL, stroke_width=2.4),
                      *[Line(ORIGIN, [math.cos(a) * P(0.26, 0.21), math.sin(a) * P(0.26, 0.21), 0], color=TEAL, stroke_width=2.4)
                        for a in (0, PI / 3, 2 * PI / 3, PI, 4 * PI / 3, 5 * PI / 3)])
        L1 = lever(0, "how many AI chips are shipped", chip, SLATE)
        L2 = lever(1, "how hard and how long\nthey run", runb, SLATE)
        L3 = lever(2, "how they're cooled", cool, TEAL)
        c.cue("AI chips are", FadeIn(L1), rt=0.6)
        c.cue("how hard and", FadeIn(L2), rt=0.6)
        c.cue("they're cooled", FadeIn(L3), rt=0.6)

        ratio = _t("580 ÷ 325 ≈ 1.8", size=P(26, 22), color=INK, weight="BOLD")
        sub = _cite("the high end is almost twice the low")
        rg = VGroup(ratio, sub).arrange(DOWN, buff=0.12)
        _fit(rg, P(5.4, 3.7))
        rg.move_to(P([-3.1, -1.65, 0], [0, -0.05, 0]))
        c.cue("almost twice the", FadeIn(rg), hi_b.animate.set_fill(CRIMSON, opacity=1.0), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — world 2024: ~415 TWh, ~1.5%. US 2024 (IEA): ~180, beside US 2023 (LBNL): 176.
# ─────────────────────────────────────────────────────────────────────────────
class B07_Global(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("The world, 2024")
        x0, s = P(-5.8, -XS + 0.1), P(0.0125, 0.0072)
        h = P(0.6, 0.5)
        yw, yu, yl = P(1.35, 1.7), P(-0.2, 0.25), P(-1.45, -1.25)
        src = _foot("IEA, Energy and AI (2025) · LBNL 2024 report · all estimates")
        bw_, nw_, vw_ = _bar_row("world, 2024 (IEA)", "~415 TWh", x0, yw, 415 * s, h, SLATE, SLATE)
        vw_n = vw_
        c.cue("Worldwide, the Energy", Write(title), FadeIn(bw_), FadeIn(nw_), FadeIn(src), rt=0.9)

        pc = _t("about 1.5% of all electricity", size=P(20, 17), color=SLATE)
        _fit(pc, 2 * XS - 0.3)
        pc.next_to(bw_, DOWN, buff=0.18).align_to(bw_, LEFT)
        c.cue("fifteen terawatt-hours for", FadeIn(vw_), FadeIn(pc), rt=0.8)

        bu, nu, vu = _bar_row("US, 2024 (IEA)", "~180 TWh", x0, yu, 180 * s, h, TEAL, TEAL)
        bl2, nl2, vl2 = _bar_row("US, 2023 (LBNL)", "176 TWh", x0, yl, 176 * s, h, SLATE, SLATE)
        note = _say("different year,\ndifferent study", P(3.2, 2.5), color=CRIMSON, size=P(20, 17))
        note.move_to(P([3.6, -0.85, 0], [0, -2.3, 0]))
        c.cue("about one hundred eighty", FadeIn(bu), FadeIn(nu), FadeIn(vu), FadeIn(bl2), FadeIn(nl2), FadeIn(vl2), FadeIn(note), rt=1.0)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — 2030 (projected): base ~945, more than double 2024's ~415; other cases ~670 to >1,260.
# ─────────────────────────────────────────────────────────────────────────────
class B08_Cases(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Four cases for 2030")
        x0, s = P(-5.8, -XS + 0.1), P(0.0062, 0.0021)
        h = P(0.46, 0.34)
        ys = P([1.55, 0.6, -0.35, -1.3, -2.25], [1.95, 0.95, 0.0, -0.95, -1.9])
        b24, n24, v24 = _bar_row("2024 (estimated)", "~415", x0, ys[0], 415 * s, h, SLATE, SLATE)
        bb, nb, vb = _bar_row("2030 base case", "~945", x0, ys[1], 945 * s, h, TEAL, TEAL)
        bh, nh, vh = _bar_row("Headwinds", "~670", x0, ys[2], 670 * s, h, TEAL, TEAL)
        be, ne, ve = _bar_row("High Efficiency", "~800", x0, ys[3], 800 * s, h, TEAL, TEAL)
        bo, no, vo = _bar_row("Lift-Off", ">1,260", x0, ys[4], 1260 * s, h, TEAL, TEAL)
        src = _foot("IEA, Energy and AI (2025) · TWh · 2030 is projected")
        c.cue("For twenty thirty", Write(title), FadeIn(bb), FadeIn(nb), FadeIn(vb), FadeIn(src), rt=0.9)

        dbl = DashedLine([x0 + 830 * s, ys[0] + h, 0], [x0 + 830 * s, ys[1] - h, 0], color=CRIMSON, stroke_width=2.6, dash_length=0.1)
        dl = _cite("2 × 415").set_color(CRIMSON)
        dl.next_to(dbl, RIGHT, buff=0.1)
        dl.shift(UP * 0.0)
        c.cue("more than double", FadeIn(b24), FadeIn(n24), FadeIn(v24), Create(dbl), FadeIn(dl), rt=0.9)

        ch = _cite("other assumptions: AI uptake · efficiency · bottlenecks").set_color(SOFT)
        _fit(ch, 2 * XS - 0.3).move_to([0, P(-2.82, -2.82), 0])
        c.cue("Other assumptions about", FadeIn(ch), rt=0.6)

        c.cue("six hundred seventy", LaggedStart(FadeIn(bh), FadeIn(nh), FadeIn(vh), FadeIn(be), FadeIn(ne), FadeIn(ve),
                                                FadeIn(bo), FadeIn(no), FadeIn(vo), lag_ratio=0.12), rt=1.4)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — the 2016 report expected flat use through 2020; today's estimates sit above all of its scenarios.
# ─────────────────────────────────────────────────────────────────────────────
class B09_Missed(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("Projections miss")
        ch = _chart_for(2014, 2024, 200)
        ax = ch.axes([2014, 2016, 2020, 2023], [0, 100, 200])
        q = _cite("Berkeley Lab's 2016 report").set_color(CRIMSON)
        q.move_to([ch.xl + P(1.5, 1.2), ch.bt - 0.1, 0])
        _fit(q, P(3.4, 2.4))
        src = _foot("LBNL 2024 report, comparison to the 2016 report · estimates, not meter readings")
        c.cue("Projections have missed", Write(title), Create(ax), FadeIn(q), FadeIn(src), rt=0.9)

        flat = DashedLine([ch.X(2016), ch.Y(60), 0], [ch.X(2020), ch.Y(60), 0], color=CRIMSON, stroke_width=5.0, dash_length=0.16)
        fl = _t("flat through 2020", size=P(21, 18), color=CRIMSON, weight="BOLD")
        _fit(fl, P(3.6, 2.4)).move_to([ch.X(2018.3) + P(0.6, 0.0), ch.Y(60) - P(0.55, 0.5), 0])
        c.cue("expected flat use", Create(flat), FadeIn(fl), rt=0.8)

        est = _poly([ch.pt(2014, 60), ch.pt(2016, 60), ch.pt(2018, 76), ch.pt(2023, 176)], color=SLATE, width=6.0)
        el = _t(P("today's estimates", "today's\nestimates"), size=P(21, 18), color=SLATE, weight="BOLD")
        _fit(el, P(3.0, 2.0)).move_to(P([ch.X(2021) + 0.5, ch.Y(176) - 1.5, 0], [1.08, -0.33, 0]))
        c.cue("rise of AI", Create(est), FadeIn(el), rt=1.0)

        br = VGroup(Line([ch.X(2018), ch.Y(60), 0], [ch.X(2018), ch.Y(76), 0], color=INK, stroke_width=3.0))
        card = _say(P("2018 to 2020: above every\n2016 scenario", "2018 to 2020:\nabove every\n2016 scenario"), P(4.2, 1.75), color=CRIMSON, size=P(21, 17))
        card.move_to([ch.xl + P(2.5, 1.7), ch.Y(165) - P(0.2, 0.2), 0])
        if PORTRAIT:
            card.move_to([-0.45, 0.95, 0])
        c.cue("all its scenarios", FadeIn(card), FadeIn(br), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — past figures are estimates, future ones are ranges; which end, which year?
# ─────────────────────────────────────────────────────────────────────────────
class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("Estimates and ranges")
        tw, th = P(5.4, 1.85), P(2.1, 1.5)
        past = _card(tw, th, stroke=SLATE, width=2.0)
        fut = _card(tw, th, stroke=TEAL, width=2.0)
        pair = VGroup(past, fut).arrange(RIGHT, buff=0.35).move_to([0, P(1.55, 1.95), 0])
        pt = _t("past: estimates", size=P(22, 19), color=SLATE, weight="BOLD")
        pi = _poly([(-0.55, -0.2), (-0.2, -0.2), (0.15, -0.1), (0.55, 0.15)], color=SLATE, width=5.0).scale(P(1.0, 0.85))
        ft = _t("future: ranges", size=P(22, 19), color=TEAL, weight="BOLD")
        band = Polygon([-0.55, 0.0, 0], [0.55, -0.15, 0], [0.55, 0.3, 0], color=TEAL, stroke_width=0, fill_color=TEAL,
                       fill_opacity=0.4).scale(P(1.0, 0.85))
        src = _foot("LBNL 2024 report · IEA, Energy and AI (2025) · last lines are our habit, not theirs")
        _fit(pt, tw - 0.3)
        pt.move_to(past.get_center() + DOWN * 0.45)
        pi.move_to(past.get_center() + UP * P(0.3, 0.25))
        c.cue("So past figures", Write(title), Create(past), Create(fut), FadeIn(src), FadeIn(pi), FadeIn(pt), rt=0.8)
        _fit(ft, tw - 0.3)
        ft.move_to(fut.get_center() + DOWN * 0.45)
        band.move_to(fut.get_center() + UP * P(0.3, 0.25))
        c.cue("future ones are", FadeIn(band), FadeIn(ft), rt=0.7)

        hl = _say("“176 TWh”", P(2.9, 2.2), color=INK, size=P(26, 22))
        hl_l = _cite("a headline with one number").next_to(hl, UP, buff=0.12)
        _fit(hl_l, P(3.2, 3.4))
        hg = VGroup(hl, hl_l)
        rb = VGroup(Line([-1.1, 0, 0], [1.1, 0, 0], color=GHOST, stroke_width=4.0),
                    Dot(point=[-1.1, 0, 0], radius=0.09, color=TEAL), Dot(point=[1.1, 0, 0], radius=0.09, color=CRIMSON))
        rl1 = _cite("low end").set_color(TEAL).next_to(rb[1], DOWN, buff=0.12)
        rl2 = _cite("high end").set_color(CRIMSON).next_to(rb[2], DOWN, buff=0.12)
        rq = _t("which end?", size=P(24, 20), color=INK, weight="BOLD").next_to(rb, UP, buff=0.18)
        rg = VGroup(rb, rl1, rl2, rq)
        chips = VGroup(*[_pill(y_, SLATE, size=P(20, 18)) for y_ in ("2023", "2024", "2028")]).arrange(RIGHT, buff=0.18)
        yq = _t("which year?", size=P(24, 20), color=INK, weight="BOLD").next_to(chips, UP, buff=0.18)
        yg = VGroup(chips, yq)
        trio = VGroup(hg, rg, yg)
        if PORTRAIT:
            trio.arrange(DOWN, buff=0.45).move_to([0, -1.0, 0])
        else:
            trio.arrange(RIGHT, buff=0.9).move_to([0, -1.1, 0])
        c.cue("one number, ask", FadeIn(hg), rt=0.7)
        c.cue("which end", FadeIn(rg), rt=0.7)
        c.cue("which year", FadeIn(yg), rt=0.7)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["How Much Power,", "Really?"], ["How Much", "Power, Really?"]), "data centers, estimated vs projected")
