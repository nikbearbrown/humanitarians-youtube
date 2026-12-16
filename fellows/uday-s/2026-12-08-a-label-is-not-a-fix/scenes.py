"""Manim beats for the reel `a-label-is-not-a-fix`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Commissioned topic: "having AI as Oncall to instantly address the issues and
bugs customers face", retitled.

TWO primary sources, both Microsoft, both read directly (see SOURCES.md):
  * Chen et al., RCACopilot, arXiv:2305.15778 -- 0.766 Micro-F1 at predicting a
    root cause CATEGORY, over 653 incidents from one service, with the label
    shown to an engineer for review. Its section 3 reports that 24.96% (163 of
    653) of those incidents had a category never seen before.
  * Roy et al., arXiv:2403.04123 -- free-text root cause over 107,000 incidents;
    97 hand-labelled predictions give 39% (CoT, RB k=10) and 35% (ReAct);
    hallucination 40% / 12% / 4%, with ReAct's low rate bought by abstaining.

B01 splits on-call into six jobs and narrows the reel to diagnosis, which is the
only one these sources measure. The title is the thesis: neither paper claims to
resolve anything.

Four limits are on screen in B07, two of them wording mismatches INSIDE the
sources themselves:
  * RCACopilot's abstract says "RCA accuracy"; its body says "Micro-F1".
  * Roy et al.'s abstract says "a large IT corporation"; its own sections 7-8
    say Microsoft.
  * no category count is given, so no guessing baseline is offered.
  * the 39% rests on n=97, and the authors say their automatic metrics cannot
    measure factual accuracy at all.

NO LaTeX anywhere (dvisvgm absent).

Layout, per the rule this series converged on. GATE V scores `cover` as the ink
BOUNDING BOX over the safe area, so:
  * the fitted body must FILL its band -- fit_src() centres the group in a
    4.2-unit band, and a group much wider than ~2.9:1 comes back height-starved.
  * the citation strip is the lowest element on the frame, so it lands by ~45%
    of each beat or the midpoint QC frame reads as half-empty.
  * faint ink drags the contrast metric down; one accent colour, the rest INK.
  * compose every label INTO the fitted group before fitting.

B05 (how often it was RIGHT) and B06 (how often it was factually WRONG) are
separate bar sets with their own tracks, never a shared axis: on B06 a shorter
bar is the better result, and the narration says so.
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




class B01_SixJobs(Scene):
    """BLUF: on-call is six jobs; the evidence covers one. 20.03s."""

    def construct(self):
        page(self)
        head = kicker("BEING ON CALL IS SIX JOBS",
                      "\"instantly address\" names two of them")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        jobs = [
            chip("detect — something is wrong", INK, font_size=22, pad=0.42, height=0.54),
            chip("triage — how bad is it", INK, font_size=22, pad=0.42, height=0.54),
            chip("diagnose — what caused it", TERRA, font_size=22, pad=0.42, height=0.54),
            chip("mitigate — make it stop", TERRA, font_size=22, pad=0.42, height=0.54),
            chip("verify — did the fix hold", INK, font_size=22, pad=0.42, height=0.54),
            chip("communicate — tell the customer", INK, font_size=22, pad=0.42, height=0.54),
        ]
        mark = chip("diagnose is the one with numbers · mitigate is what \"address\" means",
                    TERRA, font_size=20, pad=0.38, height=0.50)
        line = Text("six jobs, and the evidence covers one",
                    font=SANS, font_size=24, color=INK)
        body = fit_src(VGroup(VGroup(*jobs).arrange(DOWN, buff=0.18),
                              mark, line).arrange(DOWN, buff=0.32))
        src = source_line("both papers measure diagnosis · neither measures the fix")

        for j in jobs:
            self.play(Create(j[0]), FadeIn(j[1]), run_time=0.8)
            self.wait(0.4)
        self.play(FadeIn(src), run_time=0.9)
        self.wait(1.6)
        self.play(Create(mark[0]), FadeIn(mark[1]), run_time=1.4)
        self.wait(1.4)
        self.play(FadeIn(line), run_time=1.4)
        self.wait(1.2)

        point = spark("Addressing is not diagnosing")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.03)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before any figure. 17.17s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS FOR ANY INCIDENT-RESPONSE AI",
                      "the second one is the hard one")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  WHAT IS BEING\n   SCORED?", ["a label, a sentence,", "or a fix"],
                  accent=INK_SOFT),
            panel("2  THE ONE NOBODY\n   HAS SEEN?", ["that is the incident", "you are paging",
                                                      "a human for"], accent=TERRA),
            panel("3  WHO ACTS\n   ON IT?", ["does it reach", "production, or an", "engineer"],
                  accent=INK_SOFT),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=2.0)
            self.wait(1.4)

        point = spark("A label, a sentence, or a fix")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(4.07)


class B03_TheQuotedNumber(Scene):
    """EVIDENCE: the figure, its metric, its scope. 32.19s."""

    def construct(self):
        page(self)
        head = kicker("THE NUMBER PEOPLE QUOTE",
                      "RCACopilot · Microsoft")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        fig = stat("0.766", ["Micro-F1", "at predicting a root cause CATEGORY"],
                   accent=TERRA, fig_fs=56, cap_fs=18, min_w=6.0)
        scope = VGroup(
            stat("653", ["incidents"], accent=INK, fig_fs=32, cap_fs=16, min_w=2.6),
            stat("1", ["service"], accent=INK, fig_fs=32, cap_fs=16, min_w=2.6),
            stat("1", ["year"], accent=INK, fig_fs=32, cap_fs=16, min_w=2.6),
        ).arrange(DOWN, buff=0.20)
        pair = VGroup(fig, scope).arrange(RIGHT, buff=0.46)

        who = chip("the predicted label is presented to engineers for review", INK,
                   font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(pair, who).arrange(DOWN, buff=0.38))
        src = source_line("arXiv:2305.15778 · §5.3 · the abstract calls it \"accuracy\"")

        self.play(Create(fig[0]), FadeIn(fig[1]), run_time=2.4)
        self.wait(1.6)
        for s in scope:
            self.play(Create(s[0]), FadeIn(s[1]), run_time=1.2)
            self.wait(0.8)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.6)
        self.play(Create(who[0]), FadeIn(who[1]), run_time=2.2)
        self.wait(11.5)

        point = spark("A category, not a cure")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(1.99)


class B04_TheUnseen(Scene):
    """HERO: the figure in the same paper that bounds the first. 29.39s."""

    def construct(self):
        page(self)
        head = kicker("AND THE NUMBER IN THE SAME PAPER NOBODY QUOTES",
                      "section 3, on the very same 653 incidents")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        premise = panel("what a classifier does", [
            "it predicts from categories",
            "it has already seen",
        ], accent=INK, min_w=4.8, fs=20, title_fs=22)
        figure = stat("24.96%", ["163 of 653 incidents",
                                 "had a root cause category",
                                 "never seen before"],
                      accent=TERRA, fig_fs=50, cap_fs=18, min_w=5.4)
        pair = VGroup(premise, figure).arrange(RIGHT, buff=0.44)

        line = Text("the incident you page a human for is the one with no precedent",
                    font=SANS, font_size=24, color=INK)
        body = fit_src(VGroup(pair, line).arrange(DOWN, buff=0.40))
        src = source_line("arXiv:2305.15778 · §3 · the paper reports this itself")

        self.play(Create(premise[0]), FadeIn(premise[1]), run_time=2.0)
        self.play(Create(figure[0]), FadeIn(figure[1]), run_time=2.6)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(FadeIn(line), run_time=2.0)
        self.wait(13.5)

        point = spark("A quarter had no precedent")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(1.99)


class B05_TheHarderTask(Scene):
    """EVIDENCE: free-text root cause, and its manual accuracy. 26.79s."""

    def construct(self):
        page(self)
        head = kicker("THE HARDER TASK — NAME THE ACTUAL CAUSE",
                      "not which category · free text")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        tag = chip("107,000 incidents · 97 predictions hand-labelled", INK,
                   font_size=21, pad=0.40, height=0.52)
        data = [
            ("chain-of-thought / retrieval", 39 / 39.0, "39%", INK),
            ("the ReAct agent", 35 / 39.0, "35%", TERRA),
        ]
        bars, tracks = barset(data, maxw=4.6)   # longer labels: keep the value column inside the safe edge
        note = panel("why it was hand-labelled", [
            "the authors: the automatic metrics \"are not able to",
            "accurately measure factual accuracy\"",
        ], accent=INK, min_w=8.4, fs=19, title_fs=22)

        body = fit_src(VGroup(tag, VGroup(tracks, bars), note).arrange(DOWN, buff=0.34))
        src = source_line("arXiv:2403.04123 · §6.1 manual labelling, §5.6")

        self.play(Create(tag[0]), FadeIn(tag[1]), run_time=1.4)
        self.play(Create(tracks), run_time=0.7)
        for r in bars:
            self.play(FadeIn(r[0]), Create(r[1]), FadeIn(r[2]), run_time=1.6)
            self.wait(1.4)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.4)
        self.play(Create(note[0]), FadeIn(note[1]), run_time=2.4)
        self.wait(7.9)

        point = spark("Thirty-nine percent, by hand")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.09)


class B06_BoughtByRefusing(Scene):
    """EVIDENCE: the hallucination rates, and the abstention behind them. 34.08s."""

    def construct(self):
        page(self)
        head = kicker("HALLUCINATION RATE — SHORTER IS BETTER",
                      "factual errors in the reasoning or the prediction")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        data = [
            ("retrieval baseline", 40 / 40.0, "40%", INK),
            ("chain-of-thought", 12 / 40.0, "12%", INK),
            ("the ReAct agent", 4 / 40.0, "4%", TERRA),
        ]
        bars, tracks = barset(data, maxw=5.4)

        trade = panel("how it gets there", [
            "the authors: \"the highest precision among the 3, but",
            "this comes at the cost of lower overall accuracy\"",
            "66% of its wrong answers say it lacks information",
        ], accent=TERRA, min_w=8.8, fs=19, title_fs=22)

        body = fit_src(VGroup(VGroup(tracks, bars), trade).arrange(DOWN, buff=0.38))
        src = source_line("arXiv:2403.04123 · §6.1 · it is safer because it answers less")

        self.play(Create(tracks), run_time=0.8)
        for r in bars:
            self.play(FadeIn(r[0]), Create(r[1]), FadeIn(r[2]), run_time=1.5)
            self.wait(1.3)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.6)
        self.play(Create(trade[0]), FadeIn(trade[1]), run_time=2.8)
        self.wait(13.6)

        point = spark("It is safer because it answers less")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(1.98)


class B07_FourLimits(Scene):
    """FALSIFIABILITY: four limits, two inside the papers. 37.16s."""

    def construct(self):
        page(self)
        head = kicker("FOUR LIMITS",
                      "two of them are the papers disagreeing with themselves")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        r1 = VGroup(hollow(color=TERRA), panel("the same paper, two words for 0.766", [
            "abstract: \"RCA accuracy\"   ·   §5.3: \"Micro-F1\"",
        ], accent=TERRA, min_w=8.6, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r2 = VGroup(hollow(color=TERRA), panel("the other paper, two datasets", [
            "abstract: \"a large IT corporation\"   ·   §7-8: Microsoft",
        ], accent=TERRA, min_w=8.6, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r3 = VGroup(hollow(), panel("no category count is given", [
            "so I cannot tell you what guessing would score",
        ], accent=INK, min_w=8.6, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r4 = VGroup(hollow(), panel("the 39% rests on 97 examples", [
            "hand-labelled, because the automatic metrics could not",
        ], accent=INK, min_w=8.6, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        rows = VGroup(r1, r2, r3, r4).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        body = fit_src(rows)
        src = source_line("I used the body's word, and said which figure is bounded")

        self.play(Create(r1[0]), FadeIn(r1[1]), run_time=2.2)
        self.wait(2.0)
        self.play(FadeIn(src), run_time=1.0)
        self.play(Create(r2[0]), FadeIn(r2[1]), run_time=2.2)
        self.wait(2.0)
        self.play(Create(r3[0]), FadeIn(r3[1]), run_time=2.2)
        self.wait(2.0)
        self.play(Create(r4[0]), FadeIn(r4[1]), run_time=2.2)
        self.wait(16.4)

        point = spark("Read the body, not the abstract")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)


class B08_Verdict(Scene):
    """VERDICT: scored, then both sides. 33.59s."""

    def construct(self):
        page(self)
        head = kicker("SCORED",
                      "three questions, three answers")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("what is scored:  a category, or a sentence — not a fix"),
            tickrow("the unseen:  a quarter of incidents, out of reach"),
            tickrow("who acts:  an engineer, in both papers"),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)

        good = panel("BE EXCITED", ["the diagnostic collection",
                                    "module has been in use at",
                                    "Microsoft for over four years —",
                                    "real, boring, enormous value"],
                     accent=INK, min_w=5.4, fs=19, title_fs=23)
        bad = panel("BE SCEPTICAL", ["of anyone offering to let you",
                                     "put the pager down — the",
                                     "published systems hand you a",
                                     "suggestion and let you decide"],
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
        self.wait(9.1)

        point = spark("A label is not a fix")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(1.99)
