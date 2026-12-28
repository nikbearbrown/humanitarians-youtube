"""Manim scenes for "What Happens When You Tap Pay Twice?" (Keya G.), 9:16 portrait (native stacked layouts, not a
crop). Same beats, cues and rules as ../scenes.py.

Simple drawn shapes only: no logos, app screenshots or look-alikes, and nothing from the MBTA. Company names are plain
text. No person icons. The only figures are the key lifetimes in B08. Portrait text is set directly with a 40 pt floor,
and every line sits above 86 percent of the frame height.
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
def box(w, h, x, y, color=BORDER, sw=7, r=.18, fill=PAPER, op=1):
    return RoundedRectangle(width=w, height=h, corner_radius=min(r, h / 2 - .01, w / 2 - .01), stroke_color=color,
                            stroke_width=sw, fill_color=fill, fill_opacity=op).move_to([x, y, 0])


def phone(x, y, w=1.4, h=2.4):
    body = box(w, h, x, y, r=.22, sw=8)
    ear = Line([x - .2, y + h / 2 - .2, 0], [x + .2, y + h / 2 - .2, 0], stroke_color=BORDER, stroke_width=7)
    return VGroup(body, ear)


def pay_button(x, y, w=1.15, h=.62):
    return VGroup(box(w, h, x, y, color=TEAL, sw=7, r=.2), T("Pay", 46, TEAL).move_to([x, y, 0]))


def key_glyph(x, y, color=TEAL, s=1.0):
    ring = Circle(radius=.16 * s, stroke_color=color, stroke_width=7).move_to([x - .26 * s, y, 0])
    parts = [Line([x - .1 * s, y, 0], [x + .4 * s, y, 0], stroke_color=color, stroke_width=7)]
    parts += [Line([x + d * s, y, 0], [x + d * s, y - .15 * s, 0], stroke_color=color, stroke_width=7)
              for d in (.24, .4)]
    return VGroup(ring, *parts)


def key_tag(label, x, y, w=3.55, color=TEAL, h=.85):
    return VGroup(box(w, h, x, y, color=color, sw=7, r=.4), key_glyph(x - w / 2 + .48, y, color, .9),
                  T(label, 44, INK, max_w=w - 1.2).move_to([x + .46, y, 0]))


def note_card(label, x, y, w=3.4, h=.9, color=None, size=50, ink=INK):
    return VGroup(box(w, h, x, y, color=color or BORDER, sw=7), T(label, size, ink, max_w=w - .25).move_to([x, y, 0]))


def coin(x, y):
    return VGroup(Circle(radius=.4, stroke_color=TEAL, stroke_width=8).move_to([x, y, 0]),
                  Circle(radius=.21, stroke_color=TEAL, stroke_width=5).move_to([x, y, 0]))


def vdashed(y0, y1, x=0):
    return DashedLine([x, y0, 0], [x, y1, 0], dash_length=.14, stroke_color=BORDER, stroke_width=9)


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        title = T("Green Line\nin Boston", 56, INK).move_to([0, 2.7, 0])
        me = T("my experience", 42, MUTED).move_to([0, -2.65, 0])
        ph = phone(-1.15, .9, h=1.8)
        reader = VGroup(box(1.4, 1.6, 1.15, 1.0, sw=8),
                        Circle(radius=.4, stroke_color=BORDER, stroke_width=8).move_to([1.15, 1.15, 0]),
                        Line([1.15, .2, 0], [1.15, -.1, 0], stroke_color=BORDER, stroke_width=16))
        self.go(.1, FadeIn(title), FadeIn(me), FadeIn(ph), FadeIn(reader), rt=.6)
        self.go(1.9, ph.animate.shift(RIGHT * .9), rt=.5)
        self.go(2.8, ph.animate.shift(LEFT * .9), rt=.5)
        oops = T("by mistake", 56, CRIMSON).move_to([0, -.65, 0])
        self.go(5.0, FadeIn(oops, shift=UP * .1), rt=.4)
        self.go(6.4, ph.animate.shift(RIGHT * .9), rt=.5)
        self.go(7.2, ph.animate.shift(LEFT * .9), rt=.5)
        self.go(8.75, FadeOut(oops), rt=.4)
        once = note_card("paid once", 0, -.65, w=3.7, h=.85, color=TEAL, size=60, ink=TEAL)
        self.go(9.4, FadeIn(once, shift=UP * .1), rt=.5)
        unknown = VGroup(box(3.8, .85, 0, -1.65, sw=7), T("?", 60, INK).move_to([-1.62, -1.65, 0]),
                         T("how: unknown", 40, INK).move_to([.2, -1.65, 0]))
        self.go(11.2, FadeIn(unknown), rt=.5)
        self.go(13.2, FadeOut(title), FadeOut(ph), FadeOut(reader), FadeOut(once), FadeOut(unknown), FadeOut(me), rt=.3)
        t2 = T("online\npayments", 56, INK).move_to([0, 2.7, 0])
        ph2 = phone(-.4, .95, w=1.5, h=1.8)
        btn = pay_button(-.4, .85)
        line = vdashed(0, -.9, -.4)
        tag = key_tag("a key", .85, -.45, w=2.15, h=.75)
        sv = VGroup(box(2.6, 1.15, -.4, -1.55, sw=8), T("server", 48, INK).move_to([-.4, -1.55, 0]))
        idea = T("a clever idea", 48, MUTED).move_to([0, -2.6, 0])
        self.go(13.55, FadeIn(t2), FadeIn(ph2), FadeIn(btn), FadeIn(line), FadeIn(tag), FadeIn(sv), FadeIn(idea), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_BrokenLine(Scene):
    def construct(self):
        title = T("networks are\nunreliable", 56, INK).move_to([0, 2.7, 0])
        ph = phone(0, 1.12, w=1.4, h=1.5)
        btn = pay_button(0, 1.02)
        sv = box(3.7, .95, 0, -1.7, sw=8)
        name = T("server", 46, INK).move_to([0, -1.7, 0])
        line = vdashed(.3, -1.15)
        self.go(.1, FadeIn(title), FadeIn(ph), FadeIn(btn), FadeIn(sv), FadeIn(name), FadeIn(line), rt=.6)
        wifi = T("Wi-Fi\ndrops", 44, INK).move_to([1.1, -.42, 0])
        self.go(1.9, FadeIn(wifi), line.animate.set_opacity(.25), rt=.4)
        self.go(2.5, line.animate.set_opacity(1), rt=.3)
        frz = T("app\nfreezes", 42, INK).move_to([-1.2, -.42, 0])
        self.go(3.4, FadeIn(frz, shift=UP * .1), rt=.4)
        req = Dot([0, .3, 0], radius=.17, color=TEAL)
        self.go(5.3, FadeOut(wifi), FadeIn(req), rt=.2)
        self.go(5.55, req.animate.move_to([0, -1.12, 0]), rt=.65)
        done = T("payment done", 44, TEAL).move_to([0, -1.7, 0])
        self.go(6.25, FadeOut(req), FadeOut(name), FadeIn(done), rt=.3)
        back = Dot([0, -1.12, 0], radius=.17, color=TEAL)
        self.go(6.9, FadeIn(back), rt=.15)
        self.go(7.1, back.animate.move_to([0, -.7, 0]), rt=.4)
        gap = box(.4, .45, 0, -.42, sw=0, r=.05)
        cut = cross_mark(0, -.42, .22, CRIMSON, 10)
        none = T("no confirmation", 50, CRIMSON).move_to([0, -2.58, 0])
        self.go(7.55, FadeOut(back), FadeIn(gap), Create(cut), FadeIn(none), rt=.45)
        again = T("try\nagain?", 42, INK).move_to([1.1, -.42, 0])
        self.go(9.05, FadeIn(again), Indicate(btn, color=TEAL, scale_factor=1.18), rt=.6)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_KeyTag(Scene):
    def construct(self):
        r1 = note_card("payment request", 0, 2.02, w=3.8, size=44)
        sv = VGroup(box(3.0, 2.0, 0, -1.4, sw=8), T("server", 52, INK).move_to([0, -.9, 0]),
                    *[Line([-.9, -1.5 - .3 * i, 0], [.9, -1.5 - .3 * i, 0], stroke_color=BORDER, stroke_width=7)
                      for i in range(3)])
        self.go(.1, FadeIn(r1), FadeIn(sv), rt=.6)
        t1 = key_tag("", 0, 1.02)
        lab = T("unique key", 60, TEAL).move_to([0, 2.95, 0])
        self.go(2.6, FadeIn(t1, shift=DOWN * .2), FadeIn(lab), rt=.5)
        n1 = key_tag("payment 1", 0, 1.02)
        self.go(6.8, FadeOut(t1), FadeIn(n1), rt=.4)
        again = T("try again", 50, INK).move_to([0, .22, 0])
        r2 = note_card("payment request", 0, -.55, w=3.8, size=44)
        n2 = key_tag("payment 1", 0, -1.52)
        self.go(8.5, FadeOut(sv), FadeIn(again), FadeIn(r2), FadeIn(n2), rt=.6)
        same = T("same key", 56, CRIMSON).move_to([0, -2.47, 0])
        self.go(9.65, FadeIn(same, shift=UP * .1), rt=.45)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_SavedAnswer(Scene):
    def construct(self):
        sv = box(3.7, 2.45, 0, .32, sw=8)
        name = T("server", 46, INK).move_to([0, 1.17, 0])
        first = T("first time", 56, INK).move_to([0, 3.0, 0])
        tag = key_tag("payment 1", 0, 2.07)
        cn = coin(-1.4, -2.35)
        money = T("money", 44, INK).move_to([.1, -2.35, 0])
        self.go(.1, FadeIn(sv), FadeIn(name), FadeIn(first), FadeIn(tag), FadeIn(cn), FadeIn(money), rt=.6)
        self.go(.9, tag.animate.move_to([0, .45, 0]), rt=.7)
        done = T("processed", 52, TEAL).move_to([0, -2.4, 0])
        self.go(2.4, cn.animate.move_to([0, -.42, 0]), FadeOut(money), FadeIn(done), rt=.7)
        ans = note_card("saved answer", 0, -1.37, w=3.4, h=.7, color=TEAL, size=46)
        self.go(3.8, FadeIn(ans, shift=DOWN * .2), rt=.6)
        again = T("same key again", 52, INK).move_to([0, 3.0, 0])
        tag2 = key_tag("payment 1", 0, 2.07)
        cn2 = coin(-1.4, -2.35)
        self.go(5.85, FadeOut(first), FadeOut(done), FadeIn(again), FadeIn(tag2), FadeIn(cn2), rt=.5)
        stays = T("no second\ncharge", 42, CRIMSON).move_to([.45, -2.43, 0])
        self.go(7.4, FadeIn(stays, shift=UP * .1), rt=.45)
        # the one saved card goes back
        self.go(8.6, FadeOut(tag2), rt=.3)
        sent = T("sent back", 48, TEAL).move_to([0, -1.37, 0])
        self.go(9.0, ans.animate.move_to([0, 2.07, 0]), FadeIn(sent), rt=.65)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B07")
class B07_Mismatch(Scene):
    def construct(self):
        a = note_card("amount A", 0, 2.16, w=3.0)
        ta = key_tag("payment 1", 0, 1.12)
        sv = VGroup(box(3.0, .95, 0, -2.3, sw=8), T("server", 48, INK).move_to([0, -2.3, 0]))
        self.go(.1, FadeIn(sv), FadeIn(a), FadeIn(ta), rt=.6)
        b = note_card("amount B", 0, .02, w=3.0)
        tb = key_tag("payment 1", 0, -1.02)
        self.go(1.6, FadeIn(b, shift=UP * .2), FadeIn(tb, shift=UP * .2), rt=.5)
        guess = T("does not guess", 52, INK).move_to([0, 3.0, 0])
        self.go(2.9, FadeIn(guess), rt=.4)
        err = note_card("error", 0, -.45, w=3.2, h=1.3, color=CRIMSON, size=68, ink=CRIMSON)
        self.go(4.6, FadeOut(b), FadeOut(tb), FadeIn(err, shift=UP * .5), rt=.6)
        why = T("one key means\none payment", 52, INK).move_to([0, -2.3, 0])
        self.go(5.8, FadeOut(sv), FadeIn(why), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_Providers(Scene):
    def construct(self):
        ys = [1.25, .12, -1.01, -2.14]          # Stripe PayPal Square Adyen: one row each
        cards = [box(3.8, 1.04, 0, y, sw=6) for y in ys]
        names = [T(n, 46, INK).move_to([-.9, y, 0]) for n, y in zip(["Stripe", "PayPal", "Square", "Adyen"], ys)]
        self.go(.05, *[FadeIn(c) for c in cards], FadeIn(names[0]), rt=.45)
        self.go(.62, FadeIn(names[1]), rt=.3)
        self.go(1.6, FadeIn(names[2]), rt=.3)
        self.go(2.0, FadeIn(names[3]), rt=.3)
        keys = [key_glyph(.86, y, TEAL, 1.3) for y in ys]
        head = T("same idea", 56, INK).move_to([0, 2.7, 0])
        self.go(2.8, FadeIn(head), *[FadeIn(k) for k in keys], rt=.5)
        head2 = T("rules differ", 56, INK).move_to([0, 2.7, 0])
        self.go(4.1, FadeOut(head), FadeIn(head2), rt=.4)
        head3 = T("how long is a\nkey kept?", 50, INK).move_to([0, 2.6, 0])
        self.go(5.7, FadeOut(head2), FadeIn(head3), rt=.4)

        def life(i, top, bottom, color=TEAL):
            return VGroup(T(top, 40, color, max_w=2.0).move_to([.86, ys[i] + .23, 0]),
                          T(bottom, 40, color, max_w=2.0).move_to([.86, ys[i] - .27, 0]))
        self.go(9.7, FadeOut(keys[0]), FadeIn(life(0, "24 hours", "or more")), rt=.45)
        self.go(12.4, FadeOut(keys[3]), FadeIn(life(3, "7 to 14", "days")), rt=.45)
        self.go(15.4, FadeOut(keys[1]), FadeOut(keys[2]), FadeIn(life(1, "up to 45", "days")),
                FadeIn(life(2, "not", "listed", MUTED)), rt=.45)
        stamp = note_card("draft", -1.1, 2.65, w=1.6, h=.9, color=CRIMSON, size=54, ink=CRIMSON)
        std = T("internet\nstandard", 46, INK).move_to([.85, 2.65, 0])
        self.go(18.5, FadeOut(head3), FadeIn(std), FadeIn(stamp, scale=1.2), rt=.6)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_Calendar(Scene):
    def construct(self):
        cal = box(3.7, 2.4, 0, 1.15, sw=8)
        head = Line([-1.85, 1.8, 0], [1.85, 1.8, 0], stroke_color=BORDER, stroke_width=8)
        rings = VGroup(*[Line([x, 2.5, 0], [x, 2.18, 0], stroke_color=BORDER, stroke_width=12) for x in (-1.0, 1.0)])
        days = VGroup(*[box(.48, .48, -1.4 + .56 * i, 1.35, sw=5, r=.08) for i in range(6)])
        tag = key_tag("a key", 0, .52, w=2.6)
        sv = box(3.7, 1.36, 0, -2.16, sw=8)
        name = T("server", 42, MUTED).move_to([0, -1.84, 0])
        nf = T("not forever", 58, INK).move_to([0, 3.0, 0])
        self.go(.1, FadeIn(cal), FadeIn(head), FadeIn(rings), FadeIn(days), FadeIn(tag), FadeIn(sv), FadeIn(name), rt=.6)
        self.go(1.2, FadeIn(nf), rt=.4)
        safe = T("safe only while\nremembered", 42, INK).move_to([0, -.72, 0])
        self.go(3.3, FadeIn(safe, shift=UP * .1), rt=.5)
        self.go(4.3, tag.animate.fade(.8), rt=.7)
        btn = pay_button(0, 1.85, w=2.0, h=.9)
        self.go(6.2, FadeOut(cal), FadeOut(head), FadeOut(rings), FadeOut(days), FadeOut(tag), FadeIn(btn), rt=.35)
        self.go(6.65, Indicate(btn, color=TEAL, scale_factor=1.15), rt=.6)
        new = key_tag("new key", 0, .7, w=3.3, color=CRIMSON)
        self.go(7.55, FadeIn(new, shift=DOWN * .2), rt=.45)
        pay = T("new payment", 48, INK).move_to([0, -2.44, 0])
        self.go(8.3, FadeIn(pay), rt=.5)
        self.finish()
