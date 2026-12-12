"""Manim scenes for "How Concert Ticket Sites Hold a Million Fans in a Waiting Room" (Keya G.), 16:9.

One scene per Manim beat in beat_sheet.json:
B02_Hook          a clock reaches the sale time; a plain queue panel; fastest fingers
B04_Crowd         a drawn stadium, a crowd of dots at a waiting-room door, about 1.1 million
B05_Door          a website, too many visitors, a waiting room that lets a few through
B06_Cookie        a cookie tag showing first arrival and place in the queue
B07_LineOrRaffle  first in first out as a line; a random queue as a raffle drum
B08_Membership    a membership card, two email fields that must match, a drawn ticket
B09_SeatMap       through the door, then a quick choice on a seat map that never grows

Simple drawn shapes only: no logos, photos, album art or screenshots or look-alikes of real sites. Names are plain
text. B05 to B07 are a general idea of waiting rooms and name no company; nothing ties them to the BTS sale.
Visitors are dots or cursors, never person icons. Queue counts are the symbol N; the only figure is about 1.1 million.
Scene length comes from actual_duration_s in beat_sheet.json. The go() times are word timings measured from each
beat's narration (faster-whisper), and no animation runs across a beat's 50% or 85% frame.
"""
import json
from pathlib import Path

import numpy as np
from manim import *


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

SAFE_X, SAFE_Y = 6.25, 3.4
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
    return T("general idea", 40, MUTED).move_to([4.9, -3.1, 0])


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        cx, cy = -4.2, .55
        face = Circle(radius=1.85, stroke_color=BORDER, stroke_width=10).move_to([cx, cy, 0])
        ticks = VGroup(*[Line([cx + 1.45 * np.sin(a), cy + 1.45 * np.cos(a), 0],
                              [cx + 1.65 * np.sin(a), cy + 1.65 * np.cos(a), 0], stroke_color=BORDER, stroke_width=9)
                         for a in np.arange(4) * PI / 2])
        minute = Line([cx, cy, 0], [cx, cy + 1.3, 0], stroke_color=INK, stroke_width=12)
        minute.rotate(PI / 3, about_point=[cx, cy, 0])
        hub = Dot([cx, cy, 0], radius=.13, color=INK)
        panel = box(7.6, 5.85, 2.2, .35)
        who = T("seen through friends", 44, MUTED).move_to([0, -3.05, 0])
        self.go(.1, FadeIn(face), FadeIn(ticks), FadeIn(minute), FadeIn(hub), FadeIn(panel), FadeIn(who), rt=.6)
        # 4.7: you wait for the exact time
        self.go(4.7, Rotate(minute, angle=-PI / 3, about_point=[cx, cy, 0]), rt=.7)
        at = T("sale time", 56, INK).move_to([cx, -1.9, 0])
        self.go(5.4, FadeIn(at, shift=UP * .1), rt=.4)
        # 7.0: a screen shows how far along you are
        far = T("how far along", 52, INK).move_to([2.2, 2.4, 0])
        track = box(6.4, .7, 2.2, 1.35, r=.3)
        def bar(frac):
            return box(6.4 * frac, .7, -1.0 + 3.2 * frac, 1.35, color=TEAL, sw=0, r=.3, fill=TEAL)
        fill = bar(.3)
        self.go(6.8, FadeIn(far), FadeIn(track), FadeIn(fill), rt=.5)
        # 9.3: how many people are ahead of you
        ah = T("ahead of you", 52, INK).move_to([2.2, .1, 0])
        n = T("N", 110, INK).move_to([2.2, -1.25, 0])
        self.go(9.3, FadeIn(ah), FadeIn(n), rt=.5)
        self.go(10.3, Transform(fill, bar(.55)), rt=.4)
        # 11.4: your turn finally comes
        turn = T("your turn", 72, TEAL).move_to([2.2, -1.2, 0])
        self.go(11.4, Transform(fill, bar(1.0)), FadeOut(ah), FadeOut(n), rt=.4)
        btn = box(5.0, 1.55, 2.2, -.3, color=TEAL, sw=9)
        turn.move_to(btn)
        self.go(11.9, FadeIn(btn), FadeIn(turn), rt=.4)
        # 13.4: fastest fingers first
        ptr = pointer(1.3)
        ptr.shift(tip_to(ptr, 5.2, -1.2))
        self.go(13.0, FadeIn(ptr), rt=.2)
        self.go(13.3, ptr.animate.shift(tip_to(ptr, 4.35, -.35)), rt=.25)
        fast = T("fastest fingers first", 56, CRIMSON).move_to([2.2, -1.95, 0])
        self.go(13.6, FadeIn(fast, shift=UP * .1), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_Crowd(Scene):
    def construct(self):
        sx, sy = -3.9, .55
        stad = VGroup(Ellipse(width=4.4, height=2.9, stroke_color=BORDER, stroke_width=10),
                      Ellipse(width=3.2, height=1.95, stroke_color=BORDER, stroke_width=8),
                      box(1.4, .75, 0, 0, r=.1, sw=7)).move_to([sx, sy, 0])
        city = T("Mexico City", 60, INK).move_to([sx, -1.55, 0])
        dr = door(1.7, 3.15, 4.9, -.2)
        dl = T("waiting room", 46, INK).move_to([4.4, -2.25, 0])
        self.go(.1, FadeIn(stad), rt=.6)
        self.go(2.4, FadeIn(city, shift=UP * .1), rt=.4)
        # 4.1: about 1.1 million users
        big = T("about 1.1 million", 84, INK).move_to([0, 2.95, 0])
        rng = np.random.RandomState(8)
        start = [(rng.uniform(-1.3, .8), rng.uniform(-1.6, 1.7)) for _ in range(60)]
        crowd = VGroup(*[dot(x, y, .11) for x, y in start])
        self.go(4.1, FadeIn(big, shift=DOWN * .1), FadeIn(crowd), rt=.5)
        self.go(5.1, FadeIn(dr), FadeIn(dl), rt=.3)
        # 5.5: joined the virtual waiting room
        mid = [(.9 + .36 * (i % 6) + rng.uniform(-.05, .05), -1.45 + .33 * (i // 6)) for i in range(60)]
        self.go(5.5, *[d.animate.move_to([x, y, 0]) for d, (x, y) in zip(crowd, mid)], rt=.7)
        # 8.3: at the same time
        same = T("at the same time", 56, CRIMSON).move_to([3.2, 2.0, 0])
        tight = [(1.55 + .27 * (i % 8), -1.45 + .36 * (i // 8)) for i in range(60)]
        self.go(8.3, FadeIn(same), *[d.animate.move_to([x, y, 0]) for d, (x, y) in zip(crowd, tight)], rt=.6)
        # 9.9: according to Ticketmaster as reported by allkpop
        src = T("Ticketmaster as reported by allkpop", 48, MUTED).move_to([0, -3.05, 0])
        self.go(9.9, FadeIn(src, shift=UP * .1), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_Door(Scene):
    def construct(self):
        server = box(4.2, 4.4, 4.0, .2, sw=9)
        site = T("website", 56, INK).move_to([4.0, 3.0, 0])
        slots = [(x, y) for y in (1.4, .2, -1.0) for x in (3.1, 4.9)]
        holes = VGroup(*[Circle(radius=.4, stroke_color=BORDER, stroke_width=7).move_to([x, y, 0]) for x, y in slots])
        rng = np.random.RandomState(5)
        spread = [(rng.uniform(-6.0, -2.6), rng.uniform(-1.9, 2.0)) for _ in range(30)]
        ppl = VGroup(*[dot(x, y).set_z_index(2) for x, y in spread])
        gi = general()
        self.go(.1, FadeIn(server), FadeIn(site), FadeIn(holes), FadeIn(ppl), FadeIn(gi), rt=.6)
        # .9: can't serve everyone at once: they all rush the website
        rush = [(rng.uniform(.4, 1.9), rng.uniform(-1.6, 1.9)) for _ in range(30)]
        self.go(.9, *[d.animate.move_to([x, y, 0]) for d, (x, y) in zip(ppl, rush)], rt=1.1)
        # 3.0: traffic gets too high
        hi = T("too much traffic", 60, CRIMSON).move_to([-3.2, 3.0, 0])
        self.go(3.0, FadeIn(hi, shift=DOWN * .1), rt=.4)
        self.go(3.5, Wiggle(VGroup(server, holes), scale_value=1.04, rotation_angle=.03 * TAU), rt=.8)
        # 4.9: a virtual waiting room steps in
        dr = door(.9, 4.4, .55, .2)
        wr = T("waiting room", 56, TEAL).move_to([-2.4, -2.55, 0])
        line = [(-.55 - .62 * (i % 8), 1.5 - .75 * (i // 8)) for i in range(30)]
        self.go(4.9, FadeIn(dr, shift=DOWN * .6), FadeOut(hi), rt=.4)
        self.go(5.5, FadeIn(wr), *[d.animate.move_to([x, y, 0]) for d, (x, y) in zip(ppl, line)], rt=.9)
        # 9.9: it lets people through a few at a time
        front = [0, 8, 16]
        self.go(9.9, *[ppl[i].animate.move_to([*slots[k], 0]).scale(1.7) for k, i in enumerate(front)], rt=.9)
        nxt = [24, 1, 9]
        self.go(10.9, *[ppl[i].animate.move_to([*slots[k + 3], 0]).scale(1.7) for k, i in enumerate(nxt)], rt=.8)
        # 12.2: as spots open up
        self.go(12.2, FadeOut(ppl[front[0]], shift=RIGHT * 1.3), FadeOut(ppl[nxt[1]], shift=RIGHT * 1.3), rt=.6)
        # 13.4: more people are let in
        more = T("spots open up", 56, INK).move_to([-2.9, 3.0, 0])
        self.go(13.2, FadeIn(more), rt=.3)
        self.go(13.8, ppl[17].animate.move_to([*slots[0], 0]).scale(1.7),
                ppl[2].animate.move_to([*slots[4], 0]).scale(1.7), rt=.7)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_Cookie(Scene):
    def construct(self):
        win = box(5.8, 3.6, -3.1, 1.05, sw=9)
        top = Line([-6.0, 2.1, 0], [-.2, 2.1, 0], stroke_color=BORDER, stroke_width=9)
        bl = T("browser", 56, INK).move_to([-3.1, .4, 0])
        qx = [1.0, 2.2, 3.4, 4.6, 5.8]
        line = VGroup(*[dot(x, 1.6, .4) for x in qx])
        ql = T("the queue", 52, INK).move_to([3.4, 2.9, 0])
        gi = general()
        self.go(.1, FadeIn(win), FadeIn(top), FadeIn(bl), FadeIn(line), FadeIn(ql), FadeIn(gi), rt=.6)
        # 1.6: each visitor gets a cookie
        tag = box(7.4, 2.15, -1.9, -2.05, color=CRIMSON, sw=10)
        name = T("cookie", 64, INK).move_to([-4.1, -2.05, 0])
        self.go(1.8, FadeIn(tag, shift=UP * .3), FadeIn(name, shift=UP * .3), rt=.6)
        # 3.5: it shows when you first arrived
        a = T("first arrived", 50, INK).move_to([-.4, -1.6, 0])
        self.go(3.5, FadeIn(a), rt=.4)
        # 4.7: and your place in the queue
        b = T("place in queue", 50, INK).move_to([-.4, -2.52, 0])
        ring = Circle(radius=.62, stroke_color=TEAL, stroke_width=11).move_to([qx[2], 1.6, 0])
        you = T("you", 56, TEAL).move_to([qx[2], .35, 0])
        self.go(4.7, FadeIn(b), Create(ring), FadeIn(you), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B07")
class B07_LineOrRaffle(Scene):
    def construct(self):
        left = box(6.0, 5.6, -3.15, .45)
        right = box(6.0, 5.6, 3.15, .45)
        gi = general().move_to([-4.9, -3.05, 0])
        self.go(.2, FadeIn(left), FadeIn(right), FadeIn(gi), rt=.6)
        # 2.8: first in, first out works like a supermarket line
        lt = T("first in first out", 52, INK).move_to([-3.15, 2.65, 0])
        counter = box(.55, 2.2, -.8, .65, color=TEAL, sw=0, r=.1, fill=TEAL)
        xs = [-1.75, -2.7, -3.65, -4.6, -5.55]
        q = [numbered(i + 1, x, .65) for i, x in enumerate(xs)]
        self.go(2.8, FadeIn(lt), FadeIn(counter), *[FadeIn(m) for m in q], rt=.6)
        # 6.0: people are seen in the order they arrive
        order = T("seen in arrival order", 44, INK).move_to([-3.15, -1.05, 0])
        self.go(5.8, FadeIn(order), FadeOut(q[0], shift=RIGHT * .6),
                *[q[i].animate.move_to([xs[i - 1], .65, 0]) for i in range(1, 5)], rt=.7)
        self.go(6.9, FadeOut(q[1], shift=RIGHT * .6),
                *[q[i].animate.move_to([xs[i - 2], .65, 0]) for i in range(2, 5)], rt=.6)
        # 8.5: a random queue works more like a raffle
        rt_ = T("random queue", 52, INK).move_to([3.15, 2.65, 0])
        c = np.array([2.6, .45, 0])
        drum = Circle(radius=1.55, stroke_color=BORDER, stroke_width=10).move_to(c)
        legs = VGroup(Line(c + [-.9, -1.3, 0], c + [-1.3, -1.8, 0], stroke_color=BORDER, stroke_width=10),
                      Line(c + [.9, -1.3, 0], c + [1.3, -1.8, 0], stroke_color=BORDER, stroke_width=10))
        pos = [(-.75, .55), (.2, .85), (.8, -.05), (-.2, -.15), (-.55, -.85)]
        balls = [numbered(i + 1, c[0] + x, c[1] + y, .36) for i, (x, y) in enumerate(pos)]
        self.go(8.4, FadeIn(rt_), FadeIn(drum), FadeIn(legs), *[FadeIn(m) for m in balls], rt=.5)
        self.go(9.2, *[m.animate.move_to(c + [*pos[(i + 2) % 5], 0]) for i, m in enumerate(balls)], rt=.8)
        # 11.3: people are picked at random, whenever they arrived
        pick = T("picked", 44, INK).move_to([5.15, -.4, 0])
        self.go(11.3, balls[3].animate.move_to([5.15, .55, 0]), rt=.8)
        self.go(12.2, FadeIn(pick), rt=.4)
        # 14.3: joining early gives you more chances
        ring = Circle(radius=.5, stroke_color=TEAL, stroke_width=10).move_to(balls[0])
        more = T("early: more tries", 44, INK).move_to([3.15, -1.75, 0])
        self.go(14.4, Create(ring), FadeIn(more), rt=.5)
        # 16.4: but doesn't guarantee you a place
        no = T("no guarantee", 52, CRIMSON).move_to([3.15, -2.98, 0])
        self.go(16.4, FadeIn(no, shift=UP * .1), rt=.4)
        # 18.4: designed to give everyone a fair chance
        fair = T("a fair chance", 56, TEAL).move_to([3.15, -2.98, 0])
        self.go(18.5, FadeOut(no), FadeIn(fair, shift=UP * .1), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_Membership(Scene):
    def construct(self):
        ttl = T("BTS presales", 64, INK).move_to([-3.5, 2.9, 0])
        dr = door(2.2, 3.6, 4.8, .65)
        ql = T("the queue", 52, INK).move_to([4.8, 2.95, 0])
        self.go(.2, FadeIn(ttl), FadeIn(dr), FadeIn(ql), rt=.6)
        # 4.1: you needed an ARMY Membership
        card_ = box(6.6, 2.5, -2.6, 1.1, sw=9)
        cl = T("ARMY Membership", 54, INK).move_to([-2.6, 1.7, 0])
        blocks = VGroup(*[box(.65, .5, -4.6 + .8 * i, .55, color=BORDER, sw=0, r=.08, fill=BORDER)
                          for i in range(6)])
        self.go(4.1, FadeIn(card_), FadeIn(cl), FadeIn(blocks), rt=.5)
        # 6.1: and to help stop bots and duplicate purchases (the reason sits above the email match and stays)
        why = T("helps stop bots", 48, INK).move_to([-.25, -.78, 0])
        self.go(6.1, FadeIn(why, shift=UP * .1), rt=.4)
        # 10.8: your Weverse email had to match your Ticketmaster email
        f1 = VGroup(box(4.9, 1.0, -3.75, -1.9), T("Weverse email", 44, INK).move_to([-3.75, -1.9, 0]))
        f2 = VGroup(box(4.9, 1.0, 3.25, -1.9), T("Ticketmaster email", 44, INK).move_to([3.25, -1.9, 0]))
        self.go(10.8, FadeIn(f1, shift=UP * .1), rt=.4)
        self.go(11.35, FadeIn(f2, shift=UP * .1), rt=.35)
        link = Line([-1.3, -1.9, 0], [.8, -1.9, 0], stroke_color=TEAL, stroke_width=14)
        ml = T("must match", 52, TEAL).move_to([-.25, -2.98, 0])
        self.go(11.85, Create(link), FadeIn(ml), rt=.4)
        # 14.8: if they didn't match
        cut = cross_mark(-.25, -1.9, .42, CRIMSON, 14)
        no = T("no match", 52, CRIMSON).move_to([-.25, -2.98, 0])
        self.go(14.8, FadeOut(link), FadeOut(ml), Create(cut), FadeIn(no), rt=.4)
        # 15.7: you couldn't join the queue
        cant = T("cannot join", 52, INK).move_to([4.55, 2.9, 0])
        self.go(15.7, FadeOut(ql), FadeIn(cant), rt=.4)
        # 17.75: then your membership number unlocked the tickets
        link2 = Line([-1.3, -1.9, 0], [.8, -1.9, 0], stroke_color=TEAL, stroke_width=14)
        self.go(17.75, FadeOut(cut), FadeOut(no), FadeOut(cant), FadeIn(ql), Create(link2),
                blocks.animate.set_color(TEAL), rt=.5)
        tk = VGroup(box(4.4, .78, -.25, -2.98, color=TEAL, sw=9), T("tickets unlocked", 42, TEAL).move_to([-.25, -2.98, 0]))
        self.go(18.8, FadeIn(tk, shift=UP * .15), rt=.6)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_SeatMap(Scene):
    def construct(self):
        who = T("seen through friends", 44, MUTED).move_to([-3.7, 3.0, 0])
        dr = door(1.8, 3.5, -4.9, .15)
        dl = T("queue", 52, INK).move_to([-4.9, -2.25, 0])
        stage = box(5.6, .65, 2.0, 2.35, color=BORDER, sw=0, r=.2, fill=BORDER)
        seats = VGroup(*[box(.65, .65, -1.0 + .85 * i, 1.25 - .85 * j, sw=6, r=.14)
                         for j in range(4) for i in range(8)])
        you = dot(-6.0, .15, .28)
        self.go(.1, FadeIn(who), FadeIn(dr), FadeIn(dl), FadeIn(stage), FadeIn(seats), FadeIn(you), rt=.6)
        # 1.0: getting through the queue isn't the end
        self.go(1.0, you.animate.move_to([-2.6, .15, 0]), rt=.9)
        # 4.3: once you're in, you still have to choose your seats quickly
        ptr = pointer(1.6)
        ptr.shift(tip_to(ptr, -2.2, -.7))
        self.go(4.3, FadeIn(ptr), rt=.3)
        taken = [1, 4, 6, 9, 11, 14, 16, 19, 23, 26, 29]
        quick = T("choose quickly", 56, INK).move_to([2.0, -2.17, 0])
        self.go(5.1, LaggedStart(*[seats[k].animate.set_fill(MUTED, 1) for k in taken], lag_ratio=.06),
                FadeIn(quick), rt=.9)
        target = seats[12]
        self.go(6.4, ptr.animate.shift(tip_to(ptr, *target.get_center()[:2])), rt=.5)
        self.go(6.95, target.animate.set_fill(CRIMSON, 1), rt=.3)
        # 7.9: the queue can't make more tickets
        same = T("no extra tickets", 56, INK).move_to([2.0, -2.17, 0])
        self.go(8.1, FadeOut(quick), FadeIn(same), FadeOut(ptr), rt=.4)
        # 9.9: it only decides who gets the chance to try
        who2 = T("the queue decides who gets to try", 52, TEAL).move_to([0, -3.03, 0])
        self.go(9.8, FadeIn(who2, shift=UP * .1), rt=.45)
        self.finish()
