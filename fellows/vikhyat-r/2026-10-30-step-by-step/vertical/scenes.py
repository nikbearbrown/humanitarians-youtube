"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-step-by-step ("Think Step by Step").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-step-by-step/vertical")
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


PROBLEM = "The cafeteria had 23 apples. If they used 20 to make lunch\nand bought 6 more, how many apples do they have?"
PROBLEM_P = "The cafeteria had 23 apples.\nIf they used 20 to make lunch\nand bought 6 more, how many\napples do they have?"


def _problem(size=22, stroke=INK):
    t = _t(P(PROBLEM, PROBLEM_P), size=size, color=INK)
    _fit(t, 2 * XS - 0.6)
    box = _card(t.width + 0.5, t.height + 0.4, stroke=stroke, width=1.8)
    return VGroup(box, t.move_to(box))


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — the cafeteria problem (Wei et al., 2022, Figure 1), as apples.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Problem(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("A word problem")
        card = _problem().move_to(P(UP * 1.75, UP * 2.0))
        src = _foot("Wei et al., 2022 · Figure 1")
        c.cue("Take a simple", Write(title), Create(card[0]), FadeIn(card[1]), FadeIn(src), rt=0.9)

        r, step, per = P(0.17, 0.13), P(0.45, 0.36), P(15, 6)
        y0 = P(0.15, 0.45)

        def slot(i):
            return np.array([(i % per - (per - 1) / 2) * step, y0 - (i // per) * step, 0])

        apples = VGroup(*[Circle(radius=r, color=TEAL, stroke_width=2.6).move_to(slot(i)) for i in range(23)])
        eq = _t("23", size=36, color=TEAL, weight="BOLD")
        m20 = _t("− 20", size=36, color=CRIMSON, weight="BOLD")
        p6 = _t("+ 6", size=36, color=TEAL, weight="BOLD")
        qm = _t("= ?", size=36, color=INK, weight="BOLD")
        row = VGroup(eq, m20, p6, qm).arrange(RIGHT, buff=0.3).move_to([0, P(-1.75, -2.25), 0])
        _fit(row)
        c.cue("twenty-three apples", LaggedStart(*[GrowFromCenter(a) for a in apples], lag_ratio=0.03), FadeIn(eq), rt=0.9)

        c.cue("used twenty", *[a.animate.set_stroke(GHOST, width=1.6) for a in apples[:20]],
              FadeIn(m20), rt=0.7)

        new = VGroup(*[Circle(radius=r, color=TEAL, stroke_width=2.6, fill_color=TEAL, fill_opacity=1.0).move_to(slot(23 + i))
                       for i in range(6)])
        c.cue("six more", LaggedStart(*[GrowFromCenter(a) for a in new], lag_ratio=0.1), FadeIn(p6), rt=0.7)

        c.cue("How many apples", FadeIn(qm, scale=1.2), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — answer only: the model says 27; the right answer is 9.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Wrong(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("Answer only")
        card = _problem(size=P(24, 22)).move_to(P(UP * 1.4, UP * 1.75))
        ask = _t("A: The answer is …", size=24, color=SLATE, weight="BOLD").next_to(card, DOWN, buff=0.3)
        ask.align_to(card, LEFT)
        src = _foot("standard prompting · Wei et al., 2022, Figure 1")
        c.cue("In the paper's", Write(title), Create(card[0]), FadeIn(card[1]), FadeIn(ask), FadeIn(src), rt=0.9)

        bx = P(-2.8, -0.95)
        y = P(-1.4, -1.2)
        n27 = _t("27", size=P(80, 60), color=CRIMSON, weight="BOLD").move_to([bx, y, 0])
        x27 = _xmark(s=P(0.5, 0.4)).next_to(n27, RIGHT, buff=0.2)
        l27 = _cite("the model's answer").next_to(n27, DOWN, buff=0.15)
        c.cue("said twenty-seven", FadeIn(n27, scale=1.2), Create(x27), FadeIn(l27), rt=0.7)

        n9 = _t("9", size=P(80, 60), color=TEAL, weight="BOLD").move_to([-bx, y, 0])
        t9 = _tick(s=P(0.5, 0.4)).next_to(n9, RIGHT, buff=0.2)
        l9 = _cite("the right answer").next_to(n9, DOWN, buff=0.15)
        c.cue("answer is nine", FadeIn(n9, scale=1.2), Create(t9), FadeIn(l9), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — a worked example in the prompt; the model writes its own steps.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Steps(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("Show the steps")
        ex_txt = _t(P("Q: Roger has 5 tennis balls. He buys\n2 more cans of 3 tennis balls each…\n\n"
                      "A: Roger started with 5 balls.\n2 cans of 3 is 6.\n5 + 6 = 11.",
                      "Q: Roger has 5 tennis balls.\nHe buys 2 more cans of 3…\n"
                      "A: Roger started with 5 balls.\n2 cans of 3 is 6.\n5 + 6 = 11."), size=P(20, 22), color=INK)
        _fit(ex_txt, P(5.6, 3.6))
        ex = VGroup(_card(ex_txt.width + 0.5, ex_txt.height + 0.5, stroke=SLATE, width=1.8), ex_txt)
        ex[1].move_to(ex[0])
        ex.move_to(P([-3.25, 0.1, 0], [0, 1.6, 0]))
        el = _cite("worked example, in the prompt").next_to(ex, UP, buff=0.12)
        src = _foot("chain-of-thought prompting · Wei et al., 2022, Figure 1")
        c.cue("Now put a", Write(title), Create(ex[0]), FadeIn(ex[1]), FadeIn(el), FadeIn(src), rt=0.9)

        aw, ah = P(5.2, 3.8), P(ex[0].height, 2.1)
        ac = _card(aw, ah, stroke=TEAL, width=2.2).move_to(P([3.35, 0.1, 0], [0, -1.15, 0]))
        al = _cite("the model's answer").next_to(ac, UP, buff=0.12)
        c.cue("writes its own", Create(ac), FadeIn(al), rt=0.6)

        s1 = _t("23 − 20 = 3", size=30, color=INK, weight="BOLD")
        s2 = _t("3 + 6 = 9", size=30, color=TEAL, weight="BOLD")
        VGroup(s1, s2).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(ac)
        n1 = Circle(radius=0.18, color=SLATE, stroke_width=2.2).next_to(s1, LEFT, buff=0.25)
        n2 = Circle(radius=0.18, color=TEAL, stroke_width=2.2).next_to(s2, LEFT, buff=0.25).align_to(n1, LEFT)
        d1 = _t("1", size=18, color=SLATE, weight="BOLD").move_to(n1)
        d2 = _t("2", size=18, color=TEAL, weight="BOLD").move_to(n2)
        c.cue("minus twenty is", Create(n1), FadeIn(d1), FadeIn(s1, shift=RIGHT * 0.15), rt=0.6)
        tk = _tick().next_to(s2, RIGHT, buff=0.25)
        c.cue("plus six is", Create(n2), FadeIn(d2), FadeIn(s2, shift=RIGHT * 0.15), Create(tk), ac.animate.set_stroke(TEAL, width=3.2), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — chain-of-thought prompting: eight worked examples, then the question.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Name(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("Chain-of-thought prompting")
        sub = _t("worked examples first, then your question", size=24, color=SLATE)
        _fit(sub).next_to(title, DOWN, buff=0.3)
        src = _foot("Wei et al., 2022 · eight exemplars for the math benchmarks")
        c.cue("That's chain-of-thought", Write(title), FadeIn(sub), FadeIn(src), rt=0.9)

        cw, ch = P(1.05, 0.78), P(1.35, 1.0)
        cards = VGroup(*[_page(cw, ch, SLATE) for _ in range(8)])
        if PORTRAIT:
            cards.arrange_in_grid(2, 4, buff=0.15)
        else:
            cards.arrange(RIGHT, buff=0.2)
        q = _node("question", P(1.7, 2.0), P(1.35, 0.8), stroke=TEAL, size=20)
        row = VGroup(cards, q).arrange(P(RIGHT, DOWN), buff=P(0.45, 0.6)).move_to(P(DOWN * 0.15, DOWN * 0.35))
        c.cue("a few examples", LaggedStart(*[FadeIn(k, shift=UP * 0.15) for k in cards], lag_ratio=0.12), rt=1.0)
        c.cue("before the question", FadeIn(q), q[0].animate.set_stroke(TEAL, width=3.0), rt=0.6)

        br = Brace(cards, DOWN, color=SOFT)
        bl = _t("8 worked examples", size=22, color=SLATE, weight="BOLD").next_to(br, DOWN, buff=0.12)
        if PORTRAIT:
            br = Brace(cards, UP, color=SOFT)
            bl.next_to(br, UP, buff=0.1)
        c.cue("used eight", Create(br), FadeIn(bl), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — GSM8K, PaLM 540B: 17.9% → 56.9%; prior best 55%.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Result(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Math word problems solved")
        rows = [("answer only", 17.9, SLATE), ("with steps", 56.9, TEAL), ("previous best (trained for it)", 55.0, SOFT)]
        x0, x1 = P(-0.4, -1.7), P(5.0, 1.0)
        labs, tracks, bars, vals = _hbars(rows, 100, P(1.2, 1.6), P(1.2, 1.35), P(0.5, 0.42), x0, x1, fmt="{:g}%")
        ax = _axis(x0, x1, P(-1.6, -1.95), [(x0 + k * (x1 - x0) / 4, f"{k * 25}%") for k in range(5)])
        src = _foot("GSM8K · PaLM 540B · Wei et al., 2022, Table 2 and Figure 2")
        c.cue("On grade-school", Write(title), Create(tracks), FadeIn(labs), FadeIn(ax), FadeIn(src), rt=0.9)
        c.cue("about eighteen percent", GrowFromEdge(bars[0], LEFT), FadeIn(vals[0]), rt=0.7)
        c.cue("about fifty-seven", GrowFromEdge(bars[1], LEFT), FadeIn(vals[1]), rt=0.7)
        c.cue("the previous best", GrowFromEdge(bars[2], LEFT), FadeIn(vals[2]), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — only large models gain: PaLM 8B / 62B / 540B on GSM8K.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Scale(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("Only large models gained")
        data = [("8B", 4.9, 4.1), ("62B", 9.6, 29.9), ("540B", 17.9, 56.9)]
        gx = [P(-3.6, -1.2), P(0.0, 0.0), P(3.6, 1.2)]
        bw, base, u = P(0.85, 0.42), P(-1.75, -1.55), P(0.062, 0.055)
        axis = Line([P(-5.4, -1.95), base, 0], [P(5.4, 1.95), base, 0], color=SOFT, stroke_width=1.8)
        names = VGroup(*[_t(f"PaLM {n}", size=P(22, 18), color=INK, weight="BOLD").move_to([x, base - 0.35, 0]) for (n, _, _), x in zip(data, gx)])
        sw1 = Rectangle(width=0.3, height=0.2, stroke_width=0, fill_color=SLATE, fill_opacity=1.0)
        sw2 = Rectangle(width=0.3, height=0.2, stroke_width=0, fill_color=TEAL, fill_opacity=1.0)
        leg = VGroup(VGroup(sw1, _cite("answer only")).arrange(RIGHT, buff=0.1),
                     VGroup(sw2, _cite("with steps")).arrange(RIGHT, buff=0.1)).arrange(RIGHT, buff=0.5)
        leg.next_to(title, DOWN, buff=0.3)
        std, cot, sv, cv = VGroup(), VGroup(), VGroup(), VGroup()
        for (n, a, b), x in zip(data, gx):
            r1 = Rectangle(width=bw, height=u * a, stroke_width=0, fill_color=SLATE, fill_opacity=1.0)
            r1.move_to([x - bw * 0.55, base + u * a / 2, 0])
            r2 = Rectangle(width=bw, height=u * b, stroke_width=0, fill_color=TEAL, fill_opacity=1.0)
            r2.move_to([x + bw * 0.55, base + u * b / 2, 0])
            std.add(r1); cot.add(r2)
            sv.add(_cite(f"{a:g}").next_to(r1, UP, buff=0.08))
            cv.add(_t(f"{b:g}", size=18, color=TEAL, weight="BOLD").next_to(r2, UP, buff=0.08))
        src = _foot("GSM8K, % solved · Wei et al., 2022, Table 2")
        c.cue("But it only", Write(title), Create(axis), FadeIn(names), FadeIn(leg), *[GrowFromEdge(r, DOWN) for r in std],
              FadeIn(sv), FadeIn(src), rt=0.9, until="helped large models")
        c.cue("helped large models", GrowFromEdge(cot[1], DOWN), GrowFromEdge(cot[2], DOWN), FadeIn(cv[1]), FadeIn(cv[2]), rt=0.8)
        cot[0].set_fill(CRIMSON); cv[0].set_color(CRIMSON)
        c.cue("ten billion parameters", GrowFromEdge(cot[0], DOWN), FadeIn(cv[0]), rt=0.6)
        q = _t("“fluent but illogical”", size=22, color=CRIMSON, weight="BOLD")
        _fit(q, P(4.0, 2.4)).next_to(VGroup(std[0], cot[0]), UP, buff=P(0.6, 0.5))
        if PORTRAIT:
            q.next_to(leg, DOWN, buff=0.25).set_x(0)
        c.cue("fluent steps", FadeIn(q), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — zero-shot: no examples, just "Let's think step by step."
# ─────────────────────────────────────────────────────────────────────────────
class B07_ZeroShot(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("No examples at all")
        who = _t("a second study", size=24, color=SLATE, weight="BOLD").next_to(title, DOWN, buff=0.3)
        src = _foot("Kojima et al., 2022 · Large Language Models are Zero-Shot Reasoners")
        c.cue("A second study", Write(title), FadeIn(who), FadeIn(src), rt=0.8)

        slots = VGroup(*[DashedVMobject(Rectangle(width=P(1.35, 0.8), height=P(1.7, 1.0), color=GHOST, stroke_width=2.0),
                                        num_dashes=24) for _ in range(P(4, 3))]).arrange(RIGHT, buff=0.25)
        slots.move_to(P(UP * 0.95, UP * 1.35))
        xs = VGroup(*[_xmark(s=0.4).move_to(s) for s in slots])
        sl = _cite("worked examples: none").next_to(slots, DOWN, buff=0.15)
        qa = VGroup(_t("Q: [your question]", size=P(30, 26), color=INK, weight="BOLD"),
                    _t("A:", size=P(30, 26), color=INK, weight="BOLD")).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        box = _card(P(9.6, 3.8), P(2.1, 2.0), stroke=INK, width=1.8).move_to(P(DOWN * 1.35, DOWN * 1.25))
        qa.move_to(box).align_to(box, LEFT).shift(RIGHT * 0.35)
        blank = Line(ORIGIN, RIGHT * P(4.6, 2.2), color=GHOST, stroke_width=2.4)
        blank.next_to(qa[1], RIGHT, buff=0.2).align_to(qa[1], DOWN)
        c.cue("No worked examples", Create(slots), Create(xs), FadeIn(sl), Create(box), FadeIn(qa), rt=0.8)
        fw = _cite("+ five words").next_to(box, DOWN, buff=0.15)
        c.cue("five words before", Create(blank), FadeIn(fw), rt=0.7)

        phrase = _t("Let's think step by step.", size=26, color=TEAL, weight="BOLD")
        _fit(phrase, P(4.6, 2.4)).next_to(qa[1], RIGHT, buff=0.2).align_to(qa[1], DOWN)
        if PORTRAIT:
            phrase.next_to(qa[1], DOWN, buff=0.15).align_to(qa[1], LEFT)
        c.cue("let's think step", FadeOut(blank), Write(phrase), box.animate.set_stroke(TEAL, width=3.0), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — text-davinci-002: MultiArith 17.7 → 78.7, GSM8K 10.4 → 40.7.
# ─────────────────────────────────────────────────────────────────────────────
class B08_ZeroResult(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Five words, big gains")
        rows = [("arithmetic set · no phrase", 17.7, SLATE), ("arithmetic set · step by step", 78.7, TEAL),
                ("grade school · no phrase", 10.4, SLATE), ("grade school · step by step", 40.7, TEAL)]
        x0, x1 = P(0.0, -1.85), P(5.0, 1.0)
        ys0, gap = P(1.5, 1.85), P(0.95, 1.05)
        labs, tracks, bars, vals = _hbars(rows, 100, ys0, gap, P(0.42, 0.36), x0, x1, size=20)
        src = _foot("MultiArith and GSM8K · text-davinci-002 · Kojima et al., 2022")
        c.cue("With one OpenAI", Write(title), Create(tracks), FadeIn(labs), FadeIn(src), rt=0.9)
        c.cue("about eighteen percent", GrowFromEdge(bars[0], LEFT), FadeIn(vals[0]), rt=0.6)
        c.cue("seventy-nine", GrowFromEdge(bars[1], LEFT), FadeIn(vals[1]), rt=0.7)
        c.cue("from ten to", GrowFromEdge(bars[2], LEFT), GrowFromEdge(bars[3], LEFT), FadeIn(vals[2]), FadeIn(vals[3]), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — the wording mattered (Kojima et al., Table 4, MultiArith).
# ─────────────────────────────────────────────────────────────────────────────
class B09_Wording(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("The wording mattered")
        rows = [("“Let's think step by step.”", 78.7, TEAL), ("“Let's think about this logically.”", 74.5, SLATE),
                ("“Let's think”", 57.5, SLATE), ("“By the way, I found a good restaurant nearby.”", 17.5, CRIMSON),
                ("“Abrakadabra!”", 15.5, CRIMSON)]
        x0, x1 = P(0.3, -1.85), P(5.1, 1.0)
        labs, tracks, bars, vals = _hbars(rows, 100, P(1.75, 2.05), P(0.82, 0.95), P(0.36, 0.3), x0, x1, size=18)
        src = _foot("MultiArith accuracy · text-davinci-002 · Kojima et al., 2022, Table 4")
        c.cue("The wording mattered", Write(title), Create(tracks), FadeIn(labs), GrowFromEdge(bars[0], LEFT), FadeIn(vals[0]),
              FadeIn(src), rt=0.9)
        c.cue("scored lower", GrowFromEdge(bars[1], LEFT), GrowFromEdge(bars[2], LEFT), FadeIn(vals[1]), FadeIn(vals[2]), rt=0.7)
        c.cue("Phrases unrelated to", GrowFromEdge(bars[3], LEFT), GrowFromEdge(bars[4], LEFT), FadeIn(vals[3]), FadeIn(vals[4]), rt=0.7)
        xr = x0 + (x1 - x0) * 17.7 / 100
        ref = VGroup(*[Line([xr, t.get_bottom()[1] - 0.06, 0], [xr, t.get_top()[1] + 0.06, 0], color=INK, stroke_width=3.0)
                       for t in tracks])
        bot = tracks[-1].get_bottom()[1] - 0.12
        rl = _t("no phrase: 17.7%", size=20, color=INK, weight="BOLD").next_to([xr, bot, 0], DOWN, buff=0.15)
        rl.align_to([x0, 0, 0], LEFT)
        c.cue("none at all", Create(ref), FadeIn(rl), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — the caveats, and the takeaway.
# ─────────────────────────────────────────────────────────────────────────────
class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("What it shows, and what it doesn't")
        cw, ch = P(5.4, 3.7), P(2.6, 1.75)
        lc, rc = _card(cw, ch, stroke=SLATE, width=1.8), _card(cw, ch, stroke=SLATE, width=1.8)
        VGroup(lc, rc).arrange(P(RIGHT, DOWN), buff=P(0.6, 0.3)).move_to(P(UP * 0.5, UP * 0.75))
        src = _foot("Wei et al., 2022 · §6 Discussion")
        c.cue("The authors are", Write(title), Create(lc), Create(rc), FadeIn(src), rt=0.8)

        l1 = _t("steps aren't proof\nof reasoning", size=24, color=INK, weight="BOLD")
        _fit(l1, cw - 0.5).move_to(lc).shift(UP * ch * 0.12)
        q = _t("?", size=40, color=SLATE, weight="BOLD")
        ring = Circle(radius=P(0.32, 0.26), color=SLATE, stroke_width=2.4)
        mark = VGroup(ring, q.move_to(ring))
        if PORTRAIT:
            l1.move_to(lc).shift(LEFT * 0.35)
            mark.next_to(l1, RIGHT, buff=0.15)
        else:
            mark.next_to(l1, DOWN, buff=0.2)
        c.cue("doesn't prove a", FadeIn(l1), Create(ring), FadeIn(q), rt=0.7)

        steps = VGroup(*[Line(ORIGIN, RIGHT * P(2.2, 1.6), color=c_, stroke_width=5) for c_ in (TEAL, CRIMSON, TEAL)])
        steps.arrange(DOWN, buff=P(0.3, 0.24), aligned_edge=LEFT)
        marks = VGroup(_tick(s=P(0.24, 0.16)), _xmark(s=P(0.22, 0.15)), _tick(s=P(0.24, 0.16)))
        for m, s in zip(marks, steps):
            m.next_to(s, RIGHT, buff=0.15)
        sl = VGroup(_cite("step"), _cite("step"), _cite("answer"))
        for t, s in zip(sl, steps):
            t.next_to(s, LEFT, buff=0.15)
        ill = VGroup(sl, steps, marks).move_to(rc).shift(DOWN * ch * 0.12)
        l2 = _t("a wrong step, a right answer", size=22, color=CRIMSON, weight="BOLD")
        _fit(l2, cw - 0.5).next_to(rc.get_top(), DOWN, buff=0.2)
        c.cue("steps can be", FadeIn(l2), *[Create(s) for s in steps], FadeIn(sl), FadeIn(marks), rt=0.8)

        tk = _t("multi-step math, a large model: show the work", size=26, color=TEAL, weight="BOLD")
        _fit(tk).next_to(VGroup(lc, rc), DOWN, buff=P(0.45, 0.3))
        ul = Line(tk.get_corner(DL) + DOWN * 0.1, tk.get_corner(DR) + DOWN * 0.1, color=TEAL, stroke_width=3)
        c.cue("show its work", FadeIn(tk), Create(ul), rt=0.7)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["Think Step by Step"], ["Think Step", "by Step"]), "why showing the work helps AI")
