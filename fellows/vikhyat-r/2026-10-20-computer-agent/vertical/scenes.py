"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-computer-agent ("How an Agent Uses a Computer").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-computer-agent/vertical")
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


def _code(text, size=22, color=SLATE):
    return Text(text, font="Consolas", font_size=size * K, color=color)


def _screen(w, h):
    """A mock app window: frame, title bar, toolbar, a text field, a list, a Save button. Returns (group, parts)."""
    frame = RoundedRectangle(corner_radius=0.1, width=w, height=h, color=INK, stroke_width=2.0)
    bar = Rectangle(width=w, height=h * 0.12, stroke_width=0, fill_color=SLATE, fill_opacity=1.0)
    bar.move_to(frame.get_top() + DOWN * h * 0.06)
    tools = VGroup(*[Rectangle(width=w * 0.07, height=h * 0.06, color=SOFT, stroke_width=1.4) for _ in range(5)])
    tools.arrange(RIGHT, buff=w * 0.02).next_to(bar, DOWN, buff=h * 0.05).align_to(frame, LEFT).shift(RIGHT * w * 0.04)
    field = Rectangle(width=w * 0.55, height=h * 0.11, color=INK, stroke_width=1.6)
    field.move_to(frame.get_center() + UP * h * 0.05 + LEFT * w * 0.12)
    flab = _cite("file name").next_to(field, UP, buff=0.06).align_to(field, LEFT)
    lines = _bars(3, w * 0.5, h=0.06, gap=h * 0.07, color=GHOST).next_to(field, DOWN, buff=h * 0.1).align_to(field, LEFT)
    btn = RoundedRectangle(corner_radius=0.06, width=w * 0.2, height=h * 0.12, color=TEAL, stroke_width=2.2)
    btn.move_to(frame.get_corner(DR) + UL * 0.0 + LEFT * w * 0.16 + UP * h * 0.13)
    blab = _t("Save", size=18, color=TEAL, weight="BOLD").move_to(btn)
    g = VGroup(frame, bar, tools, field, flab, lines, btn, blab)
    return g, dict(frame=frame, field=field, btn=btn, lines=lines)


def _loop(labels, w, h, gap, vertical):
    nodes = VGroup(*[_node(l, w, h, stroke=SLATE, size=20) for l in labels]).arrange(DOWN if vertical else RIGHT, buff=gap)
    arrs = VGroup(*[_arrow(nodes[i].get_bottom() if vertical else nodes[i].get_right(),
                           nodes[i + 1].get_top() if vertical else nodes[i + 1].get_left(), buff=0.06)
                    for i in range(len(labels) - 1)])
    if vertical:
        off = nodes.get_right()[0] + 0.35
        a, b = nodes[-1].get_right(), nodes[0].get_right()
        pts = [[a[0] + 0.06, a[1], 0], [off, a[1], 0], [off, b[1], 0], [b[0] + 0.06, b[1], 0]]
    else:
        off = nodes.get_bottom()[1] - 0.45
        a, b = nodes[-1].get_bottom(), nodes[0].get_bottom()
        pts = [[a[0], a[1] - 0.06, 0], [a[0], off, 0], [b[0], off, 0], [b[0], b[1] - 0.06, 0]]
    pts = [[float(v) for v in p] for p in pts]
    back = VMobject(stroke_color=SOFT, stroke_width=2.4).set_points_as_corners([np.array(p, dtype=float) for p in pts])
    head = Arrow(np.array(pts[-2], dtype=float), np.array(pts[-1], dtype=float), buff=0, stroke_width=2.4, color=SOFT,
                 max_tip_length_to_length_ratio=0.5)
    return nodes, arrs, VGroup(back, head)


def _steps(n, s, filled=0, color=CRIMSON):
    boxes = VGroup(*[Square(side_length=s, color=SOFT, stroke_width=1.5) for _ in range(n)]).arrange(RIGHT, buff=0.05)
    for b in boxes[:filled]:
        b.set_fill(color, opacity=1.0).set_stroke(color)
    return boxes


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — the loop: screenshot → decide → act → check, and round again.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Loop(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("The agent loop")
        nodes, arrs, back = _loop(["screenshot", "decide", "act", "check"], P(2.45, 2.6), P(1.0, 0.62), P(0.6, 0.42), PORTRAIT)
        nodes_g = VGroup(nodes, arrs, back)
        nodes_g.move_to(P(UP * 0.25, LEFT * 0.2 + DOWN * 0.1))
        nums = VGroup(*[_cite(str(i + 1)).next_to(n, UP if not PORTRAIT else LEFT, buff=0.1) for i, n in enumerate(nodes)])
        src = _foot("as defined in OSWorld · Xie et al., 2024")
        c.cue("It works in", Write(title), LaggedStart(*[FadeIn(n) for n in nodes], lag_ratio=0.12),
              LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.12), Create(back), FadeIn(nums), FadeIn(src), rt=0.9)

        for anchor, i, nxt in (("takes a screenshot", 0, "decides on one"), ("decides on one", 1, "does it"),
                               ("does it", 2, "looks again"), ("looks again", 3, None)):
            bx = nodes[i][0]
            yb = bx.get_bottom()[1] + 0.12
            ul = Line([bx.get_left()[0] + 0.3, yb, 0], [bx.get_right()[0] - 0.3, yb, 0], color=TEAL, stroke_width=3)
            anims = [bx.animate.set_stroke(TEAL, 3), nodes[i][1].animate.set_color(TEAL), Create(ul)]
            if i == 3:
                anims.append(back[0].animate.set_stroke(TEAL, 3))
            c.cue(anchor, *anims, rt=0.5, until=nxt)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — what it sees: the screenshot, sometimes a list of on-screen elements.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Sees(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("What it sees")
        scr, parts = _screen(P(6.6, 3.9), P(3.9, 2.6))
        scr.move_to(P([-2.4, -0.1, 0], [0, 1.1, 0]))
        sl = _cite("a screenshot, 1920 × 1080").next_to(scr, DOWN, buff=0.1)
        src = _foot("OSWorld observation settings · Xie et al., 2024")
        c.cue("The screenshot is", Write(title), Create(parts["frame"]), FadeIn(scr[1:]), FadeIn(sl), FadeIn(src), rt=0.8)

        items = ["button: Save", "text field: file name", "menu: File", "list: 3 rows"]
        lst = VGroup(*[_code(s, size=20, color=INK) for s in items]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        box = _card(lst.width + 0.5, lst.height + 0.45, stroke=SOFT, width=1.5).move_to(lst)
        lg = VGroup(box, lst).move_to(P([4.15, 0.0, 0], [0, -1.6, 0]))
        _fit(lg)
        ll = _cite("sometimes: a list of on-screen elements").next_to(lg, UP, buff=0.1)
        _fit(ll)
        c.cue("list of the", Create(box), LaggedStart(*[FadeIn(x) for x in lst], lag_ratio=0.15), FadeIn(ll), rt=0.8)

        mag = _magnifier(P(1.0, 0.7)).move_to(parts["field"].get_center())
        c.cue("find things by", FadeIn(mag, scale=0.6), mag.animate.move_to(parts["btn"].get_top() + UP * P(0.6, 0.45)),
              parts["btn"].animate.set_stroke(TEAL, 3.2), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — what it does: small pieces of code, one action per step.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Acts(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("What it does")
        scr, parts = _screen(P(5.6, 3.9), P(3.9, 2.6))
        scr.move_to(P([-3.1, -0.15, 0], [0, -0.9, 0]))
        panel = _card(P(5.4, 3.9), P(2.0, 1.75), stroke=SLATE, width=1.6).move_to(P([3.25, -0.15, 0], [0, 1.65, 0]))
        pl = _cite("its actions, as code").next_to(panel, UP, buff=0.08).align_to(panel, LEFT)
        src = _foot("actions are pyautogui code · OSWorld, 2024")
        c.cue("Its actions are", Write(title), Create(parts["frame"]), FadeIn(scr[1:]), Create(panel), FadeIn(pl), FadeIn(src), rt=0.8)

        lines = [_code(s, size=P(24, 19)) for s in ('click(812, 440)', 'write("report.pdf")', 'press("enter")')]
        for k, ln in enumerate(lines):
            ln.move_to(panel.get_top() + DOWN * (panel.height * (0.24 + 0.27 * k)))
            ln.align_to(panel.get_left() + RIGHT * 0.3, LEFT)
            _fit(ln, panel.width - 0.4)
        ring = Circle(radius=0.16, color=CRIMSON, stroke_width=3).move_to(parts["field"].get_left() + RIGHT * 0.45)
        c.cue("click at this", FadeIn(lines[0]), Create(ring), rt=0.5, until="type this text")

        typed = _code("report.pdf", size=P(18, 15), color=INK).move_to(parts["field"]).align_to(parts["field"].get_left() + RIGHT * 0.15, LEFT)
        c.cue("type this text", FadeIn(lines[1]), FadeIn(typed), FadeOut(ring), rt=0.4, until="press this key")
        c.cue("press this key", FadeIn(lines[2]), parts["btn"].animate.set_stroke(TEAL, 3.2), rt=0.5)

        steps = _steps(15, P(0.26, 0.2), filled=3, color=SLATE)
        steps.next_to(panel, DOWN, buff=0.45) if not PORTRAIT else steps.next_to(scr, DOWN, buff=0.2)
        stl = _cite("one action per step").next_to(steps, DOWN, buff=0.08)
        c.cue("One step at", FadeIn(steps), FadeIn(stl), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — the test: OSWorld, 369 real tasks in real apps.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Test(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("A test called OSWorld")
        src = _foot("Xie et al., 2024 · 369 tasks on Ubuntu, 43 more on Windows")
        name = _t("OSWorld", size=P(44, 36), color=SLATE, weight="BOLD").move_to(P(UP * 1.95, UP * 2.35))
        cols, s, g = P(41, 18), P(0.11, 0.09), P(0.155, 0.12)
        dots = VGroup(*[Square(side_length=s, stroke_width=0, fill_color=SLATE, fill_opacity=1.0).move_to(
            [(k % cols) * g, -(k // cols) * g, 0]) for k in range(369)])
        dots.move_to(P(UP * 0.55, UP * 0.75))
        dl = _t("369 real tasks", size=26, color=INK, weight="BOLD").next_to(dots, DOWN, buff=0.15)
        apps = [("web browser", "Chrome"), ("spreadsheet", "LibreOffice Calc"), ("email", "Thunderbird"), ("image editor", "GIMP")]
        tiles = VGroup()
        for a, b in apps:
            box = RoundedRectangle(corner_radius=0.14, width=P(2.65, 1.8), height=P(1.0, 0.7), color=TEAL, stroke_width=2.0)
            t1 = _t(a, size=20, color=TEAL, weight="BOLD")
            t2 = _cite(b)
            VGroup(t1, t2).arrange(DOWN, buff=0.06).move_to(box)
            _fit(t1, box.width - 0.2); _fit(t2, box.width - 0.2)
            tiles.add(VGroup(box, t1, t2))
        if PORTRAIT:
            tiles.arrange_in_grid(rows=2, cols=2, buff=0.12).next_to(dl, DOWN, buff=0.22)
        else:
            tiles.arrange(RIGHT, buff=0.3).move_to(DOWN * 1.75)
        slots = VGroup(*[DashedVMobject(t[0].copy(), num_dashes=30).set_stroke(GHOST, 1.6) for t in tiles])
        c.cue("To measure this", Write(title), FadeIn(name), Create(slots), FadeIn(src), rt=0.8)

        c.cue("real tasks in", LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.002), FadeIn(dl), rt=1.0)
        c.cue("web browser", LaggedStart(*[FadeIn(t, shift=UP * 0.15) for t in tiles], lag_ratio=0.15), FadeOut(slots), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — checked by the result: any route that gets there counts.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Checked(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Checked by the result")
        task = _node("the task", P(2.4, 2.2), P(1.0, 0.7), stroke=SLATE, size=22).move_to(P([-4.2, 0.5, 0], [0, 2.0, 0]))
        res = _node("end result", P(2.4, 2.2), P(1.0, 0.7), stroke=SLATE, size=22).move_to(P([4.2, 0.5, 0], [0, -0.7, 0]))
        src = _foot("execution-based checks, 134 evaluation functions · OSWorld")
        c.cue("Each task is", Write(title), FadeIn(task), FadeIn(res), FadeIn(src), rt=0.7)

        chk = _node("checker script", P(2.8, 2.6), P(0.8, 0.6), stroke=TEAL, size=20).next_to(res, DOWN, buff=P(0.7, 0.45))
        a = _arrow(chk.get_top(), res.get_bottom(), buff=0.06, color=TEAL)
        tk = _tick(0.34).next_to(res, RIGHT if not PORTRAIT else LEFT, buff=0.2)
        c.cue("inspects the end", FadeIn(chk), GrowArrow(a), Create(tk), rt=0.6)

        s_, e_ = (task.get_right(), res.get_left()) if not PORTRAIT else (task.get_bottom(), res.get_top())
        routes = VGroup(*[ArcBetweenPoints(s_ + (RIGHT if not PORTRAIT else DOWN) * 0.08, e_ - (RIGHT if not PORTRAIT else DOWN) * 0.08,
                                           angle=ang, color=col, stroke_width=3) for ang, col in ((-1.0, SOFT), (0.0, TEAL), (1.0, SOFT))])
        rl = _cite("any route counts").next_to(routes, DOWN if not PORTRAIT else RIGHT, buff=0.15)
        if PORTRAIT:
            rl.next_to(routes, RIGHT, buff=0.1)
        c.cue("any route to", LaggedStart(*[Create(r) for r in routes], lag_ratio=0.25), FadeIn(rl), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — the 2024 gap: people 72.36%, best agent 12.24%.
# ─────────────────────────────────────────────────────────────────────────────
GX0, GX1 = P(-2.6, -1.7), P(5.8, 1.55)


def _hbar_rows(names, ys, h):
    labs = VGroup()
    for n, y in zip(names, ys):
        t = _t(n, size=24, color=INK, weight="BOLD")
        t.move_to([GX0 - 0.3 - t.width / 2, y, 0]) if not PORTRAIT else t.move_to([GX0 + t.width / 2, y + h / 2 + 0.25, 0])
        labs.add(t)
    tracks = VGroup(*[Rectangle(width=GX1 - GX0, height=h, color=GHOST, stroke_width=1.6).move_to([(GX0 + GX1) / 2, y, 0]) for y in ys])
    return labs, tracks


class B06_Gap(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("People vs agents, 2024")
        ys, h = P([0.85, -0.65], [1.0, -0.6]), P(0.65, 0.5)
        labs, tracks = _hbar_rows(["people", "best agent"], ys, h)
        u = (GX1 - GX0) / 100
        ax = _axis(GX0, GX1, ys[1] - h / 2 - 0.4, [(GX0 + u * v, f"{v}%") for v in (0, 25, 50, 75, 100)])
        src = _foot("share of 369 tasks completed · OSWorld, Xie et al., 2024")
        c.cue("People completed about", Write(title), FadeIn(labs), Create(tracks), Create(ax), FadeIn(src), rt=0.8)

        b1 = _bar(GX0, ys[0], u * 72.36, h, TEAL)
        v1 = _t("72.4%", size=26, color=BG, weight="BOLD").move_to(b1.get_right() + LEFT * P(0.75, 0.55))
        c.cue("seventy-two percent", GrowFromEdge(b1, LEFT), FadeIn(v1), rt=0.8)

        b2 = _bar(GX0, ys[1], u * 12.24, h, CRIMSON)
        v2 = _t("12.2%", size=26, color=CRIMSON, weight="BOLD").next_to(b2, RIGHT, buff=0.15)
        c.cue("about twelve", GrowFromEdge(b2, LEFT), FadeIn(v2), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — aim, not plan: 75%+ of failures involved a mis-click; repeated clicks use up the steps.
# ─────────────────────────────────────────────────────────────────────────────
class B07_Aim(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("Aim, not the plan")
        btn = RoundedRectangle(corner_radius=0.1, width=P(2.4, 1.8), height=P(0.9, 0.7), color=TEAL, stroke_width=3)
        btn.move_to(P([-3.6, 0.4, 0], [-0.75, 1.4, 0]))
        bl = _t("Save", size=26, color=TEAL, weight="BOLD").move_to(btn)
        plan = _cite("plan: click Save").next_to(btn, UP, buff=P(0.5, 0.4))
        steps = _steps(15, P(0.3, 0.2)).move_to(P(DOWN * 2.0, DOWN * 1.85))
        stl = _cite("15 steps per task").next_to(steps, UP, buff=0.1)
        src = _foot("550 failed GPT-4V tasks · OSWorld, Xie et al., 2024")
        c.cue("Most failures weren't", Write(title), Create(btn), FadeIn(bl), FadeIn(plan), Create(steps), FadeIn(stl),
              FadeIn(src), rt=0.8)

        x0, x1 = P(0.4, -1.85), P(5.8, 1.85)
        y = P(0.4, -0.15)
        tr = Rectangle(width=x1 - x0, height=0.42, color=GHOST, stroke_width=1.6).move_to([(x0 + x1) / 2, y, 0])
        fl = _bar(x0, y, (x1 - x0) * 0.75, 0.42, CRIMSON)
        sl = _t("over 75% involved a mis-click", size=22, color=CRIMSON, weight="BOLD").next_to(tr, UP, buff=0.12)
        _fit(sl, x1 - x0)
        c.cue("three quarters of", Create(tr), GrowFromEdge(fl, LEFT), FadeIn(sl), rt=0.8)

        offs = [(1.55, 0.75), (-1.6, -0.7), (1.45, -0.85)] if not PORTRAIT else [(1.1, 0.55), (-1.05, -0.5), (1.0, -0.6)]
        miss = VGroup(*[Dot(btn.get_center() + np.array([dx, dy, 0]), radius=0.08, color=CRIMSON) for dx, dy in offs])
        c.cue("wrong place", LaggedStart(*[FadeIn(m, scale=1.8) for m in miss], lag_ratio=0.25), rt=0.6)

        more = [(1.75, 0.2), (-1.7, 0.45), (0.6, -0.85), (-0.7, -0.95)] if not PORTRAIT else [(1.15, 0.0), (-1.1, 0.3), (0.45, -0.6)]
        miss2 = VGroup(*[Dot(btn.get_center() + np.array([dx, dy, 0]), radius=0.08, color=CRIMSON) for dx, dy in more])
        fills = [b.animate.set_fill(CRIMSON, opacity=1.0).set_stroke(CRIMSON) for b in steps[:12]]
        c.cue("again and again", LaggedStart(*[FadeIn(m, scale=1.8) for m in miss2], lag_ratio=0.2), *fills, rt=1.0)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — know-how: hunting through an image editor's menus until out of steps.
# ─────────────────────────────────────────────────────────────────────────────
class B08_KnowHow(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Know-how")
        w, h = P(9.0, 3.6), P(3.6, 3.2)
        win = RoundedRectangle(corner_radius=0.1, width=w, height=h, color=INK, stroke_width=2.0).move_to(P(UP * 0.1, UP * 0.6))
        names = ["File", "Edit", "View", "Image", "Colors", "Filters"] if not PORTRAIT else ["File", "Edit", "View", "Image"]
        menu = VGroup(*[_t(n, size=20, color=INK) for n in names]).arrange(RIGHT, buff=P(0.55, 0.3))
        menu.move_to(win.get_top() + DOWN * 0.35).align_to(win.get_left() + RIGHT * 0.3, LEFT)
        ry = win.get_top()[1] - 0.65
        rule = Line([win.get_left()[0], ry, 0], [win.get_right()[0], ry, 0], color=SOFT, stroke_width=1.4)
        wl = _cite("an image editor (GIMP)").next_to(win, UP, buff=0.08).align_to(win, LEFT)
        steps = _steps(15, P(0.3, 0.2)).next_to(win, DOWN, buff=P(0.35, 0.3))
        src = _foot("GIMP example · OSWorld, Xie et al., 2024")
        c.cue("They also lacked", Write(title), Create(win), FadeIn(menu), Create(rule), FadeIn(wl), Create(steps), FadeIn(src), rt=0.8)

        drops = VGroup()
        for k in P((1, 3, 5), (1, 3)):
            m = menu[k]
            box = _card(P(1.5, 0.7), P(1.35, 1.1), stroke=SOFT, width=1.4).next_to(m, DOWN, buff=0.4).align_to(m, LEFT)
            items = _bars(4, box.width * 0.7, h=0.06, gap=0.17, color=GHOST).move_to(box)
            drops.add(VGroup(box, items))
        fills = [b.animate.set_fill(CRIMSON, opacity=1.0).set_stroke(CRIMSON) for b in steps[:9]]
        c.cue("hunted through menus", Succession(*[FadeIn(d, run_time=0.25) for d in drops]), *fills, rt=1.0)

        rest = [b.animate.set_fill(CRIMSON, opacity=1.0).set_stroke(CRIMSON) for b in steps[9:]]
        out = _t("15 of 15 steps · brightness not found", size=22, color=CRIMSON, weight="BOLD").next_to(steps, DOWN, buff=0.15)
        _fit(out)
        c.cue("ran out of", *rest, FadeIn(out), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — progress: 12.2% (2024, 15 steps) → 61.4% (Sept 2025, vendor-reported, 100 steps); people 72.4%.
# ─────────────────────────────────────────────────────────────────────────────
class B09_Progress(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("How fast it changed")
        ys, h = P([0.85, -0.55], [1.0, -0.5]), P(0.62, 0.48)
        labs, tracks = _hbar_rows(["2024", "Sept 2025"], ys, h)
        u = (GX1 - GX0) / 100
        b1 = _bar(GX0, ys[0], u * 12.24, h, CRIMSON)
        v1 = _t("12.2%", size=24, color=CRIMSON, weight="BOLD").next_to(b1, RIGHT, buff=0.12)
        hx = GX0 + u * 72.36
        hl = DashedLine([hx, ys[0] + h, 0], [hx, ys[1] - h, 0], color=SLATE, stroke_width=3, dash_length=0.1)
        ht = _cite("people 72.4%").next_to(hl, UP, buff=0.08)
        src = _foot("2025: Anthropic, vendor-reported (OSWorld-Verified) · 2024: Xie et al.")
        c.cue("That changed fast", Write(title), FadeIn(labs), Create(tracks), GrowFromEdge(b1, LEFT), FadeIn(v1), Create(hl),
              FadeIn(ht), FadeIn(src), rt=0.9)

        b2 = _bar(GX0, ys[1], u * 61.4, h, TEAL)
        v2 = _t("61.4%", size=24, color=BG, weight="BOLD").move_to(b2.get_right() + LEFT * P(0.65, 0.45))
        c.cue("sixty-one percent", GrowFromEdge(b2, LEFT), FadeIn(v2), rt=0.8)

        n1 = _cite("15 steps allowed").next_to(tracks[0], DOWN, buff=0.06).align_to(tracks[0], LEFT)
        n2 = _cite("100 steps allowed").next_to(tracks[1], DOWN, buff=0.06).align_to(tracks[1], LEFT)
        c.cue("many more steps", FadeIn(n1), FadeIn(n2), rt=0.6)

        gap = Brace(Line([GX0 + u * 61.4, ys[1], 0], [hx, ys[1], 0]), DOWN, buff=0.4, color=SLATE)
        gl = _cite("11 points to go").next_to(gap, DOWN, buff=0.06)
        c.cue("close to the", FadeIn(gap), FadeIn(gl), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — takeaway: a loop of looking and clicking, as good as its aim and know-how.
# ─────────────────────────────────────────────────────────────────────────────
class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("Look, click, look again")
        nodes, arrs, back = _loop(["screenshot", "decide", "act", "check"], P(2.3, 2.3), P(0.85, 0.38), P(0.55, 0.26), PORTRAIT)
        g = VGroup(nodes, arrs, back).move_to(P(UP * 1.2, UP * 1.7 + LEFT * 0.2))
        _fit(g)
        src = _foot("OSWorld's two causes of failure: GUI grounding and operational knowledge")
        c.cue("So an agent", Write(title), FadeIn(nodes), FadeIn(arrs), Create(back), FadeIn(src), rt=0.8)

        cw, ch = P(4.6, 3.4), P(2.0, 1.15)
        aim = _card(cw, ch, stroke=TEAL, width=2.0)
        tgt = VGroup(*[Circle(radius=r, color=TEAL, stroke_width=2.4) for r in (0.42, 0.27, 0.1)])
        at = _t("aim", size=26, color=TEAL, weight="BOLD")
        ad = _cite("where it clicks")
        VGroup(tgt, VGroup(at, ad).arrange(DOWN, buff=0.06, aligned_edge=LEFT)).arrange(RIGHT, buff=0.35).move_to(aim)
        know = _card(cw, ch, stroke=SLATE, width=2.0)
        mn = VGroup(*[Rectangle(width=0.85, height=0.13, stroke_width=0, fill_color=SLATE, fill_opacity=1.0 - 0.25 * i) for i in range(3)])
        mn.arrange(DOWN, buff=0.1)
        kt = _t("know-how", size=26, color=SLATE, weight="BOLD")
        kd = _cite("which menu, which step")
        VGroup(mn, VGroup(kt, kd).arrange(DOWN, buff=0.06, aligned_edge=LEFT)).arrange(RIGHT, buff=0.35).move_to(know)
        VGroup(aim, know).arrange(P(RIGHT, DOWN), buff=P(0.6, 0.2)).move_to(P(DOWN * 1.05, DOWN * 1.15))
        VGroup(tgt, at, ad).move_to(aim)
        VGroup(mn, kt, kd).move_to(know)
        c.cue("its aim", Create(aim), FadeIn(tgt), FadeIn(at), FadeIn(ad), rt=0.6)
        c.cue("know-how", Create(know), FadeIn(mn), FadeIn(kt), FadeIn(kd), rt=0.6)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["How an Agent", "Uses a Computer"], ["How an Agent", "Uses a Computer"]),
               "look, click, look again")
