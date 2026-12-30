"""
Manim scenes for 2026-12-23-floor-effects
"Floor Effects: When a Measurement's Minimum Erases the Category Below It"

Named, standard measurement-science concept explainer (not a report of a live
incident). Teaches FLOOR EFFECTS -- and its mirror-image counterpart, CEILING
EFFECTS -- a real, named, standard concept in psychometrics, UX research, ML
evaluation, and survey design: when a measurement instrument's minimum (or
maximum) possible value is set such that it coincides with or sits above (or
below) the boundary of the lowest (or highest) meaningful category, so that a
whole range of the underlying thing you're actually trying to measure gets
compressed into one bucket and becomes invisible to the instrument.

DISTINCT FROM PRIOR WEEKS (duplicated-gates, training-serving-skew, multi-head
models, embedding staleness, singleton state): this video is specifically
about a measurement INSTRUMENT'S OWN RANGE LIMITS distorting what it can
detect -- a named term with its own literature (psychometrics, survey
methodology, test construction) -- not a "two things disagree" framing.

Every non-obvious real-world claim in this video was verified via live
WebSearch/WebFetch against a credible source (Wikipedia's Floor effect /
Ceiling effect (statistics) articles, Utrecht University's Matilda
methodology reference, Koedel & Betts' educational-testing ceiling-effect
paper, Duke CEMMT's 2025-12-24 patient-reported-outcomes post by Chad Cook
PT PhD FAPTA, and Ott et al. 2022 Nature Communications on AI benchmark
saturation) rather than asserted from memory -- see FACTCHECK.md and
SOURCES.md for the full citation trail.

The ONE quantified falsifiability claim in this video (B05) is backed by a
real, reproducible local demo in verification/floor_effect_demo.py over a
from-scratch synthetic scorer -- reported as one real run, not a re-run of
real K1 data. B02/B04 name a real, ALREADY-FIXED bug from today (K1, mycroft's
regulatory-intelligence pipeline) as an honest, historical hook and worked
example, confirmed by direct read of
/Users/pranavijs/mycroft/scripts/regulatory-intel/K1-VERIFICATION.md and
workflow.dev.json immediately before writing these scenes -- NOT a live bug
report; the fix is already landed in the reference source. The underlying
bug is also the subject of a SEPARATE sibling "work" video this week
(../2026-12-23-the-tier-that-couldnt-exist/, not touched by this build) --
this video only uses it as one named, generic, already-fixed illustration of
the general lesson.

B00_TitleCard            -- silent title card (TITLE)
B01_ExecSummary           -- spoken personal-intro card (EXEC-SUMMARY)
B02_TheImpossibleZero     -- four-tier live distribution, Low=0 called out as impossible, not rare (HOOK)
B03_FloorCeilingDefined   -- FLOOR EFFECT / CEILING EFFECT named and defined before any example (FRAMEWORK)
B04_FloorMeetsBoundary    -- the real K1 code: baseline 5 collides with Medium threshold >=5 (WORKED-EXAMPLE)
B05_RareVsImpossible      -- real demo: floor-effect scenario (0/100k, proven) vs merely-rare scenario (387/100k, reached) (FALSIFIABILITY)
B06_RealWorldNote         -- standardized tests, clinical PROMs, AI benchmark saturation, all cited (REAL-WORLD-NOTE)
B07_AuditChecklist        -- the floor/ceiling audit checklist as a concrete task to try today (SCAFFOLDED-TASK)
B08_Statement             -- takeaway statement card (TAKEAWAY)
B09_BrandOutro            -- @HumanitariansAI sign-off (SIGN-OFF)

All 10 beats are self-contained Manim scenes, no pantry stills, no Remotion
(confirmed no library fit via `./art scenes` before authoring -- GATE L).
Palette + house idioms (fit(), T(), panel(), box_around(), stat_row(),
metric_panel(), code_block()) copied verbatim from this fellow's sibling reel
(2026-12-15-training-serving-skew) for visual consistency across the series.
Plain Text (Pango) throughout, never Integer/DecimalNumber/MathTex -- no
LaTeX installed; every string shown is a plain Text string.

CRITICAL HOUSE-STYLE RULE: Manim's Text() has a real empirically-confirmed
Pango/Cairo rendering bug where creating Text() directly at font_size <= ~24
inserts phantom gaps inside words (e.g. "video" -> "v ideo"). Every piece of
on-screen text in this file goes through T() below, never Text() directly.

TIMING NOTE: self.wait()/run_time values are tuned to each beat's *measured*
Kokoro audio duration (beat_sheet.json -> actual_duration_s), not a
pre-audio estimate, per the toolkit's audio-first rule. See the per-class
comment above each scene's final self.wait() for the exact arithmetic. A
small (+0.1-0.2s) overshoot margin is deliberately added on several beats:
compile.py's ffmpeg retime path reliably DOWNSAMPLES (trims) an overshot
clip but cannot reliably UPSAMPLE a clip by less than one full frame -- see
this fellow's sibling reel's BUILD-LOG.md.

CANVAS-FILL NOTE: every beat below wraps its real content in a generously
sized, visibly bordered frame/panel sized from the content's OWN measured
bounds, per this project's canvas-fill requirement (55-80% of the safe area).

B02/B04 VERBATIM-CODE NOTE: every quoted number and code line is copied
verbatim from K1-VERIFICATION.md / workflow.dev.json, confirmed by direct
read immediately before writing this scene -- see FACTCHECK.md's verbatim
accuracy check. mycroft is read-only reference; nothing inside it was
modified by this build.
"""

from manim import *
import numpy as np

PALETTE = {
    "bg":     "#F3EBDD",  # CREAM
    "ink":    "#2F2A26",  # INK
    "teal":   "#1F4E5F",  # good / CVD-safe cool -- only ever legible on "bg"
    "teal_on_ink": "#5FB8CC",  # lightened teal for ink backgrounds (6.23:1) --
                          # use this, never "teal", for teal text/strokes on
                          # any ink-background scene or ink-filled panel.
    "crimson": "#E4572E", # bad / CVD-safe warm -- only safe as a STROKE/accent
                          # on ink; use "gold" for bad/alert TEXT on ink.
    "slate":  "#29335C",  # structure -- use "sage" for any note/tag text on ink.
    "gold":   "#F3A712",  # fill/stroke/accent; also safe as alert TEXT on ink.
    "sage":   "#A8C686",  # human / growth / confirmed; safe secondary text on ink.
}

MONO = "Courier New"


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


SAFE_TEXT_BASE = 48  # empirically confirmed clean; Pango/Cairo hinting artifact appears at font_size <= ~24

def T(text, font_size=48, **kwargs):
    """Always renders Text at a large, hinting-safe font_size, then scales
    geometrically to the visually-intended size -- avoids the Pango/Cairo
    small-font-size artifact (see module docstring)."""
    t = Text(text, font_size=SAFE_TEXT_BASE, **kwargs)
    if font_size != SAFE_TEXT_BASE:
        t.scale(font_size / SAFE_TEXT_BASE)
    return t


def panel(width, height, fill=None, stroke=None, corner_radius=0.12, opacity=1.0):
    return RoundedRectangle(
        width=width, height=height, corner_radius=corner_radius,
        fill_color=fill or PALETTE["ink"], fill_opacity=opacity,
        stroke_color=stroke or PALETTE["slate"], stroke_width=2,
    )


def box_around(mob, buff=0.12, color=None):
    r = Rectangle(
        width=mob.width + 2 * buff, height=mob.height + 2 * buff,
        stroke_color=color or PALETTE["gold"], stroke_width=3, fill_opacity=0,
    )
    r.move_to(mob.get_center())
    return r


def stat_row(label, value, label_color, value_color, font_size=22, value_font_size=None):
    value_font_size = value_font_size or font_size
    label_t = T(label, color=label_color, font_size=font_size - 4, font=MONO, weight="BOLD")
    value_t = T(value, color=value_color, font_size=value_font_size, font=MONO, weight="BOLD")
    return VGroup(label_t, value_t).arrange(RIGHT, buff=0.35)


def metric_panel(label_text, label_color, row_group, fill, stroke, buff=0.3):
    label = T(label_text, color=label_color, font_size=18, font=MONO, weight="BOLD")
    content = VGroup(label, row_group).arrange(DOWN, buff=0.32)
    box = panel(width=content.width + 0.9, height=content.height + 0.55,
                fill=fill, stroke=stroke, corner_radius=0.15, opacity=1.0)
    box.move_to(content.get_center())
    return VGroup(box, content), box, content


def code_block(file_label, code_lines, code_color, max_w=9.2):
    lbl = fit(T(file_label, color=PALETTE["sage"], font_size=16, font=MONO), max_w)
    lines = VGroup(*[
        fit(T(l, color=code_color, font_size=20, font=MONO, weight="BOLD"), max_w) for l in code_lines
    ]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    return VGroup(lbl, lines).arrange(DOWN, buff=0.1, aligned_edge=LEFT)


# --------------------------------------------------------------------------- #
# B00 -- TITLE: silent opening card, video title + @HumanitariansAI, no VO.
# measured (silent) duration: 4.127347s (fixed target, not measured narration).
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_line1 = fit(T("Floor Effects:", color=PALETTE["ink"], font_size=40, weight="BOLD"), 12.2)
        title_line2 = fit(T("When a Measurement's Minimum Erases the Category Below It",
                             color=PALETTE["ink"], font_size=26, weight="BOLD"), 12.2)
        title = VGroup(title_line1, title_line2).arrange(DOWN, buff=0.32)

        top_rule = Line(LEFT * 2.6, RIGHT * 2.6, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 2.6, RIGHT * 2.6, color=PALETTE["gold"], stroke_width=3)
        handle = T("@HumanitariansAI", color=PALETTE["slate"], font_size=36)

        VGroup(top_rule, title, bottom_rule, handle).arrange(DOWN, buff=0.8).move_to(ORIGIN)

        frame = panel(width=11.8, height=6.8, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.6)
        self.play(Create(bottom_rule), FadeIn(handle, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 1.6s; remainder set by measured B00 duration (4.127347s)
        self.wait(2.527347)


# --------------------------------------------------------------------------- #
# B01 -- EXEC-SUMMARY: spoken personal-intro card (name + one-line thesis).
# TIMING: measured B01 duration 20.76s.
# --------------------------------------------------------------------------- #
class B01_ExecSummary(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        top_rule = Line(LEFT * 3.4, RIGHT * 3.4, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 3.4, RIGHT * 3.4, color=PALETTE["gold"], stroke_width=3)

        badge = Circle(radius=0.55, color=PALETTE["teal"], fill_color=PALETTE["teal"],
                        fill_opacity=0.15, stroke_width=3)
        initials = T("SPJ", color=PALETTE["teal"], font_size=30, font=MONO, weight="BOLD")
        initials.move_to(badge.get_center())
        badge_group = VGroup(badge, initials)

        name = fit(T("Sai Pranavi J.", color=PALETTE["ink"], font_size=42, weight="BOLD"), 9.0)
        role = fit(T("Humanitarians AI Fellow", color=PALETTE["slate"], font_size=22), 7.0)
        name_block = VGroup(name, role).arrange(DOWN, buff=0.15)
        header_row = VGroup(badge_group, name_block).arrange(RIGHT, buff=0.4)

        summary_lines = [
            "This video: floor effects — a named problem in",
            "psychometrics and measurement design. An instrument's",
            "own lowest possible score sits at or above a category's",
            "real boundary, compressing real variation out of sight.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=25), 11.6) for l in summary_lines
        ]).arrange(DOWN, buff=0.2)

        VGroup(top_rule, header_row, summary, bottom_rule).arrange(DOWN, buff=0.6).move_to(ORIGIN)

        frame = panel(width=11.8, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(name_block, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        # sum of plays = 2.1s; remainder set by measured B01 duration (20.76s)
        self.wait(18.66)


# --------------------------------------------------------------------------- #
# B02 -- HOOK: four-tier live distribution. Low=0 called out as a structurally
# different kind of broken ("rare" vs "impossible"), teeing up B03's named
# term. Real numbers, confirmed by direct read of K1-VERIFICATION.md.
# --------------------------------------------------------------------------- #
class B02_TheImpossibleZero(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Four severity tiers. One of them is empty.", color=PALETTE["bg"], font_size=30), 11.8)
        title.to_edge(UP, buff=0.65)
        self.play(Write(title), run_time=0.5)
        self.wait(0.4)

        rows = VGroup(
            stat_row("CRITICAL:", "33", PALETTE["bg"], PALETTE["sage"], font_size=24),
            stat_row("HIGH:", "98", PALETTE["bg"], PALETTE["sage"], font_size=24),
            stat_row("MEDIUM:", "280", PALETTE["bg"], PALETTE["sage"], font_size=24),
            stat_row("LOW:", "0", PALETTE["bg"], PALETTE["gold"], font_size=24),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "411 LIVE ROWS, REAL DISTRIBUTION", PALETTE["gold"], rows,
            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title, DOWN, buff=0.55)

        self.play(Create(panel_box), run_time=0.4)
        self.wait(0.2)
        self.play(FadeIn(panel_content, lag_ratio=0.15), run_time=0.9)
        self.wait(1.4)

        low_row = rows[3]
        low_box = box_around(low_row, buff=0.14, color=PALETTE["gold"])
        self.play(Create(low_box), run_time=0.3)
        self.wait(0.6)

        tag_row = VGroup(
            T("RARE = UNUSUAL", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD"),
            T("ZERO, EVERY TIME = IMPOSSIBLE", color=PALETTE["gold"], font_size=20, font=MONO, weight="BOLD"),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        tag_row.next_to(panel_group, DOWN, buff=0.55)
        self.play(FadeIn(tag_row[0]), run_time=0.3)
        self.wait(0.5)
        self.play(FadeIn(tag_row[1]), run_time=0.3)
        self.wait(1.0)

        content_group = VGroup(title, panel_group, low_box, tag_row)
        top_rule3 = Line(LEFT * 5.4, RIGHT * 5.4, color=PALETTE["gold"], stroke_width=4)
        overlay_line1 = fit(T("...and it has a name.", color=PALETTE["gold"], font_size=80, weight="BOLD"), 11.8)
        overlay_line2 = fit(T("A floor effect.", color=PALETTE["bg"], font_size=68, weight="BOLD"), 11.8)
        overlay_line3 = fit(T("(and its mirror: a ceiling effect)", color=PALETTE["sage"], font_size=34), 11.8)
        bottom_rule3 = Line(LEFT * 5.4, RIGHT * 5.4, color=PALETTE["gold"], stroke_width=4)
        overlay = VGroup(top_rule3, overlay_line1, overlay_line2, overlay_line3, bottom_rule3).arrange(DOWN, buff=0.85)
        self.play(FadeOut(content_group), run_time=0.5)
        self.play(FadeIn(overlay, scale=1.1), run_time=0.6)
        # sum of plays = 0.5+0.4+0.9+0.3+0.3+0.3+0.5+0.6 = 3.8s
        # waits above = 0.4+0.2+1.4+0.6+0.5+1.0 = 4.1s
        # remainder set by measured B02 duration (22.34s), plus a small
        # safety margin (overshoot is safe; see module docstring).
        self.wait(14.49)


# --------------------------------------------------------------------------- #
# B03 -- FRAMEWORK: FLOOR EFFECT and CEILING EFFECT named and defined,
# sourced to real psychometrics references, before any example.
# --------------------------------------------------------------------------- #
class B03_FloorCeilingDefined(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Two named terms, before any example:", color=PALETTE["ink"], font_size=28, weight="BOLD"), 11.8)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(0.5)

        def term_card(head, body_lines, color):
            head_t = fit(T(head, color=color, font_size=28, weight="BOLD"), 5.3)
            body_t = VGroup(*[
                fit(T(l, color=PALETTE["ink"], font_size=19), 5.3) for l in body_lines
            ]).arrange(DOWN, buff=0.17, aligned_edge=LEFT)
            card = VGroup(head_t, body_t).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
            box = panel(width=card.width + 0.8, height=card.height + 1.0,
                        fill=PALETTE["bg"], stroke=color, corner_radius=0.15, opacity=1.0)
            box.move_to(card.get_center())
            return VGroup(box, card)

        floor_card = term_card("FLOOR EFFECT", [
            "Instrument's own minimum sits",
            "at/above the lowest category's",
            "real boundary — that category",
            "becomes invisible, by design.",
        ], PALETTE["teal"])
        ceiling_card = term_card("CEILING EFFECT", [
            "The mirror case: scores pile",
            "up at the instrument's own",
            "maximum, so the HIGHEST",
            "category can't be told apart.",
        ], PALETTE["crimson"])

        cards = VGroup(floor_card, ceiling_card).arrange(RIGHT, buff=0.45)
        cards.scale(1.42)
        cards.next_to(title, DOWN, buff=0.45)
        self.play(FadeIn(floor_card, shift=UP * 0.1), run_time=0.6)
        self.wait(5.0)
        self.play(FadeIn(ceiling_card, shift=UP * 0.1), run_time=0.6)
        self.wait(5.0)

        citation = fit(T("Source: Wikipedia Floor/Ceiling effect; Utrecht Univ. Matilda methodology reference",
                         color=PALETTE["slate"], font_size=18), 11.4)
        citation.next_to(cards, DOWN, buff=0.5)
        self.play(FadeIn(citation), run_time=0.4)
        # sum of plays = 0.5+0.6+0.6+0.4 = 2.1s
        # waits above = 0.5+5.0+5.0 = 10.5s
        # remainder set by measured B03 duration (20.59s), plus a small
        # safety margin.
        self.wait(8.09)


# --------------------------------------------------------------------------- #
# B04 -- WORKED-EXAMPLE: the real K1 code. baseline=5 (calculateBasicUrgency)
# collides with Medium's own threshold (determineImpactLevel, >=5). Verbatim
# real code, confirmed by direct read of K1-VERIFICATION.md/workflow.dev.json.
# --------------------------------------------------------------------------- #
class B04_FloorMeetsBoundary(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("The floor, in the real code.", color=PALETTE["bg"], font_size=30, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.65)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.8)

        block1 = code_block("calculateBasicUrgency() — baseline", [
            "let score = 5;  // baseline",
            "return Math.min(score, 10);  // only ever adds",
        ], PALETTE["sage"])
        block2 = code_block("determineImpactLevel() — Medium threshold (pre-fix)", [
            "if (urgencyScore >= 5) return 'Medium';",
            "// <- baseline score already satisfies this",
        ], PALETTE["gold"])
        code_rows = VGroup(block1, block2).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        code_rows.scale(1.3)
        code_panel = panel(width=code_rows.width + 1.0, height=code_rows.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"], corner_radius=0.15, opacity=1.0)
        code_panel.next_to(top_rule, DOWN, buff=0.45)
        code_rows.move_to(code_panel.get_center())

        self.play(Create(code_panel), run_time=0.4)
        self.play(FadeIn(block1, shift=UP * 0.08), run_time=0.5)
        self.wait(2.0)
        self.play(FadeIn(block2, shift=UP * 0.08), run_time=0.5)
        self.wait(2.0)

        five_a = block1[1][0]
        five_b = block2[1][0]
        collide_box1 = box_around(five_a, buff=0.06, color=PALETTE["crimson"])
        collide_box2 = box_around(five_b, buff=0.06, color=PALETTE["crimson"])
        self.play(Create(collide_box1), Create(collide_box2), run_time=0.4)
        self.wait(1.8)

        tag = fit(T("FLOOR = BOUNDARY — A TEXTBOOK FLOOR EFFECT", color=PALETTE["crimson"], font_size=26, font=MONO, weight="BOLD"), 11.2)
        tag.next_to(code_panel, DOWN, buff=0.45)
        self.play(FadeIn(tag), run_time=0.4)
        # sum of plays = 0.5+0.4+0.5+0.5+0.4+0.4 = 2.7s
        # waits above = 0.8+2.0+2.0+1.8 = 6.6s
        # remainder set by measured B04 duration (22.22s), plus a small
        # safety margin.
        self.wait(13.02)


# --------------------------------------------------------------------------- #
# B05 -- FALSIFIABILITY: real demo results. Scenario A (floor==boundary) is
# PROVEN impossible for every input (0/100,000); scenario C (merely rare,
# p=0.004, uncorrelated with any floor) is uncommon but REACHED (387/100,000).
# Real numbers from this session's verification/floor_effect_demo.py run.
# --------------------------------------------------------------------------- #
class B05_RareVsImpossible(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Rare still happens. Impossible never does.", color=PALETTE["ink"], font_size=27, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.65)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(1.0)

        panel_label = fit(T("REAL DEMO — N = 100,000 SIMULATED ITEMS EACH", color=PALETTE["slate"], font_size=16, font=MONO, weight="BOLD"), 10.8)
        panel_label.next_to(top_rule, DOWN, buff=0.35)
        self.play(FadeIn(panel_label), run_time=0.3)
        self.wait(0.6)

        floor_rows = VGroup(
            stat_row("FLOOR EFFECT (floor==boundary):", "0 / 100,000", PALETTE["ink"], PALETTE["crimson"], font_size=19),
            stat_row("PROVEN FOR EVERY INPUT:", "YES", PALETTE["ink"], PALETTE["crimson"], font_size=19),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        rare_rows = VGroup(
            stat_row("MERELY RARE (p=0.004, no floor):", "387 / 100,000", PALETTE["ink"], PALETTE["teal"], font_size=19),
            stat_row("REACHABLE, GIVEN ENOUGH DATA:", "YES", PALETTE["ink"], PALETTE["teal"], font_size=19),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)

        panel_a, box_a, _ = metric_panel("SCENARIO A", PALETTE["crimson"], floor_rows, fill=PALETTE["bg"], stroke=PALETTE["crimson"])
        panel_c, box_c, _ = metric_panel("SCENARIO C", PALETTE["teal"], rare_rows, fill=PALETTE["bg"], stroke=PALETTE["teal"])
        two_panels = VGroup(panel_a, panel_c).arrange(DOWN, buff=0.4)
        two_panels.next_to(panel_label, DOWN, buff=0.45)

        self.play(Create(box_a), run_time=0.4)
        self.play(FadeIn(panel_a[1], lag_ratio=0.1), run_time=0.7)
        self.wait(2.2)
        self.play(Create(box_c), run_time=0.4)
        self.play(FadeIn(panel_c[1], lag_ratio=0.1), run_time=0.7)
        self.wait(2.2)

        closing = fit(T("Provable from the formula alone — before touching live data.",
                        color=PALETTE["ink"], font_size=20), 11.6)
        closing.to_edge(DOWN, buff=0.65)
        bottom_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        # sum of plays = 0.5+0.3+0.4+0.7+0.4+0.7+0.5 = 3.5s
        # waits above = 1.0+0.6+2.2+2.2 = 6.0s
        # remainder set by measured B05 duration (26.42s), plus a small
        # safety margin.
        self.wait(17.1)


# --------------------------------------------------------------------------- #
# B06 -- REAL-WORLD-NOTE: three cited, real-world floor/ceiling effect
# examples. Generic/qualitative ML framing per task spec -- no specific real
# model/vendor benchmarked, no invented statistics.
# --------------------------------------------------------------------------- #
class B06_RealWorldNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("The same mechanism, three different instruments.", color=PALETTE["ink"], font_size=26, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.6)
        top_rule = Line(LEFT * 5.6, RIGHT * 5.6, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.48)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.5)

        def note_card(num, head, body, color):
            badge = Square(side_length=0.5, color=color, stroke_width=3, fill_color=color, fill_opacity=0.12)
            badge_num = T(str(num), color=color, font_size=22, font=MONO, weight="BOLD")
            badge_num.move_to(badge.get_center())
            head_t = T(head, color=color, font_size=23, weight="BOLD")
            head_row = VGroup(VGroup(badge, badge_num), head_t).arrange(RIGHT, buff=0.25)
            body_t = fit(T(body, color=PALETTE["ink"], font_size=18), 10.2)
            row = VGroup(head_row, body_t).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            body_t.align_to(head_t, LEFT)
            return row

        card1 = note_card(1, "Standardized Testing",
                           "A too-easy test ceiling-compresses scores at the top (Koedel & Betts).",
                           PALETTE["teal"])
        card2 = note_card(2, "Clinical Outcome Scales",
                           "89,205 real patients scored near-perfect on a PROM — a ceiling effect (Duke CEMMT, Cook 2025).",
                           PALETTE["crimson"])
        card3 = note_card(3, "AI Benchmarks",
                           "Benchmarks trend toward saturation over time, scores clustering near the ceiling (Ott et al. 2022).",
                           PALETTE["slate"])

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        list_panel = panel(width=cards.width + 1.6, height=cards.height + 1.0,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(DOWN * 0.1)
        cards.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.wait(0.3)
        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(6.0)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(6.0)
        self.play(FadeIn(card3, shift=UP * 0.1), run_time=0.5)
        self.wait(6.0)

        closing = fit(T("Same mechanism, different instruments.", color=PALETTE["gold"], font_size=22, weight="BOLD"), 11.6)
        closing.to_edge(DOWN, buff=0.65)
        self.play(Write(closing), run_time=0.5)
        # sum of plays = 0.5+0.4+0.5+0.5+0.5+0.5 = 2.9s
        # waits above = 0.5+0.3+6.0+6.0+6.0 = 18.8s
        # remainder set by measured B06 duration (25.78s), plus a small
        # safety margin.
        self.wait(4.2)


# --------------------------------------------------------------------------- #
# B07 -- SCAFFOLDED-TASK: the floor/ceiling audit checklist as a concrete,
# actionable task to try today.
# --------------------------------------------------------------------------- #
class B07_AuditChecklist(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Try this today:", color=PALETTE["ink"], font_size=30), 11.8)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(0.6)

        def checklist_item(text):
            box = Square(side_length=0.85, color=PALETTE["teal"], stroke_width=4, fill_opacity=0)
            check = fit(T(text, color=PALETTE["ink"], font_size=22), 9.8)
            row = VGroup(box, check).arrange(RIGHT, buff=0.5)
            return row, box

        row1, box1 = checklist_item("Find the instrument's own mathematical min/max.")
        row2, box2 = checklist_item("Find your lowest/highest category's real boundary.")
        row3, box3 = checklist_item("Compare them — before touching a single row of data.")

        items = VGroup(row1, row2, row3).arrange(DOWN, aligned_edge=LEFT, buff=0.9)
        list_panel = panel(width=items.width + 1.8, height=items.height + 0.7,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(UP * 0.05)
        items.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.play(FadeIn(items), run_time=0.6)
        self.wait(0.8)

        def make_check(box):
            c1 = Line(box.get_corner(DL), box.get_center(), color=PALETTE["teal"], stroke_width=4)
            c2 = Line(box.get_center(), box.get_corner(UR), color=PALETTE["teal"], stroke_width=4)
            return VGroup(c1, c2)

        mark1, mark2, mark3 = make_check(box1), make_check(box2), make_check(box3)

        self.play(Create(mark1), run_time=0.3)
        self.wait(5.0)
        self.play(Create(mark2), run_time=0.3)
        self.wait(5.0)
        self.play(Create(mark3), run_time=0.3)
        self.wait(5.0)

        closing1 = fit(T("A floor or ceiling effect is provable from the formula alone —",
                         color=PALETTE["ink"], font_size=19), 11.6)
        closing2 = fit(T("it doesn't need a single row of live data to be real.",
                         color=PALETTE["ink"], font_size=19), 11.6)
        closing_block = VGroup(closing1, closing2).arrange(DOWN, buff=0.15)
        closing_block.to_edge(DOWN, buff=0.68)
        self.play(FadeIn(closing_block, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.4+0.6+0.3+0.3+0.3+0.4 = 2.8s
        # waits above = 0.6+0.8+5.0+5.0+5.0 = 16.4s
        # remainder set by measured B07 duration (20.18s), plus a small
        # safety margin.
        self.wait(0.98)


# --------------------------------------------------------------------------- #
# B08 -- TAKEAWAY: statement card.
# --------------------------------------------------------------------------- #
class B08_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        line1 = fit(T("A category a scorer can never reach", color=PALETTE["bg"], font_size=44, weight="BOLD"), 12.8)
        line1b = fit(T("isn't rare. It's invisible by construction.", color=PALETTE["bg"], font_size=42, weight="BOLD"), 12.8)
        line2 = fit(T("Check the floor against the boundary —", color=PALETTE["gold"], font_size=38), 12.8)
        line2b = fit(T("before you trust what's missing.", color=PALETTE["gold"], font_size=38, weight="BOLD"), 12.8)

        block1 = VGroup(line1, line1b).arrange(DOWN, buff=0.55)
        block2 = VGroup(line2, line2b).arrange(DOWN, buff=0.45)
        content = VGroup(block1, block2).arrange(DOWN, buff=1.5).move_to(ORIGIN)

        frame = panel(width=content.width + 1.8, height=content.height + 1.2,
                       fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)
        frame.move_to(content.get_center())

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(block1, shift=UP * 0.1), run_time=0.6)
        self.wait(1.6)
        self.play(FadeIn(block2, shift=UP * 0.1), run_time=0.6)
        self.wait(1.2)

        question_box = box_around(block2, buff=0.16, color=PALETTE["gold"])
        self.play(Create(question_box), run_time=0.3)
        # sum of plays = 0.3+0.6+0.6+0.3 = 1.8s, waits above = 2.8s;
        # remainder set by measured B08 duration (9.07s), plus a small
        # safety margin.
        self.wait(4.53)


# --------------------------------------------------------------------------- #
# B09 -- SIGN-OFF: @HumanitariansAI, explained with Claude Code, in for Sai
# Pranavi J. Narration ("Explained with Claude Code.") is short by design.
# --------------------------------------------------------------------------- #
class B09_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=86), 11.6)
        accent = Line(LEFT * 3.6, RIGHT * 3.6, color=PALETTE["gold"], stroke_width=3)
        fixed_line = fit(T("explained with Claude Code", color=PALETTE["ink"], font_size=46), 11.0)
        tagline = fit(T("in for Sai Pranavi J.", color=PALETTE["ink"], font_size=40), 11.0)
        content = VGroup(handle, accent, fixed_line, tagline).arrange(DOWN, buff=0.85).move_to(ORIGIN)

        frame_w = min(content.width + 1.8, 12.4)
        frame_h = min(content.height + 1.1, 7.2)
        frame = panel(width=frame_w, height=frame_h,
                       fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.5)
        # sum of plays = 0.5s; remainder set by measured B09 duration (1.51s)
        self.wait(1.12)
