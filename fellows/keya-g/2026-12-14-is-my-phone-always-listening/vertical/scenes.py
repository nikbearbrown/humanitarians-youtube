"""Manim scenes for "Is My Phone Always Listening?" (Keya G.), 9:16 portrait (native stacked layouts, not a crop).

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

# Portrait sync: Manim CE takes pixel dims from -r W,H but leaves frame_width at the 16:9 default.
try:
    _pw, _ph = config.pixel_width, config.pixel_height
    if _pw and _ph and abs(config.frame_width - config.frame_height * _pw / _ph) > 0.01:
        config.frame_width = config.frame_height * (_pw / _ph)
except Exception:
    pass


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

# Portrait safe band: nothing sits below FLOOR (the bottom 14 percent of the frame stays empty).
SAFE_X = 1.95
FLOOR = -2.85
MIN_FS = 40           # portrait text floor: font sizes are set directly and never scaled


def T(text, size=40, color=INK, max_w=None, **kw):
    """Text that is never scaled: if it is too wide the font size itself is reduced, so the size a
    scene reports is the size on screen. A "\\n" gives centred lines."""
    ls = kw.pop("line_spacing", 1)
    if max_w is None:
        max_w = 3.7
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
                        if float(s.font_size) < MIN_FS - .5:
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


def bubble(label, x, y, w, h, tail="L", color=BORDER, size=48, ink=INK, dn=.42):
    body = box(w, h, x, y, color=color, sw=8, r=.32)
    if tail == "L":
        pts = [[x - w / 2 + .02, y + .15, 0], [x - w / 2 - .42, y - .15, 0], [x - w / 2 + .02, y - .3, 0]]
        cover = Line([x - w / 2, y + .13, 0], [x - w / 2, y - .28, 0], stroke_color=PAPER, stroke_width=11)
    elif tail == "R":
        pts = [[x + w / 2 - .02, y + .15, 0], [x + w / 2 + .42, y - .15, 0], [x + w / 2 - .02, y - .3, 0]]
        cover = Line([x + w / 2, y + .13, 0], [x + w / 2, y - .28, 0], stroke_color=PAPER, stroke_width=11)
    elif tail == "U":
        pts = [[x - .15, y + h / 2 - .02, 0], [x + .05, y + h / 2 + .42, 0], [x + .3, y + h / 2 - .02, 0]]
        cover = Line([x - .13, y + h / 2, 0], [x + .28, y + h / 2, 0], stroke_color=PAPER, stroke_width=11)
    else:  # "D": tail points down
        pts = [[x - .15, y - h / 2 + .02, 0], [x + .05, y - h / 2 - dn, 0], [x + .3, y - h / 2 + .02, 0]]
        cover = Line([x - .13, y - h / 2, 0], [x + .28, y - h / 2, 0], stroke_color=PAPER, stroke_width=11)
    tl = Polygon(*pts, stroke_color=color, stroke_width=8, fill_color=PAPER, fill_opacity=1)
    return VGroup(tl, body, cover, T(label, size, ink, max_w=w - .2).move_to([x, y, 0]))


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


def hlevel(x0, y, p, w=3.8, h=.7, color=TEAL):
    ww = max(.04, (w - .24) * p)
    return Rectangle(width=ww, height=h - .24, stroke_width=0, fill_color=color, fill_opacity=1).move_to(
        [x0 - w / 2 + .12 + ww / 2, y, 0])


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        me = T("my experience", 40, MUTED).move_to([0, -2.75, 0])
        ph = phone(-1.4, 1.3, w=1.0, h=1.4)
        wv = wave(-1.85, -1.05, .25, .1, 1.5, TEAL, 8)
        self.go(.1, FadeIn(ph), FadeIn(me), Create(wv), rt=.6)
        # .98: a trip   1.46: something I want to buy
        b1 = bubble("a trip", .85, 1.4, 1.8, .7, size=40)
        b2 = bubble("something\nto buy", .625, .175, 2.65, 1.35, tail="D", dn=.25, size=40)
        self.go(.9, FadeIn(b1, shift=RIGHT * .2), rt=.4)
        self.go(1.45, FadeIn(b2, shift=RIGHT * .2), rt=.45)
        # 4.72: my feed   5.88: ads everywhere
        panel = box(3.8, 1.45, 0, -1.675, sw=8, r=.25)
        plabel = T("my feed", 40, INK).move_to([0, -1.31, 0])
        self.go(4.3, FadeIn(panel), FadeIn(plabel), rt=.45)
        cards = [VGroup(box(1.05, .55, x, -1.93, sw=7), T("ad", 40, MUTED).move_to([x, -1.93, 0])) for x in (-1.2, 0, 1.2)]
        self.sched(5.75, [(0, FadeIn(cards[0])), (.35, FadeIn(cards[1])), (.7, FadeIn(cards[2]))])
        # 7.72: and I wonder: is my phone listening to me?
        q = T("is my phone\nlistening?", 40, CRIMSON, max_w=3.7).move_to([0, 2.75, 0])
        self.go(7.7, FadeIn(q, shift=UP * .1), rt=.5)
        # 10.36: this video won't explain every ad
        stamp = note_card("not every ad", 0, 2.8, w=3.0, h=.85, size=40)
        feed = VGroup(panel, plabel, *cards)
        self.go(10.2, FadeOut(q), rt=.3)
        self.go(10.5, feed.animate.set_opacity(.45), FadeIn(stamp, shift=UP * .1), rt=.5)
        # 13.14: but it does explain what my phone's voice assistant is really doing
        m = mic(0, -.1, 1.5)
        self.go(13.0, FadeOut(b1), FadeOut(b2), FadeOut(me), FadeOut(wv), FadeOut(feed), FadeOut(stamp), FadeIn(m),
                ph.animate.scale(3.3).move_to([0, .75, 0]), rt=.6)
        lab = T("what the voice\nassistant does", 40, TEAL, max_w=3.2).move_to([0, -2.1, 0])
        self.go(13.8, FadeIn(lab, shift=UP * .1), rt=.35)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_TinyListener(Scene):
    def construct(self):
        ph = phone(0, .9, w=2.1, h=3.2)
        listener = box(1.75, 1.4, 0, 1.65, sw=7)
        rest = VGroup(box(1.75, 1.15, 0, .12, sw=7), T("rest of\nSiri", 40, INK).move_to([0, .12, 0])).set_opacity(.45)
        pill = RoundedRectangle(width=1.1, height=.6, corner_radius=.3, stroke_color=BORDER, stroke_width=8,
                                fill_color=PAPER, fill_opacity=1).move_to([1.15, 3.0, 0])
        knob = Circle(radius=.2, stroke_width=0, fill_color=PALE, fill_opacity=1).move_to([.92, 3.0, 0]).set_z_index(5)
        self.go(.1, FadeIn(ph), FadeIn(listener), FadeIn(rest), FadeIn(pill), FadeIn(knob), rt=.3)
        # .2: when you turn on Hey Siri
        pill_on = RoundedRectangle(width=1.1, height=.6, corner_radius=.3, stroke_color=TEAL, stroke_width=8,
                                   fill_color=TEAL, fill_opacity=1).move_to([1.15, 3.0, 0])
        self.go(.45, FadeIn(pill_on), knob.animate.move_to([1.38, 3.0, 0]).set_color(CREAM), rt=.2)
        hs = T("Hey Siri", 40, INK).move_to([-.65, 3.0, 0])
        self.go(.75, FadeIn(hs), rt=.3)
        # 1.96: a very small speech recognizer
        tl = T("tiny\nlistener", 40, TEAL, max_w=1.6).move_to([0, 1.65, 0])
        listener_t = box(1.75, 1.4, 0, 1.65, color=TEAL, sw=9)
        self.go(2.0, FadeIn(listener_t), FadeIn(tl), rt=.5)
        # 3.76: runs all the time -> a strip of sound slides in and is never erased
        strip = VGroup(box(.7, .8, -1.55, 1.65, sw=6, op=0), wave(-1.85, -1.25, 1.65, .2, 1.5, TEAL, 6))
        self.go(3.8, FadeIn(strip), rt=.3)
        self.go(4.1, strip.animate.shift(RIGHT * .1), rt=1.4)
        # 5.62: listens for just those two words
        two = T("just those\ntwo words", 40, INK).move_to([0, -1.7, 0])
        self.go(5.55, FadeIn(two), rt=.3)
        self.go(6.1, strip.animate.shift(RIGHT * 3.0), rt=1.9)
        # 8.26: when it hears them
        self.go(8.05, FadeOut(two), rt=.2)
        b = bubble("Hey Siri", 0, -1.7, 2.4, .8, tail="U", size=40)
        self.go(8.3, FadeIn(b, shift=UP * .1), rt=.3)
        lit = VGroup(box(1.75, 1.4, 0, 1.65, color=TEAL, sw=9, fill=TEAL, op=.18), tl.copy())
        self.go(8.7, FadeIn(lit), rt=.3)
        # 9.22: the rest of Siri wakes up
        rest_on = VGroup(box(1.75, 1.15, 0, .12, color=TEAL, sw=9, fill=TEAL, op=.12),
                         T("rest of\nSiri", 40, INK).move_to([0, .12, 0]))
        self.go(9.2, FadeIn(rest_on), rt=.5)
        # 10.56: and listens to your request
        rq = note_card("your request", 0, -2.52, w=3.1, h=.65, size=40)
        self.go(10.4, FadeIn(rq, shift=UP * .1), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_ConfidenceScore(Scene):
    def construct(self):
        w1 = wave(-1.9, -.5, 3.05, .26, 1.5, TEAL)
        hey = T("Hey Siri", 40, INK).move_to([1.05, 3.05, 0])
        det = box(3.4, 1.4, 0, 1.55, sw=8)
        dlab = T("detector", 40, INK).move_to([0, 2.0, 0])
        mt = box(2.4, .6, -.75, -1.6, sw=9, r=.2)
        lv = hlevel(-.75, -1.6, .04, 2.4, .6)
        self.go(.1, Create(w1), FadeIn(hey), FadeIn(det), FadeIn(dlab), FadeIn(mt), FadeIn(lv), rt=.6)
        # 2.5: it turns the sound of your voice into guesses
        a1 = Arrow([-1.2, 2.7, 0], [-1.2, 2.3, 0], buff=0, stroke_width=9, color=INK, max_tip_length_to_length_ratio=.9)
        self.go(2.5, Create(a1), rt=.3)
        heights = [.35, .6, .42, .72, .28, .55, .4]
        bars = [Rectangle(width=.2, height=h, stroke_width=0, fill_color=TEAL, fill_opacity=1)
                .move_to([-1.08 + i * .36, .95 + h / 2, 0]) for i, h in enumerate(heights)]
        self.sched(4.0, [(i * .12, FadeIn(b, shift=UP * .1, run_time=.4)) for i, b in enumerate(bars)])
        gl = T("guesses about\nspeech sounds", 40, MUTED, max_w=3.3).move_to([0, .2, 0])
        self.go(5.15, FadeIn(gl), rt=.4)
        # 6.38: adds them up into a confidence score
        self.go(6.8, Transform(lv, hlevel(-.75, -1.6, .55, 2.4, .6)), rt=1.0)
        cs = T("confidence score", 40, INK, max_w=3.5).move_to([.1, -.8, 0])
        self.go(7.85, FadeIn(cs), rt=.4)
        # 8.96: if the score is high enough
        lx = -.75 - 1.2 + .12 + (2.4 - .24) * .8
        ln = Line([lx, -2.0, 0], [lx, -1.2, 0], stroke_color=CRIMSON, stroke_width=11)
        hl = T("high enough", 40, CRIMSON, max_w=2.8).move_to([-.3, -2.25, 0])
        self.go(8.9, Create(ln), FadeIn(hl), rt=.45)
        self.go(9.95, Transform(lv, hlevel(-.75, -1.6, .92, 2.4, .6)), rt=.65)
        # 10.64: Siri wakes up
        ph = phone(1.5, -1.6, w=.8, h=1.1, color=TEAL)
        a3 = Arrow([.55, -1.6, 0], [1.0, -1.6, 0], buff=0, stroke_width=9, color=TEAL, max_tip_length_to_length_ratio=.9)
        wu = T("wakes up", 40, TEAL).move_to([1.0, -2.7, 0])
        self.go(10.65, FadeIn(ph), Create(a3), FadeIn(wu), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_SecondChance(Scene):
    def construct(self):
        mt = box(3.8, .6, 0, 3.0, sw=8, r=.2)
        lv = hlevel(0, 3.0, .04, 3.8, .6)
        xh = -1.9 + .12 + 3.56 * .8
        xl = -1.9 + .12 + 3.56 * .55
        lh = Line([xh, 2.6, 0], [xh, 3.4, 0], stroke_color=INK, stroke_width=10)
        ll = Line([xl, 2.6, 0], [xl, 3.4, 0], stroke_color=INK, stroke_width=10)
        th = T("wakes up", 40, INK).move_to([1.0, 2.25, 0])
        tc = T("close", 40, CRIMSON).move_to([xl - .8, 2.25, 0])
        ph = phone(0, -.45, w=1.3, h=1.5)
        self.go(.1, FadeIn(mt), FadeIn(lv), FadeIn(lh), FadeIn(ll), FadeIn(th), FadeIn(tc), FadeIn(ph), rt=.5)
        # .88: close, but not quite there
        self.go(.9, Transform(lv, hlevel(0, 3.0, .68, 3.8, .6)), rt=1.0)
        # 2.88: the phone becomes a little more sensitive
        ring = VGroup(*[DashedVMobject(box(1.9, 2.0, 0, -.45, color=TEAL, sw=9, r=.4, op=0), num_dashes=40)])
        sens = T("a little more\nsensitive", 40, TEAL, max_w=3.3).move_to([0, 1.3, 0])
        self.go(3.0, FadeIn(ring), FadeIn(sens), rt=.5)
        # 4.54: for a few seconds
        few = T("a few seconds", 40, INK).move_to([0, -2.55, 0])
        self.go(4.6, FadeIn(few, shift=UP * .1), rt=.4)
        # 6.4: so if you say Hey Siri again
        self.go(6.3, Transform(lv, hlevel(0, 3.0, .08, 3.8, .6)), FadeOut(few), rt=.4)
        hb = note_card("Hey Siri", 0, -2.55, w=2.2, h=.7, size=40)
        self.go(7.3, FadeIn(hb, shift=UP * .1), rt=.4)
        self.go(7.9, Transform(lv, hlevel(0, 3.0, .93, 3.8, .6)), rt=.8)
        # 8.76: it wakes up
        ph_on = phone(0, -.45, w=1.3, h=1.5, color=TEAL)
        self.go(8.8, FadeIn(ph_on), rt=.5)
        # 9.66: even without trying harder
        nh = T("without trying\nharder", 40, TEAL, max_w=3.5).move_to([0, -2.2, 0])
        self.go(9.7, FadeOut(hb), FadeIn(nh, shift=UP * .1), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B07")
class B07_WhatIsntSent(Scene):
    def construct(self):
        ph = phone(0, 1.15, w=1.2, h=1.8)
        cl = cloud(0, -1.65, 2.0)
        post = gate_post(-1.2, -.5)
        arm = Line([-1.2, -.5, 0], [1.2, -.5, 0], stroke_color=CRIMSON, stroke_width=16)
        self.go(.1, FadeIn(ph), FadeIn(cl), FadeIn(post), FadeIn(arm), rt=.5)
        # .74: Google and Amazon describe something similar
        sim = T("something\nsimilar", 44, INK, max_w=3.7).move_to([0, 2.75, 0])
        self.go(.8, FadeIn(sim), rt=.4)
        # 3.24: Google Assistant waits in standby mode
        gcard = note_card("Google says", 0, -2.5, w=2.9, h=.7, size=40)
        self.go(3.1, FadeOut(sim), FadeIn(gcard), rt=.4)
        sb = T("standby", 40, INK).move_to([1.0, -.1, 0])
        self.go(4.4, FadeIn(sb), rt=.4)
        # 5.36: until it hears Hey Google
        hg = bubble("Hey Google", 0, 3.0, 3.0, .8, tail="D", size=40)
        self.go(6.5, FadeIn(hg, shift=DOWN * .15), rt=.4)
        self.go(7.9, FadeOut(hg), rt=.3)
        # 8.9: in standby it doesn't send what you're saying
        d = Dot([0, 0, 0], radius=.2, color=TEAL)
        self.go(8.4, FadeIn(d), rt=.15)
        self.go(8.6, d.animate.move_to([0, -.2, 0]), rt=.5)
        x = cross_mark(0, -.5, .3, CRIMSON, 12)
        self.go(9.15, Create(x), rt=.3)
        self.go(9.5, FadeOut(d), FadeOut(x), rt=.3)
        # 11.88: Amazon says ... no audio is stored or sent to the cloud
        acard = note_card("Amazon says", 0, -2.5, w=3.2, h=.7, size=40)
        self.go(11.7, FadeOut(gcard), FadeIn(acard), rt=.4)
        d2 = Dot([0, 0, 0], radius=.2, color=TEAL)
        self.go(12.7, FadeIn(d2), rt=.15)
        self.go(12.85, d2.animate.move_to([0, -.2, 0]), rt=.5)
        x2 = cross_mark(0, -.5, .3, CRIMSON, 12)
        self.go(13.5, Create(x2), rt=.3)
        self.go(14.0, FadeOut(d2), FadeOut(x2), rt=.3)
        # 15.67: unless an Echo device detects its wake word
        ww = bubble("wake word", 0, 3.0, 2.7, .8, tail="D", size=40)
        self.go(16.0, FadeIn(ww, shift=DOWN * .15), rt=.4)
        arm_open = Line([-1.2, -.5, 0], [-1.2, 1.3, 0], stroke_color=TEAL, stroke_width=16)
        self.go(17.1, FadeOut(arm), FadeIn(arm_open), FadeOut(sb), rt=.5)
        d3 = Dot([0, 0, 0], radius=.2, color=TEAL)
        self.go(17.65, FadeIn(d3), rt=.15)
        self.go(17.8, d3.animate.move_to([0, -1.2, 0]), rt=.8)
        # 18.55: or you press a button
        btn = Circle(radius=.26, stroke_color=TEAL, stroke_width=10, fill_color=PAPER, fill_opacity=1).move_to([-.95, 3.0, 0])
        bl = T("button", 40, INK).move_to([.35, 3.0, 0])
        self.go(18.6, FadeOut(ww), FadeIn(btn), FadeIn(bl), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_WhenItGetsItWrong(Scene):
    def construct(self):
        ph = phone(0, .6, w=1.2, h=1.8)
        cl = cloud(0, -1.65, 2.0)
        post = gate_post(-1.2, -.75)
        arm = Line([-1.2, -.75, 0], [1.2, -.75, 0], stroke_color=INK, stroke_width=16)
        self.go(.1, FadeIn(ph), FadeIn(cl), FadeIn(post), FadeIn(arm), rt=.5)
        # 1.46: a noise that sounds like Hey Google
        nz = jag(-1.0, 1.0, 3.2, .25, 6, CRIMSON, 9)
        self.go(1.5, Create(nz), rt=.6)
        sl = T("sounds like\nHey Google", 40, INK, max_w=3.0).move_to([0, 2.3, 0])
        self.go(2.3, FadeIn(sl), rt=.4)
        # 3.3: can wake it up by mistake
        arm_open = Line([-1.2, -.75, 0], [-1.2, 1.05, 0], stroke_color=CRIMSON, stroke_width=16)
        mist = T("by mistake", 40, CRIMSON).move_to([0, -2.65, 0])
        self.go(3.4, FadeOut(arm), FadeIn(arm_open), rt=.5)
        self.go(4.1, FadeIn(mist, shift=UP * .1), rt=.4)
        # 5.24: and then your request is sent
        d = Dot([0, -.4, 0], radius=.2, color=TEAL)
        self.go(5.3, FadeIn(d), rt=.15)
        self.go(5.45, d.animate.move_to([0, -1.4, 0]), rt=.8)
        rs = T("request sent", 40, INK).move_to([0, -2.65, 0])
        self.go(6.3, FadeOut(mist), FadeIn(rs), rt=.4)
        # 7.64: Apple lists phrases like are you serious
        self.go(6.85, FadeOut(nz), FadeOut(sl), FadeOut(arm_open), FadeOut(post), FadeOut(cl),
                FadeOut(rs), FadeOut(d), FadeOut(ph), rt=.5)
        card = note_card("are you serious", 0, .3, w=3.7, h=3.2, size=40)
        al = T("Apple lists", 48, INK).move_to([0, 2.7, 0])
        self.go(7.5, FadeIn(card, shift=LEFT * .2), FadeIn(al), rt=.25)
        # 10.1: could wake Siri by mistake
        tag = T("wakes Siri", 48, CRIMSON).move_to([0, -2.15, 0])
        self.go(10.0, FadeIn(tag, shift=UP * .1), rt=.45)
        # 12.32: so Siri learns its owner's voice
        self.go(12.0, FadeOut(card), FadeOut(tag), FadeOut(al), rt=.3)
        mine = voice_stamp(0, 1.95, 3.7, 1.9, TEAL)
        other = VGroup(voice_stamp(0, -1.1, 3.7, 1.9, CRIMSON, cyc=5, amp=.26), cross_mark(0, -1.1, .7, CRIMSON, 12))
        self.go(12.4, FadeIn(mine), rt=.4)
        ov = T("its owner's voice", 40, TEAL, max_w=3.7).move_to([0, .45, 0])
        self.go(12.85, FadeIn(ov), FadeIn(other), rt=.4)
        # 14.1: to wake up mostly for you
        mf = T("mostly for you", 44, TEAL, max_w=3.7).move_to([0, -2.3, 0])
        self.go(14.1, FadeIn(mf, shift=DOWN * .1), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_FollowUp(Scene):
    def construct(self):
        dev = VGroup(box(1.7, 2.1, 0, -.9, sw=10, r=.45), Ellipse(width=1.2, height=.32, stroke_color=BORDER,
                                                                    stroke_width=8).move_to([0, -.25, 0]),
                     Circle(radius=.22, stroke_color=BORDER, stroke_width=8).move_to([0, -1.55, 0]))
        # .08: some features skip the wake word, on purpose
        ww = bubble("wake word", 0, 1.9, 2.7, 1.0, tail="D", size=40)
        aw = Arrow([0, .85, 0], [0, .1, 0], buff=0, stroke_width=9, color=BORDER, max_tip_length_to_length_ratio=.25)
        self.go(.1, FadeIn(dev), FadeIn(ww), FadeIn(aw), rt=.4)
        sk = cross_mark(0, .5, .32, CRIMSON, 13)
        self.go(.8, Create(sk), rt=.4)
        pur = note_card("on purpose", 0, 3.1, w=3.1, h=.85, size=44, color=TEAL, ink=TEAL)
        self.go(1.95, FadeIn(pur, shift=UP * .1), rt=.4)
        # 3.56: Alexa's Follow Up Mode
        self.go(3.1, FadeOut(ww), FadeOut(aw), FadeOut(sk), FadeOut(pur), rt=.3)
        fm = T("Follow Up Mode", 40, TEAL, max_w=3.7).move_to([0, 3.1, 0])
        r1 = bubble("Alexa?", -1.0, 1.85, 1.8, 1.0, tail="D", size=44)
        self.go(3.5, FadeIn(fm), FadeIn(r1, shift=DOWN * .2), rt=.3)
        a1 = Arrow([-.95, 1.0, 0], [-.3, .3, 0], buff=0, stroke_width=9, color=TEAL, max_tip_length_to_length_ratio=.3)
        self.go(3.85, Create(a1), rt=.3)
        # 4.68: ask another question
        r2 = bubble("?", 1.35, 1.85, 1.0, 1.0, tail="D", size=52)
        self.go(4.7, FadeIn(r2, shift=DOWN * .2), rt=.4)
        a2 = Arrow([1.3, 1.0, 0], [.3, .3, 0], buff=0, stroke_width=9, color=TEAL, max_tip_length_to_length_ratio=.3)
        self.go(5.3, Create(a2), rt=.45)
        # 6.24: without saying Alexa again
        wo = T("without Alexa", 44, CRIMSON, max_w=3.7).move_to([0, -2.55, 0])
        self.go(6.3, FadeIn(wo, shift=UP * .1), rt=.45)
        self.finish()
