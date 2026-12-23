"""Manim beats for the reel `mycroft-weekly-one-defect-behind-another`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Subject: mycroft @ 5cbdda6 on branch feat/retail-anxiety-index-step3
(2026-12-23). Episode 18, third in the recipe arc: episode 16 built the corpus,
17 the ingest step, 18 the validator.

The finding: once a stage may remove rows, it can hide the next stage's defects.
Step 3 withholds a post only when nothing downstream can use it. The blank title
is withheld; both id-less posts are REPORTED AND KEPT, because defect D06 is
that those two are duplicates, and step 4 is the stage that catches duplicates.
Withholding them here would have made step 4 come back clean.

Verification, all read-only on the mycroft tree. One thing WAS executed: the
recipe's own self-test, which works in a temp directory outside the repository.
80/80, and `git status` afterwards showed the tree unchanged (the pre-existing
.gitignore edit is not mine). `npm run verify` was NOT run (conformance compiles
Python and would leave __pycache__), and the commit's mutation run (seven
planted bugs, all caught) was NOT reproduced, because that means writing a
mutated copy of the step. Both are attributed, not shown as figures.

Checked independently, out of git:
  * the manifest assigns exactly D01, D02, D03, D04, D15 to step 3 -- and those
    are exactly the five the step reports, each at the named output field.
  * all 24 promoted posts in the clean set are field-for-field identical to the
    raw posts step 2 carried in. Zero differences.
  * D07's `"1.2k"` score reaches the verified layer still a string.

B09 carries TWO of my own errors:
  * I tested "the audit never says pass" by COUNTING the word. One hit per file,
    which looked like a contradiction -- until I read it, and the one hit is the
    sentence saying it does not say pass. Counting would have invented a defect.
  * I guessed the output field names twice before reading the schema, and both
    guesses were wrong, producing empty tallies I nearly read as "no findings".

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




class B01_TheNewFailureMode(Scene):
    """PROBLEM: once a stage may remove rows, it can hide the next stage. 22.04s."""

    def construct(self):
        page(self)
        head = kicker("A NEW WAY TO FAIL",
                      "5cbdda6 \u00b7 feat/retail-anxiety-index-step3")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        s1 = chip("step 3 drops a row that looks wrong", INK, font_size=23, pad=0.44, height=0.56)
        s2 = chip("step 4 never sees it", INK, font_size=23, pad=0.44, height=0.56)
        s3 = chip("step 4 reports clean", TERRA, font_size=23, pad=0.44, height=0.56)
        flow = VGroup(s1, connector(0.26), s2, connector(0.26), s3).arrange(DOWN, buff=0.16)

        tag = chip("one defect hidden behind another", TERRA, font_size=21, pad=0.40, height=0.52)
        line = Text("so: what did it remove, and who was going to need it?",
                    font=SANS, font_size=24, color=INK)
        body = fit_src(VGroup(flow, tag, line).arrange(DOWN, buff=0.32))
        src = source_line("episode 17's step carried everything \u00b7 this one may judge")

        for s in (s1, s2, s3):
            self.play(Create(s[0]), FadeIn(s[1]), run_time=1.3)
            self.wait(0.9)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.0)
        self.play(Create(tag[0]), FadeIn(tag[1]), run_time=1.8)
        self.wait(1.8)
        self.play(FadeIn(line), run_time=1.8)
        self.wait(2.1)

        point = spark("Dropping is not free")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before the evidence. 17.81s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS FOR ANY VALIDATION STAGE",
                      "the second one is this episode")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  DID IT CATCH ITS\n   OWN, AND ONLY\n   ITS OWN?", ["reporting another",
                                                                        "stage's findings is",
                                                                        "its own defect"],
                  accent=INK_SOFT),
            panel("2  WHAT DID IT\n   REMOVE?", ["and who downstream", "needed it"], accent=TERRA),
            panel("3  WHAT DOES\n   CLEAN MEAN?", ["not that the data", "is good"],
                  accent=INK_SOFT),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=2.0)
            self.wait(1.3)

        point = spark("What did it remove?")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(5.01)


class B05_FiveForFive(Scene):
    """HERO 1: exactly the five defects the catalogue predicted. 30.95s."""

    def construct(self):
        page(self)
        head = kicker("FIVE PREDICTED, FIVE CAUGHT",
                      "the catalogue was written two episodes ago")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("D01  parse_errors     the truncated file will not parse"),
            tickrow("D02  shape_errors     a post with no data object"),
            tickrow("D03  missing_fields   a blank title"),
            tickrow("D04  missing_fields   a post with no id"),
            tickrow("D15  record_count     says 8 posts, holds 7"),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        box = boxed(rows, accent=INK)

        tag = chip("the manifest assigns exactly five defects to step 3 \u2014 these five", TERRA,
                   font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(box, tag).arrange(DOWN, buff=0.40))
        src = source_line("I read the catalogue myself \u00b7 each found at its named locator")

        self.play(Create(box[0]), run_time=1.0)
        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.1)
            self.wait(0.8)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.4)
        self.play(Create(tag[0]), FadeIn(tag[1]), run_time=2.2)
        self.wait(9.9)

        point = spark("Graded against a contract")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.05)


class B06_TheWithholdingRule(Scene):
    """HERO 2: what it refused to remove, and why. 34.85s."""

    def construct(self):
        page(self)
        head = kicker("WHAT IT REFUSED TO THROW AWAY",
                      "15 found \u00b7 13 promoted \u00b7 2 withheld")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        held = panel("withheld \u2014 nothing can use them", [
            "no data object      \u2014 not a record",
            "a blank title       \u2014 nothing to score",
        ], accent=INK, min_w=5.4, fs=19, title_fs=22)

        k1 = chip("two posts with no id", TERRA, font_size=20, pad=0.38, height=0.50)
        ka = Text("\u2192", font=SERIF, font_size=28, color=INK_SOFT)
        k2 = chip("reported, and KEPT", TERRA, font_size=20, pad=0.38, height=0.50)
        kb = Text("\u2192", font=SERIF, font_size=28, color=INK_SOFT)
        k3 = chip("step 4 catches D06: they are duplicates", TERRA,
                  font_size=20, pad=0.38, height=0.50)
        keep = VGroup(k1, ka, k2, kb, k3).arrange(RIGHT, buff=0.20)

        why = chip("withholding them here would hide one defect behind another", TERRA,
                   font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(held, keep, why).arrange(DOWN, buff=0.34))
        src = source_line("row_withheld: true for the title \u00b7 false for both ids")

        self.play(Create(held[0]), FadeIn(held[1]), run_time=2.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        for k in (k1, ka, k2, kb, k3):
            self.play(FadeIn(k), run_time=0.54)
        self.wait(3.0)
        self.play(Create(why[0]), FadeIn(why[1]), run_time=2.2)
        self.wait(15.6)

        point = spark("Kept on purpose")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.05)


class B07_WhatCleanMeans(Scene):
    """third question: the step names what it did not check. 33.64s."""

    def construct(self):
        page(self)
        head = kicker("AND WHAT IT REFUSES TO SAY",
                      "written into its own output, and into the audit")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        deferred = panel("deferred_to_later_steps", [
            "duplicates        value ranges",
            "value types       slang read as tickers",
            "timestamps        empty subreddits",
        ], accent=INK, min_w=8.0, fs=19, title_fs=22)

        quote = panel("from the audit, beside the data", [
            "\"Their absence above is not a finding.\"",
        ], accent=TERRA, min_w=8.0, fs=21, title_fs=22)

        sub = Text("\"it does not say pass; whether the result is adequate is the human "
                   "decision at gate 3\"", font=MONO, font_size=18, color=INK_SOFT)

        body = fit_src(VGroup(deferred, quote, sub).arrange(DOWN, buff=0.32))
        src = source_line("the clean set produced no findings \u2014 and still is not a pass")

        self.play(Create(deferred[0]), FadeIn(deferred[1]), run_time=2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(Create(quote[0]), run_time=1.4)
        self.play(FadeIn(quote[1]), run_time=2.6)
        self.wait(3.0)
        self.play(FadeIn(sub), run_time=2.0)
        self.wait(12.7)

        point = spark("No findings is not a pass")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)


class B08_WhatIChecked(Scene):
    """what held up when checked independently. 32.61s."""

    def construct(self):
        page(self)
        head = kicker("WHAT I CHECKED MYSELF",
                      "out of git, and by running the self-test")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("24 of 24 promoted posts identical to the raw source"),
            tickrow("\"1.2k\" still a string in the verified layer \u2014 D07 travels on", TERRA),
            tickrow("80 of 80 self-test checks, run here"),
            tickrow("the repository was unchanged afterwards"),
            tickrow("halts on the defective set AFTER reporting, not before"),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        box = boxed(rows, accent=INK)
        body = fit_src(box)
        src = source_line("it judges without editing \u00b7 see FACTCHECK.md")

        self.play(Create(box[0]), run_time=1.0)
        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.2)
            self.wait(0.9)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(15.2)

        point = spark("Judged, not edited")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.01)


class B09_TheRecount(Scene):
    """FALSIFIABILITY: two of my own errors, and two unreproduced claims. 37.86s."""

    def construct(self):
        page(self)
        head = kicker("THE RECOUNT",
                      "two of these are mine, not the commit's")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        mine = panel("I nearly reported a defect that is not there", [
            "I counted the word \"pass\": 1 hit in each audit",
            "that looked like a contradiction \u2014 so I read it",
            "the one hit IS the sentence saying it does not",
            "say pass. counting would have invented a defect.",
        ], accent=TERRA, min_w=5.8, fs=19, title_fs=22)

        other = panel("and the rest of the ledger", [
            "guessed the output field names twice,",
            "wrong both times \u2014 empty tallies I nearly",
            "read as \"no findings\"",
            "not reproduced: the mutation run, npm verify",
        ], accent=INK, min_w=5.8, fs=19, title_fs=22)

        pair = VGroup(mine, other).arrange(RIGHT, buff=0.42, aligned_edge=UP)
        closing = Text("read the hit before you report the count",
                       font=SANS, font_size=25, color=INK)
        body = fit_src(VGroup(pair, closing).arrange(DOWN, buff=0.38))
        src = source_line("both unreproduced claims are the commit's word, not mine")

        self.play(Create(mine[0]), run_time=1.4)
        self.play(FadeIn(mine[1]), run_time=2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(4.0)
        self.play(Create(other[0]), run_time=1.4)
        self.play(FadeIn(other[1]), run_time=2.6)
        self.wait(8.0)
        self.play(FadeIn(closing), run_time=2.0)
        self.wait(9.9)

        point = spark("Counting is not reading")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)
