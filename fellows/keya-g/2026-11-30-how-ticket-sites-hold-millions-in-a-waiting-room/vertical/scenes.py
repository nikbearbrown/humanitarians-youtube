"""Manim scenes for "How Concert Ticket Sites Hold a Million Fans in a Waiting Room" (Keya G.), 9:16 portrait
(native stacked layouts, not a crop). Same beats, cues and rules as ../scenes.py.

Simple drawn shapes only: no logos, photos or screenshots or look-alikes of real sites. B05 to B07 are a general idea
and name no company. Visitors are dots or cursors. Portrait text is set directly with a 40 pt floor, and every line
sits above 86 percent of the frame height.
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
DUR = {"B02": 15.0, "B04": 12.76, "B05": 15.25, "B06": 6.27, "B07": 20.63, "B08": 20.12, "B09": 12.37}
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


def dot(x, y, r=.17, color=TEAL):
    return Dot([x, y, 0], radius=r, color=color)


def numbered(n, x, y, r=.4, color=TEAL):
    c = Circle(radius=r, stroke_width=0, fill_color=color, fill_opacity=1)
    return VGroup(c, T(str(n), 40, CREAM)).move_to([x, y, 0])


def door(w, h, x, y):
    frame = box(w, h, x, y, r=.12, sw=9)
    knob = Dot([x + w * .26, y - h * .05, 0], radius=.12, color=BORDER)
    return VGroup(frame, knob)


def general():
    return T("general idea", 40, MUTED).move_to([0, -2.56, 0])


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        cx, cy = 0, 1.69
        face = Circle(radius=.47, stroke_color=BORDER, stroke_width=9).move_to([cx, cy, 0])
        ticks = VGroup(*[Line([cx + .34 * np.sin(a), cy + .34 * np.cos(a), 0],
                              [cx + .41 * np.sin(a), cy + .41 * np.cos(a), 0], stroke_color=BORDER, stroke_width=8)
                         for a in np.arange(4) * PI / 2])
        minute = Line([cx, cy, 0], [cx, cy + .34, 0], stroke_color=INK, stroke_width=10)
        minute.rotate(PI / 3, about_point=[cx, cy, 0])
        hub = Dot([cx, cy, 0], radius=.09, color=INK)
        panel = box(3.85, 3.2, 0, -1.15)
        who = T("seen through\nfriends", 40, MUTED).move_to([0, 2.84, 0])
        self.go(.1, FadeIn(face), FadeIn(ticks), FadeIn(minute), FadeIn(hub), FadeIn(panel), FadeIn(who), rt=.6)
        self.go(4.7, Rotate(minute, angle=-PI / 3, about_point=[cx, cy, 0]), rt=.7)
        at = T("sale time", 42, INK).move_to([0, .93, 0])
        self.go(5.4, FadeIn(at, shift=UP * .1), rt=.4)
        far = T("how far along", 40, INK).move_to([0, .04, 0])
        track = box(3.3, .38, 0, -.52, r=.18)
        def bar(frac):
            return box(3.3 * frac, .38, -1.65 + 1.65 * frac, -.52, color=TEAL, sw=0, r=.18, fill=TEAL)
        fill = bar(.3)
        self.go(6.8, FadeIn(far), FadeIn(track), FadeIn(fill), rt=.5)
        ah = T("ahead of you", 40, INK).move_to([0, -1.18, 0])
        n = T("N", 68, INK).move_to([0, -1.95, 0])
        self.go(9.3, FadeIn(ah), FadeIn(n), rt=.5)
        self.go(10.3, Transform(fill, bar(.55)), rt=.4)
        self.go(11.4, Transform(fill, bar(1.0)), FadeOut(ah), FadeOut(n), rt=.4)
        btn = box(3.2, .66, 0, -1.19, color=TEAL, sw=9)
        turn = T("your turn", 44, TEAL).move_to(btn)
        self.go(11.9, FadeIn(btn), FadeIn(turn), rt=.4)
        ptr = pointer(.8)
        ptr.shift(tip_to(ptr, 1.75, -.8))
        self.go(13.0, FadeIn(ptr), rt=.2)
        self.go(13.3, ptr.animate.shift(tip_to(ptr, 1.4, -1.22)), rt=.25)
        fast = T("fastest\nfingers first", 40, CRIMSON).move_to([0, -2.08, 0])
        self.go(13.6, FadeIn(fast, shift=UP * .1), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_Crowd(Scene):
    def construct(self):
        stad = VGroup(Ellipse(width=3.2, height=1.15, stroke_color=BORDER, stroke_width=9),
                      Ellipse(width=2.3, height=.74, stroke_color=BORDER, stroke_width=7),
                      box(1.0, .28, 0, 0, r=.08, sw=6)).scale(.8).move_to([0, 1.55, 0])
        city = T("Mexico City", 42, INK).move_to([0, .72, 0])
        dr = door(.95, .9, 1.35, -.84)
        dl = T("waiting room", 40, INK).move_to([.45, -1.65, 0])
        self.go(.1, FadeIn(stad), rt=.6)
        self.go(2.4, FadeIn(city, shift=UP * .1), rt=.4)
        big = T("about\n1.1 million", 50, INK).move_to([0, 2.79, 0])
        rng = np.random.RandomState(8)
        start = [(rng.uniform(-1.85, .2), rng.uniform(-1.18, -.36)) for _ in range(60)]
        crowd = VGroup(*[dot(x, y, .065) for x, y in start])
        self.go(4.1, FadeIn(big, shift=DOWN * .1), FadeIn(crowd), rt=.5)
        self.go(5.1, FadeIn(dr), FadeIn(dl), rt=.3)
        mid = [(-1.5 + .29 * (i % 7) + rng.uniform(-.03, .03), -1.18 + .105 * (i // 7)) for i in range(60)]
        self.go(5.5, *[d.animate.move_to([x, y, 0]) for d, (x, y) in zip(crowd, mid)], rt=.7)
        same = T("at the same time", 40, CRIMSON).move_to([0, .14, 0])
        tight = [(-1.0 + .18 * (i % 10), -1.18 + .15 * (i // 10)) for i in range(60)]
        self.go(8.3, FadeIn(same), *[d.animate.move_to([x, y, 0]) for d, (x, y) in zip(crowd, tight)], rt=.6)
        src = T("Ticketmaster\nvia allkpop", 40, MUTED).move_to([0, -2.4, 0])
        self.go(9.9, FadeIn(src, shift=UP * .1), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_Door(Scene):
    def construct(self):
        server = box(3.7, 1.74, 0, 1.86, sw=9)
        site = T("website", 40, INK).move_to([0, 3.1, 0])
        slots = [(x, y) for y in (2.27, 1.45) for x in (-1.15, 0, 1.15)]
        holes = VGroup(*[Circle(radius=.32, stroke_color=BORDER, stroke_width=7).move_to([x, y, 0]) for x, y in slots])
        rng = np.random.RandomState(5)
        spread = [(rng.uniform(-1.75, 1.75), rng.uniform(-1.6, -.2)) for _ in range(30)]
        ppl = VGroup(*[dot(x, y, .12).set_z_index(2) for x, y in spread])
        gi = general()
        self.go(.1, FadeIn(server), FadeIn(site), FadeIn(holes), FadeIn(ppl), FadeIn(gi), rt=.6)
        rush = [(rng.uniform(-1.7, 1.7), rng.uniform(1.15, 2.55)) for _ in range(30)]
        self.go(.9, *[d.animate.move_to([x, y, 0]) for d, (x, y) in zip(ppl, rush)], rt=1.1)
        hi = T("too much traffic", 40, CRIMSON).move_to([0, -1.88, 0])
        self.go(3.0, FadeIn(hi, shift=UP * .1), rt=.4)
        self.go(3.5, Wiggle(VGroup(server, holes), scale_value=1.04, rotation_angle=.02 * TAU), rt=.8)
        dr = box(3.7, .3, 0, .6, r=.1, sw=9)
        wr = T("waiting room", 42, TEAL).move_to([0, -1.88, 0])
        line = [(-1.61 + .46 * (i % 8), .05 - .4 * (i // 8)) for i in range(30)]
        self.go(4.9, FadeIn(dr, shift=DOWN * .3), FadeOut(hi), rt=.4)
        self.go(5.5, FadeIn(wr), *[d.animate.move_to([x, y, 0]) for d, (x, y) in zip(ppl, line)], rt=.9)
        front = [1, 3, 5]
        self.go(9.9, *[ppl[i].animate.move_to([*slots[k], 0]).scale(1.9) for k, i in enumerate(front)], rt=.9)
        nxt = [2, 4, 6]
        self.go(10.9, *[ppl[i].animate.move_to([*slots[k + 3], 0]).scale(1.9) for k, i in enumerate(nxt)], rt=.8)
        self.go(12.2, FadeOut(ppl[front[0]], shift=LEFT * .6), FadeOut(ppl[nxt[1]], shift=DOWN * .01), rt=.6)
        more = T("spots open up", 42, INK).move_to([0, -1.88, 0])
        self.go(13.2, FadeOut(wr), FadeIn(more), rt=.3)
        self.go(13.8, ppl[11].animate.move_to([*slots[0], 0]).scale(1.9),
                ppl[12].animate.move_to([*slots[4], 0]).scale(1.9), rt=.7)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_Cookie(Scene):
    def construct(self):
        ql = T("the queue", 40, INK).move_to([0, 3.1, 0])
        qx = [-1.6, -.8, 0, .8, 1.6]
        line = VGroup(*[dot(x, 2.36, .25) for x in qx])
        win = box(3.8, 1.45, 0, .5, sw=9)
        top = Line([-1.9, .88, 0], [1.9, .88, 0], stroke_color=BORDER, stroke_width=9)
        bl = T("browser", 42, INK).move_to([0, .27, 0])
        gi = general()
        self.go(.1, FadeIn(win), FadeIn(top), FadeIn(bl), FadeIn(line), FadeIn(ql), FadeIn(gi), rt=.6)
        tag = box(3.8, 1.82, 0, -1.25, color=CRIMSON, sw=10)
        name = T("cookie", 46, INK).move_to([0, -.71, 0])
        self.go(1.8, FadeIn(tag, shift=UP * .2), FadeIn(name, shift=UP * .2), rt=.6)
        a = T("first arrived", 40, INK).move_to([0, -1.24, 0])
        self.go(3.5, FadeIn(a), rt=.4)
        b = T("place in queue", 40, INK).move_to([0, -1.8, 0])
        ring = Circle(radius=.35, stroke_color=TEAL, stroke_width=9).move_to([0, 2.36, 0])
        you = T("you", 40, TEAL).move_to([0, 1.64, 0])
        self.go(4.7, FadeIn(b), Create(ring), FadeIn(you), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B07")
class B07_LineOrRaffle(Scene):
    def construct(self):
        upper = box(3.9, 2.18, 0, 2.29)
        lower = box(3.9, 2.8, 0, -.96)
        gi = T("general idea", 40, MUTED).move_to([0, .82, 0])
        self.go(.2, FadeIn(upper), FadeIn(lower), FadeIn(gi), rt=.6)
        lt = T("first in first out", 40, INK).move_to([0, 3.08, 0])
        counter = box(.24, .52, 1.55, 2.55, color=TEAL, sw=0, r=.08, fill=TEAL)
        xs = [.97, .35, -.27, -.89, -1.51]
        q = [numbered(i + 1, x, 2.55, .23) for i, x in enumerate(xs)]
        self.go(2.8, FadeIn(lt), FadeIn(counter), *[FadeIn(m) for m in q], rt=.6)
        order = T("seen in\narrival order", 40, INK, line_spacing=.4).move_to([0, 1.77, 0])
        self.go(5.8, FadeIn(order), FadeOut(q[0], shift=RIGHT * .35),
                *[q[i].animate.move_to([xs[i - 1], 2.55, 0]) for i in range(1, 5)], rt=.7)
        self.go(6.9, FadeOut(q[1], shift=RIGHT * .35),
                *[q[i].animate.move_to([xs[i - 2], 2.55, 0]) for i in range(2, 5)], rt=.6)
        rt_ = T("random queue", 40, INK).move_to([0, .14, 0])
        c = np.array([-.82, -.995, 0])
        drum = Circle(radius=.81, stroke_color=BORDER, stroke_width=9).move_to(c)
        legs = VGroup(Line(c + [-.52, -.62, 0], c + [-.65, -.79, 0], stroke_color=BORDER, stroke_width=9),
                      Line(c + [.52, -.62, 0], c + [.65, -.79, 0], stroke_color=BORDER, stroke_width=9))
        pos = [(.465 * np.sin(k * TAU / 5), .465 * np.cos(k * TAU / 5)) for k in range(5)]
        balls = [numbered(i + 1, c[0] + x, c[1] + y, .22) for i, (x, y) in enumerate(pos)]
        self.go(8.4, FadeIn(rt_), FadeIn(drum), FadeIn(legs), *[FadeIn(m) for m in balls], rt=.5)
        self.go(9.2, *[Transform(m, m.copy().move_to(c + [*pos[(i + 2) % 5], 0]), path_arc=-2 * TAU / 5) for i, m in enumerate(balls)], rt=.8)
        pick = T("picked", 40, INK).move_to([1.1, -1.22, 0])
        self.go(11.3, balls[3].animate.move_to([1.1, -.66, 0]), rt=.8)
        self.go(12.2, FadeIn(pick), rt=.4)
        ring = Circle(radius=.26, stroke_color=TEAL, stroke_width=4).move_to(balls[0])
        more = T("early: more tries", 40, INK).move_to([0, -2.05, 0])
        self.go(14.4, Create(ring), FadeIn(more), rt=.5)
        no = T("no guarantee", 40, CRIMSON).move_to([0, -2.65, 0])
        self.go(16.4, FadeIn(no, shift=UP * .1), rt=.4)
        fair = T("a fair chance", 40, TEAL).move_to([0, -2.65, 0])
        self.go(18.5, FadeOut(no), FadeIn(fair, shift=UP * .1), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_Membership(Scene):
    def construct(self):
        ttl = T("BTS presales", 46, INK).move_to([0, 3.07, 0])
        dr = door(.7, .72, -1.45, -2.1)
        ql = T("the queue", 42, INK).move_to([.45, -2.1, 0])
        self.go(.2, FadeIn(ttl), FadeIn(dr), FadeIn(ql), rt=.6)
        card_ = box(3.7, 1.62, 0, 1.84, sw=9)
        cl = T("ARMY\nMembership", 40, INK, line_spacing=.5).move_to([0, 2.02, 0])
        blocks = VGroup(*[box(.4, .2, -1.25 + .5 * i, 1.3, color=BORDER, sw=0, r=.06, fill=BORDER)
                          for i in range(6)])
        self.go(4.1, FadeIn(card_), FadeIn(cl), FadeIn(blocks), rt=.5)
        # the reason is shown while it is spoken, in the space the email boxes fill afterwards
        why = T("helps stop bots", 40, INK).move_to([0, -.35, 0])
        self.go(6.1, FadeIn(why, shift=UP * .1), rt=.4)
        self.go(10.35, FadeOut(why), rt=.35)
        f1 = VGroup(box(3.7, .6, 0, .45, r=.16), T("Weverse email", 40, INK).move_to([0, .45, 0]))
        f2 = VGroup(box(3.7, 1.04, 0, -.94, r=.16), T("Ticketmaster\nemail", 40, INK, line_spacing=.5).move_to([0, -.94, 0]))
        self.go(10.8, FadeIn(f1, shift=UP * .1), rt=.4)
        self.go(11.35, FadeIn(f2, shift=UP * .1), rt=.35)
        def link_():
            return Line([-.95, .08, 0], [-.95, -.35, 0], stroke_color=TEAL, stroke_width=13)
        link = link_()
        ml = T("must match", 40, TEAL).move_to([.45, -.135, 0])
        self.go(11.85, Create(link), FadeIn(ml), rt=.4)
        cut = cross_mark(-.95, -.135, .12, CRIMSON, 11)
        no = T("no match", 40, CRIMSON).move_to([.45, -.135, 0])
        self.go(14.8, FadeOut(link), FadeOut(ml), Create(cut), FadeIn(no), rt=.4)
        cant = T("cannot join", 42, INK).move_to([.45, -2.1, 0])
        self.go(15.7, FadeOut(ql), FadeIn(cant), rt=.4)
        self.go(17.75, FadeOut(cut), FadeOut(no), FadeOut(cant), FadeIn(ql), Create(link_()),
                blocks.animate.set_color(TEAL), rt=.5)
        tk = VGroup(box(3.8, .68, 0, -2.1, color=TEAL, sw=9, r=.16), T("tickets unlocked", 40, TEAL).move_to([0, -2.1, 0]))
        self.go(18.8, FadeOut(dr), FadeOut(ql), FadeIn(tk, shift=UP * .15), rt=.6)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_SeatMap(Scene):
    def construct(self):
        who = T("seen through\nfriends", 40, MUTED).move_to([0, 2.84, 0])
        stage = box(3.0, .22, 0, 2.08, color=BORDER, sw=0, r=.12, fill=BORDER)
        seats = VGroup(*[box(.4, .4, -1.6 + .64 * i, 1.65 - .48 * j, sw=6, r=.1)
                         for j in range(5) for i in range(6)])
        dr = door(.8, .95, -1.4, -1.12)
        you = dot(-1.85, -1.12, .16)
        self.go(.1, FadeIn(who), FadeIn(dr), FadeIn(stage), FadeIn(seats), FadeIn(you), rt=.6)
        self.go(1.0, you.animate.move_to([-.6, -1.12, 0]), rt=.9)
        ptr = pointer(.9)
        ptr.shift(tip_to(ptr, -1.15, -.4))
        self.go(4.3, FadeIn(ptr), rt=.3)
        taken = [1, 4, 6, 9, 11, 14, 16, 19, 23, 26, 28]
        quick = T("choose\nquickly", 40, INK).move_to([.8, -1.12, 0])
        self.go(5.1, LaggedStart(*[seats[k].animate.set_fill(MUTED, 1) for k in taken], lag_ratio=.06),
                FadeIn(quick), rt=.9)
        target = seats[15]
        self.go(6.4, ptr.animate.shift(tip_to(ptr, *target.get_center()[:2])), rt=.5)
        self.go(6.95, target.animate.set_fill(CRIMSON, 1), rt=.3)
        same = T("no extra\ntickets", 40, INK).move_to([.8, -1.12, 0])
        self.go(8.1, FadeOut(quick), FadeIn(same), FadeOut(ptr), rt=.4)
        who2 = T("the queue decides\nwho gets to try", 40, TEAL).move_to([0, -2.3, 0])
        self.go(9.8, FadeIn(who2, shift=UP * .1), rt=.45)
        self.finish()
