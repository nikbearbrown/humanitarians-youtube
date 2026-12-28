"""Manim beats for the reel `faster-at-what-exactly`.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B01_*(Scene)` and slots the render into manim/B01.mp4).
Run-times match the MEASURED Kokoro am_onyx audio in beat_sheet.json.

Commissioned topic: "enabling faster game development as well as browser gaming
because of efficiency of coding with AI", retitled.

THREE randomised controlled trials, all read directly (see SOURCES.md):
  * Peng et al., arXiv:2302.06590 -- 55.8% faster (95% CI 21-89%), an HTTP
    server in JavaScript, 95 freelancers recruited and 35 completers
  * Paradis et al. (Google), arXiv:2410.12944 -- about 21% faster, but the
    coefficient's CI is [-0.51, 0.03] and crosses zero; "not statistically
    significant at the p<0.05 level"; 96 engineers, 474 lines of starting code
  * Becker et al. (METR), arXiv:2507.09089 -- "allowing AI actually increases
    completion time by 19%"; 16 maintainers on their own mature repos, 246
    issues randomised per task; they forecast 24% faster and afterwards believed
    20% faster

B01 splits the brief into its two claims and DECLINES the second: browser gaming
is a platform-capability question and no source on it was gathered.

Two limits here are mine rather than the papers':
  * METR's confidence interval could not be read (the HTML cut off before the
    appendix defining it), so NO interval appears beside the 19%.
  * none of the three trials studies a game, so placing game development at the
    mature-codebase end of the gradient is an inference. B08 says so on screen.

B07 DOES NOT use a shared numeric axis. The three figures are not the same
quantity -- two are time reductions and one is a time increase -- so drawing them
on one scale would invite a comparison the sources do not support. It is an
ordered card gradient instead, with the third direction arrow reversed, and the
ordering variable (how much code already existed) named beneath.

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





class B01_TwoClaims(Scene):
    """BLUF: the brief is two claims; one is declined. 21.46s."""

    def construct(self):
        page(self)
        head = kicker("THE QUESTION IS TWO QUESTIONS",
                      "and only one of them has trials behind it")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        a = panel("does AI make coding faster?", [
            "measurable, and measured",
            "three randomised trials",
            "this reel is about those",
        ], accent=TERRA, min_w=5.6, fs=20, title_fs=22)
        b = panel("does it bring games to the browser?", [
            "a platform question — what a",
            "browser can run",
            "no evidence gathered. not answered.",
        ], accent=INK_SOFT, min_w=5.6, fs=20, title_fs=22)
        pair = VGroup(a, b).arrange(RIGHT, buff=0.42, aligned_edge=UP)

        line = Text("coding speed and platform capability are not the same claim",
                    font=SANS, font_size=24, color=INK)
        body = fit_src(VGroup(pair, line).arrange(DOWN, buff=0.40))
        src = source_line("this reel answers the first one only, and says so")

        self.play(Create(a[0]), FadeIn(a[1]), run_time=2.2)
        self.play(Create(b[0]), FadeIn(b[1]), run_time=2.2)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(FadeIn(line), run_time=1.8)
        self.wait(6.3)

        point = spark("One of these I can answer")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)


class B02_ThreeQuestions(Scene):
    """FRAMEWORK: the rubric, as a structure, before any figure. 18.97s."""

    def construct(self):
        page(self)
        head = kicker("THREE QUESTIONS FOR ANY PRODUCTIVITY NUMBER",
                      "the first one explains why the trials disagree")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        cards = [
            panel("1  WHO, ON\n   WHAT CODE?", ["a stranger on an", "empty file, or a",
                                                "maintainer on years", "of their own work"],
                  accent=TERRA),
            panel("2  MEASURED, OR\n   REMEMBERED?", ["how fast it felt,", "against the clock"],
                  accent=INK_SOFT),
            panel("3  HOW MUCH OF\n   SHIPPING IS\n   TYPING?", ["for a game:", "not much"],
                  accent=INK_SOFT),
        ]
        row = fit(VGroup(*cards).arrange(RIGHT, buff=0.42, aligned_edge=UP))

        for c in row:
            self.play(Create(c[0]), FadeIn(c[1]), run_time=2.2)
            self.wait(1.4)

        point = spark("Who, and on what code")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(5.27)


class B03_Greenfield(Scene):
    """EVIDENCE: the most AI-favourable task there is. 31.59s."""

    def construct(self):
        page(self)
        head = kicker("TRIAL ONE — AN EMPTY FILE",
                      "Peng et al., 2023")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        fig = stat("55.8%", ["faster than control", "95% CI  21-89%"],
                   accent=TERRA, fig_fs=54, cap_fs=18, min_w=5.6)
        scope = VGroup(
            stat("95", ["recruited"], accent=INK, fig_fs=30, cap_fs=16, min_w=2.6),
            stat("JS", ["HTTP server"], accent=INK, fig_fs=30, cap_fs=16, min_w=2.6),
            stat("0", ["lines to start"], accent=INK, fig_fs=30, cap_fs=16, min_w=2.6),
        ).arrange(DOWN, buff=0.20)
        pair = VGroup(fig, scope).arrange(RIGHT, buff=0.46)

        note = chip("the most AI-favourable setting there is — and the result is real",
                    INK, font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(pair, note).arrange(DOWN, buff=0.38))
        src = source_line("arXiv:2302.06590 · freelancers, written from nothing")

        self.play(Create(fig[0]), FadeIn(fig[1]), run_time=2.4)
        self.wait(1.6)
        for s in scope:
            self.play(Create(s[0]), FadeIn(s[1]), run_time=1.2)
            self.wait(0.8)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.6)
        self.play(Create(note[0]), FadeIn(note[1]), run_time=2.2)
        self.wait(10.9)

        point = spark("Nobody had history in that codebase")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(1.99)


class B04_Enterprise(Scene):
    """EVIDENCE: a real task, and an interval that crosses zero. 35.17s."""

    def construct(self):
        page(self)
        head = kicker("TRIAL TWO — 474 LINES ALREADY THERE",
                      "Google, 2024 · 96 full-time engineers")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        est = panel("best estimate", [
            "about 21% faster",
            "96 engineers, 48 per condition",
        ], accent=INK, min_w=5.2, fs=20, title_fs=23)
        ci = panel("and the interval", [
            "β1 = −0.24",
            "95% CI  [−0.51, 0.03]",
            "it crosses zero",
        ], accent=TERRA, min_w=5.2, fs=20, title_fs=23)
        pair = VGroup(est, ci).arrange(RIGHT, buff=0.42, aligned_edge=UP)

        quoted = chip("the authors: \"not statistically significant at the p<0.05 level\"",
                      TERRA, font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(pair, quoted).arrange(DOWN, buff=0.40))
        src = source_line("arXiv:2410.12944 · §VI-C · the CI is on the coefficient")

        self.play(Create(est[0]), FadeIn(est[1]), run_time=2.2)
        self.play(Create(ci[0]), FadeIn(ci[1]), run_time=2.8)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.4)
        self.play(Create(quoted[0]), FadeIn(quoted[1]), run_time=2.2)
        self.wait(10.5)

        point = spark("Same direction. Far less certainty.")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(10.17)


class B05_TheSlowdown(Scene):
    """HERO: the trial that went the other way. 33.79s."""

    def construct(self):
        page(self)
        head = kicker("TRIAL THREE — THEIR OWN MATURE REPOSITORIES",
                      "METR, 2025 · 246 real issues, randomised per task")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        who = panel("the population", [
            "16 experienced developers",
            "their OWN long-standing repos",
            "5 years each on that repo —",
            "59% of its entire lifetime",
            "23,000 stars on average",
        ], accent=INK, min_w=5.8, fs=19, title_fs=22)
        fig = stat("+19%", ["completion TIME", "not 19% less speed-up"],
                   accent=TERRA, fig_fs=50, cap_fs=18, min_w=4.8)
        pair = VGroup(who, fig).arrange(RIGHT, buff=0.44, aligned_edge=UP)

        line = Text("\"allowing AI actually increases completion time by 19%\"",
                    font=SANS, font_size=24, color=INK)
        body = fit_src(VGroup(pair, line).arrange(DOWN, buff=0.38))
        src = source_line("arXiv:2507.09089 · abstract · no interval shown — see B08")

        self.play(Create(who[0]), FadeIn(who[1]), run_time=2.6)
        self.play(Create(fig[0]), FadeIn(fig[1]), run_time=2.8)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.6)
        self.play(FadeIn(line), run_time=2.0)
        self.wait(8.7)

        point = spark("More time, not less speed-up")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(10.19)


class B06_ThePerceptionGap(Scene):
    """EVIDENCE: forecast, belief, and the clock. 28.94s."""

    def construct(self):
        page(self)
        head = kicker("AND THEY WERE ASKED WHAT THEY THOUGHT",
                      "the same developers, the same tasks")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        c1 = panel("before", ["forecast:", "24% FASTER"], accent=INK_SOFT,
                   min_w=3.6, fs=19, title_fs=21)
        a1 = Text("→", font=SERIF, font_size=32, color=INK_SOFT)
        c2 = panel("after", ["believed:", "20% FASTER"], accent=INK_SOFT,
                   min_w=3.6, fs=19, title_fs=21)
        a2 = Text("→", font=SERIF, font_size=32, color=INK_SOFT)
        c3 = panel("the clock", ["measured:", "19% MORE TIME"], accent=TERRA,
                   min_w=3.6, fs=19, title_fs=21)
        row = VGroup(c1, a1, c2, a2, c3).arrange(RIGHT, buff=0.26, aligned_edge=UP)

        experts = chip("economists predicted 39% shorter · ML experts, 38%", INK,
                       font_size=21, pad=0.40, height=0.52)
        body = fit_src(VGroup(row, experts).arrange(DOWN, buff=0.42))
        src = source_line("arXiv:2507.09089 · a decade of experience each, wrong on direction")

        self.play(Create(c1[0]), FadeIn(c1[1]), run_time=1.8)
        self.play(FadeIn(a1), run_time=0.5)
        self.play(Create(c2[0]), FadeIn(c2[1]), run_time=1.8)
        self.play(FadeIn(a2), run_time=0.5)
        self.play(Create(c3[0]), FadeIn(c3[1]), run_time=2.2)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(experts[0]), FadeIn(experts[1]), run_time=2.2)
        self.wait(11.0)

        point = spark("Everyone asked got it wrong")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.04)


class B07_TheGradient(Scene):
    """EVIDENCE: the three trials as one gradient. 33.06s."""

    def construct(self):
        page(self)
        head = kicker("ORDER THEM BY HOW MUCH CODE WAS ALREADY THERE",
                      "not three contradictions — three points on one line")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        g1 = panel("an empty file", ["a stranger, from nothing", "→  55.8% faster"],
                   accent=INK, min_w=4.4, fs=19, title_fs=21)
        g2 = panel("474 lines", ["an engineer at the firm", "→  ~21%, not significant"],
                   accent=INK, min_w=4.4, fs=19, title_fs=21)
        g3 = panel("a 5-year repository", ["its own maintainer", "←  19% MORE time"],
                   accent=TERRA, min_w=4.4, fs=19, title_fs=21)
        row = VGroup(g1, g2, g3).arrange(RIGHT, buff=0.30, aligned_edge=UP)

        axis = Text("how much code the work already carries  →",
                    font=MONO, font_size=21, color=INK_SOFT)
        where = chip("shipping a game sits at the right-hand end: engine, assets, certification",
                     TERRA, font_size=20, pad=0.38, height=0.50)
        body = fit_src(VGroup(row, axis, where).arrange(DOWN, buff=0.32))
        src = source_line("the figures are each study's own wording · not a shared scale")

        for g in (g1, g2, g3):
            self.play(Create(g[0]), FadeIn(g[1]), run_time=2.0)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(2.6)
        self.play(FadeIn(axis), run_time=1.6)
        self.wait(3.0)
        self.play(Create(where[0]), FadeIn(where[1]), run_time=2.2)
        self.wait(11.3)

        point = spark("One line, three points")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.06)


class B08_FourLimits(Scene):
    """FALSIFIABILITY: four limits, two of them mine. 40.87s."""

    def construct(self):
        page(self)
        head = kicker("FOUR LIMITS",
                      "the first costs me a number · the last is my own reasoning")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        r1 = VGroup(hollow(color=TERRA), panel("an interval I could not read", [
            "the page cut off before the appendix defining it —",
            "so no interval appears beside the 19%",
        ], accent=TERRA, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r2 = VGroup(hollow(), panel("Google's interval is on the coefficient", [
            "converting it to a percentage would be my arithmetic",
        ], accent=INK, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r3 = VGroup(hollow(), panel("55.8% is conditional on finishing", [
            "95 recruited · 35 completed across both groups",
        ], accent=INK, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        r4 = VGroup(hollow(color=TERRA), panel("none of these three is a game", [
            "no engine, no asset pipeline, no certification —",
            "the step from software to games is mine",
        ], accent=TERRA, min_w=8.4, fs=19, title_fs=21)).arrange(RIGHT, buff=0.26)

        rows = VGroup(r1, r2, r3, r4).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
        body = fit_src(rows)
        src = source_line("what I could not read is not evidence, and is not on screen")

        self.play(Create(r1[0]), FadeIn(r1[1]), run_time=2.2)
        self.wait(2.2)
        self.play(FadeIn(src), run_time=1.0)
        self.play(Create(r2[0]), FadeIn(r2[1]), run_time=2.2)
        self.wait(2.2)
        self.play(Create(r3[0]), FadeIn(r3[1]), run_time=2.2)
        self.wait(2.2)
        self.play(Create(r4[0]), FadeIn(r4[1]), run_time=2.4)
        self.wait(19.3)

        point = spark("That step is mine, not theirs")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(2.07)


class B09_Verdict(Scene):
    """VERDICT: scored, then both sides. 37.58s."""

    def construct(self):
        page(self)
        head = kicker("SCORED",
                      "three questions, three answers")
        self.play(FadeIn(head, shift=UP * 0.2), run_time=0.9)

        rows = VGroup(
            tickrow("who, on what code:  positive on empty files, negative on your own"),
            tickrow("measured or remembered:  they were wrong about the direction"),
            tickrow("how much of shipping is typing:  for a game, not much"),
        ).arrange(DOWN, buff=0.24, aligned_edge=LEFT)

        good = panel("BE EXCITED", ["about prototyping — on an",
                                    "empty file the measured",
                                    "effect is large and the",
                                    "interval stays above zero"],
                     accent=INK, min_w=5.4, fs=19, title_fs=23)
        bad = panel("BE SCEPTICAL", ["of the same multiplier on a",
                                     "four-year-old engine",
                                     "integration — the one trial",
                                     "run there got the other sign"],
                    accent=TERRA, min_w=5.4, fs=19, title_fs=23)
        pair = VGroup(good, bad).arrange(RIGHT, buff=0.44, aligned_edge=UP)

        body = fit_src(VGroup(rows, pair).arrange(DOWN, buff=0.38))
        src = source_line("the browser half is about what browsers can run · not answered here")

        for r in rows:
            self.play(Create(r[0]), FadeIn(r[1]), run_time=1.4)
            self.wait(1.2)
        self.play(FadeIn(src), run_time=1.0)
        self.wait(3.0)
        self.play(Create(good[0]), FadeIn(good[1]), run_time=2.6)
        self.wait(2.6)
        self.play(Create(bad[0]), FadeIn(bad[1]), run_time=2.6)
        self.wait(13.1)

        point = spark("Faster at what, exactly?")
        self.play(FadeIn(point, shift=UP * 0.2), run_time=2.0)
        self.wait(1.98)
