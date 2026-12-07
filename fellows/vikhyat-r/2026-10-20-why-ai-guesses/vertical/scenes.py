"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-why-ai-guesses ("Why AI Guesses").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-why-ai-guesses/vertical")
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


def _fit(m, w=None):   # this reel: default leaves a margin inside the safe width
    w = w or 2 * XS - 0.2
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def _foot(text):
    return _fit(_cite(text)).to_edge(DOWN, buff=0.7)


def _optdot(letter, r=None, color=INK):
    r = r or P(0.22, 0.17)
    c = Circle(radius=r, color=color, stroke_width=2.2)
    return VGroup(c, _t(letter, size=18, color=color, weight="BOLD").move_to(c))


def _score_row(label, w, h, value="", vcolor=INK):
    box = _card(w, h, stroke=SOFT, width=1.4)
    lab = _t(label, size=22, color=INK).move_to(box.get_left() + RIGHT * 0.2, aligned_edge=LEFT)
    val = _t(value, size=26, color=vcolor, weight="BOLD").move_to(box.get_right() + LEFT * 0.25, aligned_edge=RIGHT)
    return VGroup(box, lab, val)


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — a multiple-choice test: right +1, wrong 0, blank 0.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Test(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("A multiple-choice test")
        card = _card(P(5.6, 3.7), P(3.6, 2.75), stroke=INK, width=1.8).move_to(P([-3.0, 0.1, 0], [0, 1.25, 0]))
        q = _bars(1, card.width * 0.7, h=0.1, color=GHOST, widths=[1.0]).next_to(card.get_top(), DOWN, buff=0.4)
        opts = VGroup()
        for i, L in enumerate("ABCD"):
            d = _optdot(L)
            line = _bars(1, card.width * P(0.5, 0.45), h=0.07, color=GHOST, widths=[1.0])
            opts.add(VGroup(d, line.next_to(d, RIGHT, buff=0.25)))
        opts.arrange(DOWN, buff=P(0.32, 0.14), aligned_edge=LEFT).next_to(q, DOWN, buff=P(0.35, 0.25)).align_to(q, LEFT)
        rw, rh = P(4.4, 3.6), P(0.72, 0.5)
        rows = VGroup(_score_row("right", rw, rh), _score_row("wrong", rw, rh), _score_row("blank", rw, rh))
        rows.arrange(DOWN, buff=P(0.3, 0.14)).move_to(P([3.6, 0.1, 0], [0, -1.55, 0]))
        src = _foot("the exam analogy · Kalai et al., 2025")
        c.cue("Picture a multiple", Write(title), Create(card), FadeIn(q), FadeIn(opts),
              *[Create(r[0]) for r in rows], FadeIn(src), rt=0.9)

        v1 = _t("+1", size=28, color=TEAL, weight="BOLD").move_to(rows[0][0].get_right() + LEFT * 0.4)
        tk = _tick(0.3).next_to(opts[1], RIGHT, buff=0.2)
        c.cue("right answer earns", FadeIn(rows[0][1]), FadeIn(v1), Create(tk), opts[1][0].animate.set_color(TEAL), rt=0.6)

        v2 = _t("0", size=28, color=CRIMSON, weight="BOLD").move_to(rows[1][0].get_right() + LEFT * 0.4)
        xm = _xmark(0.26).next_to(opts[2], RIGHT, buff=0.2)
        c.cue("wrong answer earns", FadeIn(rows[1][1]), FadeIn(v2), Create(xm), opts[2][0].animate.set_color(CRIMSON), rt=0.6)

        v3 = _t("0", size=28, color=SOFT, weight="BOLD").move_to(rows[2][0].get_right() + LEFT * 0.4)
        c.cue("leaving it", FadeIn(rows[2][1]), FadeIn(v3), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — why guessing pays: four options → 0.25 points on average; a blank scores 0.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Guess(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("Why guessing pays")
        base_y, unit = P(-1.75, -1.6), P(3.2, 2.8)
        xs = P([-2.4, 2.4], [-0.95, 0.95])
        bw = P(2.2, 1.3)
        axis = Line([xs[0] - bw / 2 - 0.25, base_y, 0], [xs[1] + bw / 2 + 0.25, base_y, 0], color=SOFT, stroke_width=2)
        refs = VGroup(*[DashedVMobject(Rectangle(width=bw, height=unit).move_to([x, base_y + unit / 2, 0]),
                                       num_dashes=40).set_stroke(GHOST, 1.6) for x in xs])
        reft = _cite("1 point").next_to(refs[1], RIGHT if not PORTRAIT else UP, buff=0.1)
        if PORTRAIT:
            reft.next_to(refs, UP, buff=0.08)
        labs = VGroup(_t("guess", size=26, color=INK, weight="BOLD"), _t("leave it blank", size=26, color=INK, weight="BOLD"))
        for lab, x in zip(labs, xs):
            lab.move_to([x, base_y - 0.35, 0])
        _fit(labs[1], bw + 0.6)
        src = _foot("expected points on one question you don't know")
        c.cue("So when you're", Write(title), Create(axis), Create(refs), FadeIn(reft), FadeIn(labs), FadeIn(src), rt=0.8)

        opts = VGroup(*[_optdot(L, r=P(0.2, 0.15)) for L in "ABCD"]).arrange(RIGHT, buff=0.14)
        opts.move_to([xs[0], base_y + unit * P(0.62, 0.7), 0])
        c.cue("four options", LaggedStart(*[FadeIn(o, scale=0.6) for o in opts], lag_ratio=0.15),
              opts[2][0].animate.set_stroke(TEAL, 3.4), rt=0.7)

        g = Rectangle(width=bw, height=unit * 0.25, stroke_width=0, fill_color=TEAL, fill_opacity=1.0)
        g.move_to([xs[0], base_y + unit * 0.125, 0])
        gl = _t("0.25", size=30, color=TEAL, weight="BOLD").next_to(g, UP, buff=0.12)
        gl2 = _t("on average", size=16, color=BG, weight="BOLD").move_to(g)
        c.cue("a quarter of", GrowFromEdge(g, DOWN), FadeIn(gl), FadeIn(gl2), rt=0.7)

        z = Line([xs[1] - bw / 2, base_y, 0], [xs[1] + bw / 2, base_y, 0], color=CRIMSON, stroke_width=6)
        zl = _t("0", size=30, color=CRIMSON, weight="BOLD").next_to(z, UP, buff=0.15)
        c.cue("A blank never", Create(z), FadeIn(zl), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — ten popular tests; nine give no credit for "I don't know".
# ─────────────────────────────────────────────────────────────────────────────
BENCH = ["MMLU-Pro", "GPQA", "Omni-MATH", "IFEval", "WildBench", "BBH", "MATH (L5)", "MuSR", "SWE-bench", "HLE"]


class B03_Benchmarks(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("How AI tests are scored")
        frame = _card(P(12.0, 3.85), P(4.2, 5.0), stroke=SOFT, width=1.4).move_to(P(DOWN * 0.15, DOWN * 0.2))
        hdr = _cite("ten widely used leaderboard tests · credit for “I don't know”?").next_to(frame, UP, buff=0.1)
        _fit(hdr)
        src = _foot("Kalai et al., 2025, Table 2")
        c.cue("Language models are", Write(title), Create(frame), FadeIn(hdr), FadeIn(src), rt=0.8)

        rows = VGroup()
        for n in BENCH:
            nm = _t(n, size=22, color=INK)
            slot = Circle(radius=0.17, color=GHOST, stroke_width=1.8)
            rows.add(VGroup(nm, slot))
        cw = P(5.2, 3.3)
        for r in rows:
            r[0].move_to(ORIGIN, aligned_edge=LEFT)
            r[1].move_to([cw - 0.5, 0, 0])
        if PORTRAIT:
            rows.arrange(DOWN, buff=0.12).move_to(frame)
        else:
            rows.arrange_in_grid(rows=5, cols=2, buff=(0.9, 0.22), flow_order="dr").move_to(frame)
        c.cue("ten of the", LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.08), rt=1.0)

        marks = VGroup()
        for i, r in enumerate(rows):
            if BENCH[i] == "WildBench":
                m = Line(LEFT * 0.12, RIGHT * 0.12, color=SOFT, stroke_width=4).move_to(r[1])
            else:
                m = _xmark(0.22).move_to(r[1])
            marks.add(m)
        tally = _t("9 of 10: no credit at all · WildBench: partial", size=26, color=CRIMSON, weight="BOLD").next_to(frame, DOWN, buff=0.2)
        _fit(tally)
        c.cue("Nine give no", LaggedStart(*[Create(m) for m in marks], lag_ratio=0.06), FadeIn(tally), rt=1.0)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — tuned to be good test takers: right guesses add, wrong ones cost nothing.
# ─────────────────────────────────────────────────────────────────────────────
class B04_TestTaker(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("Tuned to be good test-takers")
        model = _node("model", P(2.2, 1.6), P(1.0, 0.7), stroke=SLATE, size=24).move_to(P([-4.3, 0.2, 0], [-0.9, 1.75, 0]))
        mh = P(3.6, 2.6)
        meter = _card(P(0.8, 0.7), mh, stroke=INK, width=1.8).move_to(P([4.6, -0.1, 0], [1.2, -0.65, 0]))
        ml = _cite("score").next_to(meter, DOWN, buff=0.1)
        guesses = _cite("its guesses").move_to(P([0.0, 1.55, 0], [-0.9, 0.85, 0]))
        src = _foot("Kalai et al., 2025: models are “optimized to be good test-takers”")
        c.cue("So models are", Write(title), FadeIn(model), Create(meter), FadeIn(ml), FadeIn(guesses), FadeIn(src), rt=0.8)

        ticks = VGroup(*[_tick(P(0.38, 0.3)) for _ in range(3)]).arrange(RIGHT, buff=P(0.5, 0.3))
        ticks.move_to(P([0.0, 0.75, 0], [-0.6, 0.2, 0]))
        fill = Rectangle(width=meter.width - 0.1, height=mh * 0.55, stroke_width=0, fill_color=TEAL, fill_opacity=1.0)
        fill.move_to(meter.get_bottom() + UP * (mh * 0.55 / 2 + 0.05))
        c.cue("raises the score", LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.25), GrowFromEdge(fill, DOWN), rt=0.9)

        xs = VGroup(*[_xmark(P(0.32, 0.26)) for _ in range(3)]).arrange(RIGHT, buff=P(0.56, 0.34))
        xs.move_to(P([0.0, -0.55, 0], [-0.6, -0.55, 0]))
        nl = _t("wrong: no penalty", size=24, color=CRIMSON, weight="BOLD").next_to(xs, DOWN, buff=0.25)
        _fit(nl, P(5.0, 2.3))
        c.cue("costs nothing", LaggedStart(*[Create(x) for x in xs], lag_ratio=0.25), FadeIn(nl), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05/B06 — SimpleQA: o4-mini 24 / 75 / 1; gpt-5-thinking-mini 22 / 26 / 52.
# ─────────────────────────────────────────────────────────────────────────────
OLD = ("o4-mini", 24, 75, 1)
NEW = ("gpt-5-thinking-mini", 22, 26, 52)
BX0, BX1 = P(-5.6, -1.7), P(5.6, 1.7)


def _track(y, h):
    return Rectangle(width=BX1 - BX0, height=h, color=GHOST, stroke_width=1.6).move_to([(BX0 + BX1) / 2, y, 0])


def _seg(y, h, a, b, color):
    u = (BX1 - BX0) / 100
    return _bar(BX0 + u * a, y, u * (b - a), h, color)


def _seglabel(seg, text, color, inside=True):
    t = _t(text, size=P(22, 18), color=BG if inside else color, weight="BOLD")
    return t.move_to(seg) if inside else t.next_to(seg, UP, buff=0.08)


def _legend():
    items = VGroup()
    for name, col in (("right", TEAL), ("wrong", CRIMSON), ("“I don't know”", SOFT)):
        sw = Rectangle(width=0.35, height=0.2, stroke_width=0, fill_color=col, fill_opacity=1.0)
        items.add(VGroup(sw, _cite(name)).arrange(RIGHT, buff=0.1))
    return items.arrange(RIGHT, buff=0.45)


def _name(text, y, h):
    t = _fit(_t(text, size=22, color=INK, weight="BOLD"))
    return t.next_to([BX0, y + h / 2, 0], UP, buff=0.12, aligned_edge=LEFT)


def _full(y, h, m):
    _, r, w, i = m
    segs = [_seg(y, h, 0, r, TEAL), _seg(y, h, r, r + w, CRIMSON), _seg(y, h, 100 - i, 100, SOFT)]
    labs = [_seglabel(segs[0], f"{r}%", TEAL), _seglabel(segs[1], f"{w}%", CRIMSON),
            _seglabel(segs[2], f"{i}%", SOFT, inside=i > 10)]
    return VGroup(*segs), VGroup(*labs)


class B05_Older(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("One fact quiz")
        y, h = P(0.4, 0.6), P(0.9, 0.7)
        tr = _track(y, h)
        nm = _name("older model (o4-mini)", y, h)
        leg = _legend().move_to(P(UP * 1.95, UP * 2.3))
        _fit(leg)
        ax = _axis(BX0, BX1, y - h / 2 - 0.35, [(BX0 + (BX1 - BX0) * k / 4, f"{25 * k}%") for k in range(5)])
        src = _foot("SimpleQA · OpenAI, Sept 2025 (GPT-5 system card)")
        c.cue("Here's what that", Write(title), Create(tr), FadeIn(nm), FadeIn(leg), Create(ax), FadeIn(src), rt=0.8)

        segs, labs = _full(y, h, OLD)
        c.cue("answered almost every", GrowFromEdge(segs[2], RIGHT), FadeIn(labs[2]), rt=0.6)
        c.cue("twenty-four percent", GrowFromEdge(segs[0], LEFT), FadeIn(labs[0]), rt=0.7)
        c.cue("seventy-five percent", GrowFromEdge(segs[1], LEFT), FadeIn(labs[1]), rt=0.8)
        c.finish()


class B06_Newer(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("A model that says “I don't know”")
        h = P(0.8, 0.62)
        y1, y2 = P(1.05, 1.35), P(-0.65, -0.55)
        t1, t2 = _track(y1, h), _track(y2, h)
        n1, n2 = _name("older (o4-mini)", y1, h), _name("newer (gpt-5-thinking-mini)", y2, h)
        old, oldl = _full(y1, h, OLD)
        leg = _legend().to_edge(DOWN, buff=P(1.25, 1.4))
        _fit(leg)
        src = _foot("SimpleQA · OpenAI, Sept 2025 (GPT-5 system card)")
        c.cue("A newer model", Write(title), Create(t1), Create(t2), FadeIn(n1), FadeIn(n2), FadeIn(old), FadeIn(oldl),
              FadeIn(leg), FadeIn(src), rt=0.8)

        new, newl = _full(y2, h, NEW)
        c.cue("more than half", GrowFromEdge(new[2], RIGHT), FadeIn(newl[2]), rt=0.7)
        c.cue("twenty-two percent", GrowFromEdge(new[0], LEFT), FadeIn(newl[0]), rt=0.7)
        c.cue("twenty-six percent", GrowFromEdge(new[1], LEFT), FadeIn(newl[1]), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — rank by accuracy vs by errors: 24 vs 22, but 75 vs 26 (2.9×).
# ─────────────────────────────────────────────────────────────────────────────
class B07_Rank(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        fw, fh = P(5.6, 3.7), P(2.2, 2.0)
        frames = VGroup(_card(fw, fh, stroke=SOFT, width=1.4), _card(fw, fh, stroke=SOFT, width=1.4))
        frames.arrange(P(RIGHT, DOWN), buff=P(0.6, 0.75)).move_to(P(DOWN * 0.15, DOWN * 0.25))
        heads = VGroup(_t("ranked by accuracy", size=22, color=TEAL, weight="BOLD"),
                       _t("ranked by wrong answers", size=22, color=CRIMSON, weight="BOLD"))
        for hd, f in zip(heads, frames):
            hd.next_to(f, UP, buff=0.12)
        c.hold(Create(frames), rt=0.29)

        title = _title("Same two models, two rankings")
        src = _foot("SimpleQA · OpenAI, Sept 2025")
        c.cue("Rank them by", Write(title), FadeIn(heads), FadeIn(src), rt=0.7)

        def rows(f, data, color):
            g = VGroup()
            for k, (nm, v) in enumerate(data):
                n = _fit(_t(f"{k + 1}.  {nm}", size=20, color=INK), fw * 0.68)
                val = _t(v, size=26, color=color, weight="BOLD")
                y = f.get_top()[1] - fh * (0.32 + 0.38 * k)
                n.move_to([f.get_left()[0] + 0.25 + n.width / 2, y, 0])
                val.move_to([f.get_right()[0] - 0.3 - val.width / 2, y, 0])
                pct = float(v.strip("%")) / 100
                bar = _bar(f.get_left()[0] + 0.25, y - P(0.32, 0.27), (fw - 0.5) * pct, 0.12, color)
                g.add(VGroup(n, val, bar))
            return g

        acc = rows(frames[0], [("o4-mini", "24%"), ("gpt-5-thinking-mini", "22%")], TEAL)
        c.cue("on top", FadeIn(acc[0], shift=UP * 0.15), FadeIn(acc[1], shift=UP * 0.15),
              frames[0].animate.set_stroke(TEAL, 2.2), rt=0.7)

        err = rows(frames[1], [("o4-mini", "75%"), ("gpt-5-thinking-mini", "26%")], CRIMSON)
        c.cue("Count the wrong", FadeIn(err), frames[1].animate.set_stroke(CRIMSON, 2.2), rt=0.7)

        big = _t("2.9× as many errors", size=P(30, 24), color=CRIMSON, weight="BOLD")
        _fit(big).next_to(frames, DOWN, buff=P(0.35, 0.25))
        c.cue("three times as", FadeIn(big, scale=1.2), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — facts seen once: if 20% of birthdays appear once, ≥ 20% wrong.
# ─────────────────────────────────────────────────────────────────────────────
SEEN = [12, 5, 1, 8, 3, 20, 1, 6, 9, 2, 4, 1, 15, 7, 3, 11, 2, 1, 6, 9]


class B08_Once(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Facts seen only once")
        cw, chh = P(0.98, 0.78), P(0.95, 0.72)
        cards = VGroup()
        for n in SEEN:
            box = _card(cw, chh, stroke=INK, width=1.6)
            band = Rectangle(width=cw, height=chh * 0.22, stroke_width=0, fill_color=SLATE, fill_opacity=1.0)
            band.move_to(box.get_top() + DOWN * chh * 0.11)
            num = _t(f"×{n}", size=18, color=INK).move_to(box.get_center() + DOWN * chh * 0.1)
            cards.add(VGroup(box, band, num))
        cards.arrange_in_grid(rows=P(2, 5), cols=P(10, 4), buff=P(0.2, 0.15)).move_to(P(UP * 0.35, UP * 0.6))
        cl = _cite("20 birthdays · how often each appears in the training text").next_to(cards, UP, buff=0.12)
        _fit(cl)
        src = _foot("Kalai et al., 2025 · the birthday example")
        c.cue("Part of it", Write(title), LaggedStart(*[FadeIn(k) for k in cards], lag_ratio=0.03), FadeIn(cl),
              FadeIn(src), rt=1.0)

        once = [i for i, n in enumerate(SEEN) if n == 1]
        ol = _t("seen once: 4 of 20", size=24, color=SLATE, weight="BOLD").next_to(cards, DOWN, buff=0.3)
        c.cue("seen only once", *[cards[i][0].animate.set_stroke(CRIMSON, 3) for i in once], FadeIn(ol), rt=0.7)

        xs = VGroup(*[_xmark(0.22).move_to(cards[i][0].get_corner(UR) + DL * 0.18) for i in once])
        res = _t("at least 20% likely wrong", size=26, color=CRIMSON, weight="BOLD").next_to(ol, DOWN, buff=0.2)
        _fit(res)
        c.cue("at least a fifth", LaggedStart(*[Create(x) for x in xs], lag_ratio=0.15), FadeIn(res), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — the fix: answer only above 90% sure; wrong −9, right +1, I don't know 0.
# ─────────────────────────────────────────────────────────────────────────────
class B09_Fix(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("Change the scoring")
        rw, rh = P(5.4, 3.6), P(0.7, 0.5)
        rows = VGroup(_score_row("right", rw, rh), _score_row("wrong", rw, rh), _score_row("“I don't know”", rw, rh))
        rows.arrange(DOWN, buff=P(0.22, 0.14)).move_to(P([-2.9, -0.3, 0], [0, -1.05, 0]))
        v1 = _t("+1", size=28, color=TEAL, weight="BOLD").move_to(rows[0][0].get_right() + LEFT * 0.45)
        src = _foot("explicit confidence target, t = 0.9 · Kalai et al., 2025")
        c.cue("The authors' fix", Write(title), *[Create(r[0]) for r in rows], *[FadeIn(r[1]) for r in rows], FadeIn(v1),
              FadeIn(src), rt=0.8)

        tx0, tx1 = P(1.1, -1.75), P(5.9, 1.75)
        ty = P(0.2, 1.6)
        track = Line([tx0, ty, 0], [tx1, ty, 0], color=SOFT, stroke_width=3)
        mk = tx0 + (tx1 - tx0) * 0.9
        tick = Line([mk, ty - 0.22, 0], [mk, ty + 0.22, 0], color=TEAL, stroke_width=5)
        ok = Line([mk, ty, 0], [tx1, ty, 0], color=TEAL, stroke_width=7)
        rule = _t("answer only if over 90% sure", size=24, color=TEAL, weight="BOLD").next_to(track, UP, buff=0.35)
        _fit(rule)
        ends = VGroup(_cite("0% sure").next_to(track, DOWN, buff=0.12).align_to(track, LEFT),
                      _cite("90%").next_to(tick, DOWN, buff=0.08))
        c.cue("ninety percent sure", Create(track), Create(tick), Create(ok), FadeIn(rule), FadeIn(ends), rt=0.8)

        v2 = _t("−9", size=28, color=CRIMSON, weight="BOLD").move_to(rows[1][0].get_right() + LEFT * 0.45)
        c.cue("costs nine points", FadeIn(v2, scale=1.4), rows[1][0].animate.set_stroke(CRIMSON, 2.2), rt=0.6)

        v3 = _t("0", size=28, color=SOFT, weight="BOLD").move_to(rows[2][0].get_right() + LEFT * 0.45)
        c.cue("costs nothing", FadeIn(v3, scale=1.4), rt=0.5)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — expected points of answering = 10p − 9: below 90%, "I don't know" wins.
# ─────────────────────────────────────────────────────────────────────────────
class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("When “I don't know” is the better answer")
        x0, x1 = P(-4.6, -1.55), P(4.4, 1.75)
        y0, y1 = P(-1.3, -0.65), P(1.9, 2.15)
        lo, hi = -9, 1

        def pt(p, v):
            return np.array([x0 + (x1 - x0) * p, y0 + (y1 - y0) * (v - lo) / (hi - lo), 0])

        axes = VGroup(Line(pt(0, lo), pt(1, lo), color=SOFT, stroke_width=1.8), Line(pt(0, lo), pt(0, hi), color=SOFT, stroke_width=1.8))
        for v in (hi, 0, lo):
            axes.add(_cite(f"{v:+d}" if v else "0").next_to(pt(0, v), LEFT, buff=0.1))
        for p in (0, 0.5, 1):
            axes.add(_cite(f"{int(p * 100)}%").next_to(pt(p, lo), DOWN, buff=0.1))
        xl = _cite("how sure the model is").next_to(pt(0.5, lo), DOWN, buff=0.42)
        ans = Line(pt(0, -9), pt(1, 1), color=CRIMSON, stroke_width=3.5)
        idk = DashedLine(pt(0, 0), pt(1, 0), color=SOFT, stroke_width=3, dash_length=0.12)
        al = _cite("answer").next_to(pt(1, 1), RIGHT, buff=0.1) if not PORTRAIT else _cite("answer").next_to(pt(0.95, 0.5), LEFT, buff=0.15)
        il = _cite("“I don't know”: 0").next_to(pt(0, 0), UP, buff=0.12, aligned_edge=LEFT).shift(RIGHT * 0.15)
        c.cue("Then confident guessing", Write(title), Create(axes), FadeIn(xl), Create(ans), Create(idk), FadeIn(al),
              FadeIn(il), rt=0.9)

        dot = Dot(pt(0.9, 0), radius=0.09, color=TEAL)
        win = Line(pt(0, 0), pt(0.9, 0), color=TEAL, stroke_width=6)
        zl = _t("below 90% sure, “I don't know” scores more", size=22, color=TEAL, weight="BOLD")
        _fit(zl).next_to(xl, DOWN, buff=0.18)
        c.cue("a sensible answer", FadeIn(dot, scale=1.5), Create(win), FadeIn(zl), rt=0.8)

        end1 = _t("rewarded for answering,", size=P(28, 22), color=INK, weight="BOLD")
        end2 = _t("not for knowing when to stop", size=P(28, 22), color=TEAL, weight="BOLD")
        ends = VGroup(end1, end2).arrange(RIGHT if not PORTRAIT else DOWN, buff=0.25)
        _fit(ends).to_edge(DOWN, buff=P(0.7, 0.75))
        c.cue("So when an", FadeIn(end1), rt=0.6)
        ul = Line(end2.get_corner(DL) + DOWN * 0.08, end2.get_corner(DR) + DOWN * 0.08, color=TEAL, stroke_width=3)
        c.cue("knowing when to", FadeIn(end2), Create(ul), rt=0.6)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["Why AI Guesses"], ["Why AI", "Guesses"]), "how scoring teaches models to bluff")
