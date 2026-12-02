"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-where-it-looks ("Where It Looks").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-where-it-looks/vertical")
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


def _wbox(w, color=INK, size=22, width=2.0):
    t = _t(w, size=size, color=color, weight="BOLD")
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.3, height=P(0.6, 0.5), color=color, stroke_width=width)
    return VGroup(box, t.move_to(box))


SIX = ["The", "Law", "will", "never", "be", "perfect"]
SENT = ["The", "Law", "will", "never", "be", "perfect,", "but", "its", "application", "should", "be", "just"]
ITS, LAW, APP = 7, 1, 8


def _six(vertical=None):
    vertical = PORTRAIT if vertical is None else vertical
    g = VGroup(*[_wbox(w, size=22) for w in SIX])
    g.arrange(DOWN if vertical else RIGHT, buff=P(0.5, 0.22))
    return g


def _sentence(size=None):
    size = size or P(26, 20)
    """The Figure 4 sentence: two rows (16:9) or two columns (9:16). Either way "its" sits level with
    "Law" (second item of each half) and next to "application", so both links run through empty space."""
    words = VGroup(*[_wbox(w, size=size) for w in SENT])
    halves = [VGroup(*words[:6]), VGroup(*words[6:])]
    if PORTRAIT:
        for h in halves:
            h.arrange(DOWN, buff=0.12)
        VGroup(*halves).arrange(RIGHT, buff=0.6, aligned_edge=UP)
    else:
        for h in halves:
            h.arrange(RIGHT, buff=0.14)
        VGroup(*halves).arrange(DOWN, buff=0.75)
        for h in halves:
            h.set_x(0)
    return words


def _links(words, width=4.5):
    """its -> Law and its -> application, through the gaps between words."""
    if PORTRAIT:
        l1 = Line(words[ITS].get_left() + LEFT * 0.05, words[LAW].get_right() + RIGHT * 0.05, color=TEAL, stroke_width=width)
        l2 = Line(words[ITS].get_bottom() + DOWN * 0.04, words[APP].get_top() + UP * 0.04, color=TEAL, stroke_width=width)
    else:
        l1 = Line(words[ITS].get_top() + UP * 0.05, words[LAW].get_bottom() + DOWN * 0.05, color=TEAL, stroke_width=width)
        l2 = ArcBetweenPoints(words[ITS].get_bottom() + DOWN * 0.05, words[APP].get_bottom() + DOWN * 0.05, angle=PI / 2,
                              color=TEAL, stroke_width=width)
    return l1, l2


def _link(a, b, color=TEAL, width=4.0):
    """An arc from box a to box b that leaves and lands on box edges and bulges away from the text."""
    if PORTRAIT:
        return ArcBetweenPoints(a.get_right() + RIGHT * 0.05, b.get_right() + RIGHT * 0.05, angle=-PI / 2.2,
                                color=color, stroke_width=width)
    return ArcBetweenPoints(a.get_top() + UP * 0.05, b.get_top() + UP * 0.05, angle=-PI / 3, color=color,
                            stroke_width=width)


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — before: one word at a time, a summary passed along.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Before(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("One word at a time")
        row = _six().move_to(P(DOWN * 0.1, LEFT * 0.55 + DOWN * 0.1))
        src = _foot("recurrent models · Vaswani et al., 2017, §1")
        c.cue("Older models read", Write(title), LaggedStart(*[FadeIn(w, shift=RIGHT * 0.1) for w in row], lag_ratio=0.15),
              FadeIn(src), rt=0.9)

        dot = Circle(radius=0.16, color=TEAL, stroke_width=0, fill_color=TEAL, fill_opacity=1.0)
        off = P(UP * 0.62, RIGHT * 0.9)
        dot.move_to(row[0].get_center() + off)
        dl = _cite("summary").next_to(dot, P(UP, RIGHT), buff=0.1)
        c.cue("passing a summary", FadeIn(dot), FadeIn(dl), dot.animate.move_to(row[2].get_center() + off),
              dl.animate.next_to(row[2].get_center() + off, P(UP, RIGHT), buff=0.26), rt=1.0)

        steps = VGroup(*[_t(str(k + 1), size=20, color=SLATE, weight="BOLD") for k in range(6)])
        for s, w in zip(steps, row):
            s.next_to(w, P(DOWN, LEFT), buff=0.2)
        c.cue("had to wait", LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.15),
              dot.animate.move_to(row[5].get_center() + off), dl.animate.next_to(row[5].get_center() + off, P(UP, RIGHT), buff=0.26),
              rt=1.2)

        bl = _t("first to last: five steps", size=22, color=CRIMSON, weight="BOLD")
        extra = []
        if PORTRAIT:
            _fit(bl).next_to(row, DOWN, buff=0.3).set_x(0)
        else:
            br = Brace(row, DOWN, color=SOFT).shift(DOWN * 0.45)
            _fit(bl).next_to(br, DOWN, buff=0.15)
            extra = [Create(br)]
        c.cue("many steps away", *extra, FadeIn(bl), row[0][0].animate.set_stroke(CRIMSON), row[5][0].animate.set_stroke(CRIMSON),
              rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — attention: every word linked to every other, one step apart.
# ─────────────────────────────────────────────────────────────────────────────
class B02_AllAtOnce(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("Every word, all at once")
        row = _six().move_to(P(DOWN * 0.9, LEFT * 0.75 + UP * 0.15))
        src = _foot("self-attention · Vaswani et al., 2017, Table 1")
        c.cue("Attention lets every", Write(title), FadeIn(row), FadeIn(src), rt=0.8)

        first = VGroup(*[_link(row[0], row[j], color=TEAL, width=3.2) for j in range(1, 6)])
        c.cue("every other word", LaggedStart(*[Create(a) for a in first], lag_ratio=0.12), row[0][0].animate.set_stroke(TEAL), rt=0.9)

        rest = VGroup(*[_link(row[i], row[j], color=GHOST, width=2.0) for i in range(1, 6) for j in range(i + 1, 6)])
        c.cue("all at once", LaggedStart(*[Create(a) for a in rest], lag_ratio=0.04), rt=0.9)

        lab = _t("any two words: one step", size=24, color=TEAL, weight="BOLD")
        _fit(lab).next_to(row, P(DOWN, DOWN), buff=0.45)
        if PORTRAIT:
            lab.set_x(0)
        c.cue("one step apart", FadeIn(lab), first[4].animate.set_stroke(CRIMSON, width=4.5), row[5][0].animate.set_stroke(CRIMSON), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — the Figure 4 sentence; what does "its" refer to?
# ─────────────────────────────────────────────────────────────────────────────
class B03_Its(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("What does “its” point to?")
        words = _sentence().move_to(P(DOWN * 0.15, DOWN * 0.2))
        src = _foot("example sentence: Vaswani et al., 2017, Figure 4")
        c.cue("Take an example", Write(title), LaggedStart(*[FadeIn(w) for w in words], lag_ratio=0.06), FadeIn(src), rt=1.1)

        q = _t("?", size=44, color=TEAL, weight="BOLD").next_to(words[ITS], P(DOWN, RIGHT), buff=0.2)
        ul = Line(words[ITS].get_corner(DL) + DOWN * 0.1, words[ITS].get_corner(DR) + DOWN * 0.1, color=TEAL, stroke_width=4)
        c.cue("What does its", words[ITS][0].animate.set_stroke(TEAL, width=4.0), words[ITS][1].animate.set_color(TEAL),
              Create(ul), FadeIn(q, shift=UP * 0.15), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — scores for every word, turned into weights that add up to one.
# ─────────────────────────────────────────────────────────────────────────────
SCORES = [0.5, 1.6, 0.3, 0.6, 0.4, 0.7, 0.5, 0.9, 1.5, 0.4, 0.3, 0.6]   # illustrative
WEIGHTS = [0.024, 0.40, 0.024, 0.024, 0.024, 0.024, 0.024, 0.024, 0.36, 0.024, 0.024, 0.024]   # illustrative, sum 1


def _weight_bars(words, vals, color, hmax):
    bars = VGroup()
    for w, v in zip(words, vals):
        b = Rectangle(width=P(0.3, 0.22), height=max(hmax * v, 0.03), stroke_width=0, fill_color=color, fill_opacity=1.0)
        b.next_to(w, UP, buff=0.08)
        bars.add(b)
    return bars


class B04_Scores(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("Scores, then weights")
        words = _sentence().move_to(P(DOWN * 0.55, UP * 0.6))
        words[ITS][0].set_stroke(TEAL, width=4.0); words[ITS][1].set_color(TEAL)
        src = _foot("scores and weights are illustrative · softmax, Vaswani et al., 2017, §3.2.1")
        ul = Line(words[ITS].get_corner(DL) + DOWN * 0.1, words[ITS].get_corner(DR) + DOWN * 0.1, color=TEAL, stroke_width=4)
        c.cue("When the model", Write(title), FadeIn(words), Create(ul), FadeIn(src), rt=0.9)

        sl = _cite("relevance scores").next_to(words, DOWN, buff=0.25)
        wl = _t("weights · total = 1", size=22, color=TEAL, weight="BOLD").next_to(words, DOWN, buff=0.25)
        if PORTRAIT:   # no room above stacked words: score = outline weight, weight = colour
            others = [k for k in range(12) if k != ITS]
            c.cue("scores every other", *[words[k][0].animate.set_stroke(SOFT, width=1.2 + 2.6 * SCORES[k] / 1.6) for k in others],
                  FadeIn(sl), rt=0.9)
            chart = VGroup()
            for k, (lab, v, col) in enumerate((("Law", 0.40, TEAL), ("application", 0.36, TEAL), ("the other ten", 0.24, SOFT))):
                y = wl.get_bottom()[1] - 0.3 - k * 0.32
                chart.add(_cite(lab).move_to([-0.35 - _cite(lab).width / 2, y, 0]), _bar(-0.2, y, 3.6 * v, 0.2, col))
            c.cue("into weights that", *[words[k][0].animate.set_stroke(TEAL if WEIGHTS[k] > 0.1 else GHOST,
                                                                          width=4.0 if WEIGHTS[k] > 0.1 else 1.2) for k in others],
                  FadeOut(sl), FadeIn(wl), *[GrowFromEdge(m, LEFT) if i % 2 else FadeIn(m) for i, m in enumerate(chart)], rt=0.9)
        else:
            hmax = 0.55
            sc = _weight_bars(words, [s / 1.6 for s in SCORES], SOFT, hmax)
            c.cue("scores every other", LaggedStart(*[GrowFromEdge(b, DOWN) for b in sc], lag_ratio=0.05), FadeIn(sl), rt=0.9)
            wt = _weight_bars(words, [w / 0.4 for w in WEIGHTS], TEAL, hmax)
            c.cue("into weights that", *[Transform(a, b) for a, b in zip(sc, wt)], FadeOut(sl), FadeIn(wl), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — very sharp: "its" lands on Law and application, and is rebuilt from them.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Blend(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Very sharp attention")
        words = _sentence().move_to(P(UP * 0.55, UP * 0.85))
        words[ITS][0].set_stroke(TEAL, width=4.0); words[ITS][1].set_color(TEAL)
        src = _foot("attention from “its”: Vaswani et al., 2017, Figure 4")
        c.cue("In the paper", Write(title), FadeIn(words), FadeIn(src), rt=0.8)

        l1, l2 = _links(words)
        c.cue("very sharp", Create(l1), Create(l2), words[LAW][0].animate.set_stroke(TEAL, width=3.2),
              words[APP][0].animate.set_stroke(TEAL, width=3.2), rt=0.8)

        new = _wbox("its", color=TEAL, size=28, width=3.2)
        parts = VGroup(_t("= mostly", size=22, color=INK), _wbox("Law", color=TEAL, size=22), _t("+", size=26, color=INK),
                       _wbox("application", color=TEAL, size=22)).arrange(RIGHT, buff=0.18)
        eq = VGroup(new, parts).arrange(P(RIGHT, DOWN), buff=0.25)
        _fit(eq).move_to(P(DOWN * 1.75, DOWN * 1.9))
        nl = _cite("a new “its”, built from what it attends to").next_to(eq, DOWN, buff=0.15)
        _fit(nl)
        c.cue("builds a new", FadeIn(eq, shift=UP * 0.2), FadeIn(nl), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — query, key, value.
# ─────────────────────────────────────────────────────────────────────────────
class B06_QKV(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("Three parts per word")
        word = _wbox("its", color=INK, size=30, width=2.6).move_to(P([-4.6, 0.0, 0], [0, 2.1, 0]))
        src = _foot("query, key, value · Vaswani et al., 2017, §3.2")
        names = [("query", "what it's looking for", TEAL), ("key", "what it offers", SLATE), ("value", "what it passes on", INK)]
        ys = [P(1.35, 0.75), P(0.0, -0.45), P(-1.35, -1.65)]
        cards, arrows = VGroup(), VGroup()
        for (n, d, col), y in zip(names, ys):
            box = RoundedRectangle(corner_radius=0.12, width=P(6.4, 3.7), height=P(0.95, 0.85), color=col, stroke_width=2.4)
            box.move_to([P(1.2, 0.0), y, 0])
            nt = _t(n, size=24, color=col, weight="BOLD")
            dt = _t(d, size=20, color=INK)
            txt = VGroup(nt, dt).arrange(RIGHT, buff=0.3) if not PORTRAIT else VGroup(nt, dt).arrange(DOWN, buff=0.08)
            _fit(txt, box.width - 0.4).move_to(box)
            cards.add(VGroup(box, txt))
            start = word.get_right() if not PORTRAIT else word.get_bottom()
            end = box.get_left() if not PORTRAIT else box.get_top()
            arrows.add(_arrow(start, end, color=col, buff=0.12))
        if PORTRAIT:   # one arrow down into the stack
            arrows = VGroup(_arrow(word.get_bottom(), cards[0].get_top(), color=INK, buff=0.12))
        c.cue("Inside, each word", Write(title), FadeIn(word), FadeIn(src), *([GrowArrow(a) for a in arrows] if PORTRAIT else []),
              rt=0.8)
        for k, anchor in enumerate(("A query", "A key", "a value")):
            extra = [] if PORTRAIT else [GrowArrow(arrows[k])]
            c.cue(anchor, *extra, Create(cards[k][0]), FadeIn(cards[k][1]), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — eight heads, each with its own pattern.
# ─────────────────────────────────────────────────────────────────────────────
HEADS = [[(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [(5, 0)], [(2, 0), (2, 5)], [(1, 4), (4, 5)],
         [(3, 0), (3, 1)], [(0, 5), (1, 5), (2, 5)], [(1, 2), (3, 5)], [(4, 0), (4, 2)]]


def _head(w, h, pattern):
    card = _card(w, h, stroke=SLATE, width=1.6)
    dots = VGroup(*[Dot(radius=0.07, color=INK) for _ in range(6)]).arrange(RIGHT, buff=(w - 0.8) / 5 - 0.14)
    dots.move_to(card.get_center() + DOWN * h * 0.22)
    arcs = VGroup(*[ArcBetweenPoints(dots[min(a, b)].get_top() + UP * 0.04, dots[max(a, b)].get_top() + UP * 0.04,
                                     angle=-PI / 2.2, color=GHOST, stroke_width=2.6) for a, b in pattern])
    return VGroup(card, dots, arcs)


class B07_Heads(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("Eight heads at once")
        w, h = P(2.7, 1.7), P(1.45, 1.05)
        heads = VGroup(*[_head(w, h, p) for p in HEADS])
        heads.arrange_in_grid(P(2, 4), P(4, 2), buff=P(0.3, 0.18)).move_to(P(DOWN * 0.15, DOWN * 0.1))
        src = _foot("h = 8 heads · Vaswani et al., 2017, §3.2.2 and Figures 3–5")
        c.cue("And it does", Write(title), FadeIn(heads[0]), FadeIn(src), rt=0.8)
        c.cue("eight attention heads", LaggedStart(*[FadeIn(x) for x in heads[1:]], lag_ratio=0.12), rt=1.0)
        cols = [TEAL, CRIMSON, SLATE, TEAL, CRIMSON, SLATE, TEAL, CRIMSON]
        c.cue("different heads learn", *[a.animate.set_stroke(col, width=3.4) for hd, col in zip(heads, cols) for a in hd[2]], rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — English→German: 28.4 BLEU, > 2 points above the best earlier; 3.5 days on 8 GPUs.
# ─────────────────────────────────────────────────────────────────────────────
class B08_Result(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Better translations, trained faster")
        x0, x1 = P(-1.6, -1.7), P(5.0, 1.2)
        u = (x1 - x0) / 30
        ax = _axis(x0, x1, P(-0.6, -0.7), [(x0 + k * 10 * u, str(k * 10)) for k in range(4)])
        al = _cite("translation score (BLEU), English → German").next_to(ax, DOWN, buff=0.35)
        _fit(al).set_x(P(al.get_center()[0], 0))
        h = P(0.55, 0.45)
        y1, y2 = P(1.45, 1.75), P(0.45, 0.45)
        b1 = _bar(x0, y1, u * 28.4, h, TEAL)
        b2 = _bar(x0, y2, u * 26.4, h, SOFT)
        l1 = _t("Transformer", size=22, color=INK, weight="BOLD")
        l2 = _t("best earlier", size=22, color=INK, weight="BOLD")
        for l, y in ((l1, y1), (l2, y2)):
            l.move_to([x0 - 0.3 - l.width / 2, y, 0]) if not PORTRAIT else l.move_to([x0 + l.width / 2, y + h / 2 + 0.22, 0])
        src = _foot("WMT 2014 · Vaswani et al., 2017, §6.1")
        c.cue("On English to", Write(title), Create(ax), FadeIn(al), FadeIn(l1), FadeIn(l2), FadeIn(src), rt=0.9)

        v1 = _t("28.4", size=24, color=TEAL, weight="BOLD").next_to(b1, RIGHT, buff=0.12)
        c.cue("twenty-eight point four", GrowFromEdge(b1, LEFT), FadeIn(v1), rt=0.7)
        v2 = _t("2+ lower", size=P(20, 18), color=SOFT, weight="BOLD").next_to(b2, RIGHT, buff=0.12)
        c.cue("more than two", GrowFromEdge(b2, LEFT), FadeIn(v2), rt=0.7)

        chips = VGroup(*[Square(side_length=P(0.34, 0.26), color=SLATE, stroke_width=2.0) for _ in range(8)]).arrange(RIGHT, buff=0.1)
        cl = _t("3.5 days on 8 GPUs", size=22, color=SLATE, weight="BOLD")
        g = VGroup(chips, cl).arrange(RIGHT, buff=0.3) if not PORTRAIT else VGroup(chips, cl).arrange(DOWN, buff=0.15)
        _fit(g).next_to(al, DOWN, buff=P(0.4, 0.35))
        c.cue("three and a", LaggedStart(*[Create(s) for s in chips], lag_ratio=0.08), FadeIn(cl), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — the cost: pairs grow with the square of the length.
# ─────────────────────────────────────────────────────────────────────────────
def _pairs(n, cell, color=SLATE):
    return VGroup(*[Square(side_length=cell, color=color, stroke_width=1.4) for _ in range(n * n)]).arrange_in_grid(n, n, buff=0.03)


class B09_Cost(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("The cost: every pair")
        cell = P(0.27, 0.2)
        g4 = _pairs(4, cell).move_to(P([-3.3, 0.1, 0], [0, 1.55, 0]))
        l4 = _t("4 words → 16 pairs", size=22, color=SLATE, weight="BOLD").next_to(g4, DOWN, buff=0.2)
        src = _foot("self-attention cost per layer ∝ n² · Vaswani et al., 2017, Table 1")
        c.cue("There is a", Write(title), Create(g4), FadeIn(l4), FadeIn(src), rt=0.9)

        g8 = _pairs(8, cell, color=CRIMSON).move_to(P([2.6, 0.1, 0], [0, -1.05, 0]))
        top8 = g8[:8]
        c.cue("doubling the length", Create(top8), rt=0.6)
        l8 = _t("8 words → 64 pairs", size=22, color=CRIMSON, weight="BOLD").next_to(g8, DOWN, buff=0.2)
        x4 = _t("2× the words = 4× the pairs", size=24, color=INK, weight="BOLD")
        _fit(x4).next_to(src, UP, buff=P(0.35, 0.25))
        if not PORTRAIT:
            x4.next_to(VGroup(l4, l8), DOWN, buff=0.4)
        c.cue("four times as", LaggedStart(*[Create(s) for s in g8[8:]], lag_ratio=0.01), FadeIn(l8), FadeIn(x4), rt=1.0)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — each word gathers from the words that matter; "Attention Is All You Need".
# ─────────────────────────────────────────────────────────────────────────────
class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("Where it looks")
        words = _sentence().move_to(P(UP * 0.55, UP * 0.85))
        far, near = _links(words, width=3.6)
        src = _foot("Vaswani et al., 2017")
        c.cue("So attention lets", Write(title), FadeIn(words), Create(near), FadeIn(src), rt=0.9)

        c.cue("wherever they are", Create(far), words[LAW][0].animate.set_stroke(TEAL, width=3.0),
              words[APP][0].animate.set_stroke(TEAL, width=3.0), words[ITS][0].animate.set_stroke(TEAL, width=3.6), rt=0.8)

        t = _t("“Attention Is All You Need”", size=32, color=INK, weight="BOLD")
        _fit(t).move_to(P(DOWN * 1.85, DOWN * 2.0))
        ul = Line(t.get_corner(DL) + DOWN * 0.12, t.get_corner(DR) + DOWN * 0.12, color=CRIMSON, stroke_width=3)
        c.cue("attention is all", FadeIn(t), Create(ul), rt=0.8)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), ["Where It Looks"], "how attention works")
