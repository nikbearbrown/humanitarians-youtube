"""Portrait (9:16) Manim scenes for "Week 12 Progress" (Keya G.).

Native stacked layouts of the landscape scenes in ../scenes.py, not a crop: same words, same cue times. Where the
portrait frame cannot hold everything at once, an earlier item fades out before the next one arrives.
Every box appears together with its text, all text sits above 86% of the frame height (y > -2.88). No company logos,
no screenshots of real apps or websites, no real student essays, and the detector website is not named.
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
DUR = {"B01": 12.93, "B02": 17.71, "B03": 14.4, "B04": 24.41, "B05": 6.29, "B06": 9.73}
for _p in (HERE / "beat_sheet.json",):
    if _p.is_file():
        DUR = {b["beat_id"]: b["actual_duration_s"] for b in json.loads(_p.read_text())["beats"]}

# humanitarians palette: runtime/remotion/src/tokens/humanitarians.ts
CREAM = "#F3EBDD"
INK = "#2F2A26"
TEAL = "#1F4E5F"
CRIMSON = "#E4572E"
SLATE = "#29335C"
GOLD = "#F3A712"
PAPER = "#FBF7EE"
SOFT = "#6B6458"
LINE = "#BDB3A2"
BORDER = "#A89E8C"

# the window: 4.5 x 8 frame; text stays above y = -2.88 (86% of the height)
SX, ST, SB = 1.98, 3.5, -3.1
MIN_FS = 30


def T(text, size=40, color=INK, max_w=3.4):
    """Text is never scaled: if it is too wide the font size is reduced. A "\\n" gives centred lines."""
    if "\n" in text:
        return VGroup(*[T(s, size, color, max_w) for s in text.split("\n")]).arrange(DOWN, buff=size * 0.0045)
    m = Text(text, font="EB Garamond", font_size=size, color=color)
    want = size
    while m.width > max_w and size > MIN_FS:
        size -= 2
        m = Text(text, font="EB Garamond", font_size=size, color=color)
    if m.width > max_w + .02 or size < want - 6:
        print(f"QC: '{text}' asked {want}, set {size}, width {m.width:.2f} of {max_w}")
    return m


def box(w, h, x, y, color=BORDER, sw=6, r=0.16):
    return RoundedRectangle(corner_radius=r, width=w, height=h, stroke_color=color, stroke_width=sw,
                            fill_color=PAPER, fill_opacity=1).move_to([x, y, 0])


def label(text, x, y, size=40, color=INK, max_w=3.4):
    return T(text, size, color, max_w).move_to([x, y, 0])


def stack(lines, x, cy, size=40, color=INK, max_w=3.4):
    """Centred lines around cy, spaced from the type size so ascenders and descenders never meet."""
    pitch = size * .0139 + .12
    top = cy + pitch * (len(lines) - 1) / 2
    return VGroup(*[label(s, x, top - i * pitch, size, color, max_w) for i, s in enumerate(lines)])


def stage(title):
    frame = box(2 * SX, ST - SB, 0, (ST + SB) / 2, sw=5, r=0.2)
    bar = Line([-SX, ST - 0.64, 0], [SX, ST - 0.64, 0], stroke_color=INK, stroke_width=3)
    dots = VGroup(*[Dot(radius=0.055, color=c) for c in (CRIMSON, GOLD, TEAL)]).arrange(RIGHT, buff=0.08)
    dots.move_to([-SX + 0.33, ST - 0.33, 0])
    return VGroup(frame, bar, dots, label(title, 0.22, ST - 0.345, 32, max_w=2.9))


def bars(x, y, widths, step=0.22, h=0.11):
    left = x - max(widths) / 2
    return VGroup(*[RoundedRectangle(corner_radius=0.05, width=w, height=h, stroke_width=0, fill_color=LINE,
                                     fill_opacity=1).move_to([left + w / 2, y - i * step, 0])
                    for i, w in enumerate(widths)])


def cross(x, y, s=0.14, color=CRIMSON, w=9):
    return VGroup(Line([x - s, y - s, 0], [x + s, y + s, 0], stroke_color=color, stroke_width=w),
                  Line([x - s, y + s, 0], [x + s, y - s, 0], stroke_color=color, stroke_width=w))


def down_arrow(y0, y1, x=0.0):
    return Arrow([x, y0, 0], [x, y1, 0], buff=0, color=INK, stroke_width=8, tip_length=0.2,
                 max_tip_length_to_length_ratio=0.7)


def gauge(x, y, r=0.4):
    arc = Arc(radius=r, start_angle=0, angle=PI, arc_center=[x, y, 0], stroke_color=BORDER, stroke_width=13)
    hub = Dot([x, y, 0], radius=0.065, color=INK)
    needle = Line([x, y, 0], [x - r * 0.72, y, 0], stroke_color=CRIMSON, stroke_width=9)
    return VGroup(arc, hub), needle


def point_at(needle, x, y, pct):
    return Rotate(needle, angle=-PI * pct / 100, about_point=np.array([x, y, 0.0]))


class Timed:
    def setup(self):
        self.camera.background_color = CREAM

    @property
    def now(self):
        return self.renderer.time

    def go(self, t, *anims, rt=0.4):
        gap = t - self.now
        if gap > 1e-3:
            self.wait(gap)
        elif gap < -0.05:
            print(f"QC {self.BEAT}: cue {t}s is late by {-gap:.2f}s")
        if anims:
            start = self.now
            self.play(*anims, run_time=rt)
            for f in (.5, .85):
                if start < DUR[self.BEAT] * f + .04 and self.now > DUR[self.BEAT] * f - .04:
                    print(f"QC {self.BEAT}: animation {start:.2f}-{self.now:.2f}s crosses the {f:.0%} frame")

    def finish(self):
        gap = DUR[self.BEAT] - self.now
        if gap > 1e-3:
            self.wait(gap)
        else:
            print(f"QC {self.BEAT}: scene ends {-gap:.2f}s after its audio")


def timed(beat):
    """Give a scene the Timed helpers. Each scene stays `class Name(Scene)` because the runner finds scenes by that
    exact text."""
    def wrap(cls):
        for name, value in vars(Timed).items():
            if not name.startswith("__"):
                setattr(cls, name, value)
        cls.BEAT = beat
        return cls
    return wrap


# ------------------------------------------------------------------------------------------
@timed("B01")
class B01_WhyThisTopic(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("why this topic")), rt=.15)
        head = stack(("in one of my", "university courses"), 0, 2.07, 42)
        self.go(.45, FadeIn(head))
        page = VGroup(box(3.4, 1.75, 0, .46), label("my assignment", 0, .9, 40),
                      bars(0, .42, (2.5, 2.1, 2.5), step=.26))
        self.go(3.0, FadeIn(page))
        go = down_arrow(-.49, -.76)
        tool = VGroup(box(3.4, 1.05, 0, -1.38, TEAL), label("Turnitin", 0, -1.38, 58))
        self.go(3.75, FadeIn(go), FadeIn(tool))
        why = label("check for AI use", 0, -2.45, 40, TEAL)
        self.go(4.5, FadeIn(why))
        how = stack(("how did that", "check work?"), 0, 2.07, 44, CRIMSON)
        self.go(6.55, FadeOut(head), rt=.15)
        self.go(6.72, FadeIn(how), rt=.25)
        self.go(8.3, FadeOut(how), FadeOut(page), FadeOut(tool), FadeOut(go), FadeOut(why), rt=.25)
        asked = stack(("so this week", "I asked:"), 0, 2.05, 46)
        self.go(8.65, FadeIn(asked))
        big = VGroup(box(3.57, 3.7, 0, -.85, TEAL, 8),
                     stack(("can a tool", "really tell if", "AI wrote", "something?"), 0, -.85, 54, max_w=3.2))
        self.go(10.2, FadeIn(big))
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Reading(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("reading")), rt=.15)
        head = label("then I read", 0, 2.42, 42)
        self.go(.2, FadeIn(head), rt=.3)
        first = [head]

        def show(t, mob):
            first.append(mob)
            self.go(t, FadeIn(mob))

        def page(y, name, size=46):
            return VGroup(box(3.5, 1.4, 0, y), label(name, 0, y + .25, size, max_w=3.1))

        show(.55, page(1.2, "OpenAI"))
        show(2.2, label("its own detector", 0, .84, 34, SOFT))
        show(3.72, page(-.4, "Turnitin"))
        show(4.8, label("false positives", 0, -.75, 34, SOFT))
        show(6.55, page(-2.0, "Stanford study", 44))
        show(7.65, label("about detectors", 0, -2.36, 34, SOFT))
        self.go(9.0, *[FadeOut(m) for m in first], rt=.25)
        study = VGroup(box(3.4, 1.45, 0, 1.98), label("Stanford study", 0, 2.32, 38),
                       bars(0, 1.89, (2.6, 2.1, 2.6, 1.7), step=.16, h=.08))
        hard = label("hardest to understand", 0, .92, 30, CRIMSON, max_w=3.5)
        self.go(9.35, FadeIn(study))
        self.go(10.0, FadeIn(hard))
        one = stack(("so I focused on", "one idea from it"), 0, .05, 34)
        self.go(11.6, FadeIn(one))
        idea = VGroup(box(3.4, .98, 0, -1.09, TEAL), label("perplexity", 0, -1.09, 54))
        self.go(14.2, FadeIn(idea))
        mean = stack(("how surprising the", "word choices are"), 0, -2.28, 36)
        self.go(15.45, FadeIn(mean))
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B03")
class B03_Testing(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("testing it myself")), rt=.15)
        head = stack(("I also tested", "it myself"), 0, .2, 54)
        self.go(.2, FadeIn(head), rt=.3)

        def source(y, lines):
            return VGroup(box(3.5, 1.18, 0, y), stack(lines, 0, y, 30))

        def meter(y):
            frame = VGroup(box(3.5, 1.2, 0, y), label("free online detector", 0, y + .3, 32, max_w=3.1))
            dial, needle = gauge(-1.15, y - .38, .3)
            return VGroup(frame, dial), needle

        self.go(2.0, FadeOut(head), rt=.2)
        one = source(2.15, ("one sentence", "about spring"))
        self.go(2.3, FadeIn(one))
        m1, n1 = meter(.6)
        a1 = down_arrow(1.49, 1.27)
        self.go(4.4, FadeIn(a1), FadeIn(m1), FadeIn(n1))
        r1 = label("85% AI", .42, .35, 38, TEAL)
        self.go(6.15, point_at(n1, -1.15, .22, 85), FadeIn(r1), rt=.6)
        two = source(-.78, ("a paragraph AI", "wrote entirely"))
        self.go(9.25, FadeIn(two))
        m2, n2 = meter(-2.3)
        a2 = down_arrow(-1.44, -1.63)
        self.go(11.2, FadeIn(a2), FadeIn(m2), FadeIn(n2))
        r2 = label("85.6% AI", .42, -2.55, 38, TEAL)
        self.go(11.82, point_at(n2, -1.15, -2.68, 85.6), FadeIn(r2), rt=.33)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_CheckingTheFacts(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("checking the facts")), rt=.15)
        h1 = stack(("every line,", "checked against", "my sources"), 0, 1.6, 42, max_w=3.5)
        self.go(.3, FadeIn(h1))
        h2 = stack(("changed the words", "that said more", "than they did"), 0, -.9, 36, CRIMSON, max_w=3.5)
        self.go(2.6, FadeIn(h2))
        self.go(5.05, FadeOut(h1), FadeOut(h2), rt=.3)

        # one change at a time: a card with the old words and a cross, then a card with the new words
        def old(lines):
            return VGroup(box(3.55, 1.46, 0, 2.02), cross(-1.46, 2.02), stack(lines, .12, 2.02, 40, SOFT, max_w=2.5))

        def new(lines):
            return VGroup(down_arrow(1.22, .95), box(3.55, 1.46, 0, .15, TEAL), stack(lines, 0, .15, 40, TEAL, max_w=3.0))

        a = old(("\"That's", "why\""))
        self.go(5.5, FadeIn(a))
        an = new(("\"That may", "be why\""))
        self.go(6.9, FadeIn(an))
        why = stack(("no source", "explains that", "website's score"), 0, -1.73, 38, SOFT)
        self.go(8.4, FadeIn(why))
        self.go(11.3, FadeOut(a), FadeOut(an), FadeOut(why), rt=.25)
        b = old(("\"It only", "measures\""))
        self.go(11.65, FadeIn(b), rt=.3)
        bn = new(("\"Many only", "measure\""))
        self.go(12.9, FadeIn(bn))
        self.go(14.45, FadeOut(b), FadeOut(bn), rt=.25)
        c = old(("\"the", "essays\""))
        self.go(14.8, FadeIn(c))
        self.go(15.6, FadeIn(new(("\"91", "essays\""))))
        reason = stack(("that result comes", "from one set", "of essays, not", "all of them"), 0, -1.755, 34, SOFT)
        self.go(17.55, FadeIn(reason))
        self.go(21.5, FadeOut(reason), rt=.25)
        cut = VGroup(box(3.55, 1.5, 0, -1.53, CRIMSON), stack(("the Turnitin", "part"), -.2, -1.53, 40, max_w=2.5),
                     cross(1.42, -1.53))
        self.go(21.9, FadeIn(cut))
        self.go(22.6, FadeIn(label("cut, to stay focused", 0, -2.63, 36, CRIMSON)))
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_TheWeek(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("the week")), rt=.15)
        head = stack(("this week, I made", "two videos"), 0, 2.15, 38)
        self.go(.7, FadeIn(head))

        def video(y, name):
            return VGroup(box(3.55, 2.05, 0, y), label(name, 0, y + .67, 34, max_w=3.2))

        def play(x, y):
            return Triangle(stroke_width=0, fill_color=TEAL, fill_opacity=1).scale(.15).rotate(-PI / 2).move_to([x, y, 0])

        def wide(y):
            return VGroup(box(1.5, .62, -.7, y - .02, TEAL), play(-.7, y - .02),
                          label("landscape", -.7, y - .7, 32, max_w=1.6))

        def tall(y):
            return VGroup(box(.5, .7, .85, y - .04, TEAL), play(.85, y - .04),
                          label("vertical", .85, y - .7, 32, max_w=1.4))

        a, b = .42, -1.83
        self.go(2.3, FadeIn(video(a, "my explainer")), FadeIn(wide(a)), rt=.35)
        self.go(3.3, FadeIn(video(b, "this progress update")), FadeIn(wide(b)))
        self.go(5.6, FadeIn(tall(a)), FadeIn(tall(b)), rt=.3)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_Takeaway(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("the takeaway")), rt=.15)
        mine = VGroup(box(3.5, 1.36, 0, 1.96), label("my own sentence", 0, 2.24, 38),
                      bars(0, 1.8, (2.6, 2.1), step=.25))
        self.go(.75, FadeIn(mine))
        dial, needle = gauge(-1.08, -.12, .44)
        det = VGroup(box(3.5, 1.5, 0, .15), label("a detector", .5, .48, 36, max_w=1.8), dial)
        go = down_arrow(1.19, .99)
        self.go(1.23, FadeIn(go), FadeIn(det), FadeIn(needle), rt=.35)
        score = label("85% AI", .5, -.1, 44, TEAL, max_w=1.8)
        self.go(1.85, point_at(needle, -1.08, -.12, 85), FadeIn(score), rt=.6)
        now = label("now I know", 0, -1.3, 44, SOFT)
        self.go(4.3, FadeIn(now))
        self.go(5.1, FadeOut(mine), FadeOut(go), FadeOut(det), FadeOut(needle), FadeOut(score), rt=.25)
        cant = VGroup(box(3.55, 2.25, 0, .68, CRIMSON),
                      stack(("a detector can't", "see who wrote", "the words"), 0, .68, 42, max_w=3.15))
        self.go(5.38, now.animate.move_to([0, 2.38, 0]), FadeIn(cant), rt=.35)
        many = VGroup(box(3.55, 2.25, 0, -1.78, TEAL),
                      stack(("many guess from", "how predictable", "they are"), 0, -1.78, 42, max_w=3.15))
        self.go(7.75, FadeIn(many), rt=.35)
        self.finish()
