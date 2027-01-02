"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-residual-shortcut ("The Shortcut That Helps").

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
REEL = Path(r"C:/Users/vikhy/Claude/hai-render-work/2026-12-15/youtube/hai-residual-shortcut/vertical")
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

def _grid(n=4,w=1.3,h=1.1,color=SLATE):
    g=VGroup(Rectangle(width=w,height=h,color=color,stroke_width=2.4))
    for j in range(1,n):
        g.add(Line([-w/2+j*w/n,-h/2,0],[-w/2+j*w/n,h/2,0],color=color,stroke_width=1.1),Line([-w/2,-h/2+j*h/n,0],[w/2,-h/2+j*h/n,0],color=color,stroke_width=1.1))
    return g

def _chip():
    b=Square(side_length=.85,color=SLATE,stroke_width=2.2)
    pins=VGroup(*[Line([s*.59,y,0],[s*.43,y,0],color=SLATE,stroke_width=2) for s in (-1,1) for y in (-.25,0,.25)])
    return VGroup(b,pins,_grid(3,.4,.4,TEAL))

def _stack(n=4):
    return VGroup(*[Rectangle(width=.85,height=.18,color=SLATE,stroke_width=2).shift(UP*(j-(n-1)/2)*.29) for j in range(n)])

def _tile():
    base=_grid(5,1.3,1.3)
    small=_grid(2,.52,.52,TEAL).move_to(base.get_corner(UL)+RIGHT*.26+DOWN*.26)
    return VGroup(base,small)

def _traffic():
    left=_grid(3,.55,.85).shift(LEFT*.65);right=_chip().scale(.55).shift(RIGHT*.65)
    a=_arrow([-.3,.2,0],[.29,.2,0],buff=0)
    b=_arrow([.29,-.2,0],[-.3,-.2,0],buff=0,color=CRIMSON)
    return VGroup(left,right,a,b)

def _positions():
    dots=VGroup(*[Dot([x,0,0],radius=.08,color=TEAL) for x in (-.65,0,.65)])
    lines=VGroup(Line([-.65,-.2,0],[.65,-.2,0],color=SLATE,stroke_width=2),Line([0,-.2,0],[0,.4,0],color=SLATE,stroke_width=2))
    return VGroup(dots,lines)

def _stats():
    boxes=VGroup(*[_grid(2,.4,.5,TEAL).shift(RIGHT*x) for x in (-.6,0,.6)])
    return VGroup(boxes,Line([-.8,-.5,0],[.8,-.5,0],color=TEAL,stroke_width=3))

def _check():return VGroup(_page(.8,1),_tick(s=.6).shift(RIGHT*.3))

def _loop():
    return VGroup(Arc(radius=.55,start_angle=.3,angle=PI*1.65,color=TEAL,stroke_width=3),_grid(2,.45,.45))

def _overfit():
    return VGroup(_stack(6).shift(LEFT*.4),_xmark(s=.6).shift(RIGHT*.5))

def _projection():
    a=_grid(2,.35,.7).shift(LEFT*.65);b=_grid(3,.55,.95,TEAL).shift(RIGHT*.65)
    return VGroup(a,b,_arrow([-.35,0,0],[.3,0,0],buff=.02))

def _attention_grid(n=4,w=1.3,h=1.1):
    g=_grid(n,w,h)
    marks=VGroup(*[Dot([-w/2+(j+.5)*w/n,h/2+.13,0],radius=.035,color=TEAL) for j in range(n)],*[Dot([-w/2-.13,-h/2+(j+.5)*h/n,0],radius=.035,color=TEAL) for j in range(n)])
    return VGroup(g,marks)

def _image_fit():
    return VGroup(_grid(6,1.1,1.1),_tick(s=.45).shift(RIGHT*.95))

def _symbol(kind,i):
    choices={
      'attention':[_positions,_grid,_stats],
      'grid':[_positions,_attention_grid,lambda:_attention_grid(7,1.5,1.5)],
      'hierarchy':[lambda:_grid(4,1.4,.95),_chip,_tile],
      'traffic':[_grid,_traffic,lambda:VGroup(_traffic(),_xmark(s=.4).shift(DOWN*.65))],
      'tiles':[_tile,lambda:VGroup(_chip().scale(.8),_grid(2,.3,.3,TEAL)),lambda:VGroup(_grid(5),_tick(s=.6).shift(DR*.4))],
      'normalize':[_stats,lambda:VGroup(_tile().scale(.6).shift(LEFT*.5),_tile().scale(.6).shift(RIGHT*.5)),_grid],
      'recompute':[_loop,_traffic,_check],
      'limits':[_grid,_chip,lambda:VGroup(_grid(),_xmark(s=.6).shift(DR*.4))],
      'takeaway':[_traffic,_tile,_check],
      'layers':[lambda:_stack(2),lambda:_stack(4),lambda:_stack(6)],
      'degradation':[lambda:_stack(3),_overfit,_check],
      'projection':[_grid,_projection,lambda:VGroup(_projection(),_grid(2,.35,.35,TEAL).shift(DOWN*.7))],
      'generalize':[lambda:MathTex(r'y=x+F(x)',color=INK,font_size=46),_overfit,_image_fit]
    }
    return choices[kind][i]()

def _cards(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    title=_title(d['short'] if PORTRAIT else d['title'],size=30);footer=_foot(d['source'])
    cw,ch=P(3.65,3.72),P(3.8,1.53)
    positions=P([[-4.15,0,0],[0,0,0],[4.15,0,0]],[[0,1.85,0],[0,0,0],[0,-1.85,0]])
    eq=None
    if d['kind']=='grid':
        if PORTRAIT:ch=1.4;positions=[[0,1.7,0],[0,0,0],[0,-1.7,0]]
        eq=MathTex(r'N\times N=N^2',color=INK,font_size=P(46,32)).move_to(UP*P(2.35,2.75))
    frames=VGroup(*[_card(cw,ch,stroke=SLATE,width=1.8).move_to(p) for p in positions])
    groups=[]
    for i,label in enumerate(d['labels']):
        if d['kind']=='grid' and i==0:label='N positions in sequence'
        icon=_symbol(d['kind'],i);_fit(icon,P(2.2,1.0))
        if icon.height>P(1.1,.83):icon.scale_to_fit_height(P(1.1,.83))
        if not PORTRAIT and d['kind'] in ('grid','generalize'):
            icon.scale_to_fit_height(1.55)
            if icon.width>2.6:icon.scale_to_fit_width(2.6)
        icon.move_to(frames[i].get_center()+(LEFT*1.14 if PORTRAIT else UP*.55))
        caption=_fit(_t('\n'.join(textwrap.wrap(label,P(19,17))),size=P(24,19),color=SLATE,weight='BOLD',lead=1.05),P(3.0,2.1))
        caption.move_to(frames[i].get_center()+(RIGHT*.65 if PORTRAIT else DOWN*1))
        groups.append(VGroup(icon,caption))
    first=[Write(title),Create(frames),FadeIn(footer),FadeIn(groups[0])]
    if eq is not None:first.append(FadeIn(eq))
    c.cue(ANCHORS[bid][0],*first,rt=.25)
    for i in range(1,3):
        a=_arrow(frames[i-1].get_bottom() if PORTRAIT else frames[i-1].get_right(),frames[i].get_top() if PORTRAIT else frames[i].get_left(),buff=.05)
        c.cue(ANCHORS[bid][i],GrowArrow(a),FadeIn(groups[i]),rt=.5)
    c.finish()

def _residual(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid];kind=d['kind']
    title=_title(d['short'] if PORTRAIT else d['title'],size=30);footer=_foot(d['source'])
    frame=_card(P(11.8,3.72),P(5.35,5.1),stroke=SLATE).shift(DOWN*.08)
    inp=_node('input x',P(1.7,1.65),.6,stroke=TEAL,size=22).move_to(P([-4.5,.2,0],[0,1.6,0]))
    branch=_node('zero\ncorrection' if kind=='zero' else 'F(x)',P(2.3,1.65),P(1.05,.8) if kind=='zero' else .8,stroke=SLATE,size=P(24,17) if kind=='zero' else 24).move_to(P([0,-.75,0],[-.65,-.05,0]))
    plus=Circle(radius=.22,color=SLATE,stroke_width=2).move_to(P([3,.2,0],[0,-1.6,0]))
    pl=_t('+',size=28,color=SLATE).move_to(plus)
    output=_t('sum before\nactivation' if kind=='resmath' and PORTRAIT else 'sum y',size=P(22,17) if kind=='resmath' else 22,color=TEAL,weight='BOLD').move_to(P([4.65,.2,0],[0,-2.15 if kind=='resmath' else -2.3,0]))
    if PORTRAIT:
        identity=VMobject(color=TEAL,stroke_width=3).set_points_as_corners([inp.get_right(),[1.43,1.6,0],[1.43,-1.6,0],plus.get_right()])
        into=VMobject(color=SLATE,stroke_width=2.5).set_points_as_corners([inp.get_bottom(),[0,.95,0],[-.65,.95,0],branch.get_top()])
        out=VMobject(color=SLATE,stroke_width=2.5).set_points_as_corners([branch.get_bottom(),[-.65,-.95,0],[0,-.95,0],plus.get_top()])
        il=_t('identity\nroute',size=18,color=TEAL).move_to([.8,.65,0])
        oa=_arrow(plus.get_bottom(),output.get_top(),buff=.04,color=TEAL)
    else:
        identity=VMobject(color=TEAL,stroke_width=3).set_points_as_corners([inp.get_top(),[-4.5,1.6,0],[3,1.6,0],plus.get_top()])
        into=_arrow(inp.get_right(),branch.get_left(),buff=.08)
        out=_arrow(branch.get_right(),plus.get_left(),buff=.08)
        il=_t('identity route: x',size=24,color=TEAL).move_to([-.6,1.95,0])
        oa=_arrow(plus.get_right(),output.get_left(),buff=.08,color=TEAL)
    allparts=VGroup(inp,branch,plus,pl,output,identity,into,out,il,oa)
    eq=None
    if kind=='resmath':
        allparts.shift(DOWN*.25)
        eq=MathTex(r'y=x+F(x)',color=INK,font_size=P(60,42)).move_to(UP*2.05)
    first=[Write(title),Create(frame),FadeIn(footer),FadeIn(inp),Create(identity)]
    if kind!='resmath':first.append(FadeIn(il))
    if eq is not None:first.append(FadeIn(eq))
    if kind=='training':first.extend([Create(into),FadeIn(branch),Create(out)])
    if kind=='zero':first.extend([Create(plus),FadeIn(pl),GrowArrow(oa),FadeIn(output)])
    c.cue(ANCHORS[bid][0],*first,rt=.25)
    if kind=='training':
        underline=Line(il.get_bottom()+DOWN*P(.04,.15)+LEFT*.28,il.get_bottom()+DOWN*P(.04,.15)+RIGHT*.28,color=TEAL,stroke_width=3)
        c.cue(ANCHORS[bid][1],Create(underline),rt=.5)
    else:c.cue(ANCHORS[bid][1],Create(into),FadeIn(branch),Create(out),rt=.5)
    last=[] if kind=='zero' else [Create(plus),FadeIn(pl),GrowArrow(oa),FadeIn(output)]
    if kind=='resmath' and not PORTRAIT:
        note=_t('before activation',size=21,color=SOFT).move_to([0,-2.05,0]);last.append(FadeIn(note))
    if kind=='zero':
        cross=_xmark(s=.3).move_to(P([4.8,-1.5,0],[1.3,-2.3,0]));last.append(Create(cross))
    if kind=='restakeaway':last.append(Create(_tick(s=.4).move_to(P([4.8,-1.3,0],[1,-2.3,0]))))
    c.cue(ANCHORS[bid][2],*last,rt=.5)
    c.finish()

def _benchmark(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid];flash=d['kind']=='flashbench'
    title=_title(d['short'] if PORTRAIT else d['title'],size=30);footer=_foot(d['source']);frame=_card(P(11.8,3.72),5.25,stroke=SLATE)
    context=P('BERT-large · Wikipedia masked-language modeling\n8 NVIDIA A100 GPUs · 512-token sequences','BERT-large · Wikipedia\n8 A100 GPUs · 512 tokens') if flash else P('34 layers · ImageNet validation\nOption A: identity + zero-padding · same parameters','34 layers · ImageNet validation\nOption A: identity + zero-padding\nSame parameter count')
    header=_fit(_t(context,size=P(24,18),color=SLATE,weight='BOLD'),P(10.7,3.35)).move_to(UP*1.85)
    values=[20.0,17.4] if flash else [28.54,25.03]
    labels=['NVIDIA MLPerf 1.1','FlashAttention'] if flash else ['Plain','ResNet option A']
    x0=P(-4.9,-1.5);maxw=P(8.7,2.8);scale=maxw/(22 if flash else 31)
    bars=[];texts=[]
    for i,(value,name) in enumerate(zip(values,labels)):
        yy=.55-i*1.35
        bar=_bar(x0,yy,value*scale,.35,SLATE if i==0 else TEAL)
        display=(f'{value:.1f} min' if flash else f'{value:.2f}%')
        lab=_fit(_t(name+' · '+display,size=P(26,19),color=SLATE if i==0 else TEAL,weight='BOLD'),P(10,3.1)).next_to(bar,UP,buff=.12).align_to(bar,LEFT)
        bars.append(bar);texts.append(lab)
    note=('Means over 10 runs\nTarget masked-word accuracy: 72.0%' if flash else '10-crop testing\nLower error is better')
    note=_fit(_t(note,size=P(23,18),color=SOFT),P(9.8,3.3)).move_to(DOWN*2.05)
    c.cue(ANCHORS[bid][0],Write(title),Create(frame),FadeIn(header),FadeIn(footer),rt=.25)
    c.cue(ANCHORS[bid][1],GrowFromEdge(bars[0],LEFT),FadeIn(texts[0]),rt=.5)
    c.cue(ANCHORS[bid][2],GrowFromEdge(bars[1],LEFT),FadeIn(texts[1]),rt=.5)
    c.cue(ANCHORS[bid][3],FadeIn(note),rt=.5)
    c.finish()

def _explain(scene,bid):
    kind=DIAGRAMS[bid]['kind']
    if kind in ('flashbench','resbench'):_benchmark(scene,bid)
    elif kind in ('residual','resmath','zero','training','restakeaway'):_residual(scene,bid)
    else:_cards(scene,bid)

DIAGRAMS = {'B01': {'title': 'Layers transform information', 'short': 'Layers transform', 'labels': ['input representation', 'learned transformations', 'a deeper chain to optimize'], 'source': 'He et al., CVPR 2016 · pp. 770–773 · illustrative', 'kind': 'layers'}, 'B02': {'title': 'More layers can train worse', 'short': 'Training gets harder', 'labels': ['ImageNet: shallower plain net', 'deeper plain net: harder training', 'optimization, not just overfitting'], 'source': 'He et al., CVPR 2016 · p. 774 Fig. 4 · illustrative', 'kind': 'degradation'}, 'B03': {'title': 'Preserve a direct route', 'short': 'Keep an input route', 'labels': ['input x follows identity route', 'learned branch produces F(x)', 'add input and correction'], 'source': 'He et al., CVPR 2016 · pp. 771–772 · illustrative', 'kind': 'residual'}, 'B04': {'title': 'The residual sum', 'short': 'The residual sum', 'labels': ['y = x + F(x)', 'F(x): learned correction', 'sum before activation'], 'source': 'He et al., CVPR 2016 · p. 772 Eq. 1 · illustrative', 'kind': 'resmath'}, 'B05': {'title': 'A small change can be enough', 'short': 'Learn the change', 'labels': ['preserved input route', 'zero correction: unchanged sum', 'learning adjustment may be easier'], 'source': 'He et al., CVPR 2016 · p. 772 §3.1 · illustrative', 'kind': 'zero'}, 'B06': {'title': 'The learned branch still trains', 'short': 'The branch trains', 'labels': ['learned residual branch trains', 'identity path adds no weights', 'end-to-end training remains'], 'source': 'He et al., CVPR 2016 · pp. 771–772 · illustrative', 'kind': 'training'}, 'B07': {'title': 'The shapes must match', 'short': 'Match the shapes', 'labels': ['equal shapes for addition', 'projection can match shapes', 'projection adds learned weights'], 'source': 'He et al., CVPR 2016 · pp. 772–773 · illustrative', 'kind': 'projection'}, 'B08': {'title': 'A controlled comparison', 'short': 'Compare errors', 'labels': ['34 layers · ImageNet validation', 'Plain: 28.54% top-1 error', 'ResNet A: 25.03% top-1 error', '10-crop testing · lower is better'], 'source': 'He et al., CVPR 2016 · p. 774 Table 2 · reported', 'kind': 'resbench'}, 'B09': {'title': 'Depth is not a guarantee', 'short': 'Depth has limits', 'labels': ['easier optimization', 'CIFAR-10: deeper could overfit', 'generalization still needs testing'], 'source': 'He et al., CVPR 2016 · p. 777 §4.2 · illustrative', 'kind': 'generalize'}, 'B10': {'title': 'Learn the correction', 'short': 'Learn corrections', 'labels': ['preserve an input route', 'learn useful changes', 'add the paths together'], 'source': 'He et al., CVPR 2016 · pp. 771–774 · illustrative', 'kind': 'restakeaway'}}
ANCHORS = {'B01': ['Each layer', 'Stacking layers', 'harder problem'], 'B02': ['More layers', 'higher training error', 'not simply'], 'B03': ['Keep the input', 'produce a correction', 'Add both paths'], 'B04': ['Here is', 'learned correction', 'before the next'], 'B05': ['At the sum', 'zero correction', 'not a guarantee'], 'B06': ['Train the', 'no learned weights', 'whole network'], 'B07': ['Before adding', 'use a projection', 'projection learns weights'], 'B08': ['Compare matching', 'twenty-eight point five', 'twenty-five point zero', "using the paper's"], 'B09': ['Depth alone', 'residual model overfit', 'different questions'], 'B10': ['The shortcut', 'architectural choice', 'learn the correction']}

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
        _outro(Clock(self,"B11"),['The Shortcut', 'That Helps'],'learn the correction')
