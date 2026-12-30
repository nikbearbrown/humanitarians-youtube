"""Manim scenes for "How Does My Phone Authenticator Make a New Code Every 30 Seconds?" (Keya G.), 16:9.

One scene per Manim beat in beat_sheet.json:
B02_Hook           GitHub login on a laptop asks for one more thing; the phone's six boxes refill every 30 seconds, also in airplane mode
B04_TheQRCode      a drawn QR-style icon holds a key; the key is saved by the phone; the website keeps the same secret
B05_TheClock       a clock cut into equal slots; TOTP; each new step changes the code
B06_SecretPlusTime phone and website each mix the same secret with the same time step into the same six boxes
B07_NoInternet     an airplane-mode phone keeps making codes with the line to the cloud cut; Google and Microsoft say so
B08_ASlack         a code travels to a site and arrives one step later; at most one step back is accepted
B09_WhenItGoesWrong two clocks match, then the phone's slips one step and the codes no longer match
B10_CodesOrATap    a notification needs the cloud; the six boxes do not

Simple drawn shapes only: no company logos, no screenshots of real apps or websites, no real codes, secrets or QR codes.
Code boxes hold "#" marks and never digits. The QR icon is three finder squares and a few blocks and cannot be scanned.
Company and product names are plain text. No person icons. Every card appears together with its text. Scene length
comes from actual_duration_s in beat_sheet.json. The go() times follow word timings measured from each beat's
narration (faster-whisper, _preview/_work/words.json), and no animation runs across a beat's 50% or 85% frame.
"""
import json
from pathlib import Path

import numpy as np
from manim import *


HERE = Path(__file__).resolve().parent
DUR = {"B02": 18.11, "B04": 13.35, "B05": 11.61, "B06": 13.08, "B07": 12.82, "B08": 12.05, "B09": 9.13, "B10": 11.69}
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


def check_mark(x, y, s=.4, color=TEAL, w=12):
    return VMobject(stroke_color=color, stroke_width=w).set_points_as_corners(
        [[x - s, y, 0], [x - s * .3, y - s * .75, 0], [x + s, y + s * .8, 0]])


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


def card(label, x, y, w=3.4, h=1.0, color=None, size=44, ink=INK):
    """A box and its text: one group, so the two always appear at the same moment."""
    return VGroup(box(w, h, x, y, color=color or BORDER, sw=8), T(label, size, ink, max_w=w - .4).move_to([x, y, 0]))


def phone(x, y, w=2.5, h=4.6, color=BORDER):
    body = box(w, h, x, y, color=color, r=.35, sw=10)
    ear = Line([x - .35, y + h / 2 - .32, 0], [x + .35, y + h / 2 - .32, 0], stroke_color=color, stroke_width=9)
    return VGroup(body, ear)


def laptop(cx, cy, w, h, label, size=44):
    """Screen with its title and a base line: one group."""
    screen = box(w, h, cx, cy, sw=8, r=.2)
    title = T(label, size, INK, max_w=w - .5).move_to([cx, cy + h / 2 - .42, 0])
    base = Line([cx - w / 2 - .1, cy - h / 2 - .22, 0], [cx + w / 2 + .1, cy - h / 2 - .22, 0],
                stroke_color=BORDER, stroke_width=11)
    return VGroup(screen, title, base)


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


def key_icon(cx, cy, s=1.0, color=INK):
    """A plain key: a ring, a shaft and two teeth. No characters on it."""
    ring = Circle(radius=.28 * s, stroke_color=color, stroke_width=9, fill_color=PAPER, fill_opacity=1).move_to(
        [cx - .5 * s, cy, 0])
    shaft = Line([cx - .22 * s, cy, 0], [cx + .6 * s, cy, 0], stroke_color=color, stroke_width=9)
    t1 = Line([cx + .3 * s, cy, 0], [cx + .3 * s, cy - .3 * s, 0], stroke_color=color, stroke_width=9)
    t2 = Line([cx + .58 * s, cy, 0], [cx + .58 * s, cy - .22 * s, 0], stroke_color=color, stroke_width=9)
    return VGroup(ring, shaft, t1, t2)


def qr_icon(cx, cy, s=2.2):
    """A QR-STYLE drawing, not a QR code: three corner squares and five loose blocks on a 5-by-5 grid with no
    timing pattern, no fourth finder and no quiet zone. Nothing can scan it."""
    u = s / 5
    frame = box(s, s, cx, cy, sw=8, r=.12)
    parts = [frame]

    def finder(gx, gy):
        x0, y0 = cx - s / 2 + u * gx, cy + s / 2 - u * gy
        outer = Square(side_length=u * 1.7, stroke_color=INK, stroke_width=8, fill_color=PAPER, fill_opacity=1)
        outer.move_to([x0 + u * .95, y0 - u * .95, 0])
        inner = Square(side_length=u * .7, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(outer.get_center())
        return [outer, inner]

    for gx, gy in ((.2, .2), (3.1, .2), (.2, 3.1)):
        parts += finder(gx, gy)
    for gx, gy in ((2.2, 2.3), (3.0, 3.0), (3.9, 3.7), (2.3, 3.6), (3.6, 2.4)):
        parts.append(Square(side_length=u * .55, stroke_width=0, fill_color=INK, fill_opacity=1).move_to(
            [cx - s / 2 + u * (gx + .3), cy + s / 2 - u * (gy + .3), 0]))
    return VGroup(*parts)


def plane_icon(cx, cy, s=1.0, color=INK):
    pts = [(1.0, 0), (.6, .12), (.15, .12), (-.35, .7), (-.55, .7), (-.35, .12), (-.7, .12), (-.85, .35), (-1.0, .35),
           (-.9, 0), (-1.0, -.35), (-.85, -.35), (-.7, -.12), (-.35, -.12), (-.55, -.7), (-.35, -.7), (.15, -.12),
           (.6, -.12)]
    return Polygon(*[[cx + a * s * .5, cy + b * s * .5, 0] for a, b in pts], stroke_color=color, stroke_width=3,
                   fill_color=color, fill_opacity=1)


def clock_slots(cx, cy, ro, ri, lit=0, n=12):
    """A clock cut into n equal slots. Each slot is a solid, lightly filled wedge; `lit` is teal."""
    step = TAU / n
    out = []
    for k in range(n):
        sec = AnnularSector(inner_radius=ri, outer_radius=ro, angle=step - .07, start_angle=PI / 2 - (k + 1) * step + .035,
                            arc_center=[cx, cy, 0], stroke_color=BORDER, stroke_width=5,
                            fill_color=TEAL if k == lit else PALE, fill_opacity=1 if k == lit else .22)
        out.append(sec)
    return VGroup(*out)


def light_slot(slots, new, old=None):
    anims = []
    if old is not None:
        anims.append(slots[old].animate.set_fill(PALE, .22).set_stroke(BORDER))
    anims.append(slots[new].animate.set_fill(TEAL, 1).set_stroke(TEAL))
    return anims


def code_row(cx, cy, scale=1.0, pattern=(1, 0, 1, 1, 0, 1)):
    """Six boxes, each holding a '#' mark (never a digit). `pattern` shades some boxes."""
    cw, ch, gap = .58 * scale, .8 * scale, .11 * scale
    total = 6 * cw + 5 * gap
    cells = []
    for i in range(6):
        x = cx - total / 2 + cw / 2 + i * (cw + gap)
        on = bool(pattern[i])
        b = box(cw, ch, x, cy, color=TEAL if on else BORDER, sw=7, r=.1, fill=TEAL if on else PAPER, op=.22 if on else 1)
        cells.append(VGroup(b, T("#", max(MIN_FS, int(46 * scale)), INK).move_to([x, cy, 0])))
    return VGroup(*cells)


def repattern(row, pattern):
    anims = []
    for cell, on in zip(row, pattern):
        anims.append(cell[0].animate.set_fill(TEAL if on else PAPER, .22 if on else 1).set_stroke(TEAL if on else BORDER))
    return anims


def code_chip(cx, cy, w=2.7, h=.85, size=40):
    """One box holding six '#' marks, for a code that moves."""
    return VGroup(box(w, h, cx, cy, color=TEAL, sw=8, fill=TEAL, op=.15), T("# # # # # #", size, INK).move_to([cx, cy, 0]))


def dashed(p0, p1, color=BORDER, sw=9, n=7):
    return DashedLine(p0, p1, dash_length=.22, stroke_color=color, stroke_width=sw)


P1 = (1, 0, 1, 1, 0, 1)
P2 = (0, 1, 1, 0, 1, 0)
P3 = (1, 1, 0, 0, 1, 1)


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        LX, PX = -3.8, 4.1
        lap = laptop(LX, .55, 4.6, 4.5, "GitHub")
        exp = T("my experience", 44, MUTED).move_to([0, -3.1, 0])
        self.go(.5, FadeIn(lap), FadeIn(exp), rt=.5)
        # 2.74: my password
        pw = card("password", LX, 1.35, w=3.9, h=.85)
        self.go(2.5, FadeIn(pw), rt=.4)
        # 5.1: a new browser
        nb = card("new browser", LX, -.95, w=3.1, h=.7, color=TEAL, size=40)
        self.go(5.0, FadeIn(nb), rt=.4)
        # 6.6: one more thing
        om = card("one more thing", LX, .25, w=3.9, h=.85)
        self.go(6.5, FadeIn(om), rt=.4)
        # 7.9: a six-digit code from my phone
        ph = phone(PX, .4, w=4.4, h=5.0)
        rb = Circle(radius=.5, stroke_color=BORDER, stroke_width=9, fill_color=PAPER, fill_opacity=1).move_to([PX, 1.75, 0])
        row = code_row(PX, .45, 1.0, P1)
        self.go(7.8, FadeIn(ph), FadeIn(rb), FadeIn(row), rt=.5)
        # 10.46: the code changes every 30 seconds
        lab = T("every 30 seconds", 44, TEAL).move_to([PX, -.75, 0])
        arc1 = Arc(radius=.5, start_angle=PI / 2, angle=-TAU * .999, arc_center=[PX, 1.75, 0], stroke_color=TEAL, stroke_width=12)
        self.go(10.4, FadeIn(lab), Create(arc1, rate_func=linear), rt=1.6)
        self.go(12.1, *repattern(row, P2), FadeOut(arc1), rt=.3)
        # 14.0: airplane mode
        pl = plane_icon(PX + 1.3, 1.75, 1.0)
        self.go(13.7, FadeIn(pl, shift=DOWN * .2), rt=.4)
        # 15.0: the codes kept changing
        arc2 = Arc(radius=.5, start_angle=PI / 2, angle=-TAU * .999, arc_center=[PX, 1.75, 0], stroke_color=TEAL, stroke_width=12)
        self.go(14.2, Create(arc2, rate_func=linear), rt=1.1)
        self.go(15.6, *repattern(row, P3), FadeOut(arc2), rt=.3)
        # 17.0: so where do they come from?
        q = T("where do they come from?", 56, CRIMSON, max_w=7.5).move_to([0, -3.0, 0])
        self.go(16.4, FadeOut(exp), rt=.3)
        self.go(16.9, FadeIn(q, shift=UP * .1), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_TheQRCode(Scene):
    def construct(self):
        LX, PX = -3.8, 4.3
        lap = laptop(LX, .7, 4.7, 4.8, "GitHub")
        self.go(.8, FadeIn(lap), rt=.5)
        # 1.98: a QR code
        qr = qr_icon(-4.95, .55, 2.0)
        self.go(1.9, FadeIn(qr), rt=.4)
        # 4.94: a secret key
        key = key_icon(-2.75, .85, 1.0)
        kcap = T("secret key", 36, MUTED).move_to([-2.75, .1, 0])
        self.go(4.8, FadeIn(VGroup(key, kcap), shift=LEFT * .1), rt=.4)
        # 6.2: my authenticator app
        ph = phone(PX, .6, w=3.9, h=5.4)
        app = card("authenticator\napp", PX, 1.55, w=3.1, h=1.4, size=40)
        arrow = Arrow([-1.2, 1.9, 0], [2.2, 1.9, 0], buff=0, stroke_width=9, color=INK, max_tip_length_to_length_ratio=.18)
        self.go(6.05, FadeIn(VGroup(ph, app)), GrowArrow(arrow), rt=.5)
        # 7.28: saves it
        moved = key.copy()
        self.go(7.2, moved.animate.move_to([PX, -.1, 0]), rt=1.0)
        saved = T("saved", 40, TEAL).move_to([PX, -1.0, 0])
        self.go(8.2, FadeIn(saved), rt=.25)
        # 8.56: the website keeps the same secret
        same = card("the same\nsecret", .55, -.45, w=3.0, h=1.3, color=TEAL, size=40)
        site = T("the website", 40, MUTED).move_to([LX, -2.75, 0])
        self.go(8.55, FadeIn(same), FadeIn(site), rt=.4)
        # 11.0: that one scan
        one = card("one scan", .55, 2.9, w=2.6, h=.85, color=CRIMSON, size=42)
        self.go(10.95, FadeIn(one, scale=.9), rt=.3)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_TheClock(Scene):
    def construct(self):
        CX, CY = -3.7, .3
        slots = clock_slots(CX, CY, 2.6, 1.5, lit=0)
        hub = T("30\nseconds", 52, INK).move_to([CX, CY, 0])
        self.go(.3, FadeIn(slots), FadeIn(hub), rt=.5)
        # 1.7: TOTP
        totp = T("TOTP", 120, INK).move_to([3.6, 2.45, 0])
        self.go(1.6, FadeIn(totp, shift=UP * .1), rt=.4)
        # 3.4: a time-based one-time password
        words = T("time-based\none-time password", 50, MUTED).move_to([3.6, 1.0, 0])
        self.go(3.4, FadeIn(words), rt=.4)
        # 5.9: it cuts time into steps; every step has its own code
        crd = VGroup(box(5.4, 1.5, 3.6, -1.15, sw=8), code_row(3.6, -1.15, .9, P1))
        self.go(5.95, FadeIn(crd), rt=.4)
        self.go(6.95, *light_slot(slots, 1, 0), *repattern(crd[1], P2), rt=.4)
        # 7.9: 30 seconds by default
        tag = card("30 seconds by default", 3.6, -2.95, w=5.4, h=.9, size=42)
        self.go(8.0, FadeIn(tag), rt=.4)
        # 9.8: every new step gives a new code
        self.go(10.0, *light_slot(slots, 2, 1), *repattern(crd[1], P3), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_SecretPlusTime(Scene):
    def row(self, cy, title):
        pan = box(12.5, 2.7, 0, cy, sw=8, r=.28)
        ttl = T(title, 42, INK).move_to([0, 0, 0])
        ttl.move_to([-6.25 + .35 + ttl.width / 2, cy + 1.35 - .42, 0])
        return VGroup(pan, ttl)

    def items(self, cy):
        y = cy - .15
        key = VGroup(key_icon(-5.0, y + .1, .95), T("secret", 34, MUTED).move_to([-5.0, y - .6, 0]))
        plus = T("+", 56, INK).move_to([-4.0, y + .05, 0])
        clk = VGroup(clock_slots(-2.9, y + .05, .55, .3, lit=3, n=8), T("time step", 34, MUTED).move_to([-2.9, y - .85, 0]))
        a1 = Arrow([-2.15, y + .05, 0], [-1.0, y + .05, 0], buff=0, stroke_width=8, color=INK, max_tip_length_to_length_ratio=.35)
        mix = card("mix", 0, y + .05, w=1.6, h=1.0, size=44)
        a2 = Arrow([.95, y + .05, 0], [1.85, y + .05, 0], buff=0, stroke_width=8, color=INK, max_tip_length_to_length_ratio=.35)
        row = code_row(4.0, y + .05, 1.0, P1)
        return key, plus, clk, a1, mix, a2, row

    def construct(self):
        top, bot = 2.0, -2.0
        pt, pb = self.row(top, "my phone"), self.row(bot, "the website")
        # alone on screen until the website arrives: a taller panel, items lower, so the frame is full
        tall = box(12.5, 4.4, 0, 1.15, sw=8, r=.28)
        short = pt[0].copy()
        pt[0].become(tall)
        self.go(.3, FadeIn(pt), rt=.5)
        k1, p1, c1, a1, m1, a2, r1 = self.items(top)
        mine = VGroup(k1, p1, c1, a1, m1, a2, r1)
        mine.shift(DOWN * 1.0)
        # 1.26: mixes the secret
        self.go(1.2, FadeIn(k1), rt=.4)
        # 2.4: with the current time step
        self.go(2.4, FadeIn(p1), FadeIn(c1), rt=.4)
        # 3.4: mixes -> the result
        self.go(3.5, GrowArrow(a1), FadeIn(m1), rt=.4)
        # 5.08: six digits
        self.go(4.95, GrowArrow(a2), FadeIn(r1), rt=.45)
        k2, p2, c2, b1, m2, b2, r2 = self.items(bot)
        # 6.64: the website does the same calculation on its side
        self.go(6.65, Transform(pt[0], short), mine.animate.shift(UP * 1.0), FadeIn(pb), FadeIn(k2), FadeIn(p2), FadeIn(c2), FadeIn(b1), FadeIn(m2), FadeIn(b2), FadeIn(r2), rt=.5)
        # 9.92: same secret
        self.go(9.95, k1[0].animate.set_color(TEAL), k2[0].animate.set_color(TEAL), rt=.3)
        # 11.24: same time step
        self.go(11.2, *light_slot(c1[0], 5, 3), *light_slot(c2[0], 5, 3), rt=.3)
        # 12.2: same code
        same = VGroup(card("same code", 0, 0, w=3.3, h=.8, color=TEAL, size=42), check_mark(2.35, 0, .28))
        self.go(12.2, FadeIn(same), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B07")
class B07_NoInternet(Scene):
    def construct(self):
        PX = -4.1
        ph = phone(PX, .9, w=4.4, h=4.4)
        pl = plane_icon(PX, 2.15, .95)
        row = code_row(PX, .65, 1.0, P1)
        self.go(.2, FadeIn(VGroup(ph, pl, row)), rt=.5)
        # 1.56: the internet
        cl = cloud(4.1, 1.6, 3.6)
        d1 = dashed([-1.75, .9, 0], [-.35, 1.0, 0])
        d2 = dashed([.75, 1.1, 0], [2.4, 1.2, 0])
        x = cross_mark(.2, 1.05, .28)
        nip = card("no internet", .2, 2.75, w=3.0, h=.85, size=42)
        self.go(1.1, FadeIn(cl), FadeIn(d1), FadeIn(d2), FadeIn(x), FadeIn(nip), rt=.5)
        # 2.7: Google says ... without an internet connection or mobile service
        g = card("Google says\ncodes work without internet", -3.3, -2.45, w=6.1, h=1.55, size=38)
        self.go(2.6, FadeIn(g), rt=.4)
        self.go(4.6, *repattern(row, P2), rt=.3)
        self.go(7.0, *repattern(row, P3), rt=.3)
        # 9.46: and Microsoft says
        m = card("Microsoft says\ncodes need no internet", 3.3, -2.45, w=6.1, h=1.55, size=38)
        self.go(9.4, FadeIn(m), rt=.4)
        self.go(11.1, *repattern(row, P1), rt=.3)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_ASlack(Scene):
    def construct(self):
        xs = [-5.0, -3.0, -1.0, 1.0, 3.0, 5.0]
        slots = VGroup(*[box(1.85, .8, x, 2.6, color=BORDER, sw=6, r=.12, fill=PALE, op=.22) for x in xs])
        lab = T("each slot is 30 seconds", 40, MUTED).move_to([-3.9, 1.6, 0])
        self.go(.1, FadeIn(slots), FadeIn(lab), rt=.5)
        self.go(.65, slots[2].animate.set_fill(TEAL, 1).set_stroke(TEAL), rt=.3)
        # 2.1: my code
        ph = VGroup(phone(-4.8, -.8, w=3.0, h=3.4), T("my phone", 36, MUTED).move_to([-4.8, .1, 0]))
        chip = code_chip(-4.8, -.9)
        self.go(1.5, FadeIn(VGroup(ph, chip)), rt=.4)
        # 3.0: on its way
        line = Line([-3.15, -.9, 0], [2.65, -.9, 0], stroke_color=BORDER, stroke_width=8)
        way = T("on its way", 40, MUTED).move_to([-.25, -1.7, 0])
        self.go(2.7, FadeIn(line), FadeIn(way), rt=.4)
        # 3.5: to the site
        lap = laptop(4.35, -.9, 3.5, 2.6, "a site", 42)
        self.go(3.2, FadeIn(lap), rt=.4)
        # 4.2: the 30 seconds run out while the code is still travelling
        self.sched(3.7, [(0, AnimationGroup(chip.animate.move_to([4.35, -1.15, 0]), run_time=1.8)),
                         (.5, AnimationGroup(slots[2].animate.set_fill(PALE, .5).set_stroke(TEAL),
                                             slots[3].animate.set_fill(TEAL, 1).set_stroke(TEAL), run_time=.3))])
        # 6.1: at most one time step
        tag = card("at most one step", 3.2, 1.5, w=4.4, h=.8, color=CRIMSON, size=42)
        self.go(6.15, FadeIn(tag), rt=.4)
        # 9.0: a site may still accept a code from just before
        ok = VGroup(card("may accept it", 4.45, -3.1, w=3.0, h=.8, color=TEAL, size=40), check_mark(2.45, -3.1, .25))
        self.go(9.0, FadeIn(ok), rt=.4)
        # 10.5: two steps back is turned away
        old = code_chip(-4.4, -3.1, w=2.6, h=.8, size=38)
        oldx = cross_mark(-2.55, -3.1, .26, color=INK, w=9)
        olds = T("two steps back", 40, MUTED).move_to([-.55, -3.1, 0])
        self.go(10.5, FadeIn(VGroup(old, oldx, olds)), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_WhenItGoesWrong(Scene):
    def construct(self):
        LX, RX = -4.0, 3.95
        ph = VGroup(phone(LX, .7, w=4.4, h=5.0))
        pclk = clock_slots(LX, 1.8, .85, .5, lit=3, n=8)
        prow = code_row(LX, -.15, 1.0, P1)
        pcap = T("my phone", 38, MUTED).move_to([LX, -1.15, 0])
        pg = VGroup(ph, pclk, prow, pcap).shift(UP * .18)
        lap = laptop(RX, .7, 4.3, 4.6, "the website", 40)
        wclk = clock_slots(RX, 1.12, .85, .5, lit=3, n=8)
        wrow = code_row(RX, -.35, 1.0, P1)
        wg = VGroup(lap, wclk, wrow).shift(UP * .18)
        self.go(.2, FadeIn(pg), FadeIn(wg), rt=.5)
        eq = T("=", 110, TEAL).move_to([0, .93, 0])
        self.go(1.0, FadeIn(eq), rt=.3)
        # 2.3: Google says
        g = card("Google says the codes depend on the\ncorrect time on an Android phone", 0, -2.8, w=12.0, h=1.5, size=36)
        self.go(2.3, FadeIn(g), rt=.4)
        # 6.4: if that time is wrong
        nx = cross_mark(0, .93, .45)
        self.go(6.3, *light_slot(pclk, 4, 3), *repattern(prow, P2), FadeOut(eq), FadeIn(nx), rt=.45)
        # 7.84: the codes might not work
        mnw = card("might not work", 0, -.37, w=3.1, h=.85, size=40)
        self.go(7.85, FadeIn(mnw), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B10")
class B10_CodesOrATap(Scene):
    def construct(self):
        LX, RX = -3.3, 3.3
        lph = VGroup(phone(LX, -.4, w=3.4, h=2.7), T("my phone", 34, MUTED).move_to([LX, .25, 0]))
        lcl = cloud(LX, 2.55, 2.4)
        self.go(.3, FadeIn(VGroup(lph, lcl)), rt=.5)
        # 2.0: a sign-in notification
        note = card("notification", LX, -.7, w=2.8, h=.85, size=38)
        down = Arrow([LX + .5, 1.95, 0], [LX + .5, 1.05, 0], buff=0, stroke_width=8, color=INK, max_tip_length_to_length_ratio=.4)
        self.go(2.2, FadeIn(note), GrowArrow(down), rt=.4)
        # 3.56: that you respond to
        up = Arrow([LX - .5, 1.05, 0], [LX - .5, 1.95, 0], buff=0, stroke_width=8, color=TEAL, max_tip_length_to_length_ratio=.4)
        self.go(3.5, GrowArrow(up), rt=.4)
        # 5.0: that's different
        div = Line([0, -3.3, 0], [0, 3.3, 0], stroke_color=PALE, stroke_width=6)
        rph = VGroup(phone(RX, -.4, w=3.6, h=2.7), T("my phone", 34, MUTED).move_to([RX, .25, 0]))
        rrow = code_row(RX, -.7, .85, P1)
        rcl = cloud(RX, 2.55, 2.4)
        d1 = dashed([RX, 1.08, 0], [RX, 1.2, 0], sw=8)
        d2 = dashed([RX, 1.74, 0], [RX, 1.86, 0], sw=8)
        cut = cross_mark(RX, 1.47, .14, w=9)
        self.go(4.85, FadeIn(div), FadeIn(VGroup(rph, rrow)), FadeIn(rcl), FadeIn(d1), FadeIn(d2), FadeIn(cut), rt=.8)
        # 6.82: Microsoft says those notifications need the internet
        ml = card("Microsoft says\na response needs the internet", LX, -2.85, w=5.8, h=1.3, size=34)
        self.go(6.75, FadeIn(ml), rt=.4)
        self.go(7.6, *repattern(rrow, P2), rt=.3)
        # 9.98: the six-digit codes don't
        mr = card("the codes don't\nneed the internet", RX, -2.85, w=5.8, h=1.3, color=TEAL, size=34)
        self.go(10.05, FadeIn(mr), rt=.4)
        self.go(10.8, *repattern(rrow, P3), rt=.3)
        self.finish()
