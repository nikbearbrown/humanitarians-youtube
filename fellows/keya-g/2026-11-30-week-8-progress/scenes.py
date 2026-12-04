"""Manim scenes for "Week 8 Progress" (Keya G.).

One scene per Manim beat in beat_sheet.json:
B01_ThisWeeksVideo     the explainer's title, the system design series, BTS as my example
B02_Research           posts and websites, a waiting room, first in first out or a raffle
B03_Checking           my rule, a help page that was unavailable, two things taken out
B04_Listening          "pre-zels" against presales, fixed before building
B05_Takeaway           film as code and taste, no extra tickets, choosing and checking

Simple drawn shapes only, in the same style as the Week 7 progress video: no photos, no person icons (people are
cursors or dots), no app, company or tool logos, no BTS images and no screenshots. Dots, balls and tickets are drawings,
not counts. Scene length comes from actual_duration_s in beat_sheet.json. The go() times are word timings measured from
each beat's narration audio (faster-whisper), so re-check them if that audio is regenerated.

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

DUR = {"B01": 14.46, "B02": 12.16, "B03": 16.04, "B04": 6.66, "B05": 20.91}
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


# ---------------------------------------------------------------------------------------------
@timed("B01")
class B01_ThisWeeksVideo(Scene):
    def construct(self):
        st = STAGE("this week")
        # 1. the explainer's title, text only (0 - 5.5)
        lab = T("this week's explainer", 44)
        title = T("How Concert Ticket Sites\nHold a Million Fans\nin a Waiting Room", 72)
        uline = Line(LEFT * 3.2, RIGHT * 3.2, stroke_color=CRIMSON, stroke_width=9)
        column([lab, title, uline], 0.45, 0.4)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(VGroup(lab, title, uline), shift=UP * 0.1), rt=0.5)
        # 2. it continues my system design series (5.7); went back through the topics (8.6)
        topics = VGroup(*[VGroup(edge_card(1.9, 2.3, SOFT, 7), lines_block(4, 1.35, h=0.14, gap=0.24)) for _ in range(5)])
        for t_ in topics:
            t_[1].move_to(t_[0])
            t_[1].set_z_index(2)
        topics.arrange(RIGHT, buff=0.3)
        newest = topics[-1]
        head = T("my system design series", 60)
        new_ = tag("ticket queues", CRIMSON, 48, 40)
        g = column([head, topics, new_], 0.55, 0.35)
        new_.shift(RIGHT * (min(newest.get_center()[0], g.get_right()[0] - new_.width / 2) - new_.get_center()[0]))
        self.go(5.5, *self.out(st), FadeIn(head), FadeIn(topics, shift=UP * 0.1), rt=0.45)
        self.go(6.5, newest[0].animate.set_stroke(CRIMSON, 11), FadeIn(new_), rt=0.35)
        self.go(8.65, LaggedStart(*[t_[0].animate.set_stroke(TEAL, 11) for t_ in topics[:-1]], lag_ratio=0.5), rt=2.0)
        # 3. and I chose BTS as my example (11.8)
        box = card(3.9, 2.5, CRIMSON, PAPER, 7, 0.2)
        bts = VGroup(box, T("BTS", 96).move_to(box))
        q = VGroup(people(5, 1, 0.2, 0.25), door(1.4, 2.5)).arrange(RIGHT, buff=0.4)
        row = VGroup(bts, q).arrange(RIGHT, buff=0.9)
        ex = tag("my example", TEAL, 56, 44)
        column([row, ex], 0.75, 0.4)
        self.go(11.45, *self.out(st), FadeIn(bts, shift=UP * 0.1), FadeIn(q), FadeIn(ex), rt=0.45)
        self.finish()


@timed("B02")
class B02_Research(Scene):
    def construct(self):
        st = STAGE("research")
        # 1. most of this week was research (0 - 2.2); posts and websites about virtual waiting rooms (2.3)
        pages = VGroup(*[doc(2.7, 3.0, 6, lines=SOFT, lh=0.16) for _ in range(3)]).arrange(RIGHT, buff=0.5)
        a1 = T("most of this week: research", 60)
        a2 = tag("posts and websites", TEAL, 52, 40)
        a3 = tag("virtual waiting rooms", SLATE, 52, 40)
        low = VGroup(a2, a3).arrange(RIGHT, buff=0.6)
        column([a1, pages, low], 0.5, 0.35)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(a1), FadeIn(pages, shift=UP * 0.1), rt=0.5)
        self.go(2.55, FadeIn(a2), rt=0.3)
        self.go(4.05, FadeIn(a3), rt=0.3)
        # 3. how they let people in a few at a time (5.7)
        crowd = people(6, 4, 0.16, 0.24)
        dr = door(1.0, 3.2)
        site = edge_card(3.0, 3.2, SOFT, 8, 0.18)
        slots = VGroup(*[Circle(radius=0.28, stroke_color=SOFT, stroke_width=8) for _ in range(6)])
        slots.arrange_in_grid(rows=3, cols=2, buff=0.35).move_to(site)
        row = VGroup(crowd, dr, VGroup(site, slots)).arrange(RIGHT, buff=0.8)
        b1 = T("a waiting room", 56)
        b2 = tag("lets people in a few at a time", TEAL, 52, 40)
        column([b1, row, b2], 0.5, 0.35)
        self.go(5.4, *self.out(st), FadeIn(b1), FadeIn(row, shift=UP * 0.1), FadeIn(b2), rt=0.4)
        self.go(6.3)
        movers = [crowd[i].copy() for i in (5, 11, 17)]
        for m, i, k in zip(movers, (5, 11, 17), (0, 2, 4)):
            self.remove(m)
        self.play(*[FadeOut(crowd[i]) for i in (5, 11, 17)],
                  *[m.animate.move_to(slots[k]).scale(1.35) for m, k in zip(movers, (0, 2, 4))], run_time=0.9)
        # 4. first in, first out (8.05), or random like a raffle (10.65)
        left = card(5.6, 5.0, TEAL, PAPER, 6, 0.2)
        right = card(5.6, 5.0, SLATE, PAPER, 6, 0.2)
        VGroup(left, right).arrange(RIGHT, buff=0.4).move_to([0, RCY, 0])
        h1 = T("first in, first out", 52).move_to(left.get_top() + DOWN * 0.6)
        h2 = T("random: a raffle", 52).move_to(right.get_top() + DOWN * 0.6)
        line = VGroup(numball(3, 0.48), numball(2, 0.48), numball(1, 0.48)).arrange(RIGHT, buff=0.28)
        gate = RoundedRectangle(corner_radius=0.1, width=0.3, height=2.3, stroke_width=0, fill_color=TEAL, fill_opacity=1)
        VGroup(line, gate).arrange(RIGHT, buff=0.35).move_to(left.get_center())
        o1 = T("in arrival order", 46).move_to(left.get_bottom() + UP * 0.6)
        drum = Circle(radius=1.38, stroke_color=SOFT, stroke_width=10).move_to(right.get_center())
        pos = ((-0.55, 0.45), (0.55, 0.45), (0.0, -0.56))
        balls = VGroup(*[numball(n, 0.44).move_to(drum.get_center() + np.array([x, y, 0])) for n, (x, y) in zip((2, 3, 1), pos)])
        out_at = right.get_center() + RIGHT * 2.1
        o2 = T("picked at random", 46).move_to(right.get_bottom() + UP * 0.6)
        self.go(7.9, *self.out(st), *[FadeOut(m) for m in movers], FadeIn(left), FadeIn(right), FadeIn(drum),
                FadeIn(balls), rt=0.4)
        self.go(8.45, FadeIn(line), FadeIn(gate), rt=0.3)
        self.go(8.95, FadeIn(h1), rt=0.3)
        self.go(9.4, FadeIn(o1), rt=0.3)
        self.go(9.85, FadeIn(h2), FadeIn(o2), rt=0.3)
        self.go(11.15, balls[1].animate.move_to(out_at), rt=0.4)
        self.finish()


@timed("B03")
class B03_Checking(Scene):
    def construct(self):
        st = STAGE("checked")
        # 1. my rule: nothing goes in without being checked (0 - 3.5)
        h = T("my rule", 64)
        inc = doc(3.0, 2.6, 4, lines=SOFT, lh=0.16)
        chk = VGroup(Circle(radius=0.95, stroke_color=TEAL, stroke_width=11), tick(0.45, TEAL, 14))
        inn = doc(3.0, 2.6, 4, lines=SOFT, lh=0.16)
        flow = VGroup(inc, Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0, color=INK, stroke_width=8), chk,
                      Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0, color=INK, stroke_width=8), inn).arrange(RIGHT, buff=0.3)
        r = tag("nothing goes in without being checked", TEAL, 52, 40)
        column([h, flow, r], 0.55, 0.35)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(h), FadeIn(flow, shift=UP * 0.1), rt=0.5)
        self.go(1.35, FadeIn(r), rt=0.35)
        # 2. one help page was unavailable (3.9), so I used other sources (7.35)
        pg = doc(3.6, 3.1, 5, lines=LINE, lh=0.16)
        x_ = cross(0.9, CRIMSON, 16).move_to(pg)
        pl = T("help page", 52)
        left = VGroup(pl, VGroup(pg, x_)).arrange(DOWN, buff=0.35)
        others = VGroup(*[doc(2.5, 3.1, 5, lines=SOFT, lh=0.16) for _ in range(2)]).arrange(RIGHT, buff=0.35)
        ol = T("other sources", 52)
        right = VGroup(ol, others).arrange(DOWN, buff=0.35)
        both = VGroup(left, right).arrange(RIGHT, buff=1.3)
        un = tag("unavailable", CRIMSON, 52, 40)
        column([both, un], 0.5, 0.35)
        un.shift(RIGHT * (left.get_center()[0] - un.get_center()[0]))
        self.go(3.7, *self.out(st), FadeIn(left[0]), FadeIn(pg, shift=UP * 0.1), rt=0.4)
        self.go(5.9, FadeIn(x_, scale=0.6), FadeIn(un), rt=0.35)
        self.go(7.35, FadeIn(right, shift=LEFT * 0.2), rt=0.35)
        # 3. a news article I opened myself (9.66) did not name the tour or number of shows (12.3); both out (14.9)
        art = doc(4.4, 3.3, 6, lines=INK, lh=0.18)
        al = T("news article", 52)
        a_ = VGroup(al, art).arrange(DOWN, buff=0.35)
        sheet = edge_card(7.0, 3.3, SOFT, 9, 0.18)
        c1 = pchip("tour name", GOLD, 52, pad=0.6, tint=0.45)
        c2 = pchip("number of shows", GOLD, 52, pad=0.6, tint=0.45)
        VGroup(c1, c2).arrange(DOWN, buff=0.55).move_to(sheet).shift(RIGHT * 0.35)
        sl = T("my script", 52)
        s_ = VGroup(sl, VGroup(sheet, c1, c2)).arrange(DOWN, buff=0.35)
        pair = VGroup(a_, s_).arrange(RIGHT, buff=1.0)
        foot = tag("I opened it myself", SLATE, 52, 40)
        column([pair, foot], 0.5, 0.35)
        foot.shift(RIGHT * (a_.get_center()[0] - foot.get_center()[0]))
        nn = tag("not named", CRIMSON, 52, 40).move_to(foot)
        done = tag("removed", CRIMSON, 44, 40).move_to([s_.get_center()[0], foot.get_center()[1], 0])
        cu = Polygon([0, 0, 0], [0, -0.78, 0], [0.2, -0.59, 0], [0.34, -0.9, 0], [0.49, -0.83, 0], [0.35, -0.53, 0],
                     [0.6, -0.53, 0], stroke_color=PAPER, stroke_width=4, fill_color=CRIMSON, fill_opacity=1)
        cu.move_to(art[0].get_corner(DR) + np.array([-0.5, 0.45, 0])).set_z_index(3)
        self.go(9.45, *self.out(st), FadeIn(a_, shift=UP * 0.1), rt=0.4)
        self.go(10.0, FadeIn(cu, shift=UP * 0.3), rt=0.35)
        self.go(10.7, FadeIn(foot), rt=0.3)
        self.go(12.15, FadeOut(foot), FadeIn(nn), FadeIn(s_[0]), FadeIn(sheet), rt=0.35)
        self.go(12.9, FadeIn(c1), rt=0.25)
        self.go(13.2, FadeIn(c2), rt=0.2)
        strikes = VGroup(*[cross(0.17, CRIMSON, 10).move_to(c.get_left() + LEFT * 0.4) for c in (c1, c2)])
        self.go(14.4, FadeIn(strikes, scale=0.6), rt=0.35)
        self.go(14.95, *[c[0].animate.set_fill(interpolate_color(ManimColor(PAPER), ManimColor(LINE), 0.45), 1) for c in (c1, c2)],
                FadeIn(done, shift=UP * 0.1), rt=0.4)
        self.finish()


@timed("B04")
class B04_Listening(Scene):
    def construct(self):
        st = STAGE("listening")
        # 1. listening still matters (0 - 1.8)
        wv = wave(17, 8.5, 2.8, TEAL)
        a1 = T("listening still matters", 68)
        column([wv, a1], 0.7, 0.4)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(wv, shift=UP * 0.1), FadeIn(a1), rt=0.4)
        # 2. the voice said "pre-zels" (1.88) instead of presales (3.45); fixed before building (4.8)
        def word(s, col):
            c = card(4.2, 1.7, col, PAPER, 8, 0.18)
            return VGroup(c, T(s, 72).move_to(c))
        w1, w2 = word('"pre-zels"', CRIMSON), word("presales", TEAL)
        ar = Arrow(LEFT * 0.55, RIGHT * 0.55, buff=0, color=INK, stroke_width=9)
        top = VGroup(w1, ar, w2).arrange(RIGHT, buff=0.35)
        said = T("the voice said", 52)
        said.next_to(w1, UP, buff=0.3)
        want = T("instead of", 52)
        want.next_to(w2, UP, buff=0.3)
        x_ = cross(0.34, CRIMSON, 13).next_to(w1, DOWN, buff=0.25)
        ok = tick(0.38, TEAL, 14).next_to(w2, DOWN, buff=0.25)
        upper = VGroup(top, said, want, x_, ok)
        fz = film_frame(2.3, 1.45)
        fx = tag("fixed before building the video", TEAL, 52, 40)
        lower = VGroup(fz, fx).arrange(RIGHT, buff=0.55)
        column([upper, lower], 0.5, 0.3)
        self.go(1.75, *self.out(st), FadeIn(said), FadeIn(w1, shift=UP * 0.1), rt=0.4)
        self.go(2.75, FadeIn(x_, scale=0.6), rt=0.25)
        self.go(3.0, FadeIn(want), FadeIn(ar), FadeIn(w2), rt=0.28)
        self.go(4.05, FadeIn(ok, scale=0.6), rt=0.25)
        self.go(4.9, FadeIn(lower, shift=UP * 0.1), rt=0.4)
        self.finish()


@timed("B05")
class B05_Takeaway(Scene):
    def construct(self):
        st = STAGE("takeaway")
        # 1. each topic: more familiar with film as code, AI and STEM, my own taste (0 - 9.3)
        head = T("every day, each topic", 60)
        ideas = [idea_card(code_mark(1.0), "film as code", TEAL, 3.65, 3.2),
                 idea_card(nodes_icon(1.7, 1.1), "AI and STEM", SLATE, 3.65, 3.2),
                 idea_card(star(0.7), "my own taste", CRIMSON, 3.65, 3.2)]
        row = VGroup(*ideas).arrange(RIGHT, buff=0.35)
        foot = tag("getting more familiar", TEAL, 52, 40)
        column([head, row, foot], 0.55, 0.3)
        self.go(0.02, FadeIn(st), rt=0.15)
        self.go(0.28, FadeIn(head), *[FadeIn(i[0]) for i in ideas], rt=0.5)
        self.go(2.3, FadeIn(foot), rt=0.35)
        for t_, i in zip((3.1, 4.95, 7.2), ideas):
            self.go(t_, FadeIn(i[1], shift=UP * 0.1), FadeIn(i[2]), rt=0.35)
        # 2. a queue can't make more tickets (9.56); it only decides who gets to try (11.7)
        crowd = people(8, 4, 0.14, 0.2)
        dr = door(1.0, 2.7)
        tk = VGroup(*[ticket(2.5, 0.8) for _ in range(3)]).arrange(DOWN, buff=0.22)
        scene = VGroup(crowd, dr, tk).arrange(RIGHT, buff=0.9)
        q1 = T("a queue can't make more tickets", 60)
        q2 = tag("it only decides who gets to try", TEAL, 52, 40)
        column([q1, scene, q2], 0.55, 0.35)
        self.go(9.35, *self.out(st), FadeIn(q1), FadeIn(scene, shift=UP * 0.1), rt=0.45)
        self.go(11.75, FadeIn(q2), rt=0.35)
        one = crowd[15].copy()
        self.remove(one)
        self.play(crowd[15].animate.set_opacity(0.2),
                  one.animate.move_to(dr.get_center() + RIGHT * 0.95).set_color(CRIMSON).scale(1.5), run_time=0.8)
        # 3. making videos feels like that (14.7): limited time (16.9), choose (18.2), check carefully (19.9)
        h3 = T("making these videos feels a bit like that", 54)
        last = [idea_card(clock(0.62, SLATE, (0.2, 0.0)), "time is\nlimited", SLATE, 3.65, 3.2),
                idea_card(target(0.55, CRIMSON), "what matters\nmost", CRIMSON, 3.65, 3.2),
                idea_card(tick(0.6, TEAL, 15), "check it\ncarefully", TEAL, 3.65, 3.2)]
        row3 = VGroup(*last).arrange(RIGHT, buff=0.35)
        column([h3, row3], 0.65, 0.3)
        self.go(14.55, *self.out(st), FadeOut(one), FadeIn(h3), *[FadeIn(VGroup(i[0], i[1])) for i in last], rt=0.45)
        for t_, i in zip((16.95, 18.3, 19.95), last):
            self.go(t_, FadeIn(i[2], shift=UP * 0.1), rt=0.3)
        self.finish()
