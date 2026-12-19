"""Manim scenes for "Week 10 Progress" (Keya G.).

One scene per Manim beat in beat_sheet.json:
B01_ChoosingATopic      from my own life, the question, the check against other fellows' videos, the link to AI
B02_Reading             Apple, Google and Amazon as plain-text pages, then an assistant waiting for its wake word
B03_CheckingTheFacts    every line checked, two wordings changed, one line taken out
B04_HoldingToTheRules   a skipped check, the rule, the real fix
B05_TheWeek             the Monday and Thursday meetings, two videos in two formats
B06_Takeaway            question, reading, answer, and a check that isn't skipped

Simple drawn shapes only, in the same style as the Week 9 progress video (same helpers): no photos, no person icons
(people are dots), no company logos and no app or ad screenshots. Company names are plain text. No dates on screen.
Scene length comes from actual_duration_s in beat_sheet.json. The go() times are word timings measured from each beat's
narration audio (faster-whisper), so re-check them if that audio is regenerated.

PORTRAIT: this file is the 16:9 layout. The 9:16 layouts are made later, in vertical/.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).resolve().parent
PORTRAIT = False

# Portrait sync: Manim CE takes pixel dims from -r W,H but leaves frame_width at the 16:9 default.
if PORTRAIT:
    try:
        _pw, _ph = config.pixel_width, config.pixel_height
        if _pw and _ph and abs(config.frame_width - config.frame_height * _pw / _ph) > 0.01:
            config.frame_width = config.frame_height * (_pw / _ph)
    except Exception:
        pass

DUR = {"B01": 19.18, "B02": 14.27, "B03": 17.05, "B04": 13.29, "B05": 11.31, "B06": 7.83}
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


# ---- Week 10 drawn pieces ----------------------------------------------------------------------
def net(w=4.2, h=2.9):
    """A small drawn neural network: three layers of dots and the lines between them."""
    cols = [3, 4, 2]
    pts = [[np.array([x, y, 0]) for y in np.linspace(h / 2 - 0.2, -h / 2 + 0.2, n)]
           for x, n in zip(np.linspace(-w / 2, w / 2, 3), cols)]
    ls = VGroup(*[Line(a, b, stroke_color=LINE, stroke_width=4) for l, r in zip(pts, pts[1:]) for a in l for b in r])
    ds = VGroup(*[Dot(p, radius=0.2, color=TEAL) for layer in pts for p in layer])
    return VGroup(ls, ds)


def feed_phone():
    ph = phone(2.4, 4.0, SLATE)
    posts = VGroup(*[RoundedRectangle(corner_radius=0.12, width=1.8, height=0.88, stroke_width=0, fill_color=LINE,
                                      fill_opacity=1) for _ in range(3)]).arrange(DOWN, buff=0.18)
    return VGroup(ph, posts.move_to(ph[0].get_center() + DOWN * 0.15))


def upright(w=1.8, h=3.1, color=SOFT):
    """A drawn vertical video: a tall frame with a play mark."""
    c = edge_card(w, h, color, 8, 0.2)
    tri = Triangle(stroke_width=0, fill_color=color, fill_opacity=1).scale(w * 0.18).rotate(-PI / 2).move_to(c)
    return VGroup(c, tri)


def bulb():
    c = Circle(radius=0.5, stroke_width=0, fill_color=GOLD, fill_opacity=1)
    rays = VGroup(*[Line(0.72 * np.array([np.cos(a), np.sin(a), 0]), 1.05 * np.array([np.cos(a), np.sin(a), 0]),
                         stroke_color=GOLD, stroke_width=10) for a in np.linspace(0, TAU, 8, endpoint=False)])
    return VGroup(c, rays)


# ---------------------------------------------------------------------------------------------
@timed("B01")
class B01_ChoosingATopic(Scene):
    def construct(self):
        st = STAGE("choosing a topic")
        # 1. from my own life (0.2); a trip (3.6), something to buy (4.1); in my feed (6.5)
        head = T("from my own life", 64)
        trip = word_box("a trip", SLATE, 4.6, 1.5, 60)
        buy = word_box("something\nto buy", CRIMSON, 4.6, 2.0, 56)
        talk = VGroup(trip, buy).arrange(DOWN, buff=0.5)
        fp = feed_phone()
        fl = T("my feed", 56)
        feed = VGroup(fp, fl).arrange(DOWN, buff=0.25)
        ar = arrow(1.6)
        column([head, VGroup(talk, ar, feed).arrange(RIGHT, buff=0.7)], 0.45, 0.35)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.25, FadeIn(head), FadeIn(fp[0]), rt=0.5)
        self.go(3.5, FadeIn(trip, shift=UP * 0.1), rt=0.3)
        self.go(4.1, FadeIn(buy, shift=UP * 0.1), rt=0.3)
        self.go(6.45, FadeIn(ar), FadeIn(fp[1]), FadeIn(fl), rt=0.35)
        # 2. so I asked (7.8): is my phone always listening? (8.9)
        h2 = T("so I asked", 56)
        ph = phone(2.3, 3.9, SLATE)
        wv = wave(13, 4.2, 2.4, TEAL).set_z_index(2)
        q = T("is my phone\nalways listening?", 76)
        column([h2, VGroup(ph, wv).arrange(RIGHT, buff=0.7), q], 0.4, 0.35)
        self.go(7.65, *self.out(st), FadeIn(h2), FadeIn(ph), FadeIn(wv), rt=0.35)
        self.go(8.8, FadeIn(q, shift=UP * 0.1), rt=0.35)
        # 3. I checked (11.1) that no other fellow had made this video (11.8)
        h3 = T("I checked", 60)
        folders = VGroup(*[folder("", 2.55, 2.1) for _ in range(4)]).arrange(RIGHT, buff=0.4)
        for f in folders:
            f.add(lines_block(3, 1.7, color=SOFT, h=0.17, gap=0.25).move_to(f[1]))
        ok = tag("no other fellow had made this video", TEAL, 56, 40)
        column([h3, folders, ok], 0.65, 0.35)
        self.go(10.9, *self.out(st), FadeIn(h3), FadeIn(folders, shift=UP * 0.1), rt=0.35)
        self.go(11.75, FadeIn(ok), rt=0.35)
        # 4. it connects to AI (14.1): a small neural network (16.8) to hear its name (18.2)
        h4 = T("it connects to AI", 64)
        w4 = wave(9, 2.9, 2.0, SLATE, seed=7)
        n4 = net(3.8, 3.0)
        nl = T("a small\nneural network", 50)
        mid = VGroup(n4, nl).arrange(DOWN, buff=0.3)
        name = word_box("its name", TEAL, 3.5, 1.7, 60)
        row = VGroup(w4, arrow(0.9), mid, arrow(0.9), name).arrange(RIGHT, buff=0.35)
        for i in (0, 1, 3, 4):
            row[i].set_y(n4.get_y())
        column([h4, row], 0.6, 0.3)
        self.go(13.85, *self.out(st), FadeIn(h4), FadeIn(w4), FadeIn(n4), rt=0.35)
        self.go(15.9, FadeIn(row[1]), FadeIn(nl), rt=0.35)
        self.go(18.05, FadeIn(row[3]), FadeIn(name, shift=LEFT * 0.2), rt=0.35)
        self.finish()


@timed("B02")
class B02_Reading(Scene):
    def construct(self):
        st = STAGE("reading")
        # 1. Apple (0.8), Google (1.6), Amazon (2.1); posts about Hey Siri (4.2), help page (6.3), pages about Echo (8.8)
        head = T("then I read what they say", 64)
        pages = [named_page(n, 4.0, 3.5, 60) for n in ("Apple", "Google", "Amazon")]
        labs = [T(s, 48) for s in ('posts about\n"Hey Siri"', 'help page for\n"Hey Google"', "pages about\nEcho")]
        cols = VGroup(*[VGroup(p, l).arrange(DOWN, buff=0.3) for p, l in zip(pages, labs)]).arrange(
            RIGHT, buff=0.55, aligned_edge=UP)
        column([head, cols], 0.55, 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(head), rt=0.35)
        for t_, p in zip((0.75, 1.5, 2.05), pages):
            self.go(t_, FadeIn(p, shift=UP * 0.1), rt=0.35)
        for t_, l in zip((4.15, 6.25, 8.75), labs):
            self.go(t_, FadeIn(l), rt=0.3)
        # 2. they describe an assistant (11.4) that waits for its wake word (13.2)
        h2 = T("they describe", 58)
        dev = edge_card(4.4, 3.5, SLATE, 10, 0.3)
        rings = VGroup(Circle(radius=0.95, stroke_color=TEAL, stroke_width=10),
                       Dot(radius=0.34, color=TEAL)).move_to(dev.get_center() + UP * 0.45)
        dl = T("an assistant", 50).move_to(dev.get_bottom() + UP * 0.6)
        wk = word_box("waits for its\nwake word", CRIMSON, 5.3, 2.4, 58)
        row = VGroup(VGroup(dev, rings, dl), arrow(1.3), wk).arrange(RIGHT, buff=0.6)
        column([h2, row], 0.7, 0.3)
        self.go(11.0, *self.out(st), FadeIn(h2), FadeIn(VGroup(dev, rings, dl), shift=UP * 0.1), rt=0.35)
        self.go(11.75, FadeIn(row[1]), FadeIn(wk, shift=LEFT * 0.2), rt=0.3)
        self.finish()


@timed("B03")
class B03_CheckingTheFacts(Scene):
    def construct(self):
        st = STAGE("checking the facts")
        # 1. I checked every line (0.2) against those sources (1.5)
        head = T("I checked every line", 64)
        mine = edge_card(4.4, 3.7, TEAL, 9, 0.18)
        rows = VGroup(*[lines_block(1, 2.7, color=SOFT, h=0.2, first=1.0) for _ in range(4)]).arrange(
            DOWN, buff=0.55).move_to(mine.get_center() + LEFT * 0.45)
        ticks = VGroup(*[tick(0.27, TEAL, 11).move_to([mine.get_right()[0] - 0.6, r.get_y(), 0]) for r in rows])
        left = VGroup(T("my script", 52), VGroup(mine, rows)).arrange(DOWN, buff=0.3)
        ticks.shift(rows.get_center() - (mine.get_center() + LEFT * 0.45))
        srcs = VGroup(*[doc(2.5, 3.7, 6, lines=SOFT, lh=0.21) for _ in range(2)]).arrange(RIGHT, buff=0.3)
        right = VGroup(T("those sources", 52), srcs).arrange(DOWN, buff=0.3)
        g = VGroup(head, VGroup(left, right).arrange(RIGHT, buff=1.0)).arrange(DOWN, buff=0.55)
        ticks.move_to([mine.get_right()[0] - 0.6, rows.get_y(), 0])
        whole = VGroup(g, ticks)
        grow(whole, RW - 0.3, RH - 0.1)
        whole.move_to([0, RCY, 0])
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(g), rt=0.4)
        for k, t_ in enumerate((0.75, 1.1, 1.45, 1.8)):
            self.go(t_, FadeIn(ticks[k], scale=0.6), rt=0.2)
        # 2. some words said more (3.0), so I changed them (5.3); recording -> doesn't send (7.3); microphone -> voice assistant (9.5)
        h2 = T("some words said more than the sources", 58)
        old = [word_box('"recording"', CRIMSON, 5.0), word_box('"microphone"', CRIMSON, 5.0)]
        new = [word_box('"doesn\'t send"', TEAL, 5.6), word_box('"voice assistant"', TEAL, 5.6)]
        trs = [VGroup(o, cross(0.25, CRIMSON, 12), arrow(0.9), n).arrange(RIGHT, buff=0.35) for o, n in zip(old, new)]
        table = VGroup(*trs).arrange(DOWN, buff=0.55)
        foot = tag("so I changed them", TEAL, 56, 40)
        column([h2, table, foot], 0.55, 0.3)
        self.go(2.85, *self.out(st), FadeIn(h2), rt=0.4)
        self.go(5.25, FadeIn(foot), rt=0.35)
        self.go(7.25, FadeIn(trs[0][0]), rt=0.25)
        self.go(7.75, FadeIn(trs[0][1], scale=0.6), FadeIn(trs[0][2]), FadeIn(trs[0][3]), rt=0.3)
        self.go(9.45, FadeIn(trs[1][0]), rt=0.25)
        self.go(10.4, FadeIn(trs[1][1], scale=0.6), FadeIn(trs[1][2]), FadeIn(trs[1][3]), rt=0.3)
        # 3. took out a line about a light on the phone (13.2); none of my sources covered it (15.3)
        h3 = T("I also took out a line", 62)
        ph = phone(2.3, 3.9, SLATE)
        li = bulb().scale(0.75).move_to(ph[0])
        line = word_box("a light on\nthe phone", CRIMSON, 4.9, 2.5, 58)
        x3 = cross(0.6, CRIMSON, 16)
        no = tag("none of my sources covered it", CRIMSON, 56, 40)
        column([h3, VGroup(VGroup(ph, li), line, x3).arrange(RIGHT, buff=0.75), no], 0.5, 0.3)
        self.go(12.2, *self.out(st), FadeIn(h3), FadeIn(ph), FadeIn(line), rt=0.35)
        self.go(13.7, FadeIn(li, scale=0.6), FadeIn(x3, scale=0.6), rt=0.3)
        self.go(14.2, FadeIn(no), rt=0.35)
        self.finish()


@timed("B04")
class B04_HoldingToTheRules(Scene):
    def construct(self):
        st = STAGE("holding to the rules")
        # 1. building the vertical video (0.5); Claude Code skipped a check on one beat (2.2)
        head = T("building the vertical video", 64)
        frames = VGroup(*[upright(2.0, 3.45) for _ in range(5)]).arrange(RIGHT, buff=0.55)
        note = tag("one beat: check skipped", CRIMSON, 56, 40)
        column([head, frames, note], 0.55, 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.25, FadeIn(head), FadeIn(frames, shift=UP * 0.1), rt=0.5)
        self.go(2.15, frames[2][0].animate.set_stroke(CRIMSON, 15), frames[2][1].animate.set_fill(CRIMSON), FadeIn(note), rt=0.35)
        # 2. my rule (5.1): no skipped checks except the outro (5.7)
        h2 = T("my rule", 64)
        rule = word_box("no skipped checks\nexcept the outro", TEAL, 10.4, 4.0, 84)
        column([h2, rule], 0.6, 0.35)
        self.go(4.95, *self.out(st), FadeIn(h2), rt=0.35)
        self.go(5.6, FadeIn(rule, shift=UP * 0.1), rt=0.35)
        # 3. so I asked for a real fix (9.3); the beat now passes the check properly (11.2)
        h3 = T("so I asked for a real fix", 64)
        before, after = upright(2.3, 3.9, CRIMSON), upright(2.3, 3.9, TEAL)
        b_ = VGroup(before, T("skipped", 52)).arrange(DOWN, buff=0.25)
        a_ = VGroup(after, T("fixed", 52)).arrange(DOWN, buff=0.25)
        ok = VGroup(tick(0.75, TEAL, 18), T("passes\nthe check", 58)).arrange(DOWN, buff=0.4)
        row = VGroup(b_, arrow(1.2), a_, ok).arrange(RIGHT, buff=0.7)
        column([h3, row], 0.55, 0.3)
        self.go(8.15, *self.out(st), FadeIn(h3), FadeIn(b_), rt=0.35)
        self.go(9.25, FadeIn(row[1]), FadeIn(a_, shift=LEFT * 0.2), rt=0.35)
        self.go(11.05, FadeIn(ok, scale=0.8), rt=0.35)
        self.finish()


@timed("B05")
class B05_TheWeek(Scene):
    def construct(self):
        st = STAGE("the week")
        # 1. every week: Monday (1.2) and Thursday (1.8) fellow meetings (2.1)
        head = T("every week", 64)
        mon, thu = meeting("Monday"), meeting("Thursday")
        fm = tag("fellow meetings", TEAL, 56, 40)
        column([head, VGroup(mon, thu).arrange(RIGHT, buff=0.7), fm], 0.45, 0.35)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.25, FadeIn(head), FadeIn(mon[0:3]), FadeIn(thu[0:3]), rt=0.4)
        self.go(1.15, FadeIn(mon[3]), rt=0.25)
        self.go(1.75, FadeIn(thu[3]), rt=0.25)
        self.go(2.2, FadeIn(fm), rt=0.3)
        # 2. I made two videos (5.6): explainer (7.2), progress update (8.0), each in landscape (9.9) and vertical (10.3)
        h2 = T("two videos", 62)
        def pair(label):
            la = film_frame(3.5, 2.0)
            ve = upright(1.5, 2.65, TEAL)
            fr = VGroup(la, ve).arrange(RIGHT, buff=0.35)
            ll = T("landscape", 40).next_to(la, DOWN, buff=0.45)
            vl = T("vertical", 40).next_to(ve, DOWN, buff=0.125)
            vl.set_y(ll.get_y())
            c = card(6.2, 4.75, SOFT, PAPER, 6, 0.2)
            inner = VGroup(fr, ll, vl).move_to(c.get_center() + DOWN * 0.45)
            t = fit(T(label, 54), 5.4).move_to(c.get_top() + DOWN * 0.6)
            return VGroup(c, fr, t, ll, vl)
        ex, pr = pair("my explainer"), pair("this progress update")
        column([h2, VGroup(ex, pr).arrange(RIGHT, buff=0.5)], 0.5, 0.3)
        self.go(3.75, *self.out(st), FadeIn(h2), FadeIn(ex[0:2]), FadeIn(pr[0:2]), rt=0.4)
        self.go(7.1, FadeIn(ex[2]), rt=0.3)
        self.go(7.95, FadeIn(pr[2]), rt=0.3)
        self.go(9.3, FadeIn(VGroup(ex[3], pr[3], ex[4], pr[4])), rt=0.3)
        self.finish()


@timed("B06")
class B06_Takeaway(Scene):
    def construct(self):
        st = STAGE("takeaway")
        # 1. a simple question (1.3) can take careful reading (2.7) to answer honestly (3.7)
        head = T("this week I learned", 62)
        q = T("?", 190, CRIMSON)
        pages = VGroup(*[doc(1.35, 1.75, 4, lines=SOFT, lh=0.14) for _ in range(2)]).arrange(RIGHT, buff=0.2)
        ideas = [idea_card(q.scale(0.75), "a simple\nquestion", CRIMSON, 4.0, 4.3, 50),
                 idea_card(pages, "careful\nreading", SLATE, 4.0, 4.3, 50),
                 idea_card(tick(0.7, TEAL, 17), "an honest\nanswer", TEAL, 4.0, 4.3, 50)]
        column([head, VGroup(*ideas).arrange(RIGHT, buff=0.4)], 0.6, 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.25, FadeIn(head), rt=0.45)
        for t_, i in zip((1.25, 2.6, 3.65), ideas):
            self.go(t_, FadeIn(i, shift=UP * 0.1), rt=0.3)
        # 2. and that a check is only useful (5.5) if I don't skip it (6.6)
        mark = VGroup(card(3.6, 3.6, TEAL, PAPER, 10, 0.3), tick(1.05, TEAL, 24))
        a = T("a check is only useful", 68)
        b = word_box("if I don't skip it", TEAL, 7.0, 1.7, 68)
        txt = VGroup(a, b).arrange(DOWN, buff=0.55)
        column([VGroup(mark, txt).arrange(DOWN, buff=0.5)], 0.5, 0.3)
        self.go(5.2, *self.out(st), FadeIn(mark), FadeIn(a), rt=0.35)
        self.go(6.45, FadeIn(b, shift=UP * 0.1), rt=0.35)
        self.finish()
