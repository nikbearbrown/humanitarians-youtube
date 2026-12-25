"""Manim beats for the reel `the-coach-was-a-person`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Commissioned topic: "Managing spending with help of AI", retitled.

ONE primary source, and every figure comes from it: the CFPB's October 2016
report "Financial coaching: A strategy to improve financial well-being". The
fetch returned PDF binary, so the file the harness saved locally was extracted
with `pdftotext -layout` and read as text.

The report presents a randomised evaluation it credits to Theodos et al. (2015),
Urban Institute. Every dollar figure here is therefore the Urban Institute's
finding, reported by CFPB, and B06 says so on screen.

The finding: the intervention with randomised, dollar-level evidence behind it
is a human coach. In the report's own words the coach asks questions, helps
co-develop a plan, and continues "holding clients accountable to their financial
plans" -- and does not promote financial products. That is a relationship.

NOTHING in this reel is evidence about AI. The one paper matching the brief
exactly ("Effects of AI Personalized Financial Coaching...") is a design-stage
abstract with no results, in a venue with no publisher named, no indexing, an
author-paid APC and adult-content spam injected into every page. B05 shows that
assessment rather than leaving a silent gap.

A second source could not be read at all: the ScienceDirect trial of a budgeting
app for youth returned HTTP 403. So no app evidence appears in either direction,
and B06 states that the asymmetry reflects what I could reach, not what exists.

There are deliberately NO BAR CHARTS in this reel. The figures are a percentage
of deposits, two dollar amounts and a credit-score delta, from two different
programmes; a shared scale would be false. They are labelled figure rows, each
keeping its own unit.

NO LaTeX anywhere (dvisvgm absent).

Layout, per the rule this series converged on. GATE V scores `cover` as the ink
BOUNDING BOX over the safe area, so:
  * the fitted body must FILL its band -- fit_src() centres the group in a
    4.2-unit band, and a group much wider than ~2.9:1 comes back height-starved.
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




class B01_ThreeThings(Scene):
    """BLUF: three products sold under one heading. 20.69s."""

    def construct(self):
        page(self)
        head = kicker("THREE DIFFERENT THINGS, ONE HEADING",
                      "and the evidence behind them is not equal")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = [
            chip("information \u2014 a course, an article, a chatbot", INK,
                 font_size=23, pad=0.44, height=0.60),
            chip("a tool \u2014 an app that categorises and budgets", INK,
                 font_size=23, pad=0.44, height=0.60),
            chip("coaching \u2014 a person, working your goals, for months", TERRA,
                 font_size=23, pad=0.44, height=0.60),
        ]
        line = Text("not three grades of one thing \u2014 three interventions",
                    font=SANS, font_size=25, color=INK)
        body = fit_src(VGroup(VGroup(*rows).arrange(DOWN, buff=0.22),
                              line).arrange(DOWN, buff=0.36))
        src = source_line("only one of these has a randomised dollar-level trial")

        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.4)
            self.wait(1.0)
        self.play(FadeIn(src), run_time=0.9)
        self.wait(2.2)
        self.play(FadeIn(line), run_time=1.8)
        self.wait(3.6)

        point = spark("Which one is the evidence about?")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.09)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before any figure. 16.64s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS BEFORE YOU BELIEVE ANY OF IT",
                      "the third one is where this ends up")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  WHO OR WHAT\n   DELIVERED IT?", ["a person, an app,", "or a model"],
                  accent=INK_SOFT),
            panel("2  BEHAVIOUR,\n   OR DOLLARS?", ["a bank balance,", "or a survey about",
                                                    "how you feel"], accent=INK_SOFT),
            panel("3  RESULTS FOR THE\n   THING BEING\n   SOLD TO YOU?", ["not for its",
                                                                          "respectable cousin"],
                  accent=TERRA),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=1.9)
            self.wait(1.2)

        point = spark("Results for the thing being sold")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(4.44)


class B03_WhatCoachingDid(Scene):
    """EVIDENCE: the measured dollar outcomes. 35.56s."""

    def construct(self):
        page(self)
        head = kicker("RANDOMLY ASSIGNED TO BE OFFERED COACHING",
                      "The Financial Clinic \u00b7 against a control group")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        figs = panel("measured against controls", [
            "32%   more deposits into savings",
            "36%   more likely to use a spending plan",
            "+$1,187   savings account balance",
            "\u2212$633   past-due debt in collections",
            "+21   credit score points",
        ], accent=INK, min_w=6.4, fs=19, title_fs=22)
        ctx = panel("who these clients were", [
            "average income   $22,110",
            "savings at baseline   $2,654",
        ], accent=INK_SOFT, min_w=4.2, fs=19, title_fs=22)
        pair = VGroup(figs, ctx).arrange(RIGHT, buff=0.42, aligned_edge=UP)

        branches = chip("at a second programme, Branches: total debt fell $10,644", TERRA,
                        font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(pair, branches).arrange(DOWN, buff=0.38))
        src = source_line("CFPB 2016, reporting an Urban Institute evaluation")

        self.play(Create(figs[0]), FadeIn(figs[1]), run_time=2.8)
        self.play(Create(ctx[0]), FadeIn(ctx[1]), run_time=2.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(Create(branches[0]), FadeIn(branches[1]), run_time=2.2)
        self.wait(21.2)

        point = spark("Bank balances, not a survey")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)


class B04_WhatTheCoachDoes(Scene):
    """HERO: what the thing that worked actually was. 33.74s."""

    def construct(self):
        page(self)
        head = kicker("AND WHAT WAS THE COACH, EXACTLY?",
                      "the report's own words")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        quote = panel("CFPB, on what financial coaching is", [
            "\"By asking insightful questions, the coach uses his or",
            "her knowledge ... to help clients set or refine goals\"",
            "\"the client and coach work together to co-develop plans\"",
            "\"holding clients accountable to their financial plans\"",
        ], accent=INK, min_w=9.0, fs=19, title_fs=22)

        c1 = chip("asks questions", TERRA, font_size=20, pad=0.36, height=0.48)
        c2 = chip("co-develops the plan", TERRA, font_size=20, pad=0.36, height=0.48)
        c3 = chip("holds you accountable", TERRA, font_size=20, pad=0.36, height=0.48)
        c4 = chip("sells you nothing", TERRA, font_size=20, pad=0.36, height=0.48)
        chips = VGroup(c1, c2, c3, c4).arrange(RIGHT, buff=0.22)

        line = Text("that is a relationship, not a feature",
                    font=SANS, font_size=25, color=INK)
        body = fit_src(VGroup(quote, chips, line).arrange(DOWN, buff=0.34))
        src = source_line("\"coaches do not typically suggest or promote specific products\"")

        self.play(Create(quote[0]), run_time=1.4)
        self.play(FadeIn(quote[1]), run_time=3.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        for c in (c1, c2, c3, c4):
            self.play(FadeIn(c), run_time=0.7)
        self.wait(3.0)
        self.play(FadeIn(line), run_time=2.0)
        self.wait(12.2)

        point = spark("Somebody came back and asked")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)


class B05_TheAIPaper(Scene):
    """EVIDENCE: the AI study, and why nothing from it is shown. 36.71s."""

    def construct(self):
        page(self)
        head = kicker("SO WHAT ABOUT DOING THAT WITH AI?",
                      "there is exactly one paper that matches the question")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        paper = panel("\"AI Personalized Financial Coaching\u2026\", 2026", [
            "a three-arm randomised trial:",
            "AI coaching app  vs  non-AI budgeting app  vs  control",
        ], accent=INK, min_w=8.6, fs=19, title_fs=22)

        miss = VGroup(
            VGroup(crossmark(TERRA), Text("no results", font=MONO, font_size=21,
                                          color=INK)).arrange(RIGHT, buff=0.24),
            VGroup(crossmark(TERRA), Text("no sample size", font=MONO, font_size=21,
                                          color=INK)).arrange(RIGHT, buff=0.24),
            VGroup(crossmark(TERRA), Text("no effect sizes", font=MONO, font_size=21,
                                          color=INK)).arrange(RIGHT, buff=0.24),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)

        venue = chip("no publisher named \u00b7 no indexing \u00b7 author-paid fee \u00b7 spam on every page",
                     TERRA, font_size=20, pad=0.38, height=0.50)
        body = fit_src(VGroup(paper, miss, venue).arrange(DOWN, buff=0.34))
        src = source_line("it describes an analysis plan \u00b7 no figure from it is in this video")

        self.play(Create(paper[0]), FadeIn(paper[1]), run_time=2.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        for m in miss:
            self.play(Create(m[0]), FadeIn(m[1]), run_time=1.1)
            self.wait(0.8)
        self.wait(3.0)
        self.play(Create(venue[0]), FadeIn(venue[1]), run_time=2.4)
        self.wait(14.3)

        point = spark("A design is not a result")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.01)


class B06_FourLimits(Scene):
    """FALSIFIABILITY: four limits, including a source I could not open. 41.53s."""

    def construct(self):
        page(self)
        head = kicker("FOUR LIMITS",
                      "the last one is why this comparison is one-sided")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        r1 = VGroup(hollow(), panel("I read a summary, not the trial", [
            "CFPB reports it; the randomised evaluation is",
            "Theodos et al., Urban Institute \u2014 the credit is theirs",
        ], accent=INK, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r2 = VGroup(hollow(), panel("who it is about", [
            "low-income US adults at two named programmes",
        ], accent=INK, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r3 = VGroup(hollow(), panel("intention-to-treat", [
            "the effect of being OFFERED coaching, not of completing it",
        ], accent=INK, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r4 = VGroup(hollow(color=TERRA), panel("a source I could not open", [
            "the app trial returned HTTP 403 \u2014 so no app evidence",
            "appears either way. the asymmetry is my reach, not a fact.",
        ], accent=TERRA, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        rows = VGroup(r1, r2, r3, r4).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        body = fit_src(rows)
        src = source_line("what I could not read does not appear, in either direction")

        self.play(Create(r1[0]), FadeIn(r1[1]), run_time=2.2)
        self.wait(2.2)
        self.play(FadeIn(src), run_time=1.0)
        self.play(Create(r2[0]), FadeIn(r2[1]), run_time=2.2)
        self.wait(2.2)
        self.play(Create(r3[0]), FadeIn(r3[1]), run_time=2.2)
        self.wait(2.2)
        self.play(Create(r4[0]), FadeIn(r4[1]), run_time=2.4)
        self.wait(20.0)

        point = spark("One-sided by reach, not by fact")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.03)


class B07_Verdict(Scene):
    """VERDICT: scored, then both sides. 38.16s."""

    def construct(self):
        page(self)
        head = kicker("SCORED",
                      "three questions, three answers")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("what delivered it:  a person, over months"),
            tickrow("behaviour or dollars:  balances, collections, credit files"),
            tickrow("results for AI coaching:  none I could find and cite", TERRA),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)

        good = panel("BE EXCITED", ["a model can explain, categorise",
                                    "and draft a plan at a cost that",
                                    "reaches people who will never be",
                                    "assigned a human coach"],
                     accent=INK, min_w=5.4, fs=19, title_fs=23)
        bad = panel("BE SCEPTICAL", ["of the claim that it replaces",
                                     "the measured ingredient \u2014 which",
                                     "was somebody holding you to it,",
                                     "and nobody has published that"],
                    accent=TERRA, min_w=5.4, fs=19, title_fs=23)
        pair = VGroup(good, bad).arrange(RIGHT, buff=0.44, aligned_edge=UP)

        body = fit_src(VGroup(rows, pair).arrange(DOWN, buff=0.38))
        src = source_line("coaching does not scale \u00b7 that is the honest case for trying")

        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.4)
            self.wait(1.2)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(good[0]), FadeIn(good[1]), run_time=2.6)
        self.wait(2.6)
        self.play(Create(bad[0]), FadeIn(bad[1]), run_time=2.6)
        self.wait(13.6)

        point = spark("The coach was a person")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)
