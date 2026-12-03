"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-shortcut-learner ("The Shortcut Learner").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-shortcut-learner/vertical")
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

def _foot(text):
    # Explicit wrapping keeps the source legible without shrinking to a long single line.
    if PORTRAIT:
        text=text.replace(' · ', '\n', 2)
    return _fit(_cite(text, size=15), 2*XS-0.12).to_edge(DOWN,buff=0.64)

def _star():
    return Star(n=5,outer_radius=0.45,inner_radius=0.21,color=SLATE,stroke_width=2.4)

def _moon():
    # Two explicitly sampled leftward arcs make an unmistakable crescent.
    # The previous ArcBetweenPoints bowed outward and read as an oval by eye.
    outer=[np.array([-0.4*np.sin(t),0.4*np.cos(t),0]) for t in np.linspace(0,PI,25)]
    inner=[np.array([-0.16*np.sin(t),-0.4*np.cos(t),0]) for t in np.linspace(0,PI,25)]
    return VMobject(color=TEAL,stroke_width=3).set_points_as_corners(outer+inner)

def _icon(kind,color):
    g=VGroup()
    if kind in ('stars','shape'):
        g=VGroup(_star(),_moon()).arrange(RIGHT,buff=0.3)
    elif kind in ('corners','position','swap'):
        g=VGroup(Rectangle(width=1.5,height=1.0,color=SLATE,stroke_width=2),
                 _star().scale(0.42).move_to([-0.42,0.26,0]),
                 _moon().scale(0.45).move_to([0.42,-0.26,0]))
        if kind=='position':
            g.add(Circle(radius=0.31,color=CRIMSON,stroke_width=3).move_to([-0.42,0.26,0]))
        if kind=='swap':
            g[1].move_to([0.42,0.26,0]); g[2].move_to([-0.42,-0.26,0])
            g.add(Arrow([-0.35,0,0],[0.45,0,0],buff=0,stroke_width=2,color=CRIMSON))
    elif kind in ('pages','copies','rule'):
        if kind=='rule':
            g=VGroup(_node('if',0.55,0.5,size=18),_node('then',0.8,0.5,size=18)).arrange(RIGHT,buff=0.25)
            g.add(_arrow(g[0].get_right(),g[1].get_left(),buff=0.03))
        else:
            g=VGroup(*[_page(0.55,0.75,color=color) for _ in range(3 if kind=='pages' else 2)]).arrange(RIGHT,buff=0.12)
    elif kind in ('network','weights'):
        points=[np.array([x,y,0]) for x,ys in [(-0.6,[-0.35,0.35]),(0,[-0.45,0,0.45]),(0.6,[-0.2,0.2])] for y in ys]
        nodes=[Dot(pt,radius=0.065,color=color) for pt in points]
        lines=[Line(a,b,color=GHOST,stroke_width=1.4) for a in points for b in points if 0.55 < b[0]-a[0]<0.65]
        g=VGroup(*lines,*nodes)
        if kind=='weights': g.add(Rectangle(width=1.6,height=1.3,color=color,stroke_width=2))
    elif kind=='tick':
        g=VGroup(Circle(radius=0.5,color=TEAL,stroke_width=2.5),_tick(s=0.6))
    elif kind=='broken':
        g=VGroup(Line([-0.7,0,0],[-0.2,0,0],color=color,stroke_width=3),_xmark(s=0.4),Line([0.2,0,0],[0.7,0,0],color=color,stroke_width=3))
    elif kind in ('question','magnifier'):
        g=_magnifier(1.2,color=color)
        if kind=='question': g.add(Circle(radius=0.15,color=CRIMSON,stroke_width=2).move_to([-0.05,0.05,0]))
    elif kind=='target':
        g=VGroup(*[Circle(radius=r,color=color,stroke_width=2) for r in (0.18,0.36,0.54)])
        g.add(Arrow([-0.7,-0.5,0],[0,0,0],buff=0,color=CRIMSON,stroke_width=3))
    elif kind in ('bits32','bits8','quarter'):
        n=32 if kind=='bits32' else 8
        g=VGroup(*[Square(side_length=0.14,color=color,stroke_width=1.5,fill_opacity=0.25) for _ in range(n)])
        g.arrange_in_grid(rows=4 if n==32 else 1,cols=8,buff=0.05)
        if kind=='quarter':
            others=VGroup(*[Rectangle(width=1.48,height=0.14,color=GHOST,stroke_width=1.2) for _ in range(3)]).arrange(DOWN,buff=0.05)
            g=VGroup(g,others).arrange(DOWN,buff=0.05)
    elif kind in ('fine','ruler','zero','snap'):
        n=13 if kind=='fine' else 5
        g=VGroup(Line([-0.75,0,0],[0.75,0,0],color=SLATE,stroke_width=2))
        for x in np.linspace(-0.7,0.7,n): g.add(Line([x,-0.14,0],[x,0.14,0],color=color,stroke_width=2))
        if kind=='snap':
            g.add(Arrow([0.2,0.6,0],[0.35,0.16,0],buff=0,color=CRIMSON,stroke_width=3),Dot([0.2,0.6,0],color=CRIMSON,radius=0.065))
        if kind=='zero':g.add(Circle(radius=0.24,color=TEAL,stroke_width=2.5))
    elif kind=='equation':
        g=MathTex(r'r=S(q-Z)',font_size=56,color=SLATE)
    elif kind in ('multiply','sum','bias'):
        g=VGroup(*[Square(side_length=0.22,color=color,stroke_width=2) for _ in range(4)]).arrange_in_grid(rows=2,buff=0.12)
        if kind=='multiply':g.add(_xmark(s=0.2,color=color).shift(RIGHT*0.65))
        elif kind=='sum':g.add(_arrow([0.5,0,0],[0.9,0,0],buff=0.02),Rectangle(width=0.45,height=0.85,color=color).shift(RIGHT*1.15)); g.scale(0.8)
        else:g.add(Line([0.5,0,0],[0.9,0,0],color=color),Line([0.7,-0.2,0],[0.7,0.2,0],color=color))
    elif kind=='loop':
        g=VGroup(Arc(radius=0.5,start_angle=0.2,angle=5.4,color=color,stroke_width=3),Triangle(color=TEAL,fill_opacity=1).scale(0.1).move_to([0.5,0.1,0]))
    elif kind=='detector':
        g=VGroup(Rectangle(width=1.5,height=1.05,color=SLATE,stroke_width=2),RoundedRectangle(width=0.65,height=0.55,corner_radius=0.05,color=TEAL,stroke_width=3),Circle(radius=0.12,color=INK).shift(UP*0.1))
    elif kind=='chip':
        g=VGroup(Square(side_length=0.8,color=color,stroke_width=2.5))
        for x in (-0.25,0,0.25):
            for y in (-0.6,0.6):g.add(Line([x,y,0],[x,y*0.68,0],color=color,stroke_width=2))
        for y in (-0.25,0,0.25):
            for x in (-0.6,0.6):g.add(Line([x,y,0],[x*0.68,y,0],color=color,stroke_width=2))
    elif kind in ('latency','accuracy'):
        vals=(121,61) if kind=='latency' else (16.7,16.6)
        widths=[1.5*v/max(vals) for v in vals]
        g=VGroup(*[Rectangle(width=w,height=0.22,color=TEAL if i else SLATE,fill_opacity=0.65,stroke_width=1).move_to([-0.75+w/2,0.25-i*0.5,0]) for i,w in enumerate(widths)])
        g.add(Line([-0.8,-0.5,0],[-0.8,0.5,0],color=SOFT,stroke_width=1.5))
    else:
        raise ValueError(kind)
    return g

def _explain(scene,bid):
    scene.camera.background_color=BG
    c=Clock(scene,bid)
    d=DIAGRAMS[bid]
    title=_title(d['title'],size=31)
    footer=_foot(d['source'])
    w,h=P(3.65,3.72),P(3.8,1.53)
    centers=P([[-4.15,0,0],[0,0,0],[4.15,0,0]],[[0,1.85,0],[0,0,0],[0,-1.85,0]])
    frames=VGroup(*[_card(w,h,stroke=SLATE,width=1.8).move_to(p) for p in centers])
    arrows=VGroup(*[_arrow(frames[i].get_bottom() if PORTRAIT else frames[i].get_right(),frames[i+1].get_top() if PORTRAIT else frames[i+1].get_left(),buff=0.05,width=2) for i in range(2)])
    groups=[]
    for i,(kind,label,col) in enumerate(d['panels']):
        color=globals()[col]
        icon=_icon(kind,color)
        _fit(icon,P(2.7,2.8 if kind=='equation' else 1.15))
        if PORTRAIT and icon.height>0.95:icon.scale_to_fit_height(0.95)
        label=_t(label,size=P(25,19),color=color,weight='BOLD',lead=1.05)
        _fit(label,P(3.15,2.1))
        icon.move_to(frames[i].get_center()+P(UP*0.55,LEFT*1.12))
        label.move_to(frames[i].get_center()+P(DOWN*1.0,RIGHT*0.67))
        if PORTRAIT and kind=='equation':
            icon.move_to(frames[i].get_center()+UP*0.25)
            label=_t('real value ↔ code',size=18,color=color)
            label.move_to(frames[i].get_center()+DOWN*0.4)
        groups.append(VGroup(icon,label))
    c.cue(ANCHORS[bid][0],Write(title),Create(frames),FadeIn(footer),FadeIn(groups[0]),rt=0.65)
    c.cue(ANCHORS[bid][1],GrowArrow(arrows[0]),FadeIn(groups[1]),rt=0.65)
    c.cue(ANCHORS[bid][2],GrowArrow(arrows[1]),FadeIn(groups[2]),rt=0.65)
    c.finish()

DIAGRAMS = {'B01': {'title': 'Two ways to be right', 'panels': [('stars', 'star or\nmoon', 'SLATE'), ('shape', 'intended clue:\nshape', 'TEAL'), ('position', 'another clue:\nposition', 'CRIMSON')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · §3 · Fig. 2 · illustrative'}, 'B02': {'title': 'The authors’ toy test', 'panels': [('corners', 'training:\nfixed corners', 'SLATE'), ('network', 'fully connected\nnetwork', 'SLATE'), ('position', 'learned clue:\nlocation', 'CRIMSON')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · §3 · Fig. 2 · illustrative'}, 'B03': {'title': 'A familiar test', 'panels': [('pages', 'unseen\npictures', 'SLATE'), ('corners', 'same location\npattern', 'CRIMSON'), ('tick', 'apparently\nsuccessful', 'TEAL')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · §3 · Figs. 2–3 · illustrative'}, 'B04': {'title': 'Change the conditions', 'panels': [('swap', 'move the\nobjects', 'SLATE'), ('broken', 'location rule\nbreaks', 'CRIMSON'), ('shape', 'shape still\nmeans shape', 'TEAL')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · §3 · Fig. 2 · illustrative'}, 'B05': {'title': 'What is a shortcut?', 'panels': [('rule', 'a learned\ndecision rule', 'SLATE'), ('tick', 'familiar\nconditions', 'TEAL'), ('broken', 'changed\nconditions', 'CRIMSON')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · abstract · §§3–4 · illustrative'}, 'B06': {'title': 'Beyond memorizing', 'panels': [('pages', 'training\nexamples', 'SLATE'), ('copies', 'new examples:\nsame pattern', 'SLATE'), ('swap', 'new setting:\npattern changes', 'CRIMSON')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · §3 · Fig. 3 · illustrative'}, 'B07': {'title': 'What the test asks', 'panels': [('question', 'keep the\ntask meaningful', 'SLATE'), ('swap', 'same star:\nnew position', 'TEAL'), ('shape', 'category stays\nthe same', 'TEAL')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · §6.2 · illustrative'}, 'B08': {'title': 'Why shortcuts arise', 'panels': [('pages', 'data and\narchitecture', 'SLATE'), ('target', 'objective and\noptimization', 'SLATE'), ('network', 'which rule\nis easier?', 'CRIMSON')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · §6.3 · Box II · illustrative'}, 'B09': {'title': 'Test beyond the familiar', 'panels': [('corners', 'familiar\nconditions', 'SLATE'), ('question', 'which clue\nwas learned?', 'CRIMSON'), ('swap', 'systematically\nchanged data', 'TEAL')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · §6.2 · conclusion (3) · illustrative'}, 'B10': {'title': 'Keep the question', 'panels': [('tick', 'a good score', 'TEAL'), ('magnifier', 'what evidence\ndid it use?', 'SLATE'), ('swap', 'does the rule\ntravel?', 'TEAL')], 'source': 'Geirhos et al. · 2020 / accessible manuscript v5 · §§6.1–6.2 · editorial summary · illustrative'}}
ANCHORS = {'B01': ['Imagine learning', 'Shape is', 'position can'], 'B02': ['The paper includes', 'fully connected', 'location pattern'], 'B03': ['New pictures', 'same location', 'good score'], 'B04': ['Now move', 'old location rule', 'changed test'], 'B05': ['The researchers define', 'performs well', 'fails to transfer'], 'B06': ['This differs', 'new examples', 'relationship changes'], 'B07': ['A useful', 'moving a star', 'moves the object'], 'B08': ['Why does', 'learning objective', 'Together, they'], 'B09': ['Their recommendation', 'Familiar test data', 'Changing the test'], 'B10': ['So ask', 'what evidence', 'conditions change']}

class B01_Diagram(Scene):
    def construct(self):
        _explain(self, "B01")

class B02_Diagram(Scene):
    def construct(self):
        _explain(self, "B02")

class B03_Diagram(Scene):
    def construct(self):
        _explain(self, "B03")

class B04_Diagram(Scene):
    def construct(self):
        _explain(self, "B04")

class B05_Diagram(Scene):
    def construct(self):
        _explain(self, "B05")

class B06_Diagram(Scene):
    def construct(self):
        _explain(self, "B06")

class B07_Diagram(Scene):
    def construct(self):
        _explain(self, "B07")

class B08_Diagram(Scene):
    def construct(self):
        _explain(self, "B08")

class B09_Diagram(Scene):
    def construct(self):
        _explain(self, "B09")

class B10_Diagram(Scene):
    def construct(self):
        _explain(self, "B10")

class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), ['The Shortcut', 'Learner'], 'right for the wrong reason')
