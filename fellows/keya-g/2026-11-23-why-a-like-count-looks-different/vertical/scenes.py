"""Manim scenes for "Why a Like Count Looks Different on Two Phones" (Keya G.), 9:16 portrait (native layouts, not a crop).

Scenes, one per Manim beat in beat_sheet.json:
B02_Hook             two phones, one post: a like lands on one and the other still shows the old count
B04_ManyCopies       one count becomes many copies in different places; one copy fails, the rest still hold it
B05_CatchingUp       an update travels from copy to copy; for a moment two copies differ; eventual consistency
B06_TradeOff         a network cut in two; the system must choose between the latest answer and any answer
B07_TicketsAndLikes  two people, one cinema seat, sold twice; a like count a moment behind is fine
B08_RealSystem       TAO as the paper describes it: reads and writes, the share of writes, availability, under a second
B09_OwnLike          your own like shows at once while the other copies are still catching up (simplified)

Simple drawn shapes only: no Facebook, Instagram, YouTube or other app logos, no screenshots of real apps,
no ticket-site look-alikes. Company names appear as plain text only. Counts on phones and copies are the
symbols N and N+1, never real numbers; the only figures are the ones in SCRIPT.md (a billion, millions, 0.2 percent,
less than one second). People are cursors, never person icons.
Portrait scenes never scale text: font sizes are set directly, with a 40 pt floor, and every line sits above
86 percent of the frame height. One idea at a time, stacked.
Scene length comes from actual_duration_s in beat_sheet.json. The go() times are word timings measured
from each beat's narration audio (faster-whisper), so re-check them if that audio is regenerated.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

# Portrait sync: Manim CE takes pixel dims from -r W,H but leaves frame_width at the 16:9
# default; make the frame 4.5 x 8 units.
try:
    _pw, _ph = config.pixel_width, config.pixel_height
    if _pw and _ph and abs(config.frame_width - config.frame_height * _pw / _ph) > 0.01:
        config.frame_width = config.frame_height * (_pw / _ph)
except Exception:
    pass


HERE = Path(__file__).resolve().parent
DUR = {"B02": 11.46, "B04": 12.61, "B05": 13.21, "B06": 18.01, "B07": 13.31, "B08": 21.14, "B09": 11.65}
for _p in (HERE / "beat_sheet.json", HERE.parent / "beat_sheet.json"):
    if _p.is_file():
        DUR = {b["beat_id"]: b["actual_duration_s"] for b in json.loads(_p.read_text())["beats"]}
        break

# humanitarians palette: runtime/remotion/src/tokens/humanitarians.ts
CREAM = "#F3EBDD"
INK = "#2F2A26"
TEAL = "#1F4E5F"      # the kept, passing or correct thing
CRIMSON = "#E4572E"   # the one accent per beat: the thing being questioned or stopped
MUTED = "#5C5448"     # secondary text
PALE = "#9C927F"      # structure that is not text
PAPER = "#F3EBDD"     # card fill: same as the page, so cards read as outlines and keep the frame dark overall
BORDER = "#6A604F"    # outline of cards/windows that enclose text

# Portrait safe band: nothing sits below FLOOR (the bottom 14 percent of the frame stays empty).
SAFE_X = 1.95
FLOOR = -2.85
MIN_FS = 40           # portrait text floor: font sizes are set directly and never scaled
PORTRAIT = True



def LP(l, p):
    """Pick the landscape or the portrait value."""
    return p if PORTRAIT else l


def T(text, size=40, color=INK, max_w=None, **kw):
    """Text that is never scaled: if it is too wide the font size itself is reduced, so the size a
    scene reports is the size on screen. A "\\n" gives centred lines."""
    ls = kw.pop("line_spacing", 1)
    if max_w is None:
        max_w = LP(12.0, 3.7)
    if "\n" in text:
        lines = [T(l, size, color, max_w, **kw) for l in text.split("\n")]
        return VGroup(*lines).arrange(DOWN, buff=.14 * ls * size / 40)
    m = Text(text, font="EB Garamond", font_size=size, color=color, **kw)
    while max_w and m.width > max_w and size > MIN_FS:
        size -= 2
        m = Text(text, font="EB Garamond", font_size=size, color=color, **kw)
    return m


def check_mark(x, y, s=.3, color=TEAL, w=10):
    return VMobject(stroke_color=color, stroke_width=w).set_points_as_corners(
        [[x - s, y, 0], [x - s * .35, y - s * .75, 0], [x + s, y + s * .8, 0]])


def cross_mark(x, y, s=.4, color=CRIMSON, w=12):
    return VGroup(Line([x - s, y - s, 0], [x + s, y + s, 0], stroke_color=color, stroke_width=w),
                  Line([x - s, y + s, 0], [x + s, y - s, 0], stroke_color=color, stroke_width=w))


def card(w, h, color=None):
    return RoundedRectangle(width=w, height=h, corner_radius=.2, stroke_color=color or BORDER,
                            stroke_width=6, fill_color=PAPER, fill_opacity=1)


def pointer(s=1.0, color=INK):
    pts = [(0, 0), (0, -1.0), (.27, -.76), (.46, -1.18), (.62, -1.1), (.43, -.7), (.76, -.7)]
    return Polygon(*[[x * s * .7, y * s * .7, 0] for x, y in pts], stroke_color=CREAM, stroke_width=3,
                   fill_color=color, fill_opacity=1)


def tip_to(m, x, y):
    v = m.get_vertices()
    if len(v) == 0:
        return np.array([x, y, 0])
    return np.array([x, y, 0]) - v[0]


# ---- plain drawings: nothing copied from any app ------------------------------------------------
def heart(s, liked=False):
    f = lambda t: np.array([16 * np.sin(t) ** 3, 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t)
                            - np.cos(4 * t), 0]) * (s / 32)
    col = CRIMSON if liked else BORDER
    h = ParametricFunction(f, t_range=[0, TAU, .04], stroke_color=col, stroke_width=7,
                           fill_color=CRIMSON, fill_opacity=1 if liked else 0)
    return h.move_to(ORIGIN)


def cnt(s, fs, left=None, center=None):
    m = T(s, fs, INK)
    if left is not None:
        m.move_to(np.array([left[0] + m.width / 2, left[1], 0]))
    if center is not None:
        m.move_to(center)
    return m


def post_phone(w, h, label="N", fs=60):
    """A generic phone or card showing one post: a picture block, two text bars, a heart and a count.
    A wide card puts the picture on the left; a tall phone puts it on top."""
    body = RoundedRectangle(width=w, height=h, corner_radius=.3, stroke_color=BORDER, stroke_width=7,
                            fill_color=PAPER, fill_opacity=1)
    def bar(bw, x, y):
        return RoundedRectangle(width=bw, height=.17, corner_radius=.08, stroke_width=0, fill_color=MUTED,
                                fill_opacity=.8).move_to([x, y, 0])
    anchor = "left"
    if w > h * 1.1:
        anchor = "center"
        iw = w * .34
        img = RoundedRectangle(width=iw, height=h - .6, corner_radius=.15, stroke_color=BORDER, stroke_width=5,
                               fill_opacity=0).move_to([-w / 2 + .3 + iw / 2, 0, 0])
        rx = (-w / 2 + .3 + iw + .25 + w / 2 - .3) / 2
        bars = []
        hs = min(.55, h * .28)
        hrt = heart(hs).move_to([rx, h * .17, 0])
        c = cnt(label, fs, center=[rx, -h * .2, 0])
    else:
        img = RoundedRectangle(width=w - .6, height=h * .36, corner_radius=.15, stroke_color=BORDER,
                               stroke_width=5, fill_opacity=0).move_to([0, h * .5 - .35 - h * .18, 0])
        bars = [bar((w - .6) * .8, -(w - .6) * .1, img.get_bottom()[1] - .3),
                bar((w - .6) * .55, -(w - .6) * .225, img.get_bottom()[1] - .6)]
        hs = min(.7, h * .17)
        hy = -h / 2 + .3 + hs * .55
        hrt = heart(hs).move_to([-w / 2 + .4 + hs / 2, hy, 0])
        c = cnt(label, fs, left=(hrt.get_right()[0] + .3, hy))
    g = VGroup(body, img, *bars, hrt, c)
    g.hrt, g.cnt, g.hs, g.fs, g.anchor = hrt, c, hs, fs, anchor
    return g


def set_count(ph, s):
    if ph.anchor == "center":
        new = cnt(s, ph.fs, center=ph.cnt.get_center())
    else:
        new = cnt(s, ph.fs, left=(ph.cnt.get_left()[0], ph.cnt.get_center()[1]))
    return Transform(ph.cnt, new)


def like_it(ph):
    return Transform(ph.hrt, heart(ph.hs, True).move_to(ph.hrt))


def count_card(w, h, label="N", fs=80):
    c = card(w, h)
    hs = h * .42
    hrt = heart(hs).move_to([-w * .22, 0, 0])
    t = cnt(label, fs, left=(hrt.get_right()[0] + .35, 0))
    g = VGroup(c, hrt, t)
    g.hrt, g.cnt, g.hs, g.fs, g.anchor = hrt, t, hs, fs, "left"
    return g


def cylinder(w, h, label=None, fs=40):
    body = RoundedRectangle(width=w, height=h, corner_radius=w * .16, stroke_color=BORDER, stroke_width=6,
                            fill_color=PAPER, fill_opacity=1)
    top = Ellipse(width=w, height=w * .36, stroke_color=BORDER, stroke_width=6, fill_color=PAPER,
                  fill_opacity=1).move_to([0, h / 2 - w * .04, 0])
    g = VGroup(body, top)
    if label:
        t = T(label, fs, INK).move_to([0, -h * .08, 0])
        g.add(t)
        g.lab = t
    return g


def blob(cx, cy, w, h, seed=1, n=44):
    rng = np.random.RandomState(seed)
    ph = rng.uniform(0, TAU, 3)
    pts = []
    for a in np.linspace(0, TAU, n, endpoint=False):
        k = 1 + .09 * np.sin(2 * a + ph[0]) + .06 * np.sin(3 * a + ph[1]) + .04 * np.sin(5 * a + ph[2])
        pts.append([cx + w / 2 * k * np.cos(a), cy + h / 2 * k * np.sin(a), 0])
    return Polygon(*pts, stroke_color=BORDER, stroke_width=5, fill_color=PAPER, fill_opacity=.55)


def stopwatch(r):
    body = Circle(radius=r, stroke_color=BORDER, stroke_width=8, fill_color=PAPER, fill_opacity=1)
    btn = RoundedRectangle(width=r * .4, height=r * .22, corner_radius=r * .05, stroke_color=BORDER,
                           stroke_width=7, fill_color=PAPER, fill_opacity=1).move_to([0, r + r * .1, 0])
    return VGroup(btn, body, Dot(radius=r * .1, color=INK))


def hand(r, ang):
    return Line(ORIGIN, [r * .75 * np.cos(ang), r * .75 * np.sin(ang), 0], stroke_color=CRIMSON, stroke_width=12)


class Timed:
    _min_fs = 999

    def setup(self):
        self.camera.background_color = CREAM
        self._min_fs = 999

    @property
    def now(self):
        return self.renderer.time

    def _scan(self):
        """Smallest visible text so far; a QC line is printed for anything under MIN_FS."""
        try:
            for m in self.mobjects:
                for s in m.get_family():
                    if isinstance(s, Text) and float(s.get_fill_opacity()) > .05 and float(s.width) > 0:
                        self._min_fs = min(self._min_fs, float(s.font_size))
                        if float(s.font_size) < MIN_FS:
                            print(f"QC {self.BEAT}: text '{s.text[:24]}' is {float(s.font_size):.0f} (< {MIN_FS})")
        except (TypeError, AttributeError):
            pass

    def go(self, t, *anims, rt=0.5):
        gap = t - self.now
        if gap > 1e-3:
            self.wait(gap)
        elif gap < -0.05:
            print(f"QC {self.BEAT}: cue {t}s is late by {-gap:.2f}s")
        if anims:
            self.play(*anims, **({} if rt is None else {"run_time": rt}))
        self._scan()

    def sched(self, t, items):
        """items: [(offset_s, animation)] -> one play that starts each animation `offset_s` after t."""
        group = AnimationGroup(*[Succession(Wait(o), a) if o > 1e-3 else a for o, a in items])
        self.go(t, group, rt=None)

    def finish(self):
        self._scan()
        gap = DUR[self.BEAT] - self.now
        if gap > 1e-3:
            self.wait(gap)
        else:
            print(f"QC {self.BEAT}: scene ends {-gap:.2f}s after its audio")
        print(f"QC {self.BEAT}: smallest text {self._min_fs:.0f}")


def timed(beat):
    """Give a scene the Timed helpers. Each scene stays `class Name(Scene)` because the runner finds
    scenes by that exact text, so a Scene subclass would be missed."""
    def wrap(cls):
        for name, value in vars(Timed).items():
            if not name.startswith("__"):
                setattr(cls, name, value)
        cls.BEAT = beat
        return cls
    return wrap


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        if PORTRAIT:
            pa = post_phone(2.9, 2.5, "N", 52).move_to([-.45, 1.5, 0])
            pb = post_phone(2.9, 2.5, "N", 52).move_to([-.45, -1.4, 0])
        else:
            pa = post_phone(3.1, 5.4, "N", 60).move_to([-3.2, .15, 0])
            pb = post_phone(3.1, 5.4, "N", 60).move_to([3.2, .15, 0])
        ill = T("illustrative", LP(40, 44), MUTED).move_to(LP([0, -3.1, 0], [0, 3.05, 0]))
        # 0.0: someone likes a post: two phones, one post, one count
        self.go(.1, FadeIn(pa), FadeIn(pb), FadeIn(ill), rt=.7)
        hp = pa.hrt.get_center()
        if PORTRAIT:
            ptr = Circle(radius=.2, stroke_color=TEAL, stroke_width=9).move_to(hp)
            self.go(.8, FadeIn(ptr, scale=.5), rt=.3)
        else:
            ptr = pointer(1.6)
            ptr.shift(tip_to(ptr, hp[0] + 1.0, hp[1] - .9))
            self.go(.7, FadeIn(ptr), rt=.2)
            self.go(.95, ptr.animate.shift(tip_to(ptr, hp[0] + .1, hp[1] - .1)), rt=.35)
        # 1.24: likes: the heart fills and the left count steps up
        self.go(1.3, like_it(pa), set_count(pa, "N+1"), rt=.3)
        self.go(1.7, FadeOut(ptr), rt=.3)
        # 4.68: until that person refreshes: the right phone stays put and a refresh arrow appears
        arc = Arc(radius=LP(.38, .3), start_angle=.6, angle=4.5, stroke_color=TEAL, stroke_width=10)
        arc.add_tip(tip_length=.24, tip_width=.24)
        arc.move_to(LP([5.7, 1.5, 0], [1.45, -1.4, 0]))
        self.go(5.5, FadeIn(arc), rt=.3)
        self.go(5.7, Rotate(arc, angle=-TAU, about_point=arc.get_center(), rate_func=smooth, run_time=.8), rt=None)
        # 6.42: refreshed: the right phone now shows the updated count
        self.go(6.5, set_count(pb, "N+1"), FadeOut(arc), rt=.3)
        # 6.94: two phones, the same post
        self.go(7.0, Succession(ScaleInPlace(VGroup(pa, pb), 1.03, run_time=.4), ScaleInPlace(VGroup(pa, pb), 1 / 1.03, run_time=.4)), rt=None)
        # 8.98: two different numbers: another like lands on the left phone, so the counts differ again
        self.go(8.9, set_count(pa, "N+2"), rt=.3)
        self.go(9.3, Succession(ScaleInPlace(VGroup(pa.cnt, pb.cnt), 1.25, run_time=.35), ScaleInPlace(VGroup(pa.cnt, pb.cnt), 1 / 1.25, run_time=.35)), rt=None)
        # 10.98: which one is right?
        q = T("?", LP(190, 120), CRIMSON).move_to(LP([0, .15, 0], [1.45, .75, 0]))
        self.go(10.6, FadeIn(q, scale=.6), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_ManyCopies(Scene):
    def construct(self):
        if PORTRAIT:
            src = count_card(3.6, 2.8, "N", 100).move_to([0, .5, 0])
            blobs = [blob(-.15, 1.0, 2.8, 3.2, 3), blob(.15, -1.3, 2.8, 2.6, 5)]
            spots = [(-1.0, 1.7), (.9, 1.0), (-.9, .2), (.8, -1.0), (-.3, -1.7)]
            cw, ch, cf = 1.0, 1.15, 44
            rep_pos, av_pos, rs, avs = [0, 3.0, 0], [0, -2.7, 0], 52, 52
        else:
            src = count_card(3.8, 2.6, "N", 96).move_to([0, .2, 0])
            blobs = [blob(-3.4, -.4, 4.8, 4.2, 3), blob(3.4, -.3, 4.8, 4.2, 5), blob(0, -1.9, 2.8, 1.5, 8)]
            spots = [(-4.5, .4), (-2.3, -1.2), (2.3, .5), (4.4, -.8), (0, -1.9)]
            cw, ch, cf = 1.25, 1.4, 48
            rep_pos, av_pos, rs, avs = [-3.4, 2.9, 0], [3.4, 2.9, 0], 68, 68
        self.go(.1, FadeIn(src), rt=.6)
        # 3.0: many copies in different places
        for b in blobs:
            b.set_opacity(0)
        cyls = [cylinder(cw, ch, "N", cf).move_to([x, y, 0]) for x, y in spots]
        self.go(2.9, *[b.animate.set_fill(PAPER, opacity=.55).set_stroke(opacity=1) for b in blobs],
                src.animate.move_to([spots[0][0], spots[0][1], 0]).set_opacity(.5), rt=.7)
        self.add(*blobs)
        self.go(3.7, FadeOut(src), LaggedStart(*[FadeIn(c, scale=.5) for c in cyls], lag_ratio=.25), rt=1.4)
        # 6.46: replication
        rep = T("replication", rs, TEAL).move_to(rep_pos)
        self.go(6.0, FadeIn(rep, shift=DOWN * .1), rt=.3)
        # 8.62: available
        av = T("available", avs, TEAL).move_to(av_pos)
        self.go(8.5, FadeIn(av, shift=DOWN * .1), rt=.5)
        # 11.3: if one copy fails: one greys out with a cross, the others keep the count
        bad = cyls[1]
        self.go(11.0, FadeOut(bad.lab), bad.animate.set_opacity(.4), rt=.3)
        x = cross_mark(bad.get_center()[0], bad.get_center()[1], .38, CRIMSON, 12)
        self.go(11.35, Create(x), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_CatchingUp(Scene):
    def construct(self):
        if PORTRAIT:
            cps = [count_card(3.4, 1.45, "N", 56).move_to([0, y, 0]) for y in (2.65, 1.1, -.45)]
        else:
            cps = [count_card(3.7, 2.8, "N", 64).move_to([x, 1.3, 0]) for x in (-4.35, 0, 4.35)]
        self.go(.1, *[FadeIn(c) for c in cps], rt=.6)
        dot = Dot(radius=.2, color=CRIMSON)
        # 1.3: copies take time to update: a new like lands on the first copy
        c0 = cps[0]
        self.go(.9, like_it(c0), set_count(c0, "N+1"), rt=.4)
        def hop(a, b):
            return (a.get_right(), b.get_left()) if not PORTRAIT else (a.get_bottom(), b.get_top())
        dot.move_to(hop(cps[0], cps[1])[0])
        # 2.44: for a moment: the update travels to the second copy and stops
        self.go(2.3, FadeIn(dot), rt=.2)
        self.go(2.6, dot.animate.move_to(hop(cps[0], cps[1])[1]), rt=.9)
        self.go(3.5, set_count(cps[1], "N+1"), FadeOut(dot), rt=.3)
        # 3.42: two copies can show different numbers: the first and the last differ, held
        lab = T("different numbers", LP(60, 52), CRIMSON).move_to(LP([0, -1.9, 0], [0, -1.95, 0]))
        self.go(4.5, FadeIn(lab, shift=UP * .1), rt=.4)
        # 6.0: the update reaches the last copy
        dot2 = Dot(radius=.2, color=CRIMSON).move_to(hop(cps[1], cps[2])[0])
        self.go(5.7, FadeIn(dot2), rt=.2)
        self.go(5.9, dot2.animate.move_to(hop(cps[1], cps[2])[1]), rt=.7)
        self.go(6.6, set_count(cps[2], "N+1"), FadeOut(dot2), FadeOut(lab), rt=.3)
        # 6.68: eventual consistency
        ec = T(LP("eventual consistency", "eventual\nconsistency"), LP(84, 60), TEAL, line_spacing=.9)
        ec.move_to(LP([0, -1.0, 0], [0, 2.45, 0]))
        if PORTRAIT:
            self.go(6.95, *[FadeOut(c) for c in cps], rt=.3)
        self.go(LP(6.7, 7.25), FadeIn(ec, shift=UP * .1), rt=.5)
        # 8.56: if no new changes are made, all the copies return the latest value
        rule = T(LP("If no new changes are made, all the copies\neventually return the latest value.",
                    "If no new\nchanges are\nmade, all the\ncopies return\nthe latest\nvalue."),
                 LP(50, 46), INK, line_spacing=.9)
        rule.move_to(LP([0, -2.45, 0], [0, -.45, 0]))
        self.go(8.9, FadeIn(rule), rt=.5)
        if PORTRAIT:
            ticks = [check_mark(x, -2.6, .22, TEAL, 11) for x in (-1.0, 0, 1.0)]
        else:
            ticks = [check_mark(c.get_right()[0] - .45, c.get_top()[1] - .4, .2, TEAL, 11) for c in cps]
        self.go(12.0, *[Create(k) for k in ticks], rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_TradeOff(Scene):
    def construct(self):
        ttl = T("CAP theorem", LP(68, 56), TEAL)
        if PORTRAIT:
            ga = [cylinder(.95, 1.05).move_to([x, 1.9, 0]) for x in (-1.2, 0, 1.2)]
            gb = [cylinder(.95, 1.05).move_to([x, -.7, 0]) for x in (-1.2, 0, 1.2)]
            ttl.move_to([0, 3.05, 0])
            link = Line([0, 1.25, 0], [0, -.05, 0], stroke_color=BORDER, stroke_width=12)
            sepa, sepb = UP * .3, DOWN * .3
        else:
            ga = [cylinder(1.35, 1.9).move_to([x, .85, 0]) for x in (-5.2, -3.7, -2.2)]
            gb = [cylinder(1.35, 1.9).move_to([x, .85, 0]) for x in (2.2, 3.7, 5.2)]
            ttl.move_to([0, 3.05, 0])
            link = Line([-1.45, .85, 0], [1.45, .85, 0], stroke_color=BORDER, stroke_width=12)
            sepa, sepb = LEFT * .3, RIGHT * .3
        grpa, grpb = VGroup(*ga), VGroup(*gb)
        self.go(.1, FadeIn(grpa), FadeIn(grpb), Create(link), rt=.7)
        # 3.98: the CAP theorem (plain text)
        self.go(3.9, FadeIn(ttl, shift=DOWN * .1), rt=.5)
        # 5.0: when part of a network can't reach the rest: the line breaks, the groups sit apart
        cutx = cross_mark(*(link.get_center()[:2]), .38, CRIMSON, 12)
        self.go(6.4, FadeOut(link), Create(cutx), grpa.animate.shift(sepa), grpb.animate.shift(sepb), rt=.8)
        # 8.8: a system has to choose: a question arrives
        q = T("the count?", LP(56, 48), INK).move_to(LP([0, -1.05, 0], [0, 3.05, 0]))
        if PORTRAIT:
            self.go(8.5, FadeOut(ttl), FadeIn(q, shift=DOWN * .1), rt=.4)
        else:
            self.go(8.3, FadeIn(q, shift=DOWN * .1), rt=.4)
        # 9.9 and 15.0: two answer cards
        if PORTRAIT:
            c1 = VGroup(card(3.9, 3.85, TEAL), T("always the\nmost recent\nanswer, even if\nthat sometimes\nmeans no\nanswer at all", 42, INK,
                                                line_spacing=1.3)).move_to([0, .72, 0])
            c2 = VGroup(card(3.9, 2.0, CRIMSON), T("always an answer,\neven if it's a\nlittle old", 42, INK,
                                                    line_spacing=1.0)).move_to([0, -2.4, 0])
            self.go(9.6, FadeOut(grpa), FadeOut(grpb), FadeOut(cutx), rt=.3)
        else:
            c1 = VGroup(card(6.1, 2.9, TEAL), T("always the most\nrecent answer, even if\nthat sometimes means\nno answer at all", 44, INK,
                                                line_spacing=.8)).move_to([-3.35, -2.0, 0])
            c2 = VGroup(card(6.1, 2.9, CRIMSON), T("always an answer,\neven if it's\na little old", 44, INK,
                                                   line_spacing=.8)).move_to([3.35, -2.0, 0])
            self.go(9.5, grpa.animate.shift(UP * .85), grpb.animate.shift(UP * .85),
                    link.animate.shift(UP * .85), cutx.animate.shift(UP * .85), q.animate.move_to([0, .1, 0]), rt=.35)
        self.go(9.9, FadeIn(c1, shift=UP * .15), rt=.6)
        self.go(15.0, FadeIn(c2, shift=UP * .15), rt=.6)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B07")
class B07_TicketsAndLikes(Scene):
    def construct(self):
        s, gap = LP(.85, .66), LP(.2, .13)
        cols, rows = LP(6, 5), 4
        seats = VGroup(*[RoundedRectangle(width=s, height=s, corner_radius=s * .2, stroke_color=BORDER,
                                          stroke_width=5, fill_color=PAPER, fill_opacity=1)
                         for _ in range(cols * rows)]).arrange_in_grid(rows=rows, cols=cols, buff=gap)
        seats.move_to(LP([-3.1, .15, 0], [0, .35, 0]))
        mine = seats[LP(8, 7)]
        hl = RoundedRectangle(width=s, height=s, corner_radius=s * .2, stroke_color=TEAL, stroke_width=9,
                              fill_color=TEAL, fill_opacity=.25).move_to(mine)
        who = T("Keya's example", LP(40, 44), MUTED).move_to(LP([-3.1, -2.7, 0], [0, -2.65, 0]))
        # 2.9: two people try to buy the same cinema seat
        self.go(.1, FadeIn(seats), rt=.6)
        self.go(2.7, FadeIn(hl), FadeIn(who), rt=.4)
        ta, tb = mine.get_center()[:2]
        p1, p2 = pointer(LP(1.5, 1.2)), pointer(LP(1.5, 1.2))
        p1.shift(tip_to(p1, ta - LP(2.4, 1.6), tb + LP(1.6, 1.8)))
        p2.shift(tip_to(p2, ta + LP(2.4, 1.6), tb + LP(1.6, 1.8)))
        self.go(3.4, FadeIn(p1), FadeIn(p2), rt=.3)
        self.go(3.8, p1.animate.shift(tip_to(p1, ta - .15, tb - .1)), p2.animate.shift(tip_to(p2, ta + .15, tb - .1)),
                rt=1.0)
        # 5.66: the system has to be exactly right
        ex = T("exactly right", LP(64, 56), TEAL).move_to(LP([3.4, .9, 0], [0, 2.95, 0]))
        self.go(6.0, FadeIn(ex, shift=DOWN * .1), rt=.5)
        # 8.0: or the seat is sold twice
        bad = Line(mine.get_corner(UL), mine.get_corner(DR), stroke_color=CRIMSON, stroke_width=12)
        sold = T("sold twice", LP(64, 56), CRIMSON).move_to(LP([3.4, -.9, 0], [0, -1.9, 0]))
        self.go(8.6, FadeOut(ex), FadeOut(p1), FadeOut(p2), Create(bad), FadeIn(sold, shift=UP * .1), rt=.5)
        # 10.08: but a like count that's a moment behind
        if PORTRAIT:
            self.go(9.7, *[FadeOut(m) for m in (seats, hl, bad, sold, who)], rt=.4)
            lc = count_card(3.7, 3.1, "N", 100).move_to([0, 1.55, 0])
            note = T("a moment\nbehind", 56, MUTED, line_spacing=.9).move_to([0, -1.1, 0])
        else:
            lc = count_card(4.9, 3.4, "N", 120).move_to([3.7, 1.2, 0])
            note = T("a moment behind", 52, MUTED).move_to([3.7, -1.0, 0])
        if not PORTRAIT:
            self.go(9.7, FadeOut(sold), rt=.3)
        self.go(10.0, FadeIn(lc), rt=.5)
        self.go(10.8, FadeIn(note, shift=UP * .1), rt=.3)
        # 12.76: that's fine
        fine = T("fine", 76, TEAL).move_to(LP([3.7, -2.4, 0], [-.4, -2.4, 0]))
        ck = check_mark(fine.get_right()[0] + .55, fine.get_center()[1], .3, TEAL, 12)
        self.go(12.5, FadeIn(fine), Create(ck), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_RealSystem(Scene):
    def construct(self):
        L = not PORTRAIT
        ttl = T("TAO", LP(100, 130), INK).move_to(LP([-4.5, 2.85, 0], [0, 1.3, 0]))
        pap = T(LP("a research paper", "a research\npaper"), LP(52, 56), MUTED, line_spacing=.9).move_to(
            LP([2.0, 2.85, 0], [0, -.4, 0]))
        # 3.26: called TAO, in a research paper (plain text, no logo)
        self.go(3.0, FadeIn(ttl, shift=DOWN * .1), rt=.5)
        self.go(4.5, FadeIn(pap, shift=DOWN * .1), rt=.5)
        # 7.0: it handled a billion reads and millions of writes every second
        bw = LP(10.8, 3.7)
        reads = Rectangle(width=bw, height=.6, stroke_width=0, fill_color=TEAL, fill_opacity=1)
        writes = Rectangle(width=bw * .06, height=.6, stroke_width=0, fill_color=CRIMSON, fill_opacity=1)
        rl = T("a billion reads", LP(52, 54), INK)
        wl = T(LP("millions of writes", "millions\nof writes"), LP(52, 52), INK, line_spacing=.9)
        ev = T("every second", LP(48, 52), MUTED)
        if L:
            reads.move_to([0, .9, 0]).align_to([-5.4, 0, 0], LEFT)
            writes.move_to([0, -.9, 0]).align_to([-5.4, 0, 0], LEFT)
            rl.next_to(reads, UP, buff=.15).align_to(reads, LEFT)
            wl.next_to(writes, UP, buff=.15).align_to(writes, LEFT)
            ev.move_to([0, -2.3, 0])
        else:
            reads.move_to([0, 2.05, 0]).align_to([-1.85, 0, 0], LEFT)
            writes.move_to([0, -.45, 0]).align_to([-1.85, 0, 0], LEFT)
            rl.next_to(reads, UP, buff=.15).align_to(reads, LEFT)
            wl.next_to(writes, UP, buff=.15).align_to(writes, LEFT)
            ev.move_to([0, -1.7, 0])
        if PORTRAIT:
            self.go(5.9, FadeOut(ttl), FadeOut(pap), rt=.3)
        else:
            self.go(5.9, ttl.animate.move_to([-4.5, 2.85, 0]), pap.animate.move_to([2.0, 2.85, 0]), rt=.4)
        self.go(7.4, FadeIn(rl), GrowFromEdge(reads, LEFT), rt=.8)
        self.go(8.6, FadeIn(wl), GrowFromEdge(writes, LEFT), rt=.5)
        self.go(9.4, FadeIn(ev), rt=.4)
        # 10.64: only 0.2% of requests were writes
        whole_w = LP(10.8, 3.7)
        whole = Rectangle(width=whole_w, height=.9, stroke_color=BORDER, stroke_width=6, fill_color=PAPER,
                          fill_opacity=1)
        whole.move_to(LP([0, .1, 0], [0, 1.0, 0])).align_to([LP(-5.4, -1.85), 0, 0], LEFT)
        sl = Rectangle(width=.2, height=.9, stroke_width=0, fill_color=CRIMSON, fill_opacity=1).move_to(
            [whole.get_left()[0] + .1, whole.get_center()[1], 0])
        tl = T(LP("0.2% of requests were writes", "0.2% of requests\nwere writes"), LP(60, 58), INK,
               line_spacing=.9).move_to(LP([0, -1.4, 0], [0, -.6, 0]))
        nt = T("not to scale", LP(44, 44), MUTED).move_to(LP([0, -2.5, 0], [0, -1.7, 0]))
        self.go(10.65, *[FadeOut(m) for m in (rl, wl, reads, writes, ev)], rt=.2)
        self.go(10.85, FadeIn(whole), rt=.2)
        self.go(11.2, FadeIn(sl), FadeIn(tl, shift=UP * .1), FadeIn(nt), rt=.5)
        # 14.56: it explicitly favoured availability over strong consistency
        fav = T(LP("favoured availability\nover strong consistency", "favoured\navailability\nover strong\nconsistency"),
                LP(84, 76), INK, line_spacing=.9).move_to(LP([0, -.2, 0], [0, .6, 0]))
        self.go(13.9, *[FadeOut(m) for m in (whole, sl, tl, nt)], rt=.3)
        self.go(14.4, FadeIn(fav, shift=UP * .1), rt=.6)
        # 18.4: its copies usually caught up in less than a second
        sw = stopwatch(LP(1.6, 1.3))
        lt = T(LP("less than 1 second", "less than\n1 second"), LP(64, 64), TEAL, line_spacing=.9)
        cu = T(LP("copies usually catch up", "copies usually\ncatch up"), LP(54, 52), INK, line_spacing=.9)
        if PORTRAIT:
            sw.move_to([0, 1.5, 0])
            lt.move_to([0, -.7, 0])
            cu.move_to([0, -2.4, 0])
        else:
            sw.move_to([-3.4, -.45, 0])
            lt.move_to([2.2, .1, 0])
            cu.move_to([2.2, -1.2, 0])
        hnd = hand(LP(1.6, 1.3), PI / 2).shift(sw[1].get_center())
        self.go(17.3, FadeOut(fav), FadeIn(sw), FadeIn(hnd), FadeIn(cu, shift=UP * .1), rt=.4)
        self.go(17.75, FadeIn(lt), rt=.2)
        self.go(17.95, Rotate(hnd, angle=-PI * .5, about_point=sw[1].get_center(), rate_func=smooth, run_time=1.2),
                rt=None)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_OwnLike(Scene):
    def construct(self):
        if PORTRAIT:
            ph = post_phone(3.3, 1.4, "N", 56).move_to([0, 1.5, 0])
            near = card(3.8, 1.25).move_to([0, 0, 0])
            near_t = T("nearby\ncopy", 40, INK, line_spacing=.8)
            near_t.move_to(near.get_left() + RIGHT * (.3 + near_t.width / 2))
            n_ref = cnt("N+1", 44)
            ncx = near.get_right()[0] - .3 - n_ref.width / 2
            ncount = cnt("N", 44, center=[ncx, near.get_center()[1], 0])
            db = cylinder(1.0, .8).move_to([0, -1.1, 0])
            side = [cylinder(.8, .6, "N", 40).move_to([x, -1.85, 0]) for x in (-1.2, .0, 1.2)]
            simp = T("Simplified", 40, MUTED).move_to([0, -2.62, 0])
            rw = T("read-after-write\nconsistency", 42, TEAL, line_spacing=.8).move_to([0, 2.86, 0])
        else:
            ph = post_phone(2.8, 4.6, "N", 52).move_to([-4.8, .15, 0])
            near = card(4.6, 1.3).move_to([-.6, 1.6, 0])
            near_t = T("nearby copy", 42, INK).move_to(near.get_center() + LEFT * .8)
            ncount = cnt("N", 64, center=near.get_center() + RIGHT * 1.6)
            db = cylinder(2.1, 1.6, "database", 36).move_to([-.6, -1.2, 0])
            side = [cylinder(1.2, 1.35, "N", 52).move_to([x, y, 0]) for x, y in ((4.2, 1.6), (5.2, -.1), (4.2, -1.8))]
            simp = T("Simplified", 40, MUTED).move_to([4.7, 3.1, 0])
            rw = T("read-after-write consistency", 62, TEAL).move_to([0, -2.95, 0])
        self.go(.1, FadeIn(ph), FadeIn(near), FadeIn(near_t), FadeIn(ncount), FadeIn(db), *[FadeIn(s) for s in side],
                FadeIn(simp), rt=.7)
        # 0.0: so why do I see my own like straight away: my phone steps up at once
        hp = ph.hrt.get_center()
        if PORTRAIT:
            ptr = Circle(radius=.2, stroke_color=TEAL, stroke_width=9).move_to(hp)
            self.go(.9, FadeIn(ptr, scale=.5), rt=.3)
        else:
            ptr = pointer(1.5)
            ptr.shift(tip_to(ptr, hp[0] + 1.0, hp[1] - .9))
            self.go(.8, FadeIn(ptr), rt=.2)
            self.go(1.0, ptr.animate.shift(tip_to(ptr, hp[0] + .1, hp[1] - .1)), rt=.3)
        self.go(1.4, like_it(ph), set_count(ph, "N+1"), rt=.3)
        self.go(1.8, FadeOut(ptr), rt=.2)
        # 2.7: read-after-write consistency: the like goes to the nearby copy, then the database
        self.go(2.7, FadeIn(rw, shift=UP * .1), rt=.5)
        a1, a2 = (ph.get_right(), near.get_left()) if not PORTRAIT else (ph.get_bottom(), near.get_top())
        dot = Dot(radius=.2, color=CRIMSON).move_to(a1)
        self.go(3.2, FadeIn(dot), rt=.2)
        self.go(3.4, dot.animate.move_to(a2), rt=.7)
        self.go(4.2, Transform(ncount, cnt("N+1", LP(64, 44), center=ncount.get_center())), rt=.3)
        self.go(4.5, dot.animate.move_to(db.get_top() if not PORTRAIT else db.get_top() + UP * .02), rt=.7)
        # 6.72: the person who makes a change sees it right away
        ring = SurroundingRectangle(ph, color=TEAL, buff=LP(.12, .07), corner_radius=.3, stroke_width=9)
        self.go(6.7, Create(ring), rt=.5)
        # 9.66: even before every copy has caught up: the other copies still read N, held
        self.go(9.4, Succession(ScaleInPlace(VGroup(*side), 1.08, run_time=.45), ScaleInPlace(VGroup(*side), 1 / 1.08, run_time=.45)), rt=None)
        # 10.8: they catch up
        self.go(10.8, *[Transform(s.lab, T("N+1", s.lab.font_size, INK).move_to(s.lab)) for s in side],
                FadeOut(dot), rt=.4)
        self.finish()
