"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-learning-without-forgetting ("Learning Something New, Forgetting Something Old").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-learning-without-forgetting/vertical")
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


"""Original diagrams; compact icons are schematic, never counts of benchmark weights."""
import numpy as np

def _foot(text):
    if PORTRAIT:text=text.replace(' · ','\n',2)
    return _fit(_cite(text,size=15),2*XS-0.12).to_edge(DOWN,buff=0.64)

def _network(mode='dense',color=SLATE):
    pts=[np.array([x,y,0]) for x,ys in [(-0.65,[-0.4,0.4]),(0,[-0.5,0,0.5]),(0.65,[-0.4,0.4])] for y in ys]
    pairs=[(a,b) for a in pts for b in pts if 0.6<b[0]-a[0]<0.7]
    keep={0,2,5,7,9}
    lines=[]
    for j,(a,b) in enumerate(pairs):
        if mode=='sparse' and j not in keep:continue
        col=CRIMSON if mode=='prune' and j not in keep else color
        lines.append(Line(a,b,color=col,stroke_width=2.4 if j in keep else 1.3))
    return VGroup(*lines,*[Dot(p,radius=0.065,color=color) for p in pts])

def _spring(stiff=False,loose=False,color=SLATE):
    n=13 if stiff else 7
    end=0.8 if loose else 0.55
    pts=[[-0.7,0,0],[-0.55,0,0]]+[[x,0.16*(-1)**j,0] for j,x in enumerate(np.linspace(-0.48,end-0.18,n))]+[[end,0,0]]
    return VGroup(Line([-0.7,-0.35,0],[-0.7,0.35,0],color=SOFT,stroke_width=3),
        VMobject(color=color,stroke_width=3 if stiff else 2).set_points_as_corners(pts),
        Dot([end,0,0],radius=0.09,color=color))

def _icon(kind,color):
    if kind in ('dense','trained','sparse','prune','fraction'):
        return _network('sparse' if kind in ('sparse','fraction') else 'prune' if kind=='prune' else 'dense',color)
    if kind in ('archive','reset','shuffle'):
        vals=[0.3,-0.2,0.8] if kind!='shuffle' else [-0.6,0.7,0.1]
        g=VGroup()
        for i,v in enumerate(vals):
            x=-0.55+i*0.55
            g.add(Rectangle(width=0.43,height=0.85,color=color,stroke_width=2).move_to([x,0,0]),
                Line([x,-0.25,0],[x,0.1+0.2*v,0],color=color,stroke_width=4))
        if kind=='reset':g.add(Arrow([0.65,-0.65,0],[-0.65,-0.65,0],buff=0,color=TEAL,stroke_width=2))
        return g
    if kind in ('match','both'):
        a=_node('A',0.58,0.65,stroke=TEAL,size=22)
        b=_node('B' if kind=='both' else 'A',0.58,0.65,stroke=TEAL,size=22)
        g=VGroup(a,b).arrange(RIGHT,buff=0.4)
        if kind=='match':
            g.add(Line([-0.12,0.07,0],[0.12,0.07,0],color=color,stroke_width=2),Line([-0.12,-0.07,0],[0.12,-0.07,0],color=color,stroke_width=2))
        else:g.add(_tick(s=0.23).shift(DOWN*0.65))
        return g
    if kind=='steps':
        return VGroup(*[Line([-0.7+i*0.35,-0.35+i*0.2,0],[-0.35+i*0.35,-0.35+i*0.2,0],color=color,stroke_width=3) for i in range(4)],
                      *[Line([-0.35+i*0.35,-0.35+i*0.2,0],[-0.35+i*0.35,-0.15+i*0.2,0],color=color,stroke_width=3) for i in range(3)])
    if kind=='digit':
        pts=[[-0.4,0.45,0],[0.4,0.45,0],[0.4,0.05,0],[-0.4,-0.05,0],[-0.4,-0.45,0],[0.4,-0.45,0]]
        return VGroup(Rectangle(width=1.2,height=1.3,color=SOFT,stroke_width=1.5),VMobject(color=color,stroke_width=5).set_points_as_corners(pts))
    if kind=='pixels':
        return VGroup(*[Square(side_length=0.22,color=color,stroke_width=1.6,fill_color=color,fill_opacity=0.7 if j in (1,4,6,11,14) else 0) for j in range(16)]).arrange_in_grid(rows=4,buff=0.06)
    if kind in ('cross','broken','closed'):
        g=VGroup(Rectangle(width=1.2,height=0.85,color=color,stroke_width=2),_xmark(s=0.5,color=CRIMSON))
        if kind=='broken':g.add(Line([-0.7,-0.65,0],[-0.2,-0.45,0],color=CRIMSON),Line([0.2,-0.55,0],[0.7,-0.7,0],color=CRIMSON))
        return g
    if kind in ('taskA','taskB'):
        return VGroup(_node('A' if kind=='taskA' else 'B',0.7,0.8,stroke=color,size=28),_network('sparse',color).scale(0.38).shift(RIGHT*0.85)).shift(LEFT*0.2)
    if kind=='pull':
        return VGroup(Dot([0,0,0],radius=0.1,color=SLATE),Arrow([-0.1,0.1,0],[-0.7,0.45,0],color=TEAL,buff=0.06),Arrow([0.1,-0.1,0],[0.7,-0.45,0],color=CRIMSON,buff=0.06))
    if kind=='decline':
        return VGroup(Line([-0.7,-0.4,0],[-0.7,0.5,0],color=SOFT),Line([-0.7,-0.4,0],[0.7,-0.4,0],color=SOFT),VMobject(color=CRIMSON,stroke_width=3).set_points_as_corners([[-0.6,0.4,0],[-0.2,0.2,0],[0.2,-0.2,0],[0.6,-0.3,0]]))
    if kind in ('spring','stiff','loose','anchor'):
        return _spring(stiff=kind=='stiff',loose=kind=='loose',color=color)
    if kind in ('importance','locked'):
        g=VGroup(*[_spring(stiff=kind=='locked' or i==0,color=TEAL if i==0 else SLATE).scale(0.7).shift(UP*(0.35-i*0.7)) for i in range(2)])
        return g
    if kind=='question':return _magnifier(1.3,color=color)
    if kind=='loop':return VGroup(Arc(radius=0.5,start_angle=0.2,angle=5.4,color=color,stroke_width=3),Triangle(color=TEAL,fill_opacity=1).scale(0.1).move_to([0.5,0.1,0]))
    if kind=='chip':
        return VGroup(Square(side_length=0.8,color=color,stroke_width=2.5),*[Line([x,y,0],[x,y*0.68,0],color=color,stroke_width=2) for x in (-0.25,0,0.25) for y in (-0.6,0.6)])
    raise ValueError(kind)

def _explain(scene,bid):
    scene.camera.background_color=BG
    c=Clock(scene,bid);d=DIAGRAMS[bid]
    title=_title(d['title'],size=31);footer=_foot(d['source'])
    if PORTRAIT and d.get('portrait_title_width'):
        _fit(title,d['portrait_title_width'])
    w,h=P(3.65,3.72),P(3.8,1.53)
    centers=P([[-4.15,0,0],[0,0,0],[4.15,0,0]],[[0,1.85,0],[0,0,0],[0,-1.85,0]])
    frames=VGroup(*[_card(w,h,stroke=SLATE,width=1.8).move_to(p) for p in centers])
    arrows=VGroup(*[_arrow(frames[i].get_bottom() if PORTRAIT else frames[i].get_right(),frames[i+1].get_top() if PORTRAIT else frames[i+1].get_left(),buff=0.05,width=2) for i in range(2)])
    groups=[]
    for i,(kind,label,col) in enumerate(d['panels']):
        color=globals()[col];icon=_icon(kind,color)
        _fit(icon,P(2.7,1.15))
        if PORTRAIT and icon.height>0.95:icon.scale_to_fit_height(0.95)
        label=_fit(_t(label,size=P(25,19),color=color,weight='BOLD',lead=1.05),P(3.15,2.1))
        icon.move_to(frames[i].get_center()+P(UP*0.55,LEFT*1.12))
        label.move_to(frames[i].get_center()+P(DOWN*1.0,RIGHT*0.67))
        groups.append(VGroup(icon,label))
    c.cue(ANCHORS[bid][0],Write(title),Create(frames),FadeIn(footer),FadeIn(groups[0]),rt=0.65)
    c.cue(ANCHORS[bid][1],GrowArrow(arrows[0]),FadeIn(groups[1]),rt=0.65)
    c.cue(ANCHORS[bid][2],GrowArrow(arrows[1]),FadeIn(groups[2]),rt=0.65)
    c.finish()

def _long_outro(c):
    # The full long title gets four readable portrait lines, never a cropped title.
    eyebrow=_t('HUMANITARIANS AI',size=19,color=TEAL,weight='BOLD').move_to(UP*2.6)
    anchors=VGroup(*[Dot([sx*(XS-0.15),sy*3.28,0],radius=0.022,color=GHOST) for sx in (-1,1) for sy in (-1,1)])
    c.hold(FadeIn(anchors),FadeIn(eyebrow),rt=0.6)
    strings=P(['Learning Something New,','Forgetting Something Old'],['Learning','Something New,','Forgetting','Something Old'])
    lines=[_fit(_t(s,size=P(39,34),weight='BOLD'),2*XS-0.3) for s in strings]
    dot=_t('.',size=P(39,34),color=CRIMSON,weight='BOLD').next_to(lines[-1],RIGHT,buff=0.03).align_to(lines[-1],DOWN)
    head=VGroup(*lines[:-1],VGroup(lines[-1],dot)).arrange(DOWN,buff=0.12).move_to(UP*P(1.15,0.9))
    sub=_fit(_cite('protecting earlier learning',size=20),2*XS-0.2).next_to(head,DOWN,buff=0.3)
    c.hold(FadeIn(head),FadeIn(sub),rt=1.0)
    rule=Line(LEFT*P(1.6,1.1),RIGHT*P(1.6,1.1),color=CRIMSON,stroke_width=2.6).move_to(DOWN*1.1)
    c.hold(Create(rule),rt=0.6)
    c.hold(FadeIn(_t('@HumanitariansAI',size=32).move_to(DOWN*1.9)),FadeIn(_cite('Narration: AI voice (Kokoro am_onyx)').move_to(DOWN*2.7)),rt=0.7)
    c.finish()

DIAGRAMS = {'B01': {'title': 'The same weights serve both tasks', 'panels': [('taskA', 'learn task A', 'TEAL'), ('pull', 'task B changes\nshared weights', 'CRIMSON'), ('broken', 'old skill\ncan deteriorate', 'CRIMSON')], 'source': 'Kirkpatrick et al. · 2017 manuscript · p. 1 · illustrative', 'portrait_title_width': None}, 'B02': {'title': 'One task after another', 'panels': [('taskA', 'train on A', 'TEAL'), ('taskB', 'then train\non B', 'SLATE'), ('closed', 'earlier training\ndata unavailable', 'CRIMSON')], 'source': 'Kirkpatrick et al. · 2017 manuscript · §2.1 p. 3 · illustrative', 'portrait_title_width': None}, 'B03': {'title': 'A changed pixel arrangement', 'panels': [('digit', 'MNIST\nhandwritten digits', 'SLATE'), ('pixels', 'fixed pixel\npermutation per task', 'SLATE'), ('digit', 'same digit label\nchanged arrangement', 'TEAL')], 'source': 'Kirkpatrick et al. · 2017 manuscript · §2.1 p. 3; Fig. 2 · illustrative', 'portrait_title_width': None}, 'B04': {'title': 'Catastrophic forgetting', 'panels': [('taskB', 'new task\nimproves', 'TEAL'), ('decline', 'old tasks\ndeteriorate', 'CRIMSON'), ('broken', 'learning is not\nretention', 'CRIMSON')], 'source': 'Kirkpatrick et al. · 2017 manuscript · pp. 3–4 · Fig. 2A · illustrative', 'portrait_title_width': None}, 'B05': {'title': 'Estimate what matters', 'panels': [('importance', 'estimate weight\nimportance', 'TEAL'), ('spring', 'penalize changes\nto important weights', 'SLATE'), ('anchor', 'stay near\nold values', 'TEAL')], 'source': 'Kirkpatrick et al. · 2017 manuscript · §2 pp. 2–3 · illustrative', 'portrait_title_width': None}, 'B06': {'title': 'Think of unequal springs', 'panels': [('spring', 'springs anchor\nold settings', 'SLATE'), ('stiff', 'strong protection\nwhere important', 'TEAL'), ('loose', 'more freedom\nelsewhere', 'SLATE')], 'source': 'Kirkpatrick et al. · 2017 manuscript · p. 2 · spring analogy · illustrative', 'portrait_title_width': None}, 'B07': {'title': 'Equal protection has a cost', 'panels': [('locked', 'equal protection\nfor every weight', 'SLATE'), ('taskA', 'old task\nprotected', 'TEAL'), ('closed', 'new learning\nrestricted', 'CRIMSON')], 'source': 'Kirkpatrick et al. · 2017 manuscript · pp. 3–4 · Figs. 1–2A · illustrative', 'portrait_title_width': 3.65}, 'B08': {'title': 'Balance in this test', 'panels': [('importance', 'selective\nprotection', 'TEAL'), ('both', 'retain A\nand learn B', 'TEAL'), ('taskB', 'this experiment\nand its setup', 'SLATE')], 'source': 'Kirkpatrick et al. · 2017 manuscript · pp. 3–4 · Fig. 2 · illustrative', 'portrait_title_width': 3.65}, 'B09': {'title': 'Importance is an approximation', 'panels': [('importance', 'estimated\nimportance', 'SLATE'), ('question', 'approximation\nhas limits', 'CRIMSON'), ('closed', 'no unlimited\nmemory guarantee', 'CRIMSON')], 'source': 'Kirkpatrick et al. · 2017 manuscript · pp. 6–7 · discussion · illustrative', 'portrait_title_width': None}, 'B10': {'title': 'Measure learning and retention', 'panels': [('both', 'check new learning\nand old skills', 'SLATE'), ('stiff', 'protect important\nold weights', 'TEAL'), ('loose', 'leave room\nfor new learning', 'TEAL')], 'source': 'Kirkpatrick et al. · 2017 manuscript · pp. 6–7 · editorial summary · illustrative', 'portrait_title_width': None}}
ANCHORS = {'B01': ['Picture a', 'Training on', 'damaging the'], 'B02': ['Sequential learning', 'then moved', 'no longer'], 'B03': ['Their digit', 'fixed shuffle', 'label stayed'], 'B04': ['With ordinary', 'earlier skills', 'catastrophic forgetting'], 'B05': ['Their method', 'adds a penalty', 'earlier values'], 'B06': ['Think of', 'stiffer springs', 'move more freely'], 'B07': ['Protecting every', 'uniform constraint', 'new task difficult'], 'B08': ['Selective protection', 'retained earlier', 'depends on'], 'B09': ['The importance', 'uncertainty approximation', 'does not guarantee'], 'B10': ['When a model', 'selective protection', 'free to learn']}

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
        _long_outro(Clock(self, "B11"))
