"""Portrait (9:16) Manim scenes for "Can a Tool Really Tell If AI Wrote Something?" (Keya G.).

Native stacked layouts of the landscape scenes in ../scenes.py, not a crop: same words, same cue times.
Every box appears together with its text, all text sits above 86% of the frame height (y > -2.88), and the B07
bars are to scale. No company logos, no screenshots of real detector websites, no real student essays.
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

MIN_FS = 28           # smallest text allowed in a scene (portrait: frame 4.5 x 8 units)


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
    arc = Arc(radius=r, start_angle=0, angle=PI, arc_center=[x, y, 0], stroke_color=BORDER, stroke_width=14)
    hub = Dot([x, y, 0], radius=.07, color=INK)
    needle = Line([x, y, 0], [x - r * .78, y, 0], stroke_color=CRIMSON, stroke_width=10)
    return VGroup(arc, hub), needle


def point_at(needle, x, y, pct):
    return Rotate(needle, angle=-PI * pct / 100, about_point=np.array([x, y, 0.0]))


def bars(x, y, widths, step=.2, color=PALE, h=.12):
    out = VGroup()
    left = x - max(widths) / 2
    for i, w in enumerate(widths):
        out.add(RoundedRectangle(width=w, height=h, corner_radius=min(.05, w / 4), stroke_width=0, fill_color=color,
                                 fill_opacity=1).move_to([left + w / 2, y - i * step, 0]))
    return out


def flag(x, y, color=CRIMSON):
    pole = Line([x, y - .18, 0], [x, y + .18, 0], stroke_color=INK, stroke_width=6)
    cloth = Polygon([x + .03, y + .18, 0], [x + .27, y + .1, 0], [x + .03, y + .02, 0], stroke_width=0,
                    fill_color=color, fill_opacity=1)
    return VGroup(pole, cloth)


def label(text, x, y, size=36, color=INK, max_w=3.7):
    return T(text, size, color, max_w=max_w).move_to([x, y, 0])


def stack(lines, x, ys, size=36, color=INK, max_w=3.7):
    return VGroup(*[label(l, x, y, size, color, max_w) for l, y in zip(lines, ys)])


# ------------------------------------------------------------------------------------------
@timed("B02")
class B02_Hook(Scene):
    def construct(self):
        tag = label("my test", 0, 3.12, 34, MUTED)
        self.go(.2, FadeIn(tag), rt=.4)
        shell = box(3.9, 2.6, 0, .95, sw=8)
        name = label("my sentence", 0, 1.93, 30, MUTED)
        words = stack(("Spring is a beautiful", "season which succeeds", "winter and precedes", "summer."),
                      0, (1.44, .97, .50, .03), 30)
        c1 = VGroup(shell, name, words)
        self.go(2.6, FadeIn(c1), rt=.5)

        def meter(cy):
            frame = VGroup(box(3.9, 1.2, 0, cy, sw=8), label("AI detector", .55, cy + .27, 32))
            dial, needle = gauge(-1.2, cy - .2, .42)
            return VGroup(frame, dial), needle

        m1, n1 = meter(-1.35)
        self.go(8.9, FadeIn(m1), FadeIn(n1), rt=.5)
        self.go(10.2, point_at(n1, -1.2, -1.55, 85), rt=.6)
        r1 = label("85% AI", .55, -1.62, 40, TEAL)
        self.go(11.1, FadeIn(r1), rt=.3)
        # the sentence has been read: its card folds to its name, and the first result moves up
        self.go(13.0, FadeOut(words), Transform(shell, box(3.9, .8, 0, 2.2, sw=8)), name.animate.move_to([0, 2.2, 0]),
                *[m.animate.shift(UP * 2.2) for m in (m1, n1, r1)], rt=.5)
        c2 = VGroup(box(3.9, 1.4, 0, -.75, sw=8),
                    stack(("a paragraph written", "entirely by AI"), 0, (-.39, -.89), 30, MUTED),
                    bars(0, -1.23, (3.0,)))
        self.go(13.6, FadeIn(c2), rt=.5)
        m2, n2 = meter(-2.25)
        self.go(14.6, FadeIn(m2), FadeIn(n2), rt=.4)
        self.go(16.7, point_at(n2, -1.2, -2.45, 85.6), rt=.6)
        r2 = label("85.6% AI", .55, -2.52, 40, TEAL)
        self.go(17.4, FadeIn(r2), rt=.3)
        same = label("almost the same", 0, 3.12, 36)
        self.go(18.4, FadeOut(tag), rt=.2)
        self.go(18.8, FadeIn(same), rt=.4)
        q = label("can a tool really tell?", 0, 3.12, 32, CRIMSON)
        self.go(20.2, FadeOut(same), rt=.3)
        self.go(20.6, FadeIn(q), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B04")
class B04_NextWord(Scene):
    def construct(self):
        many = card("many detectors", 0, 3.07, w=3.2, h=.62, size=28)
        self.go(.2, FadeIn(many), rt=.4)
        per = card("perplexity", 0, 2.2, w=3.9, h=.76, size=38)
        self.go(1.65, FadeIn(per), rt=.4)
        how = stack(("how surprising the", "word choices are"), 0, (1.45, 1.0), 30, MUTED)
        src = label("source: Stanford study", 0, .50, 30, MUTED)
        self.go(3.0, FadeIn(how), FadeIn(src), rt=.4)
        track = Line([-1.7, -1.6, 0], [1.7, -1.6, 0], stroke_color=PALE, stroke_width=16)
        lo = label("surprising", -1.0, -1.2, 30, MUTED, 1.6)
        hi = label("easy to predict", .65, -1.99, 30, MUTED, 2.4)
        knob = Dot([-1.7, -1.6, 0], radius=.11, color=INK)
        nxt = card("next word: ?", 0, -.4, w=2.9, h=.76, size=36)
        self.go(5.75, FadeIn(VGroup(track, lo, hi, knob)), FadeIn(nxt), rt=.5)
        cells = [card("Spring", -.95, .92, w=1.65, h=.7, size=34), card("is", .39, .92, w=.65, h=.7, size=34),
                 card("a", 1.24, .92, w=.65, h=.7, size=34), card("beautiful", -.9, .04, w=1.85, h=.7, size=34)]
        slot = card("?", 1.02, .04, w=1.65, h=.7, color=TEAL, size=40)
        # the explanation has been read: it makes room for the example sentence
        self.go(8.4, FadeOut(nxt), FadeOut(how), FadeOut(src), rt=.2)
        self.go(8.65, FadeIn(cells[0]), rt=.2)
        self.go(8.9, FadeIn(cells[1]), rt=.2)
        self.go(9.2, FadeIn(cells[2]), rt=.2)
        self.go(9.45, FadeIn(cells[3]), FadeIn(slot), rt=.3)
        season = label("season", 1.02, .04, 36, TEAL, 1.5)
        self.go(10.4, FadeOut(slot[1]), rt=.2)
        self.go(10.65, FadeIn(season), rt=.3)
        easy = label("easy to guess", .8, -.62, 30, TEAL, 1.9)
        self.go(11.1, FadeIn(easy), rt=.3)
        self.go(13.2, knob.animate.move_to([1.7, -1.6, 0]), rt=.6)
        like = card("looks more like AI", 0, -2.62, w=3.5, h=.62, color=CRIMSON, size=30)
        self.go(14.6, FadeIn(like), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
def dots(x, y, n_on, step=.1):
    out = VGroup(*[Dot([x + (i % 10 - 4.5) * step, y + (4.5 - i // 10) * step, 0], radius=.034, color=PALE)
                   for i in range(100)])
    return out, out[:n_on]


@timed("B05")
class B05_OpenAI(Scene):
    def construct(self):
        t1 = VGroup(box(3.9, 1.12, 0, 2.86, sw=8), stack(("OpenAI's own", "detector"), 0, (3.09, 2.63), 32))
        self.go(.25, FadeIn(t1), rt=.4)
        sub = stack(("OpenAI: the company", "behind ChatGPT"), 0, (1.86, 1.38), 30, MUTED)
        self.go(2.5, FadeIn(sub), rt=.4)
        test = stack(("its own tests: a", "challenge set of", "English texts"), 0, (.63, .15, -.35), 30)
        self.go(6.0, FadeIn(test), rt=.5)

        def panel(cy, h, title, ty, n, gy):
            frame = VGroup(box(3.9, h, 0, cy, sw=8), label(title, 0, ty, 30))
            grid, lit = dots(-.85, gy, n, step=.085)
            return VGroup(frame, grid), lit

        DROP = 1.0   # the first result sits lower while it is alone
        # the setup lines have been said: they make room for the two results
        self.go(8.25, FadeOut(sub), FadeOut(test), rt=.3)
        p1, lit1 = panel(.87, 2.5, "correctly flagged", 1.76, 26, 1.07)
        p1.shift(DOWN * DROP)
        self.go(8.6, FadeIn(p1), rt=.4)
        num1 = label("26%", .75, 1.07 - DROP, 60, TEAL, 2.0)
        self.go(10.15, *[d.animate.set_color(TEAL) for d in lit1], FadeIn(num1), rt=.5)
        cap1 = stack(("of AI-written text,", "as likely AI"), 0, (.41 - DROP, -.06 - DROP), 30)
        self.go(11.4, FadeIn(cap1), rt=.4)
        self.go(13.6, *[m.animate.shift(UP * DROP) for m in (p1, num1, cap1)], rt=.5)
        p2, lit2 = panel(-1.75, 2.28, "wrongly labelled AI", -.95, 9, -1.75)
        self.go(14.45, FadeIn(p2), rt=.4)
        cap2 = label("of human writing", 0, -2.56, 30)
        self.go(15.05, FadeIn(cap2), rt=.3)
        num2 = label("9%", .75, -1.75, 60, CRIMSON, 2.0)
        self.go(16.6, *[d.animate.set_color(CRIMSON) for d in lit2], FadeIn(num2), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B06")
class B06_Gone(Scene):
    def construct(self):
        UPBY = 2.05   # the detector panel is tall while it is alone, then moves up to make room for the note
        frame = box(3.9, 5.8, 0, .2, sw=8)
        dial, needle = gauge(0, -.55, .85)
        title = label("OpenAI's detector", 0, 1.01, 36)
        self.go(.15, FadeIn(VGroup(frame, title, dial, needle)), rt=.4)
        down = card("taken down", 0, -1.08, w=2.5, h=.66, color=CRIMSON, size=34)
        self.go(1.0, dial.animate.set_color(PALE), needle.animate.set_color(PALE), FadeIn(down), rt=.5)
        self.go(3.69, Transform(frame, box(3.9, 3.0, 0, 1.93, sw=8)),
                *[m.animate.shift(UP * UPBY) for m in (title, dial, needle, down)], rt=.3)
        note = box(3.9, 3.18, 0, -1.34, sw=8)
        head = label("OpenAI's note says", 0, -.08, 30, MUTED)
        gone = stack(("no longer", "available"), 0, (-.69, -1.35), 46)
        self.go(4.0, FadeIn(VGroup(note, head, gone)), rt=.4)
        why = stack(("due to its low", "rate of accuracy"), 0, (-2.02, -2.55), 36, CRIMSON)
        self.go(4.9, FadeIn(why), rt=.5)
        self.finish()


# ------------------------------------------------------------------------------------------
SENTENCE = "Spring is a beautiful season which succeeds winter and precedes summer."
FULL_W = 3.4                              # the bar for 1,000 characters
SENTENCE_W = FULL_W * len(SENTENCE) / 1000


@timed("B07")
class B07_Short(Scene):
    def construct(self):
        dial, needle = gauge(0, 1.33, .75)
        det = VGroup(box(3.9, 2.35, 0, 2.23, sw=8), stack(("OpenAI's", "detector"), 0, (3.03, 2.48), 36), dial, needle)
        self.go(.15, FadeIn(det), rt=.5)
        bad = VGroup(box(3.9, 1.2, 0, .27, color=CRIMSON, sw=8),
                     stack(("very unreliable", "on short texts"), 0, (.51, -.01), 36))
        bad.shift(DOWN * .45)   # lower while the frame below is still empty
        self.go(2.7, FadeIn(bad), rt=.5)
        self.go(5.05, bad.animate.shift(UP * .45), rt=.18)
        lim = VGroup(box(3.9, 1.22, 0, -1.12, sw=8), stack(("under 1,000", "characters"), 0, (-.80, -1.24), 30),
                     bars(0, -1.54, (FULL_W,), h=.14))
        self.go(5.25, FadeIn(lim), rt=.5)
        left = -FULL_W / 2
        mine = VGroup(box(3.9, 1.0, 0, -2.42, color=TEAL, sw=8), label("my spring sentence", 0, -2.21, 28),
                      bars(left + SENTENCE_W / 2, -2.64, (SENTENCE_W,), color=TEAL, h=.14))
        self.go(7.5, FadeIn(mine), rt=.4)
        n = label("11 words", .5, -2.64, 28, TEAL, 2.0)
        self.go(8.75, FadeIn(n), rt=.3)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B08")
class B08_Study(Scene):
    def construct(self):
        study = card("Stanford study", 0, 3.09, w=2.9, h=.62, size=28)
        self.go(.1, FadeIn(study), rt=.4)
        spots = [(-1.5 + i, 1.38) for i in range(4)] + [(-1.0 + i, .66) for i in range(3)]
        seven = VGroup(*[card("AI?", x, y, w=.8, h=.54, size=28) for x, y in spots])
        self.go(1.2, FadeIn(seven, lag_ratio=.2), rt=1.0)
        cap = stack(("seven widely used", "detectors"), 0, (2.44, 1.98), 30, MUTED)
        self.go(2.5, FadeIn(cap), rt=.3)
        # the seven detectors have been counted: they make room for the two essay cards
        self.go(4.35, FadeOut(seven), FadeOut(cap), rt=.25)
        L = VGroup(box(3.9, 3.50, 0, .80, sw=8), label("91 essays", 0, 2.24, 32))
        self.go(4.7, FadeIn(L), FadeIn(bars(0, .90, (3.0, 2.2), step=.18)), rt=.5)
        who = stack(("by non-native", "English speakers"), 0, (1.75, 1.24), 30, MUTED)
        self.go(6.35, FadeIn(who), rt=.4)
        toefl = label("TOEFL English test", 0, .34, 30)
        self.go(8.65, FadeIn(toefl), rt=.4)
        half = stack(("more than half", "flagged as AI"), 0, (-.12, -.60), 30, CRIMSON)
        self.go(10.3, FadeIn(half), rt=.4)
        R = VGroup(box(3.9, 1.8, 0, -2.05, sw=8), label("US 8th graders", 0, -1.47, 30))
        self.go(13.55, FadeIn(R), FadeIn(bars(0, -1.80, (3.0,))), rt=.5)
        ok = stack(("classified almost", "perfectly"), 0, (-2.17, -2.63), 30, TEAL)
        self.go(15.0, FadeIn(ok), rt=.4)
        self.finish()


# ------------------------------------------------------------------------------------------
@timed("B09")
class B09_WordSwap(Scene):
    def construct(self):
        head = VGroup(box(3.95, .62, 0, 3.08, sw=8), label("only the words changed", 0, 3.08, 30))
        self.go(1.0, FadeIn(head), rt=.4)
        widths = (3.0, 2.7, 2.0)

        def essay(top, h, title):
            return box(3.9, h, 0, top - h / 2, sw=8), label(title, 0, top - .31, 30)

        def flags(y, n):
            return VGroup(*[flag(-1.35 + i * .52, y) for i in range(6)][:n])

        def words(second, third, top, color, third_color=INK):
            return (stack(("ChatGPT:", second), 0, (top, top - .45), 30, TEAL),
                    label(third, 0, top - .93, 30, third_color))

        # the first card, alone: title, text bars, flags, then the change and its effect
        T0 = 1.45
        frame, title = essay(T0, 2.89, "TOEFL essays")
        lb = bars(0, T0 - .67, widths, step=.13, h=.07)
        lf = flags(T0 - 1.22, 6)
        rich, fewer = words("richer words", "far fewer flagged", T0 - 1.66, TEAL)
        self.go(4.4, FadeIn(frame), FadeIn(title), FadeIn(lb), FadeIn(lf), rt=.5)
        self.go(5.7, *[r.animate.set_fill(TEAL) for r in lb[::2]], FadeIn(rich), rt=.5)
        self.go(7.1, FadeOut(lf[2:]), FadeIn(fewer), rt=.5)
        # its text bars have been seen: the card folds up to make room for the second one
        TOP = 2.59
        self.go(8.75, FadeOut(lb), Transform(frame, box(3.9, 2.46, 0, TOP - 1.23, sw=8)),
                title.animate.move_to([0, TOP - .31, 0]), VGroup(lf[0], lf[1]).animate.shift(UP * (TOP - .76 - (T0 - 1.22))),
                rich.animate.shift(UP * (TOP - 1.20 - (T0 - 1.66))),
                fewer.animate.shift(UP * (TOP - 1.20 - (T0 - 1.66))), rt=.45)
        B0 = -.01
        frame2, title2 = essay(B0, 2.89, "8th grade essays")
        rb = bars(0, B0 - .67, widths, step=.13, h=.07)
        rf = flags(B0 - 1.22, 6)
        simple, more = words("simpler words", "far more flagged", B0 - 1.66, TEAL, CRIMSON)
        self.go(9.3, FadeIn(frame2), FadeIn(title2), FadeIn(rb), FadeIn(rf[:1]), rt=.5)
        self.go(10.6, *[r.animate.set_fill(TEAL) for r in rb[1::2]], FadeIn(simple), rt=.5)
        self.go(11.75, FadeIn(rf[1:], lag_ratio=.3), FadeIn(more), rt=.8)
        self.finish()
