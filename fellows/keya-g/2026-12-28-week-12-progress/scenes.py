"""Manim scenes for "Week 12 Progress" (Keya G.).

One scene per Manim beat in beat_sheet.json:
B01_WhyThisTopic        an assignment sent to Turnitin for an AI check, and the question it led to
B02_Reading             OpenAI, Turnitin and Stanford as plain-text pages; perplexity
B03_Testing             my spring sentence reads 85% AI, an AI paragraph 85.6%
B04_CheckingTheFacts    three wording changes; the Turnitin part is cut
B05_TheWeek             two videos, each in landscape and vertical
B06_Takeaway            a detector can't see who wrote the words; many guess from how predictable they are

Simple drawn shapes only, in the window style of the Week 11 progress video: no photos, no person icons, no company
logos, no screenshots of real apps or websites, no real student essays. OpenAI, Turnitin and Stanford are plain text;
the detector website used in the test is not named. No dates on screen.
Scene length comes from actual_duration_s in beat_sheet.json. The go() times are word timings measured from each beat's
narration (faster-whisper, _preview/_work/words.json). No animation runs across a beat's 50% or 85% frame.

This file is the 16:9 layout. The 9:16 layouts are made later, in vertical/.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

HERE = Path(__file__).resolve().parent
DUR = {"B01": 12.93, "B02": 17.71, "B03": 14.4, "B04": 24.41, "B05": 6.29, "B06": 9.73}
for _p in (HERE / "beat_sheet.json",):
    if _p.is_file():
        DUR = {b["beat_id"]: b["actual_duration_s"] for b in json.loads(_p.read_text())["beats"]}

# humanitarians palette: runtime/remotion/src/tokens/humanitarians.ts
CREAM = "#F3EBDD"
INK = "#2F2A26"
TEAL = "#1F4E5F"      # kept, new or correct
CRIMSON = "#E4572E"   # the one accent: what is questioned, changed or cut
SLATE = "#29335C"
GOLD = "#F3A712"      # fill only, never text
PAPER = "#FBF7EE"
SOFT = "#6B6458"
LINE = "#BDB3A2"
BORDER = "#A89E8C"

# the stage: one window per scene, as in the Week 11 progress video
SX, ST, SB = 6.2, 3.35, -3.35


def T(text, size=40, color=INK, max_w=None):
    """A "\\n" gives centred lines."""
    if "\n" in text:
        return VGroup(*[T(s, size, color, max_w) for s in text.split("\n")]).arrange(DOWN, buff=size * 0.0045)
    t = Text(text, font="EB Garamond", font_size=size, color=color)
    if max_w and t.width > max_w:
        t.scale(max_w / t.width)
    return t


def box(w, h, x, y, color=BORDER, sw=6, r=0.18):
    return RoundedRectangle(corner_radius=r, width=w, height=h, stroke_color=color, stroke_width=sw,
                            fill_color=PAPER, fill_opacity=1).move_to([x, y, 0])


def label(text, x, y, size=40, color=INK, max_w=None):
    return T(text, size, color, max_w).move_to([x, y, 0])


def stack(lines, x, ys, size=40, color=INK):
    return VGroup(*[label(s, x, y, size, color) for s, y in zip(lines, ys)])


def card(text, x, y, w, h, color=BORDER, size=44, ink=INK):
    """A box and its text: one group, so the two always appear together."""
    return VGroup(box(w, h, x, y, color), T(text, size, ink, max_w=w - 0.4).move_to([x, y, 0]))


def stage(title):
    frame = box(2 * SX, ST - SB, 0, (ST + SB) / 2, sw=5, r=0.22)
    bar = Line([-SX, ST - 0.66, 0], [SX, ST - 0.66, 0], stroke_color=INK, stroke_width=3)
    dots = VGroup(*[Dot(radius=0.07, color=c) for c in (CRIMSON, GOLD, TEAL)]).arrange(RIGHT, buff=0.14)
    dots.move_to([-SX + 0.55, ST - 0.33, 0])
    return VGroup(frame, bar, dots, label(title, 0.4, ST - 0.34, 31))


def bars(x, y, widths, step=0.22, color=LINE, h=0.11):
    left = x - max(widths) / 2
    return VGroup(*[RoundedRectangle(corner_radius=0.05, width=w, height=h, stroke_width=0, fill_color=color,
                                     fill_opacity=1).move_to([left + w / 2, y - i * step, 0])
                    for i, w in enumerate(widths)])


def cross(x, y, s=0.17, color=CRIMSON, w=9):
    return VGroup(Line([x - s, y - s, 0], [x + s, y + s, 0], stroke_color=color, stroke_width=w),
                  Line([x - s, y + s, 0], [x + s, y - s, 0], stroke_color=color, stroke_width=w))


def arrow(x0, x1, y):
    return Arrow([x0, y, 0], [x1, y, 0], buff=0, color=INK, stroke_width=8, tip_length=0.26,
                 max_tip_length_to_length_ratio=0.7)


def gauge(x, y, r=0.6):
    arc = Arc(radius=r, start_angle=0, angle=PI, arc_center=[x, y, 0], stroke_color=BORDER, stroke_width=14)
    hub = Dot([x, y, 0], radius=0.08, color=INK)
    needle = Line([x, y, 0], [x - r * 0.76, y, 0], stroke_color=CRIMSON, stroke_width=10)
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
        head = label("in one of my university courses", 0, 1.9, 52)
        self.go(.45, FadeIn(head))
        page = VGroup(box(3.8, 2.9, -3.6, -.35), label("my assignment", -3.6, .62, 42), bars(-3.6, -.1, (2.8, 2.4, 2.8, 1.9), step=.32, h=.13))
        self.go(3.0, FadeIn(page))
        tool = card("Turnitin", 2.9, -.35, 4.4, 2.9, TEAL, 66)
        go = arrow(-1.35, .35, -.35)
        self.go(3.75, FadeIn(go), FadeIn(tool))
        why = label("check for AI use", 2.9, -2.35, 46, TEAL)
        self.go(4.5, FadeIn(why))
        how = label("how did that check work?", -2.3, -2.35, 46, CRIMSON)
        self.go(6.55, FadeIn(how), rt=.3)
        self.go(8.3, FadeOut(head), FadeOut(page), FadeOut(tool), FadeOut(go), FadeOut(why), FadeOut(how), rt=.25)
        asked = label("so this week I asked:", 0, 1.7, 54)
        self.go(8.65, FadeIn(asked))
        big = VGroup(box(9.6, 3.0, 0, -.7, TEAL, 8), stack(("can a tool really tell", "if AI wrote something?"), 0, (-.17, -1.25), 66))
        self.go(10.2, FadeIn(big))
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Reading(Scene):
    def construct(self):
        st = stage("reading")
        self.go(.02, FadeIn(st), rt=.15)
        head = label("then I read", 0, 2.1, 52)
        self.go(.3, FadeIn(head), rt=.2)

        first = [head]

        def show(t, mob):
            first.append(mob)
            self.go(t, FadeIn(mob))

        def page(x, name):
            return VGroup(box(3.3, 2.9, x, -.1), label(name, x, .85, 46, max_w=2.9),
                          bars(x, .2, (2.4, 2.0, 2.4, 1.6), step=.34, h=.13))

        show(.55, page(-3.9, "OpenAI"))
        show(2.2, label("its own detector", -3.9, -2.2, 42))
        show(3.72, page(0, "Turnitin"))
        show(4.8, label("false positives", 0, -2.2, 42))
        show(6.55, page(3.9, "Stanford study"))
        show(7.65, label("about detectors", 3.9, -2.2, 42))
        self.go(9.0, *[FadeOut(m) for m in first], rt=.25)
        study = VGroup(box(4.0, 3.2, -3.5, .2), label("Stanford study", -3.5, 1.28, 46), bars(-3.5, .55, (3.0, 2.5, 3.0, 2.7, 1.9), step=.34, h=.13))
        hard = label("hardest to understand", -3.5, -2.0, 40, CRIMSON)
        self.go(9.35, FadeIn(study))
        self.go(10.0, FadeIn(hard))
        one = label("so I focused on one idea from it", 2.2, 2.0, 40)
        self.go(11.6, FadeIn(one))
        idea = card("perplexity", 2.4, .6, 6.2, 1.6, TEAL, 76)
        self.go(14.2, FadeIn(idea))
        mean = stack(("how surprising the", "word choices are"), 2.4, (-1.05, -1.8), 54)
        self.go(15.45, FadeIn(mean))
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B03")
class B03_Testing(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("testing it myself")), rt=.15)
        head = label("I also tested it myself", 0, 2.15, 50)
        self.go(.3, FadeIn(head), rt=.2)

        def meter(y):
            frame = VGroup(box(5.0, 2.0, 2.95, y), label("free online detector", 2.95, y + .61, 38, max_w=4.5))
            dial, needle = gauge(1.33, y - .55, .68)
            return VGroup(frame, dial), needle

        one = VGroup(box(5.6, 2.0, -3.1, .35), label("one sentence about spring", -3.1, .95, 38, max_w=5.0),
                     bars(-3.1, .2, (3.8, 3.1), step=.36, h=.14))
        self.go(2.3, FadeIn(one))
        m1, n1 = meter(.35)
        a1 = arrow(-.2, .28, .35)
        self.go(4.4, FadeIn(a1), FadeIn(m1), FadeIn(n1))
        r1 = label("85% AI", 3.8, -.05, 56, TEAL)
        self.go(6.15, point_at(n1, 1.33, -.2, 85), FadeIn(r1), rt=.6)
        two = VGroup(box(5.6, 2.0, -3.1, -1.95), label("a paragraph AI wrote entirely", -3.1, -1.36, 38, max_w=5.0),
                     bars(-3.1, -2.02, (3.8, 3.5, 2.6), step=.3, h=.13))
        self.go(9.25, FadeIn(two))
        m2, n2 = meter(-1.95)
        a2 = arrow(-.2, .28, -1.95)
        self.go(11.2, FadeIn(a2), FadeIn(m2), FadeIn(n2))
        r2 = label("85.6% AI", 3.8, -2.35, 56, TEAL)
        self.go(11.82, point_at(n2, 1.33, -2.5, 85.6), FadeIn(r2), rt=.33)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_CheckingTheFacts(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("checking the facts")), rt=.15)
        h1 = label("every line, checked against my sources", 0, 2.25, 46)
        self.go(.3, FadeIn(h1))
        h2 = label("changed the words that said more than they did", 0, 1.55, 40, CRIMSON)
        self.go(2.6, FadeIn(h2))

        def old(text, y):
            return VGroup(box(3.5, .9, -4.1, y), cross(-5.48, y), label(text, -3.82, y, 40, max_w=2.6))

        def new(text, y):
            return card(text, 0, y, 3.5, .9, TEAL, 40)

        rows = (.62, -.58, -1.76)
        self.go(5.5, FadeIn(old("\"That's why\"", rows[0])))
        self.go(6.9, FadeIn(arrow(-2.22, -1.86, rows[0])), FadeIn(new("\"That may be why\"", rows[0])))
        why = stack(("no source explains", "that website's score"), 3.9, (rows[0] + .26, rows[0] - .26), 32, SOFT)
        self.go(8.4, FadeIn(why))
        self.go(11.65, FadeIn(old("\"It only measures\"", rows[1])), rt=.3)
        self.go(12.9, FadeIn(arrow(-2.22, -1.86, rows[1])), FadeIn(new("\"Many only measure\"", rows[1])))
        self.go(14.8, FadeIn(old("\"the essays\"", rows[2])))
        self.go(15.6, FadeIn(arrow(-2.22, -1.86, rows[2])), FadeIn(new("\"91 essays\"", rows[2])))
        reason = stack(("that result comes from", "one set of essays,", "not all of them"), 3.9,
                       (rows[2] + .55, rows[2] + .08, rows[2] - .39), 32, SOFT)
        self.go(17.55, FadeIn(reason))
        cut = VGroup(box(5.2, .76, -1.4, -2.8, CRIMSON), label("the Turnitin part", -1.8, -2.8, 36),
                     cross(.65, -2.8, .15))
        self.go(21.9, FadeIn(cut))
        self.go(22.6, FadeIn(label("cut, to stay focused", 3.7, -2.84, 34, CRIMSON)))
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B05")
class B05_TheWeek(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("the week")), rt=.15)
        head = label("this week, I made two videos", 0, 2.05, 54)
        self.go(.7, FadeIn(head))

        def video(x, name):
            return VGroup(box(5.5, 4.1, x, -.75), label(name, x, .72, 46))

        def wide(x):
            return VGroup(box(2.5, 1.45, x - .95, -.8, TEAL), Triangle(stroke_width=0, fill_color=TEAL, fill_opacity=1)
                          .scale(.24).rotate(-PI / 2).move_to([x - .95, -.8, 0]), label("landscape", x - .95, -2.25, 40))

        def tall(x):
            return VGroup(box(1.15, 2.0, x + 1.45, -.85, TEAL), Triangle(stroke_width=0, fill_color=TEAL, fill_opacity=1)
                          .scale(.2).rotate(-PI / 2).move_to([x + 1.45, -.85, 0]), label("vertical", x + 1.45, -2.25, 40))

        self.go(2.3, FadeIn(video(-3.0, "my explainer")), FadeIn(wide(-3.0)), rt=.35)
        self.go(3.3, FadeIn(video(3.0, "this progress update")), FadeIn(wide(3.0)))
        self.go(5.6, FadeIn(tall(-3.0)), FadeIn(tall(3.0)), rt=.3)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_Takeaway(Scene):
    def construct(self):
        self.go(.02, FadeIn(stage("the takeaway")), rt=.15)
        mine = VGroup(box(4.6, 1.8, -2.9, 1.25), label("my own sentence", -2.9, 1.75, 42),
                      bars(-2.9, 1.15, (3.4, 2.7), step=.34, h=.14))
        self.go(.75, FadeIn(mine))
        dial, needle = gauge(1.5, .9, .75)
        det = VGroup(box(5.0, 1.8, 2.9, 1.25), label("a detector", 3.75, 1.7, 40), dial)
        go = arrow(-.4, .2, 1.25)
        self.go(.08 + 1.15, FadeIn(go), FadeIn(det), FadeIn(needle), rt=.35)
        score = label("85% AI", 3.75, .95, 60, TEAL)
        self.go(1.85, point_at(needle, 1.5, .9, 85), FadeIn(score), rt=.6)
        now = label("now I know", 0, -.15, 42, SOFT)
        self.go(4.3, FadeIn(now))
        cant = card("a detector can't see who wrote the words", 0, -1.15, 10.6, 1.1, CRIMSON, 50)
        self.go(5.2, FadeIn(cant))
        many = card("many guess from how predictable they are", 0, -2.55, 10.6, 1.1, TEAL, 50)
        self.go(7.75, FadeIn(many))
        self.finish()
