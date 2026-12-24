"""Manim scenes for "Week 11 Progress" (Keya G.), 9:16.

Native portrait layouts of the six scenes in ../scenes.py: same cues and the same on-screen words wherever they fit, with
more line breaks and elements stacked top to bottom (a few labels are shortened or swapped; see SHOTLIST.md). Helpers are
the Week 10 progress video's portrait helpers. Simple drawn shapes only: no photos, no person icons (people are dots), no
company logos and no screenshots; code boxes hold "#" marks, never digits. Text stays above 86% of the height.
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

DUR = {"B01": 16.87, "B02": 16.49, "B03": 8.6, "B04": 18.13, "B05": 8.87, "B06": 8.51}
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
        t = T(label, lsize, lcol if lcol is not None else SOFT).move_to([0.5 if not PORTRAIT else 0.45, ST - 0.3, 0])
        fit(t, SW - 1.2)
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
    t = fit(T(label, 36, INK), 2.95).move_to([0.33, ST - 0.3, 0])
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
# ---- Week 10 drawn pieces (portrait) -----------------------------------------------------------
def net(w=2.0, h=1.7):
    cols = [3, 4, 2]
    pts = [[np.array([x, y, 0]) for y in np.linspace(h / 2 - 0.12, -h / 2 + 0.12, n)]
           for x, n in zip(np.linspace(-w / 2, w / 2, 3), cols)]
    ls = VGroup(*[Line(a, b, stroke_color=LINE, stroke_width=4) for l, r in zip(pts, pts[1:]) for a in l for b in r])
    ds = VGroup(*[Dot(p, radius=0.12, color=TEAL) for layer in pts for p in layer])
    return VGroup(ls, ds)


def feed_phone():
    ph = phone(1.15, 1.75, SLATE)
    posts = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.85, height=0.36, stroke_width=0, fill_color=LINE,
                                      fill_opacity=1) for _ in range(3)]).arrange(DOWN, buff=0.1)
    return VGroup(ph, posts.move_to(ph[0].get_center() + DOWN * 0.08))


def upright(w=1.0, h=1.6, color=SOFT):
    c = edge_card(w, h, color, 8, 0.16)
    tri = Triangle(stroke_width=0, fill_color=color, fill_opacity=1).scale(w * 0.18).rotate(-PI / 2).move_to(c)
    return VGroup(c, tri)


def bulb():
    c = Circle(radius=0.5, stroke_width=0, fill_color=GOLD, fill_opacity=1)
    rays = VGroup(*[Line(0.72 * np.array([np.cos(a), np.sin(a), 0]), 1.05 * np.array([np.cos(a), np.sin(a), 0]),
                         stroke_color=GOLD, stroke_width=10) for a in np.linspace(0, TAU, 8, endpoint=False)])
    return VGroup(c, rays)


def table(day):
    """A table seen from above with people as dots. No enclosing box: the day name arrives after the drawing."""
    t = Ellipse(width=1.75, height=0.8, stroke_color=SOFT, stroke_width=9)
    dots = VGroup(*[Dot(np.array([1.25 * np.cos(a), 0.68 * np.sin(a), 0]), radius=0.12, color=TEAL)
                    for a in np.linspace(0, TAU, 6, endpoint=False)])
    pic = VGroup(t, dots)
    name = T(day, 42).next_to(pic, DOWN, buff=0.1)
    return VGroup(pic, name)


def down(length=0.4, color=INK):
    return Arrow(UP * length / 2, DOWN * length / 2, buff=0, color=color, stroke_width=8,
                 max_tip_length_to_length_ratio=0.45, max_stroke_width_to_length_ratio=30)


# ---- Week 11 portrait pieces -------------------------------------------------------------------
def code_grid(rows=2, cols=3, bw=0.56, pattern=(1, 0, 1, 1, 0, 1), size=40):
    """Six code boxes in two rows of three, holding '#' marks, never digits. The pattern only tints some boxes."""
    cells = []
    for k in range(rows * cols):
        on = pattern[k % len(pattern)]
        b = RoundedRectangle(corner_radius=0.09, width=bw, height=bw * 1.15, stroke_color=TEAL if on else BORDER,
                             stroke_width=6, fill_color=interpolate_color(ManimColor(PAPER), ManimColor(TEAL), 0.3 if on else 0.0),
                             fill_opacity=1)
        cells.append(VGroup(b, T("#", size).move_to(b)))
    return VGroup(*cells).arrange_in_grid(rows=rows, cols=cols, buff=bw * 0.2)


def code_row(n=6, bw=0.44, pattern=(1, 0, 1, 1, 0, 1), size=32):
    cells = []
    for k in range(n):
        on = pattern[k % len(pattern)]
        b = RoundedRectangle(corner_radius=0.08, width=bw, height=bw * 1.2, stroke_color=TEAL if on else BORDER,
                             stroke_width=5, fill_color=interpolate_color(ManimColor(PAPER), ManimColor(TEAL), 0.3 if on else 0.0),
                             fill_opacity=1)
        cells.append(VGroup(b, T("#", size).move_to(b)))
    return VGroup(*cells).arrange(RIGHT, buff=bw * 0.16)


def plane(s=1.0, color=INK):
    def poly(pts):
        return Polygon(*[[x, y, 0] for x, y in pts], stroke_width=0, fill_color=color, fill_opacity=1)
    fus = poly([(-1.0, 0.13), (0.55, 0.13), (1.0, 0.0), (0.55, -0.13), (-1.0, -0.13)])
    wing = poly([(0.15, 0.1), (-0.35, 0.95), (-0.72, 0.95), (-0.35, 0.1)])
    wing2 = poly([(0.15, -0.1), (-0.35, -0.95), (-0.72, -0.95), (-0.35, -0.1)])
    tail = poly([(-0.78, 0.1), (-1.08, 0.5), (-1.3, 0.5), (-1.12, 0.1)])
    tail2 = poly([(-0.78, -0.1), (-1.08, -0.5), (-1.3, -0.5), (-1.12, -0.1)])
    return VGroup(fus, wing, wing2, tail, tail2).scale(s)


def phone_codes(w=2.4, h=2.6, pattern=(1, 0, 1, 1, 0, 1), label=None):
    ph = phone(w, h, SLATE)
    g = code_grid(2, 3, (w - 0.8) / 3.6, pattern, 36)
    g.move_to(ph[0].get_center() + DOWN * (0.12 if not label else 0.25))
    parts = [ph, g]
    if label:
        parts.append(T(label, 38).move_to(ph[0].get_center() + UP * (h * 0.3)))
    return VGroup(*parts)


def cross_card(text, w, h, size=40, color=CRIMSON):
    """A word card with its cross INSIDE the card, at the right, with a clear gap from every edge."""
    c = card(w, h, color, PAPER, 8, 0.18)
    t = fit(T(text, size), w - 1.6).move_to(c.get_center() + LEFT * 0.45)
    x = cross(0.2, CRIMSON, 10).move_to(c.get_right() + LEFT * 0.62)
    return VGroup(VGroup(c, t), x)


def format_chip(text, w, h, color=SOFT, size=36):
    c = edge_card(w, h, color, 7, 0.14)
    return VGroup(c, fit(T(text, size), w - 0.3).move_to(c))


# ---------------------------------------------------------------------------------------------
@timed("B01")
class B01_ChoosingATopic(Scene):
    def construct(self):
        st = STAGE("choosing a topic")
        # 1. choosing a topic took several rounds; done by other fellows (3.3); didn't feel right (5.7)
        head = T("choosing a\ntopic took\nseveral rounds", 40)
        cards = [topic_card(0.58, 1.1) for _ in range(5)]
        row = VGroup(*cards).arrange(RIGHT, buff=0.1)
        t1 = tag("done by other\nfellows", CRIMSON, 38)
        t2 = tag("didn't feel\nright", CRIMSON, 38)
        column([head, row, t1, t2], 0.3, 0.3)
        cs = cards[0].width * 0.2
        x1 = [cross(cs, CRIMSON, 9).move_to(cards[i]) for i in (0, 2)]
        x2 = cross(cs, CRIMSON, 9).move_to(cards[3])
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.25, FadeIn(head), rt=0.4)
        for k, t_ in enumerate((1.5, 1.8, 2.1, 2.4, 2.7)):
            self.go(t_, FadeIn(cards[k], shift=UP * 0.1), rt=0.25)
        self.go(3.3, FadeIn(x1[0], scale=0.6), FadeIn(x1[1], scale=0.6), FadeIn(t1), rt=0.3)
        self.go(5.7, FadeIn(x2, scale=0.6), FadeIn(t2), rt=0.3)
        # 2. a clear rule for myself (7.6): tech or AI topics only (9.8), the card and its words together
        h2 = T("a clear rule\nfor myself", 50)
        rc = card(3.4, 2.6, TEAL, PAPER, 8, 0.2)
        rt_ = T("my rule", 40, SOFT).move_to(rc.get_top() + DOWN * 0.45)
        rw = T("tech or AI\ntopics only", 46).move_to(rc.get_center() + DOWN * 0.3)
        rule = VGroup(rc, rt_, rw)
        column([h2, rule], 0.6, 0.3)
        fin = h2.copy()
        h2.move_to([0, RCY, 0])
        self.go(7.3, *self.out(st), FadeIn(h2), rt=0.35)
        self.go(9.35, h2.animate.move_to(fin), FadeIn(rule, shift=UP * 0.1), rt=0.5)
        # 3. that led me to something I use (12.4); all the time (13.8); the authenticator app on my phone (15.0)
        h3 = T("that led me to\nsomething I use", 40)
        ph = phone_codes(2.3, 2.3, (1, 0, 1, 1, 0, 1))
        use = tag("all the time", TEAL, 40)
        app = word_box("the authenticator\napp on my phone", SLATE, 3.4, 1.35, 36)
        column([h3, ph, use], 0.4, 0.3)
        self.go(12.1, *self.out(st), FadeIn(h3), FadeIn(ph, shift=UP * 0.1), rt=0.35)
        self.go(13.2, FadeIn(use), rt=0.3)
        g3 = VGroup(ph.copy(), use.copy(), app.copy()).arrange(DOWN, buff=0.35)
        g3.move_to([0, RCY, 0])
        app.move_to(g3[2])
        self.go(13.85, FadeOut(h3), ph.animate.move_to(g3[0]), use.animate.move_to(g3[1]), FadeIn(app, shift=UP * 0.1), rt=0.4)
        self.finish()


@timed("B02")
class B02_Reading(Scene):
    def construct(self):
        st = STAGE("reading")
        # 1. then I read (0.2); Google's (0.5), Microsoft's (1.1) help pages (1.9); GitHub's docs (4.6)
        head = T("then I read", 46)

        def src_card(name, sub):
            c = card(3.3, 1.35, SOFT, PAPER, 7, 0.16)
            return VGroup(c, T(name, 46).move_to(c.get_center() + UP * 0.27), T(sub, 36, SOFT).move_to(c.get_center() + DOWN * 0.32))
        pages = [src_card("Google", "help pages"), src_card("Microsoft", "help pages"), src_card("GitHub", "docs")]
        column([head, *pages], 0.25, 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.25, FadeIn(head), rt=0.3)
        self.go(0.55, FadeIn(pages[0], shift=UP * 0.1), rt=0.3)
        self.go(1.1, FadeIn(pages[1], shift=UP * 0.1), rt=0.3)
        self.go(4.4, FadeIn(pages[2], shift=UP * 0.1), rt=0.3)
        # 2. and TOTP (6.1), the standard (7.6) behind these codes (8.4)
        tw = word_box("TOTP", TEAL, 3.0, 0.95, 60)
        sc_ = card(3.3, 1.3, SOFT, PAPER, 7, 0.16)
        std = VGroup(sc_, T("the standard", 40).move_to(sc_.get_top() + DOWN * 0.38),
                     lines_block(2, 2.2, color=LINE, h=0.13, gap=0.17).move_to(sc_.get_center() + DOWN * 0.22))
        codes = VGroup(card(3.3, 1.45, SLATE, PAPER, 7, 0.18))
        cg = code_row(6, 0.42, (0, 1, 1, 0, 1, 1), 37).move_to(codes[0].get_center() + UP * 0.28)
        cl = T("these codes", 38).move_to(codes[0].get_bottom() + UP * 0.4)
        codes = VGroup(codes[0], cg, cl)
        a1, a2 = down(0.35), down(0.35)
        col = VGroup(tw, a1, std, a2, codes).arrange(DOWN, buff=0.2)
        column([col], 0.3, 0.3)
        self.go(5.7, *self.out(st), FadeIn(tw, shift=UP * 0.1), rt=0.35)
        self.go(6.85, FadeIn(a1), FadeIn(std, shift=UP * 0.1), rt=0.3)
        self.go(7.5, FadeIn(a2), FadeIn(codes), rt=0.3)
        # 3. the standard was the hardest to read (10.9); so I focused on (12.4) the 30-second steps (13.8) and the shared secret (15.4)
        h3 = T("the standard\nwas the hardest\nto read", 40)
        pc_ = card(3.3, 1.3, SOFT, PAPER, 7, 0.16)
        pg = VGroup(pc_, T("the standard", 40).move_to(pc_.get_top() + DOWN * 0.38),
                    lines_block(2, 2.2, color=LINE, h=0.13, gap=0.17).move_to(pc_.get_center() + DOWN * 0.22))
        hard = tag("hardest\nto read", CRIMSON, 40)
        column([h3, pg, hard], 0.35, 0.3)
        self.go(9.8, *self.out(st), FadeIn(h3), FadeIn(pg, shift=UP * 0.1), rt=0.35)
        self.go(10.7, FadeIn(hard), rt=0.3)
        fo = tag("so I focused on", TEAL, 40)
        k1 = VGroup(card(3.3, 2.0, TEAL, PAPER, 7, 0.18), VGroup(clock(0.38, SLATE), T("the 30-second\nsteps", 40)).arrange(DOWN, buff=0.2))
        k1[1].move_to(k1[0])
        k2 = VGroup(card(3.3, 2.0, TEAL, PAPER, 7, 0.18), VGroup(key_icon(TEAL, 0.7), T("the shared\nsecret", 40)).arrange(DOWN, buff=0.25))
        k2[1].move_to(k2[0])
        column([fo, k1, k2], 0.4, 0.3)
        self.go(12.0, *self.out(st), FadeIn(fo), rt=0.35)
        self.go(13.35, FadeIn(k1, shift=UP * 0.1), rt=0.3)
        self.go(15.2, FadeIn(k2, shift=UP * 0.1), rt=0.3)
        self.finish()


@timed("B03")
class B03_Testing(Scene):
    def construct(self):
        st = STAGE("testing it myself")
        # I also tested it myself (0.4); airplane mode (2.4); kept making new codes (4.9, 5.4, 5.7); never knew ... offline (6.8)
        head = T("I tested it\nmyself", 44)
        ph = phone_codes(2.4, 2.4, (1, 0, 1, 1, 0, 1), "my phone")
        air = VGroup(card(3.3, 1.35, CRIMSON, PAPER, 7, 0.18), plane(0.3, INK), T("airplane\nmode", 36))
        VGroup(air[1], air[2]).arrange(RIGHT, buff=0.4).move_to(air[0])
        column([head, ph, air], 0.3, 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.3, FadeIn(head), FadeIn(ph, shift=UP * 0.1), rt=0.4)
        self.go(2.25, FadeIn(air, shift=UP * 0.1), rt=0.35)
        # 2. new codes
        chip = VGroup(card(3.3, 0.8, CRIMSON, PAPER, 7, 0.18), T("airplane mode", 36))
        chip[1].move_to(chip[0])
        ncl = T("new codes", 40)
        rows = [code_row(6, 0.4, p, 37) for p in ((0, 1, 1, 0, 1, 1), (1, 1, 0, 1, 0, 0), (0, 0, 1, 1, 1, 0))]
        nc = VGroup(*[VGroup(card(3.3, 0.62, TEAL, PAPER, 6, 0.16), r) for r in rows])
        for g, r in zip(nc, rows):
            r.move_to(g[0])
        nc.arrange(DOWN, buff=0.1)
        nk = tag("I never knew\nit could\nwork offline", TEAL, 38)
        column([chip, ncl, nc, nk], 0.15, 0.3)
        self.go(4.55, *self.out(st), FadeIn(chip), FadeIn(ncl), FadeIn(nc[0], scale=0.9), rt=0.3)
        self.go(5.1, FadeIn(nc[1], scale=0.9), rt=0.25)
        self.go(5.6, FadeIn(nc[2], scale=0.9), rt=0.25)
        self.go(6.7, FadeIn(nk), rt=0.3)
        self.finish()


@timed("B04")
class B04_CheckingTheFacts(Scene):
    def construct(self):
        st = STAGE("checking the facts")
        # 1. I checked every line (0.2) against my sources (1.4)
        head = T("I checked\nevery line", 46)
        mine = card(3.3, 1.7, TEAL, PAPER, 8, 0.18)
        mt = T("my script", 40).move_to(mine.get_top() + DOWN * 0.38)
        rows = VGroup(*[lines_block(1, 1.7, color=SOFT, h=0.15, first=1.0) for _ in range(3)]).arrange(DOWN, buff=0.2)
        rows.move_to(mine.get_center() + DOWN * 0.3 + LEFT * 0.35)
        ticks = VGroup(*[tick(0.15, TEAL, 8).move_to([mine.get_right()[0] - 0.5, r.get_y(), 0]) for r in rows])
        mine_g = VGroup(mine, mt, rows)
        srcs = card(3.3, 1.7, SOFT, PAPER, 8, 0.18)
        stt = T("my sources", 40).move_to(srcs.get_top() + DOWN * 0.38)
        sl = lines_block(3, 2.4, color=SOFT, h=0.15, gap=0.2).move_to(srcs.get_center() + DOWN * 0.3)
        srcs_g = VGroup(srcs, stt, sl)
        whole = VGroup(head, mine_g, srcs_g).arrange(DOWN, buff=0.3)
        rows.move_to(mine.get_center() + DOWN * 0.3 + LEFT * 0.35)
        for t_, r in zip(ticks, rows):
            t_.move_to([mine.get_right()[0] - 0.5, r.get_y(), 0])
        full = VGroup(whole, ticks)
        grow(full, RW - 0.2, RH - 0.1)
        full.move_to([0, RCY, 0])
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.22, FadeIn(whole), rt=0.3)
        for k, t_ in enumerate((0.6, 0.9, 1.2)):
            self.go(t_, FadeIn(ticks[k], scale=0.6), rt=0.2)
        # 2. I changed the words that said more than they did (2.6); "GitHub keeps the secret" (6.0) became (7.0) "the website keeps the secret" (7.9)
        h2 = T("I changed\nthe words that\nsaid more\nthan they did", 38)
        column([h2], 0.3, 0.3)
        old = cross_card('"GitHub\nkeeps the\nsecret"', 3.4, 1.9, 36)
        new = word_box('"the website\nkeeps the\nsecret"', TEAL, 3.4, 1.9, 36)
        ar = down(0.5)
        tr = VGroup(old, ar, new).arrange(DOWN, buff=0.25)
        column([tr], 0.3, 0.3)
        self.go(2.5, *self.out(st), FadeIn(h2), rt=0.4)
        self.go(5.8, FadeOut(h2), FadeIn(old[0]), rt=0.3)
        self.go(6.95, FadeIn(old[1], scale=0.6), rt=0.25)
        self.go(7.7, FadeIn(ar), FadeIn(new, shift=UP * 0.1), rt=0.3)
        # 3. the one step of slack (10.2) is for network delay (11.4), not slow typing (12.6)
        h3 = T("the one step\nof slack", 46)
        slots = VGroup(*[RoundedRectangle(corner_radius=0.1, width=0.7, height=0.7, stroke_color=BORDER, stroke_width=6,
                                          fill_color=PAPER if k != 2 else interpolate_color(ManimColor(PAPER), ManimColor(TEAL), 0.4),
                                          fill_opacity=1) for k in range(4)]).arrange(RIGHT, buff=0.12)
        nd = word_box("network delay", TEAL, 3.3, 1.0, 40)
        stv = cross_card("slow\ntyping", 3.3, 1.4, 42)
        column([h3, slots, nd, stv], 0.35, 0.3)
        self.go(10.0, *self.out(st), FadeIn(h3), FadeIn(slots, shift=UP * 0.1), rt=0.35)
        self.go(11.3, FadeIn(nd, shift=UP * 0.1), rt=0.3)
        self.go(12.6, FadeIn(stv[0]), rt=0.3)
        self.go(13.3, FadeIn(stv[1], scale=0.6), rt=0.25)
        # 4. Google says (14.4) codes depend on (14.9) the correct time (16.3), not need it (17.3)
        h4 = T("Google says\ncodes", 46)
        dep = word_box('"depend on"\nthe correct\ntime', TEAL, 3.4, 2.1, 36)
        nt = T("not", 42)
        nee = cross_card('"need"', 3.3, 1.1, 42)
        column([h4, dep, nt, nee], 0.3, 0.3)
        self.go(14.2, *self.out(st), FadeIn(h4), rt=0.35)
        self.go(14.75, FadeIn(dep, shift=UP * 0.1), rt=0.3)
        self.go(17.0, FadeIn(nt), FadeIn(nee[0]), rt=0.25)
        self.go(17.45, FadeIn(nee[1], scale=0.6), rt=0.25)
        self.finish()


@timed("B05")
class B05_TheWeek(Scene):
    def construct(self):
        st = STAGE("the week")
        # 1. this week (0.1), I joined our Monday (1.3) fellow meeting (1.5)
        h1 = T("this week, I\njoined our", 46)
        mt = meeting("Monday")
        fm = tag("fellow\nmeeting", TEAL, 40)
        column([h1, mt, fm], 0.4, 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.22, FadeIn(h1), rt=0.3)
        self.go(1.1, FadeIn(mt, shift=UP * 0.1), rt=0.35)
        self.go(1.75, FadeIn(fm), rt=0.3)
        # 2. I made two videos (3.3): my explainer (4.85) and progress update (5.7)
        h2 = T("I made two\nvideos", 48)

        def vrow(label):
            ff = film_frame(1.2, 0.85)
            return VGroup(ff, T(label, 40)).arrange(RIGHT, buff=0.3)
        ex, pr = vrow("my explainer"), vrow("progress update")
        pr2 = VGroup(film_frame(1.2, 0.85), T("progress\nupdate", 40)).arrange(RIGHT, buff=0.3)
        ex = VGroup(film_frame(1.2, 0.85), T("my\nexplainer", 40)).arrange(RIGHT, buff=0.3)
        both = VGroup(ex, pr2).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        column([h2, both], 0.6, 0.3)
        self.go(3.0, *self.out(st), FadeIn(h2), rt=0.35)
        self.go(3.5, FadeIn(ex, shift=UP * 0.1), FadeIn(pr2, shift=UP * 0.1), rt=0.35)
        # 3. each in landscape (7.2) and vertical (8.15)
        def vcard(title):
            c = card(3.4, 2.15, SOFT, PAPER, 7, 0.18)
            t = T(title, 34).move_to(c.get_top() + DOWN * 0.42)
            ls = format_chip("landscape", 2.7, 0.62, SOFT, 36).move_to(c.get_center() + DOWN * 0.1)
            vs = format_chip("vertical", 2.7, 0.62, SLATE, 36).move_to(c.get_center() + DOWN * 0.82)
            return VGroup(c, t), ls, vs
        (c1, l1, v1), (c2, l2, v2) = vcard("my explainer"), vcard("progress update")
        c1g = VGroup(c1, l1, v1)
        c2g = VGroup(c2, l2, v2)
        col = VGroup(c1g, c2g).arrange(DOWN, buff=0.3)
        column([col], 0.3, 0.3)
        self.go(6.85, *self.out(st), FadeIn(c1), FadeIn(c2), rt=0.3)
        self.go(7.2, FadeIn(l1), FadeIn(l2), rt=0.2)
        self.go(8.15, FadeIn(v1), FadeIn(v2), rt=0.2)
        self.finish()


@timed("B06")
class B06_Takeaway(Scene):
    def construct(self):
        st = STAGE("takeaway")
        # 1. I use these codes (0.1) all the time (0.8), but I never knew how they worked (1.9)
        h1 = T("I use these\ncodes", 46)
        ph = phone_codes(2.4, 2.4, (1, 0, 1, 1, 0, 1))
        use = tag("all the time", TEAL, 40)
        column([h1, ph, use], 0.4, 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.22, FadeIn(h1), FadeIn(ph, shift=UP * 0.1), rt=0.35)
        self.go(0.85, FadeIn(use), rt=0.3)
        nkc = card(3.3, 3.7, CRIMSON, PAPER, 8, 0.2)
        nk = VGroup(nkc, T("?", 110, CRIMSON).move_to(nkc.get_center() + UP * 1.05),
                    T("I never knew\nhow they\nworked", 40).move_to(nkc.get_center() + DOWN * 0.7))
        column([nk], 0.3, 0.3)
        self.go(1.75, *self.out(st), FadeIn(nk, shift=UP * 0.1), rt=0.3)
        # 2. now I know (3.8): my phone makes them itself (4.9) from a shared secret (6.3) and the time (6.8)
        h2 = T("now I know:\nmy phone makes\nthem itself", 42)
        ph2 = phone_codes(2.3, 2.1, (0, 1, 1, 0, 1, 1))
        column([h2, ph2], 0.4, 0.3)
        sec = VGroup(card(3.3, 1.1, TEAL, PAPER, 7, 0.18),
                     VGroup(key_icon(TEAL, 0.6), T("a shared\nsecret", 38)).arrange(RIGHT, buff=0.3))
        sec[1].move_to(sec[0])
        tm = VGroup(card(3.3, 1.0, TEAL, PAPER, 7, 0.18),
                    VGroup(clock(0.32, SLATE), T("the time", 40)).arrange(RIGHT, buff=0.3))
        tm[1].move_to(tm[0])
        ar = down(0.4)
        fin = VGroup(sec, tm, ar, ph2.copy()).arrange(DOWN, buff=0.15)
        fit(fin, RW - 0.1, RH - 0.1)
        fin.move_to([0, RCY, 0])
        self.go(3.55, *self.out(st), FadeIn(h2), FadeIn(ph2, shift=UP * 0.1), rt=0.35)
        self.go(6.0, FadeOut(h2), ph2.animate.move_to(fin[3]).scale(fin[3].height / ph2.height), FadeIn(sec, shift=DOWN * 0.1), FadeIn(ar), rt=0.5)
        self.go(6.75, FadeIn(tm, shift=DOWN * 0.1), rt=0.3)
        self.finish()
