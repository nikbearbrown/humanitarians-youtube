"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-ai-pc ("What's Inside an AI PC").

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
REEL = Path(r"C:/Users/vikhy/Claude/hai-render-work/2026-12-07/youtube/hai-ai-pc/vertical")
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


import textwrap

def _foot(text):
    if PORTRAIT:text=text.replace(' · ','\n',2)
    return _fit(_cite(text,size=15),2*XS-.16).to_edge(DOWN,buff=.64)

def _chip(color=SLATE):
    box=Square(side_length=.85,color=color,stroke_width=2.5)
    pins=VGroup(*[Line([s*.58,t,0],[s*.44,t,0],color=color,stroke_width=2) for s in (-1,1) for t in (-.25,0,.25)],
                *[Line([t,s*.58,0],[t,s*.44,0],color=color,stroke_width=2) for s in (-1,1) for t in (-.25,0,.25)])
    return VGroup(box,pins,Square(side_length=.4,color=TEAL,stroke_width=2))

def _fan():
    g=VGroup(Square(side_length=1,color=SLATE,stroke_width=2),Circle(radius=.4,color=SOFT,stroke_width=2),Circle(radius=.1,color=TEAL,stroke_width=2))
    for a in (0,PI/2,PI,3*PI/2):g.add(Line([.13,0,0],[.33,.14,0],color=TEAL,stroke_width=5).rotate(a,about_point=ORIGIN))
    return g

def _ram():
    g=VGroup(Rectangle(width=1.5,height=.45,color=SLATE,stroke_width=2))
    for x in (-.5,-.17,.17,.5):g.add(Rectangle(width=.2,height=.25,color=TEAL,stroke_width=2).shift(RIGHT*x))
    g.add(Line([-.65,-.3,0],[.05,-.3,0],color=SLATE,stroke_width=3),Line([.17,-.3,0],[.65,-.3,0],color=SLATE,stroke_width=3))
    return g

def _storage():
    return VGroup(Rectangle(width=1.5,height=.6,color=SLATE,stroke_width=2),Square(side_length=.35,color=TEAL,stroke_width=2).shift(LEFT*.25),Circle(radius=.065,color=SOFT).shift(RIGHT*.62),Line([-.74,-.15,0],[-.9,-.15,0],color=SLATE,stroke_width=3))

def _gpu():
    g=VGroup(Rectangle(width=1.8,height=.85,color=SLATE,stroke_width=2),_chip().scale(.42).shift(LEFT*.4),_fan().scale(.5).shift(RIGHT*.4))
    for x in (-.65,-.35,0,.35,.65):g.add(Line([x,-.44,0],[x,-.6,0],color=TEAL,stroke_width=3))
    return g

def _psu():
    return VGroup(Rectangle(width=1.2,height=.9,color=SLATE,stroke_width=2),_fan().scale(.55).shift(LEFT*.15),VMobject(color=TEAL,stroke_width=2).set_points_as_corners([[.6,.15,0],[.9,.15,0],[.9,-.4,0]]))

def _board():
    return VGroup(Rectangle(width=1.3,height=1.3,color=SLATE,stroke_width=2),_chip().scale(.4).shift(LEFT*.2+UP*.25),Rectangle(width=.18,height=.7,color=TEAL,stroke_width=2).shift(RIGHT*.4+UP*.2),Line([-.45,-.25,0],[.35,-.25,0],color=SOFT,stroke_width=3),Line([-.45,-.45,0],[.35,-.45,0],color=SOFT,stroke_width=3))

def _seat(icon):
    part=icon.scale(.7).shift(UP*.2)
    slot=VGroup(Line([-.8,-.55,0],[.8,-.55,0],color=SOFT,stroke_width=2),Line([-.8,-.55,0],[-.8,-.35,0],color=SOFT,stroke_width=2),Line([.8,-.55,0],[.8,-.35,0],color=SOFT,stroke_width=2))
    return VGroup(part,slot)

def _chassis(stage):
    shell=Rectangle(width=1.3,height=1.5,color=SLATE,stroke_width=2)
    g=VGroup(shell,_psu().scale(.5).shift(DOWN*.45))
    if stage>=1:g.add(_board().scale(.55).shift(UP*.2))
    if stage>=2:g.add(_gpu().scale(.55).shift(DOWN*.05))
    return g

def _cables():
    ports=VGroup(Rectangle(width=.3,height=.6,color=SLATE,stroke_width=2).shift(LEFT*.7),Rectangle(width=.3,height=.6,color=SLATE,stroke_width=2).shift(RIGHT*.7))
    wire=VMobject(color=TEAL,stroke_width=3).set_points_as_corners([[-.55,0,0],[-.25,0,0],[-.25,-.2,0],[.25,-.2,0],[.25,0,0],[.55,0,0]])
    return VGroup(ports,wire)

def _monitor():
    return VGroup(Rectangle(width=1.3,height=.9,color=SLATE,stroke_width=2),Line([0,-.45,0],[0,-.7,0],color=SLATE,stroke_width=2),Line([-.4,-.7,0],[.4,-.7,0],color=SLATE,stroke_width=2),_tick(s=.55))

def _matrix(w=1.2,h=1.2,color=SLATE,grid=True):
    g=VGroup(Rectangle(width=w,height=h,color=color,stroke_width=2.3))
    if grid:
        for j in (1,2,3):
            g.add(Line([-w/2+j*w/4,-h/2,0],[-w/2+j*w/4,h/2,0],color=color,stroke_width=.9))
            g.add(Line([-w/2,-h/2+j*h/4,0],[w/2,-h/2+j*h/4,0],color=color,stroke_width=.9))
    return g

def _patch():
    return VGroup(_matrix(.25,1.1,TEAL,False).shift(LEFT*.35),_matrix(.95,.22,TEAL,False).shift(RIGHT*.45))

def _lock():
    return VGroup(Rectangle(width=.65,height=.5,color=TEAL,stroke_width=2).shift(DOWN*.15),Arc(radius=.23,start_angle=0,angle=PI,color=TEAL,stroke_width=2).shift(UP*.1))

def _parallel():
    return VGroup(*[VGroup(Line([-.7,y,0],[.7,y,0],color=SLATE,stroke_width=2),Dot([-.3,y,0],radius=.08,color=TEAL),Dot([.3,y,0],radius=.08,color=TEAL)) for y in (-.3,0,.3)])

def _memory(extra=False):
    g=VGroup(*[_matrix(.32,.62,TEAL,False).shift(RIGHT*x) for x in (-.6,-.2,.2,.6)])
    if extra:g.add(_matrix(1.7,.24,SOFT,False).shift(DOWN*.65))
    return g

def _flow():
    return VGroup(_matrix(.7,.9).shift(LEFT*.65),_chip().scale(.65).shift(RIGHT*.6),_arrow([-.2,0,0],[.2,0,0],buff=0,width=2))

def _unified():
    return VGroup(_chip().scale(.5).shift(LEFT*.6+UP*.45),_chip().scale(.5).shift(RIGHT*.6+UP*.45),Rectangle(width=1.6,height=.45,color=TEAL,stroke_width=2).shift(DOWN*.4),Line([-.6,.1,0],[-.6,-.15,0],color=SLATE),Line([.6,.1,0],[.6,-.15,0],color=SLATE))

def _papercheck():
    return VGroup(_page(.9,1.1),_tick(s=.55).shift(RIGHT*.3))

def _heat():
    return VGroup(*[VMobject(color=CRIMSON,stroke_width=3).set_points_smoothly([[x,-.5,0],[x-.1,-.2,0],[x+.1,.2,0],[x,.5,0]]) for x in (-.35,0,.35)])

def _symbol(kind,i):
    choices={
      'parts':[_chip,_gpu,_parallel],
      'support':[_ram,_storage,_psu,_fan],
      'bits':[_memory,_matrix,lambda:_memory(True)],
      'power':[_psu,_fan,_heat],
      'unified':[_unified,_memory,_chip],
      'takeaway':[lambda:_memory(True),_flow,_papercheck],
      'fulltune':[_matrix,lambda:VGroup(_matrix(.55,.55).shift(LEFT*.4),_matrix(.55,.55,TEAL).shift(RIGHT*.4)),lambda:_memory(True)],
      'freeze':[_lock,_patch,lambda:VGroup(_matrix(.8,.8).shift(LEFT*.5),_patch().scale(.55).shift(RIGHT*.5))],
      'parameters':[_matrix,_patch,_gpu],
      'quality':[_page,lambda:VGroup(_page(.55,.7).shift(LEFT*.4),_page(.55,.7).shift(RIGHT*.4)),_papercheck],
      'rank':[_patch,_matrix,_papercheck],
      'merge':[_patch,lambda:VGroup(_matrix(),_tick(s=.4).shift(DR*.45)),_flow],
      'patchtakeaway':[_patch,_matrix,lambda:VGroup(_matrix(.9,.9).shift(LEFT*.5),_patch().scale(.45).shift(RIGHT*.5))]
    }
    if kind=='quality' and i==0:return _page(.9,1.1)
    return choices[kind][i]()

def _cards(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    title=_title(d['short'] if PORTRAIT else d['title'],size=30)
    footer=_foot(d['source']);n=len(d['labels'])
    if n==4:
        positions=P([[-3,1.2,0],[3,1.2,0],[-3,-1.2,0],[3,-1.2,0]],[[0,2,0],[0,.65,0],[0,-.7,0],[0,-2.05,0]])
        cw,ch=P(5.5,3.72),P(2.05,1.08)
    else:
        positions=P([[-4.15,0,0],[0,0,0],[4.15,0,0]],[[0,1.85,0],[0,0,0],[0,-1.85,0]])
        cw,ch=P(3.65,3.72),P(3.8,1.53)
    frames=VGroup(*[_card(cw,ch,stroke=SLATE,width=1.8).move_to(p) for p in positions])
    groups=[]
    for i,label in enumerate(d['labels']):
        icon=_symbol(d['kind'],i);_fit(icon,P(2.2,1.0))
        icon_limit=.75 if n==4 and not PORTRAIT else P(1.1,.83)
        if icon.height>icon_limit:icon.scale_to_fit_height(icon_limit)
        inline=PORTRAIT
        icon.move_to(frames[i].get_center()+(LEFT*1.14 if inline else UP*(.35 if n==4 else .55)))
        label='\n'.join(textwrap.wrap(label,P(19,17)))
        caption=_fit(_t(label,size=P(24,19),color=SLATE,weight='BOLD',lead=1.05),P(3.0,2.1))
        caption.move_to(frames[i].get_center()+(RIGHT*.65 if inline else DOWN*(.5 if n==4 else 1)))
        groups.append(VGroup(icon,caption))
    c.cue(ANCHORS[bid][0],Write(title),Create(frames),FadeIn(footer),FadeIn(groups[0]),rt=.25)
    for i in range(1,n):
        extra=[]
        if n==3:extra=[GrowArrow(_arrow(frames[i-1].get_bottom() if PORTRAIT else frames[i-1].get_right(),frames[i].get_top() if PORTRAIT else frames[i].get_left(),buff=.05))]
        c.cue(ANCHORS[bid][i],*extra,FadeIn(groups[i]),rt=.5)
    c.finish()

def _math_memory(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    title=_title('Estimate weight memory',size=30);footer=_foot(d['source'])
    frame=_card(P(11.8,3.72),5.1,stroke=SLATE).shift(DOWN*.05)
    eq=MathTex(r'M_{\rm weights}\approx\frac{P\times b}{8}',color=INK,font_size=P(57,40)).move_to(UP*1.3)
    gloss=_fit(_t('M: bytes · P: parameters · b: bits each',size=P(23,18),color=SOFT),P(10,3.2)).next_to(eq,DOWN,buff=.18)
    estimate=_t('ESTIMATE · RAW WEIGHTS',size=P(21,17),color=TEAL,weight='BOLD').move_to(UP*2.15)
    arithmetic=_fit(_t(P('7 billion × 16 bits ÷ 8 = 14 GB','7 billion × 16 ÷ 8\n= 14 GB'),size=P(36,25),color=TEAL,weight='BOLD'),P(10.5,3.2)).move_to(DOWN*.2)
    blocks=_memory().scale(P(1.3,.8)).move_to(P([-.8,-1.1,0],[-.6,-1.1,0]))
    extra=_card(P(1.4,.75),P(.55,.45),stroke=SOFT,width=2).move_to(P([2,-1.1,0],[1.1,-1.1,0]))
    note=_fit(_t('Weights only · decimal GB\nCache and runtime need more',size=P(21,17),color=SOFT),P(9,3.3)).move_to(DOWN*2.03)
    c.cue(ANCHORS[bid][0],Write(title),Create(frame),FadeIn(footer),FadeIn(eq),FadeIn(gloss),FadeIn(estimate),rt=.25)
    c.cue(ANCHORS[bid][1],FadeIn(arithmetic),FadeIn(blocks),rt=.55)
    c.cue(ANCHORS[bid][2],Create(extra),FadeIn(note),rt=.5)
    c.finish()

def _bandwidth(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    title=_title('A bandwidth estimate',size=30);footer=_foot(d['source']);frame=_card(P(11.8,3.72),5.15,stroke=SLATE)
    eq=MathTex(r'\mathrm{tokens/s}\lesssim\frac{\mathrm{bandwidth\ (GB/s)}}{\mathrm{weight\ size\ (GB)}}',color=INK,font_size=P(36,26)).move_to(UP*1.5);_fit(eq,P(10.6,3.3))
    label=_t('ESTIMATE · DENSE, SINGLE STREAM',size=P(18,15),color=TEAL,weight='BOLD').move_to(UP*2.25);_fit(label,P(10.5,3.35))
    flow=_flow().scale(P(1.1,.75)).move_to(DOWN*.25)
    spec=_fit(_t(P('RTX 4090 spec example: 24 GB · 1008 GB/s\nWeight example: 14 GB at 16 bits','RTX 4090 spec example\n24 GB · 1008 GB/s\nWeights: 14 GB at 16 bits'),size=P(21,16),color=SLATE),P(10.4,3.3)).move_to(UP*.65)
    calc=_fit(_t(P('1008 GB/s ÷ 14 GB = 72 tokens/s','1008 GB/s ÷ 14 GB\n= 72 tokens/s'),size=P(28,21),color=TEAL,weight='BOLD'),P(10.4,3.2)).move_to(DOWN*1.15)
    caveat=_fit(_t(P('Ideal weight-traffic ceiling · not a benchmark\nTokens are word pieces; real speed is lower','Ideal weight-traffic ceiling\nNot a benchmark\nReal speed is lower'),size=P(20,16),color=CRIMSON),P(9.4,2.8)).move_to(P([.3,-2,0],[.2,-2,0]))
    warning=_xmark(s=.3,color=CRIMSON).move_to(P([-5,-2,0],[-1.55,-2,0]))
    c.cue(ANCHORS[bid][0],Write(title),Create(frame),FadeIn(footer),FadeIn(eq),FadeIn(label),rt=.25)
    c.cue(ANCHORS[bid][1],FadeIn(flow),FadeIn(spec),FadeIn(calc),rt=.55)
    c.cue(ANCHORS[bid][2],Create(warning),FadeIn(caveat),rt=.5)
    c.finish()

def _build(scene,bid,case=False):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    title=_title(d['short'] if PORTRAIT else d['title'],size=30);footer=_foot(d['source'])
    frame=_card(P(11.8,3.72),5.1,stroke=SLATE)
    if case:
        icons=[_chassis(0),_chassis(1),_chassis(2),_cables(),_monitor()]
        labels=['Closed PSU:\nmount in case','Motherboard:\nproper standoffs','GPU: seat\nand secure','Specified power\n+ panel cables','Check detection\nthen install OS']
    else:
        icons=[_seat(_chip()),_seat(_storage()),_seat(_fan()),_seat(_ram())]
        labels=['CPU: align\nnever force','M.2 storage\nfit and secure','Cooler + thermal\ninterface per manual','RAM: align notch\nuse specified slots']
    positions=P([[-4.6,.2,0],[-2.3,.2,0],[0,.2,0],[2.3,.2,0],[4.6,.2,0]],[[0,2,0],[0,1,0],[0,0,0],[0,-1,0],[0,-2,0]]) if case else P([[-4.2,.2,0],[-1.4,.2,0],[1.4,.2,0],[4.2,.2,0]],[[0,1.65,0],[0,.5,0],[0,-.65,0],[0,-1.8,0]])
    items=[]
    for i,(icon,label,pos) in enumerate(zip(icons,labels,positions)):
        icon.scale(P(.75,.58) if case else P(.9,.65)).move_to(pos+(UP*.45 if not PORTRAIT else LEFT*1.1))
        cap=_fit(_t(label,size=P(19,17) if case else P(21,18),color=SLATE,weight='BOLD'),P(2.1 if case else 2.6,2.1)).move_to(pos+(DOWN*.65 if not PORTRAIT else RIGHT*.58))
        items.append(VGroup(icon,cap))
    if not case:
        safety=_fit(_t(P('POWER UNPLUGGED · STATIC PRECAUTIONS · FOLLOW MANUALS','POWER UNPLUGGED\nSTATIC PRECAUTIONS · MANUALS'),size=P(22,16),color=TEAL,weight='BOLD'),P(10.8,3.3)).move_to(UP*P(1.9,2.25))
        c.cue(ANCHORS[bid][0],Write(title),Create(frame),FadeIn(footer),FadeIn(safety),rt=.25)
        for i,item in enumerate(items):c.cue(ANCHORS[bid][i+1],FadeIn(item),rt=.4)
    else:
        c.cue(ANCHORS[bid][0],Write(title),Create(frame),FadeIn(footer),FadeIn(items[0]),rt=.25)
        for i,item in enumerate(items[1:],1):c.cue(ANCHORS[bid][i],FadeIn(item),rt=.5)
    c.finish()

def _strips(scene,bid,equation=False):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    title=_title(d['short'] if PORTRAIT else d['title'],size=30);footer=_foot(d['source'])
    frame=_card(P(11.8,3.72),5.1,stroke=SLATE)
    if equation:
        eq=MathTex(r'h=Wx+BAx',color=INK,font_size=P(60,45)).move_to(UP*1.8)
        W=_matrix(P(2.0,1.15),P(2.0,1.15)).move_to(P([-3,.1,0],[-.9,.35,0]))
        BA=_patch().scale(P(1.4,.9)).move_to(P([2,.1,0],[.85,.35,0]))
        wl=_t('W: frozen',size=P(25,18),color=SLATE,weight='BOLD').next_to(W,DOWN,buff=.22)
        bl=_t('A, B: learn',size=P(25,18),color=TEAL,weight='BOLD').next_to(BA,DOWN,buff=.22)
        plus=_t('+',size=45,color=TEAL).move_to(P([-.25,.1,0],[0,.35,0]))
        result=_fit(_t(P('Original output + learned update output','Original output\n+ learned update output'),size=P(26,22),color=TEAL,weight='BOLD'),P(10.4,3.3)).move_to(DOWN*P(1.9,1.6))
        note=_fit(_cite('Fixed scale absorbed into B',size=16),P(10,3.2)).move_to(DOWN*P(2.35,2.3))
        output_arrow=_arrow([0,-.3,0],[0,-1.05,0],color=TEAL,buff=.03,width=2)
        c.cue(ANCHORS[bid][0],Write(title),Create(frame),FadeIn(footer),FadeIn(eq),rt=.25)
        c.cue(ANCHORS[bid][1],Create(W),Create(BA),FadeIn(wl),FadeIn(bl),FadeIn(plus),rt=.6)
        c.cue(ANCHORS[bid][2],GrowArrow(output_arrow),FadeIn(result),FadeIn(note),rt=.5)
    else:
        W=_matrix(P(3.2,1.8),P(3.2,1.8)).move_to(P([-3.7,.2,0],[0,1.2,0]))
        B=_matrix(P(.5,.28),P(2.8,1.2),TEAL,False).move_to(P([.6,.2,0],[-1,-1.0,0]))
        A=_matrix(P(2.8,1.5),P(.5,.28),TEAL,False).move_to(P([3.25,.2,0],[.6,-1.0,0]))
        labels=VGroup(_t('W: frozen',size=P(27,21),color=SLATE,weight='BOLD').next_to(W,DOWN,buff=.2),_t('B',size=P(27,21),color=TEAL).next_to(B,DOWN,buff=.2),_t('A',size=P(27,21),color=TEAL).next_to(A,DOWN,buff=.2))
        delta=_fit(_t('Delta W = B × A',size=P(31,23),color=TEAL,weight='BOLD'),P(10.5,3.3)).move_to(P([1.8,2,0],[0,2.35,0]))
        rank=_fit(_t('Thin dimension r limits update rank',size=P(24,18),color=SOFT),P(10.8,3.35)).move_to(DOWN*2.25)
        c.cue(ANCHORS[bid][0],Write(title),Create(frame),FadeIn(footer),Create(W),Create(B),Create(A),FadeIn(labels),rt=.25)
        multiply=_t('×',size=P(34,24),color=TEAL).move_to(P([1.6,.2,0],[-.52,-1.0,0]))
        c.cue(ANCHORS[bid][1],FadeIn(delta),FadeIn(multiply),rt=.55)
        c.cue(ANCHORS[bid][2],FadeIn(rank),Create(Line(B.get_corner(UL)+LEFT*.12,B.get_corner(UR)+LEFT*.12,color=CRIMSON,stroke_width=4)),rt=.5)
    c.finish()

def _vram(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    title=_title('Less training memory',size=30);footer=_foot(d['source']);frame=_card(P(11.8,3.72),5.1,stroke=SLATE)
    setup=_fit(_t(P('GPT-3 175B · Adam · V100 GPUs · total VRAM','GPT-3 175B · Adam\nV100 GPUs · total VRAM'),size=P(25,20),color=SLATE,weight='BOLD'),P(10.6,3.3)).move_to(UP*1.8)
    x=P(-4.4,-1.4);width=P(8.8,2.8)
    bar1=_bar(x,.45,width,.5,SLATE)
    l1=_t('Full tuning: 1.2 TB',size=P(29,22),color=SLATE,weight='BOLD').next_to(bar1,UP,buff=.16)
    bar2=_bar(x,-.8,width*(350/1200),.5,TEAL)
    l2=_fit(_t('LoRA: 350 GB',size=P(29,22),color=TEAL,weight='BOLD'),P(9,3.2)).move_to([0,-1.4,0])
    note=_fit(_t('About 3× less · base still needed',size=P(26,19),color=INK),P(10.6,3.3)).move_to(DOWN*2.2)
    retained_base=_lock().scale(P(1,.7)).move_to(P([3.8,-.8,0],[1.15,-.8,0]))
    c.cue(ANCHORS[bid][0],Write(title),Create(frame),FadeIn(footer),FadeIn(setup),rt=.25)
    c.cue(ANCHORS[bid][1],GrowFromEdge(bar1,LEFT),FadeIn(l1),rt=.5)
    c.cue(ANCHORS[bid][2],GrowFromEdge(bar2,LEFT),FadeIn(l2),rt=.6)
    c.cue(ANCHORS[bid][3],Create(retained_base),FadeIn(note),rt=.5)
    c.finish()

def _explain(scene,bid):
    kind=DIAGRAMS[bid]['kind']
    if kind=='weight':return _math_memory(scene,bid)
    if kind=='bandwidth':return _bandwidth(scene,bid)
    if kind=='boardbuild':return _build(scene,bid)
    if kind=='casebuild':return _build(scene,bid,True)
    if kind=='strips':return _strips(scene,bid)
    if kind=='equation':return _strips(scene,bid,True)
    if kind=='vram':return _vram(scene,bid)
    return _cards(scene,bid)

DIAGRAMS = {'B01': {'title': 'The coordinator and the worker', 'labels': ['CPU: coordinates', 'GPU: parallel math', 'GPU helps; CPU can run'], 'source': 'Intel build guide · NVIDIA cuBLAS · illustrative', 'kind': 'parts', 'short': 'CPU and GPU'}, 'B02': {'title': 'The supporting parts', 'labels': ['RAM: working data', 'Storage: files', 'Supply: power', 'Cooling: heat out'], 'source': 'Intel build guide · PREP 3 · illustrative', 'kind': 'support', 'short': 'Supporting parts'}, 'B03': {'title': 'Estimate the weight memory', 'labels': ['estimate: weight bytes', '7B × 16 ÷ 8 = 14 GB', 'weights only; decimal GB'], 'source': 'NVIDIA inference guide · memory section · illustrative', 'kind': 'weight', 'short': 'Weight memory'}, 'B04': {'title': 'Fewer bits, more room', 'labels': ['raw estimate: 7B × 4 ÷ 8 = 3.5 GB', 'precision can affect quality', 'cache + metadata + runtime'], 'source': 'NVIDIA inference guide · quantization · illustrative', 'kind': 'bits', 'short': 'Fewer bits, more room'}, 'B05': {'title': 'Feeding the calculations', 'labels': ['estimate: tokens/s ≲ bandwidth / weight bytes', 'RTX 4090: 1008 GB/s ÷ 14 GB = 72 tokens/s', 'ideal weight-traffic ceiling; not a benchmark'], 'source': 'NVIDIA Ada · Table 2 p. 30 · illustrative', 'kind': 'bandwidth', 'short': 'Feeding the math'}, 'B06': {'title': 'Build on the board', 'labels': ['power off; static precautions', 'CPU: align and seat', 'M.2 storage', 'cooler + thermal interface', 'RAM: align notch'], 'source': 'Intel build guide · PREP 1; Steps 1–4 · illustrative', 'kind': 'boardbuild', 'short': 'Build on the board'}, 'B07': {'title': 'Complete the case', 'labels': ['mount the closed PSU', 'motherboard on proper standoffs', 'GPU: seat and secure', 'power + front-panel cables', 'boot check → operating system'], 'source': 'Intel build guide · Steps 6–8, 10 · illustrative', 'kind': 'casebuild', 'short': 'Complete the case'}, 'B08': {'title': 'Power becomes heat', 'labels': ['match power requirements', 'clear airflow', 'remove heat'], 'source': 'Intel build guide · power and cooling · illustrative', 'kind': 'power', 'short': 'Power becomes heat'}, 'B09': {'title': 'Another memory design', 'labels': ['CPU and GPU share a pool', 'one shared memory budget', 'system + apps also use it'], 'source': 'Apple · unified memory architecture · illustrative', 'kind': 'unified', 'short': 'Shared memory'}, 'B10': {'title': 'Check memory first', 'labels': ['weights + working space', 'bandwidth + software support', 'compatible complete system'], 'source': 'NVIDIA + Intel · scoped takeaway · illustrative', 'kind': 'takeaway', 'short': 'Check memory first'}}
ANCHORS = {'B01': ['The processor', 'graphics processor', 'neural networks'], 'B02': ['Working memory', 'Storage keeps', 'power supply', 'cooling carries'], 'B03': ['Weight memory', 'Seven billion', 'weights alone'], 'B04': ['Using four bits', 'Quantization can', 'Cache, metadata'], 'B05': ['An ideal ceiling', 'Dense, single-user', 'Actual speed'], 'B06': ['Unplug power', 'seat the processor', 'fit storage', 'attach the cooler', 'insert memory'], 'B07': ['Mount the supply', 'motherboard in', 'Seat and secure', 'Connect the specified', 'check detection'], 'B08': ['The supply', 'Keep airflow', 'heat to remove'], 'B09': ['Some machines', 'share a pool', 'other applications'], 'B10': ['Check memory first', 'Then check bandwidth', 'whole computer']}

class B01_Diagram(Scene):
    def construct(self):
        _explain(self,"B01")

class B02_Diagram(Scene):
    def construct(self):
        _explain(self,"B02")

class B03_Diagram(Scene):
    def construct(self):
        _explain(self,"B03")

class B04_Diagram(Scene):
    def construct(self):
        _explain(self,"B04")

class B05_Diagram(Scene):
    def construct(self):
        _explain(self,"B05")

class B06_Diagram(Scene):
    def construct(self):
        _explain(self,"B06")

class B07_Diagram(Scene):
    def construct(self):
        _explain(self,"B07")

class B08_Diagram(Scene):
    def construct(self):
        _explain(self,"B08")

class B09_Diagram(Scene):
    def construct(self):
        _explain(self,"B09")

class B10_Diagram(Scene):
    def construct(self):
        _explain(self,"B10")

class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color=BG
        _outro(Clock(self,"B11"),["What's Inside", 'an AI PC'],'memory first, then the rest')
