"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-test-dont-guess ("Test, Don't Guess").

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
_FONT_DIR = Path('C:/Users/vikhy/Claude/hai-render-work/2026-12-22/assets/fonts')
for _font_file in ('EBGaramond-Regular.ttf','EBGaramond-Medium.ttf','EBGaramond-Italic.ttf'):
    assert manimpango.register_font(str(_FONT_DIR / _font_file))
assert 'EB Garamond' in manimpango.list_fonts(), 'Required bundled font did not register'

PORTRAIT = True
REEL = Path(r"C:/Users/vikhy/Claude/hai-render-work/2026-12-22/youtube/hai-test-dont-guess/vertical")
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


"""Original vector teaching diagrams. No empirical values or simulated Studio UI."""
import textwrap

def _foot(text,studio=False):
    if PORTRAIT:
        mark=_cite('illustrative',size=38)
        logo=_yt_logo(studio).scale_to_fit_width(.42)
        return VGroup(logo,mark).arrange(RIGHT,buff=.18).to_edge(DOWN,buff=1.18)
    return _fit(_cite(text,size=P(30,38)),2*XS-.16).to_edge(DOWN,buff=P(.63,1.18))

def _yt_logo(studio=False):
    company='youtube-studio' if studio else 'youtube'
    # Manim0.20 preprocesses SVG next to its input. Use an exact external copy,
    # preserving official artwork while denying all toolkit writes.
    p=Path('C:/Users/vikhy/Claude/hai-render-work/2026-12-22/assets')/(company+'-01.svg')
    return SVGMobject(str(p)).scale_to_fit_width(P(.65,.32)).move_to(UP*P(2.48,2.57))

def _grid(n=4,w=1.3,h=1.0):
    g=VGroup(Rectangle(width=w,height=h,color=SLATE,stroke_width=2))
    for j in range(1,n):
        g.add(Line([-w/2+j*w/n,-h/2,0],[-w/2+j*w/n,h/2,0],color=SLATE,stroke_width=1),Line([-w/2,-h/2+j*h/n,0],[w/2,-h/2+j*h/n,0],color=SLATE,stroke_width=1))
    return g

def _film():
    f=Rectangle(width=1.5,height=1,color=SLATE,stroke_width=2.5)
    holes=VGroup(*[Square(side_length=.08,color=SLATE,stroke_width=1).move_to([x,y,0]) for x in (-.58,-.29,0,.29,.58) for y in (-.4,.4)])
    play=Polygon([-.18,-.22,0],[-.18,.22,0],[.25,0,0],color=TEAL,fill_color=TEAL,fill_opacity=1)
    return VGroup(f,holes,play)

def _doc():
    frame=Rectangle(width=1.0,height=1.2,color=SLATE,stroke_width=2.2)
    lines=VGroup(*[Line([-.33,y,0],[.33,y,0],color=TEAL if i==0 else SLATE,stroke_width=3 if i==0 else 1.3) for i,y in enumerate((.34,.13,-.08,-.29))])
    return VGroup(frame,lines)

def _thumb(i=0):
    frame=Rectangle(width=1.6,height=1.0,color=SLATE,stroke_width=2.4)
    if i==0:
        inside=VGroup(*[Rectangle(width=.32,height=.35,color=TEAL,stroke_width=2).shift(RIGHT*x) for x in (-.5,0,.5)])
        inside.add(*[_arrow([a,.0,0],[a+.13,.0,0],buff=0) for a in (-.32,.18)])
    elif i==1:inside=_tick(s=.48)
    else:inside=_t('?',size=44,color=TEAL)
    return VGroup(frame,inside)

def _clock():
    ring=Circle(radius=.57,color=SLATE,stroke_width=2.5)
    ticks=VGroup(*[Line([.46*math.cos(a),.46*math.sin(a),0],[.54*math.cos(a),.54*math.sin(a),0],color=SLATE,stroke_width=1.3) for a in [j*math.pi/6 for j in range(12)]])
    hands=VGroup(Line(ORIGIN,[0,.34,0],color=TEAL,stroke_width=3),Line(ORIGIN,[.29,-.12,0],color=TEAL,stroke_width=3))
    return VGroup(ring,ticks,hands)

def _history():
    return VGroup(*[_doc().scale(.72).shift(RIGHT*x+UP*y) for x,y in ((-.28,.19),(0,0),(.28,-.19))])

def _period():
    tracks=VGroup(*[Line([-.75,y,0],[.75,y,0],color=TEAL,stroke_width=2.7) for y in (-.36,0,.36)])
    tracks.add(Line([-.75,-.6,0],[-.75,.6,0],color=SLATE,stroke_width=2),Line([.75,-.6,0],[.75,.6,0],color=SLATE,stroke_width=2))
    return tracks

def _click():
    cursor=Polygon([-.38,.42,0],[-.29,-.32,0],[-.03,-.1,0],[.3,-.28,0],[.4,-.11,0],[.04,.1,0],color=SLATE,fill_color=SLATE,fill_opacity=1)
    burst=VGroup(*[Line([.3+math.cos(a)*.22,.39+math.sin(a)*.22,0],[.3+math.cos(a)*.38,.39+math.sin(a)*.38,0],color=TEAL,stroke_width=2) for a in (0,.7,1.4)])
    return VGroup(cursor,burst)

def _watch():
    f=_film().scale(.85).shift(UP*.15)
    timeline=Line([-.7,-.5,0],[.7,-.5,0],color=SLATE,stroke_width=2)
    progress=Line([-.7,-.5,0],[.23,-.5,0],color=TEAL,stroke_width=5)
    return VGroup(f,timeline,progress)

def _calendar():
    outer=Rectangle(width=1.5,height=.95,color=SLATE,stroke_width=2.3)
    cells=VGroup(*[Rectangle(width=.16,height=.22,color=TEAL,stroke_width=1).move_to([-.6+j*.2,.17-i*.34,0]) for i in range(2) for j in range(7)])
    return VGroup(outer,cells)

def _desktop():
    return VGroup(Rectangle(width=1.5,height=.85,color=SLATE,stroke_width=2.4).shift(UP*.16),Line([0,-.27,0],[0,-.5,0],color=SLATE,stroke_width=3),Line([-.4,-.5,0],[.4,-.5,0],color=SLATE,stroke_width=3))

def _house():
    roof=VMobject(color=SLATE,stroke_width=2.5).set_points_as_corners([[-.7,.13,0],[0,.7,0],[.7,.13,0]])
    base=VMobject(color=SLATE,stroke_width=2.5).set_points_as_corners([[-.5,.16,0],[-.5,-.5,0],[.5,-.5,0],[.5,.16,0]])
    door=Rectangle(width=.3,height=.45,color=TEAL,stroke_width=2).move_to([0,-.28,0])
    return VGroup(roof,base,door)

def _pot():
    bowl=VMobject(color=SLATE,stroke_width=2.8).set_points_as_corners([[-.6,.2,0],[-.45,-.4,0],[.45,-.4,0],[.6,.2,0]])
    lid=Line([-.7,.27,0],[.7,.27,0],color=TEAL,stroke_width=3)
    steam=VGroup(*[Arc(radius=.16,start_angle=-1,angle=2,color=TEAL,stroke_width=1.8).rotate(math.pi/2).shift(RIGHT*x+UP*.6) for x in (-.3,.2)])
    return VGroup(bowl,lid,steam)

def _linked():
    a=_doc().scale(.65).shift(LEFT*.65);b=_film().scale(.65).shift(RIGHT*.65)
    return VGroup(a,b,_arrow([-.29,0,0],[.2,0,0],buff=0,color=TEAL))

def _gear():
    ring=Circle(radius=.38,color=TEAL,stroke_width=2.5)
    ring.add(*[Line([.4*math.cos(a),.4*math.sin(a),0],[.57*math.cos(a),.57*math.sin(a),0],color=SLATE,stroke_width=5) for a in [j*math.pi/4 for j in range(8)]])
    return ring

def _maybe():return VGroup(Circle(radius=.54,color=SLATE,stroke_width=2.3),_t('?',size=40,color=TEAL))
def _checked():return VGroup(_doc(),_tick(s=.42).shift(RIGHT*.64+DOWN*.25))
def _crossed():return VGroup(_doc(),_xmark(s=.36).shift(RIGHT*.65))
def _same():return VGroup(Line([-.55,.17,0],[.55,.17,0],color=TEAL,stroke_width=4),Line([-.55,-.17,0],[.55,-.17,0],color=TEAL,stroke_width=4))
def _reset():return VGroup(Arc(radius=.5,start_angle=.25,angle=math.pi*1.7,color=SLATE,stroke_width=3),_xmark(s=.38).shift(RIGHT*.6))
def _phone_no():return VGroup(RoundedRectangle(width=.63,height=1.1,corner_radius=.08,color=SLATE,stroke_width=2.3),_xmark(s=.4).shift(RIGHT*.62))
def _pencil():return VGroup(Rectangle(width=.18,height=.95,color=SLATE,stroke_width=2.4).rotate(-.55),Polygon([.2,-.5,0],[.35,-.4,0],[.36,-.61,0],color=TEAL,fill_color=TEAL,fill_opacity=1))
def _lens():return _magnifier(1.4)

def _symbol(kind,i):
    choices={
    'packages':[_film,lambda:_thumb(0),_linked],
    'concurrent':[_period,_clock,_history],
    'variants':[lambda:VGroup(*[_thumb(j).scale(.55).shift(RIGHT*(j-1)*1.05) for j in range(3)]),lambda:_thumb(0),lambda:_thumb(2)],
    'watch':[_click,_watch,_clock],
    'promise':[lambda:_thumb(2),_film,_checked],
    'misleading':[lambda:_thumb(2),_film,_crossed],
    'time':[_clock,_calendar,_maybe],
    'outcomes':[_tick,_same,_maybe],
    'eligibility':[_desktop,_gear,_phone_no],
    'restart':[_period,_pencil,_reset],
    'takeaway':[_doc,_maybe,_checked],
    'routes':[_lens,_house,_linked],
    'relevance':[_doc,_film,_linked],
    'engagement':[_lens,_watch,_crossed],
    'history':[_house,_watch,_history],
    'example':[_pot,_lens,_house],
    'signals':[_click,_watch,_checked],
    'edit':[_pencil,_linked,_reset],
    'limits':[_doc,_lens,_maybe]}
    return choices[kind][i]()

def _explain(scene,bid):
    scene.camera.background_color=BG;c=Clock(scene,bid);d=DIAGRAMS[bid]
    heading=d['short'] if PORTRAIT else d['title']
    if PORTRAIT:heading='\n'.join(textwrap.wrap(heading,20,break_long_words=False,break_on_hyphens=False))
    title=_fit(_t(heading,size=P(30,38),weight='BOLD')).to_edge(UP,buff=.65);footer=_foot(d['source'],d['kind']=='eligibility');logo=_yt_logo(d['kind']=='eligibility')
    cw,ch=P(3.65,3.72),P(3.8,1.35)
    positions=P([[-4.15,0,0],[0,0,0],[4.15,0,0]],[[0,1.62,0],[0,.02,0],[0,-1.58,0]])
    frames=VGroup(*[_card(cw,ch,stroke=SLATE,width=1.8).move_to(p) for p in positions])
    # Pixel-align simple outlines at the intended native raster, keeping curves/text intact.
    ppu=P(270.0,480.0)
    stroke_px=round(1.8*.01*ppu)
    for frame in frames:
        frame.stretch_to_fit_width(round(frame.width*ppu)/ppu)
        frame.stretch_to_fit_height(round(frame.height*ppu)/ppu)
        frame.set_stroke(width=stroke_px/(.01*ppu))
        center=frame.get_center()
        for axis in (0,1):
            pixel=center[axis]*ppu
            center[axis]=(round(pixel-.5)+.5)/ppu
        frame.move_to(center)
    groups=[]
    for i,label in enumerate(d['labels']):
        icon=_symbol(d['kind'],i)
        icon.scale_to_fit_height(P(1.5,.86))
        _fit(icon,P(2.65,1.0))
        icon.move_to(frames[i].get_center()+(LEFT*1.15 if PORTRAIT else UP*.56))
        caption=_fit(_t('\n'.join(textwrap.wrap(label,P(19,11),break_long_words=False,break_on_hyphens=False)),size=P(30,38),color=SLATE,weight='BOLD',lead=1.05),P(3.05,2.05))
        caption.move_to(frames[i].get_center()+(RIGHT*.64 if PORTRAIT else DOWN*1))
        groups.append(VGroup(icon,caption))
    branding=[] if PORTRAIT else [FadeIn(logo)]
    c.cue(ANCHORS[bid][0],Write(title),Create(frames),FadeIn(footer),*branding,FadeIn(groups[0]),rt=.25)
    for i in range(1,3):
        arrow=_arrow(frames[i-1].get_bottom() if PORTRAIT else frames[i-1].get_right(),frames[i].get_top() if PORTRAIT else frames[i].get_left(),buff=.05)
        c.cue(ANCHORS[bid][i],GrowArrow(arrow),FadeIn(groups[i]),rt=.5)
    c.finish()

DIAGRAMS = {'B01': {'title': 'Keep the video fixed', 'short': 'Same video, new packaging', 'labels': ['same video', 'title / thumbnail', 'same lesson'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'packages'}, 'B02': {'title': 'Compare during the same period', 'short': 'Concurrent comparison', 'labels': ['alternatives together', 'same period', 'audience can change'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'concurrent'}, 'B03': {'title': 'Make alternatives meaningful', 'short': 'Different options', 'labels': ['up to 3 options', 'process / result', 'a clear question'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'variants'}, 'B04': {'title': 'A click is only the beginning', 'short': 'Beyond the click', 'labels': ['the click', 'what follows', 'overall watch time'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'watch'}, 'B05': {'title': 'Make a promise you can keep', 'short': 'An accurate promise', 'labels': ['quick fix?', 'careful process', 'same content'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'promise'}, 'B06': {'title': 'Leave time for evidence', 'short': 'Give the test time', 'labels': ['allow time', 'up to 2 weeks', 'uncertainty remains'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'time'}, 'B07': {'title': 'An unclear result is information', 'short': 'Read the outcome', 'labels': ['Winner', 'Performed Same', 'Inconclusive'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'outcomes'}, 'B08': {'title': 'Check whether the feature applies', 'short': 'Eligibility matters', 'labels': ['desktop Studio', 'advanced features', 'Shorts excluded'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'eligibility'}, 'B09': {'title': 'An edit interrupts the test', 'short': 'Keep the comparison intact', 'labels': ['test running', 'edit stops test', 'restart comparison'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'restart'}, 'B10': {'title': 'Keep the conclusion narrow', 'short': 'Test, then interpret', 'labels': ['this test', 'respect uncertainty', 'deliver the promise'], 'source': 'YouTube Help · A/B testing · illustrative', 'kind': 'takeaway'}}
ANCHORS = {'B01': ['Keep the video', 'Change its title', 'same lesson'], 'B02': ['The native test', 'same period', 'different audiences'], 'B03': ['You can compare', 'process view', 'clearly stated'], 'B04': ['A click starts', 'what happens next', 'overall watch time'], 'B05': ['Imagine a thumbnail', 'lesson teaches', 'same content'], 'B06': ['Allow time', 'two weeks', 'result unclear'], 'B07': ['The report', 'similar performance', 'inconclusive result'], 'B08': ['Check eligibility', 'advanced features', 'Shorts are excluded'], 'B09': ['Changing a title', 'Restart', 'what changed'], 'B10': ['Treat results', 'respect uncertainty', 'title promises']}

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
        _outro(Clock(self,"B11"),["Test, Don't", 'Guess'],'compare the promise, respect the evidence','compare the promise\nrespect the evidence')
