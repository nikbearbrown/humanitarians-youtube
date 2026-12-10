"""Manim scenes for "Week 9 Progress" (Keya G.).

One scene per Manim beat in beat_sheet.json:
B01_ChoosingATopic      picks that didn't connect, what I want from a topic, re-choosing until one felt right
B02_TheTopic            the explainer's title, a phone touching a plain reader twice, paid once
B03_ReadingTheDocs      the payment docs as plain text, then one key tag on two requests
B04_KeepingItHonest     "how: unknown", and two wordings changed to match the sources
B05_Reporting           the Monday and Thursday meetings, the weekly report, the presentation folders
B06_Takeaway            choosing outweighs making, and three things that make a topic ready

Simple drawn shapes only, in the same style as the Week 8 progress video: no photos, no person icons (people are dots),
no company or MBTA logos and no screenshots. Company names are plain text. Cards, pages, dots and folders are drawings,
not counts. No dates on screen. Scene length comes from actual_duration_s in beat_sheet.json. The go() times are word
timings measured from each beat's narration audio (faster-whisper), so re-check them if that audio is regenerated.

PORTRAIT: this is the native 9:16 layout (a 4.5 x 8 frame), not a crop. Cues and wording match ../scenes.py. Text is
at least 30 pt and nothing sits below 86% of the frame height.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).resolve().parent
PORTRAIT = True

# Portrait sync: Manim CE takes pixel dims from -r W,H but leaves frame_width at the 16:9 default.
if PORTRAIT:
    try:
        _pw, _ph = config.pixel_width, config.pixel_height
        if _pw and _ph and abs(config.frame_width - config.frame_height * _pw / _ph) > 0.01:
            config.frame_width = config.frame_height * (_pw / _ph)
    except Exception:
        pass

DUR = {"B01": 21.42, "B02": 10.2, "B03": 13.99, "B04": 16.79, "B05": 15.72, "B06": 9.45}
for _p in (HERE / "beat_sheet.json", HERE.parent / "beat_sheet.json"):
    if _p.is_file():
        DUR = {b["beat_id"]: b["actual_duration_s"] for b in json.loads(_p.read_text())["beats"]}
        break

# humanitarians palette: runtime/remotion/src/tokens/humanitarians.ts
CREAM = "#F3EBDD"
INK = "#2F2A26"
TEAL = "#1F4E5F"      # good / done / kept
CRIMSON = "#E4572E"   # the one accent: what breaks or changes
SLATE = "#29335C"     # structure
GOLD = "#F3A712"      # fill only, never text
PAPER = "#FBF7EE"     # card ground
SOFT = "#6B6458"      # secondary text
LINE = "#BDB3A2"      # hairlines, placeholder bars
BORDER = "#A89E8C"    # outline of cards that enclose text: kept off the ink mask so Gate T reads the text, not the frame


PORTRAIT_MIN_FS = 30   # measured: Garamond x-height ink is about 2.9 px per pt at 2160 x 3840, so 30 is about 88 px
PORTRAIT_FLOOR = -2.88  # 86% of the frame height measured from the top


def L(land, port):
    return port if PORTRAIT else land


# the stage: one big window per scene, filling the safe area (Gate V needs >= 55% of it)
SX = L(6.2, 1.9)          # half width
ST = L(3.35, 3.4)         # top
SB = L(-3.35, -2.9)       # bottom (portrait: text stays above 86% of the height)
SCY = (ST + SB) / 2
SW = 2 * SX
SH = ST - SB
IW = SW - 0.5
RT = ST - 0.8             # content region: under the title bar, inside the stage
RB = SB + 0.25
RX = SX - 0.2
RW = 2 * RX
RH = RT - RB
RCY = (RT + RB) / 2


PORTRAIT_ROW_W = 3.25  # widest single text line in portrait (the stage is 3.8 wide)


def _row(s, font, size, color, kw):
    t = Text(s, font=font, font_size=size, color=color, **kw)
    if PORTRAIT and t.width > PORTRAIT_ROW_W:
        t.scale(PORTRAIT_ROW_W / t.width)
    return t


def _lines(text, font, size, color, kw):
    """Manim Text left-aligns the lines of a multi-line string; build each line separately so it is centred."""
    kw.pop("line_spacing", None)
    if "\n" not in text:
        return _row(text, font, size, color, kw)
    rows = [_row(s, font, size, color, kw) for s in text.split("\n")]
    return VGroup(*rows).arrange(DOWN, buff=size * 0.004)


def T(text, size=40, color=INK, **kw):
    return _lines(text, "EB Garamond", size, color, kw)


def M(text, size=30, color=INK, **kw):
    return _lines(text, "Menlo", size, color, kw)


def fit(mob, max_w, max_h=None):
    if mob.width > max_w:
        mob.scale(max_w / mob.width)
    if max_h is not None and mob.height > max_h:
        mob.scale(max_h / mob.height)
    return mob


def fitfill(mob, max_w, max_h):
    """Fit a phase's cast to the content region. In portrait it also scales UP (never past 1.5x) so the cast
    fills the stage, as Gate V requires; in landscape it only shrinks, like fit()."""
    fit(mob, max_w, max_h)
    if PORTRAIT:
        k = min(max_w / mob.width, max_h / mob.height, 1.5)
        if k > 1:
            mob.scale(k)
    return mob


def card(w, h, color=INK, fill=PAPER, sw=4, r=0.16):
    if color == INK:
        color = BORDER
    return RoundedRectangle(corner_radius=r, width=w, height=h, stroke_color=color, stroke_width=sw,
                            fill_color=fill, fill_opacity=1)


def pchip(text, color=TEAL, size=30, fw=None, pad=0.5, tint=0.3):
    """Label chip: INK text on a pale tint of the colour. A dark fill with light text reads to Gate T as
    broken fragments, so the tint carries the colour and the text stays INK."""
    t = T(text, size, INK)
    if fw:
        fit(t, fw)
    box = RoundedRectangle(corner_radius=0.14, width=t.width + pad, height=t.height + 0.3,
                           stroke_width=0, fill_color=interpolate_color(ManimColor(PAPER), ManimColor(color), tint),
                           fill_opacity=1)
    t.move_to(box)
    return VGroup(box, t)


def tick(s=0.3, color=TEAL, sw=7):
    return VMobject(stroke_color=color, stroke_width=sw).set_points_as_corners(
        [[-s, 0, 0], [-s * 0.3, -s * 0.7, 0], [s, s * 0.8, 0]])


def cross(s=0.28, color=CRIMSON, sw=8):
    return VGroup(Line([-s, -s, 0], [s, s, 0], stroke_color=color, stroke_width=sw),
                  Line([-s, s, 0], [s, -s, 0], stroke_color=color, stroke_width=sw))


def eye(s=1.0, color=INK):
    out = VMobject(stroke_color=color, stroke_width=5).set_points_smoothly(
        [[-0.6, 0, 0], [0, 0.34, 0], [0.6, 0, 0], [0, -0.34, 0], [-0.6, 0, 0]])
    return VGroup(out, Circle(radius=0.17, stroke_color=color, stroke_width=4, fill_color=color,
                              fill_opacity=1)).scale(s)


def lines_block(n, w, color=LINE, h=0.13, gap=0.3, first=0.8):
    rows = VGroup(*[RoundedRectangle(corner_radius=0.06, width=w * (first if i == 0 else 1 - 0.12 * (i % 3)),
                                     height=h, stroke_width=0, fill_color=color, fill_opacity=1)
                    for i in range(n)])
    rows.arrange(DOWN, aligned_edge=LEFT, buff=gap)
    return rows


def stage(label="", lsize=28, lcol=None):
    frame = card(SW, SH, INK, PAPER, 5, 0.22).move_to([0, SCY, 0])
    bar = Line([-SX, ST - 0.6, 0], [SX, ST - 0.6, 0], stroke_color=INK, stroke_width=3)
    dots = VGroup(*[Dot(radius=0.07, color=c) for c in (CRIMSON, GOLD, TEAL)]).arrange(RIGHT, buff=0.14)
    dots.move_to([-SX + 0.55, ST - 0.3, 0])
    g = VGroup(frame, bar, dots)
    if label:
        t = T(label, lsize, lcol if lcol is not None else SOFT).move_to([0.5 if not PORTRAIT else 0.35, ST - 0.3, 0])
        fit(t, SW - 1.5)
        g.add(t)
    return g


def STAGE(label):
    return stage(label, L(28, 40), L(None, INK))


def lay(items, buff=0.5, w=None, h=None, cy=None):
    """Items side by side in 16:9, one under the other in 9:16, centred in the content region."""
    g = VGroup(*items).arrange(DOWN if PORTRAIT else RIGHT, buff=buff)
    fit(g, (w or RW - 0.4), (h or RH - 0.2))
    g.move_to([0, RCY if cy is None else cy, 0])
    return g


# ---- drawn pieces -------------------------------------------------------------------------------
def doc(w, h, n=4, color=INK, lines=LINE, lh=0.14):
    c = card(w, h, color, PAPER, 4)
    return VGroup(c, lines_block(n, w - 0.7, color=lines, h=lh, gap=max(0.14, (h - 0.7) / n - lh)).move_to(c))


def term(w, h, rows=3):
    c = card(w, h, INK, PAPER, 4)
    d = VGroup(*[Dot(radius=0.06, color=col) for col in (CRIMSON, GOLD, TEAL)]).arrange(RIGHT, buff=0.12)
    d.move_to(c.get_corner(UL) + np.array([0.45, -0.3, 0]))
    chev = VMobject(stroke_color=TEAL, stroke_width=6).set_points_as_corners(
        [[-0.12, 0.14, 0], [0.08, 0, 0], [-0.12, -0.14, 0]])
    chev.move_to(c.get_corner(UL) + np.array([0.4, -0.85, 0]))
    bars = lines_block(rows, w - 1.4, h=0.13, gap=0.28).move_to(c.get_center() + DOWN * 0.1 + RIGHT * 0.2)
    return VGroup(c, d, chev, bars)


def player(w, h):
    c = card(w, h, INK, PAPER, 4)
    tri = Triangle(stroke_width=0, fill_color=TEAL, fill_opacity=1).scale(min(w, h) * 0.2).rotate(-PI / 2)
    tri.move_to(c.get_center() + UP * h * 0.08)
    bar = Line(c.get_bottom() + UP * 0.3 + LEFT * (w / 2 - 0.4), c.get_bottom() + UP * 0.3 + RIGHT * (w / 2 - 0.4),
               stroke_color=LINE, stroke_width=8)
    knob = Dot(radius=0.1, color=INK).move_to(bar.get_start() + RIGHT * w * 0.3)
    return VGroup(c, tri, bar, knob)


def clock(r=0.5, color=INK, hands=(0.0, 1.0)):
    c = Circle(radius=r, stroke_color=color, stroke_width=5, fill_color=PAPER, fill_opacity=1)
    a = Line(ORIGIN, UP * r * 0.7, stroke_color=color, stroke_width=5).rotate(-hands[0] * TAU, about_point=ORIGIN)
    b = Line(ORIGIN, UP * r * 0.5, stroke_color=color, stroke_width=5).rotate(-hands[1] * TAU, about_point=ORIGIN)
    return VGroup(c, a, b, Dot(radius=0.05, color=color))


def target(r=0.45, color=INK):
    return VGroup(Circle(radius=r, stroke_color=color, stroke_width=5),
                  Circle(radius=r * 0.4, stroke_color=color, stroke_width=4),
                  Line(LEFT * r * 1.25, RIGHT * r * 1.25, stroke_color=color, stroke_width=4),
                  Line(DOWN * r * 1.25, UP * r * 1.25, stroke_color=color, stroke_width=4))


def star(r=0.35):
    return Star(5, outer_radius=r, inner_radius=r * 0.45, stroke_width=0, fill_color=GOLD, fill_opacity=1)


def cap(text, size=40, color=INK, **kw):
    return T(text, L(size, size), color, **kw)


class Timed:
    _min_fs = 999

    def setup(self):
        self.camera.background_color = CREAM
        self._min_fs = 999

    @property
    def now(self):
        return self.renderer.time

    def scan(self):
        """Print a QC line for any visible text that is too small, too low, or off the stage."""
        try:
            for m in self.mobjects:
                for s in m.get_family():
                    if isinstance(s, Text) and float(s.get_fill_opacity()) > 0.05 and float(s.width) > 0:
                        fs = float(s.font_size)
                        self._min_fs = min(self._min_fs, fs)
                        if PORTRAIT and fs < PORTRAIT_MIN_FS - 0.5:
                            print(f"QC {self.BEAT}: text '{s.text[:24]}' is {fs:.0f} (< {PORTRAIT_MIN_FS})")
                        if PORTRAIT and s.get_bottom()[1] < PORTRAIT_FLOOR:
                            print(f"QC {self.BEAT}: text '{s.text[:24]}' sits below the 86% line")
                        if s.get_left()[0] < -(SX - 0.05) or s.get_right()[0] > SX - 0.05:
                            print(f"QC {self.BEAT}: text '{s.text[:24]}' touches the stage edge")
        except (TypeError, AttributeError):
            pass

    def out(self, keep):
        """FadeOut for everything on screen except the stage frame, so no phase leaves anything behind."""
        return [FadeOut(m) for m in list(self.mobjects) if m is not keep]

    def go(self, t, *anims, rt=0.5):
        gap = t - self.now
        if gap > 1e-3:
            self.wait(gap)
        elif gap < -0.05:
            print(f"QC {self.BEAT}: cue {t}s is late by {-gap:.2f}s")
        if anims:
            self.play(*anims, **({} if rt is None else {"run_time": rt}))
        self.scan()

    def finish(self):
        self.scan()
        gap = DUR[self.BEAT] - self.now
        if gap > 1e-3:
            self.wait(gap)
        else:
            print(f"QC {self.BEAT}: scene ends {-gap:.2f}s after its audio")


def timed(beat):
    """Give a scene the Timed helpers. Each scene stays `class Name(Scene)` because the runner
    finds scenes by that exact text, so a Scene subclass would be missed."""
    def wrap(cls):
        for name, value in vars(Timed).items():
            if not name.startswith("__"):
                setattr(cls, name, value)
        cls.BEAT = beat
        return cls
    return wrap


#

# ---- extra drawn pieces ------------------------------------------------------------------------
def phone(w, h, color=INK):
    """A generic drawn phone outline. No app, no logo."""
    c = RoundedRectangle(corner_radius=0.3, width=w, height=h, stroke_color=color, stroke_width=5,
                         fill_color=PAPER, fill_opacity=1)
    n = RoundedRectangle(corner_radius=0.05, width=w * 0.3, height=0.1, stroke_width=0, fill_color=LINE,
                         fill_opacity=1).move_to(c.get_top() + DOWN * 0.22)
    return VGroup(c, n)


def wave(n, w, h, color=INK, seed=3):
    """Deterministic audio-wave bars, centred on the middle line."""
    rng = np.random.RandomState(seed)
    hs = 0.25 + 0.75 * rng.rand(n)
    bw = w / (n * 1.7)
    bars = VGroup(*[RoundedRectangle(corner_radius=bw / 2, width=bw, height=max(0.08, h * k), stroke_width=0,
                                     fill_color=color, fill_opacity=1) for k in hs])
    bars.arrange(RIGHT, buff=bw * 0.7)
    return bars


def loop_icon(r=0.35, color=TEAL):
    arc = Arc(radius=r, start_angle=0.5, angle=TAU * 0.78, stroke_color=color, stroke_width=6)
    tip = Triangle(stroke_width=0, fill_color=color, fill_opacity=1).scale(0.13)
    tip.rotate(arc.get_end()[1] * 0 + PI / 2 + 0.5).move_to(arc.get_end())
    return VGroup(arc, tip)


# ---- shared drawn pieces -----------------------------------------------------------------------
def grow(g, w, h):
    """Fit the cast to the content region, then scale it up (never past 1.7x in 16:9, 1.5x in 9:16) so it fills the stage."""
    fit(g, w, h)
    k = min(w / g.width, h / g.height, L(1.7, 1.5))
    if k > 1:
        g.scale(k)
    return g


def place(items, buff=0.4, pad=0.2, cy=None):
    """Stack the cast (side by side in 16:9, top to bottom in 9:16), fill the content region, centre it."""
    g = VGroup(*items).arrange(DOWN if PORTRAIT else RIGHT, buff=buff)
    grow(g, RW - pad, RH - 0.1)
    g.move_to([0, RCY if cy is None else cy, 0])
    return g


def column(items, buff=0.4, pad=0.2):
    """Stack the cast top to bottom in both layouts."""
    g = VGroup(*items).arrange(DOWN, buff=buff)
    grow(g, RW - pad, RH - 0.1)
    g.move_to([0, RCY, 0])
    return g


def cursor(color, h=0.4):
    bar = Rectangle(width=0.08, height=h, stroke_width=0, fill_color=color, fill_opacity=1)
    flag = Rectangle(width=0.24, height=0.12, stroke_width=0, fill_color=color, fill_opacity=1)
    flag.next_to(bar, UP, buff=0, aligned_edge=LEFT)
    return VGroup(bar, flag)


def nodes_icon(w=1.6, h=1.0, color=TEAL):
    """Boxes and arrows: the drawn 'engineering' behind a tool."""
    ps = [np.array(p) for p in ([-w * 0.38, h * 0.2, 0], [w * 0.0, -h * 0.25, 0], [w * 0.38, h * 0.2, 0])]
    ls = VGroup(Line(ps[0], ps[1], stroke_color=color, stroke_width=5), Line(ps[1], ps[2], stroke_color=color, stroke_width=5))
    bx = VGroup(*[Square(side_length=0.3, stroke_color=color, stroke_width=5, fill_color=PAPER, fill_opacity=1).move_to(p)
                  for p in ps])
    return VGroup(ls, bx)


def chev(side, s=0.32, color=TEAL):
    d = -1 if side == "l" else 1
    return VMobject(stroke_color=color, stroke_width=11).set_points_as_corners(
        [[-d * s * 0.7, s, 0], [d * s * 0.7, 0, 0], [-d * s * 0.7, -s, 0]])


def code_mark(s=1.0):
    """< / >: angle brackets around a slash."""
    sl = Line([0.18, 0.4, 0], [-0.18, -0.4, 0], stroke_color=CRIMSON, stroke_width=11)
    return VGroup(chev("l").shift(LEFT * 0.62), sl, chev("r").shift(RIGHT * 0.62)).scale(s)


def film_frame(w=1.6, h=1.1):
    c = card(w, h, INK, PAPER, 5, 0.12)
    tri = Triangle(stroke_width=0, fill_color=TEAL, fill_opacity=1).scale(min(w, h) * 0.2).rotate(-PI / 2).move_to(c)
    return VGroup(c, tri)


def topic_card(w, h):
    c = card(w, h, INK, PAPER, 4, 0.12)
    return VGroup(c, lines_block(3, w - 0.5, h=0.12, gap=0.2).move_to(c))


# ---- Week 8 drawn pieces -----------------------------------------------------------------------
def edge_card(w, h, color=SOFT, sw=8, r=0.14):
    """A card with a darker, thicker edge for drawn pieces (card() keeps the soft border for INK)."""
    return card(w, h, color, PAPER, sw, r)


def tag(text, color=TEAL, ls=48, ps=40, tint=0.5):
    return pchip(text, color, L(ls, ps), fw=L(None, 2.9), tint=tint)


def cursor(color, h=0.4):
    bar = Rectangle(width=0.08, height=h, stroke_width=0, fill_color=color, fill_opacity=1)
    flag = Rectangle(width=0.24, height=0.12, stroke_width=0, fill_color=color, fill_opacity=1)
    flag.next_to(bar, UP, buff=0, aligned_edge=LEFT)
    return VGroup(bar, flag)


def people(cols, rows, r=0.13, buff=0.17, color=TEAL):
    """People waiting are plain dots, never icons."""
    return VGroup(*[Dot(radius=r, color=color) for _ in range(cols * rows)]).arrange_in_grid(rows=rows, cols=cols, buff=buff)


def door(w, h):
    c = edge_card(w, h, SOFT, 9, 0.1)
    return VGroup(c, Dot(radius=0.11, color=SOFT).move_to(c.get_center() + RIGHT * w * 0.26))


def numball(n, r=0.3):
    d = Circle(radius=r, stroke_width=0, fill_color=interpolate_color(ManimColor(PAPER), ManimColor(TEAL), 0.35),
               fill_opacity=1)
    return VGroup(d, T(str(n), 40).move_to(d))


def ticket(w, h):
    """A plain drawn ticket: a notched card with two bars. No seller, no event."""
    c = edge_card(w, h, SLATE, 8, 0.14)
    stub = RoundedRectangle(corner_radius=0.08, width=w * 0.2, height=h - 0.26, stroke_width=0,
                            fill_color=SLATE, fill_opacity=1).move_to(c.get_center() + RIGHT * w * 0.33)
    bars = lines_block(2, w * 0.45, color=SOFT, h=0.19, gap=0.15).move_to(c.get_center() + LEFT * w * 0.14)
    return VGroup(c, stub, bars)


def idea_card(icon, label, color, w, h, ls=48):
    c = card(w, h, color, PAPER, 6, 0.18)
    icon.move_to(c.get_center() + UP * h * 0.18)
    t = fit(T(label, ls), w - 0.4).move_to(c.get_center() + DOWN * h * 0.26)
    return VGroup(c, icon, t)


# ---- Week 9 drawn pieces -----------------------------------------------------------------------
def pick_card(w=2.2, h=2.8):
    c = edge_card(w, h, SOFT, 7)
    return VGroup(c, lines_block(4, w - 0.55, color=SOFT, h=0.15, gap=0.28).move_to(c).set_z_index(2))


def named_page(name, w=2.6, h=3.3, ls=52):
    c = edge_card(w, h, SOFT, 7)
    t = fit(T(name, ls), w - 0.3).move_to(c.get_top() + DOWN * 0.62)
    ls_ = lines_block(5, w - 0.65, color=SOFT, h=0.2, gap=0.23).move_to(c.get_center() + DOWN * 0.45)
    return VGroup(c, ls_, t)


def key_icon(color=CRIMSON, s=1.0):
    ring = Circle(radius=0.27, stroke_color=color, stroke_width=11).shift(LEFT * 0.55)
    stem = Line(LEFT * 0.28, RIGHT * 0.62, stroke_color=color, stroke_width=12)
    t1 = Line(RIGHT * 0.34, RIGHT * 0.34 + DOWN * 0.3, stroke_color=color, stroke_width=11)
    t2 = Line(RIGHT * 0.6, RIGHT * 0.6 + DOWN * 0.3, stroke_color=color, stroke_width=11)
    return VGroup(ring, stem, t1, t2).scale(s)


def server_box(w=3.0, h=3.4):
    c = edge_card(w, h, SLATE, 9, 0.18)
    slots = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.08, width=w - 0.7, height=0.5, stroke_width=0,
                                             fill_color=LINE, fill_opacity=1)) for _ in range(3)]).arrange(DOWN, buff=0.35)
    for s_ in slots:
        s_.add(Dot(radius=0.09, color=TEAL).move_to(s_[0].get_right() + LEFT * 0.3))
    return VGroup(c, slots.move_to(c))


def reader(w=2.4, h=3.4):
    """A plain drawn card reader: a box with three waves. No agency, no mark."""
    c = edge_card(w, h, SLATE, 10, 0.3)
    waves = VGroup(*[Arc(radius=r, start_angle=-PI / 4, angle=PI / 2, stroke_color=TEAL, stroke_width=10,
                         arc_center=LEFT * 0.4) for r in (0.3, 0.62, 0.94)]).move_to(c)
    return VGroup(c, waves)


def meeting(day):
    """A table seen from above with people as plain dots."""
    c = card(5.0, 3.9, TEAL, PAPER, 6, 0.2)
    top = c.get_center() + DOWN * 0.4
    table = Ellipse(width=2.7, height=1.3, stroke_color=SOFT, stroke_width=9).move_to(top)
    dots = VGroup(*[Dot(top + np.array([1.85 * np.cos(a), 1.05 * np.sin(a), 0]), radius=0.17, color=TEAL)
                    for a in np.linspace(0, TAU, 6, endpoint=False)])
    t = T(day, 64).move_to(c.get_top() + DOWN * 0.55)
    return VGroup(c, table, dots, t)


def link_mark(color=TEAL):
    a = RoundedRectangle(corner_radius=0.17, width=0.62, height=0.34, stroke_color=color, stroke_width=8)
    b = a.copy().shift(RIGHT * 0.38)
    return VGroup(a, b)


def folder(label, w=3.0, h=2.3, color=SLATE):
    tab = RoundedRectangle(corner_radius=0.1, width=w * 0.42, height=0.5, stroke_width=0, fill_color=color, fill_opacity=1)
    body = card(w, h, color, PAPER, 9, 0.18)
    tab.move_to(body.get_corner(UL) + np.array([w * 0.25, 0.12, 0]))
    return VGroup(tab, body, T(label, 60).move_to(body))


def slides(w=3.2, h=2.2):
    back = VGroup(*[edge_card(w, h, SOFT, 7).shift((UP + RIGHT) * 0.2 * k) for k in (2, 1)])
    front = edge_card(w, h, TEAL, 9)
    title = RoundedRectangle(corner_radius=0.08, width=w * 0.6, height=0.26, stroke_width=0, fill_color=TEAL,
                             fill_opacity=1).move_to(front.get_top() + DOWN * 0.5)
    rows = lines_block(3, w - 0.9, color=SOFT, h=0.15, gap=0.27).move_to(front.get_center() + DOWN * 0.3)
    return VGroup(back, front, title, rows)


def word_box(text, color, w=4.4, h=1.45, size=60):
    c = card(w, h, color, PAPER, 8, 0.18)
    return VGroup(c, fit(T(text, size), w - 0.4).move_to(c))


def arrow(length=1.0, color=INK):
    return Arrow(LEFT * length / 2, RIGHT * length / 2, buff=0, color=color, stroke_width=9)


# ---- Week 9 portrait pieces (these replace the landscape ones above) ---------------------------
def STAGE(label):
    g = stage("")
    g[2].scale(0.7).move_to([-SX + 0.35, ST - 0.3, 0])
    t = fit(T(label, 36, INK), 2.75).move_to([0.3, ST - 0.3, 0])
    return VGroup(g, t)


def folder(label, w=1.5, h=0.85, color=SLATE):
    tab = RoundedRectangle(corner_radius=0.08, width=w * 0.42, height=0.32, stroke_width=0, fill_color=color, fill_opacity=1)
    body = card(w, h, color, PAPER, 9, 0.16)
    tab.move_to(body.get_corner(UL) + np.array([w * 0.25, 0.08, 0]))
    return VGroup(tab, body, T(label, 34).move_to(body))


def tag(text, color=TEAL, ps=40, tint=0.5):
    return pchip(text, color, ps, tint=tint)


def idea_row(icon, label, color, w=3.4, h=1.2):
    c = card(w, h, color, PAPER, 6, 0.18)
    icon.move_to(c.get_center() + LEFT * w * 0.36)
    t = fit(T(label, 36), w * 0.68).move_to(c.get_center() + RIGHT * w * 0.12)
    return VGroup(c, icon, t)


def pick_card(w=1.4, h=1.55):
    c = edge_card(w, h, SOFT, 7)
    return VGroup(c, lines_block(3, w - 0.4, color=SOFT, h=0.2, gap=0.19).move_to(c).set_z_index(2))


def pick_row(w=3.0, h=0.6):
    c = edge_card(w, h, SOFT, 7)
    return VGroup(c, lines_block(1, w - 0.7, color=SOFT, h=0.2, first=1.0).move_to(c).set_z_index(2))


def named_page(name, w=1.62, h=1.25):
    c = edge_card(w, h, SOFT, 7)
    t = fit(T(name, 42), w - 0.2).move_to(c.get_top() + DOWN * 0.36)
    ls_ = lines_block(2, w - 0.4, color=SOFT, h=0.2, gap=0.17).move_to(c.get_center() + DOWN * 0.28)
    return VGroup(c, ls_, t)


def deck_card(w=1.7, h=0.95):
    back = VGroup(*[edge_card(w, h, SOFT, 7).shift((UP + RIGHT) * 0.13 * k) for k in (2, 1)])
    front = edge_card(w, h, TEAL, 9)
    title = RoundedRectangle(corner_radius=0.08, width=w * 0.6, height=0.22, stroke_width=0, fill_color=TEAL,
                             fill_opacity=1).move_to(front.get_top() + DOWN * 0.3)
    row = RoundedRectangle(corner_radius=0.08, width=w * 0.7, height=0.2, stroke_width=0, fill_color=SOFT,
                           fill_opacity=1).move_to(front.get_bottom() + UP * 0.28)
    return VGroup(back, front, title, row)


def meeting(day):
    c = card(3.15, 1.85, TEAL, PAPER, 6, 0.2)
    top = c.get_center() + DOWN * 0.34
    table = Ellipse(width=1.5, height=0.6, stroke_color=SOFT, stroke_width=9).move_to(top)
    dots = VGroup(*[Dot(top + np.array([1.12 * np.cos(a), 0.48 * np.sin(a), 0]), radius=0.11, color=TEAL)
                    for a in np.linspace(0, TAU, 6, endpoint=False)])
    return VGroup(c, table, dots, T(day, 42).move_to(c.get_top() + DOWN * 0.44))


# ---------------------------------------------------------------------------------------------
@timed("B01")
class B01_ChoosingATopic(Scene):
    def construct(self):
        st = STAGE("choosing a topic")
        head = T("a topic I couldn't\nsettle on", 44)
        cards = VGroup(*[pick_card() for _ in range(4)]).arrange_in_grid(rows=2, cols=2, buff=0.25)
        none_ = tag("none of them\nconnected", CRIMSON, 40)
        column([head, cards, none_], 0.25, 0.2)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(head), FadeIn(cards, shift=UP * 0.1), rt=0.5)
        self.go(2.95, cards[0][0].animate.set_stroke(TEAL, 13), rt=0.3)
        self.go(3.85, cards[0][0].animate.set_stroke(SOFT, 7), cards[1][0].animate.set_stroke(TEAL, 13), rt=0.3)
        xs = VGroup(*[cross(0.4, CRIMSON, 15).move_to(c).set_z_index(3) for c in cards[:2]])
        self.go(4.8, cards[1][0].animate.set_stroke(SOFT, 7), FadeIn(xs, scale=0.6), FadeIn(none_), rt=0.35)
        c1 = card(3.2, 2.45, SLATE, PAPER, 6, 0.2)
        c2 = card(3.2, 2.45, CRIMSON, PAPER, 6, 0.2)
        VGroup(c1, c2).arrange(DOWN, buff=0.25).move_to([0, RCY, 0])
        i1 = people(4, 2, 0.17, 0.25).move_to(c1.get_center() + UP * 0.55)
        i2 = VGroup(film_frame(1.2, 0.85), film_frame(1.2, 0.85)).arrange(RIGHT, buff=0.25).move_to(c2.get_center() + UP * 0.55)
        l1 = T("already done by\nother fellows", 35).move_to(c1.get_center() + DOWN * 0.55)
        l2 = T("too close to my\nearlier videos", 35).move_to(c2.get_center() + DOWN * 0.55)
        self.go(6.1, *self.out(st), FadeIn(c1), FadeIn(i1), FadeIn(l1), rt=0.4)
        self.go(8.55, FadeIn(c2), FadeIn(i2), FadeIn(l2), rt=0.4)
        h3 = T("so many topics\nout there", 44)
        many = VGroup(*[edge_card(0.5, 0.42, SOFT, 6, 0.08) for _ in range(15)]).arrange_in_grid(rows=3, cols=5, buff=0.14)
        a = idea_row(star(0.3), "interests me", CRIMSON)
        b = idea_row(nodes_icon(1.2, 0.8).scale(0.45), "AI or STEM", SLATE)
        column([h3, many, a, b], 0.24, 0.2)
        self.go(11.5, *self.out(st), FadeIn(h3), FadeIn(many, shift=UP * 0.1), rt=0.45)
        self.go(14.1, FadeIn(a, shift=UP * 0.1), rt=0.35)
        self.go(16.35, FadeIn(b, shift=UP * 0.1), rt=0.35)
        h4 = T("so I kept\nre-choosing", 44)
        row = VGroup(*[pick_row() for _ in range(5)]).arrange(DOWN, buff=0.13)
        ok = tag("until one\nfelt right", TEAL, 40)
        column([h4, row, ok], 0.22, 0.2)
        self.go(18.7, *self.out(st), FadeIn(h4), FadeIn(row), rt=0.3)
        self.go(19.1, row[0][0].animate.set_stroke(CRIMSON, 13), rt=0.18)
        for k, t_ in ((1, 19.4), (2, 19.75), (3, 20.1)):
            self.go(t_, row[k - 1][0].animate.set_stroke(SOFT, 7), row[k][0].animate.set_stroke(CRIMSON, 13), rt=0.18)
        mark = VGroup(tick(0.13, TEAL, 12)).move_to(row[3]).set_z_index(3)
        self.go(20.45, row[3][0].animate.set_stroke(TEAL, 13), FadeOut(row[3][1]), FadeIn(mark, scale=0.6), FadeIn(ok), rt=0.35)
        self.finish()


@timed("B02")
class B02_TheTopic(Scene):
    def construct(self):
        st = STAGE("the topic")
        lab = T("I landed on", 44)
        title = T("What Happens\nWhen You Tap\nPay Twice?", 43)
        uline = Line(LEFT * 1.3, RIGHT * 1.3, stroke_color=CRIMSON, stroke_width=9)
        mine = tag("from my own life", TEAL, 40)
        column([lab, title, uline, mine], 0.42, 0.2)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(VGroup(lab, title, uline), shift=UP * 0.1), rt=0.5)
        self.go(2.95, FadeIn(mine), rt=0.35)
        where = T("on the Green\nLine in Boston", 38)
        ph = phone(1.05, 1.75)
        rd = reader(1.3, 1.75)
        gap = Rectangle(width=0.7, height=0.1, stroke_width=0, fill_opacity=0)
        left = VGroup(ph, gap, rd).arrange(RIGHT, buff=0)
        n1 = tag("1st\ntouch", SLATE, 36)
        n2 = tag("2nd\ntouch", CRIMSON, 36)
        taps = VGroup(n1, n2).arrange(RIGHT, buff=0.35)
        paid = word_box("paid once", TEAL, 2.7, 0.85, 42)
        column([where, left, taps, paid], 0.22, 0.2)
        hit = np.array([rd.get_left()[0] - ph.width / 2 - 0.03, ph.get_center()[1], 0])
        home = ph.get_center().copy()
        self.go(4.55, *self.out(st), FadeIn(where), FadeIn(ph), FadeIn(rd), rt=0.4)
        self.go(6.55, ph.animate.move_to(hit), rt=0.35)
        self.go(6.95, FadeIn(n1), rt=0.2)
        self.go(7.2, ph.animate.move_to(home), rt=0.3)
        self.go(7.55, ph.animate.move_to(hit), rt=0.3)
        self.go(7.9, FadeIn(n2), rt=0.2)
        self.go(8.85, FadeIn(paid, shift=UP * 0.1), rt=0.35)
        self.finish()


@timed("B03")
class B03_ReadingTheDocs(Scene):
    def construct(self):
        st = STAGE("reading the docs")
        head = T("the payment docs", 35)
        pages = [named_page(n) for n in ("Stripe", "Square", "PayPal")]
        more = card(1.62, 1.25, SLATE, PAPER, 8, 0.14)
        other = VGroup(more, T("other\nwebsites", 32).move_to(more))
        row = VGroup(*pages, other).arrange_in_grid(rows=2, cols=2, buff=0.12)
        why = tag("how do they\nstop a second\npayment?", TEAL, 32)
        column([head, row, why], 0.2, 0.2)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(head), rt=0.35)
        for t_, p in zip((1.7, 2.6, 3.2), pages):
            self.go(t_, FadeIn(p, shift=UP * 0.1), rt=0.35)
        self.go(4.25, FadeIn(other, shift=UP * 0.1), rt=0.35)
        self.go(5.65, FadeIn(why), rt=0.35)
        h2 = T("they all use\nthe same idea", 36)

        def request(label, h):
            c = card(3.2, h, SOFT, PAPER, 7, 0.16)
            t = T(label, 36).move_to(c.get_center() + LEFT * 0.45)
            return VGroup(c, t)

        r1, r2 = request("payment", 0.68), request("payment,\nagain", 1.15)
        reqs = VGroup(r1, r2).arrange(DOWN, buff=0.16)
        box = edge_card(3.0, 0.75, SLATE, 9, 0.18)
        srv = VGroup(box, T("server", 42).move_to(box))
        foot = tag("a unique key:\nsame payment", CRIMSON, 36)
        column([h2, reqs, srv, foot], 0.2, 0.2)
        keys = VGroup(*[key_icon(CRIMSON, 0.55).move_to(r[0].get_right() + LEFT * 0.52).set_z_index(2) for r in (r1, r2)])
        for k_, r in zip(keys, (r1, r2)):
            k_.scale(r[0].width / 3.2)
        self.go(8.7, *self.out(st), FadeIn(h2), FadeIn(reqs), FadeIn(srv), rt=0.4)
        self.go(10.95, FadeIn(keys, scale=0.6), rt=0.35)
        self.go(12.75, FadeIn(foot), rt=0.35)
        self.finish()


@timed("B04")
class B04_KeepingItHonest(Scene):
    def construct(self):
        st = STAGE("keeping it honest")
        srcs = VGroup(*[doc(1.4, 0.9, 2, lines=SOFT, lh=0.2) for _ in range(2)]).arrange(RIGHT, buff=0.25)
        left = VGroup(T("my sources", 40), srcs).arrange(DOWN, buff=0.18)
        frame = edge_card(3.2, 1.15, SLATE, 10, 0.2)
        bar = Line(frame.get_bottom() + UP * 0.25 + LEFT * 1.2, frame.get_bottom() + UP * 0.25 + RIGHT * 1.2,
                   stroke_color=LINE, stroke_width=10)
        knob = Dot(radius=0.1, color=SLATE).move_to(bar.get_start() + RIGHT * 0.8)
        says = fit(T("how: unknown", 40), 2.9)
        screen = VGroup(frame, bar, knob)
        right = VGroup(T("my video", 40), screen).arrange(DOWN, buff=0.18)
        says.move_to(frame.get_center() + UP * 0.12)
        no = tag("how my second\ntap was caught:\nnot explained", CRIMSON, 34)
        g = column([left, VGroup(right, says), no], 0.22, 0.2)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(left, shift=UP * 0.1), rt=0.5)
        self.go(1.2, FadeIn(no), rt=0.35)
        self.go(4.15, FadeIn(right, shift=LEFT * 0.2), rt=0.35)
        self.go(5.75, FadeIn(says), rt=0.35)
        h2 = T("words that said\ntoo much", 38)
        old = [word_box('"can\'t"', CRIMSON, 3.05, 0.65, 34), word_box('"after 24 hours"', CRIMSON, 3.05, 0.65, 34)]
        new = [word_box("don't keep every\nkey forever", TEAL, 3.2, 1.18, 34), word_box("at least\n24 hours", TEAL, 3.2, 1.18, 34)]
        xs = [cross(0.13, CRIMSON, 12).move_to(o[0].get_corner(UR)).set_z_index(3) for o in old]
        rows = [VGroup(VGroup(o, x_), n).arrange(DOWN, buff=0.1) for o, x_, n in zip(old, xs, new)]
        column([h2, *rows], 0.2, 0.2)
        foot = tag("changed to match\nthe sources", TEAL, 31).move_to(h2)
        self.go(8.65, *self.out(st), FadeIn(h2), *[FadeIn(r[1][0]) for r in rows], rt=0.4)
        self.go(11.75, FadeIn(rows[0][0][0], shift=UP * 0.1), rt=0.3)
        self.go(12.35, FadeIn(rows[0][0][1], scale=0.6), rt=0.25)
        self.go(12.85, FadeIn(rows[1][0][0], shift=UP * 0.1), rt=0.3)
        self.go(13.55, FadeIn(rows[1][0][1], scale=0.6), rt=0.25)
        self.go(13.9, *[FadeIn(r[1][1]) for r in rows], rt=0.3)
        self.go(15.2, FadeOut(h2), rt=0.2)
        self.go(15.45, FadeIn(foot), rt=0.35)
        self.finish()


@timed("B05")
class B05_Reporting(Scene):
    def construct(self):
        st = STAGE("reporting")
        head = T("every week", 46)
        mon, thu = meeting("Monday"), meeting("Thursday")
        fm = tag("fellow meetings", TEAL, 40)
        column([head, mon, thu, fm], 0.2, 0.2)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(head), FadeIn(mon[0:3]), FadeIn(thu[0:3]), rt=0.4)
        self.go(1.15, FadeIn(mon[3]), rt=0.25)
        self.go(1.75, FadeIn(thu[3]), rt=0.25)
        self.go(2.25, FadeIn(fm), rt=0.3)
        page = card(3.2, 1.7, INK, PAPER, 6, 0.18)
        pt = T("weekly report", 37).move_to(page.get_top() + DOWN * 0.4)
        body = lines_block(3, 2.5, color=SOFT, h=0.2, gap=0.17).move_to(page.get_center() + DOWN * 0.28)
        report = VGroup(page, pt, body)
        log = card(3.2, 1.45, SLATE, PAPER, 6, 0.18)
        lt = T("dated log", 42).move_to(log.get_top() + DOWN * 0.36)
        entries = VGroup(*[VGroup(Dot(radius=0.1, color=SLATE), lines_block(1, 2.1, color=SOFT, h=0.2, first=1.0))
                           .arrange(RIGHT, buff=0.2) for _ in range(2)]).arrange(DOWN, buff=0.18)
        entries.move_to(log.get_center() + DOWN * 0.27)
        links = card(3.2, 1.75, TEAL, PAPER, 6, 0.18)
        kt = T("links to the\nexact work", 40).move_to(links.get_top() + DOWN * 0.55)
        marks = VGroup(*[link_mark().scale(0.7) for _ in range(3)]).arrange(RIGHT, buff=0.35).move_to(links.get_center() + DOWN * 0.48)
        g1, g2 = VGroup(log, lt, entries), VGroup(links, kt, marks)
        column([report, g1, g2], 0.2, 0.2)
        self.go(3.8, *self.out(st), FadeIn(report, shift=UP * 0.1), FadeIn(log), FadeIn(links), rt=0.4)
        self.go(5.85, FadeIn(lt), FadeIn(entries), rt=0.35)
        self.go(6.95, FadeIn(kt), FadeIn(marks), rt=0.35)
        h3 = T("each week: its\nown presentation\nfolder", 33)
        f8, f9 = folder("week 8"), folder("week 9", color=TEAL)
        pair = VGroup(f8, f9).arrange(RIGHT, buff=0.2)
        d_ = VGroup(deck_card(), T("slide deck", 34)).arrange(DOWN, buff=0.14)
        ready = tag("ready to present", TEAL, 34)
        column([h3, pair, d_, ready], 0.16, 0.2)
        self.go(9.05, *self.out(st), FadeIn(h3), FadeIn(f8, shift=UP * 0.1), rt=0.4)
        self.go(10.0, FadeIn(f9, shift=UP * 0.1), rt=0.4)
        self.go(12.95, FadeIn(d_, shift=LEFT * 0.2), rt=0.35)
        self.go(14.55, FadeIn(ready), rt=0.35)
        self.finish()


@timed("B06")
class B06_Takeaway(Scene):
    def construct(self):
        st = STAGE("takeaway")
        head = T("which was\nharder?", 48)
        w1 = word_box("choosing\na topic", CRIMSON, 3.2, 2.2, 54)
        w2 = word_box("making\nthe video", TEAL, 2.2, 1.15, 34)
        column([head, w1, w2], 0.35, 0.2)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(head), FadeIn(w1, shift=DOWN * 0.2), rt=0.5)
        self.go(1.75, FadeIn(w2, shift=DOWN * 0.2), rt=0.35)
        h2 = T("a topic is\nready when", 46)
        ideas = [idea_row(star(0.3), "new for me", CRIMSON),
                 idea_row(people(3, 1, 0.08, 0.08), "nobody else\nhas done it", SLATE),
                 idea_row(tick(0.3, TEAL, 15), "I can check\nevery line", TEAL)]
        column([h2, *ideas], 0.25, 0.2)
        self.go(3.35, *self.out(st), FadeIn(h2), *[FadeIn(VGroup(i[0], i[1])) for i in ideas], rt=0.45)
        for t_, i in zip((5.35, 6.3, 7.7), ideas):
            self.go(t_, FadeIn(i[2], shift=UP * 0.1), rt=0.3)
        self.finish()
