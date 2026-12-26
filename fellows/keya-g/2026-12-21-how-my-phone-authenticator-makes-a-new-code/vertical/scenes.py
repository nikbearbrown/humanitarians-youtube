"""Manim scenes for "How Does My Phone Authenticator Make a New Code Every 30 Seconds?" (Keya G.), 9:16 portrait (native stacked layouts, not a crop).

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


# Portrait sync: Manim CE takes pixel dims from -r W,H but leaves frame_width at the 16:9 default.
try:
    _pw, _ph = config.pixel_width, config.pixel_height
    if _pw and _ph and abs(config.frame_width - config.frame_height * _pw / _ph) > 0.01:
        config.frame_width = config.frame_height * (_pw / _ph)
except Exception:
    pass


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

MIN_FS = 40           # portrait text floor: font sizes are set directly and never scaled
FLOOR = -2.85         # text never sits below this line (the bottom 14 percent of the frame stays empty)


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


def card(label, x, y, w=3.4, h=1.0, color=None, size=44, ink=INK):
    """A box and its text: one group, so the two always appear at the same moment."""
    return VGroup(box(w, h, x, y, color=color or BORDER, sw=8), T(label, size, ink, max_w=w - .15, line_spacing=.5).move_to([x, y, 0]))


def phone(x, y, w=2.5, h=4.6, color=BORDER, ear=True):
    body = box(w, h, x, y, color=color, r=.35 if h > 1.6 else .22, sw=10)
    if not ear:
        return VGroup(body)
    e = y + h / 2 - (.32 if h > 2.5 else .2)
    return VGroup(body, Line([x - .35, e, 0], [x + .35, e, 0], stroke_color=color, stroke_width=9))


def laptop(cx, cy, w, h, label, size=44):
    """Screen with its title and a base line: one group."""
    screen = box(w, h, cx, cy, sw=8, r=.2)
    title = T(label, size, INK, max_w=w - .5).move_to([cx, cy + h / 2 - .42, 0])
    base = Line([cx - w / 2, cy - h / 2 - .22, 0], [cx + w / 2, cy - h / 2 - .22, 0],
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
        lap = laptop(0, .7, 3.9, 5.3, "GitHub", 48)
        exp = T("my experience", 42, MUTED).move_to([0, -2.6, 0])
        self.go(.5, FadeIn(lap), FadeIn(exp), rt=.5)
        # 2.74: my password
        pw = card("password", 0, 1.8, w=3.6, h=.95, size=46)
        self.go(2.5, FadeIn(pw), rt=.4)
        # 5.1: a new browser
        nb = card("new browser", 0, .55, w=3.6, h=.9, color=TEAL, size=44)
        self.go(5.0, FadeIn(nb), rt=.4)
        # 6.6: one more thing
        om = card("one more thing", 0, -.7, w=3.6, h=.95, size=40)
        self.go(6.5, FadeIn(om), rt=.4)
        # 7.9: a six-digit code from my phone: the login screen steps aside for the phone
        self.go(7.45, FadeOut(VGroup(lap, exp, pw, nb, om)), rt=.35)
        ph = phone(0, .35, w=3.9, h=6.0)
        rb = Circle(radius=.55, stroke_color=BORDER, stroke_width=9, fill_color=PAPER, fill_opacity=1).move_to([0, 1.95, 0])
        row = code_row(0, .85, .85, P1)
        grp = VGroup(ph, rb, row)
        self.go(7.9, FadeIn(grp), rt=.5)
        # 10.46: the code changes every 30 seconds
        lab = T("every 30\nseconds", 52, TEAL, line_spacing=.6).move_to([0, -.5, 0])
        arc1 = Arc(radius=.55, start_angle=PI / 2, angle=-TAU * .999, arc_center=[0, 1.95, 0], stroke_color=TEAL, stroke_width=12)
        self.go(10.4, FadeIn(lab), Create(arc1, rate_func=linear), rt=1.6)
        self.go(12.1, *repattern(row, P2), FadeOut(arc1), rt=.3)
        # 14.0: airplane mode
        pl = plane_icon(0, -1.95, 1.0)
        self.go(13.7, FadeIn(pl, shift=DOWN * .2), rt=.4)
        # 15.0: the codes kept changing
        arc2 = Arc(radius=.55, start_angle=PI / 2, angle=-TAU * .999, arc_center=[0, 1.95, 0], stroke_color=TEAL, stroke_width=12)
        self.go(14.2, Create(arc2, rate_func=linear), rt=1.1)
        self.go(15.6, *repattern(row, P3), FadeOut(arc2), rt=.3)
        # 17.0: so where do they come from?
        q = T("where do\nthey come\nfrom?", 64, CRIMSON, max_w=3.8, line_spacing=.6).move_to([0, .2, 0])
        self.go(16.3, FadeOut(VGroup(grp, lab, pl)), rt=.4)
        self.go(16.9, FadeIn(q, shift=UP * .1), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_TheQRCode(Scene):
    def construct(self):
        lap = laptop(0, 2.05, 3.9, 2.6, "GitHub", 44)
        self.go(.8, FadeIn(lap), rt=.5)
        # 1.98: a QR code
        qr = qr_icon(-.95, 1.7, 1.4)
        self.go(1.9, FadeIn(qr), rt=.4)
        # 4.94: a secret key
        key = key_icon(1.05, 2.25, .8)
        kcap = T("secret\nkey", 40, MUTED, line_spacing=.5).move_to([1.05, 1.4, 0])
        self.go(4.8, FadeIn(VGroup(key, kcap), shift=LEFT * .1), rt=.4)
        # 6.2: my authenticator app
        ph = VGroup(phone(0, -1.8, w=3.9, h=2.2, ear=False), T("authenticator\napp", 40, INK, line_spacing=.75).move_to([0, -1.45, 0]))
        arrow = Arrow([-1.35, .4, 0], [-1.35, -.66, 0], buff=0, stroke_width=9, color=INK, max_tip_length_to_length_ratio=.25)
        self.go(6.05, FadeIn(ph), GrowArrow(arrow), rt=.5)
        # 7.28: saves it
        moved = key.copy()
        self.go(7.2, moved.animate.scale(.9).move_to([-.75, -2.52, 0]), rt=1.0)
        saved = T("saved", 40, TEAL).move_to([.55, -2.52, 0])
        self.go(8.2, FadeIn(saved), rt=.25)
        # 8.56: the website keeps the same secret
        same = card("the same\nsecret", .2, -.1, w=2.5, h=1.0, color=TEAL, size=40)
        self.go(8.55, FadeIn(same), key.animate.set_color(TEAL), rt=.4)
        # 11.0: that one scan
        one = card("one scan", .2, -.1, w=2.5, h=1.0, color=CRIMSON, size=40)
        self.go(10.7, FadeOut(same), rt=.2)
        self.go(10.95, FadeIn(one, scale=.9), rt=.3)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_TheClock(Scene):
    def construct(self):
        CX, CY = 0, 1.85
        slots = clock_slots(CX, CY, 1.5, 1.05, lit=0)
        hub = T("30\nseconds", 40, INK).move_to([CX, CY, 0])
        self.go(.3, FadeIn(slots), FadeIn(hub), rt=.5)
        # 1.7: TOTP
        totp = T("TOTP", 96, INK).move_to([0, -.4, 0])
        self.go(1.6, FadeIn(totp, shift=UP * .1), rt=.4)
        # 3.4: a time-based one-time password
        words = T("time-based\none-time\npassword", 40, MUTED, line_spacing=.5).move_to([0, -1.85, 0])
        self.go(3.4, FadeIn(words), rt=.4)
        # 5.9: it cuts time into steps; every step has its own code (takes the place of the words)
        crd = VGroup(box(3.9, 1.1, 0, -1.95, sw=8), code_row(0, -1.95, .85, P1))
        self.go(6.0, FadeOut(words), rt=.2)
        self.go(6.3, FadeIn(crd), rt=.4)
        self.go(6.95, *light_slot(slots, 1, 0), *repattern(crd[1], P2), rt=.4)
        # 7.9: 30 seconds by default (takes the place of the name TOTP)
        tag = card("30 seconds\nby default", 0, -.5, w=3.9, h=1.35, size=40)
        self.go(7.9, FadeOut(totp), rt=.2)
        self.go(8.15, FadeIn(tag), rt=.4)
        # 9.8: every new step gives a new code
        self.go(10.0, *light_slot(slots, 2, 1), *repattern(crd[1], P3), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_SecretPlusTime(Scene):
    H = 2.85

    def panel(self, yc, title):
        pan = box(3.9, self.H, 0, yc, sw=8, r=.26)
        ttl = T(title, 40, INK)
        ttl.move_to([-1.7 + ttl.width / 2, yc + self.H / 2 - .33, 0])
        return VGroup(pan, ttl)

    def items(self, yc):
        top = yc + self.H / 2
        ya, yb = top - .97, top - 1.67
        key = VGroup(key_icon(-1.2, ya, .55), T("secret", 40, MUTED).move_to([-.08, ya - .02, 0]))
        clk = VGroup(clock_slots(-1.45, yb, .3, .17, lit=3, n=8), T("time step", 40, MUTED).move_to([-.07, yb - .02, 0]))
        ym = (ya + yb) / 2
        arr = VGroup()
        mix = T("mix", 40, INK).move_to([1.43, ym, 0])
        row = code_row(0, yc - self.H / 2 + .41, .72, P1)
        return key, clk, arr, mix, row

    def construct(self):
        yc1, yc2 = 3.35 - self.H / 2, -2.95 + self.H / 2  # a .6 gap between the panels
        pt, pb = self.panel(yc1, "my phone"), self.panel(yc2, "the website")
        # alone on screen until the website arrives: a taller panel with its items spread out, so the frame is full
        short = pt[0].copy()
        pt[0].become(box(3.9, 5.0, 0, .85, sw=8, r=.26))
        self.go(.3, FadeIn(pt), rt=.5)
        k1, c1, a1, m1, r1 = self.items(yc1)
        dn = {id(k1): .55, id(c1): .55, id(a1): .55, id(m1): .55, id(r1): 2.1}
        for m in (k1, c1, a1, m1, r1):
            m.shift(DOWN * dn[id(m)])
        # 1.26: mixes the secret
        self.go(1.2, FadeIn(k1), rt=.4)
        # 2.4: with the current time step
        self.go(2.4, FadeIn(c1), rt=.4)
        # 3.4: mixes -> the result
        self.go(3.5, FadeIn(a1), FadeIn(m1), rt=.4)
        # 5.08: six digits
        self.go(4.95, FadeIn(r1), rt=.45)
        k2, c2, a2, m2, r2 = self.items(yc2)
        # 6.64: the website does the same calculation on its side
        self.go(6.65, Transform(pt[0], short), *[m.animate.shift(UP * dn[id(m)]) for m in (k1, c1, a1, m1, r1)],
                FadeIn(pb), FadeIn(k2), FadeIn(c2), FadeIn(a2), FadeIn(m2), FadeIn(r2), rt=.5)
        # 9.92: same secret
        self.go(9.95, k1[0].animate.set_color(TEAL), k2[0].animate.set_color(TEAL), rt=.3)
        # 11.24: same time step
        self.go(11.2, *light_slot(c1[0], 5, 3), *light_slot(c2[0], 5, 3), rt=.3)
        # 12.2: same code
        same = VGroup(T("same code", 40, TEAL).move_to([-.2, .2, 0]), check_mark(1.2, .2, .17))
        self.go(12.2, FadeIn(same), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B07")
class B07_NoInternet(Scene):
    def construct(self):
        ph = phone(0, .3, w=3.9, h=2.0, ear=False)
        pl = plane_icon(0, .75, .75)
        row = code_row(0, -.15, .8, P1)
        self.go(.2, FadeIn(VGroup(ph, pl, row)), rt=.5)
        # 1.56: the internet
        cl = cloud(-1.0, 2.85, 1.9)
        d1 = dashed([-1.0, 2.3, 0], [-1.0, 2.14, 0])
        d2 = dashed([-1.0, 1.66, 0], [-1.0, 1.5, 0])
        x = cross_mark(-1.0, 1.9, .12, w=9)
        nip = card("no internet", .62, 1.9, w=2.6, h=.65, size=40)
        self.go(1.1, FadeIn(cl), FadeIn(d1), FadeIn(d2), FadeIn(x), FadeIn(nip), rt=.5)
        # 2.7: Google says ... without an internet connection or mobile service
        g = card("Google says\ncodes work\nwithout internet", 0, -1.95, w=3.9, h=2.1, size=40)
        self.go(2.6, FadeIn(g), rt=.4)
        self.go(4.6, *repattern(row, P2), rt=.3)
        self.go(7.0, *repattern(row, P3), rt=.3)
        # 9.46: and Microsoft says
        m = card("Microsoft says\ncodes need\nno internet", 0, -1.95, w=3.9, h=2.1, size=40)
        self.go(9.0, FadeOut(g), rt=.2)
        self.go(9.4, FadeIn(m), rt=.4)
        self.go(11.1, *repattern(row, P1), rt=.3)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_ASlack(Scene):
    def construct(self):
        xs = [-1.6, -.96, -.32, .32, .96, 1.6]
        slots = VGroup(*[box(.58, .5, x, 3.1, color=BORDER, sw=6, r=.1, fill=PALE, op=.22) for x in xs])
        lab = T("each slot is\n30 seconds", 40, MUTED, line_spacing=.35).move_to([0, 2.2, 0])
        self.go(.1, FadeIn(slots), FadeIn(lab), rt=.5)
        self.go(.65, slots[2].animate.set_fill(TEAL, 1).set_stroke(TEAL), rt=.3)
        # 2.1: my code
        ph = VGroup(phone(0, .65, w=3.9, h=1.6, ear=False), T("my phone", 40, MUTED).move_to([0, 1.0, 0]))
        chip = code_chip(0, .25, w=2.6, h=.55)
        self.go(1.5, FadeIn(VGroup(ph, chip)), rt=.4)
        # 3.0: on its way
        way = T("on its way", 40, MUTED).move_to([0, -.65, 0])
        self.go(2.7, FadeIn(way), rt=.4)
        # 3.5: to the site
        scr = box(3.9, 1.5, 0, -1.95, sw=8, r=.2)
        base = Line([-1.95, -2.92, 0], [1.95, -2.92, 0], stroke_color=BORDER, stroke_width=11)
        lap = VGroup(scr, T("a site", 40, INK).move_to([0, -2.3, 0]), base)
        self.go(3.2, FadeIn(lap), rt=.4)
        # 4.2: the 30 seconds run out while the code is still travelling
        self.go(3.65, FadeOut(way), rt=.2)
        self.sched(3.9, [(0, AnimationGroup(chip.animate.move_to([0, -1.6, 0]), run_time=1.7)),
                         (.5, AnimationGroup(slots[2].animate.set_fill(PALE, .5).set_stroke(TEAL),
                                             slots[3].animate.set_fill(TEAL, 1).set_stroke(TEAL), run_time=.3))])
        # 6.1: at most one time step (takes the place of the slot label)
        tag = card("at most one step", 0, 2.2, w=3.7, h=.7, color=CRIMSON, size=40)
        self.go(6.1, FadeOut(lab), rt=.2)
        self.go(6.3, FadeIn(tag), rt=.35)
        # 9.0: a site may still accept a code from just before
        ok = card("may accept it", 0, -.65, w=3.2, h=.65, color=TEAL, size=40)
        self.go(9.0, FadeIn(ok), rt=.4)
        # 10.5: two steps back is turned away
        back = VGroup(card("two steps back", .3, 2.2, w=3.2, h=.7, color=INK, size=40), cross_mark(-1.7, 2.2, .15, color=INK, w=9))
        self.go(10.4, FadeOut(tag), rt=.2)
        self.go(10.65, FadeIn(back), rt=.3)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_WhenItGoesWrong(Scene):
    def construct(self):
        H = 1.7
        y1, y2 = 3.35 - H / 2, 1.15 - H / 2
        pp = box(3.9, H, 0, y1, sw=9, r=.26)
        pclk = clock_slots(-1.25, y1 + .38, .4, .23, lit=3, n=8)
        pcap = T("my phone", 40, MUTED).move_to([.5, y1 + .38, 0])
        prow = code_row(0, y1 - .5, .8, P1)
        pg = VGroup(pp, pclk, pcap, prow)
        wp = box(3.9, H, 0, y2, sw=9, r=.26)
        wclk = clock_slots(-1.25, y2 + .38, .4, .23, lit=3, n=8)
        wcap = T("the website", 40, INK).move_to([.5, y2 + .38, 0])
        wrow = code_row(0, y2 - .5, .8, P1)
        wg = VGroup(wp, wclk, wcap, wrow)
        self.go(.2, FadeIn(pg), FadeIn(wg), rt=.5)
        ym = (y1 - H / 2 + y2 + H / 2) / 2
        eq = VGroup(Line([-.3, ym + .07, 0], [.3, ym + .07, 0], stroke_color=TEAL, stroke_width=10),
                    Line([-.3, ym - .07, 0], [.3, ym - .07, 0], stroke_color=TEAL, stroke_width=10))
        self.go(1.0, FadeIn(eq), rt=.3)
        # 2.3: Google says
        g = T("Google says\ncodes depend on\ncorrect time on\nAndroid", 40, INK, max_w=3.9, line_spacing=0).move_to([0, -1.72, 0])
        self.go(2.3, FadeIn(g), rt=.4)
        # 6.4: if that time is wrong
        nx = cross_mark(0, ym, .15, w=11)
        self.go(6.3, *light_slot(pclk, 4, 3), *repattern(prow, P2), FadeOut(eq), FadeIn(nx), rt=.45)
        # 7.84: the codes might not work
        mnw = card("might not work", 0, -1.72, w=3.7, h=.8, color=CRIMSON, size=40)
        self.go(7.85, FadeOut(g), rt=.2)
        self.go(8.15, FadeIn(mnw), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B10")
class B10_CodesOrATap(Scene):
    def construct(self):
        lph = phone(0, 1.85, w=3.9, h=.9, ear=False)
        lcl = cloud(0, 3.05, 1.3)
        self.go(.3, FadeIn(VGroup(lph, lcl)), rt=.5)
        # 2.0: a sign-in notification
        note = card("notification", 0, 1.85, w=2.9, h=.6, size=40)
        down = Arrow([.45, 2.75, 0], [.45, 2.4, 0], buff=0, stroke_width=8, color=INK, max_tip_length_to_length_ratio=.5)
        self.go(2.2, FadeIn(note), GrowArrow(down), rt=.4)
        # 3.56: that you respond to
        up = Arrow([-.45, 2.4, 0], [-.45, 2.75, 0], buff=0, stroke_width=8, color=TEAL, max_tip_length_to_length_ratio=.5)
        self.go(3.5, GrowArrow(up), rt=.4)
        # 5.0: that's different
        div = Line([-1.95, 1.15, 0], [1.95, 1.15, 0], stroke_color=PALE, stroke_width=6)
        rph = phone(0, -.4, w=3.9, h=.9, ear=False)
        rrow = code_row(0, -.4, .7, P1)
        rcl = cloud(0, .75, 1.3)
        d1 = dashed([0, .45, 0], [0, .32, 0], sw=8)
        d2 = dashed([0, -.1, 0], [0, .03, 0], sw=8)
        cut = cross_mark(0, .18, .08, w=8)
        self.go(4.85, FadeIn(div), FadeIn(VGroup(rph, rrow)), FadeIn(rcl), FadeIn(d1), FadeIn(d2), FadeIn(cut), rt=.8)
        # 6.82: Microsoft says those notifications need the internet
        ml = T("Microsoft says\na response needs\nthe internet", 40, INK, max_w=3.9, line_spacing=.5).move_to([0, -2.0, 0])
        self.go(6.75, FadeIn(ml), rt=.4)
        self.go(7.6, *repattern(rrow, P2), rt=.3)
        # 9.98: the six-digit codes don't
        mr = T("the codes\ndon't need\nthe internet", 40, TEAL, max_w=3.9, line_spacing=.5).move_to([0, -2.0, 0])
        self.go(10.05, FadeOut(ml), rt=.2)
        self.go(10.25, FadeIn(mr), rt=.35)
        self.go(10.8, *repattern(rrow, P3), rt=.3)
        self.finish()
