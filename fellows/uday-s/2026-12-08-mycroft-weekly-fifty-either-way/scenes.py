"""Manim beats for the reel `mycroft-weekly-fifty-either-way`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Subject: mycroft @ 2aa82a3 on branch feat/retail-anxiety-index-week1
(2026-12-08). Episode 16 -- a BUILD week rather than a defect hunt: a frozen
sample corpus and step 1 for a recipe nobody had started.

The finding: the original workflow's Signal Aggregator returns 50 -- the exact
middle of its own 0-100 scale -- whenever it has no posts to average. So a
subreddit that scored 50 and a subreddit whose source file did not parse are
indistinguishable in the output.

Verification, all read-only on the mycroft tree. Two things WERE executed, both
safe and both checked first:
  * the recipe's own self-test, whose docstring states it works in a temp
    directory outside the repository; `git status` was checked afterwards and
    the tree was unchanged (the pre-existing .gitignore edit is not mine).
  * my OWN copy of the aggregator's two fallback lines, in a scratch file
    outside the repository. Nothing from mycroft ran there.
`npm run verify` was NOT run -- conformance compiles Python and would leave
__pycache__ -- so its passing is attributed to the commit, not reproduced.

B09 corrects the commit message twice:
  * it says six deliberate breaks. There are six, and they produce SEVEN
    assertions: break 5 is tested two ways, a live envelope and no envelope.
  * it says 82 recipes nobody had begun. That is a conjunction over scripts,
    commits, data, logs and branches. I reproduced only the script half: 91
    recipes have none of their declared step scripts on disk (6 -> 7 recipes
    have at least one, after this commit). 82 is bounded by that, not shown.

NO LaTeX anywhere (dvisvgm absent).

Layout, per the rule this series converged on. GATE V scores `cover` as the ink
BOUNDING BOX over the safe area, so:
  * the fitted body must FILL its band -- fit_src() centres the group in a
    4.2-unit band, and a group much wider than ~2.9:1 comes back height-starved
    with dead bands top and bottom. Keep panel lines short.
  * the citation strip is the lowest element on the frame, so it lands by ~45%
    of each beat or the midpoint QC frame reads as half-empty.
  * faint ink drags the contrast metric down; one accent colour, the rest INK.
  * compose every label INTO the fitted group before fitting.
"""
import glob
import os

import manimpango
from manim import (
    DOWN, LEFT, RIGHT, UP, Create, FadeIn, Line, RoundedRectangle, Scene, Text,
    VGroup,
)

_TOOLKIT_FONTS = os.environ.get(
    "ART_FONT_DIR",
    "D:/Projects/brutalist.art/.claude/worktrees/video-creation-setup-4c85fe/runtime/fonts",
)
for _ttf in glob.glob(os.path.join(_TOOLKIT_FONTS, "**", "*.ttf"), recursive=True):
    manimpango.register_font(os.path.abspath(_ttf))

_FAMS = set(manimpango.list_fonts())
SERIF = "EB Garamond" if "EB Garamond" in _FAMS else "Georgia"
SANS = "Inter 28pt" if "Inter 28pt" in _FAMS else "Segoe UI"
MONO = "Consolas" if "Consolas" in _FAMS else "Courier New"

CREAM = "#FAF9F5"
INK = "#3D3929"
INK_SOFT = "#6B6559"
TERRA = "#D97757"

BODY_TOP = 2.25
BODY_BOTTOM = -2.45
BODY_W = 12.0
BODY_H = BODY_TOP - BODY_BOTTOM
SRC_BOTTOM = -1.95


def page(scene):
    scene.camera.background_color = CREAM


def kicker(text, sub=None):
    k = Text(text, font=SANS, font_size=22, color=INK_SOFT).to_edge(UP, buff=0.72)
    k.to_edge(LEFT, buff=0.9)
    rule = Line(k.get_left() + DOWN * 0.28, k.get_left() + RIGHT * 12.0 + DOWN * 0.28,
                stroke_width=1.4, color=INK_SOFT)
    grp = VGroup(k, rule)
    if sub:
        s = Text(sub, font=MONO, font_size=19, color=INK_SOFT)
        s.next_to(rule, DOWN, buff=0.20).align_to(k, LEFT)
        grp.add(s)
    return grp


def spark(text):
    return Text(text, font=SERIF, font_size=37, color=TERRA).to_edge(DOWN, buff=0.62)


def source_line(text):
    return Text(text, font=MONO, font_size=16, color=INK_SOFT).to_edge(DOWN, buff=1.55)


def _fit(group, w, h, centre_y, grow=1.9):
    if group.width <= 0 or group.height <= 0:
        return group
    k = min(w / group.width, h / group.height)
    k = min(k, grow) if k > 1 else k
    group.scale(k)
    group.move_to([0, centre_y, 0])
    return group


def fit(group, w=BODY_W, h=BODY_H):
    return _fit(group, w, h, (BODY_TOP + BODY_BOTTOM) / 2)


def fit_src(group, w=BODY_W):
    return _fit(group, w, BODY_TOP - SRC_BOTTOM, (BODY_TOP + SRC_BOTTOM) / 2)


def tick(color=INK):
    return VGroup(
        Line([-0.10, 0.02, 0], [-0.02, -0.09, 0], stroke_width=3.2, color=color),
        Line([-0.02, -0.09, 0], [0.13, 0.13, 0], stroke_width=3.2, color=color),
    )


def crossmark(color=TERRA):
    """Sits BESIDE or BETWEEN. Never drawn through text."""
    return VGroup(
        Line([-0.10, 0.10, 0], [0.10, -0.10, 0], stroke_width=3.2, color=color),
        Line([-0.10, -0.10, 0], [0.10, 0.10, 0], stroke_width=3.2, color=color),
    )


def hollow(size=0.24, color=INK_SOFT, stroke=1.8):
    return RoundedRectangle(width=size, height=size, corner_radius=0.04,
                            stroke_width=stroke, stroke_color=color, fill_opacity=0)


def chip(label, color, font_size=19, pad=0.32, height=0.36):
    t = Text(label, font=MONO, font_size=font_size, color=color)
    box = RoundedRectangle(width=t.width + pad, height=height, corner_radius=0.07,
                           stroke_width=1.5, stroke_color=color, fill_opacity=0)
    box.move_to(t.get_center())
    return VGroup(box, t)


def panel(title, lines, accent=INK_SOFT, min_w=4.4, fs=20, title_fs=24):
    lines = [l for l in lines if l.strip()]
    t = Text(title, font=SANS, font_size=title_fs, color=accent)
    body = VGroup(*[Text(l, font=MONO, font_size=fs, color=INK) for l in lines])
    body.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    inner = VGroup(t, body).arrange(DOWN, buff=0.30, aligned_edge=LEFT)
    box = RoundedRectangle(width=max(min_w, inner.width + 0.8),
                           height=inner.height + 0.8, corner_radius=0.12,
                           stroke_width=1.8, stroke_color=accent, fill_opacity=0)
    box.move_to(inner.get_center())
    return VGroup(box, inner)


def stat(figure, caption_lines, accent=INK, fig_fs=50, cap_fs=18, min_w=3.8):
    f = Text(figure, font=SERIF, font_size=fig_fs, color=accent)
    caps = VGroup(*[Text(c, font=MONO, font_size=cap_fs, color=INK_SOFT)
                    for c in caption_lines])
    caps.arrange(DOWN, buff=0.14)
    inner = VGroup(f, caps).arrange(DOWN, buff=0.22)
    box = RoundedRectangle(width=max(min_w, inner.width + 0.6),
                           height=inner.height + 0.56, corner_radius=0.12,
                           stroke_width=1.8, stroke_color=accent, fill_opacity=0)
    box.move_to(inner.get_center())
    return VGroup(box, inner)




def tickrow(text, color=INK, fs=20):
    return VGroup(tick(color), Text(text, font=MONO, font_size=fs, color=INK)).arrange(
        RIGHT, buff=0.26)


def connector(height=0.32):
    return Line([0, 0, 0], [0, -height, 0], stroke_width=1.6, color=INK_SOFT)


def boxed(rows, accent=INK, pad_x=0.8, pad_y=0.7):
    box = RoundedRectangle(width=rows.width + pad_x, height=rows.height + pad_y,
                           corner_radius=0.12, stroke_width=1.8,
                           stroke_color=accent, fill_opacity=0)
    box.move_to(rows.get_center())
    return VGroup(box, rows)




class B01_TheSetup(Scene):
    """PROBLEM: a recipe nobody had begun, measured before it was built. 29.56s."""

    def construct(self):
        page(self)
        head = kicker("A RECIPE NOBODY HAD STARTED",
                      "2aa82a3 · feat/retail-anxiety-index-week1")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        steps = [
            chip("three investing subreddits", INK, font_size=23, pad=0.44, height=0.56),
            chip("1A · clean the titles", INK, font_size=23, pad=0.44, height=0.56),
            chip("1B · filter the titles", INK, font_size=23, pad=0.44, height=0.56),
            chip("keyword pre-scorer", INK, font_size=23, pad=0.44, height=0.56),
            chip("a model, five questions", INK, font_size=23, pad=0.44, height=0.56),
            chip("one anxiety index, 0-100", TERRA, font_size=23, pad=0.44, height=0.56),
        ]
        flow = VGroup(*steps).arrange(DOWN, buff=0.18)
        note = chip("its own code was run over invented fixtures first", TERRA,
                    font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(flow, note).arrange(DOWN, buff=0.34))
        src = source_line("no step script, no data, no log entry, no branch")

        for s in steps:
            self.play(Create(s[0]), FadeIn(s[1]), run_time=1.0)
            self.wait(0.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.0)
        self.play(Create(note[0]), FadeIn(note[1]), run_time=2.0)
        self.wait(10.0)

        point = spark("Measure it before you replace it")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before the evidence. 19.97s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS FOR ANY PIPELINE ENDING IN ONE NUMBER",
                      "ask these before you put it on a dashboard")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  MEASUREMENT,\n   OR DEFAULT?", ["if the output cannot", "tell them apart,",
                                                      "every reading is", "ambiguous"], accent=TERRA),
            panel("2  WHAT IF A SOURCE\n   VANISHES?", ["does the number move,", "or stay plausible"],
                  accent=INK_SOFT),
            panel("3  WERE THE DEFECTS\n   WRITTEN FIRST?", ["a corpus invented after", "the fact tests what",
                                                             "you already built"], accent=INK_SOFT),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=2.2)
            self.wait(1.6)

        point = spark("A default in range hides inside the data")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(5.67)


class B05_TheCollision(Scene):
    """HERO: the collision reproduced standalone. 30.80s."""

    def construct(self):
        page(self)
        head = kicker("THE SAME TWO LINES, RUN ON THREE CASES",
                      "a scratch file · nothing from mycroft ran")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        p1 = panel("A · stocks has NO posts", [
            "wallstreetbets 46  investing 54  stocks 50",
            "postCount 2",
        ], accent=INK, min_w=8.6, fs=19, title_fs=22)
        p2 = panel("B · stocks measured at 50", [
            "wallstreetbets 46  investing 54  stocks 50",
            "postCount 3",
        ], accent=INK, min_w=8.6, fs=19, title_fs=22)
        p3 = panel("C · every source failed", [
            "wallstreetbets 50  investing 50  stocks 50",
            "anxietyScore 50  ·  postCount 0",
        ], accent=TERRA, min_w=8.6, fs=19, title_fs=22)

        body = fit_src(VGroup(p1, p2, p3).arrange(DOWN, buff=0.28))
        src = source_line("the aggregator's two fallbacks, copied verbatim and run")

        self.play(Create(p1[0]), FadeIn(p1[1]), run_time=2.4)
        self.wait(1.6)
        self.play(Create(p2[0]), FadeIn(p2[1]), run_time=2.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(Create(p3[0]), FadeIn(p3[1]), run_time=2.6)
        self.wait(12.5)

        point = spark("A total collapse reports as calm")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.00)


class B06_TheRealCorpora(Scene):
    """the same collision in the two fixture sets. 22.68s."""

    def construct(self):
        page(self)
        head = kicker("AND THAT IS WHAT THE TWO CORPORA PRODUCE",
                      "one of them is missing a third of its sources")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        clean = panel("clean set", [
            "3 of 3 files read",
            "24 posts",
            "index 50  — a real average",
        ], accent=INK, min_w=5.0, fs=20, title_fs=23)
        eq = Text("=", font=SERIF, font_size=46, color=TERRA)
        bad = panel("defective set", [
            "2 of 3 files read",
            "10 posts",
            "index 50  — same number",
        ], accent=TERRA, min_w=5.0, fs=20, title_fs=23)
        pair = VGroup(clean, eq, bad).arrange(RIGHT, buff=0.38)

        note = chip("a truncated file, 14 posts fewer, and the headline did not move", TERRA,
                    font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(pair, note).arrange(DOWN, buff=0.40))
        src = source_line("fixture-manifest.json · original_behaviour")

        self.play(Create(clean[0]), FadeIn(clean[1]), run_time=2.0)
        self.play(FadeIn(eq), run_time=0.6)
        self.play(Create(bad[0]), FadeIn(bad[1]), run_time=2.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(note[0]), FadeIn(note[1]), run_time=2.0)
        self.wait(7.2)

        point = spark("The number did not move")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(1.98)


class B07_TheSilentCascade(Scene):
    """the filtering that produced those ten posts, all unreported. 27.15s."""

    def construct(self):
        page(self)
        head = kicker("HOW IT GETS DOWN TO TEN",
                      "every drop below is silent — nothing is reported")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        c1 = chip("15 posts arrive", INK, font_size=23, pad=0.44, height=0.56)
        c2 = chip("12 after 1A  — crosspost, no data object, no title", INK,
                  font_size=23, pad=0.44, height=0.56)
        c3 = chip("10 after 1B  — a 3-word title, a ticker-and-emoji title", INK,
                  font_size=23, pad=0.44, height=0.56)
        flow = VGroup(c1, connector(0.26), c2, connector(0.26), c3).arrange(DOWN, buff=0.16)

        t1 = chip("\"1.2k\" becomes null, silently", TERRA, font_size=20, pad=0.38, height=0.50)
        t2 = chip("YOLO and WSB extracted as tickers", TERRA, font_size=20, pad=0.38, height=0.50)
        tags = VGroup(t1, t2).arrange(RIGHT, buff=0.30)

        body = fit_src(VGroup(flow, tags).arrange(DOWN, buff=0.40))
        src = source_line("recorded in the manifest, by running node 1A and 1B unchanged")

        for c in (c1, c2, c3):
            self.play(Create(c[0]), FadeIn(c[1]), run_time=1.2)
            self.wait(0.9)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.4)
        self.play(Create(t1[0]), FadeIn(t1[1]), Create(t2[0]), FadeIn(t2[1]), run_time=2.2)
        self.wait(10.3)

        point = spark("Five posts left without a word")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.05)


class B08_DefectsFirst(Scene):
    """the method: the defect catalogue written before the code. 21.74s."""

    def construct(self):
        page(self)
        head = kicker("THE DEFECTS WERE WRITTEN DOWN FIRST",
                      "each names the step and field that must catch it")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cat = panel("15 planted defects, D01-D15", [
            "unparseable file · malformed row",
            "missing field · duplicates · type violation",
            "stale timestamp · range violation",
            "suspect ticker · empty bucket",
        ], accent=INK, min_w=6.4, fs=19, title_fs=22)

        steps = VGroup(
            tickrow("step 1  built", INK),
            VGroup(hollow(), Text("step 3   5 defects due", font=MONO, font_size=20,
                                  color=INK)).arrange(RIGHT, buff=0.26),
            VGroup(hollow(), Text("step 4   8 defects due", font=MONO, font_size=20,
                                  color=INK)).arrange(RIGHT, buff=0.26),
            VGroup(hollow(), Text("step 5   2 defects due", font=MONO, font_size=20,
                                  color=INK)).arrange(RIGHT, buff=0.26),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        col = boxed(steps, accent=TERRA)

        pair = VGroup(cat, col).arrange(RIGHT, buff=0.42, aligned_edge=UP)
        note = chip("written before the code that has to find them", TERRA,
                    font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(pair, note).arrange(DOWN, buff=0.36))
        src = source_line("fixture-manifest.json · expected_detection on all 15")

        self.play(Create(cat[0]), FadeIn(cat[1]), run_time=2.4)
        self.play(Create(col[0]), FadeIn(col[1]), run_time=2.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.6)
        self.play(Create(note[0]), FadeIn(note[1]), run_time=2.0)
        self.wait(6.4)

        point = spark("You cannot declare those steps done")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)


class B09_TheRecount(Scene):
    """FALSIFIABILITY: one run, two corrections to my own commit. 32.16s."""

    def construct(self):
        page(self)
        head = kicker("THE RECOUNT",
                      "two corrections to the commit message I wrote")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("self-test run here: 30/30, and the repo was unchanged after"),
            tickrow("D01 really is unparseable — 144 bytes, unterminated string"),
            tickrow("1 of 6 declared step scripts exists"),
            tickrow("24 clean posts, 8 per subreddit · 15 defects, D01-D15"),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        box = boxed(rows, accent=INK)

        misses = panel("and two I got wrong", [
            "\"six deliberate breaks\" — six, but SEVEN assertions:",
            "break 5 is tested twice (live envelope, no envelope)",
            "\"82 recipes nobody had begun\" — I can only bound it:",
            "91 have no declared step script on disk",
        ], accent=TERRA, min_w=9.2, fs=19, title_fs=22)

        body = fit_src(VGroup(box, misses).arrange(DOWN, buff=0.36))
        src = source_line("82 is a stricter conjunction — commits, data, logs, branches")

        self.play(Create(box[0]), run_time=1.0)
        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.1)
            self.wait(0.8)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(misses[0]), run_time=1.2)
        self.play(FadeIn(misses[1]), run_time=1.6)
        self.wait(11.8)

        point = spark("Bound what you cannot reproduce")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)
