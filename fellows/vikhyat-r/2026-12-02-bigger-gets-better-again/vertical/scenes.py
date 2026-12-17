"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-bigger-gets-better-again ("When Bigger Gets Better Again").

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
REEL = Path(r"C:/Users/vikhy/Claude/hai-render-work/2026-12-02/youtube/hai-bigger-gets-better-again/vertical")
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

def _image_icon(variant=0):
    frame=Rectangle(width=1.6,height=1.1,color=SLATE,stroke_width=2)
    sun=Circle(radius=.12,color=TEAL,stroke_width=3).shift(LEFT*.43+UP*.25)
    ridge=VMobject(color=TEAL,stroke_width=3).set_points_as_corners([[-.65,-.35,0],[-.2,.15,0],[.1,-.1,0],[.4,.3,0],[.7,-.35,0]])
    g=VGroup(frame,sun,ridge)
    if variant==1:g.add(Rectangle(width=.9,height=.7,color=CRIMSON,stroke_width=3).shift(RIGHT*.15))
    if variant==2:
        sun.set_color(CRIMSON);ridge.set_color(SLATE)
    return g

def _features(pair=False):
    pts=[[-.55,-.3,0],[-.35,-.1,0],[.35,.3,0],[.55,.1,0]]
    g=VGroup(*[Dot(p,radius=.08,color=TEAL if i<2 else CRIMSON) for i,p in enumerate(pts)])
    if pair:g.add(Line(pts[0],pts[1],color=TEAL,stroke_width=3),Line(pts[2],pts[3],color=CRIMSON,stroke_width=3))
    return g

def _views(origin=False):
    a=_image_icon(1).scale(.55).shift(LEFT*.55)
    b=_image_icon(2).scale(.55).shift(RIGHT*.55)
    pair=VGroup(a,b)
    if origin:
        pair.shift(DOWN*.4)
        original=_image_icon().scale(.5).shift(UP*.5)
        links=VGroup(Line([-.12,.2,0],[-.5,-.1,0],color=SLATE,stroke_width=2),Line([.12,.2,0],[.5,-.1,0],color=SLATE,stroke_width=2))
        return VGroup(original,pair,links)
    return pair

def _digit():
    pts=[[-.45,.4,0],[.4,.4,0],[.4,.05,0],[-.4,-.1,0],[-.4,-.4,0],[.45,-.4,0]]
    return VGroup(Rectangle(width=1.3,height=1.15,color=SOFT,stroke_width=2),VMobject(color=SLATE,stroke_width=4).set_points_as_corners(pts))

def _combined():
    g=_image_icon(1)
    g[1].set_color(CRIMSON);g[2].set_color(SLATE)
    return g

def _projection():
    return VGroup(Square(side_length=.8,color=SLATE,stroke_width=2),Dot([-.65,0,0],radius=.07,color=TEAL),Dot([.65,0,0],radius=.07,color=TEAL),Line([-.58,0,0],[-.4,0,0],color=SLATE),Line([.4,0,0],[.58,0,0],color=SLATE))

def _encoder():
    nodes=[Dot([x,y,0],radius=.07,color=SLATE) for x in (-.65,.65) for y in (-.4,0,.4)]
    edges=[Line(a.get_center(),b.get_center(),color=TEAL,stroke_width=1.6) for a in nodes[:3] for b in nodes[3:]]
    return VGroup(*edges,*nodes)

def _risk(stage):
    ax=VGroup(Line([-.8,-.5,0],[.8,-.5,0],color=SOFT,stroke_width=2),Line([-.8,-.5,0],[-.8,.65,0],color=SOFT,stroke_width=2))
    chunks=[[[ -.72,.45,0],[-.55,.1,0],[-.35,-.15,0],[-.12,.05,0]], [[-.12,.05,0],[.05,.6,0],[.18,.25,0]], [[.18,.25,0],[.4,-.2,0],[.72,-.33,0]]]
    curves=[VMobject(color=TEAL if j==2 else SLATE,stroke_width=3).set_points_as_corners(points) for j,points in enumerate(chunks[:stage+1])]
    return VGroup(ax,*curves)

def _classical(stage):
    axes=VGroup(Line([-.8,-.5,0],[.8,-.5,0],color=SOFT,stroke_width=2),Line([-.8,-.5,0],[-.8,.65,0],color=SOFT,stroke_width=2))
    pts=[[-.7,.5,0],[-.35,-.1,0],[0,-.25,0],[.35,-.05,0],[.7,.55,0]]
    curve=VMobject(color=SLATE,stroke_width=3).set_points_as_corners(pts)
    dot=Dot(pts[(0,2,4)[stage]],radius=.08,color=TEAL if stage==1 else CRIMSON)
    return VGroup(axes,curve,dot)

def _sample(test=False):
    pts=[[-.65,-.3,0],[-.3,.15,0],[.1,-.1,0],[.6,.4,0]]
    return VGroup(*[(Circle(radius=.09,color=TEAL,stroke_width=3) if test else Dot(radius=.09,color=SLATE)).move_to(p) for p in pts])

def _fits(selected=False):
    pts=[[-.7,-.2,0],[-.2,.2,0],[.3,-.1,0],[.7,.3,0]]
    smooth=VMobject(color=TEAL,stroke_width=3).set_points_smoothly(pts)
    g=VGroup(smooth,*[Dot(p,radius=.055,color=SLATE) for p in pts])
    if not selected:
        jagged=[pts[0],[-.45,.6,0],pts[1],[.05,-.55,0],pts[2],[.5,.6,0],pts[3]]
        g.add(VMobject(color=CRIMSON,stroke_width=2).set_points_as_corners(jagged))
    return g

def _symbol(bid,i):
    if 'two-views' in str(REEL):
        if bid=='B01':return _image_icon() if i==0 else _views(i==2)
        if bid=='B02':
            if i==0:return _image_icon(1)
            if i==1:return _image_icon(2)
            return _combined()
        if bid=='B03':return [_encoder(),_features(True),_encoder()][i]
        if bid=='B07':
            if i==0:return VGroup(Square(side_length=.8,color=SLATE,stroke_width=2),_xmark(s=.7,color=CRIMSON))
            return _encoder() if i==1 else _features(True)
        if bid=='B04':return [_projection(),_features(True),_features()][i]
        if bid=='B05':return [_image_icon(),_features(True),_features()][i]
        if bid=='B10':return [_views(True),_features(True),_sample(True)][i]
        if bid=='B06':return [_image_icon(),_combined(),_views()][i]
        if bid=='B08':return [_encoder(),_sample(),_sample(True)][i]
        return [_encoder(),_image_icon(1),_sample(True)][i]
    if bid=='B02':return _classical(i)
    if bid=='B04':
        if i<2:return VGroup(_risk(2),Dot([.05,.6,0],radius=.07,color=CRIMSON))
        return VGroup(_sample().scale(.55).shift(LEFT*.5),_sample(True).scale(.55).shift(RIGHT*.5))
    if bid in ('B03','B05'):return _risk(i)
    if bid=='B01':return _sample(i==2)
    if bid=='B06':return [_digit(),_encoder(),_risk(2)][i]
    if bid=='B07':return [_fits(),_fits(True),_fits(True)][i]
    if bid=='B08':return [_fits(),_fits(True),_risk(2)][i]
    if bid=='B09':return [_risk(2),_encoder(),_sample(True)][i]
    return [_risk(i),_sample(True),_encoder()][i]

def _descent(scene,bid):
    scene.camera.background_color=BG
    c=Clock(scene,bid);d=DIAGRAMS[bid]
    sx=P(1.0,.31)
    def point(x,y):return [x*sx,y,0]
    axes=VGroup(_arrow(point(-5.4,-1.9),point(5.5,-1.9),buff=0,width=2),_arrow(point(-5.4,-1.9),point(-5.4,2.2),buff=0,width=2))
    title=_title(P('Then error can fall again','Error can fall again'),size=30)
    if PORTRAIT:_fit(title,3.65)
    ylab=_fit(_t('prediction error',size=P(20,17)),P(2.4,1.55)).move_to(point(P(-3.9,-2.9),2.5))
    xlab=_fit(_t('model capacity',size=P(20,18)),P(4,3.1)).move_to([0,-2.35,0])
    threshold=DashedLine(point(0,-1.9),point(0,2.15),color=SOFT,stroke_width=1.8)
    thlab=_fit(_t('interpolation\nthreshold',size=P(18,16),color=SOFT),P(2,1.2)).move_to(point(P(1.7,3.5),1.25))
    first=VMobject(color=TEAL,stroke_width=3.5).set_points_as_corners([point(-5,1.7),point(-3,.2),point(-1.5,.9),point(0,2)])
    second=VMobject(color=TEAL,stroke_width=3.5).set_points_as_corners([point(0,2),point(1,.8),point(3,-.8),point(5,-1.2)])
    train=VMobject(color=SLATE,stroke_width=3).set_points_as_corners([point(-5,1.4),point(-3,-.4),point(0,-1.9),point(5,-1.9)])
    testlab=_fit(_t('test error',size=P(21,17),color=TEAL,weight='BOLD'),P(2,1.3)).move_to(point(3.7,1.9))
    trainlab=_fit(_t('zero training error',size=P(20,16),color=SLATE),P(2.6,1.7)).move_to(point(3,-1.6))
    foot=d['source'].replace(' · ','\n',2) if PORTRAIT else d['source']
    footer=_fit(_cite(foot,size=15),2*XS-.16).to_edge(DOWN,buff=.64)
    c.cue(ANCHORS[bid][0],Write(title),Create(axes),Create(threshold),Create(first),FadeIn(ylab),FadeIn(xlab),FadeIn(thlab),FadeIn(testlab),FadeIn(footer),rt=.25)
    c.cue(ANCHORS[bid][1],Create(train),FadeIn(trainlab),rt=.6)
    c.cue(ANCHORS[bid][2],Create(second),rt=.6)
    c.finish()

def _explain(scene,bid):
    if bid=='B05' and 'bigger-gets' in str(REEL):
        _descent(scene,bid)
        return
    scene.camera.background_color=BG
    c=Clock(scene,bid);d=DIAGRAMS[bid]
    title_text=d['title']
    if PORTRAIT and bid=='B10' and 'two-views' in str(REEL):title_text='Supervision from views'
    if PORTRAIT and 'bigger-gets' in str(REEL):
        title_text={'B01':'Training versus testing','B02':'The familiar curve','B03':'Beyond the first rise','B04':'Interpolation point','B06':'A digit experiment','B07':'More fits, more choice','B08':'Fitting rules matter','B09':'A conditional pattern','B10':'Where does it sit?'}.get(bid,title_text)
    if PORTRAIT:title_text='\n'.join(textwrap.wrap(title_text,23))
    title=_title(title_text,size=30)
    if PORTRAIT:_fit(title,3.65)
    foot=d['source']
    if PORTRAIT:foot=foot.replace(' · ','\n',2)
    footer=_fit(_cite(foot,size=15),2*XS-.16).to_edge(DOWN,buff=.64)
    positions=P([[-4.15,0,0],[0,0,0],[4.15,0,0]],[[0,1.85,0],[0,0,0],[0,-1.85,0]])
    frames=VGroup(*[_card(P(3.65,3.72),P(3.8,1.53),stroke=SLATE,width=1.8).move_to(p) for p in positions])
    groups=[]
    for i,label in enumerate(d['labels']):
        icon=_symbol(bid,i)
        _fit(icon,P(2.7,1.12))
        if PORTRAIT and icon.height>.95:icon.scale_to_fit_height(.95)
        icon.move_to(frames[i].get_center()+P(UP*.55,LEFT*1.12))
        label='\n'.join(textwrap.wrap(label,P(19,17)))
        caption=_fit(_t(label,size=P(25,19),color=SLATE,weight='BOLD',lead=1.05),P(3.15,2.1))
        caption.move_to(frames[i].get_center()+P(DOWN*1,RIGHT*.67))
        groups.append(VGroup(icon,caption))
    arrows=[_arrow(frames[i].get_bottom() if PORTRAIT else frames[i].get_right(),frames[i+1].get_top() if PORTRAIT else frames[i+1].get_left(),buff=.05,width=2) for i in range(2)]
    c.cue(ANCHORS[bid][0],Write(title),Create(frames),FadeIn(footer),FadeIn(groups[0]),rt=.25)
    c.cue(ANCHORS[bid][1],GrowArrow(arrows[0]),FadeIn(groups[1]),rt=.6)
    c.cue(ANCHORS[bid][2],GrowArrow(arrows[1]),FadeIn(groups[2]),rt=.6)
    c.finish()

DIAGRAMS = {'B01': {'title': 'Training is not the final test', 'labels': ['training examples', 'fit familiar data', 'test unseen data'], 'source': 'Belkin et al. · PNAS 2019 · PDF pp. 1–2 · illustrative'}, 'B02': {'title': 'The familiar curve', 'labels': ['underfit', 'better fit', 'overfit'], 'source': 'Belkin et al. · PNAS 2019 · PDF pp. 1–2 · illustrative'}, 'B03': {'title': 'Look beyond the first rise', 'labels': ['extend capacity range', 'fit training exactly', 'look beyond peak'], 'source': 'Belkin et al. · PNAS 2019 · PDF p. 2 · illustrative'}, 'B04': {'title': 'The interpolation threshold', 'labels': ['interpolation threshold', 'high test error', 'training is not testing'], 'source': 'Belkin et al. · PNAS 2019 · PDF pp. 2–3 · illustrative'}, 'B05': {'title': 'Then error can fall again', 'labels': ['beyond threshold', 'zero training error', 'second descent'], 'source': 'Belkin et al. · PNAS 2019 · PDF pp. 2–3 · illustrative'}, 'B06': {'title': 'An experiment with digit images', 'labels': ['MNIST digit task', 'fit output weights', 'vary feature count'], 'source': 'Belkin et al. · PNAS 2019 · PDF pp. 2–3 · illustrative'}, 'B07': {'title': 'More choices, simpler fits', 'labels': ['many exact fits', 'minimum norm choice', 'smoother solution'], 'source': 'Belkin et al. · PNAS 2019 · PDF pp. 2–3 · illustrative'}, 'B08': {'title': 'The fitting rule matters', 'labels': ['model capacity', 'selection rule', 'proposed mechanism'], 'source': 'Belkin et al. · PNAS 2019 · PDF pp. 2–3 and 5 · illustrative'}, 'B09': {'title': 'A pattern, not a guarantee', 'labels': ['not universal', 'optimization and regularization', 'setup matters'], 'source': 'Belkin et al. · PNAS 2019 · PDF pp. 4–5 · illustrative'}, 'B10': {'title': 'Ask where the model sits', 'labels': ['capacity relative to threshold', 'test performance', 'fitting procedure'], 'source': 'Belkin et al. · PNAS 2019 · PDF pp. 2 and 4–5 · illustrative'}}
ANCHORS = {'B01': ['Begin with', 'Training error', 'Test error'], 'B02': ['Start with', 'Increasing its', 'classical picture'], 'B03': ['The researchers', 'capacity grows', 'not necessarily'], 'B04': ['That boundary', 'Near it', 'Perfect training'], 'B05': ['Increase capacity', 'Training error', 'second downward'], 'B06': ['One experiment', 'output coefficients', 'Increasing the number'], 'B07': ['Beyond the', 'researchers favor', 'larger choice'], 'B08': ['Capacity is', 'Which fitting', 'paper proposes'], 'B09': ['The curve', 'Optimization problems', 'Different datasets'], 'B10': ['When comparing', 'Check unseen-data', 'parameter count alone']}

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
        _outro(Clock(self,"B11"),['When Bigger Gets', 'Better Again'],'the double-descent risk curve')
