"""Manim beats for the reel `mycroft-weekly-one-defect-ninety-five-times`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Subject: mycroft @ 3afab8c on branch feat/check-gate-tests-that-cannot-fail
(2026-12-01). Episode 15, closing the arc that episodes 13 and 14 opened: the
gate defects found by reading are now detected by shape across all 97 recipes.

Verification. `snickerdoodle check --all` WAS run: both of the CLI's writes
(mkdirSync, writeFileSync) live inside cmdGate, so `check` only reads and
prints -- confirmed by reading the source before running it. Nothing else in
mycroft was executed; `npm run verify` was NOT run, because conformance
compiles Python and would leave __pycache__ in a tree this series treats as
read-only, so its passing is attributed to the commit rather than reproduced.

The reel's strongest evidence is an INDEPENDENT reimplementation: the four
shapes were rewritten in Python from the commit's prose description and run
over the same 97 recipes read out of git. It reproduced 473 exactly, with the
same split (95 `|| true`, 95 `find -exec \;`, 188 self-greps, 95 placeholders).

Two things did not reproduce, and B08 carries both:
  * the commit frames the move as "15 defects to 494". 494 - 473 = 21, not 15,
    so the non-gate defect kinds moved for reasons this commit did not cause.
  * the placeholder rule matches anywhere in the test, not only in a path, so a
    bare [TODO] used as a search pattern would be flagged cannot-pass. No
    recipe contains one today -- a latent trap, not a wrong answer.

B09 carries a finding of the reel's own: this repository's package.json ends
`postsvg-to-png` in `|| true`, the exact shape the new checker reports, and it
is out of the checker's scope because it reads recipes and not package files.

NO LaTeX anywhere (dvisvgm absent).

Layout, per the rule this series converged on. GATE V scores `cover` as the ink
BOUNDING BOX over the safe area, so:
  * the fitted body must FILL its band -- fit_src() centres the group in a
    4.2-unit band, and a group much wider than ~2.9:1 comes back height-starved
    with dead bands top and bottom. Keep panel lines short.
  * the citation strip is the lowest element on the frame, so it lands by ~45%
    of each beat or the midpoint QC frame reads as half-empty.
  * faint ink drags the contrast metric down; one accent colour, the rest INK.
  * compose every label INTO the fitted group before fitting -- positioning one
    with to_edge() drops it on top of the body (GATE B caught exactly that in
    the previous episode).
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




class B01_FromHandToRule(Scene):
    """PROBLEM: the hand-found defect becomes a shape a program recognises. 21.42s."""

    def construct(self):
        page(self)
        head = kicker("FINDING THEM BY EYE IS NOT A METHOD",
                      "3afab8c · feat/check-gate-tests-that-cannot-fail")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        c1 = panel("episode 13", ["read one gate", "closely", "found 3"],
                   accent=INK, min_w=3.4, fs=19, title_fs=21)
        a1 = Text("→", font=SERIF, font_size=34, color=INK_SOFT)
        c2 = panel("episode 14", ["read it again", "found a 4th", "by hand"],
                   accent=INK, min_w=3.4, fs=19, title_fs=21)
        a2 = Text("→", font=SERIF, font_size=34, color=INK_SOFT)
        c3 = panel("this week", ["a program reads", "all 97 recipes", "by shape"],
                   accent=TERRA, min_w=3.4, fs=19, title_fs=21)
        row = VGroup(c1, a1, c2, a2, c3).arrange(RIGHT, buff=0.30, aligned_edge=UP)

        line = Text("a defect you can only find by reading is not a control",
                    font=SANS, font_size=24, color=INK)
        body = fit_src(VGroup(row, line).arrange(DOWN, buff=0.40))
        src = source_line("the open item episode 14's promotion created, closed")

        for c in (c1, c2, c3):
            self.play(Create(c[0]), FadeIn(c[1]), run_time=1.6)
            self.wait(1.0)
        self.play(FadeIn(src), run_time=0.9)
        self.wait(2.4)
        self.play(FadeIn(line), run_time=1.6)
        self.wait(2.4)

        point = spark("Turn the finding into a rule")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(3.42)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before the evidence. 20.80s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS WHEN A CHECK FINDS HUNDREDS",
                      "the second one is what this episode is about")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  CAN THE\n   CHECK FAIL?", ["last week's question,", "asked of 97 recipes",
                                                 "at once"], accent=INK_SOFT),
            panel("2  N DEFECTS, OR\n   ONE DEFECT\n   N TIMES?", ["this decides whether", "you file 494 tickets",
                                                                   "or make one edit"], accent=TERRA),
            panel("3  WHAT DOES IT DO\n   TO THE RECORD?", ["it will flag work", "you already signed",
                                                            "off on"], accent=INK_SOFT),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=2.4)
            self.wait(1.8)

        point = spark("The count decides who has to care")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(5.3)


class B05_TwoMechanisms(Scene):
    """HERO: the two mechanisms not previously proved. 36.41s."""

    def construct(self):
        page(self)
        head = kicker("REPRODUCED OUTSIDE THE REPOSITORY",
                      "a scratch folder · one deliberately broken JSON file")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        p1 = panel("find: one character of difference", [
            "-exec python -m json.tool {} \\;   →  find exits 0",
            "-exec python -m json.tool {} +    →  find exits 1",
            "same files, same parser, same broken json",
        ], accent=TERRA, min_w=8.8, fs=19, title_fs=22)

        p2 = panel("[DATE]: unquoted, it is a character class", [
            "test -f agent-[DATE].json   →  exit 1",
            "then I created  agent-D.json",
            "test -f agent-[DATE].json   →  exit 0",
        ], accent=INK, min_w=8.8, fs=19, title_fs=22)

        note = Text("it was never testing for a dated report",
                    font=SANS, font_size=25, color=INK)

        body = fit_src(VGroup(p1, p2, note).arrange(DOWN, buff=0.30))
        src = source_line("both run standalone · nothing from mycroft executed")

        self.play(Create(p1[0]), FadeIn(p1[1]), run_time=2.6)
        self.wait(3.0)
        self.play(FadeIn(src), run_time=1.0)
        self.play(Create(p2[0]), FadeIn(p2[1]), run_time=2.8)
        self.wait(3.4)
        self.play(FadeIn(note), run_time=2.0)
        self.wait(14.7)

        point = spark("It matched a one-letter filename")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.01)


class B06_TheCounting(Scene):
    """the totals, and the reframe the tool prints itself. 29.41s."""

    def construct(self):
        page(self)
        head = kicker("WHAT THE CHECKER CAME BACK WITH",
                      "97 recipes · snickerdoodle check --all")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("494 defects in total, across 97 recipes"),
            tickrow("473 of them are the new gate findings"),
            tickrow("378 cannot fail  ·  95 cannot pass"),
            tickrow("present in 95 of 97 recipes"),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        box = boxed(rows, accent=INK)

        reframe = panel("what the tool prints beside the count", [
            "\"A finding present in nearly every recipe is one",
            "defect in the template they share, not N defects.",
            "Fix it there and it closes everywhere.\"",
        ], accent=TERRA, min_w=9.0, fs=19, title_fs=22)

        body = fit_src(VGroup(box, reframe).arrange(DOWN, buff=0.38))
        src = source_line("check reads and prints · both writes live in cmdGate")

        self.play(Create(box[0]), run_time=1.2)
        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(reframe[0]), FadeIn(reframe[1]), run_time=2.8)
        self.wait(12.3)

        point = spark("Not 494 problems")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.01)


class B07_WhatItDoesToTheRecord(Scene):
    """QUESTION 3: a new check flags work already signed off. 30.44s."""

    def construct(self):
        page(self)
        head = kicker("IT FLAGS TWO RECIPES THAT ARE ALREADY PROMOTED",
                      "so does the promotion get revoked?")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        c1 = panel("market-sentiment", ["RUNNABLE-SAMPLE", "gates 1, 3, 6 flagged"],
                   accent=INK, min_w=5.0, fs=20, title_fs=22)
        c2 = panel("scenariostresstestingagent", ["RUNNABLE-SAMPLE", "gates 1, 3, 4, 5, 6 flagged"],
                   accent=INK, min_w=5.0, fs=20, title_fs=22)
        pair = VGroup(c1, c2).arrange(RIGHT, buff=0.42, aligned_edge=UP)

        why = panel("the statuses stand", [
            "both sign-offs checked each gate's substance by hand,",
            "and wrote down that the tests were weak",
        ], accent=TERRA, min_w=9.0, fs=19, title_fs=22)

        closing = Text("the evidence was a person looking — not the test passing",
                       font=SANS, font_size=25, color=INK)

        body = fit_src(VGroup(pair, why, closing).arrange(DOWN, buff=0.34))
        src = source_line("RUN_LOG entries for both promotions, read in full")

        self.play(Create(c1[0]), FadeIn(c1[1]), run_time=1.8)
        self.play(Create(c2[0]), FadeIn(c2[1]), run_time=1.8)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(why[0]), FadeIn(why[1]), run_time=2.8)
        self.wait(5.0)
        self.play(FadeIn(closing), run_time=2.0)
        self.wait(8.1)

        point = spark("A new check is not retroactive")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)


class B08_TheRecount(Scene):
    """FALSIFIABILITY: an independent reimplementation, and two misses. 39.06s."""

    def construct(self):
        page(self)
        head = kicker("THE RECOUNT",
                      "the detector rewritten from the prose, in another language")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("473 flagged gate tests — exactly"),
            tickrow("95 || true  ·  95 find -exec \\;  ·  188 self-greps"),
            tickrow("95 placeholders  ·  95 of 97 recipes"),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        box = boxed(rows, accent=INK)

        misses = panel("two that did not reproduce", [
            "\"15 defects to 494\"  — but 494 - 473 = 21, not 15",
            "a bare [TODO] would be flagged cannot-pass",
            "no recipe has one today — a trap, not a wrong answer",
        ], accent=TERRA, min_w=9.2, fs=19, title_fs=22)

        body = fit_src(VGroup(box, misses).arrange(DOWN, buff=0.38))
        src = source_line("my implementation in Python · theirs in JavaScript")

        self.play(Create(box[0]), run_time=1.0)
        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.3)
            self.wait(1.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(misses[0]), run_time=2.2)
        self.play(FadeIn(misses[1]), run_time=2.4)
        self.wait(14.6)

        point = spark("Same number, written twice")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)


class B09_SafeLanding(Scene):
    """SUMMARY: why 494 red findings landed safely, and the habit outside reach. 29.14s."""

    def construct(self):
        page(self)
        head = kicker("WHY 494 RED FINDINGS BROKE NOTHING",
                      "and where the same habit is still sitting")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("not run by continuous integration"),
            tickrow("not run by a hook"),
            tickrow("not in npm run verify — that is conformance + manifest"),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        box = boxed(rows, accent=INK)

        own = panel("and one I found while checking that", [
            "package.json, this repo's own:",
            "\"postsvg-to-png\": \"node scripts/svg-layout-audit.mjs images || true\"",
            "out of scope — check reads recipes, not package files",
        ], accent=TERRA, min_w=9.4, fs=18, title_fs=22)

        body = fit_src(VGroup(box, own).arrange(DOWN, buff=0.38))
        src = source_line("package.json @ 3afab8c · the template taught the tooling too")

        self.play(Create(box[0]), run_time=1.0)
        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.2)
            self.wait(1.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(own[0]), FadeIn(own[1]), run_time=2.8)
        self.wait(10.8)

        point = spark("The habit outlived the template")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)
