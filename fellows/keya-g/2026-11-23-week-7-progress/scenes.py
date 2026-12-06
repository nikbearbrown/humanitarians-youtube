"""Manim scenes for "Week 7 Progress" (Keya G.).

One scene per Manim beat in beat_sheet.json:
B01_ThisWeeksVideo     the explainer's title, system design, my own examples (two people, one cinema seat)
B02_MyRenewal          my renewal report: video, log and commit, week by week, one click away
B03_FilmAsCode         the whole flow in six steps; two common problems: a mid-fade frame, an empty bottom
B04_WhatICaught        letters spelled out, a correction split in two, a phone that did not update
B05_Sources            four lines past the sources, pulled back; the paper's time; the past tense
B06_Takeaway           my own examples, trade-offs, exact or later, copies catching up

Simple drawn shapes only, in the same style as the Week 6 progress video: no photos, no person icons (people are
cursors), no app, company or tool logos and no screenshots. Like counts are the symbol N, not data.
Scene length comes from actual_duration_s in beat_sheet.json. The go() times are word timings measured from each
beat's narration audio (faster-whisper), so re-check them if that audio is regenerated.

PORTRAIT: this file is the 16:9 layout. The 9:16 copy is this file with PORTRAIT = True, which re-lays every scene
natively for a 4.5 x 8 frame (nothing is a crop). Portrait rules: text at least PORTRAIT_MIN_FS (about 88 px of ink at
2160 x 3840, above the 72 px rule), nothing below 86% of the frame height, scenes fill the stage. The QC scan in
Timed prints any text that breaks them. Edit this file, then re-copy.

Gate T: no thin tick marks or outlines near text. The dial ticks are pale and kept away from every label.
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

DUR = {"B01": 15.45, "B02": 10.11, "B03": 16.66, "B04": 16.64, "B05": 13.06, "B06": 15.27}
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


# ---- Week 7 drawn pieces -----------------------------------------------------------------------
def edge_card(w, h, color=SOFT, sw=8, r=0.14):
    """A card with a darker, thicker edge for drawn pieces (card() keeps the soft border for INK)."""
    return card(w, h, color, PAPER, sw, r)


def tag(text, color=TEAL, ls=48, ps=40, tint=0.5):
    return pchip(text, color, L(ls, ps), fw=L(None, 2.9), tint=tint)


def arrow(down=None):
    d = PORTRAIT if down is None else down
    return Arrow(UP * 0.25, DOWN * 0.25, buff=0, color=INK, stroke_width=6) if d \
        else Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=INK, stroke_width=6)


def seat_map(cols, rows, s):
    """A plain drawn cinema seat map with two cursors on one seat. No ticket site."""
    seats = VGroup(*[RoundedRectangle(corner_radius=s * 0.25, width=s, height=s * 0.85, stroke_color=BORDER,
                                      stroke_width=4, fill_color=PAPER, fill_opacity=1) for _ in range(cols * rows)])
    seats.arrange_in_grid(rows=rows, cols=cols, buff=s * 0.22)
    screen = RoundedRectangle(corner_radius=0.05, width=seats.width, height=0.14, stroke_width=0, fill_color=SLATE,
                              fill_opacity=1).next_to(seats, UP, buff=s * 0.45)
    one = seats[(rows // 2) * cols + cols // 2]
    one.set_fill(GOLD, 1)
    a = cursor(CRIMSON, s * 0.8).move_to(one.get_center() + np.array([-s * 0.55, -s * 0.6, 0]))
    b = cursor(TEAL, s * 0.8).move_to(one.get_center() + np.array([s * 0.55, -s * 0.6, 0]))
    return VGroup(VGroup(screen, seats), VGroup(a, b))


def letters(word, color):
    """The letters of a word on separate tiles: what a spelled-out word looks like."""
    tiles = VGroup()
    for ch in word:
        bx = card(0.95, 1.05, INK, interpolate_color(ManimColor(PAPER), ManimColor(color), 0.3), 4, 0.14)
        tiles.add(VGroup(bx, T(ch, 56).move_to(bx)))
    return tiles.arrange(RIGHT, buff=0.18)


def copy_drum(w, h, label, color):
    """A drawn data copy: a cylinder holding a like count."""
    fill = interpolate_color(ManimColor(PAPER), ManimColor(color), 0.2)
    body = Rectangle(width=w, height=h, stroke_width=0, fill_color=fill, fill_opacity=1)
    top = Ellipse(width=w, height=h * 0.3, stroke_color=color, stroke_width=9, fill_color=color,
                  fill_opacity=1).move_to(body.get_top())
    bot = Ellipse(width=w, height=h * 0.3, stroke_width=0, fill_color=fill, fill_opacity=1).move_to(body.get_bottom())
    sides = VGroup(*[Line(body.get_corner(a), body.get_corner(b), stroke_color=color, stroke_width=9)
                     for a, b in ((UL, DL), (UR, DR))])
    rim = Arc(radius=1, start_angle=PI, angle=PI, stroke_color=color, stroke_width=5).stretch_to_fit_width(w)
    rim.stretch_to_fit_height(h * 0.15).move_to(bot.get_bottom() + UP * h * 0.075)
    band = Rectangle(width=w, height=h * 0.22, stroke_width=0, fill_color=color, fill_opacity=1)
    band.move_to(body.get_bottom() + UP * h * 0.16)
    t = T(label, 40).move_to(body.get_center() + DOWN * h * 0.1)
    if PORTRAIT:
        band.set_opacity(0)
    return VGroup(VGroup(bot, body, band, sides, rim, top), t.shift(UP * h * L(0.06, 0.0)))


def heart(s, color=CRIMSON):
    lobes = VGroup(Circle(radius=0.26).shift(LEFT * 0.22), Circle(radius=0.26).shift(RIGHT * 0.22))
    tip = Polygon([-0.455, -0.11, 0], [0.455, -0.11, 0], [0, -0.6, 0])
    g = VGroup(*lobes, tip)
    g.set_stroke(width=0).set_fill(color, 1)
    return g.scale(s)


def like_phone(w, h):
    p = phone(w, h)
    hr = heart(w * 0.55).move_to(p[0].get_center() + UP * h * 0.14)
    n = T("N", 60).move_to(p[0].get_center() + DOWN * h * 0.18)
    return VGroup(p, hr, n)


def fading_frame(w, h):
    """A video frame caught mid-fade: one picture half gone, the next half there."""
    c = edge_card(w, h, INK, 9, 0.12)
    a = RoundedRectangle(corner_radius=0.1, width=w * 0.5, height=h * 0.55, stroke_width=0, fill_color=SLATE,
                         fill_opacity=0.85).move_to(c.get_center() + LEFT * w * 0.12 + UP * h * 0.08)
    b = Circle(radius=h * 0.28, stroke_width=0, fill_color=CRIMSON, fill_opacity=0.5)
    b.move_to(c.get_center() + RIGHT * w * 0.16 + DOWN * h * 0.08)
    return VGroup(c, a, b)


def tall_gap(w, h):
    """A vertical frame: content at the top, the bottom left empty and tinted."""
    c = edge_card(w, h, INK, 9)
    top = lines_block(4, w - 0.6, color=INK, h=0.18, gap=0.22).move_to(c.get_top() + DOWN * h * 0.24)
    gap = RoundedRectangle(corner_radius=0.1, width=w - 0.4, height=h * 0.45, stroke_width=0,
                           fill_color=interpolate_color(ManimColor(PAPER), ManimColor(CRIMSON), 0.7),
                           fill_opacity=1).move_to(c.get_bottom() + UP * (h * 0.225 + 0.2))
    return VGroup(c, top, gap)


def balance(w, h):
    """A drawn balance: two things traded against each other. Thick strokes, no ticks."""
    post = Line(np.array([0, -h / 2, 0]), np.array([0, h * 0.3, 0]), stroke_color=SLATE, stroke_width=14)
    base = Line(np.array([-w * 0.18, -h / 2, 0]), np.array([w * 0.18, -h / 2, 0]), stroke_color=SLATE, stroke_width=14)
    l, r = np.array([-w * 0.38, h * 0.18, 0]), np.array([w * 0.38, h * 0.42, 0])
    beam = Line(l, r, stroke_color=INK, stroke_width=12)
    pans = VGroup()
    for end, col in ((l, TEAL), (r, GOLD)):
        y = end[1] - h * 0.34
        pan = RoundedRectangle(corner_radius=0.08, width=w * 0.24, height=0.2, stroke_width=0, fill_color=col,
                               fill_opacity=1).move_to([end[0], y, 0])
        pans.add(VGroup(Line(end, np.array([end[0], y, 0]), stroke_color=INK, stroke_width=6), pan))
    return VGroup(post, base, beam, pans, Dot([0, h * 0.3, 0], radius=0.14, color=INK))


def evidence_row(w, h):
    """One week's row: three drawn marks for a video, a log and a commit."""
    c = edge_card(w, h, SLATE, 7, 0.12)
    s = h * 0.5
    vid = Triangle(stroke_width=0, fill_color=TEAL, fill_opacity=1).scale(s * 0.55).rotate(-PI / 2)
    log = lines_block(3, w * 0.18, color=INK, h=h * 0.1, gap=h * 0.12)
    com = VGroup(Line(LEFT * w * 0.1, RIGHT * w * 0.1, stroke_color=SLATE, stroke_width=8),
                 Dot(radius=s * 0.32, color=SLATE))
    for m, x in zip((vid, log, com), (-w / 3, 0, w / 3)):
        m.move_to(c.get_center() + RIGHT * x)
        m.set_z_index(2)
    return VGroup(c, vid, log, com)


# ---------------------------------------------------------------------------------------------
@timed("B01")
class B01_ThisWeeksVideo(Scene):
    def construct(self):
        st = STAGE("this week")
        # 1. the explainer's title, text only (0 - 4.4)
        lab = T(L("this week's explainer", "this week's\nexplainer"), L(44, 40))
        title = T(L("Why a Like Count\nLooks Different\non Two Phones", "Why a Like\nCount Looks\nDifferent on\nTwo Phones"), L(72, 46))
        uline = Line(LEFT * L(3.2, 1.3), RIGHT * L(3.2, 1.3), stroke_color=CRIMSON, stroke_width=9)
        column([lab, title, uline], 0.45, 0.4)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.2, FadeIn(VGroup(lab, title, uline), shift=UP * 0.1), rt=0.5)
        # 2. reading about system design (4.4), especially interesting (7.5)
        dia = nodes_icon(1.6, 1.0)
        for part in dia.family_members_with_points():
            part.set_stroke(width=10)
        dia.scale(L(3.0, 1.8))
        c1 = T(L("reading about system design", "reading about\nsystem design"), L(52, 40))
        c2 = tag(L("especially interesting", "especially\ninteresting"), TEAL, 52, 40)
        column([dia, c1, c2], L(0.5, 0.5), 0.3)
        self.go(4.65, *self.out(st), FadeIn(dia, shift=UP * 0.1), rt=0.5)
        self.go(5.45, FadeIn(c1), rt=0.35)
        self.go(7.4, FadeIn(c2), rt=0.35)
        # 3. my own examples (10.2): two people trying to buy the same cinema seat (12.4)
        sm = seat_map(L(8, 5), L(3, 3), L(0.8, 0.52))
        e1 = T(L("my own examples", "my own\nexamples"), L(54, 42))
        e2 = tag(L("two people, same cinema seat", "two people,\nsame cinema seat"), CRIMSON, 48, 38)
        column([e1, sm, e2], L(0.4, 0.45), 0.3)
        self.go(10.42, *self.out(st), FadeIn(e1), FadeIn(sm[0], shift=UP * 0.1), rt=0.5)
        self.go(12.15, FadeIn(sm[1], shift=UP * 0.2), rt=0.4)
        self.go(12.7, FadeIn(e2), rt=0.35)
        self.finish()


@timed("B02")
class B02_MyRenewal(Scene):
    def construct(self):
        st = STAGE("renewal")
        # 1. this week I also wrote my renewal report (0 - 2.9)
        pg = doc(L(5.0, 3.0), L(3.4, 3.4), 6, lines=SOFT, lh=0.16)
        a1 = T(L("my renewal report", "my renewal\nreport"), L(56, 46))
        column([pg, a1], L(0.5, 0.45), 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.2, FadeIn(pg, shift=UP * 0.1), rt=0.4)
        self.go(0.95, FadeIn(a1), rt=0.35)
        # 2. weeks one to six: every video, every log, each week's commit (3.0)
        rows = VGroup(*[evidence_row(L(3.9, 1.55), L(0.72, 0.46)) for _ in range(6)])
        rows.arrange_in_grid(rows=3, cols=2, buff=(L(0.4, 0.18), L(0.2, 0.16)), flow_order="dr")
        names = ["every video", "every log", L("each week's commit", "each week's\ncommit")]
        cols = [TEAL, SOFT, SLATE]
        if PORTRAIT:
            heads = [tag(n, c, 48, 40, 0.35) for n, c in zip(names, cols)]
            hg = VGroup(*heads).arrange(DOWN, buff=0.1)
        else:
            heads = [pchip(n, c, 38, pad=0.4, tint=0.35) for n, c in zip(names, cols)]
            hg = VGroup(*heads).arrange(RIGHT, buff=0.35)
        wk = T("weeks one to six", L(48, 40))
        ev = tag(L("the evidence: one click away", "the evidence:\none click away"), TEAL, 48, 38)
        column([hg, ev, rows], L(0.35, 0.22), 0.2)
        wk.move_to(ev)
        self.go(2.95, *self.out(st), FadeIn(rows), FadeIn(wk), rt=0.35)
        for t_, i in zip((4.7, 5.95, 6.7), range(3)):
            self.go(t_, FadeIn(heads[i]), rt=0.25)
        self.go(7.2, LaggedStart(*[r[0].animate.set_stroke(TEAL, 8) for r in rows], lag_ratio=0.15), rt=0.7)
        # 3. one click away (8.0)
        hit = rows[3]
        cu = cursor(CRIMSON, 0.5).set_z_index(3).move_to(hit[0].get_right() + np.array([-0.2, -0.2, 0]))
        self.go(8.05, FadeOut(wk), FadeIn(ev), rt=0.3)
        self.go(8.9, hit[0].animate.set_stroke(CRIMSON, 10), FadeIn(cu, shift=UP * 0.3), rt=0.35)
        self.finish()


@timed("B03")
class B03_FilmAsCode(Scene):
    def construct(self):
        st = STAGE("the flow")
        # 1. film as code makes much more sense now (0 - 3.0)
        cm = code_mark(L(1.3, 1.0))
        ff = film_frame(L(3.4, 2.7), L(1.7, 1.4))
        pair = VGroup(cm, arrow(), ff).arrange(DOWN if PORTRAIT else RIGHT, buff=L(0.6, 0.35))
        t1 = T(L("film as code makes more sense", "film as code\nmakes more sense"), L(52, 42))
        column([pair, t1], L(0.5, 0.45), 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.2, FadeIn(pair, shift=UP * 0.1), rt=0.4)
        self.go(0.8, FadeIn(t1), rt=0.35)
        # 2. the whole flow, six steps lit in order (3.05)
        steps = ["script", "audio", "scenes", "quality checks", "review cut", "final"]
        boxes = []
        for s in steps:
            c = card(L(3.4, 3.3), L(1.25, 0.72), INK, PAPER, 4, 0.14)
            bar = Rectangle(width=0.16, height=c.height - 0.24, stroke_width=0, fill_color=TEAL, fill_opacity=1)
            bar.move_to(c.get_left() + RIGHT * 0.22)
            boxes.append(VGroup(c, fit(T(s, L(48, 40)), c.width - L(0.85, 0.6)).move_to(c).shift(RIGHT * L(0.12, 0.1)), bar))
        hd = T("the whole flow", L(52, 44))
        if PORTRAIT:
            chain = VGroup(*boxes).arrange(DOWN, buff=0.2)
        else:
            chain = VGroup(*boxes).arrange_in_grid(rows=2, cols=3, buff=(0.45, 0.6))
        column([hd, chain], L(0.55, 0.35), 0.2)
        self.go(3.05, *self.out(st), FadeIn(hd), *[FadeIn(b[0]) for b in boxes], rt=0.5)
        for t_, b in zip((5.05, 5.65, 6.3, 6.9, 7.85, 8.55), boxes):
            self.go(t_, FadeIn(b[1]), FadeIn(b[2]), b[0].animate.set_stroke(TEAL, 9), rt=0.3)
        # 3. spot common problems early (9.6): a frame caught mid-fade (12.0)
        fz = fading_frame(L(5.2, 3.4), L(3.4, 2.4))
        e0 = T(L("spot common problems early", "spot common\nproblems early"), L(50, 42))
        m1 = tag(L("a frame caught mid-fade", "a frame caught\nmid-fade"), CRIMSON, 42, 40)
        tg = tall_gap(L(2.3, 2.9), L(3.6, 3.9))
        m2 = tag(L("empty space at the bottom", "empty space\nat the bottom"), CRIMSON, 42, 40)
        if PORTRAIT:
            column([e0, fz, m1], 0.45, 0.3)
            column([tg, m2], 0.45, 0.3)
            self.go(9.65, *self.out(st), FadeIn(e0), FadeIn(fz, shift=UP * 0.1), rt=0.5)
            self.go(12.1, FadeIn(m1), rt=0.35)
            self.go(13.3, *self.out(st), FadeIn(tg, shift=UP * 0.1), rt=0.4)
            self.go(13.75, FadeIn(m2), rt=0.35)
        else:
            left = VGroup(fz, m1).arrange(DOWN, buff=0.4)
            right = VGroup(tg, m2).arrange(DOWN, buff=0.3)
            both = VGroup(left, right).arrange(RIGHT, buff=0.8)
            column([e0, both], 0.35, 0.3)
            self.go(9.65, *self.out(st), FadeIn(e0), FadeIn(fz, shift=UP * 0.1), rt=0.5)
            self.go(12.1, FadeIn(m1), rt=0.35)
            self.go(13.3, FadeIn(tg, shift=UP * 0.1), rt=0.4)
            self.go(13.75, FadeIn(m2), rt=0.35)
        self.finish()


@timed("B04")
class B04_WhatICaught(Scene):
    def construct(self):
        st = STAGE("caught")
        # 1. watching and listening still matter (0 - 2.4)
        ey = eye(L(2.4, 1.9))
        wv = wave(11, L(4.2, 2.7), L(1.8, 1.4), TEAL)
        pair = VGroup(ey, wv).arrange(DOWN if PORTRAIT else RIGHT, buff=L(1.0, 0.6))
        a1 = T(L("watching and listening still matter", "watching and\nlistening still\nmatter"), L(50, 42))
        column([pair, a1], L(0.6, 0.5), 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.25, FadeIn(pair, shift=UP * 0.1), rt=0.4)
        self.go(0.75, FadeIn(a1), rt=0.3)
        # 2. spelled out as letters (2.4)
        h = T("spelled out", L(54, 46))
        r1, r2 = letters("TAO", TEAL), letters("CAP", SLATE)
        lg = VGroup(r1, r2).arrange(DOWN if PORTRAIT else RIGHT, buff=L(1.1, 0.45))
        b1 = tag(L("not said as words", "not said\nas words"), CRIMSON, 50, 42)
        column([h, lg, b1], L(0.6, 0.55), 0.3)
        self.go(2.4, *self.out(st), FadeIn(h), rt=0.35)
        self.go(3.42, FadeIn(r1, lag_ratio=0.4), rt=0.7)
        self.go(4.7, FadeIn(r2, lag_ratio=0.4), rt=0.7)
        self.go(5.65, FadeIn(b1), rt=0.35)
        # 3. commas split my typed correction into two swaps (7.4)
        def bubble(lbl, col, w, h_):
            c = card(w, h_, col, PAPER, 5, 0.14)
            ln = lines_block(2, w - 0.6, color=SOFT, h=0.18, gap=0.22).move_to(c).shift(UP * 0.25)
            return VGroup(c, ln, T(lbl, L(44, 38)).move_to(c.get_bottom() + UP * (0.62 if "\n" in lbl else 0.4)))
        one = bubble("one correction", INK, L(5.0, 3.3), L(2.0, 1.7))
        s1 = bubble("swap 1", CRIMSON, L(3.4, 2.9), L(2.0, 1.6))
        s2 = bubble("swap 2", CRIMSON, L(3.4, 2.9), L(2.0, 1.6))
        sw = VGroup(s1, s2).arrange(DOWN if PORTRAIT else RIGHT, buff=L(0.5, 0.25))
        c1 = tag(L("commas split my typed correction", "commas split my\ntyped correction"), SLATE, 46, 38)
        column([c1, sw], L(0.7, 0.5), 0.3)
        if PORTRAIT:
            one = bubble("one\ncorrection", INK, sw.width, sw.height)
        one.move_to(sw)
        self.go(7.75, *self.out(st), FadeIn(c1), FadeIn(one, shift=UP * 0.1), rt=0.4)
        self.go(9.65, FadeOut(one), FadeIn(sw), rt=0.35)
        # 4. the phone did not update after the refresh (10.55)
        ph = like_phone(L(2.4, 2.0), L(3.8, 3.3))
        lp = loop_icon(L(0.6, 0.5), CRIMSON)
        pg = VGroup(ph, lp).arrange(RIGHT, buff=L(0.8, 0.35))
        d1 = T(L("in one scene, the phone", "in one scene\nthe phone"), L(46, 40))
        d2 = tag(L("refreshed, but no update", "refreshed but\nno update"), CRIMSON, 46, 40)
        d3 = tag(L("my narration said it would", "my narration\nsaid it would"), SLATE, 46, 40)
        column([d1, pg, d2], L(0.35, 0.35), 0.2)
        d3.move_to(d2)
        self.go(11.15, *self.out(st), FadeIn(d1), FadeIn(ph, shift=UP * 0.1), rt=0.5)
        self.go(12.65, FadeIn(lp), rt=0.3)
        self.play(Rotate(lp, angle=-TAU, about_point=lp[0].get_arc_center()), run_time=0.6)
        self.go(13.65, FadeIn(d2), rt=0.3)
        self.go(14.95, FadeOut(d2), FadeIn(d3), rt=0.3)
        self.finish()


@timed("B05")
class B05_Sources(Scene):
    def construct(self):
        st = STAGE("sources")
        # 1. lines went a little further than the sources (0 - 5.5); the bars are not a count
        full = L(8.0, 3.4)
        inside = full * 0.72
        def claim_row(frac, col):
            slot = Rectangle(width=full, height=L(0.2, 0.21), stroke_width=0, fill_opacity=0)
            bar = RoundedRectangle(corner_radius=0.08, width=full * frac, height=L(0.2, 0.21), stroke_width=0,
                                   fill_color=col, fill_opacity=1).align_to(slot, LEFT)
            return VGroup(slot, bar)
        rows = VGroup(*[claim_row(f, SOFT) for f in (0.94, 0.89, 0.97, 0.91, 0.95, 0.88, 0.93)]).arrange(DOWN, buff=L(0.24, 0.12))
        x = rows[0][0].get_left()[0] + inside
        edge = Line([x, rows.get_top()[1] + 0.25, 0], [x, rows.get_bottom()[1] - 0.25, 0], stroke_color=TEAL, stroke_width=14)
        elab = T("the sources", L(40, 40)).next_to(edge, DOWN, buff=0.2)
        elab.shift(LEFT * max(0, elab.get_right()[0] - rows.get_right()[0]))
        plot = VGroup(rows, edge, elab)
        h1 = T(L("the fact check found lines", "the fact check\nfound lines"), L(50, 40))
        f1 = tag(L("a little further than the sources", "a little further\nthan the sources"), CRIMSON, 46, 40)
        f2 = tag("so I changed them", TEAL, 46, 40)
        column([h1, plot, f1], L(0.45, 0.3), 0.15)
        f2.move_to(f1)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.25, FadeIn(plot, shift=UP * 0.1), rt=0.4)
        self.go(0.75, FadeIn(h1), rt=0.3)
        self.go(1.75, FadeIn(f1), *[r[1].animate.set_fill(CRIMSON, 1) for r in rows], rt=0.5)
        short = [r[1].copy().stretch_to_fit_width(r[0].width * 0.64).align_to(r[1], LEFT).set_fill(TEAL, 1) for r in rows]
        self.go(4.05, FadeOut(f1), FadeIn(f2), *[Transform(r[1], s) for r, s in zip(rows, short)], rt=0.7)
        # 2. the paper describes Facebook's system at the time it was written (5.85)
        pg = doc(L(4.6, 2.6), L(3.2, 1.8), 5, lines=SOFT, lh=L(0.16, 0.21))
        g1 = T(L("the research paper", "the research\npaper"), L(50, 40))
        g2 = T(L("describes Facebook's system", "describes\nFacebook's\nsystem"), L(46, 38))
        g3 = tag(L("at the time it was written", "at the time it\nwas written"), SLATE, 46, 40)
        column([g1, pg, g2, g3], L(0.3, 0.35), 0.2)
        self.go(5.55, *self.out(st), FadeIn(g1), FadeIn(pg, shift=UP * 0.1), rt=0.5)
        self.go(6.1, FadeIn(g2), rt=0.08)
        self.go(6.27, FadeIn(g3), rt=0.12)
        # 3. so the video now uses the past tense (10.7)
        pv = player(L(5.6, 3.3), L(3.3, 3.0))
        k1 = T(L("now the video uses", "now the\nvideo uses"), L(50, 42))
        k2 = tag("the past tense", TEAL, 56, 44)
        column([pv, k1, k2], L(0.35, 0.4), 0.3)
        self.go(10.35, *self.out(st), FadeIn(pv, shift=UP * 0.1), FadeIn(k1), rt=0.3)
        self.go(10.65, FadeIn(k2), rt=0.35)
        self.finish()


@timed("B06")
class B06_Takeaway(Scene):
    def construct(self):
        st = STAGE("takeaway")
        # 1. bringing my own examples made this topic mine (0 - 3.6)
        sm = seat_map(L(8, 5), L(3, 3), L(0.8, 0.52))
        a1 = T(L("my own examples", "my own\nexamples"), L(54, 42))
        a2 = tag(L("made this topic mine", "made this\ntopic mine"), TEAL, 52, 40)
        column([a1, sm, a2], L(0.4, 0.45), 0.3)
        sr = star(L(0.45, 0.35)).move_to(a2.get_corner(UR) + np.array([0.05, 0.2, 0]))
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.25, FadeIn(a1), FadeIn(sm, shift=UP * 0.1), rt=0.5)
        self.go(1.75, FadeIn(a2), FadeIn(sr, scale=0.5), rt=0.4)
        # 2. every system makes trade-offs, and so does every video (3.65)
        bl = balance(L(6.0, 3.4), L(2.8, 2.6))
        b1 = T(L("I think every system makes trade-offs", "I think every\nsystem makes\ntrade-offs"), L(50, 40))
        b2 = tag(L("and so does every video", "and so does\nevery video"), SLATE, 48, 40)
        column([b1, bl, b2], L(0.45, 0.55), 0.3)
        self.go(3.72, *self.out(st), FadeIn(b1), FadeIn(bl, shift=UP * 0.1), rt=0.5)
        self.go(6.05, FadeIn(b2), rt=0.35)
        # 3. what to keep exact (7.45), and what can wait (8.65)
        cards = []
        for ic, lb, col in ((target(L(0.8, 0.34), TEAL), "what to\nkeep exact", TEAL),
                            (clock(L(0.8, 0.4), SLATE, (0.2, 0.0)), "what can\nwait", SLATE)):
            c = card(L(4.6, 3.4), L(3.8, 2.75), col, PAPER, 5, 0.18)
            for part in ic.family_members_with_points():
                part.set_stroke(width=10)
            inner = VGroup(ic, T(lb, L(52, 40))).arrange(DOWN, buff=L(0.4, 0.2))
            fit(inner, c.width - 0.4, c.height - L(0.8, 0.55)).move_to(c)
            cards.append(VGroup(c, inner))
        place(cards, L(0.6, 0.3))
        self.go(7.75, *self.out(st), FadeIn(cards[0], shift=UP * 0.1), FadeIn(cards[1][0]), rt=0.35)
        self.go(8.98, FadeIn(cards[1][1]), rt=0.3)
        # 4. like the copies in my video, my understanding is catching up, one week at a time (9.9)
        w_, h_ = L(2.2, 2.6), L(1.9, 0.74)
        old = [copy_drum(w_, h_, "N", INK) for _ in range(3)]
        dg = VGroup(*old).arrange(DOWN if PORTRAIT else RIGHT, buff=L(0.9, 0.12))
        q1 = T(L("my understanding is catching up", "my understanding\nis catching up"), L(52, 40))
        q2 = pchip("one week at a time", TEAL, L(48, 40), fw=L(None, 3.1), pad=L(0.5, 0.2), tint=0.5)
        column([q1, dg, q2], L(0.5, 0.3), 0.15)
        new_ = []
        for o in old:
            n_ = copy_drum(w_, h_, "N+1", TEAL)
            n_.scale(o[0].height / n_[0].height)
            n_.shift(np.array(o[0].get_center()) - np.array(n_[0].get_center()))
            new_.append(n_)
        self.go(10.3, *self.out(st), FadeIn(dg, shift=UP * 0.1), rt=0.4)
        self.go(12.05, FadeIn(q1), FadeOut(old[0]), FadeIn(new_[0]), rt=0.4)
        self.go(12.55, FadeOut(old[1]), FadeIn(new_[1]), FadeIn(q2), rt=0.4)
        self.go(14.0, FadeOut(old[2]), FadeIn(new_[2]), rt=0.4)
        self.finish()
