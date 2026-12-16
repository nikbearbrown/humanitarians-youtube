"""Manim scenes for "Is My Phone Always Listening?" (Keya G.), 16:9.

One scene per Manim beat in beat_sheet.json:
B02_Hook               talking about a trip and something to buy; a feed of ads; the question; a voice assistant
B04_TinyListener       a strip of sound passes a tiny listener; only "Hey Siri" lights it and wakes the rest of Siri
B05_ConfidenceScore    sound becomes guesses, guesses add up on a meter, a line says "high enough"
B06_SecondChance       a score between two lines makes the phone more sensitive for a few seconds
B07_WhatIsntSent       a closed gate between phone and cloud; Google and Amazon say what stays on the phone
B08_WhenItGetsItWrong  a noise like "Hey Google" opens the gate by mistake; Siri learns its owner's voice
B09_FollowUp           the second question has no name in it and the device still answers

Simple drawn shapes only: no logos, app screenshots or look-alikes of real apps or ads. Company and product names are
plain text. No person icons. No figures on screen. The strip of sound in B04 slides past the listener and is never
erased. Scene length comes from actual_duration_s in beat_sheet.json. The go() times follow word timings measured from
each beat's narration (faster-whisper), and no animation runs across a beat's 50% or 85% frame.
"""
import json
from pathlib import Path

import numpy as np
from manim import *


HERE = Path(__file__).resolve().parent
DUR = {"B02": 16.73, "B04": 12.03, "B05": 11.61, "B06": 11.22, "B07": 19.9, "B08": 15.87, "B09": 8.58}
for _p in (HERE / "beat_sheet.json",):
    if _p.is_file():
        DUR = {b["beat_id"]: b["actual_duration_s"] for b in json.loads(_p.read_text())["beats"]}

# humanitarians palette: runtime/remotion/src/tokens/humanitarians.ts
CREAM = "#F3EBDD"
INK = "#2F2A26"
TEAL = "#1F4E5F"      # the kept, passing or correct thing
CRIMSON = "#E4572E"   # the one accent per beat: the thing being questioned or stopped
MUTED = "#5C5448"     # secondary text
PALE = "#9C927F"      # structure that is not text
PAPER = "#F3EBDD"     # card fill: same as the page, so cards read as outlines and keep the frame dark overall
BORDER = "#8A7F6B"    # outlines: light enough that Gate T does not read an enclosing outline as a text run

MIN_FS = 30           # smallest text allowed in a scene (at 8 units tall)


def T(text, size=40, color=INK, max_w=None, **kw):
    """Text that is never scaled: if it is too wide the font size itself is reduced, so the size a
    scene reports is the size on screen. A "\\n" gives centred lines."""
    ls = kw.pop("line_spacing", 1)
    if max_w is None:
        max_w = 12.0
    if "\n" in text:
        lines = [T(l, size, color, max_w, **kw) for l in text.split("\n")]
        return VGroup(*lines).arrange(DOWN, buff=.14 * ls * size / 40)
    m = Text(text, font="EB Garamond", font_size=size, color=color, **kw)
    while max_w and m.width > max_w and size > MIN_FS:
        size -= 2
        m = Text(text, font="EB Garamond", font_size=size, color=color, **kw)
    return m


def cross_mark(x, y, s=.4, color=CRIMSON, w=12):
    return VGroup(Line([x - s, y - s, 0], [x + s, y + s, 0], stroke_color=color, stroke_width=w),
                  Line([x - s, y + s, 0], [x + s, y - s, 0], stroke_color=color, stroke_width=w))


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
            start = self.now
            self.play(*anims, **({} if rt is None else {"run_time": rt}))
            for f in (.5, .85):
                if start < DUR[self.BEAT] * f + .04 and self.now > DUR[self.BEAT] * f - .04:
                    print(f"QC {self.BEAT}: animation {start:.2f}-{self.now:.2f}s crosses the {f:.0%} frame")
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


# ---- plain drawings ----------------------------------------------------------------------------
def box(w, h, x, y, color=BORDER, sw=7, r=.22, fill=PAPER, op=1):
    return RoundedRectangle(width=w, height=h, corner_radius=r, stroke_color=color, stroke_width=sw,
                            fill_color=fill, fill_opacity=op).move_to([x, y, 0])


def phone(x, y, w=2.5, h=4.6, color=BORDER):
    body = box(w, h, x, y, color=color, r=.35, sw=10)
    ear = Line([x - .35, y + h / 2 - .32, 0], [x + .35, y + h / 2 - .32, 0], stroke_color=color, stroke_width=9)
    return VGroup(body, ear)


def note_card(label, x, y, w=3.4, h=1.2, color=None, size=50, ink=INK):
    return VGroup(box(w, h, x, y, color=color or BORDER, sw=9), T(label, size, ink, max_w=w - .35).move_to([x, y, 0]))


def wave(x0, x1, y, amp=.4, cyc=3, color=TEAL, sw=9, phase=0.0):
    return ParametricFunction(lambda t: np.array([x0 + (x1 - x0) * t, y + amp * np.sin(2 * PI * cyc * t + phase), 0]),
                              t_range=[0, 1, .01], stroke_color=color, stroke_width=sw)


def jag(x0, x1, y, amp=.4, n=9, color=CRIMSON, sw=9):
    xs = np.linspace(x0, x1, n * 2 + 1)
    pts = [[x, y + (amp if i % 2 else -amp) * (1 if i % 4 < 2 else .55), 0] for i, x in enumerate(xs)]
    return VMobject(stroke_color=color, stroke_width=sw).set_points_as_corners(pts)


def mic(x, y, s=1.0, color=INK, sw=9):
    cap = RoundedRectangle(width=.7 * s, height=1.3 * s, corner_radius=.35 * s, stroke_color=color, stroke_width=sw,
                           fill_color=PAPER, fill_opacity=1).move_to([x, y + .55 * s, 0])
    cup = Arc(radius=.62 * s, start_angle=PI, angle=PI, stroke_color=color, stroke_width=sw).shift([x, y + .4 * s, 0])
    stem = Line([x, y - .22 * s, 0], [x, y - .62 * s, 0], stroke_color=color, stroke_width=sw)
    base = Line([x - .4 * s, y - .62 * s, 0], [x + .4 * s, y - .62 * s, 0], stroke_color=color, stroke_width=sw)
    return VGroup(cap, cup, stem, base)


def bubble(label, x, y, w, h, tail="L", color=BORDER, size=48, ink=INK):
    body = box(w, h, x, y, color=color, sw=8, r=.32)
    if tail == "L":
        pts = [[x - w / 2 + .02, y + .15, 0], [x - w / 2 - .42, y - .15, 0], [x - w / 2 + .02, y - .3, 0]]
        cover = Line([x - w / 2, y + .13, 0], [x - w / 2, y - .28, 0], stroke_color=PAPER, stroke_width=11)
    elif tail == "R":
        pts = [[x + w / 2 - .02, y + .15, 0], [x + w / 2 + .42, y - .15, 0], [x + w / 2 - .02, y - .3, 0]]
        cover = Line([x + w / 2, y + .13, 0], [x + w / 2, y - .28, 0], stroke_color=PAPER, stroke_width=11)
    else:  # "D": tail points down
        pts = [[x - .15, y - h / 2 + .02, 0], [x + .05, y - h / 2 - .42, 0], [x + .3, y - h / 2 + .02, 0]]
        cover = Line([x - .13, y - h / 2, 0], [x + .28, y - h / 2, 0], stroke_color=PAPER, stroke_width=11)
    tl = Polygon(*pts, stroke_color=color, stroke_width=8, fill_color=PAPER, fill_opacity=1)
    return VGroup(tl, body, cover, T(label, size, ink, max_w=w - .4).move_to([x, y, 0]))


def cloud(x, y, w=3.4, color=BORDER):
    """A plain cloud: three circles on a flat base, outlined by ray-marching from its centre."""
    k = w / 3.4
    cs = [(x - .95 * k, y - .12 * k, .7 * k), (x - .15 * k, y + .3 * k, .95 * k), (x + .9 * k, y - .08 * k, .75 * k)]
    yb = y - .82 * k
    c0 = (x - .05 * k, y - .1 * k)

    def inside(px, py):
        if any((px - a) ** 2 + (py - b) ** 2 <= r * r for a, b, r in cs):
            return True
        return abs(px - (x - .05 * k)) <= 1.25 * k and yb <= py <= y - .02 * k

    pts = []
    for th in np.linspace(0, 2 * PI, 361)[:-1]:
        dx, dy = np.cos(th), np.sin(th)
        s = 0.0
        while s < 3 * k and inside(c0[0] + dx * (s + .01 * k), c0[1] + dy * (s + .01 * k)):
            s += .01 * k
        pts.append([c0[0] + dx * s, max(yb, c0[1] + dy * s), 0])
    pts.append(pts[0])
    return VMobject(stroke_color=color, stroke_width=9, fill_color=PAPER, fill_opacity=1).set_points_as_corners(pts)


def meter(x, y, w=1.3, h=5.0, color=BORDER):
    return box(w, h, x, y, color=color, sw=9, r=.2)


def level(x, y, p, w=1.3, h=5.0, color=TEAL):
    hh = max(.04, (h - .24) * p)
    return Rectangle(width=w - .24, height=hh, stroke_width=0, fill_color=color, fill_opacity=1).move_to(
        [x, y - h / 2 + .12 + hh / 2, 0])


def gate_arm(px, py, h=3.0, color=CRIMSON, open_=False):
    if open_:
        return Line([px, py, 0], [px + h, py, 0], stroke_color=color, stroke_width=16)
    return Line([px, py, 0], [px, py + h, 0], stroke_color=color, stroke_width=16)


def gate_post(px, py):
    return Circle(radius=.2, stroke_color=INK, stroke_width=8, fill_color=PAPER, fill_opacity=1).move_to([px, py, 0])


def voice_stamp(x, y, w=2.0, h=1.3, color=TEAL, cyc=2.5, amp=.3):
    return VGroup(box(w, h, x, y, color=color, sw=8, r=.25),
                  wave(x - w / 2 + .25, x + w / 2 - .25, y, amp, cyc, color, 8))


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        me = T("my experience", 44, MUTED).move_to([-4.55, -3.05, 0])
        ph = phone(-5.15, -.2, w=2.4, h=4.4)
        wv = wave(-3.5, .2, -1.55, .38, 3, TEAL)
        self.go(.1, FadeIn(ph), FadeIn(me), Create(wv), rt=.6)
        # .98: a trip   1.46: something I want to buy
        b1 = bubble("a trip", -1.6, 1.55, 3.0, 1.2)
        b2 = bubble("something to buy", -1.4, .1, 4.1, 1.2)
        self.go(.9, FadeIn(b1, shift=RIGHT * .2), rt=.4)
        self.go(1.45, FadeIn(b2, shift=RIGHT * .2), rt=.45)
        # 4.72: my feed   5.88: ads everywhere
        panel = box(4.7, 5.0, 3.85, .55, sw=9, r=.3)
        plabel = T("my feed", 50, INK).move_to([3.85, 2.45, 0])
        self.go(4.3, FadeIn(panel), FadeIn(plabel), rt=.45)
        cards = []
        for y in (1.55, .35, -.85):
            cards.append(VGroup(box(3.7, 1.0, 3.85, y, sw=7),
                                T("ad", 46, MUTED).move_to([2.45, y, 0]),
                                Line([3.2, y, 0], [5.3, y, 0], stroke_color=PALE, stroke_width=14)))
        self.sched(5.75, [(0, FadeIn(cards[0])), (.35, FadeIn(cards[1])), (.7, FadeIn(cards[2]))])
        # 7.72: and I wonder: is my phone listening to me?
        q = T("is my phone listening?", 58, CRIMSON, max_w=6.6).move_to([-2.0, 3.0, 0])
        self.go(7.7, FadeIn(q, shift=UP * .1), rt=.5)
        # 10.36: this video won't explain every ad
        stamp = note_card("not every ad", 3.85, -2.75, w=4.7, h=1.0, size=52)
        feed = VGroup(panel, plabel, *cards)
        self.go(10.2, FadeOut(q), rt=.3)
        self.go(10.5, feed.animate.set_opacity(.45), FadeIn(stamp, shift=UP * .1), rt=.5)
        # 13.14: but it does explain what my phone's voice assistant is really doing
        m = mic(-5.15, -.9, 1.25)
        self.go(13.0, FadeOut(b1), FadeOut(b2), FadeOut(wv), FadeOut(feed), FadeOut(stamp), FadeIn(m), rt=.6)
        lab = T("what the voice assistant does", 60, TEAL, max_w=8.6).move_to([1.5, -.1, 0])
        self.go(13.8, FadeIn(lab, shift=LEFT * .1), rt=.35)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_TinyListener(Scene):
    def construct(self):
        ph = phone(0, -.2, w=3.6, h=5.6)
        listener = box(2.8, 1.1, 0, 1.35, sw=7)
        rest = VGroup(box(2.8, 2.2, 0, -1.2, sw=7), T("rest of\nSiri", 44, INK).move_to([0, -1.2, 0])).set_opacity(.45)
        pill = RoundedRectangle(width=1.3, height=.7, corner_radius=.35, stroke_color=BORDER, stroke_width=8,
                                fill_color=PAPER, fill_opacity=1).move_to([5.5, 2.65, 0])
        knob = Circle(radius=.25, stroke_width=0, fill_color=PALE, fill_opacity=1).move_to([5.2, 2.65, 0]).set_z_index(5)
        self.go(.1, FadeIn(ph), FadeIn(listener), FadeIn(rest), FadeIn(pill), FadeIn(knob), rt=.3)
        # .2: when you turn on Hey Siri
        pill_on = RoundedRectangle(width=1.3, height=.7, corner_radius=.35, stroke_color=TEAL, stroke_width=8,
                                   fill_color=TEAL, fill_opacity=1).move_to([5.5, 2.65, 0])
        self.go(.45, FadeIn(pill_on), knob.animate.move_to([5.8, 2.65, 0]).set_color(CREAM), rt=.2)
        hs = T("Hey Siri", 50, INK).move_to([3.7, 2.65, 0])
        self.go(.75, FadeIn(hs), rt=.3)
        # 1.96: a very small speech recognizer
        tl = T("tiny listener", 40, TEAL, max_w=2.5).move_to([0, 1.35, 0])
        listener_t = box(2.8, 1.1, 0, 1.35, color=TEAL, sw=9)
        self.go(2.0, FadeIn(listener_t), FadeIn(tl), rt=.5)
        # 3.76: runs all the time -> a strip of sound slides in and is never erased
        strip = VGroup(box(2.8, 1.0, -4.8, 1.35, sw=7, op=0), wave(-5.8, -3.8, 1.35, .28, 2.5, TEAL, 7))
        self.go(3.8, FadeIn(strip), rt=.3)
        self.go(4.1, strip.animate.shift(RIGHT * 1.3), rt=1.65)
        # 5.62: listens for just those two words
        two = T("just those\ntwo words", 46, INK).move_to([4.6, -.45, 0])
        self.go(6.1, FadeIn(two), strip.animate.shift(RIGHT * 7.4), rt=1.9)
        # 8.26: when it hears them
        b = bubble("Hey Siri", -4.5, 1.35, 2.7, 1.1, tail="R")
        self.go(8.1, FadeIn(b, shift=RIGHT * .2), rt=.4)
        lit = VGroup(box(2.8, 1.1, 0, 1.35, color=TEAL, sw=9, fill=TEAL, op=.18), tl.copy())
        self.go(8.6, FadeIn(lit), rt=.3)
        # 9.22: the rest of Siri wakes up
        rest_on = VGroup(box(2.8, 2.2, 0, -1.2, color=TEAL, sw=9, fill=TEAL, op=.12),
                         T("rest of\nSiri", 44, INK).move_to([0, -1.2, 0]))
        self.go(9.2, FadeIn(rest_on), rt=.5)
        # 10.56: and listens to your request
        rq = bubble("your request", -4.3, -1.2, 3.2, 1.1, tail="R", size=44)
        self.go(10.4, FadeIn(rq, shift=RIGHT * .2), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_ConfidenceScore(Scene):
    def construct(self):
        w1 = wave(-6.0, -3.5, -.2, .5, 3, TEAL)
        hey = T("Hey Siri", 50, INK).move_to([-4.75, .95, 0])
        det = box(3.1, 3.6, -1.4, -.1, sw=8)
        dlab = T("detector", 50, INK).move_to([-1.4, 2.2, 0])
        mt = meter(3.1, 0, 1.3, 5.0)
        lv = level(3.1, 0, .04, 1.3, 5.0)
        self.go(.1, Create(w1), FadeIn(hey), FadeIn(det), FadeIn(dlab), FadeIn(mt), FadeIn(lv), rt=.6)
        # 2.5: it turns the sound of your voice into guesses
        a1 = Arrow([-3.4, -.2, 0], [-3.0, -.2, 0], buff=0, stroke_width=9, color=INK, max_tip_length_to_length_ratio=.9)
        self.go(2.5, Create(a1), rt=.3)
        heights = [.9, 1.8, 1.2, 2.3, .7, 1.5, 1.0]
        bars = [Rectangle(width=.24, height=h, stroke_width=0, fill_color=TEAL, fill_opacity=1)
                .move_to([-2.45 + i * .4, -1.7 + h / 2, 0]) for i, h in enumerate(heights)]
        self.sched(4.0, [(i * .12, FadeIn(b, shift=UP * .1, run_time=.4)) for i, b in enumerate(bars)])
        gl = T("guesses about\nspeech sounds", 42, MUTED, max_w=3.4).move_to([-1.4, -2.6, 0])
        self.go(5.15, FadeIn(gl), rt=.4)
        # 6.38: adds them up into a confidence score
        a2 = Arrow([.25, -.1, 0], [2.3, -.1, 0], buff=0, stroke_width=9, color=INK, max_tip_length_to_length_ratio=.4)
        self.go(6.3, Create(a2), rt=.4)
        self.go(6.8, Transform(lv, level(3.1, 0, .55, 1.3, 5.0)), rt=1.0)
        cs = T("confidence score", 44, INK, max_w=3.6).move_to([3.1, 3.0, 0])
        self.go(7.85, FadeIn(cs), rt=.4)
        # 8.96: if the score is high enough
        ln = Line([2.25, 1.25, 0], [3.95, 1.25, 0], stroke_color=CRIMSON, stroke_width=11)
        hl = T("high enough", 40, CRIMSON, max_w=2.3).move_to([5.15, 1.25, 0])
        self.go(8.9, Create(ln), FadeIn(hl), rt=.45)
        self.go(9.95, Transform(lv, level(3.1, 0, .92, 1.3, 5.0)), rt=.65)
        # 10.64: Siri wakes up
        ph = phone(5.4, -.6, w=1.6, h=3.0, color=TEAL)
        a3 = Arrow([3.85, -.6, 0], [4.45, -.6, 0], buff=0, stroke_width=9, color=TEAL, max_tip_length_to_length_ratio=.4)
        wu = T("wakes up", 46, TEAL).move_to([5.05, -2.75, 0])
        self.go(10.65, FadeIn(ph), Create(a3), FadeIn(wu), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_SecondChance(Scene):
    def construct(self):
        mt = meter(-5.0, 0, 1.4, 5.2)
        lv = level(-5.0, 0, .04, 1.4, 5.2)
        yh, yl = -2.6 + 5.2 * .8, -2.6 + 5.2 * .55
        lh = Line([-5.7, yh, 0], [-3.2, yh, 0], stroke_color=INK, stroke_width=10)
        ll = Line([-5.7, yl, 0], [-3.2, yl, 0], stroke_color=INK, stroke_width=10)
        th = T("wakes up", 46, INK).move_to([-1.95, yh, 0])
        tc = T("close", 46, CRIMSON).move_to([-2.2, yl, 0])
        ph = phone(4.2, -.3, w=2.4, h=4.0)
        self.go(.1, FadeIn(mt), FadeIn(lv), FadeIn(lh), FadeIn(ll), FadeIn(th), FadeIn(tc), FadeIn(ph), rt=.5)
        # .88: close, but not quite there
        self.go(.9, Transform(lv, level(-5.0, 0, .68, 1.4, 5.2)), rt=1.0)
        # 2.88: the phone becomes a little more sensitive
        ring = VGroup(*[DashedVMobject(box(3.4, 4.9, 4.2, -.3, color=TEAL, sw=9, r=.45, op=0), num_dashes=40)])
        sens = T("a little more sensitive", 44, TEAL, max_w=5.6).move_to([3.5, 2.85, 0])
        self.go(3.0, FadeIn(ring), FadeIn(sens), rt=.5)
        # 4.54: for a few seconds
        few = T("a few seconds", 46, INK).move_to([.2, -.3, 0])
        self.go(4.6, FadeIn(few, shift=UP * .1), rt=.4)
        # 6.4: so if you say Hey Siri again
        self.go(6.3, Transform(lv, level(-5.0, 0, .08, 1.4, 5.2)), rt=.4)
        hb = bubble("Hey Siri", -.6, -1.7, 2.8, 1.1, tail="R")
        self.go(7.3, FadeIn(hb, shift=RIGHT * .2), rt=.4)
        self.go(7.9, Transform(lv, level(-5.0, 0, .93, 1.4, 5.2)), rt=.8)
        # 8.76: it wakes up
        ph_on = phone(4.2, -.3, w=2.4, h=4.0, color=TEAL)
        self.go(8.8, FadeIn(ph_on), rt=.5)
        # 9.66: even without trying harder
        nh = T("without trying harder", 46, TEAL, max_w=5.0).move_to([-.4, -3.0, 0])
        self.go(9.7, FadeIn(nh, shift=UP * .1), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B07")
class B07_WhatIsntSent(Scene):
    def construct(self):
        ph = phone(-3.9, -.1, w=2.2, h=3.8)
        cl = cloud(3.9, .1, 3.4)
        post = gate_post(-.3, -1.6)
        arm = gate_arm(-.3, -1.6, 3.0, CRIMSON)
        self.go(.1, FadeIn(ph), FadeIn(cl), FadeIn(post), FadeIn(arm), rt=.5)
        # .74: Google and Amazon describe something similar
        sim = T("something similar", 58, INK).move_to([.5, 2.8, 0])
        self.go(.8, FadeIn(sim), rt=.4)
        # 3.24: Google Assistant waits in standby mode
        gcard = note_card("Google says", -3.3, -3.0, w=3.7, h=.95, size=48)
        self.go(3.1, FadeOut(sim), FadeIn(gcard), rt=.4)
        sb = T("standby", 50, INK).move_to([-.3, 2.1, 0])
        self.go(4.4, FadeIn(sb), rt=.4)
        # 5.36: until it hears Hey Google
        hg = bubble("Hey Google", -3.9, 2.75, 3.0, 1.0, tail="D", size=44)
        self.go(6.5, FadeIn(hg, shift=DOWN * .15), rt=.4)
        self.go(7.9, FadeOut(hg), rt=.3)
        # 8.9: in standby it doesn't send what you're saying
        d = Dot([-2.6, .4, 0], radius=.27, color=TEAL)
        self.go(8.4, FadeIn(d), rt=.15)
        self.go(8.6, d.animate.move_to([-.75, .4, 0]), rt=.6)
        x = cross_mark(-.3, .4, .42, CRIMSON, 12)
        self.go(9.15, Create(x), rt=.3)
        self.go(9.5, FadeOut(d), FadeOut(x), rt=.3)
        # 11.88: Amazon says ... no audio is stored or sent to the cloud
        acard = note_card("Amazon says", 3.3, -3.0, w=3.7, h=.95, size=48)
        self.go(11.9, FadeIn(acard), rt=.4)
        d2 = Dot([-2.6, .4, 0], radius=.27, color=TEAL)
        self.go(12.7, FadeIn(d2), rt=.15)
        self.go(12.85, d2.animate.move_to([-.75, .4, 0]), rt=.6)
        x2 = cross_mark(-.3, .4, .42, CRIMSON, 12)
        self.go(13.5, Create(x2), rt=.3)
        self.go(14.0, FadeOut(d2), FadeOut(x2), rt=.3)
        # 15.67: unless an Echo device detects its wake word
        ww = bubble("wake word", -3.9, 2.75, 3.0, 1.0, tail="D", size=44)
        self.go(16.0, FadeIn(ww, shift=DOWN * .15), rt=.4)
        arm_open = gate_arm(-.3, -1.6, 3.0, TEAL, open_=True)
        self.go(17.1, FadeOut(arm), FadeIn(arm_open), FadeOut(sb), rt=.5)
        d3 = Dot([-2.6, .4, 0], radius=.27, color=TEAL)
        self.go(17.65, FadeIn(d3), rt=.15)
        self.go(17.8, d3.animate.move_to([2.8, .4, 0]), rt=.8)
        # 18.55: or you press a button
        btn = Circle(radius=.36, stroke_color=TEAL, stroke_width=10, fill_color=PAPER, fill_opacity=1).move_to([-.9, 2.75, 0])
        bl = T("button", 46, INK).move_to([.75, 2.75, 0])
        self.go(18.6, FadeIn(btn), FadeIn(bl), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_WhenItGetsItWrong(Scene):
    def construct(self):
        ph = phone(-3.9, -.3, w=2.2, h=4.2)
        cl = cloud(3.9, .1, 3.4)
        post = gate_post(-.3, -1.6)
        arm = gate_arm(-.3, -1.6, 3.0, INK)
        self.go(.1, FadeIn(ph), FadeIn(cl), FadeIn(post), FadeIn(arm), rt=.5)
        # 1.46: a noise that sounds like Hey Google
        nz = jag(-5.6, -2.4, 2.95, .3, 8, CRIMSON, 9)
        self.go(1.5, Create(nz), rt=.6)
        sl = T("sounds like Hey Google", 46, INK, max_w=5.4).move_to([1.5, 2.95, 0])
        self.go(2.3, FadeIn(sl), rt=.4)
        # 3.3: can wake it up by mistake
        arm_open = gate_arm(-.3, -1.6, 3.0, CRIMSON, open_=True)
        mist = T("by mistake", 54, CRIMSON).move_to([-.3, -2.5, 0])
        self.go(3.4, FadeOut(arm), FadeIn(arm_open), rt=.5)
        self.go(4.1, FadeIn(mist, shift=UP * .1), rt=.4)
        # 5.24: and then your request is sent
        d = Dot([-2.6, .4, 0], radius=.27, color=TEAL)
        self.go(5.3, FadeIn(d), rt=.15)
        self.go(5.45, d.animate.move_to([2.8, .4, 0]), rt=.8)
        rs = T("request sent", 46, INK).move_to([3.9, 1.95, 0])
        self.go(6.3, FadeIn(rs), rt=.4)
        # 7.64: Apple lists phrases like are you serious
        self.go(6.85, FadeOut(nz), FadeOut(sl), FadeOut(arm_open), FadeOut(post), FadeOut(cl), FadeOut(mist),
                FadeOut(rs), FadeOut(d), rt=.5)
        card = note_card("are you serious", 1.8, .5, w=7.0, h=2.0, size=70)
        al = T("Apple lists", 58, INK).move_to([1.8, 2.75, 0])
        self.go(7.5, FadeIn(card, shift=LEFT * .2), FadeIn(al), rt=.25)
        # 10.1: could wake Siri by mistake
        tag = T("wakes Siri", 56, CRIMSON).move_to([1.8, -1.45, 0])
        self.go(10.0, FadeIn(tag, shift=UP * .1), rt=.45)
        # 12.32: so Siri learns its owner's voice
        self.go(12.0, FadeOut(card), FadeOut(tag), FadeOut(al), rt=.3)
        mine = voice_stamp(-3.9, -.3, 1.7, 1.2, TEAL)
        other = VGroup(voice_stamp(4.2, .3, 2.8, 1.5, CRIMSON, cyc=5, amp=.26), cross_mark(4.2, .3, .5, CRIMSON, 12))
        self.go(12.4, FadeIn(mine), rt=.4)
        ov = T("its owner's voice", 52, TEAL).move_to([-3.9, -3.05, 0])
        self.go(12.85, FadeIn(ov), FadeIn(other), rt=.4)
        # 14.1: to wake up mostly for you
        mf = T("mostly for you", 60, TEAL).move_to([1.5, 2.6, 0])
        self.go(14.1, FadeIn(mf, shift=DOWN * .1), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_FollowUp(Scene):
    def construct(self):
        dev = VGroup(box(2.0, 3.4, 4.6, -.4, sw=10, r=.5), Ellipse(width=1.5, height=.4, stroke_color=BORDER,
                                                                    stroke_width=8).move_to([4.6, .95, 0]),
                     Circle(radius=.28, stroke_color=BORDER, stroke_width=8).move_to([4.6, -1.0, 0]))
        # .08: some features skip the wake word, on purpose
        ww = bubble("wake word", -3.0, .5, 3.6, 1.2, tail="R", size=52)
        aw = Arrow([-.7, .5, 0], [3.3, .5, 0], buff=0, stroke_width=9, color=BORDER, max_tip_length_to_length_ratio=.15)
        self.go(.1, FadeIn(dev), FadeIn(ww), FadeIn(aw), rt=.4)
        sk = cross_mark(1.3, .5, .5, CRIMSON, 13)
        self.go(.8, Create(sk), rt=.4)
        pur = note_card("on purpose", 0.4, -2.3, w=4.2, h=1.1, size=56, color=TEAL, ink=TEAL)
        self.go(1.95, FadeIn(pur, shift=UP * .1), rt=.4)
        # 3.56: Alexa's Follow Up Mode
        self.go(3.1, FadeOut(ww), FadeOut(aw), FadeOut(sk), FadeOut(pur), rt=.3)
        fm = T("Follow Up Mode", 66, TEAL).move_to([-.4, 2.8, 0])
        r1 = bubble("Alexa?", -3.4, 1.3, 3.8, 1.2, tail="R", size=56)
        self.go(3.5, FadeIn(fm), FadeIn(r1, shift=RIGHT * .2), rt=.3)
        a1 = Arrow([-1.0, 1.3, 0], [3.3, 1.3, 0], buff=0, stroke_width=9, color=TEAL, max_tip_length_to_length_ratio=.15)
        self.go(3.85, Create(a1), rt=.3)
        # 4.68: ask another question
        r2 = bubble("?", -3.4, -1.0, 1.8, 1.2, tail="R", size=64)
        self.go(4.7, FadeIn(r2, shift=RIGHT * .2), rt=.4)
        a2 = Arrow([-1.9, -1.0, 0], [3.3, -1.0, 0], buff=0, stroke_width=9, color=TEAL, max_tip_length_to_length_ratio=.13)
        self.go(5.3, Create(a2), rt=.45)
        # 6.24: without saying Alexa again
        wo = T("without Alexa", 56, CRIMSON).move_to([-2.9, -2.6, 0])
        self.go(6.3, FadeIn(wo, shift=UP * .1), rt=.45)
        self.finish()
