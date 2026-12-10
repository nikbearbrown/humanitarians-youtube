"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-small-beats-big ("Small Beats Big").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-small-beats-big/vertical")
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


def _step(n):
    return _t(f"step {n} of 3", size=22, color=TEAL, weight="BOLD")


def _anscard(w, h, n=3, stroke=INK, label=None):
    card = _card(w, h, stroke=stroke, width=1.6)
    lines = _bars(n, w * 0.7, h=0.06, gap=h * 0.16, color=GHOST).move_to(card)
    g = VGroup(card, lines)
    if label:
        g.add(_t(label, size=18, color=stroke, weight="BOLD").next_to(card, UP, buff=0.06).align_to(card, LEFT))
    return g


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — the starting point: a next-word predictor, fluent, not built to follow instructions.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Start(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("Where it starts")
        block = _bars(P(5, 3), P(2.6, 1.6), h=0.09, gap=P(0.14, 0.1), color=GHOST)
        bl = _cite("internet text").next_to(block, DOWN, buff=0.1)
        model = _node("model", P(2.0, 1.6), P(0.9, 0.5), stroke=SLATE, size=22)
        nxt = _node("next word", P(2.0, 1.6), P(0.7, 0.42), stroke=SLATE, size=18)
        row = VGroup(VGroup(block, bl), model, nxt).arrange(P(RIGHT, DOWN), buff=P(1.0, 0.3)).move_to(P(UP * 1.2, UP * 1.55))
        a1 = _arrow(row[0].get_right() if not PORTRAIT else row[0].get_bottom(), model.get_left() if not PORTRAIT else model.get_top(), buff=0.12)
        a2 = _arrow(model.get_right() if not PORTRAIT else model.get_bottom(), nxt.get_left() if not PORTRAIT else nxt.get_top(), buff=0.12)
        src = _foot("Ouyang et al., 2022 · the starting model is GPT-3")
        c.cue("Start with a", Write(title), FadeIn(row), GrowArrow(a1), GrowArrow(a2), FadeIn(src), rt=0.9)

        flu = _t("fluent: it reads well", size=24, color=TEAL, weight="BOLD")
        _fit(flu).move_to(P([0, -0.25, 0], [0, -0.15, 0]))
        tk = _tick(0.3).next_to(flu, LEFT, buff=0.2)
        c.cue("It's fluent", FadeIn(flu), Create(tk), rt=0.6)

        cw, ch = P(4.4, 1.75), P(1.0, 0.9)
        pr = _anscard(cw, ch, n=1, stroke=SLATE, label="instruction")
        an = _anscard(cw, ch, n=2, stroke=CRIMSON, label="answer")
        pair = VGroup(pr, an).arrange(RIGHT, buff=P(0.9, 0.2)).move_to(P(DOWN * 1.65, DOWN * 2.0))
        xm = _xmark(0.28).next_to(an, RIGHT if not PORTRAIT else UP, buff=0.12)
        if PORTRAIT:
            xm.move_to(an.get_corner(UR) + DL * 0.2)
        ofl = _cite("off target (illustration)").next_to(pair, DOWN, buff=0.1)
        c.cue("follow instructions", FadeIn(pr), FadeIn(an), Create(xm), FadeIn(ofl), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — step 1: people write good answers; the model imitates them.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Demos(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("Show it good answers")
        st = _step(1).next_to(title, DOWN, buff=0.15)
        src = _foot("labeler demonstrations · Ouyang et al., 2022")
        rows = VGroup()
        for _ in range(3):
            p = _anscard(P(2.4, 1.35), P(0.75, 0.62), n=1, stroke=SLATE)
            per = _person(P(0.36, 0.28))
            a = _anscard(P(2.8, 1.55), P(0.75, 0.62), n=2, stroke=TEAL)
            rows.add(VGroup(p, per, a).arrange(RIGHT, buff=P(0.3, 0.15)))
        rows.arrange(DOWN, buff=P(0.22, 0.18)).move_to(P([-1.6, -0.35, 0], [0, 0.45, 0]))
        hl = VGroup(_cite("prompt"), _cite("a good answer, written by a person"))
        hl[0].next_to(rows[0][0], UP, buff=0.08)
        _fit(hl[1], P(4.0, 1.9))
        hl[1].next_to(rows[0][2], UP, buff=0.08).align_to(rows[0][2], RIGHT)

        model = _node("model", P(2.2, 2.0), P(0.9, 0.6), stroke=SLATE, size=22)
        if PORTRAIT:
            model.next_to(rows, DOWN, buff=0.55)
            arr = _arrow(rows.get_bottom(), model.get_top(), buff=0.08)
        else:
            model.move_to([4.6, -0.35, 0])
            arr = _arrow(rows.get_right(), model.get_left(), buff=0.15)
        ml = _cite("learns to imitate").next_to(model, DOWN, buff=0.1)
        c.cue("Step one", Write(title), FadeIn(st), FadeIn(src), FadeIn(model), rt=0.7)
        c.cue("people write good", LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.2), FadeIn(hl), rt=0.9)
        c.cue("trained to imitate", GrowArrow(arr), FadeIn(ml), model[0].animate.set_stroke(TEAL, 2.6), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — step 2: several answers per prompt, ranked by people (about 40 contractors).
# ─────────────────────────────────────────────────────────────────────────────
class B03_Rank(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("Rank its answers")
        st = _step(2).next_to(title, DOWN, buff=0.15)
        prompt = _anscard(P(3.2, 2.2), P(0.7, 0.55), n=1, stroke=SLATE, label="prompt").next_to(st, DOWN, buff=0.35)
        src = _foot("4 to 9 answers per prompt · about 40 contractors · Ouyang et al., 2022")
        c.cue("Step two", Write(title), FadeIn(st), FadeIn(prompt), FadeIn(src), rt=0.7)

        cards = VGroup(*[_anscard(P(2.3, 1.7), P(1.15, 0.85), n=3, stroke=INK, label=L) for L in "ABCD"])
        cards.arrange_in_grid(rows=P(1, 2), cols=P(4, 2), buff=P(0.35, 0.18)).next_to(prompt, DOWN, buff=P(0.45, 0.3))
        c.cue("several answers to", LaggedStart(*[FadeIn(k, shift=DOWN * 0.15) for k in cards], lag_ratio=0.15), rt=0.8)

        order = [2, 0, 3, 1]
        ranks = VGroup()
        for r, i in enumerate(order):
            badge = Circle(radius=0.2, color=TEAL if r == 0 else SOFT, stroke_width=2.4)
            num = _t(str(r + 1), size=18, color=TEAL if r == 0 else SOFT, weight="BOLD").move_to(badge)
            ranks.add(VGroup(badge, num).move_to(cards[i][0].get_corner(UR) + DL * 0.24))
        c.cue("best to worst", LaggedStart(*[GrowFromCenter(b) for b in ranks], lag_ratio=0.2),
              cards[order[0]][0].animate.set_stroke(TEAL, 2.6), rt=0.8)

        crowd = VGroup(*[_person(P(0.3, 0.24)) for _ in range(8)]).arrange(RIGHT, buff=0.1)
        cl = _t("about 40 people", size=22, color=INK, weight="BOLD")
        grp = VGroup(crowd, cl).arrange(RIGHT, buff=0.3)
        _fit(grp).next_to(cards, DOWN, buff=P(0.4, 0.3))
        c.cue("forty contractors", LaggedStart(*[FadeIn(p) for p in crowd], lag_ratio=0.08), FadeIn(cl), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — the reward model learns to predict people's preference.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Reward(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("A model of people's taste")
        ranked = VGroup()
        for r in range(4):
            badge = Circle(radius=0.18, color=TEAL if r == 0 else SOFT, stroke_width=2.2)
            num = _t(str(r + 1), size=16, color=TEAL if r == 0 else SOFT, weight="BOLD").move_to(badge)
            card = _anscard(P(1.9, 1.6), P(0.55, 0.45), n=2)
            ranked.add(VGroup(VGroup(badge, num), card).arrange(RIGHT, buff=0.12))
        ranked.arrange(DOWN, buff=0.12).move_to(P([-4.3, -0.2, 0], [0, 1.55, 0]))
        rl = _cite("people's rankings").next_to(ranked, UP, buff=0.1)
        src = _foot("33k ranked prompts trained the reward model · Ouyang et al., 2022")
        c.cue("Those rankings train", Write(title), FadeIn(ranked), FadeIn(rl), FadeIn(src), rt=0.8)

        rm = _node("reward model", P(2.8, 2.6), P(1.0, 0.62), stroke=TEAL, size=22)
        rm.move_to(P([0.2, -0.2, 0], [0, -0.2, 0]))
        a1 = _arrow(ranked.get_right() if not PORTRAIT else ranked.get_bottom(), rm.get_left() if not PORTRAIT else rm.get_top(), buff=0.12)
        c.cue("a reward model", FadeIn(rm, scale=0.9), GrowArrow(a1), rt=0.7)

        ans = _anscard(P(2.2, 1.7), P(0.9, 0.62), n=2, stroke=INK)
        ans.move_to(P([4.4, 0.6, 0], [-0.9, -1.65, 0]))
        meter = Rectangle(width=P(2.2, 1.7), height=0.22, color=SOFT, stroke_width=1.4).next_to(ans, DOWN, buff=0.18)
        fill = Rectangle(width=meter.width * 0.8, height=0.22, stroke_width=0, fill_color=TEAL, fill_opacity=1.0).align_to(meter, LEFT).move_to(meter, coor_mask=[0, 1, 0])
        ml = _cite("predicted preference").next_to(meter, DOWN, buff=0.08)
        a2 = _arrow(rm.get_right() if not PORTRAIT else rm.get_bottom(), ans.get_left() if not PORTRAIT else ans.get_top(), buff=0.12)
        if PORTRAIT:
            ans.move_to([0, -1.55, 0]); meter.next_to(ans, DOWN, buff=0.12); fill.align_to(meter, LEFT).move_to(meter, coor_mask=[0, 1, 0])
            ml.next_to(meter, DOWN, buff=0.06); a2 = _arrow(rm.get_bottom(), ans.get_top(), buff=0.1)
        c.cue("people would prefer", FadeIn(ans), GrowArrow(a2), Create(meter), GrowFromEdge(fill, LEFT), FadeIn(ml), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — step 3: practise against the reward model (RLHF); the reward climbs.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Practice(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Practise against it")
        st = _step(3).next_to(title, DOWN, buff=0.15)
        src = _foot("reinforcement learning (PPO) against the reward model · Ouyang et al., 2022")
        c.cue("Step three", Write(title), FadeIn(st), FadeIn(src), rt=0.7)

        ctr = P(np.array([-2.8, -0.35, 0]), np.array([0, 0.55, 0]))
        r = P(1.7, 1.0)
        m = _node("model", P(1.8, 1.5), P(0.7, 0.55), stroke=SLATE, size=20)
        rw = _node("reward model", P(2.3, 1.9), P(0.7, 0.55), stroke=TEAL, size=18)
        if PORTRAIT:
            m.move_to(ctr + UP * r); rw.move_to(ctr + DOWN * r)
            arcs = _loop_arcs(ctr, r, m.width / 2, rw.width / 2)
        else:
            m.move_to(ctr + LEFT * r); rw.move_to(ctr + RIGHT * r)
            arcs = _loop_arcs(ctr, r, m.height / 2, rw.height / 2)
        lab = VGroup(_cite("answer"), _cite("reward"))
        lab[0].next_to(ctr + UP * r if not PORTRAIT else ctr + RIGHT * r, UP if not PORTRAIT else RIGHT, buff=0.1)
        lab[1].next_to(ctr + DOWN * r if not PORTRAIT else ctr + LEFT * r, DOWN if not PORTRAIT else LEFT, buff=0.1)
        c.cue("practices against the", FadeIn(m), FadeIn(rw), Create(arcs), FadeIn(lab), rt=0.9)

        x0, x1 = P(1.2, -1.7), P(5.6, 1.7)
        y0, y1 = P(-1.7, -2.6), P(0.9, -1.45)
        ax = VGroup(Line([x0, y0, 0], [x1, y0, 0], color=SOFT, stroke_width=1.8), Line([x0, y0, 0], [x0, y1, 0], color=SOFT, stroke_width=1.8))
        al = _cite("reward over training").next_to(ax, UP, buff=0.1)
        pts = [[x0 + (x1 - x0) * k / 8, y0 + (y1 - y0) * (1 - 0.85 ** (k + 1)) * 1.05, 0] for k in range(9)]
        curve = VMobject(stroke_color=TEAL, stroke_width=3.5).set_points_as_corners([np.array(p, dtype=float) for p in pts])
        c.cue("earning more reward", Create(ax), FadeIn(al), Create(curve), rt=0.9)

        name = _t("reinforcement learning from human feedback · RLHF", size=24, color=TEAL, weight="BOLD")
        _fit(name).move_to(DOWN * 2.75)
        if PORTRAIT:
            name.next_to(st, DOWN, buff=0.15)
        c.cue("reinforcement learning from", FadeIn(name, shift=UP * 0.15), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — the result: 1.3B preferred over 175B (area to scale).
# ─────────────────────────────────────────────────────────────────────────────
class B06_Result(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("Small beats big")
        big_s = P(3.6, 2.6)
        small_s = big_s * (1.3 / 175) ** 0.5
        src = _foot("square areas to scale · Ouyang et al., 2022")
        frame_l = _cite("model size, by parameters").move_to(P(UP * 2.05, UP * 2.5))
        sm = Square(side_length=small_s, stroke_width=0, fill_color=TEAL, fill_opacity=1.0)
        bg = Square(side_length=big_s, color=SLATE, stroke_width=2.4)
        VGroup(sm, bg).arrange(P(RIGHT, DOWN), buff=P(2.2, 1.0), aligned_edge=DOWN if not PORTRAIT else ORIGIN).move_to(P(DOWN * 0.15, DOWN * 0.1))
        ghost = DashedVMobject(bg.copy(), num_dashes=48).set_stroke(GHOST, 1.8)
        c.cue("Then people compared", Write(title), FadeIn(frame_l), FadeIn(src), Create(ghost), rt=0.7)
        sl = _t("1.3B · trained with feedback", size=22, color=TEAL, weight="BOLD").next_to(sm, DOWN, buff=0.15)
        _fit(sl, P(4.4, 3.8))
        c.cue("one point three", GrowFromCenter(sm), FadeIn(sl), rt=0.7)

        bl = _t("175B · GPT-3", size=22, color=SLATE, weight="BOLD").next_to(bg, DOWN, buff=0.15)
        win = _t("preferred: the small one", size=26, color=TEAL, weight="BOLD")
        tk = _tick(0.34)
        wg = VGroup(tk, win).arrange(RIGHT, buff=0.15)
        _fit(wg).next_to(sl, DOWN, buff=0.25) if not PORTRAIT else _fit(wg).next_to(sm, UP, buff=0.2)
        if not PORTRAIT:
            wg.next_to(bl, DOWN, buff=0.25).set_x(0)
        c.cue("a hundred and", Create(bg), FadeOut(ghost), FadeIn(bl), FadeIn(wg), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — full size: preferred 85%; made-up content 21% vs 41% (closed-domain).
# ─────────────────────────────────────────────────────────────────────────────
BX0, BX1 = P(-2.4, -1.7), P(5.6, 1.55)


def _row(y, h, name):
    t = _fit(_t(name, size=22, color=INK, weight="BOLD"), BX1 - BX0)
    t.next_to([BX0, y + h / 2, 0], UP, buff=0.1, aligned_edge=LEFT)
    tr = Rectangle(width=BX1 - BX0, height=h, color=GHOST, stroke_width=1.6).move_to([(BX0 + BX1) / 2, y, 0])
    return t, tr


class B07_More(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("At full size")
        h = P(0.55, 0.45)
        y1 = P(1.15, 1.6)
        n1, t1 = _row(y1, h, "preferred over GPT-3 (both 175B)")
        src = _foot("closed-domain tasks for the second pair · Ouyang et al., 2022")
        c.cue("At full size", Write(title), FadeIn(n1), Create(t1), FadeIn(src), rt=0.7)

        u = (BX1 - BX0) / 100
        b1 = _bar(BX0, y1, u * 85, h, TEAL)
        v1 = _t("85%", size=24, color=BG, weight="BOLD").move_to(b1.get_right() + LEFT * 0.5)
        c.cue("eighty-five percent", GrowFromEdge(b1, LEFT), FadeIn(v1), rt=0.7)

        ya, yb = P(-0.65, -0.35), P(-1.75, -1.55)
        na, ta = _row(ya, h, "made things up: trained model")
        nb, tb = _row(yb, h, "made things up: GPT-3")
        c.cue("made things up", FadeIn(na), FadeIn(nb), Create(ta), Create(tb), rt=0.7)

        ba = _bar(BX0, ya, u * 21, h, TEAL)
        bb = _bar(BX0, yb, u * 41, h, CRIMSON)
        va = _t("21%", size=24, color=TEAL, weight="BOLD").next_to(ba, RIGHT, buff=0.12)
        vb = _t("41%", size=24, color=CRIMSON, weight="BOLD").next_to(bb, RIGHT, buff=0.12)
        c.cue("twenty-one percent", GrowFromEdge(ba, LEFT), GrowFromEdge(bb, LEFT), FadeIn(va), FadeIn(vb), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — the cost: 60 vs 3,640 petaflop/s-days (1.6%), areas to scale.
# ─────────────────────────────────────────────────────────────────────────────
class B08_Cost(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Cheap by comparison")
        W, H = P(10.0, 3.6), P(2.6, 3.6)
        big = Rectangle(width=W, height=H, color=SLATE, stroke_width=2.4).move_to(P(UP * 0.1, UP * 0.2))
        bl = _t("training GPT-3 in the first place", size=22, color=SLATE, weight="BOLD").next_to(big, UP, buff=0.12)
        _fit(bl)
        src = _foot("compute in petaflop/s-days, areas to scale · Ouyang et al., 2022")
        c.cue("And it was", Write(title), Create(big), FadeIn(bl), FadeIn(src), rt=0.8)

        frac = 60 / 3640
        sl = Rectangle(width=W * frac, height=H, stroke_width=0, fill_color=TEAL, fill_opacity=1.0)
        sl.align_to(big, LEFT).align_to(big, DOWN)
        tag = _t("feedback training: 1.6%", size=24, color=TEAL, weight="BOLD").next_to(big, DOWN, buff=0.15).align_to(big, LEFT)
        _fit(tag)
        c.cue("less than two", GrowFromEdge(sl, LEFT), FadeIn(tag), rt=0.7)

        nums = _t("60 vs 3,640", size=30, color=INK, weight="BOLD").move_to(big)
        c.cue("in the first", FadeIn(nums, scale=1.2), rt=0.5)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — limits: makes up facts, fooled by false premises, hedges on simple questions.
# ─────────────────────────────────────────────────────────────────────────────
class B09_Limits(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("Not perfect")
        model = _node("trained model", P(3.0, 2.8), P(0.9, 0.6), stroke=SLATE, size=22).move_to(P(UP * 1.4, UP * 2.0))
        src = _foot("limitations, as the authors list them · Ouyang et al., 2022")
        c.cue("It isn't perfect", Write(title), FadeIn(model), FadeIn(src), rt=0.7)

        items = [("makes up facts", "makes up facts"), ("fooled by a false premise", "false premise"), ("hedges on simple questions", "hedges on simple")]
        cards = VGroup()
        for text, _ in items:
            box = _card(P(3.95, 3.8), P(1.1, 0.75), stroke=CRIMSON, width=1.8)
            x = _xmark(0.24).move_to(box.get_left() + RIGHT * 0.35)
            t = _fit(_t(text, size=20, color=INK, weight="BOLD"), box.width - 0.9).next_to(x, RIGHT, buff=0.22)
            cards.add(VGroup(box, x, t))
        cards.arrange(P(RIGHT, DOWN), buff=P(0.2, 0.2)).next_to(model, DOWN, buff=P(0.8, 0.45))
        links = VGroup(*[_arrow(model.get_bottom(), k.get_top(), buff=0.08, color=SOFT, width=1.6) for k in cards]) if not PORTRAIT else VGroup()
        for (_, anchor), k, ln in zip(items, cards, list(links) + [None] * 3):
            anims = [Create(k[0]), Create(k[1]), FadeIn(k[2])]
            if ln is not None:
                anims.append(GrowArrow(ln))
            c.cue(anchor, *anims, rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — takeaway: size vs people's judgement (write, rank, practise).
# ─────────────────────────────────────────────────────────────────────────────
class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("Size isn't everything")
        cw, ch = P(5.4, 3.7), P(3.2, 2.0)
        left = _card(cw, ch, stroke=SLATE, width=2.0)
        right = _card(cw, ch, stroke=TEAL, width=2.0)
        VGroup(left, right).arrange(P(RIGHT, DOWN), buff=P(0.5, 0.35)).move_to(P(DOWN * 0.2, DOWN * 0.3))
        lt = _t("size", size=26, color=SLATE, weight="BOLD").next_to(left.get_top(), DOWN, buff=0.22)
        rt_ = _t("people's judgement", size=26, color=TEAL, weight="BOLD").next_to(right.get_top(), DOWN, buff=0.22)
        sq = Square(side_length=P(1.6, 1.0), color=SLATE, stroke_width=2.2).next_to(lt, DOWN, buff=0.25)
        src = _foot("Ouyang et al., 2022")
        c.cue("So size isn't", Write(title), Create(left), Create(right), FadeIn(lt), FadeIn(rt_), Create(sq), FadeIn(src), rt=0.8)

        chips = VGroup(*[_node(w, P(1.4, 1.05), P(0.55, 0.45), stroke=TEAL, size=18) for w in ("write", "rank", "practise")])
        chips.arrange(RIGHT, buff=0.15).next_to(rt_, DOWN, buff=0.35)
        _fit(chips, cw - 0.4)
        c.cue("people showing it", FadeIn(chips[0], shift=UP * 0.1), rt=0.4)
        c.cue("ranking it", FadeIn(chips[1], shift=UP * 0.1), FadeIn(chips[2], shift=UP * 0.1), rt=0.5)

        ul = Line(chips.get_corner(DL) + DOWN * 0.15, chips.get_corner(DR) + DOWN * 0.15, color=TEAL, stroke_width=3)
        ab = _cite("answer by answer").next_to(ul, DOWN, buff=0.08)
        c.cue("answer by answer", Create(ul), FadeIn(ab), rt=0.6)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["Small Beats Big"], ["Small Beats", "Big"]), "how people taught AI to be helpful")
