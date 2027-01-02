"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-drive-to-data ("From Drive to Data").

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
import manimpango
import textwrap

# Process-local font registration from exact working copies; no system install.
_FONT_DIR = Path('C:/Users/vikhy/Claude/hai-render-work/2026-12-23/assets/fonts')
for _font_file in ('EBGaramond-Regular.ttf','EBGaramond-Medium.ttf','EBGaramond-Italic.ttf'):
    assert manimpango.register_font(str(_FONT_DIR / _font_file))
assert 'EB Garamond' in manimpango.list_fonts(), 'Required bundled font did not register'

PORTRAIT = True
REEL = Path(r"C:/Users/vikhy/Claude/hai-render-work/2026-12-23/youtube/hai-drive-to-data/vertical")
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
    return Text(text, font='EB Garamond', **kw)


def _cite(text, size=16):
    return Text(text, font='EB Garamond', font_size=max(size * K, 12.5), color=SOFT, line_spacing=0.85)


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


def _outro(c, title_lines, subtitle, portrait_subtitle=None):
    ax_, ay_ = XS - 0.15, 3.28
    anchors = VGroup(*[Dot(point=[sx * ax_, ay_ if sy>0 else -P(3.28,2.75), 0], radius=0.022, color=GHOST)
                       for sx in (-1, 1) for sy in (-1, 1)])
    eyebrow = _t("HUMANITARIANS AI", size=P(24,34), color=TEAL, weight="BOLD").move_to(UP * P(2.35, 2.35))
    c.hold(FadeIn(anchors), FadeIn(eyebrow), rt=0.6)
    size = P(44, 36)
    lines = [_t(s, size=size, weight="BOLD") for s in title_lines]
    dot = _t(".", size=size, color=CRIMSON, weight="BOLD")
    dot.next_to(lines[-1], RIGHT, buff=0.04).align_to(lines[-1], DOWN)
    head = VGroup(*lines[:-1], VGroup(lines[-1], dot)).arrange(DOWN, buff=0.2).move_to(UP * P(1.0, 1.15))
    subtext = (portrait_subtitle or '\n'.join(textwrap.wrap(subtitle,20))) if PORTRAIT else subtitle
    sub = _fit(_cite(subtext, size=P(30,38)), 2 * XS - 0.2)
    sub.next_to(head, DOWN, buff=0.35)
    c.hold(FadeIn(head, shift=UP * 0.25), FadeIn(sub), rt=1.0)
    rule = Line(LEFT * P(1.6, 1.1), RIGHT * P(1.6, 1.1), stroke_width=2.6, color=CRIMSON).move_to(DOWN * P(0.75, 0.6))
    handle = _fit(_t("@HumanitariansAI", size=P(36,42), color=INK),2*XS-.2).move_to(DOWN * P(1.7, 1.45))
    disclosure = "Narration: AI voice\n(Kokoro am_onyx)" if PORTRAIT else "Narration: AI voice (Kokoro am_onyx)"
    disc = _fit(_cite(disclosure,size=P(30,38)),2*XS-.2).move_to(DOWN * P(2.7, 2.45))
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


"""Original diagrams plus verbatim recorded source/output teaching views."""
import textwrap
ASSETS=Path('C:/Users/vikhy/Claude/hai-render-work/2026-12-23/assets')

def _brand(name):
    if name in ('github','python','google-sheets','youtube-studio'):return ImageMobject(str(ASSETS/(name+'-01.png')))
    return SVGMobject(str(ASSETS/(name+'-01.svg')))

def _document():
    r=Rectangle(width=1,height=1.2,color=SLATE,stroke_width=2.2)
    return VGroup(r,*[Line([-.34,y,0],[.34,y,0],color=TEAL if i==0 else SLATE,stroke_width=2) for i,y in enumerate((.35,.12,-.11,-.34))])

def _folder():
    box=Rectangle(width=1.55,height=.95,color=SLATE,stroke_width=2.3).shift(DOWN*.1)
    tab=Rectangle(width=.6,height=.22,color=TEAL,stroke_width=2.3).move_to([-.45,.48,0])
    return VGroup(box,tab)

def _film():
    f=Rectangle(width=1.55,height=1,color=SLATE,stroke_width=2.5)
    p=Polygon([-.2,-.24,0],[-.2,.24,0],[.3,0,0],color=TEAL,fill_color=TEAL,fill_opacity=1)
    return VGroup(f,p,*[Square(side_length=.09,color=SLATE,stroke_width=1).move_to([x,y,0]) for x in (-.6,-.3,0,.3,.6) for y in (-.4,.4)])

def _lock():
    body=Rectangle(width=.95,height=.72,color=TEAL,stroke_width=2.5).shift(DOWN*.2)
    arc=Arc(radius=.33,start_angle=0,angle=math.pi,color=SLATE,stroke_width=2.5).shift(UP*.16)
    return VGroup(body,arc,Dot(DOWN*.15,radius=.04,color=SLATE))

def _clock():
    return VGroup(Circle(radius=.55,color=SLATE,stroke_width=2.4),Line(ORIGIN,[0,.35,0],color=TEAL,stroke_width=3),Line(ORIGIN,[.3,-.14,0],color=TEAL,stroke_width=3))

def _fingerprint():
    lines=VGroup(*[Arc(radius=r,start_angle=-.9,angle=4.7,color=TEAL,stroke_width=2) for r in (.16,.29,.42,.55)])
    return lines

def _loop():
    return VGroup(Arc(radius=.55,start_angle=.3,angle=math.pi*1.7,color=TEAL,stroke_width=3),Triangle(color=TEAL,fill_color=TEAL,fill_opacity=1).scale(.12).rotate(-.6).move_to([.53,.2,0]))

def _symbol(kind,i):
    choices={
    'halves':[lambda:_brand('github'),lambda:_brand('google-drive'),lambda:_brand('youtube-studio')],
    'intake':[lambda:_brand('google-drive'),_document,_fingerprint],
    'probe':[lambda:_brand('ffmpeg'),_film,_lock],
    'checks':[lambda:_brand('python'),_film,_document],
    'route':[_tick,lambda:_brand('gmail'),_document],
    'upload':[lambda:_brand('youtube'),_document,_film],
    'report':[lambda:_brand('google-sheets'),lambda:_brand('python'),lambda:_brand('youtube-studio')],
    'feedback':[_document,_loop,lambda:_brand('github')],
    'safety':[_lock,_xmark,_loop],
    'targets':[_folder,_film,_loop]}
    return choices[kind][i]()

def _explain(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    heading=d['short'] if PORTRAIT else d['title']
    if PORTRAIT:heading='\n'.join(textwrap.wrap(heading,20,break_long_words=False,break_on_hyphens=False))
    title=_fit(_t(heading,size=P(30,38),weight='BOLD')).to_edge(UP,buff=.65)
    foot='illustrative'
    if bid=='B04':foot=P('illustrative · recorded test excerpt','illustrative · recorded')
    if bid=='B10':foot=P('TARGETS · supplied for this update · not completed','TARGETS · not done')
    footer=_fit(_cite(foot,size=P(30,38)),2*XS-.16).to_edge(DOWN,buff=P(.63,1.18))
    cw,ch=P(3.65,3.72),P(3.8,1.35)
    positions=P([[-4.15,0,0],[0,0,0],[4.15,0,0]],[[0,1.62,0],[0,.02,0],[0,-1.58,0]])
    frames=VGroup(*[_card(cw,ch,stroke=SLATE,width=1.8).move_to(p) for p in positions])
    ppu=P(270.,480.);stroke_px=round(1.8*.01*ppu)
    for frame in frames:
        frame.stretch_to_fit_width(round(frame.width*ppu)/ppu);frame.stretch_to_fit_height(round(frame.height*ppu)/ppu)
        frame.set_stroke(width=stroke_px/(.01*ppu));center=frame.get_center()
        for axis in (0,1):center[axis]=(round(center[axis]*ppu-.5)+.5)/ppu
        frame.move_to(center)
    groups=[]
    for i,label in enumerate(d['labels']):
        if PORTRAIT and label=='no live side effects':label='no uploads\nno emails'
        icon=_symbol(d['kind'],i);icon.scale_to_fit_height(P(1.5,.86));_fit(icon,P(2.65,1.0))
        icon.move_to(frames[i].get_center()+(LEFT*1.15 if PORTRAIT else UP*.56))
        wrapped='\n'.join('\n'.join(textwrap.wrap(line,P(19,11),break_long_words=False,break_on_hyphens=False)) for line in label.splitlines())
        caption=_fit(_t(wrapped,size=P(30,38),color=SLATE,weight='BOLD',lead=1.05),P(3.05,2.05))
        caption.move_to(frames[i].get_center()+(RIGHT*.64 if PORTRAIT else DOWN*1))
        groups.append(Group(icon,caption))
    c.cue(ANCHORS[bid][0],Write(title),Create(frames),FadeIn(footer),FadeIn(groups[0]),rt=.25)
    for i in range(1,3):
        arrow=_arrow(frames[i-1].get_bottom() if PORTRAIT else frames[i-1].get_right(),frames[i].get_top() if PORTRAIT else frames[i].get_left(),buff=.05)
        c.cue(ANCHORS[bid][i],GrowArrow(arrow),FadeIn(groups[i]),rt=.5)
    c.finish()

def _recorded(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    heading=d['short'] if PORTRAIT else d['title']
    title=_fit(_t(heading,size=P(30,38),weight='BOLD')).to_edge(UP,buff=.65)
    texts=PORTRAIT_EVIDENCE_TEXT[bid] if PORTRAIT else EVIDENCE_TEXT[bid]
    frames=VGroup(*[_card(P(3.65,3.72),P(3.8,1.35),stroke=SLATE,width=1.8).move_to(p) for p in P([[-4.15,0,0],[0,0,0],[4.15,0,0]],[[0,1.62,0],[0,.02,0],[0,-1.58,0]])])
    ppu=P(270.,480.);stroke_px=round(1.8*.01*ppu)
    for f in frames:
        f.stretch_to_fit_width(round(f.width*ppu)/ppu);f.stretch_to_fit_height(round(f.height*ppu)/ppu);f.set_stroke(width=stroke_px/(.01*ppu));v=f.get_center()
        for a in (0,1):v[a]=(round(v[a]*ppu-.5)+.5)/ppu
        f.move_to(v)
    groups=[]
    for i,(name,content) in enumerate(texts):
        if PORTRAIT:
            group=VGroup(*[_fit(_t(line,size=38,color=SLATE),3.25) for line in content.split('\n')]).arrange(DOWN,buff=.08).move_to(frames[i])
        else:
            marker=_fit(_t(name,size=30,weight='BOLD',color=TEAL),3.1)
            output=_fit(_t(content,size=30,color=SLATE,lead=1.1),3.05)
            group=VGroup(marker,output).arrange(DOWN,buff=.36).move_to(frames[i])
        if bid=='B07' and i==0:
            marks=Group(*[_brand(tool).scale_to_fit_height(P(.48,.37)) for tool in ('google-sheets','youtube-studio')]).arrange(P(RIGHT,DOWN),buff=P(.18,.08))
            if PORTRAIT:
                _fit(group,2.2);group.move_to(frames[i].get_center()+RIGHT*.56)
                marks.move_to(frames[i].get_center()+LEFT*1.15)
            else:marks.move_to(frames[i].get_center()+UP*1.30)
            group=Group(group,marks)
        groups.append(group)
    credit=P('README + plan · source excerpts','source excerpts') if bid=='B01' else P(('video_preflight.py' if bid=='B03' else 'youtube_seo.py')+' · recorded · synthetic','recorded · synthetic')
    footer=_fit(_cite(credit,size=P(30,38)),2*XS-.16).to_edge(DOWN,buff=P(.63,1.18))
    brand=_brand({'B01':'github','B03':'ffmpeg','B07':'python'}[bid]).scale_to_fit_width(P(.65,.42)).move_to(P([0,2.48,0],[1.62,2.52,0]))
    c.cue(ANCHORS[bid][0],Write(title),Create(frames),FadeIn(groups[0]),FadeIn(footer),FadeIn(brand),rt=.25)
    for i in range(1,3):
        a=_arrow(frames[i-1].get_bottom() if PORTRAIT else frames[i-1].get_right(),frames[i].get_top() if PORTRAIT else frames[i].get_left(),buff=.05)
        c.cue(ANCHORS[bid][i],GrowArrow(a),FadeIn(groups[i]),rt=.5)
    c.finish()

PORTRAIT_EVIDENCE_TEXT = {'B01': [('', 'nikbearbrown/\nyoutube-seo'), ('', '"a rollout plan,\nnot a live publisher."'), ('', '"This code has\nno write path."')], 'B03': [('', '3840×2160\n"PASS"'), ('', '1920×1080\n4096×2160\n"wrong_raster"'), ('', '"missing_audio_stream"\n"publish_ready": false')], 'B07': [('', 'catalog.csv\nanalytics.csv'), ('', '"consider_promotion"\n"test_packaging"'), ('', '"review_opening"\n"no change made"')]}

DIAGRAMS = {'B01': {'title': 'One repo, two halves', 'short': 'Two halves', 'labels': ['read-only main', 'intake is planned', 'reviewer is built'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'halves'}, 'B02': {'title': 'A checked submission', 'short': 'Intake · planned', 'labels': ['selected folder', 'ready + manifest', 'private fingerprint'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'intake'}, 'B03': {'title': 'Probe the actual file', 'short': 'Local probe · built', 'labels': ['native-4k: PASS', 'low / wrong: FAIL', 'no audio: FAIL'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'probe'}, 'B04': {'title': 'Eight tests; more checks planned', 'short': 'Checks and limits', 'labels': ['Ran 8 tests\nOK', 'audio + frames', 'script + transcript'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'checks'}, 'B05': {'title': 'Pass, fail, or hold', 'short': 'Routing · planned', 'labels': ['PASS: all checks', 'FAIL: draft notice', 'HOLD: human review'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'route'}, 'B06': {'title': 'Private first, then verify', 'short': 'Upload · planned', 'labels': ['private first', 'save upload ID', 'verify playback'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'upload'}, 'B07': {'title': 'Run the read-only reviewer', 'short': 'Report · built', 'labels': ['catalog + export', 'recorded / synthetic', 'review only'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'report'}, 'B08': {'title': 'Close the loop, carefully', 'short': 'Feedback · planned', 'labels': ['catalog handoff', 'next video ideas', 'proposed fix / PR2'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'feedback'}, 'B09': {'title': 'Keep private material private', 'short': 'Safety rules', 'labels': ['private storage', 'no live side effects', 'reconcile retries'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'safety'}, 'B10': {'title': 'Targets, not completed work', 'short': 'Project targets', 'labels': ['28 Dec: dry run', '4 Jan: pilot', '11 Jan: analytics'], 'source': 'youtube-seo · pinned source · illustrative', 'kind': 'targets'}}
ANCHORS = {'B01': ['One repository', 'Before publishing', 'After publishing'], 'B02': ['The planned intake', 'A ready marker', 'A private ledger'], 'B03': ['The starter', 'Low resolution', 'Publish ready'], 'B04': ['The eight tests', 'Review sound', 'Future checks'], 'B05': ['The routing plan', 'A clear defect', 'Uncertain content'], 'B06': ['Uploads are planned', 'Resume interrupted', 'Check actual'], 'B07': ['The working reviewer', 'This recorded run', 'It suggests'], 'B08': ['Feeding upload', 'Results could', 'A separate proposed'], 'B09': ['Keep real analytics', 'Dry runs', 'The plan reconciles'], 'B10': ['These are targets', 'demo and private', 'automation and shared']}

EVIDENCE_TEXT = {'B01': [('GitHub repo', 'nikbearbrown/\nyoutube-seo'), ('plan document', '"This is a rollout\nplan, not a live\npublisher."'), ('README.md', '"This code has\nno write path."')], 'B03': [('3840×2160', '"technical_gate":\n"PASS"'), ('1920×1080\n4096×2160', '"code":\n"wrong_raster"'), ('silent-4k.mp4', '"missing_audio_stream"\n"publish_ready": false')], 'B07': [('inputs', 'catalog.csv\nanalytics.csv'), ('actual CLI report', '"consider_promotion"\n"test_packaging"'), ('review only', '"review_opening"\n"no change made"')]}

class B01_Diagram(Scene):
    def construct(self):
        _recorded(self,"B01")

class B02_Diagram(Scene):
    def construct(self):
        _explain(self,"B02")

class B03_Diagram(Scene):
    def construct(self):
        _recorded(self,"B03")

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
        _recorded(self,"B07")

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
        _outro(Clock(self,"B11"),['From Drive', 'to Data'],'check the file, then close the loop','check the file\nthen close the loop')
