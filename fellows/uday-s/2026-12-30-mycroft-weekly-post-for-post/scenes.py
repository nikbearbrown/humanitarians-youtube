"""Manim beats for the reel `mycroft-weekly-post-for-post`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Subject: mycroft @ faa9a33 on branch feat/retail-anxiety-index-step4
(2026-12-30). Episode 19, fourth in the recipe arc.

TITLE POLICY, set by the user this week: the weekly reel reports WHAT WAS
BUILT. The title and framing name the accomplishment, not a defect. The
verification rigour stays, but it lives in the body (B09), not the headline.

THE ACHIEVEMENT: the original workflow's two cleaning nodes -- 1A (merge,
structural clean, dedup) and 1B (linguistic filter) -- ported to Python, with
output identical to the original post for post on both fixture sets.

Verified INDEPENDENTLY, out of git, before anything was written:
  * parity: the port's verified_records against the reference's node_1B output,
    compared on the original's own nine fields in its own order --
    clean 24 of 24, defective 10 of 10, order identical on both.
  * every hash the reference records: the workflow's SHA-256 and all six
    fixture SHA-256s, recomputed from git. 7 of 7 match.
  * the manifest assigns exactly D05-D11 and D14 to step 4, which is exactly
    what the step reports.
  * the self-test, run here: 114/114, and `git status` clean afterwards (the
    pre-existing .gitignore edit is not mine).

ATTRIBUTED, not reproduced: the mutation run (eight planted bugs, all caught)
would mean writing a mutated copy of the step; `npm run verify` compiles Python
into a tree this series keeps read-only. B09 says so on screen.

An error of mine, for the third week running: I guessed the output field names
before reading the schema (`records`, `verified`), got zero matches, and had a
false parity failure on screen that was entirely my own doing. The real key is
`verified_records`, and the field list is in `original_fields`. Print the keys
first.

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




class B01_WhatWasBuilt(Scene):
    """WHAT WAS BUILT: the two nodes ported, and what they emit. 30.78s."""

    def construct(self):
        page(self)
        head = kicker("WHAT GOT BUILT THIS WEEK",
                      "faa9a33 \u00b7 feat/retail-anxiety-index-step4")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        subs = chip("r/wallstreetbets  \u00b7  r/investing  \u00b7  r/stocks", INK_SOFT,
                    font_size=21, pad=0.40, height=0.50)
        n1a = chip("1A  \u00b7  merge, structural clean, dedup", INK,
                   font_size=23, pad=0.44, height=0.58)
        n1b = chip("1B  \u00b7  filter language, tickers, word count", INK,
                   font_size=23, pad=0.44, height=0.58)
        out = chip("a verified record, per surviving post", TERRA,
                   font_size=23, pad=0.44, height=0.60)
        flow = VGroup(subs, connector(0.24), n1a, connector(0.24), n1b,
                      connector(0.24), out).arrange(DOWN, buff=0.14)

        tag = chip("carrying the original's 9 fields, in its order, plus provenance and quality",
                   TERRA, font_size=20, pad=0.38, height=0.50)
        body = fit_src(VGroup(flow, tag).arrange(DOWN, buff=0.36))
        src = source_line("a Python port of the original workflow's two cleaning nodes")

        self.play(Create(subs[0]), FadeIn(subs[1]), run_time=1.2)
        self.play(Create(n1a[0]), FadeIn(n1a[1]), run_time=1.6)
        self.play(Create(n1b[0]), FadeIn(n1b[1]), run_time=1.6)
        self.play(Create(out[0]), FadeIn(out[1]), run_time=1.8)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(tag[0]), FadeIn(tag[1]), run_time=2.2)
        self.wait(13.4)

        point = spark("Two nodes, rebuilt")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.08)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before the evidence. 16.90s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS FOR ANY REWRITE OF WORKING CODE",
                      "the first one is this week's result")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  SAME OUTPUT\n   AS THE OLD ONE?", ["not roughly \u2014", "exactly"], accent=TERRA),
            panel("2  PROVE IT AGAIN\n   TOMORROW?", ["without doing it", "by hand"],
                  accent=INK_SOFT),
            panel("3  WHAT IF THE\n   ORIGINAL IS\n   WRONG?", ["a faithful port", "inherits the bugs"],
                  accent=INK_SOFT),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=1.9)
            self.wait(1.2)

        point = spark("Exactly, not roughly")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(4.70)


class B05_Parity(Scene):
    """HERO: the parity result, reproduced independently. 21.55s."""

    def construct(self):
        page(self)
        head = kicker("THE RESULT \u2014 CHECKED OUT OF GIT, BY ME",
                      "the port's records against the original's own output")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        a = stat("24 of 24", ["clean set", "same order \u00b7 all 9 fields equal"],
                 accent=INK, fig_fs=44, cap_fs=18, min_w=5.4)
        b = stat("10 of 10", ["defective set", "same order \u00b7 all 9 fields equal"],
                 accent=TERRA, fig_fs=44, cap_fs=18, min_w=5.4)
        pair = VGroup(a, b).arrange(RIGHT, buff=0.44)

        tag = chip("compared field for field, post for post \u2014 not quoted from the commit",
                   TERRA, font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(pair, tag).arrange(DOWN, buff=0.40))
        src = source_line("one of the defective set's three sources will not even parse")

        self.play(Create(a[0]), FadeIn(a[1]), run_time=2.0)
        self.play(Create(b[0]), FadeIn(b[1]), run_time=2.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.6)
        self.play(Create(tag[0]), FadeIn(tag[1]), run_time=2.2)
        self.wait(6.8)

        point = spark("Post for post")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.05)


class B06_TheReference(Scene):
    """the harness that makes the proof repeatable. 31.27s."""

    def construct(self):
        page(self)
        head = kicker("AND A WAY TO PROVE IT AGAIN NEXT WEEK",
                      "the reference the parity check runs against")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        what = panel("original-reference.mjs", [
            "runs the original workflow's 5 code nodes, unchanged,",
            "over the fixtures \u2014 and writes down what they produced",
        ], accent=INK, min_w=8.6, fs=19, title_fs=22)

        rows = VGroup(
            tickrow("workflow SHA-256 \u2014 recomputed from git, match"),
            tickrow("6 of 6 fixture SHA-256 \u2014 recomputed, all match"),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)

        chain = chip("and it must equal the hash step 1 recorded weeks ago", TERRA,
                     font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(what, rows, chain).arrange(DOWN, buff=0.34))
        src = source_line("edit the original and the parity check fails loudly")

        self.play(Create(what[0]), FadeIn(what[1]), run_time=2.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.6)
        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.6)
        self.wait(2.6)
        self.play(Create(chain[0]), FadeIn(chain[1]), run_time=2.2)
        self.wait(12.3)

        point = spark("Seven hashes, all recomputed")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.07)


class B07_FlagDontFix(Scene):
    """the engineering decision where the original misbehaves. 32.04s."""

    def construct(self):
        page(self)
        head = kicker("AND WHERE THE ORIGINAL GETS IT WRONG",
                      "reproduce the behaviour \u00b7 report the behaviour")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        f1 = chip("score arrives as \"1.2k\"", INK, font_size=21, pad=0.38, height=0.52)
        fa = Text("\u2192", font=SERIF, font_size=30, color=INK_SOFT)
        f2 = chip("the original makes it null", INK, font_size=21, pad=0.38, height=0.52)
        fb = Text("\u2192", font=SERIF, font_size=30, color=INK_SOFT)
        f3 = chip("the port does too \u2014 and says so", TERRA, font_size=21, pad=0.38, height=0.52)
        flow = VGroup(f1, fa, f2, fb, f3).arrange(RIGHT, buff=0.20)

        eight = panel("8 issues reported, each at its named field", [
            "D05  duplicates    D08  flags         D11  filtered_out",
            "D06  duplicates    D09  flags         D14  filtered_out",
            "D07  flags         D10  flags",
        ], accent=INK, min_w=8.6, fs=19, title_fs=22)

        tag = chip("exactly the eight the catalogue assigned to step 4, weeks before the code",
                   TERRA, font_size=20, pad=0.38, height=0.50)
        body = fit_src(VGroup(flow, eight, tag).arrange(DOWN, buff=0.34))
        src = source_line("the clean set reports none of them")

        for f in (f1, fa, f2, fb, f3):
            self.play(FadeIn(f), run_time=0.48)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(eight[0]), FadeIn(eight[1]), run_time=2.8)
        self.wait(3.0)
        self.play(Create(tag[0]), FadeIn(tag[1]), run_time=2.2)
        self.wait(12.7)

        point = spark("Inherit it, then say so")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)


class B08_TheMutationTest(Scene):
    """the test that guards against well-meant improvement. 30.10s."""

    def construct(self):
        page(self)
        head = kicker("AND A TEST THAT GUARDS AGAINST GOOD INTENTIONS",
                      "eight bugs planted in a copy of step 4")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        caught = chip("8 planted  \u00b7  8 caught by a named check", INK,
                      font_size=23, pad=0.44, height=0.58)

        improve = panel("one of them was an improvement", [
            "deduplicate the two identical posts that have no id",
            "merge the subreddits in alphabetical order",
            "both are reasonable. both change the output.",
        ], accent=TERRA, min_w=8.6, fs=19, title_fs=22)

        note = chip("not rerun here \u2014 it means writing a mutated copy. the commit's word.",
                    INK_SOFT, font_size=20, pad=0.38, height=0.50)
        body = fit_src(VGroup(caught, improve, note).arrange(DOWN, buff=0.34))
        src = source_line("a tidy-up that silently breaks parity is the hardest kind to catch")

        self.play(Create(caught[0]), FadeIn(caught[1]), run_time=2.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(improve[0]), FadeIn(improve[1]), run_time=2.8)
        self.wait(3.0)
        self.play(Create(note[0]), FadeIn(note[1]), run_time=2.0)
        self.wait(11.4)

        point = spark("Reasonable, and still wrong")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.00)


class B09_TheLedger(Scene):
    """FALSIFIABILITY: verified vs attributed, and my own error. 33.81s."""

    def construct(self):
        page(self)
        head = kicker("THE LEDGER",
                      "what I checked, what I took on trust, and what I got wrong")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        did = panel("verified here, by me", [
            "parity on both sets, field for field",
            "7 of 7 hashes recomputed from git",
            "the manifest's step-4 assignment",
            "114/114 self-test \u00b7 repo untouched after",
        ], accent=INK, min_w=5.8, fs=19, title_fs=22)

        didnt = panel("taken on trust, and my own slip", [
            "not reproduced: the mutation run,",
            "and npm run verify",
            "my error, 3rd week running: guessed the",
            "field names again. print the keys first.",
        ], accent=TERRA, min_w=5.8, fs=19, title_fs=22)

        pair = VGroup(did, didnt).arrange(RIGHT, buff=0.42, aligned_edge=UP)
        body = fit_src(pair)
        src = source_line("a false parity failure on screen, entirely my own doing")

        self.play(Create(did[0]), run_time=1.4)
        self.play(FadeIn(did[1]), run_time=2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(4.0)
        self.play(Create(didnt[0]), run_time=1.4)
        self.play(FadeIn(didnt[1]), run_time=2.6)
        self.wait(15.9)

        point = spark("Print the keys first")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.01)
