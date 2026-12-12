"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-ask-twice ("Ask Twice, Get Two Answers").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-ask-twice/vertical")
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


WORDS = ["blue", "clear", "gray", "dark", "falling"]
SCORES = [3.0, 1.6, 1.2, 0.6, 0.0]          # example scores (FACTCHECK.md)


def chances(T):
    e = [math.exp(s / T) for s in SCORES]
    return [100 * x / sum(e) for x in e]


def _word(w, color=SLATE, size=22):
    t = _t(w, size=size, color=color, weight="BOLD")
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.32, height=P(0.6, 0.48), color=color, stroke_width=2.0)
    return VGroup(box, t.move_to(box))


# Horizontal chance bars, one row per word. Labels left, values right of each bar.
LX, BX0, BX1 = P(-3.3, -1.85), P(-2.2, -0.55), P(5.2, 1.22)


def _rows(ys):
    labs = VGroup(*[_t(w, size=22, color=INK, weight="BOLD") for w in WORDS])
    for lab, y in zip(labs, ys):
        lab.move_to([LX + lab.width / 2, y, 0])
    return labs


def _bars_for(T, ys, h, color=TEAL, hi=None):
    u = (BX1 - BX0) / 100
    bars, vals = VGroup(), VGroup()
    for p, y in zip(chances(T), ys):
        b = _bar(BX0, y, u * p, h, color)
        v = _t(f"{p:.0f}%", size=20, color=(SOFT if color == GHOST else color) if hi is None else INK, weight="BOLD").next_to(b, RIGHT, buff=0.1)
        bars.add(b); vals.add(v)
    return bars, vals


def _ys():
    return [P(1.35, 1.45) - k * P(0.62, 0.55) for k in range(5)]


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — one word at a time: every word gets a score; scores become chances.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Scores(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("One word at a time")
        sent = VGroup(*[_word(w, color=INK) for w in ("The", "sky", "is")], _word("?", color=TEAL))
        sent.arrange(RIGHT, buff=0.12).move_to(P(UP * 1.95, UP * 2.4))
        src = _foot("“word” here means token · scores are an example")
        c.cue("A language model", Write(title), LaggedStart(*[FadeIn(w, shift=RIGHT * 0.15) for w in sent], lag_ratio=0.2),
              FadeIn(src), rt=0.9)

        ys = [P(0.95, 1.3) - k * P(0.5, 0.48) for k in range(5)]
        labs = VGroup(*[_t(w, size=22, color=INK, weight="BOLD") for w in WORDS])
        scs = VGroup(*[_t(f"{s:.1f}", size=22, color=SLATE) for s in SCORES])
        for lab, sc, y in zip(labs, scs, ys):
            lab.move_to([P(-4.6, -1.8) + lab.width / 2, y, 0]); sc.move_to([P(-2.2, -0.4), y, 0])
        hdr = VGroup(_cite("word"), _cite("score")).arrange(RIGHT, buff=P(1.6, 0.85))
        hdr[0].move_to([P(-4.6, -1.8) + hdr[0].width / 2, ys[0] + 0.45, 0]); hdr[1].move_to([P(-2.2, -0.4), ys[0] + 0.45, 0])
        x0, x1 = P(-1.2, 0.15), P(4.6, 1.5)
        u = (x1 - x0) / 100
        tracks = VGroup(*[Rectangle(width=x1 - x0, height=P(0.32, 0.26), color=GHOST, stroke_width=1.4).move_to([(x0 + x1) / 2, y, 0]) for y in ys])
        c.cue("gives every word", FadeIn(hdr), LaggedStart(*[FadeIn(VGroup(l, s)) for l, s in zip(labs, scs)], lag_ratio=0.12),
              Create(tracks), rt=0.9)
        bars = VGroup(*[_bar(x0, y, u * p, P(0.32, 0.26), TEAL) for p, y in zip(chances(1.0), ys)])
        vals = VGroup(*[_t(f"{p:.0f}%", size=18, color=TEAL, weight="BOLD").next_to(b, RIGHT, buff=0.08) for p, b in zip(chances(1.0), bars)])
        ch = _cite("chance").move_to([(x0 + x1) / 2 if not PORTRAIT else x0 + 0.4, ys[0] + 0.45, 0])
        tot = _t("adds up to 100%", size=20, color=TEAL, weight="BOLD").next_to([x0, ys[-1] - 0.25, 0], DOWN, buff=0.15, aligned_edge=LEFT)
        _fit(tot)
        c.cue("into chances", FadeIn(ch), LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars], lag_ratio=0.1), FadeIn(vals), FadeIn(tot), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — the example: "the sky is …" → blue 64, clear 16, gray 11, dark 6, falling 3.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Example(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("“The sky is …”")
        ys, h = _ys(), P(0.4, 0.32)
        labs = _rows(ys)
        tracks = VGroup(*[Rectangle(width=BX1 - BX0, height=h, color=GHOST, stroke_width=1.4).move_to([(BX0 + BX1) / 2, y, 0]) for y in ys])
        src = _foot("example scores, not a real model's · see FACTCHECK.md")
        c.cue("Say the text", Write(title), FadeIn(labs), Create(tracks), FadeIn(src), rt=0.8)

        bars, vals = _bars_for(1.0, ys, h)
        for i, anchor, nxt in ((0, "sixty-four percent", "clear"), (1, "clear", "gray eleven"), (2, "gray eleven", "the rest less")):
            c.cue(anchor, GrowFromEdge(bars[i], LEFT), FadeIn(vals[i]), rt=0.5, until=nxt)
        c.cue("the rest less", GrowFromEdge(bars[3], LEFT), GrowFromEdge(bars[4], LEFT), FadeIn(vals[3]), FadeIn(vals[4]), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — a weighted spinner: usually blue, sometimes clear.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Pick(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("A weighted pick")
        R = P(1.75, 1.2)
        ctr = P(np.array([-3.0, -0.2, 0]), np.array([0, 1.25, 0]))
        cols = [TEAL, SLATE, SOFT, GHOST, CRIMSON]
        slices, ang = VGroup(), PI / 2
        mids = []
        for p, col in zip(chances(1.0), cols):
            a = TAU * p / 100
            slices.add(AnnularSector(inner_radius=R * 0.35, outer_radius=R, angle=-a, start_angle=ang, color=col,
                                     fill_opacity=1.0, stroke_width=1.5, stroke_color=BG).shift(ctr))
            mids.append(ang - a / 2)
            ang -= a
        key = VGroup()
        for w, col, p in zip(WORDS, cols, chances(1.0)):
            sw = Rectangle(width=0.3, height=0.2, stroke_width=0, fill_color=col, fill_opacity=1.0)
            key.add(VGroup(sw, _cite(f"{w} {p:.0f}%")).arrange(RIGHT, buff=0.1))
        key.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        key.next_to(slices, RIGHT, buff=0.5) if not PORTRAIT else key.next_to(slices, RIGHT, buff=0.2)
        if PORTRAIT:
            key.next_to(slices, DOWN, buff=0.25).set_x(-1.0)
        src = _foot("example chances")
        c.cue("Then it picks", Write(title), LaggedStart(*[FadeIn(s) for s in slices], lag_ratio=0.1), FadeIn(key), FadeIn(src), rt=0.9)

        needle = Line(ctr, ctr + UP * R * 1.08, color=INK, stroke_width=4)
        hub = Dot(ctr, radius=0.08, color=INK)
        picks_x = P(3.0, 1.05)
        p1 = _word("blue", color=TEAL).move_to([picks_x, P(1.0, -0.55), 0])
        c.cue("Usually it picks", Rotate(needle, angle=-(TAU * 1.30), about_point=ctr), FadeIn(p1), add=(needle, hub), rt=1.0)

        p2 = _word("clear", color=SLATE).next_to(p1, DOWN, buff=0.25)
        c.cue("Sometimes clear", Rotate(needle, angle=-(TAU * 0.42), about_point=ctr), FadeIn(p2), rt=0.8)

        al = _t("same question, two picks", size=22, color=INK, weight="BOLD").next_to(VGroup(p1, p2), DOWN, buff=0.2)
        _fit(al)
        if PORTRAIT:
            al.set_x(0)
        c.cue("Ask again", FadeIn(al), rt=0.5)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — one different early word changes everything after it.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Branch(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("One word changes the rest")
        root = _word("The sky is", color=INK).move_to(P([-4.6, 0.0, 0], [0, 2.15, 0]))
        src = _foot("each word is picked given the words before it")
        top = [_word("blue", color=TEAL), _word("and", color=TEAL), _word("calm today.", color=TEAL)]
        bot = [_word("clear", color=SLATE), _word("tonight,", color=SLATE), _word("so look up.", color=SLATE)]
        if PORTRAIT:
            for k, w in enumerate(top):
                w.move_to([-0.95, 1.1 - k * 0.95, 0])
            for k, w in enumerate(bot):
                w.move_to([0.95, 1.1 - k * 0.95, 0])
        else:
            for k, w in enumerate(top):
                w.move_to([-2.0 + k * 2.4, 1.05, 0])
            for k, w in enumerate(bot):
                w.move_to([-2.0 + k * 2.4, -1.05, 0])

        def link(a, b):
            if PORTRAIT:
                return Line(a.get_bottom(), b.get_top(), color=GHOST, stroke_width=2.4, buff=0.06)
            return Line(a.get_right(), b.get_left(), color=GHOST, stroke_width=2.4, buff=0.06)

        l_top, l_bot = link(root, top[0]), link(root, bot[0])
        c.cue("One different word", Write(title), FadeIn(root), Create(l_top), Create(l_bot), FadeIn(top[0]), FadeIn(bot[0]),
              FadeIn(src), rt=0.9)
        c.cue("second word leads", Create(link(top[0], top[1])), Create(link(bot[0], bot[1])), FadeIn(top[1]), FadeIn(bot[1]), rt=0.6)
        da = _t("a different answer", size=24, color=CRIMSON, weight="BOLD")
        _fit(da).next_to(VGroup(top[2], bot[2]), DOWN if PORTRAIT else RIGHT, buff=0.3)
        if not PORTRAIT:
            da.next_to(VGroup(*top, *bot), DOWN, buff=0.45)
        c.cue("a different answer", Create(link(top[1], top[2])), Create(link(bot[1], bot[2])), FadeIn(top[2]), FadeIn(bot[2]),
              FadeIn(da), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — always the top word: bland, strangely repetitive (Holtzman et al., 2019).
# ─────────────────────────────────────────────────────────────────────────────
class B05_Greedy(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Why not always the top word?")
        ys, h = _ys(), P(0.36, 0.3)
        labs = _rows(ys)
        bars, vals = _bars_for(1.0, ys, h, color=SOFT)
        bars[0].set_fill(TEAL)
        vals[0].set_color(TEAL)
        ring = SurroundingRectangle(VGroup(labs[0], bars[0]), color=TEAL, buff=0.1, stroke_width=2.4)
        src = _foot("Holtzman et al., 2019 · The Curious Case of Neural Text Degeneration")
        pick = VGroup(_cite("always pick"), _word("blue", color=TEAL)).arrange(DOWN, buff=0.12)
        pick.move_to(P([4.75, ys[0], 0], [0, ys[-1] - 0.75, 0]))
        c.cue("So why not", Write(title), FadeIn(labs), FadeIn(bars), FadeIn(vals), Create(ring), FadeIn(src), FadeIn(pick), rt=0.8)
        q = _t("“bland and strangely repetitive”", size=26, color=CRIMSON, weight="BOLD")
        _fit(q).next_to(src, UP, buff=0.25)
        c.cue("A twenty nineteen", FadeIn(q), rt=0.6)

        loop = VGroup(*[_word(w, color=SOFT, size=18) for w in ("the sky is blue", "and", "the sky is blue", "and", "…")])
        loop.arrange(RIGHT, buff=0.1)
        _fit(loop).next_to(q, UP, buff=0.3)
        for k in (0, 2):
            loop[k][0].set_stroke(CRIMSON, 2.4); loop[k][1].set_color(CRIMSON)
        c.cue("strangely repetitive", LaggedStart(*[FadeIn(w) for w in loop], lag_ratio=0.15), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — the temperature dial: divide every score by T, then turn into chances.
# ─────────────────────────────────────────────────────────────────────────────
def _dial(r, frac, color=TEAL):
    arc = Arc(radius=r, start_angle=PI * 0.9, angle=-PI * 0.8, color=SOFT, stroke_width=4)
    a = PI * 0.9 - PI * 0.8 * frac
    needle = Line(ORIGIN, np.array([math.cos(a), math.sin(a), 0]) * r * 0.9, color=color, stroke_width=5)
    hub = Dot(ORIGIN, radius=0.08, color=color)
    lo = _cite("low").move_to(np.array([math.cos(PI * 0.9), math.sin(PI * 0.9), 0]) * r * 1.25)
    hi = _cite("high").move_to(np.array([math.cos(PI * 0.1), math.sin(PI * 0.1), 0]) * r * 1.25)
    return VGroup(arc, needle, hub, lo, hi)


class B06_Dial(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("A dial called temperature")
        d = _dial(P(1.6, 1.2), 0.4).move_to(P([-3.0, 0.2, 0], [0, 1.4, 0]))
        dl = _t("temperature", size=24, color=TEAL, weight="BOLD").next_to(d, DOWN, buff=0.2)
        src = _foot("softmax with temperature · Hinton, Vinyals & Dean, 2015")
        c.cue("Instead there's a", Write(title), Create(d[0]), FadeIn(d[1:]), FadeIn(dl), FadeIn(src), rt=0.9)

        f1 = _t("score ÷ T", size=34, color=INK, weight="BOLD")
        f2 = _t("→ chances that add to 100%", size=24, color=SLATE)
        fm = VGroup(f1, f2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(P([3.0, 0.2, 0], [0, -1.25, 0]))
        _fit(fm)
        box = _card(fm.width + 0.6, fm.height + 0.5, stroke=SLATE, width=1.6).move_to(fm)
        c.cue("It divides every", Create(box), FadeIn(fm), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 / B08 — low (0.3) and high (2) temperature, on the same example.
# ─────────────────────────────────────────────────────────────────────────────
def _temp_scene(self, bid, T, frac, title_text, anchors):
    self.camera.background_color = BG
    c = Clock(self, bid)
    title = _title(title_text)
    d = _dial(P(0.9, 0.55), frac).move_to(P([4.6, 2.0, 0], [0.95, 2.3, 0]))
    ys, h = _ys(), P(0.36, 0.3)
    ys = [y - P(0.25, 0.4) for y in ys]
    labs = _rows(ys)
    old, oldv = _bars_for(1.0, ys, h, color=GHOST)
    tl = _t(f"T = {T:g}", size=26, color=TEAL, weight="BOLD").next_to(d, LEFT if not PORTRAIT else DOWN, buff=0.3)
    src = _foot("same example scores · grey: T = 1")
    c.cue(anchors[0], Write(title), FadeIn(d), FadeIn(tl), FadeIn(labs), FadeIn(old), FadeIn(src), rt=0.8)
    new, newv = _bars_for(T, ys, h)
    for v, y in zip(newv, ys):
        v.move_to([BX1 + 0.12 + v.width / 2, y, 0])
    return c, new, newv, ys


class B07_Low(Scene):
    def construct(self):
        c, new, newv, ys = _temp_scene(self, "B07", 0.3, 0.12, "Turn it down", ["Turn it down"])
        c.cue("ninety-nine percent", *[GrowFromEdge(b, LEFT) for b in new], FadeIn(newv), rt=0.8)
        rep = VGroup(*[_word("blue", color=TEAL, size=18) for _ in range(5)]).arrange(RIGHT, buff=0.1)
        rl = _cite("ask five times").next_to(rep, UP, buff=0.08)
        g = VGroup(rl, rep)
        _fit(g).next_to([0, ys[-1] - 0.3, 0], DOWN, buff=0.25)
        c.cue("steady and", LaggedStart(*[FadeIn(w) for w in rep], lag_ratio=0.12), FadeIn(rl), rt=0.7)
        c.finish()


class B08_High(Scene):
    def construct(self):
        c, new, newv, ys = _temp_scene(self, "B08", 2.0, 0.85, "Turn it up", ["Turn it up"])
        c.cue("spread out", *[GrowFromEdge(b, LEFT) for b in new], rt=0.8)
        c.cue("forty-one percent", FadeIn(newv[0], scale=1.3), rt=0.4)
        odd = _t("even “falling” gets 9%", size=22, color=CRIMSON, weight="BOLD")
        _fit(odd).next_to([0, ys[-1] - 0.3, 0], DOWN, buff=0.25)
        c.cue("odd choices", FadeIn(newv[1:]), FadeIn(odd), new[4].animate.set_fill(CRIMSON), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — nucleus (top-p) sampling at 90%: keep blue, clear, gray (90.9%).
# ─────────────────────────────────────────────────────────────────────────────
class B09_Nucleus(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("Keep the likely words")
        ys, h = _ys(), P(0.36, 0.3)
        labs = _rows(ys)
        bars, vals = _bars_for(1.0, ys, h)
        src = _foot("nucleus sampling · Holtzman et al., 2019 · example chances")
        c.cue("Another common setting", Write(title), FadeIn(labs), FadeIn(bars), FadeIn(vals), FadeIn(src), rt=0.8)

        cum = np.cumsum(chances(1.0))
        totals = VGroup(*[_cite(f"running total {t:.0f}%") for t in cum])
        for t, y in zip(totals, ys):
            t.move_to([P(4.6, 0.95), y, 0]) if not PORTRAIT else t.move_to([1.05, y + 0.27, 0])
        if PORTRAIT:
            totals = VGroup(*[_cite(f"{t:.0f}%") for t in cum])
            for t, y in zip(totals, ys):
                t.move_to([1.7, y, 0])
        c.cue("ninety percent of", LaggedStart(*[FadeIn(t) for t in totals[:3]], lag_ratio=0.25), rt=0.8)

        cut_y = (ys[2] + ys[3]) / 2
        cut = DashedLine([LX, cut_y, 0], [BX1 + 0.3, cut_y, 0], color=CRIMSON, stroke_width=3, dash_length=0.12)
        kl = _t("kept: 91% · the rest are never picked", size=22, color=TEAL, weight="BOLD")
        _fit(kl).next_to([0, ys[-1] - 0.3, 0], DOWN, buff=0.25)
        c.cue("blue, clear and", Create(cut), *[b.animate.set_fill(GHOST) for b in bars[3:]], FadeIn(totals[3:]), FadeIn(kl), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — takeaway: low temperature for facts, higher for ideas.
# ─────────────────────────────────────────────────────────────────────────────
def _mini(T, w, h, color):
    u = w / 100
    bars = VGroup(*[Rectangle(width=w / 7, height=max(h * p / 100, 0.02), stroke_width=0, fill_color=color, fill_opacity=1.0)
                    for p in chances(T)]).arrange(RIGHT, buff=w / 25, aligned_edge=DOWN)
    return bars


class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("Sampling, by design")
        cw, ch = P(5.2, 3.7), P(3.4, 2.15)
        lc, rc = _card(cw, ch, stroke=TEAL, width=2.0), _card(cw, ch, stroke=SLATE, width=2.0)
        VGroup(lc, rc).arrange(P(RIGHT, DOWN), buff=P(0.6, 0.3)).move_to(P(DOWN * 0.15, DOWN * 0.2))
        src = _foot("example chances · T = 0.3 and T = 2")
        c.cue("So different answers", Write(title), Create(lc), Create(rc), FadeIn(src), rt=0.8)

        lm = _mini(0.3, cw * 0.6, ch * 0.5, TEAL).move_to(lc.get_center() + DOWN * ch * 0.05)
        lt = _t("facts: low temperature, steady", size=22, color=TEAL, weight="BOLD")
        _fit(lt, cw - 0.4).next_to(lc.get_top(), DOWN, buff=0.2)
        c.cue("For facts", FadeIn(lm), FadeIn(lt), rt=0.6)

        rm = _mini(2.0, cw * 0.6, ch * 0.5, SLATE).move_to(rc.get_center() + DOWN * ch * 0.05)
        rt_ = _t("ideas: higher temperature, varied", size=22, color=SLATE, weight="BOLD")
        _fit(rt_, cw - 0.4).next_to(rc.get_top(), DOWN, buff=0.2)
        c.cue("For ideas", FadeIn(rm), FadeIn(rt_), rt=0.6)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["Ask Twice, Get Two Answers"], ["Ask Twice,", "Get Two Answers"]), "why AI answers change")
