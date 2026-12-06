"""Manim beats for the reel `compared-to-what`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Commissioned topic: "How AI is used to predict forest fires", retitled.

TWO primary sources, both read directly and quoted verbatim (see SOURCES.md):
  * Huot et al., "Next Day Wildfire Spread", arXiv:2112.02447v2 -- Table II,
    AUC-PR at 1 km: neural network 28.4, random forest 22.5, logistic
    regression 19.8, persistence 11.5
  * Bennett et al., "Assessment of fire spread predictions from W.I.S.E.",
    Int J Wildland Fire 35(8) WF26072 -- F1 0.259 / 0.498 / 0.539 across
    19,848 burn days of 2,210 fires

B01 splits the commissioned phrase into four distinct problems -- fire danger,
ignition, detection, next-day spread -- and narrows the reel to the last, which
is the only one these sources measure.

The hero is B06: the W.I.S.E. authors' own words that scenarios 2 and 3 assume
burn duration and wind direction are "known ahead of time", selecting the
perimeter that "maximizes F1 score" from 204 candidates per burn day, and that
scenario 3 "serves as a potential upper-bound for performance" "using future
information". So 0.539 is not a forecast score.

Three things the reel refuses to do:
  * call W.I.S.E. an AI model. It is a fire-behaviour simulation engine, used
    here as the operational comparison point.
  * generalise from next-day spread to wildfire prediction at large.
  * claim anything about what a coin flip would score. The base rate is not in
    the readable part of the benchmark paper, and B07 says so.

Two claims were CUT because the W.I.S.E. conclusion could not be read (the page
was readable to ~78,900 of 129,271 characters). B07 states that on screen.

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

B03 (AUC-PR, percent) and B05 (F1) are drawn as SEPARATE bar sets with their own
scale tracks and are never put on a shared axis: they are different metrics on
different tasks, and a shared axis would invite a comparison neither paper
supports.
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


def barset(data, maxw=6.4, fs=20, bh=0.46, gap=0.26):
    """data = [(label, fraction_of_longest, value_text, colour)].

    Bars encode the stated percentages proportionally and nothing else; every
    bar carries its own r in the value text, so the bar is never the only
    evidence on screen.
    """
    labs = [Text(d[0], font=MONO, font_size=fs, color=INK) for d in data]
    vals = [Text(d[2], font=MONO, font_size=fs, color=d[3]) for d in data]
    labw = max(l.width for l in labs)
    valw = max(v.width for v in vals)

    # Build CENTRED on the origin. Laying the rows out from x=0 rightward puts
    # explicit coordinates outside the frame before fit_src() recentres the
    # group, which GATE A rejects -- correctly, since nothing guarantees the
    # recentring happens.
    total = labw + 0.40 + maxw + 0.40 + valw
    x0 = -total / 2.0
    x_bar = x0 + labw + 0.40
    x_val = x_bar + maxw + 0.40
    y0 = (len(data) - 1) * (bh + gap) / 2.0

    rows = VGroup()
    tracks = VGroup()
    for i, ((name, frac, vtext, color), lab, val) in enumerate(zip(data, labs, vals)):
        y = y0 - i * (bh + gap)
        track = RoundedRectangle(width=maxw, height=bh, corner_radius=0.08,
                                 stroke_width=1.5, stroke_color=INK_SOFT,
                                 stroke_opacity=0.70, fill_opacity=0)
        track.move_to([x_bar + maxw / 2.0, y, 0])
        tracks.add(track)
        bar = RoundedRectangle(width=max(0.34, maxw * frac), height=bh,
                               corner_radius=0.08, stroke_width=2.8,
                               stroke_color=color, fill_opacity=0.34, fill_color=color)
        lab.move_to([x0 + labw - lab.width / 2.0, y, 0])
        bar.move_to([x_bar + bar.width / 2.0, y, 0])
        val.move_to([x_val + val.width / 2.0, y, 0])
        rows.add(VGroup(lab, bar, val))
    return rows, tracks



def boxed(rows, accent=INK, pad_x=0.8, pad_y=0.7):
    box = RoundedRectangle(width=rows.width + pad_x, height=rows.height + pad_y,
                           corner_radius=0.12, stroke_width=1.8,
                           stroke_color=accent, fill_opacity=0)
    box.move_to(rows.get_center())
    return VGroup(box, rows)



class B01_FourProblems(Scene):
    """BLUF: 'predict forest fires' is four problems, not one. 28.32s."""

    def construct(self):
        page(self)
        head = kicker("\"PREDICT FOREST FIRES\" IS FOUR DIFFERENT JOBS",
                      "the word predict is doing a lot of work")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        jobs = [
            chip("fire danger — are conditions dangerous this week?", INK,
                 font_size=23, pad=0.44, height=0.58),
            chip("ignition — where will a fire start?", INK,
                 font_size=23, pad=0.44, height=0.58),
            chip("detection — is something burning right now?", INK,
                 font_size=23, pad=0.44, height=0.58),
            chip("spread — where is the edge tomorrow?", TERRA,
                 font_size=23, pad=0.44, height=0.58),
        ]
        mark = chip("only this one is what the benchmarks score", TERRA,
                    font_size=21, pad=0.40, height=0.52)
        line = Text("four different problems, one phrase",
                    font=SANS, font_size=25, color=INK)
        body = fit_src(VGroup(VGroup(*jobs).arrange(DOWN, buff=0.22),
                              mark, line).arrange(DOWN, buff=0.34))
        src = source_line("this reel is about the fourth, and says so before any figure")

        for j in jobs:
            self.play(Create(j[0]), FadeIn(j[1]), run_time=1.4)
            self.wait(0.9)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.0)
        self.play(Create(mark[0]), FadeIn(mark[1]), run_time=1.6)
        self.wait(2.0)
        self.play(FadeIn(line), run_time=1.8)
        self.wait(5.8)

        point = spark("Decide which question you are asking")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.02)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before any figure. 20.25s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS FOR ANY WILDFIRE AI CLAIM",
                      "the second one is the title")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  WHICH PREDICTION\n   IS THIS?", ["danger, ignition,", "detection,",
                                                       "or spread"], accent=INK_SOFT),
            panel("2  COMPARED\n   TO WHAT?", ["every score here is", "a comparison — the",
                                               "baseline is where the", "story hides"], accent=TERRA),
            panel("3  WHAT DOES IT MEAN\n   WHEN FIRE IS RARE?", ["say no everywhere and",
                                                                  "you are right", "almost always"],
                  accent=INK_SOFT),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=2.4)
            self.wait(1.6)

        point = spark("The baseline is where the story hides")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(5.35)


class B03_TheBenchmark(Scene):
    """EVIDENCE: the public benchmark's whole results table. 31.25s."""

    def construct(self):
        page(self)
        head = kicker("THE PUBLIC BENCHMARK — NEXT DAY WILDFIRE SPREAD",
                      "AUC-PR at 1 km · higher is better")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        data = [
            ("neural network", 28.4 / 28.4, "28.4", TERRA),
            ("random forest", 22.5 / 28.4, "22.5", INK),
            ("logistic regression", 19.8 / 28.4, "19.8", INK),
            ("persistence", 11.5 / 28.4, "11.5", INK),
        ]
        bars, tracks = barset(data, maxw=5.8)
        scale = chip("18,545 samples · 1 km cells · continental US, 2012-2020", INK,
                     font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(VGroup(tracks, bars), scale).arrange(DOWN, buff=0.40))
        src = source_line("Huot et al., arXiv:2112.02447 · Table II")

        self.play(Create(tracks), run_time=0.8)
        for r in bars:
            self.play(FadeIn(r[0]), Create(r[1]), FadeIn(r[2]), run_time=1.4)
            self.wait(1.1)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.4)
        self.play(Create(scale[0]), FadeIn(scale[1]), run_time=2.0)
        self.wait(10.1)

        point = spark("Persistence is in the table too")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.05)


class B04_BothReadings(Scene):
    """EVIDENCE: the win is real, and the winner scores 28.4. 33.10s."""

    def construct(self):
        page(self)
        head = kicker("BOTH OF THESE ARE TRUE",
                      "and dropping either one is how this gets misreported")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        won = panel("the win is real", [
            "+8.6 over logistic regression",
            "+16.9 over persistence",
        ], accent=INK, min_w=5.2, fs=20, title_fs=23)
        small = panel("and the winner scores", [
            "28.4%",
            "area under the precision-recall curve",
        ], accent=TERRA, min_w=5.2, fs=20, title_fs=23)
        pair = VGroup(won, small).arrange(RIGHT, buff=0.42, aligned_edge=UP)

        prec = panel("on precision alone", [
            "neural network      33.6",
            "logistic regression 32.5",
            "the paper: \"nearly the same precision\"",
        ], accent=INK, min_w=8.0, fs=19, title_fs=22)

        closing = Text("the best of four weak predictors on a hard problem",
                       font=SANS, font_size=25, color=INK)

        body = fit_src(VGroup(pair, prec, closing).arrange(DOWN, buff=0.32))
        src = source_line("Huot et al. · Table II and §V-A")

        self.play(Create(won[0]), FadeIn(won[1]), run_time=2.0)
        self.play(Create(small[0]), FadeIn(small[1]), run_time=2.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(prec[0]), FadeIn(prec[1]), run_time=2.2)
        self.wait(6.0)
        self.play(FadeIn(closing), run_time=2.0)
        self.wait(9.9)

        point = spark("A real win, at 28.4%")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.10)


class B05_TheOperationalModel(Scene):
    """EVIDENCE: the operational system's three scenarios. 28.18s."""

    def construct(self):
        page(self)
        head = kicker("AN OPERATIONAL MODEL, ASSESSED AT SCALE",
                      "W.I.S.E. · a fire-behaviour simulator, not a neural network")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        data = [
            ("default parameters", 0.259 / 0.539, "F1  0.259", INK),
            ("+ burn duration known", 0.498 / 0.539, "F1  0.498", INK),
            ("+ wind direction known", 0.539 / 0.539, "F1  0.539", TERRA),
        ]
        bars, tracks = barset(data, maxw=5.4)
        scale = chip("19,848 burn days · 2,210 wildfires · 2014-2024", INK,
                     font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(VGroup(tracks, bars), scale).arrange(DOWN, buff=0.40))
        src = source_line("Bennett et al., Int J Wildland Fire 35(8) · Table 1, per burn day")

        self.play(Create(tracks), run_time=0.8)
        for r in bars:
            self.play(FadeIn(r[0]), Create(r[1]), FadeIn(r[2]), run_time=1.5)
            self.wait(1.3)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.4)
        self.play(Create(scale[0]), FadeIn(scale[1]), run_time=2.0)
        self.wait(8.6)

        point = spark("Two of those are given answers")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.08)


class B06_WhatTheScoreCosts(Scene):
    """HERO: the hindsight, in the authors' own words. 36.73s."""

    def construct(self):
        page(self)
        head = kicker("WHAT THE BETTER SCORE COSTS",
                      "quoted from the paper that reports it")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        quote = panel("the authors, on scenarios 2 and 3", [
            "\"assumes the amount of daily burning is",
            "perfectly known beforehand\"",
            "\"assumes that the optimal burn duration and",
            "wind direction are known ahead of time\"",
        ], accent=INK, min_w=8.6, fs=19, title_fs=22)

        f1 = chip("204 candidate perimeters", INK, font_size=20, pad=0.38, height=0.50)
        fa = Text("→", font=SERIF, font_size=28, color=INK_SOFT)
        f2 = chip("pick the one that maximises F1", INK, font_size=20, pad=0.38, height=0.50)
        fb = Text("→", font=SERIF, font_size=28, color=INK_SOFT)
        f3 = chip("against what actually burned", TERRA, font_size=20, pad=0.38, height=0.50)
        flow = VGroup(f1, fa, f2, fb, f3).arrange(RIGHT, buff=0.22)

        upper = chip("their phrase: \"a potential upper-bound for performance\"", TERRA,
                     font_size=21, pad=0.40, height=0.52)

        body = fit_src(VGroup(quote, flow, upper).arrange(DOWN, buff=0.32))
        src = source_line("Bennett et al. · Methods, assessment methodology")

        self.play(Create(quote[0]), run_time=1.4)
        self.play(FadeIn(quote[1]), run_time=3.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        for f in (f1, fa, f2, fb, f3):
            self.play(FadeIn(f), run_time=0.54)
        self.wait(3.0)
        self.play(Create(upper[0]), FadeIn(upper[1]), run_time=2.4)
        self.wait(14.5)

        point = spark("0.539 is not a forecast")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.03)


class B07_TheLimits(Scene):
    """FALSIFIABILITY: three limits, the first one cost the reel two claims. 37.01s."""

    def construct(self):
        page(self)
        head = kicker("THE LIMITS",
                      "the first one took two claims out of this video")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        r1 = VGroup(hollow(color=TERRA), panel("I could not finish reading one source", [
            "the W.I.S.E. conclusion was unreachable — two claims",
            "I had seen summarised are not in this video",
        ], accent=TERRA, min_w=8.6, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r2 = VGroup(hollow(), panel("their sentence against their table", [
            "\"at least 6% lower than the neural network\"",
            "28.4 - 22.5 = 5.9",
        ], accent=INK, min_w=8.6, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r3 = VGroup(hollow(), panel("no base rate, so no coin flip", [
            "how rare a next-day fire cell is was not in the",
            "readable text — so I cannot tell you what random scores",
        ], accent=INK, min_w=8.6, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        rows = VGroup(r1, r2, r3).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        body = fit_src(rows)
        src = source_line("a source you cannot finish is a limit on the claim")

        self.play(Create(r1[0]), FadeIn(r1[1]), run_time=2.2)
        self.wait(2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.play(Create(r2[0]), FadeIn(r2[1]), run_time=2.2)
        self.wait(2.6)
        self.play(Create(r3[0]), FadeIn(r3[1]), run_time=2.2)
        self.wait(19.3)

        point = spark("What I could not read is not evidence")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.01)


class B08_Verdict(Scene):
    """VERDICT: the rubric scored, then both sides. 37.63s."""

    def construct(self):
        page(self)
        head = kicker("SCORED",
                      "three questions, three answers")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("which prediction:  next-day spread, not ignition"),
            tickrow("compared to what:  persistence · and to itself with hindsight"),
            tickrow("rare events:  both papers use precision-recall, not accuracy"),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)

        good = panel("BE EXCITED", ["a public benchmark that ships",
                                    "a persistence baseline, and an",
                                    "operational model assessed over",
                                    "19,848 burn days"],
                     accent=INK, min_w=5.4, fs=19, title_fs=23)
        bad = panel("BE SCEPTICAL", ["of any wildfire AI number",
                                     "quoted without its baseline —",
                                     "on this evidence that is where",
                                     "the result actually lives"],
                    accent=TERRA, min_w=5.4, fs=19, title_fs=23)
        pair = VGroup(good, bad).arrange(RIGHT, buff=0.44, aligned_edge=UP)

        body = fit_src(VGroup(rows, pair).arrange(DOWN, buff=0.38))
        src = source_line("both sources read directly · see SOURCES.md")

        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.4)
            self.wait(1.2)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(good[0]), FadeIn(good[1]), run_time=2.6)
        self.wait(2.6)
        self.play(Create(bad[0]), FadeIn(bad[1]), run_time=2.6)
        self.wait(13.1)

        point = spark("Compared to what?")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.03)
