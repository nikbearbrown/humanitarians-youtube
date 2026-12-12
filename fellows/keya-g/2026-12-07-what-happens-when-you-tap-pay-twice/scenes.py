"""Manim scenes for "What Happens When You Tap Pay Twice?" (Keya G.), 16:9.

One scene per Manim beat in beat_sheet.json:
B02_Hook         a phone touches a plain reader twice; paid once; how is unknown
B04_BrokenLine   a payment reaches the server; the confirmation is lost on a broken line
B05_KeyTag       a key tag clips to the request and goes again with the retry
B06_SavedAnswer  the server saves an answer and sends it back without charging again
B07_Mismatch     the same key with a different amount gets an error
B08_Providers    four plain name cards and how long each keeps a key; a draft standard
B09_Calendar     a blank calendar; a new key means a new payment

Simple drawn shapes only: no logos, app screenshots or look-alikes, and nothing from the MBTA. Company names are plain
text. No person icons. The only figures are the key lifetimes in B08. Scene length comes from actual_duration_s in
beat_sheet.json. The go() times follow word timings measured from each beat's narration (faster-whisper), and no
animation runs across a beat's 50% or 85% frame.
"""
import json
from pathlib import Path

import numpy as np
from manim import *


HERE = Path(__file__).resolve().parent
DUR = {"B02": 17.07, "B04": 10.24, "B05": 11.11, "B06": 11.48, "B07": 7.98, "B08": 20.69, "B09": 10.54}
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


def phone(x, y, w=2.5, h=4.6):
    body = box(w, h, x, y, r=.35, sw=10)
    ear = Line([x - .35, y + h / 2 - .32, 0], [x + .35, y + h / 2 - .32, 0], stroke_color=BORDER, stroke_width=9)
    return VGroup(body, ear)


def pay_button(x, y, w=1.9, h=.95):
    return VGroup(box(w, h, x, y, color=TEAL, sw=9, r=.3), T("Pay", 56, TEAL).move_to([x, y, 0]))


def server(x, y, w=3.0, h=4.4, label="server"):
    body = box(w, h, x, y, sw=10)
    name = T(label, 52, INK).move_to([x, y + h / 2 - .55, 0])
    slots = VGroup(*[Line([x - w * .3, y - h * .18 - .42 * i, 0], [x + w * .3, y - h * .18 - .42 * i, 0],
                          stroke_color=BORDER, stroke_width=9) for i in range(3)])
    return VGroup(body, name, slots)


def key_glyph(x, y, color=TEAL, s=1.0):
    ring = Circle(radius=.2 * s, stroke_color=color, stroke_width=10).move_to([x - .34 * s, y, 0])
    parts = [Line([x - .14 * s, y, 0], [x + .52 * s, y, 0], stroke_color=color, stroke_width=10)]
    parts += [Line([x + d * s, y, 0], [x + d * s, y - .2 * s, 0], stroke_color=color, stroke_width=10)
              for d in (.32, .52)]
    return VGroup(ring, *parts)


def key_tag(label, x, y, w=3.4, color=TEAL):
    return VGroup(box(w, 1.05, x, y, color=color, sw=9, r=.5), key_glyph(x - w / 2 + .68, y, color, .85),
                  T(label, 48, INK, max_w=w - 1.5).move_to([x + .52, y, 0]))


def note_card(label, x, y, w=3.4, h=1.2, color=None, size=50, ink=INK):
    return VGroup(box(w, h, x, y, color=color or BORDER, sw=9), T(label, size, ink, max_w=w - .35).move_to([x, y, 0]))


def coin(x, y):
    return VGroup(Circle(radius=.52, stroke_color=TEAL, stroke_width=11).move_to([x, y, 0]),
                  Circle(radius=.28, stroke_color=TEAL, stroke_width=7).move_to([x, y, 0]))


def dashed(x0, x1, y):
    return DashedLine([x0, y, 0], [x1, y, 0], dash_length=.22, stroke_color=BORDER, stroke_width=11)


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        title = T("Green Line in Boston", 66, INK).move_to([0, 2.88, 0])
        me = T("my experience", 44, MUTED).move_to([4.5, -3.0, 0])
        ph = phone(-3.0, 0, h=4.4)
        reader = VGroup(box(2.4, 3.0, 2.0, .4, sw=10),
                        Circle(radius=.62, stroke_color=BORDER, stroke_width=10).move_to([2.0, .7, 0]),
                        Line([2.0, -1.1, 0], [2.0, -2.15, 0], stroke_color=BORDER, stroke_width=22))
        self.go(.1, FadeIn(title), FadeIn(me), FadeIn(ph), FadeIn(reader), rt=.6)
        # 1.9: tapped my phone to pay
        self.go(1.9, ph.animate.shift(RIGHT * 2.4), rt=.5)
        self.go(2.8, ph.animate.shift(LEFT * 2.4), rt=.5)
        # 5.0: by mistake, it touched the reader again
        oops = T("by mistake", 56, CRIMSON).move_to([-3.0, -2.75, 0])
        self.go(5.0, FadeIn(oops, shift=UP * .1), rt=.4)
        self.go(6.4, ph.animate.shift(RIGHT * 2.4), rt=.5)
        self.go(7.2, ph.animate.shift(LEFT * 2.4), rt=.5)
        # 9.4: only paid once
        once = note_card("paid once", 3.5, 1.2, w=5.0, h=1.9, color=TEAL, size=68, ink=TEAL)
        self.go(8.75, ph.animate.shift(LEFT * 1.9), reader.animate.shift(LEFT * 3.3), FadeOut(oops), rt=.5)
        self.go(9.4, FadeIn(once, shift=UP * .15), rt=.5)
        # 11.2: don't know how the T's system caught it
        unknown = VGroup(box(5.0, 1.9, 3.5, -1.2, sw=9), T("?", 90, INK).move_to([1.55, -1.2, 0]),
                         T("how: unknown", 44, INK, max_w=3.6).move_to([3.8, -1.2, 0]))
        self.go(11.2, FadeIn(unknown), rt=.5)
        # 13.4: online payments use a clever idea
        self.go(13.2, FadeOut(reader), FadeOut(once), FadeOut(unknown), FadeOut(title),
                FadeOut(me), rt=.3)
        t2 = T("online payments", 66, INK).move_to([0, 2.88, 0])
        btn = pay_button(-4.9, -.2)
        line = dashed(-3.4, 3.0, -.2)
        sv = server(4.6, .15)
        tag = key_tag("a key", -.05, .9, w=3.2)
        idea = T("a clever idea", 52, MUTED).move_to([0, -2.9, 0])
        self.go(13.55, FadeIn(t2), FadeIn(btn), FadeIn(line), FadeIn(sv), FadeIn(tag), FadeIn(idea), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_BrokenLine(Scene):
    def construct(self):
        title = T("networks are unreliable", 66, INK).move_to([0, 2.88, 0])
        ph = phone(-4.7, -.1)
        btn = pay_button(-4.7, -.2)
        sv = server(4.7, -.1)
        line = dashed(-3.2, 3.0, -.2)
        self.go(.1, FadeIn(title), FadeIn(ph), FadeIn(btn), FadeIn(sv), FadeIn(line), rt=.6)
        # 1.9: your Wi-Fi drops
        wifi = T("Wi-Fi drops", 56, INK).move_to([-.1, 1.4, 0])
        self.go(1.9, FadeIn(wifi), line.animate.set_opacity(.25), rt=.4)
        self.go(2.5, line.animate.set_opacity(1), rt=.3)
        # 3.4: or the app freezes
        frz = T("app freezes", 52, INK).move_to([-4.7, -3.0, 0])
        self.go(3.4, FadeIn(frz, shift=UP * .1), rt=.4)
        # 5.3: sometimes the payment goes through
        req = Dot([-3.2, -.2, 0], radius=.27, color=TEAL)
        self.go(5.3, FadeOut(wifi), FadeIn(req), rt=.2)
        self.go(5.55, req.animate.move_to([3.0, -.2, 0]), rt=.65)
        done = T("payment done", 52, TEAL).move_to([4.2, -3.0, 0])
        self.go(6.25, FadeOut(req), FadeIn(done), rt=.3)
        # 6.9: but the confirmation never reaches you
        back = Dot([3.0, -.2, 0], radius=.27, color=TEAL)
        self.go(6.9, FadeIn(back), rt=.15)
        self.go(7.1, back.animate.move_to([.9, -.2, 0]), rt=.4)
        gap = box(1.3, .5, -.1, -.2, sw=0, r=.05)
        cut = cross_mark(-.1, -.2, .5, CRIMSON, 15)
        none = T("no confirmation", 56, CRIMSON).move_to([-.1, -1.5, 0])
        self.go(7.55, FadeOut(back), FadeIn(gap), Create(cut), FadeIn(none), rt=.45)
        # 9.0: so you try again
        again = T("try again?", 56, INK).move_to([-.1, 1.4, 0])
        self.go(9.05, FadeIn(again), Indicate(btn, color=TEAL, scale_factor=1.18), rt=.6)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_KeyTag(Scene):
    def construct(self):
        ph = phone(-5.45, 0, w=1.5, h=4.8)
        sv = server(5.1, 0, w=2.2, h=4.8)
        r1 = note_card("payment\nrequest", -2.65, 1.5, w=3.4, h=1.7, size=52)
        self.go(.1, FadeIn(ph), FadeIn(sv), FadeIn(r1), rt=.6)
        # 2.6: a unique key
        t1 = key_tag("", 1.55, 1.5, w=4.0)
        lab = T("unique key", 56, TEAL).move_to([0, 3.0, 0])
        self.go(2.6, FadeIn(t1, shift=LEFT * .4), FadeIn(lab), rt=.5)
        # 6.9: this is payment number one
        n1 = key_tag("payment 1", 1.55, 1.5, w=4.0)
        self.go(6.8, FadeOut(t1), FadeIn(n1), rt=.4)
        # 8.6: try again
        again = T("try again", 52, INK).move_to([-2.65, 0, 0])
        r2 = note_card("payment\nrequest", -2.65, -1.5, w=3.4, h=1.7, size=52)
        n2 = key_tag("payment 1", 1.55, -1.5, w=4.0)
        self.go(8.5, FadeIn(again), FadeIn(r2, shift=RIGHT * .4), FadeIn(n2, shift=RIGHT * .4), rt=.6)
        # 9.7: the same key goes with it
        same = T("same key", 60, CRIMSON).move_to([0, -2.9, 0])
        self.go(9.65, FadeIn(same, shift=UP * .1), rt=.45)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_SavedAnswer(Scene):
    def construct(self):
        sv = server(0, .1, w=4.4, h=4.6)
        first = T("first time", 56, INK).move_to([-4.3, 2.8, 0])
        tag = key_tag("payment 1", -4.3, 1.2, w=3.85)
        cn = coin(-4.3, -1.0)
        money = T("money", 48, INK).move_to([-4.3, -2.15, 0])
        self.go(.1, FadeIn(sv), FadeIn(first), FadeIn(tag), FadeIn(cn), FadeIn(money), rt=.6)
        # .9: the server sees a key
        self.go(.9, tag.animate.move_to([0, 1.05, 0]), rt=.7)
        # 2.4: it processes the payment
        done = T("processed", 52, TEAL).move_to([0, -3.0, 0])
        self.go(2.4, cn.animate.move_to([0, -.1, 0]), FadeOut(money), FadeIn(done), rt=.7)
        # 3.8: and saves the answer
        ans = note_card("saved answer", 4.3, 1.2, w=3.6, h=1.6, color=TEAL)
        self.go(3.8, FadeIn(ans, shift=RIGHT * .5), rt=.6)
        # 5.8: when the same key comes back
        again = T("same key again", 54, INK).move_to([-4.0, 2.8, 0])
        tag2 = key_tag("payment 1", -4.3, 1.2, w=3.85)
        cn2 = coin(-4.3, -1.0)
        self.go(5.85, FadeOut(first), FadeOut(done), FadeIn(again), FadeIn(tag2), FadeIn(cn2), rt=.5)
        # 7.4: it doesn't take the money again
        stays = T("no second charge", 50, CRIMSON).move_to([-3.85, -2.8, 0])
        self.go(7.4, FadeIn(stays, shift=UP * .1), rt=.45)
        # 9.1: it sends back the answer it already has (the one card moves; the frame recentres around it)
        self.go(8.6, FadeOut(tag2), rt=.3)
        shift = RIGHT * 2.0
        sent = T("sent back", 50, TEAL).move_to([-2.35, -.05, 0])
        self.go(9.0, ans.animate.move_to([-2.3, 1.2, 0]), *[m.animate.shift(shift) for m in (sv, tag, cn, cn2, again, stays)],
                FadeIn(sent), rt=.65)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B07")
class B07_Mismatch(Scene):
    def construct(self):
        sv = server(4.5, .2, w=3.2, h=4.6)
        a = note_card("amount A", -4.65, 1.7, w=3.0, h=1.3)
        ta = key_tag("payment 1", -.8, 1.7, w=4.0)
        self.go(.1, FadeIn(sv), FadeIn(a), FadeIn(ta), rt=.6)
        # 1.7: a different amount
        b = note_card("amount B", -4.65, -.5, w=3.0, h=1.3)
        tb = key_tag("payment 1", -.8, -.5, w=4.0)
        self.go(1.6, FadeIn(b, shift=UP * .2), FadeIn(tb, shift=UP * .2), rt=.5)
        # 2.9: the server doesn't guess
        guess = T("does not guess", 54, INK).move_to([-2.5, 3.0, 0])
        self.go(2.9, FadeIn(guess), rt=.4)
        # 4.7: it returns an error
        err = note_card("error", -2.5, -.5, w=3.6, h=1.5, color=CRIMSON, size=70, ink=CRIMSON)
        self.go(4.6, FadeOut(b), FadeOut(tb), FadeIn(err, shift=LEFT * 1.2), rt=.6)
        # 5.5: because one key should mean one payment
        why = T("one key means one payment", 64, INK).move_to([0, -2.85, 0])
        self.go(5.8, FadeIn(why, shift=UP * .1), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_Providers(Scene):
    def construct(self):
        xs = [-4.65, -1.55, 1.55, 4.65]
        cards = [box(2.85, 4.0, x, .15) for x in xs]
        names = [T(n, 58, INK).move_to([x, 1.5, 0]) for n, x in zip(["Stripe", "PayPal", "Square", "Adyen"], xs)]
        self.go(.05, *[FadeIn(c) for c in cards], FadeIn(names[0]), rt=.45)
        self.go(.62, FadeIn(names[1]), rt=.3)
        self.go(1.6, FadeIn(names[2]), rt=.3)
        self.go(2.0, FadeIn(names[3]), rt=.3)
        # 2.8: all use this idea
        keys = [key_glyph(x, .45, TEAL, 1.25) for x in xs]
        head = T("same idea", 62, INK).move_to([0, 2.88, 0])
        self.go(2.8, FadeIn(head), *[FadeIn(k) for k in keys], rt=.5)
        # 4.0: but their rules differ
        head2 = T("rules differ", 62, INK).move_to([0, 2.88, 0])
        self.go(4.1, FadeOut(head), FadeIn(head2), rt=.4)
        # 5.7: how long they remember a key
        head3 = T("how long is a key kept?", 62, INK).move_to([0, 2.88, 0])
        self.go(5.7, FadeOut(head2), FadeIn(head3), rt=.4)
        def life(i, top, bottom):
            return VGroup(T(top, 54, TEAL, max_w=2.55).move_to([xs[i], -.5, 0]),
                          T(bottom, 48, TEAL, max_w=2.55).move_to([xs[i], -1.25, 0]))
        # 9.9: Stripe, at least 24 hours
        self.go(9.7, FadeIn(life(0, "24 hours", "or more"), shift=UP * .1), rt=.45)
        # 12.3: Adyen, 7 to 14 days
        self.go(12.4, FadeIn(life(3, "7 to 14", "days"), shift=UP * .1), rt=.45)
        # 15.3: PayPal, up to 45 days
        self.go(15.4, FadeIn(life(1, "up to 45", "days"), shift=UP * .1),
                FadeIn(T("not listed", 48, MUTED, max_w=2.55).move_to([xs[2], -.75, 0])), rt=.45)
        # 18.4: a draft internet standard
        page = box(8.6, 1.05, -.9, -2.7, sw=9)
        std = T("internet standard", 54, INK).move_to([-.9, -2.7, 0])
        stamp = note_card("draft", 4.8, -2.7, w=2.2, h=1.05, color=CRIMSON, size=60, ink=CRIMSON)
        self.go(18.5, FadeIn(page), FadeIn(std), FadeIn(stamp, scale=1.3), rt=.6)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_Calendar(Scene):
    def construct(self):
        cal = box(6.0, 4.1, -3.2, -.1, sw=10)
        head = Line([-6.2, 1.1, 0], [-.2, 1.1, 0], stroke_color=BORDER, stroke_width=10)
        rings = VGroup(*[Line([x, 2.15, 0], [x, 1.7, 0], stroke_color=BORDER, stroke_width=16) for x in (-4.9, -1.5)])
        days = VGroup(*[box(.72, .6, -5.5 + .92 * i, .45 - .8 * j, sw=6, r=.1) for j in range(2) for i in range(6)])
        tag = key_tag("a key", -3.2, -1.35, w=3.0)
        sv = box(5.2, 2.3, 3.7, -2.05, sw=10)
        name = T("server", 46, MUTED).move_to([3.7, -1.35, 0])
        self.go(.1, FadeIn(cal), FadeIn(head), FadeIn(rings), FadeIn(days), FadeIn(tag), FadeIn(sv), FadeIn(name), rt=.6)
        # 1.4: not forever
        nf = T("not forever", 62, INK).move_to([-3.2, 2.95, 0])
        self.go(1.2, FadeIn(nf), rt=.4)
        # 2.5: a retry is only safe while remembered
        safe = T("safe only while remembered", 50, INK, max_w=6.0).move_to([-3.2, -2.75, 0])
        self.go(3.3, FadeIn(safe, shift=UP * .1), rt=.5)
        self.go(4.3, tag.animate.fade(.8), rt=.7)
        # 6.2: if your second tap creates a new key
        btn = pay_button(3.7, 2.35, w=2.4, h=1.15)
        self.go(6.2, FadeIn(btn), rt=.35)
        self.go(6.65, Indicate(btn, color=TEAL, scale_factor=1.15), rt=.6)
        new = key_tag("new key", 3.7, .35, w=3.8, color=CRIMSON)
        self.go(7.55, FadeIn(new, shift=DOWN * .3), rt=.45)
        # 8.5: the server sees a brand new payment
        pay = T("new payment", 66, INK).move_to([3.7, -2.4, 0])
        self.go(8.3, FadeIn(pay), rt=.5)
        self.finish()
