"""Manim beats for the reel `two-baselines`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Commissioned topic: "Optimizing media for a particular source using AI",
retitled. Read as the per-title / per-shot bitrate-ladder problem.

ONE primary source, and every figure comes from it: Amirpour et al., "Convex
Hull Prediction Methods for Bitrate Ladder Construction", arXiv:2310.15163v4.
The PDF fetch returned unreadable binary, so the locally-saved file was
extracted with `pdftotext -layout` and read as text.

THE THESIS: the machine learning here optimises the SEARCH, not the video. The
paper says so three times, in three sections:
  * abstract -- "predict content-based ladders without performing a costly,
    exhaustive search encoding"
  * SSI      -- "eliminating the need for exhaustive encoding"
  * SSII     -- "To circumvent computationally intensive brute-force approaches"

And the same model, in the same results passage, is BOTH:
  * +5.99% / +5.58% (YPSNR / VMAF) gain over the static ladder (SL)
  * -1.77% / -2.54% BD-BR loss against exhaustive encoding (EEL)
Which number you quote decides whether it reads as a win or a compromise. That
is the title.

Scale of the exhaustive ground truth, verbatim: "564 bitstreams per source
content, totaling 169,200 encoded video shots", over 300 videos.

NETFLIX'S OWN FIGURES ARE ABSENT. netflixtechblog.com returned HTTP 403 for both
the per-title (2015) and shot-based (2018) posts, which are the origin of the
widely-quoted ~20% and ~28/34/38% numbers. None of them appear in narration, on
screen, or in a citation strip, and B08 says why. Secondary blogs restating them
were deliberately not used.

NO VVC figure is used: the paper's text (2.86%/3.70%) and table (2.685%/3.701%)
disagree.

There are deliberately NO BAR CHARTS. The two headline figures are a gain and a
loss against two different baselines; drawing them on a shared scale would imply
exactly the comparison this episode exists to refuse. They are cards.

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




def rungs(widths, color=INK, h=0.14, gap=0.18):
    """A little ladder: horizontal bars of differing length, top to bottom."""
    g = VGroup()
    for i, w in enumerate(widths):
        r = RoundedRectangle(width=max(0.5, w), height=h, corner_radius=0.05,
                             stroke_width=1.8, stroke_color=color,
                             fill_opacity=0.30, fill_color=color)
        r.move_to([0, -i * (h + gap), 0])
        g.add(r)
    return g


class B01_TheLadder(Scene):
    """BLUF: what a bitrate ladder is, and why per-content beats fixed. 29.54s."""

    def construct(self):
        page(self)
        head = kicker("WHAT IS ACTUALLY BEING OPTIMISED",
                      "the set of rungs your player picks from")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        fixedL = rungs([3.0, 3.0, 3.0, 3.0], INK)
        fixedT = Text("one set for every title", font=MONO, font_size=19, color=INK_SOFT)
        fixed = VGroup(Text("the classic ladder", font=SANS, font_size=23, color=INK),
                       fixedL, fixedT).arrange(DOWN, buff=0.28)
        fbox = RoundedRectangle(width=fixed.width + 0.8, height=fixed.height + 0.7,
                                corner_radius=0.12, stroke_width=1.8,
                                stroke_color=INK, fill_opacity=0).move_to(fixed.get_center())
        left = VGroup(fbox, fixed)

        varL = rungs([3.4, 2.1, 2.9, 1.3], TERRA)
        varT = Text("chosen for this content", font=MONO, font_size=19, color=INK_SOFT)
        var = VGroup(Text("a ladder for this title", font=SANS, font_size=23, color=TERRA),
                     varL, varT).arrange(DOWN, buff=0.28)
        vbox = RoundedRectangle(width=var.width + 0.8, height=var.height + 0.7,
                                corner_radius=0.12, stroke_width=1.8,
                                stroke_color=TERRA, fill_opacity=0).move_to(var.get_center())
        right = VGroup(vbox, var)

        pair = VGroup(left, right).arrange(RIGHT, buff=0.44, aligned_edge=UP)
        line = Text("the easy part \u2014 and not the AI part",
                    font=SANS, font_size=25, color=INK)
        body = fit_src(VGroup(pair, line).arrange(DOWN, buff=0.40))
        src = source_line("a dark interview and a confetti cannon need different bitrates")

        self.play(Create(fbox), FadeIn(fixed), run_time=2.4)
        self.play(Create(vbox), FadeIn(var), run_time=2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(FadeIn(line), run_time=2.0)
        self.wait(13.2)

        point = spark("Per-content beats fixed")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before any figure. 17.58s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS FOR ANY OPTIMISATION CLAIM",
                      "the second one is the title")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  THE OUTPUT,\n   OR THE SEARCH?", ["which one got", "optimised"],
                  accent=INK_SOFT),
            panel("2  COMPARED\n   TO WHAT?", ["there are two", "baselines here,", "and they disagree"],
                  accent=TERRA),
            panel("3  WHAT DOES THE\n   SHORTCUT COST?", ["skipping work", "usually gives",
                                                          "something back"], accent=INK_SOFT),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=2.0)
            self.wait(1.2)

        point = spark("Compared to what?")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(5.08)


class B03_TheCostOfExhaustive(Scene):
    """EVIDENCE: what the brute-force answer costs. 31.16s."""

    def construct(self):
        page(self)
        head = kicker("WHY ANYONE WANTS A SHORTCUT",
                      "the cost of finding the genuinely best ladder")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        figs = VGroup(
            stat("564", ["bitstreams", "per source clip"], accent=INK,
                 fig_fs=38, cap_fs=16, min_w=3.4),
            stat("300", ["videos"], accent=INK, fig_fs=38, cap_fs=16, min_w=3.4),
            stat("169,200", ["encoded shots", "for the ground truth"], accent=TERRA,
                 fig_fs=38, cap_fs=16, min_w=3.8),
        ).arrange(RIGHT, buff=0.36, aligned_edge=UP)

        why = panel("the paper, on why that is a problem", [
            "\"remains computationally expensive due to the vast parameter",
            "space encompassing resolution, quality level, codec type\"",
        ], accent=INK, min_w=8.8, fs=19, title_fs=21)

        body = fit_src(VGroup(figs, why).arrange(DOWN, buff=0.40))
        src = source_line("arXiv:2310.15163 \u00b7 \u00a7III-B, \u00a7III-C")

        for f in figs:
            self.play(Create(f[0]), FadeIn(f[1]), run_time=1.3)
            self.wait(0.9)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.6)
        self.play(Create(why[0]), FadeIn(why[1]), run_time=2.4)
        self.wait(13.6)

        point = spark("That is the bill for brute force")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)


class B04_WhatTheMLIsFor(Scene):
    """HERO: the three quoted statements of purpose. 28.43s."""

    def construct(self):
        page(self)
        head = kicker("SO WHAT IS THE MACHINE LEARNING FOR?",
                      "the paper answers this three times, in three sections")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        quote = panel("all three say the same thing", [
            "abstract \u2014 \"predict content-based ladders without",
            "performing a costly, exhaustive search encoding\"",
            "\u00a7I \u2014 \"eliminating the need for exhaustive encoding\"",
            "\u00a7II \u2014 \"circumvent computationally intensive brute-force\"",
        ], accent=INK, min_w=9.0, fs=19, title_fs=22)

        no = VGroup(crossmark(TERRA), Text("optimising the video", font=MONO,
                                           font_size=21, color=INK_SOFT)).arrange(RIGHT, buff=0.24)
        yes = VGroup(tick(TERRA), Text("optimising the search", font=MONO,
                                       font_size=21, color=INK)).arrange(RIGHT, buff=0.24)
        contrast = VGroup(no, yes).arrange(RIGHT, buff=0.70)

        body = fit_src(VGroup(quote, contrast).arrange(DOWN, buff=0.40))
        src = source_line("not compressing better \u2014 predicting where the search would land")

        self.play(Create(quote[0]), run_time=1.4)
        self.play(FadeIn(quote[1]), run_time=3.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(no[0]), FadeIn(no[1]), Create(yes[0]), FadeIn(yes[1]), run_time=2.4)
        self.wait(12.7)

        point = spark("The search, not the video")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.03)


class B05_AgainstTheStaticLadder(Scene):
    """EVIDENCE: the gain against baseline one. 27.17s."""

    def construct(self):
        page(self)
        head = kicker("BASELINE ONE \u2014 THE STATIC LADDER",
                      "the one-size-fits-all approach it replaces")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        card = panel("ExtraTrees, HEVC software encoding", [
            "gain over the static ladder",
            "+5.99%  YPSNR        +5.58%  VMAF",
            "",
            "accuracy picking the cross-over points",
            "88%  /  86%",
        ], accent=INK, min_w=8.0, fs=20, title_fs=22)

        tag = chip("the same measured quality, for less bitrate, with no exhaustive search",
                   INK, font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(card, tag).arrange(DOWN, buff=0.40))
        src = source_line("arXiv:2310.15163 \u00b7 reported as YPSNR / VMAF")

        self.play(Create(card[0]), FadeIn(card[1]), run_time=2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(Create(tag[0]), FadeIn(tag[1]), run_time=2.2)
        self.wait(13.0)

        point = spark("A real saving")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.07)


class B06_AgainstExhaustive(Scene):
    """EVIDENCE: the loss against baseline two, same model. 31.89s."""

    def construct(self):
        page(self)
        head = kicker("BASELINE TWO \u2014 THE EXHAUSTIVE ENCODE",
                      "the same model, the same row of the same table")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        gain = panel("vs the static ladder", [
            "+5.99%  /  +5.58%",
            "a gain",
        ], accent=INK_SOFT, min_w=5.2, fs=20, title_fs=22)
        loss = panel("vs exhaustive encoding", [
            "\u22121.77%  /  \u22122.54%",
            "a loss",
        ], accent=TERRA, min_w=5.2, fs=20, title_fs=22)
        pair = VGroup(gain, loss).arrange(RIGHT, buff=0.42, aligned_edge=UP)

        same = chip("same model \u00b7 same table \u00b7 same row", TERRA,
                    font_size=21, pad=0.40, height=0.52)
        quoted = Text("the paper's phrase: \"at the cost of a slight ... loss\"",
                      font=SANS, font_size=24, color=INK)

        body = fit_src(VGroup(pair, same, quoted).arrange(DOWN, buff=0.34))
        src = source_line("both numbers are true \u00b7 they answer different questions")

        self.play(Create(gain[0]), FadeIn(gain[1]), run_time=2.0)
        self.play(Create(loss[0]), FadeIn(loss[1]), run_time=2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(same[0]), FadeIn(same[1]), run_time=2.0)
        self.wait(3.0)
        self.play(FadeIn(quoted), run_time=2.0)
        self.wait(11.4)

        point = spark("A win and a compromise")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(1.99)


class B07_TheLiveFeatures(Scene):
    """EVIDENCE: the cheaper feature set keeps most of the benefit. 27.62s."""

    def construct(self):
        page(self)
        head = kicker("AND THE VERSION CHEAP ENOUGH FOR LIVE",
                      "lighter features, for when you cannot spend the time")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        card = panel("gain over the static ladder \u00b7 live-oriented features", [
            "software encoding      +4.95%  /  +5.54%",
            "hardware encoding      +4.33%  /  +4.04%",
        ], accent=INK, min_w=8.2, fs=20, title_fs=22)

        tag = chip("weaker than the heavy features \u2014 and still most of the benefit", TERRA,
                   font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(card, tag).arrange(DOWN, buff=0.40))
        src = source_line("arXiv:2310.15163 \u00b7 YPSNR / VMAF \u00b7 the best case is not the only case")

        self.play(Create(card[0]), FadeIn(card[1]), run_time=2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(Create(tag[0]), FadeIn(tag[1]), run_time=2.2)
        self.wait(13.5)

        point = spark("Cheap enough, and nearly as good")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.02)


class B08_FourLimits(Scene):
    """FALSIFIABILITY: four limits, two of them unreachable sources. 35.98s."""

    def construct(self):
        page(self)
        head = kicker("FOUR LIMITS",
                      "the first one cost this reel its most quotable numbers")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        r1 = VGroup(hollow(color=TERRA), panel("Netflix's own posts: HTTP 403, twice", [
            "the source of the famous ~20% and ~30% figures \u2014",
            "so none of their numbers appear anywhere in this video",
        ], accent=TERRA, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r2 = VGroup(hollow(), panel("the paper's PDF would not render either", [
            "extracted locally with pdftotext, and read from that",
        ], accent=INK, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r3 = VGroup(hollow(), panel("one encoder, one model family", [
            "HEVC software, ExtraTrees \u2014 other rows are worse",
        ], accent=INK, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r4 = VGroup(hollow(), panel("a small dataset, by the paper's own note", [
            "much smaller than typical computer-vision datasets",
        ], accent=INK, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        rows = VGroup(r1, r2, r3, r4).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        body = fit_src(rows)
        src = source_line("a secondary blog restating an unreachable primary is not a source")

        self.play(Create(r1[0]), FadeIn(r1[1]), run_time=2.2)
        self.wait(2.0)
        self.play(FadeIn(src), run_time=1.0)
        self.play(Create(r2[0]), FadeIn(r2[1]), run_time=2.2)
        self.wait(2.0)
        self.play(Create(r3[0]), FadeIn(r3[1]), run_time=2.2)
        self.wait(2.0)
        self.play(Create(r4[0]), FadeIn(r4[1]), run_time=2.2)
        self.wait(15.3)

        point = spark("The famous numbers are not here")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(1.98)


class B09_Verdict(Scene):
    """VERDICT: scored, then both sides. 34.92s."""

    def construct(self):
        page(self)
        head = kicker("SCORED",
                      "three questions, three answers")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("what is optimised:  the search \u2014 the paper says so 3 times"),
            tickrow("compared to what:  +5.58% vs static, \u22122.54% vs exhaustive"),
            tickrow("what the shortcut costs:  those 2.54%, for 169,200 encodes"),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)

        good = panel("BE EXCITED", ["it is a good trade \u2014 it makes",
                                    "content-aware encoding",
                                    "affordable for people who",
                                    "are not Netflix"],
                     accent=INK, min_w=5.4, fs=19, title_fs=23)
        bad = panel("BE SCEPTICAL", ["whenever one of those two",
                                     "numbers appears without the",
                                     "other \u2014 the baseline decides",
                                     "whether it reads as a win"],
                    accent=TERRA, min_w=5.4, fs=19, title_fs=23)
        pair = VGroup(good, bad).arrange(RIGHT, buff=0.44, aligned_edge=UP)

        body = fit_src(VGroup(rows, pair).arrange(DOWN, buff=0.38))
        src = source_line("every figure here from one paper, read by local extraction")

        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.4)
            self.wait(1.2)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(good[0]), FadeIn(good[1]), run_time=2.6)
        self.wait(2.6)
        self.play(Create(bad[0]), FadeIn(bad[1]), run_time=2.6)
        self.wait(10.4)

        point = spark("Name the baseline")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.02)
