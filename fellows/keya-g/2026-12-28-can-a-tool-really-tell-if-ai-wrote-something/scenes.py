"""Manim scenes for "Can a Tool Really Tell If AI Wrote Something?" (Keya G.), 16:9.

One scene per Manim beat in beat_sheet.json: B02 and B04 to B09.
Simple drawn shapes only: no company logos, no screenshots of real detector websites, no real student essays.
Essay cards hold grey bars. The detector website Keya used is not named. Every box appears together with its
text. Scene length comes from actual_duration_s in beat_sheet.json, cue times from the narration's word timings
(faster-whisper, _preview/_work/words.json), and no animation runs across a beat's 50% or 85% frame.
"""
import json
from pathlib import Path

import numpy as np
from manim import *


HERE = Path(__file__).resolve().parent
DUR = {"B02": 22.02, "B04": 16.45, "B05": 18.39, "B06": 7.27, "B07": 9.94, "B08": 16.96, "B09": 16.79}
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



def gauge(x, y, r=.8):
    """A plain half-dial with a needle that starts at the low end. Returns (dial, needle)."""
    arc = Arc(radius=r, start_angle=0, angle=PI, arc_center=[x, y, 0], stroke_color=BORDER, stroke_width=14)
    hub = Dot([x, y, 0], radius=.09, color=INK)
    needle = Line([x, y, 0], [x - r * .78, y, 0], stroke_color=CRIMSON, stroke_width=10)
    return VGroup(arc, hub), needle


def point_at(needle, x, y, pct):
    return Rotate(needle, angle=-PI * pct / 100, about_point=np.array([x, y, 0.0]))


def bars(x, y, widths, step=.34, color=PALE, h=.17):
    """Grey bars standing for lines of writing. No real text."""
    out = VGroup()
    left = x - max(widths) / 2
    for i, w in enumerate(widths):
        out.add(RoundedRectangle(width=w, height=h, corner_radius=.07, stroke_width=0, fill_color=color,
                                 fill_opacity=1).move_to([left + w / 2, y - i * step, 0]))
    return out


def flag(x, y, color=CRIMSON):
    pole = Line([x, y - .24, 0], [x, y + .24, 0], stroke_color=INK, stroke_width=6)
    cloth = Polygon([x + .03, y + .24, 0], [x + .36, y + .13, 0], [x + .03, y + .02, 0], stroke_width=0,
                    fill_color=color, fill_opacity=1)
    return VGroup(pole, cloth)


def label(text, x, y, size=40, color=INK, max_w=12.0):
    return T(text, size, color, max_w=max_w).move_to([x, y, 0])


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        LX, RX = -3.25, 3.8
        tag = label("my test", 0, 3.15, 40, MUTED)
        self.go(.2, FadeIn(tag), rt=.4)
        # 2.72: the spring sentence
        c1 = VGroup(box(6.1, 2.4, LX, 1.6, sw=8), label("my sentence", LX, 2.47, 34, MUTED),
                    label("Spring is a beautiful season", LX, 1.93, 38, INK, 5.6),
                    label("which succeeds winter", LX, 1.36, 38, INK, 5.6),
                    label("and precedes summer.", LX, .79, 38, INK, 5.6))
        c1.shift(DOWN * 1.6)
        self.go(2.6, FadeIn(c1), rt=.5)

        def meter(cy):
            frame = VGroup(box(4.6, 2.4, RX, cy, sw=8), label("AI detector", RX, cy + .84, 36))
            dial, needle = gauge(RX, cy - .34, .78)
            return VGroup(frame, dial), needle

        m1, n1 = meter(1.6)
        arrow1 = Arrow([.15, 1.6, 0], [1.15, 1.6, 0], buff=0, stroke_width=9, color=INK, max_tip_length_to_length_ratio=.35)
        for m in (m1, n1, arrow1):
            m.shift(DOWN * 1.6)
        self.go(8.9, FadeIn(m1), FadeIn(n1), GrowArrow(arrow1), rt=.5)
        # 10.66: 85 percent AI
        self.go(10.2, point_at(n1, RX, -.34, 85), rt=.6)
        r1 = label("85% AI", RX, -.8, 42, TEAL)
        self.go(11.1, FadeIn(r1), rt=.3)
        # 13.7: a paragraph AI wrote
        self.go(13.0, *[m.animate.shift(UP * 1.6) for m in (c1, m1, n1, arrow1, r1)], rt=.5)
        c2 = VGroup(box(6.1, 2.4, LX, -1.2, sw=8), label("a paragraph written entirely by AI", LX, -.4, 34, MUTED, 5.6),
                    bars(LX, -.95, (5.0, 4.6, 5.0, 3.4)))
        self.go(13.6, FadeIn(c2), rt=.5)
        m2, n2 = meter(-1.2)
        arrow2 = Arrow([.15, -1.2, 0], [1.15, -1.2, 0], buff=0, stroke_width=9, color=INK, max_tip_length_to_length_ratio=.35)
        self.go(14.6, FadeIn(m2), FadeIn(n2), GrowArrow(arrow2), rt=.4)
        # 16.82: 85.6
        self.go(16.7, point_at(n2, RX, -1.54, 85.6), rt=.6)
        r2 = label("85.6% AI", RX, -2.0, 42, TEAL)
        self.go(17.4, FadeIn(r2), rt=.3)
        # 18.74: almost the same
        same = label("almost the same", 0, -2.95, 48)
        self.go(18.8, FadeIn(same), rt=.4)
        # 20.54: so can a tool really tell
        q = label("can a tool really tell?", 0, -2.95, 54, CRIMSON)
        self.go(20.2, FadeOut(same), rt=.3)
        self.go(20.6, FadeIn(q), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_NextWord(Scene):
    def construct(self):
        many = card("many detectors", -4.2, 2.75, w=3.8, h=1.3, size=42)
        self.go(.2, FadeIn(many), rt=.4)
        per = card("perplexity", 2.3, 2.75, w=7.4, h=1.3, size=52)
        self.go(1.65, FadeIn(per), rt=.4)
        how = label("how surprising the word choices are", 2.3, 1.55, 38, MUTED, 7.6)
        src = label("source: Stanford study", -4.2, 1.55, 32, MUTED)
        self.go(3.0, FadeIn(how), FadeIn(src), rt=.4)
        # 5.8: predict each next word -> the meter from surprising to easy to predict
        track = Line([-4.6, -2.0, 0], [4.6, -2.0, 0], stroke_color=PALE, stroke_width=16)
        lo = label("surprising", -4.6, -2.6, 36, MUTED)
        hi = label("easy to predict", 4.6, -2.6, 36, MUTED)
        knob = Dot([-4.6, -2.0, 0], radius=.22, color=INK)
        nxt = card("next word: ?", 0, .05, w=4.0, h=1.1, size=44)
        self.go(5.75, FadeIn(VGroup(track, lo, hi, knob)), FadeIn(nxt), rt=.5)
        # 7.58: for example -> Spring is a beautiful ___
        words = [("Spring", -4.55, 2.2), ("is", -2.75, 1.0), ("a", -1.45, 1.0), ("beautiful", .55, 2.6)]
        cells = [card(w, x, .05, w=wd, h=1.1, size=44) for w, x, wd in words]
        slot = card("?", 3.6, .05, w=2.9, h=1.1, color=TEAL, size=48)
        self.go(8.4, FadeOut(nxt), rt=.2)
        self.go(8.65, FadeIn(cells[0]), rt=.2)
        self.go(8.9, FadeIn(cells[1]), rt=.2)
        self.go(9.2, FadeIn(cells[2]), rt=.2)
        self.go(9.45, FadeIn(cells[3]), FadeIn(slot), rt=.3)
        # 10.42: the word season
        season = label("season", 3.6, .05, 48, TEAL)
        self.go(10.4, FadeOut(slot[1]), rt=.2)
        self.go(10.65, FadeIn(season), rt=.3)
        easy = label("easy to guess", 3.6, -.95, 38, TEAL)
        self.go(11.1, FadeIn(easy), rt=.3)
        # 13.46: easy to predict -> looks more like AI
        self.go(13.2, knob.animate.move_to([4.6, -2.0, 0]), rt=.6)
        like = card("looks more like AI", 0, -3.05, w=4.6, h=.9, color=CRIMSON, size=42)
        self.go(14.6, FadeIn(like), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
def dots(x, y, n_on, step=.21):
    """A hundred dots, ten by ten; the first n_on are the ones that get lit."""
    out = VGroup(*[Dot([x + (i % 10 - 4.5) * step, y + (4.5 - i // 10) * step, 0], radius=.07, color=PALE)
                   for i in range(100)])
    return out, out[:n_on]


@timed("B05")
class B05_OpenAI(Scene):
    def construct(self):
        t1 = card("OpenAI's own detector", 0, 3.05, w=6.4, h=.85, size=44)
        self.go(.25, FadeIn(t1), rt=.4)
        sub = label("OpenAI: the company behind ChatGPT", 0, 2.15, 36, MUTED)
        self.go(2.5, FadeIn(sub), rt=.4)
        test = label("its own tests: a challenge set of English texts", 0, 1.35, 40, INK)
        self.go(6.0, FadeIn(test), rt=.5)

        def panel(cx, title, n):
            frame = VGroup(box(6.0, 4.0, cx, -1.35, sw=8), label(title, cx, .15, 40, INK, 5.5))
            grid, lit = dots(cx - 1.45, -1.55, n)
            return VGroup(frame, grid), lit

        p1, lit1 = panel(-3.25, "correctly flagged", 26)
        self.go(8.6, FadeIn(p1), rt=.4)
        num1 = label("26%", -1.75, -1.5, 90, TEAL)
        self.go(10.15, *[d.animate.set_color(TEAL) for d in lit1], FadeIn(num1), rt=.5)
        cap1 = label("of AI-written text, as likely AI", -3.25, -2.95, 34, INK, 5.6)
        self.go(11.4, FadeIn(cap1), rt=.4)
        p2, lit2 = panel(3.25, "wrongly labelled AI", 9)
        self.go(14.45, FadeIn(p2), rt=.4)
        cap2 = label("of human writing", 3.25, -2.95, 34, INK, 5.6)
        self.go(15.05, FadeIn(cap2), rt=.3)
        num2 = label("9%", 4.75, -1.5, 90, CRIMSON)
        self.go(16.6, *[d.animate.set_color(CRIMSON) for d in lit2], FadeIn(num2), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_Gone(Scene):
    def construct(self):
        LX, RX = -3.9, 2.6
        # the detector panel is wide while it is alone, then narrows to make room for the note
        frame = box(12.4, 5.4, 0, 0, sw=8)
        dial, needle = gauge(0, -.1, 1.3)
        title = label("OpenAI's detector", 0, 2.05, 40, INK, 4.1)
        self.go(.15, FadeIn(VGroup(frame, title, dial, needle)), rt=.4)
        # 0.98: took it down
        down = card("taken down", 0, -1.6, w=3.3, h=.95, color=CRIMSON, size=42)
        self.go(1.0, dial.animate.set_color(PALE), needle.animate.set_color(PALE), FadeIn(down), rt=.5)
        self.go(3.69, Transform(frame, box(4.6, 5.4, LX, 0, sw=8)),
                *[m.animate.shift(RIGHT * LX) for m in (title, dial, needle, down)], rt=.3)
        # 4.0: the note card arrives already holding its quote
        note = box(7.4, 5.4, RX, 0, sw=8)
        head = label("OpenAI's note says", RX, 2.05, 40, MUTED)
        gone = label("no longer available", RX, .55, 58, INK, 6.8)
        self.go(4.0, FadeIn(VGroup(note, head, gone)), rt=.4)
        why = T("due to its\nlow rate of accuracy", 48, CRIMSON, max_w=6.6).move_to([RX, -1.2, 0])
        self.go(4.9, FadeIn(why), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
SENTENCE = "Spring is a beautiful season which succeeds winter and precedes summer."
SENTENCE_W = 7.0 * len(SENTENCE) / 1000


@timed("B07")
class B07_Short(Scene):
    def construct(self):
        LX, RX = -4.3, 2.3
        dial, needle = gauge(LX, -.5, 1.35)
        det = VGroup(box(3.9, 5.8, LX, -.1, sw=8), label("OpenAI's\ndetector", LX, 1.75, 44), dial, needle)
        self.go(.15, FadeIn(det), rt=.5)
        bad = card("very unreliable on short texts", RX, 1.95, w=7.9, h=1.7, color=CRIMSON, size=46)
        self.go(2.7, FadeIn(bad), rt=.5)
        lim = VGroup(box(7.9, 1.6, RX, -.1, sw=8), label("under 1,000 characters", RX, .2, 44),
                     bars(RX, -.45, (7.0,), h=.2))
        self.go(5.25, FadeIn(lim), rt=.5)
        mine = VGroup(box(7.9, 1.8, RX, -2.1, color=TEAL, sw=8), label("my spring sentence", RX, -1.7, 40),
                      bars(RX - 3.5 + SENTENCE_W / 2, -2.45, (SENTENCE_W,), color=TEAL, h=.2))
        self.go(7.5, FadeIn(mine), rt=.4)
        n = label("11 words", RX + 1.2, -2.45, 46, TEAL)
        self.go(8.75, FadeIn(n), rt=.3)
        self.finish()


# ------------------------------------------------------------------------------------------
def essay(cx, title, size=38, width=6.0):
    return VGroup(box(width, 4.3, cx, -1.25, sw=8), T(title, size, INK, max_w=width - .5).move_to([cx, .35, 0]))


@timed("B08")
class B08_Study(Scene):
    def construct(self):
        study = card("Stanford study", 0, 3.1, w=4.2, h=.8, size=42)
        self.go(.1, FadeIn(study), rt=.4)
        seven = VGroup(*[card("AI?", -5.4 + i * 1.8, 2.02, w=1.4, h=.85, size=36) for i in range(7)])
        self.go(1.2, FadeIn(seven, lag_ratio=.2), rt=1.0)
        cap = label("seven widely used detectors", 0, 1.24, 34, MUTED)
        self.go(2.5, FadeIn(cap), rt=.3)
        # essay cards sit under the caption
        L = essay(-3.25, "91 essays")
        self.go(4.7, FadeIn(L), FadeIn(bars(-3.25, -.8, (4.6, 4.2, 4.6, 3.0))), rt=.5)
        who = label("by non-native English speakers", -3.25, -.25, 34, MUTED, 5.5)
        self.go(6.35, FadeIn(who), rt=.4)
        toefl = label("TOEFL English test", -3.25, -2.25, 36, INK)
        self.go(8.65, FadeIn(toefl), rt=.4)
        half = label("more than half flagged as AI", -3.25, -2.95, 38, CRIMSON, 5.5)
        self.go(10.3, FadeIn(half), rt=.4)
        R = essay(3.25, "US 8th graders")
        rb = bars(3.25, -.8, (4.6, 4.2, 4.6, 3.0))
        self.go(13.55, FadeIn(R), FadeIn(rb), rt=.5)
        ok = label("classified almost perfectly", 3.25, -2.95, 38, TEAL, 5.5)
        self.go(15.0, FadeIn(ok), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_WordSwap(Scene):
    def construct(self):
        def head(text):
            return card(text, 0, 3.05, w=8.2, h=.85, size=44)

        h1 = head("only the words were changed")
        self.go(1.0, FadeIn(h1), rt=.4)
        LX, RX = -3.25, 3.25
        widths = (4.6, 4.2, 4.6, 3.0)

        def flags(cx, n):
            return VGroup(*[flag(cx - 1.9 + i * .72, -1.73) for i in range(6)][:n])

        def recolor(rows, color):
            return [r.animate.set_fill(color) for r in rows]

        L = essay(LX, "TOEFL essays")
        lb = bars(LX, -.18, widths)
        lf = flags(LX, 6)
        self.go(4.4, FadeIn(L), FadeIn(lb), FadeIn(lf), rt=.5)
        rich = label("ChatGPT: richer words", LX, -2.38, 36, TEAL, 5.5)
        self.go(5.7, *recolor(lb[::2], TEAL), FadeIn(rich), rt=.5)
        fewer = label("far fewer flagged", LX, -3.02, 38, INK, 5.5)
        self.go(7.1, FadeOut(lf[2:]), FadeIn(fewer), rt=.5)
        R = essay(RX, "8th grade essays")
        rb = bars(RX, -.18, widths)
        rf = flags(RX, 6)
        self.go(9.3, FadeIn(R), FadeIn(rb), FadeIn(rf[:1]), rt=.5)
        simple = label("ChatGPT: simpler words", RX, -2.38, 36, TEAL, 5.5)
        self.go(10.6, *recolor(rb[1::2], TEAL), FadeIn(simple), rt=.5)
        more = label("far more flagged", RX, -3.02, 38, CRIMSON, 5.5)
        self.go(11.75, FadeIn(rf[1:], lag_ratio=.3), FadeIn(more), rt=.8)
        self.go(13.45, FadeOut(h1), rt=.2)
        h2 = head("the essays started the same")
        self.go(13.7, FadeIn(h2), rt=.3)
        self.go(15.3, FadeOut(h2), rt=.2)
        self.go(15.55, FadeIn(head("only the words changed")), rt=.3)
        self.finish()
