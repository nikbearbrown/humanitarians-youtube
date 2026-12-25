"""
Manim scenes for 2026-12-02-multi-head-models-score-vs-label
"Multi-Head Models: When the Score and the Label Disagree"

General AI/ML topic explainer (not a report of a live bug). Teaches a
reusable 3-question test -- Name the Constraint / Trace the Logic / Gate on
Both -- for reasoning about multi-head models and multi-signal systems: a
system (classical rule-based, or a real multi-task ML model with two output
heads -- e.g. a regression head predicting a continuous severity score and a
classification head predicting a discrete category) that produces two
outputs over the same input which are correlated in the training/design data
but not mathematically constrained to agree. Nothing enforces consistency
between the two heads/signals unless something explicit adds that
constraint (a consistency loss term, a joint calibration step, or downstream
logic that checks both rather than trusting one in isolation). Distinct from
this fellow's fourteen earlier videos -- in particular NOT calibration
(a single model's confidence vs its own accuracy -- a different question
from two signals disagreeing with each other) and NOT Goodhart's Law /
proxy metrics (a proxy breaking down under OPTIMIZATION PRESSURE -- this
video's mechanism has no adversary and no optimization pressure at all; see
FACTCHECK.md #5). The ONE quantified claim in this video (B04/B05's
mechanism) is backed by a real, reproducible local demo in verification/
over a from-scratch toy dataset -- reported as one real run, not a general
benchmark. B06 names a real, ALREADY-FIXED bug from this week (H1, mycroft's
regulatory-intel alert gate) as an honest real-world illustration, confirmed
by direct source read -- NOT a live bug report; the fix is already landed in
the reference source (see FACTCHECK.md #3). The underlying bug is also the
subject of a SEPARATE sibling "work" video this week
(../2026-12-02-the-alert-that-trusted-the-wrong-score/, not touched by this
build) -- this video only uses it as one named, generic, already-fixed
illustration of the general lesson.

B00_TitleCard                   -- silent title card (TITLE)
B01_ExecSummary                 -- spoken personal-intro card (EXEC-SUMMARY)
B02_TwoHeadsHook                -- one input, two heads -- correlated or constrained? (HOOK)
B03_ThreeQuestionsFramework     -- all 3 tests shown together, before any example (FRAMEWORK)
B04_ScoreOnlyGateMisses         -- a numeric-only gate silently misses 6 edge cases (WORKED-EXAMPLE)
B05_GateOnBothHolds             -- the same toy set, gate checks both, nothing missed (FALSIFIABILITY)
B06_RegIntelRealWorldNote       -- H1's real, already-fixed gate, verbatim-quoted (REAL-WORLD-NOTE)
B07_AuditChecklist              -- the 3 tests as a concrete task to try today (SCAFFOLDED-TASK)
B08_Statement                   -- takeaway statement card (TAKEAWAY)
B09_BrandOutro                  -- @HumanitariansAI sign-off (SIGN-OFF)

All 10 beats are self-contained Manim scenes, no pantry stills, no
Remotion. Palette + house idioms (fit(), T(), panel(), box_around(),
stat_row(), metric_panel()) copied from this fellow's sibling reels
(2026-11-24-shared-state-in-singletons, 2026-11-19-embedding-model-staleness)
for visual consistency across the series. Plain Text (Pango) throughout,
never Integer/DecimalNumber/MathTex -- no LaTeX installed; every string
shown is a plain Text string.

CRITICAL HOUSE-STYLE RULE: Manim's Text() has a real empirically-confirmed
Pango/Cairo rendering bug where creating Text() directly at font_size <= ~24
inserts phantom gaps inside words (e.g. "video" -> "v ideo"). Every piece of
on-screen text in this file goes through T() below, never Text() directly.

TIMING NOTE: self.wait()/run_time values are tuned to each beat's *measured*
Kokoro audio duration (beat_sheet.json -> actual_duration_s), not a
pre-audio estimate, per the toolkit's audio-first rule. See the per-class
comment above each scene's final self.wait() for the exact arithmetic.

CANVAS-FILL NOTE: every beat below wraps its real content in a generously
sized, visibly bordered frame/panel sized from the content's OWN measured
bounds (never an oversized invisible rectangle used only to pass a metric),
per this project's canvas-fill requirement (55-80% of the safe area).

B06 ON-SCREEN QUOTE NOTE: every quoted JSON fragment is copied verbatim --
one real, standalone line at a time, never a fabricated compound/elided line
-- from the real diff shown in H1-VERIFICATION.md
(/Users/pranavijs/mycroft/scripts/regulatory-intel/H1-VERIFICATION.md),
confirmed by direct read immediately before writing this scene -- see
FACTCHECK.md's verbatim accuracy check. mycroft is read-only reference;
nothing inside it was modified.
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
                          # on ink (0.28 luminance sep as text, under the 0.3
                          # floor); use "gold" for bad/alert TEXT on ink.
    "slate":  "#29335C",  # structure -- 0.04 luminance sep on ink (broken);
                          # use "sage" for any note/tag text on ink.
    "gold":   "#F3A712",  # fill/stroke/accent; also safe as alert TEXT on ink.
                          # NEVER used for text/readable content on "bg" per
                          # house palette rule -- only as fill/stroke/accent.
    "sage":   "#A8C686",  # human / growth / confirmed; safe secondary text on ink.
}

MONO = "Courier New"


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


SAFE_TEXT_BASE = 48  # empirically confirmed clean; Pango/Cairo hinting artifact appears at font_size <= ~24

def T(text, font_size=48, **kwargs):
    """Always renders Text at a large, hinting-safe font_size, then scales geometrically
    to the visually-intended size -- avoids a real Pango/Cairo small-font-size artifact
    that inserts visual gaps inside words (e.g. "video" -> "v ideo") when Text() is
    created directly at a small font_size. See the sibling reels' BUILD-LOG.md for the
    empirical proof."""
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
    """One 'LABEL : VALUE' row -- the core recurring visual idiom for this
    reel (a signal/gate/count fact shown as a label + its current value),
    reused across B02/B04/B05/B06."""
    value_font_size = value_font_size or font_size
    label_t = T(label, color=label_color, font_size=font_size - 4, font=MONO, weight="BOLD")
    value_t = T(value, color=value_color, font_size=value_font_size, font=MONO, weight="BOLD")
    return VGroup(label_t, value_t).arrange(RIGHT, buff=0.35)


def metric_panel(label_text, label_color, row_group, fill, stroke, buff=0.3):
    """A bordered panel holding a label over a stack of stat_row()s -- used
    by B02/B04/B05. Returns (full_group, box, content) so callers can
    animate label/rows/box separately. content[1] is the row_group itself
    (NOT double-indexed)."""
    label = T(label_text, color=label_color, font_size=18, font=MONO, weight="BOLD")
    content = VGroup(label, row_group).arrange(DOWN, buff=0.32)
    box = panel(width=content.width + 0.9, height=content.height + 0.55,
                fill=fill, stroke=stroke, corner_radius=0.15, opacity=1.0)
    box.move_to(content.get_center())
    return VGroup(box, content), box, content


def code_block(file_label, code_lines, code_color):
    """A file label over a stack of real, non-empty, verbatim code/JSON
    lines -- never an empty-string Text() continuation label (a real bug
    the sibling reels' BUILD-LOGs document: Text("")'s origin-anchored empty
    bounding box silently inflates a later box_around()'s computed height)."""
    lbl = T(file_label, color=PALETTE["sage"], font_size=16, font=MONO)
    lines = VGroup(*[
        fit(T(l, color=code_color, font_size=20, font=MONO, weight="BOLD"), 10.8) for l in code_lines
    ]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    return VGroup(lbl, lines).arrange(DOWN, buff=0.1, aligned_edge=LEFT)


# --------------------------------------------------------------------------- #
# B00 -- TITLE: silent opening card, video title + @HumanitariansAI, no VO.
# measured (silent) duration: 4.152s -- fixed target, not measured narration.
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_line1 = fit(T("Multi-Head Models:", color=PALETTE["ink"], font_size=38, weight="BOLD"), 12.2)
        title_line2 = fit(T("When the Score and the Label Disagree", color=PALETTE["ink"], font_size=32, weight="BOLD"), 12.2)
        title = VGroup(title_line1, title_line2).arrange(DOWN, buff=0.32)

        top_rule = Line(LEFT * 2.6, RIGHT * 2.6, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 2.6, RIGHT * 2.6, color=PALETTE["gold"], stroke_width=3)
        handle = T("@HumanitariansAI", color=PALETTE["slate"], font_size=36)

        VGroup(top_rule, title, bottom_rule, handle).arrange(DOWN, buff=0.85).move_to(ORIGIN)

        frame = panel(width=11.8, height=6.8, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.6)
        self.play(Create(bottom_rule), FadeIn(handle, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 1.6s; remainder tuned to the measured 4.152s silent track
        self.wait(2.552)


# --------------------------------------------------------------------------- #
# B01 -- EXEC-SUMMARY: spoken personal-intro card (name + one-line thesis).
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
            "This video: multi-head models — two",
            "outputs over the same input, usually",
            "correlated but never mathematically",
            "forced to agree, and 3 checks for it.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=26), 11.6) for l in summary_lines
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
        # sum of plays = 2.1s; remainder set by 25.8
        self.wait(23.7)


# --------------------------------------------------------------------------- #
# B02 -- HOOK: a generic "one input, two heads" panel, then an overlay posing
# the real question: correlated, or actually constrained? Includes a small
# disambiguation tag against the two adjacent topics (calibration, Goodhart's
# Law) per FACTCHECK.md #5.
# [Source: FACTCHECK.md #1 -- generic/hypothetical, no real vendor named]
# --------------------------------------------------------------------------- #
class B02_TwoHeadsHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("One input. Two heads.", color=PALETTE["bg"], font_size=32), 11.8)
        title.to_edge(UP, buff=0.65)
        self.play(Write(title), run_time=0.5)
        self.wait(0.5)

        rows = VGroup(
            stat_row("SCORE HEAD:", "REGRESSION, 0-10", PALETTE["bg"], PALETTE["teal_on_ink"]),
            stat_row("LABEL HEAD:", "4-CLASS CATEGORY", PALETTE["bg"], PALETTE["sage"]),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "TWO INDEPENDENT SIGNALS, ONE INPUT", PALETTE["gold"], rows,
            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title, DOWN, buff=0.6)

        self.play(Create(panel_box), run_time=0.4)
        self.wait(0.2)
        self.play(FadeIn(panel_content, lag_ratio=0.12), run_time=0.8)
        self.wait(0.8)

        trend_label = T("USUALLY:", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        trend_row = T("SAME DIRECTION", color=PALETTE["gold"], font_size=22, font=MONO, weight="BOLD")
        trend_block = VGroup(trend_label, trend_row).arrange(RIGHT, buff=0.35)
        trend_block.next_to(panel_group, DOWN, buff=0.55)
        self.play(FadeIn(trend_block), run_time=0.4)
        self.wait(0.5)

        looks_good = T("'CORRELATED' AND 'CONSTRAINED'", color=PALETTE["sage"], font_size=22, font=MONO, weight="BOLD")
        looks_good.next_to(trend_block, DOWN, buff=0.3)
        self.play(FadeIn(looks_good), run_time=0.4)
        correct_tag = T("ARE NOT THE SAME THING", color=PALETTE["sage"], font_size=18, font=MONO, weight="BOLD")
        correct_tag.next_to(looks_good, DOWN, buff=0.22)
        self.play(FadeIn(correct_tag), run_time=0.3)
        self.wait(0.5)

        bottom_rule = Line(LEFT * 5.5, RIGHT * 5.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule.next_to(correct_tag, DOWN, buff=0.4)
        same_tag = fit(T("BUT NOTHING FORCES THEM TO AGREE.", color=PALETTE["sage"], font_size=20, font=MONO), 11.0)
        same_tag.next_to(bottom_rule, DOWN, buff=0.35)
        self.play(Create(bottom_rule), FadeIn(same_tag), run_time=0.4)
        self.wait(0.3)

        # fluent + plausible, but the hook's whole point: fade content OUT fully
        # before fading the overlay IN (never a dim-behind-overlay trick that
        # leaves underlying Text mobjects at fill_opacity=1).
        qmark = T("?", color=PALETTE["gold"], font_size=150, weight="BOLD")
        overlay_line1 = fit(T("Correlated.", color=PALETTE["bg"], font_size=44, weight="BOLD"), 10.5)
        overlay_line2 = fit(T("Was it actually constrained?", color=PALETTE["bg"], font_size=44, weight="BOLD"), 10.5)
        overlay_text = VGroup(overlay_line1, overlay_line2).arrange(DOWN, buff=0.2)
        disambig = fit(T("(Not confidence-vs-accuracy. Not a metric gamed under pressure.)",
                          color=PALETTE["sage"], font_size=18), 10.8)
        top_rule2 = Line(LEFT * 5.5, RIGHT * 5.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule2 = Line(LEFT * 5.5, RIGHT * 5.5, color=PALETTE["gold"], stroke_width=3)
        overlay = VGroup(top_rule2, qmark, overlay_text, disambig, bottom_rule2).arrange(DOWN, buff=0.7).move_to(ORIGIN)

        content_group = VGroup(title, panel_group, trend_block, looks_good, correct_tag, bottom_rule, same_tag)
        self.play(FadeOut(content_group), run_time=0.5)
        self.play(FadeIn(overlay, scale=1.1), run_time=0.6)
        self.wait(0.3)
        self.play(FadeIn(disambig), run_time=0.3)
        # sum of plays = 0.5+0.4+0.8+0.4+0.4+0.3+0.4+0.5+0.6+0.3 = 4.6s
        # waits above = 0.5+0.2+0.8+0.5+0.5+0.3+0.3 = 3.1s
        # remainder set by 30.19
        self.wait(22.49)


# --------------------------------------------------------------------------- #
# B03 -- FRAMEWORK: all 3 tests shown together, before any example.
# --------------------------------------------------------------------------- #
class B03_ThreeQuestionsFramework(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Three questions, before any example:", color=PALETTE["ink"], font_size=30, weight="BOLD"), 11.8)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(0.7)

        def test_card(num, head, body_text):
            badge = Square(side_length=0.5, color=PALETTE["teal"], stroke_width=3,
                            fill_color=PALETTE["teal"], fill_opacity=0.12)
            badge_num = T(str(num), color=PALETTE["teal"], font_size=22, font=MONO, weight="BOLD")
            badge_num.move_to(badge.get_center())
            badge_group = VGroup(badge, badge_num)
            head_t = T(head, color=PALETTE["teal"], font_size=26, weight="BOLD")
            head_row = VGroup(badge_group, head_t).arrange(RIGHT, buff=0.25)
            body_t = fit(T(body_text, color=PALETTE["ink"], font_size=20), 9.9)
            row = VGroup(head_row, body_t).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            body_t.align_to(head_t, LEFT)
            return row

        card1 = test_card(1, "Name the Constraint",
                           "Is there a loss term, a joint calibration, a rule forcing agreement?")
        card2 = test_card(2, "Trace the Logic",
                           "Different keyword lists, features, objectives? Then it's a when, not a maybe.")
        card3 = test_card(3, "Gate on Both",
                           "Does the decision check one signal, or both, reconciled explicitly?")

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        list_panel = panel(width=cards.width + 1.6, height=cards.height + 1.1,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(DOWN * 0.15)
        cards.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.wait(0.25)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(11.0)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(11.0)
        self.play(FadeIn(card3, shift=UP * 0.1), run_time=0.5)
        self.wait(11.0)

        closing = fit(T("A correlation you didn't constrain is a correlation you didn't enforce.",
                        color=PALETTE["gold"], font_size=22, weight="BOLD"), 11.6)
        closing.to_edge(DOWN, buff=0.68)
        self.play(Write(closing), run_time=0.5)
        # sum of plays = 0.5+0.4+0.5+0.5+0.5+0.5 = 2.9s
        # waits above = 0.7+0.25+3*11.0 = 33.95
        # remainder set by 40.01
        self.wait(3.16)


# --------------------------------------------------------------------------- #
# B04 -- WORKED-EXAMPLE: 20 toy items, one gate (score > 6). Ordinary items
# agree, but 6 constructed edge-case items trip the broader category keyword
# list without tripping the narrower numeric one -- the gate silently misses
# all 6. Tagged LOOKS CORRELATED -- ISN'T CONSTRAINED. Real numbers from
# verification/demo_output.txt.
# [Source: FACTCHECK.md #4 -- real, reproducible local demo]
# --------------------------------------------------------------------------- #
class B04_ScoreOnlyGateMisses(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("A numeric-only gate: score > 6.", color=PALETTE["bg"], font_size=30, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.68)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.8)

        panel_label = T("20 TOY ITEMS -- REAL RUN", color=PALETTE["gold"], font_size=18, font=MONO, weight="BOLD")
        panel_label.move_to([0, 2.3, 0])
        self.play(FadeIn(panel_label), run_time=0.3)

        req1_row = stat_row("ORDINARY ITEMS (14):", "AGREE 14/14", PALETTE["bg"], PALETTE["teal_on_ink"], font_size=22)
        req2_row = stat_row("EDGE-CASE ITEMS (6):", "SCORE STUCK AT 5", PALETTE["bg"], PALETTE["gold"], font_size=22)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        box = panel(width=rows.width + 0.9, height=rows.height + 0.55,
                    fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"], corner_radius=0.15, opacity=1.0)
        box.next_to(panel_label, DOWN, buff=0.3)
        rows.move_to(box.get_center())

        self.play(Create(box), FadeIn(rows, lag_ratio=0.1), run_time=0.8)
        self.wait(1.3)

        pressure_label = T("EDGE-CASE CATEGORY:", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        pressure_val = T("CRITICAL / HIGH", color=PALETTE["gold"], font_size=20, font=MONO, weight="BOLD")
        pressure_block = VGroup(pressure_label, pressure_val).arrange(RIGHT, buff=0.35)
        pressure_block.next_to(box, DOWN, buff=0.5)
        self.play(FadeIn(pressure_block), run_time=0.4)
        self.wait(1.0)

        rank_label = T("GATE (SCORE>6) ALERTS:", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        rank_val_before = T("[EXPECTED: 6/6]", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        rank_row = VGroup(rank_label, rank_val_before).arrange(RIGHT, buff=0.35)
        rank_row.next_to(pressure_block, DOWN, buff=0.55)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(1.0)

        rank_val_after = T("[ACTUAL: 0/6]", color=PALETTE["crimson"], font_size=20, font=MONO, weight="BOLD")
        rank_val_after.move_to(rank_val_before.get_center())
        self.play(FadeOut(rank_val_before), FadeIn(rank_val_after), run_time=0.4)
        self.wait(1.0)

        gap_tag = T("LOOKS CORRELATED — ISN'T CONSTRAINED", color=PALETTE["crimson"], font_size=18, font=MONO, weight="BOLD")
        gap_tag.next_to(rank_row, DOWN, buff=0.45)
        gap_box = box_around(gap_tag, buff=0.14, color=PALETTE["crimson"])
        self.play(FadeIn(gap_tag), run_time=0.3)
        self.play(Create(gap_box), run_time=0.3)
        self.wait(1.2)

        closing = fit(T("Six real severe items, silently never alerted.",
                        color=PALETTE["gold"], font_size=20), 11.6)
        closing.to_edge(DOWN, buff=0.68)
        bottom_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        # sum of plays = 0.5+0.3+0.8+0.4+0.4+0.4+0.3+0.3+0.5 = 3.7s
        # waits above = 0.8+1.3+1.0+1.0+1.0+1.2 = 6.3s
        # remainder set by 27.53
        self.wait(17.33)


# --------------------------------------------------------------------------- #
# B05 -- FALSIFIABILITY: the identical 20-item toy set as B04, the identical
# two signals -- the ONLY change is the gate now checks both. Nothing is
# missed. Tagged GATED ON BOTH -- NOTHING MISSED. Real numbers from the SAME
# real demo's second analysis pass (verification/demo_output.txt).
# --------------------------------------------------------------------------- #
class B05_GateOnBothHolds(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Same signals — gate now checks both.", color=PALETTE["ink"], font_size=27, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.65)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.8)

        panel_label = T("20 TOY ITEMS -- REAL RUN (SCORE>6 OR LABEL IN {CRITICAL,HIGH})",
                         color=PALETTE["slate"], font_size=16, font=MONO, weight="BOLD")
        panel_label = fit(panel_label, 10.6)
        panel_label.move_to([0, 2.2, 0])
        self.play(FadeIn(panel_label), run_time=0.3)

        req1_row = stat_row("ORDINARY ITEMS (14):", "AGREE 14/14", PALETTE["ink"], PALETTE["teal"], font_size=22)
        req2_row = stat_row("EDGE-CASE ITEMS (6):", "NOW ALERT 6/6", PALETTE["ink"], PALETTE["teal"], font_size=22)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        box = panel(width=rows.width + 0.9, height=rows.height + 0.55,
                    fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        box.next_to(panel_label, DOWN, buff=0.3)
        rows.move_to(box.get_center())

        self.play(Create(box), FadeIn(rows, lag_ratio=0.1), run_time=0.8)
        self.wait(1.3)

        pressure_label = T("NEWLY INCLUDED:", color=PALETTE["teal"], font_size=20, font=MONO, weight="BOLD")
        pressure_val = T("6", color=PALETTE["slate"], font_size=22, font=MONO, weight="BOLD")
        pressure_block = VGroup(pressure_label, pressure_val).arrange(RIGHT, buff=0.35)
        pressure_block.next_to(box, DOWN, buff=0.5)
        self.play(FadeIn(pressure_block), run_time=0.4)
        self.wait(1.0)

        rank_label = T("NEWLY EXCLUDED:", color=PALETTE["teal"], font_size=20, font=MONO, weight="BOLD")
        rank_val = T("0", color=PALETTE["slate"], font_size=22, font=MONO, weight="BOLD")
        rank_row = VGroup(rank_label, rank_val).arrange(RIGHT, buff=0.35)
        rank_row.next_to(pressure_block, DOWN, buff=0.55)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(1.0)

        strict_tag = T("A STRICT WIDENING, NOT A TRADEOFF", color=PALETTE["slate"], font_size=16, font=MONO, weight="BOLD")
        strict_tag.next_to(rank_row, DOWN, buff=0.4)
        self.play(FadeIn(strict_tag), run_time=0.4)
        self.wait(1.0)

        caught_tag = T("GATED ON BOTH — NOTHING MISSED", color=PALETTE["teal"], font_size=18, font=MONO, weight="BOLD")
        caught_tag.next_to(strict_tag, DOWN, buff=0.45)
        caught_box = box_around(caught_tag, buff=0.14, color=PALETTE["teal"])
        self.play(FadeIn(caught_tag), run_time=0.3)
        self.play(Create(caught_box), run_time=0.3)
        self.wait(1.2)

        closing = fit(T("Same signals — the gate reconciled them, instead of picking one.",
                        color=PALETTE["ink"], font_size=20), 11.6)
        closing.to_edge(DOWN, buff=0.65)
        bottom_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        # sum of plays = 0.5+0.3+0.8+0.4+0.4+0.4+0.3+0.3+0.5 = 3.9s
        # waits above = 0.8+1.3+1.0+1.0+1.0+1.2 = 6.3s
        # remainder set by 27.38
        self.wait(17.18)


# --------------------------------------------------------------------------- #
# B06 -- REAL-WORLD-NOTE: a real, ALREADY-FIXED bug from this week (H1) --
# mycroft's regulatory-intel alert pipeline had exactly this shape (a numeric
# gate, a separately-computed categorical signal it never checked) --
# confirmed fixed in the live source (H1-VERIFICATION.md). Every quoted line
# is a genuine, verbatim, standalone line from that file's own diff (see
# FACTCHECK.md's verbatim accuracy check) -- never a fabricated compound
# line.
# --------------------------------------------------------------------------- #
class B06_RegIntelRealWorldNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("A real gate — found and fixed this week.", color=PALETTE["ink"], font_size=28, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.6)
        top_rule = Line(LEFT * 5.6, RIGHT * 5.6, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.6)

        file_tag = T("workflow.dev.json — mycroft / regulatory-intel (H1)", color=PALETTE["slate"], font_size=18, font=MONO, weight="BOLD")
        file_tag = fit(file_tag, 11.2)
        file_tag.next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(file_tag), run_time=0.4)
        self.wait(0.6)

        # Every quoted fragment below is one genuine, standalone, verbatim
        # line copied directly from the real diff shown in
        # H1-VERIFICATION.md's "The fix" section -- confirmed by direct read
        # immediately before writing this scene; see FACTCHECK.md's verbatim
        # accuracy check. No elided/compressed/paraphrased lines.
        block1 = code_block("High Priority Filter — BEFORE (gate only checked this)", [
            '"number": [',
            '"value1": "={{$json.urgency_score}}",',
        ], PALETTE["crimson"])
        block2 = code_block("High Priority Filter — AFTER (H1's fix)", [
            '"string": [',
            '"value1": "={{$json.impact_level}}",',
        ], PALETTE["teal"])
        code_rows = VGroup(block1, block2).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        code_panel = panel(width=code_rows.width + 1.0, height=code_rows.height + 0.7,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.15, opacity=1.0)
        code_panel.next_to(file_tag, DOWN, buff=0.4)
        code_rows.move_to(code_panel.get_center())

        self.play(Create(code_panel), run_time=0.4)
        self.play(FadeIn(block1, shift=UP * 0.08), run_time=0.5)
        box12 = box_around(block1, buff=0.1, color=PALETTE["crimson"])
        self.play(Create(box12), run_time=0.3)
        self.wait(1.7)
        self.play(FadeIn(block2, shift=UP * 0.08), run_time=0.5)
        box34 = box_around(block2, buff=0.1, color=PALETTE["teal_on_ink"])
        self.play(Create(box34), run_time=0.3)
        self.wait(1.9)

        tag1 = fit(T("411 REAL ROWS: OLD GATE 119 -> NEW GATE 131", color=PALETTE["gold"], font_size=16, font=MONO, weight="BOLD"), 11.4)
        tag1.next_to(code_panel, DOWN, buff=0.4)
        self.play(FadeIn(tag1), run_time=0.4)
        self.wait(1.8)

        tag2 = fit(T("+12 NEWLY INCLUDED · 0 NEWLY EXCLUDED", color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD"), 11.4)
        tag2.next_to(tag1, DOWN, buff=0.28)
        self.play(FadeIn(tag2), run_time=0.4)
        self.wait(1.6)

        closing = fit(T("Already fixed — the gate now checks the field the keyword list actually set.",
                        color=PALETTE["ink"], font_size=19), 11.6)
        closing.to_edge(DOWN, buff=0.68)
        bottom_rule = Line(LEFT * 5.6, RIGHT * 5.6, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(closing, shift=UP * 0.1), Create(bottom_rule), run_time=0.4)
        # sum of plays = 0.5+0.4+0.4+0.5+0.3+0.5+0.3+0.4+0.4+0.4 = 4.1s
        # waits above = 0.6+0.6+1.7+1.9+1.8+1.6 = 8.2s
        # remainder set by 33.48
        self.wait(21.18)


# --------------------------------------------------------------------------- #
# B07 -- SCAFFOLDED-TASK: the 3 tests restated as a concrete, actionable
# checklist (not a second copy of B03's framework card) to try today.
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
            check = fit(T(text, color=PALETTE["ink"], font_size=24), 9.8)
            row = VGroup(box, check).arrange(RIGHT, buff=0.5)
            return row, box

        row1, box1 = checklist_item("Find every place two signals score the same input.")
        row2, box2 = checklist_item("Is anything forcing them to agree, or do you just assume it?")
        row3, box3 = checklist_item("Gate on both for a day — count what changes.")

        items = VGroup(row1, row2, row3).arrange(DOWN, aligned_edge=LEFT, buff=0.9)
        list_panel = panel(width=items.width + 1.8, height=items.height + 0.7,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(UP * 0.05)
        items.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.play(FadeIn(items), run_time=0.6)
        self.wait(0.7)

        def make_check(box):
            c1 = Line(box.get_corner(DL), box.get_center(), color=PALETTE["teal"], stroke_width=4)
            c2 = Line(box.get_center(), box.get_corner(UR), color=PALETTE["teal"], stroke_width=4)
            return VGroup(c1, c2)

        mark1, mark2, mark3 = make_check(box1), make_check(box2), make_check(box3)

        self.play(Create(mark1), run_time=0.3)
        self.wait(7.0)
        self.play(Create(mark2), run_time=0.3)
        self.wait(7.0)
        self.play(Create(mark3), run_time=0.3)
        self.wait(7.0)

        closing1 = fit(T("If gating on both changes nothing, you probably aren't looking",
                         color=PALETTE["ink"], font_size=20), 11.6)
        closing2 = fit(T("at the inputs where they'd disagree.",
                         color=PALETTE["ink"], font_size=20), 11.6)
        closing_block = VGroup(closing1, closing2).arrange(DOWN, buff=0.15)
        closing_block.to_edge(DOWN, buff=0.68)
        self.play(FadeIn(closing_block, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.4+0.6+0.3+0.3+0.3+0.4 = 2.8s
        # waits above = 0.6+0.7+3*7.0 = 22.3
        # remainder set by 27.0
        self.wait(1.9)


# --------------------------------------------------------------------------- #
# B08 -- TAKEAWAY: statement card.
# --------------------------------------------------------------------------- #
class B08_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        line1 = fit(T("Correlated is not constrained.", color=PALETTE["bg"], font_size=44, weight="BOLD"), 12.6)
        line1b = fit(T("Different logic will diverge.", color=PALETTE["bg"], font_size=38), 12.6)
        line2 = fit(T("It lands on the rare, severe case —", color=PALETTE["gold"], font_size=38), 12.6)
        line2b = fit(T("the one the second signal existed to catch.", color=PALETTE["gold"], font_size=38, weight="BOLD"), 12.6)

        block1 = VGroup(line1, line1b).arrange(DOWN, buff=0.45)
        block2 = VGroup(line2, line2b).arrange(DOWN, buff=0.35)
        content = VGroup(block1, block2).arrange(DOWN, buff=1.1).move_to(ORIGIN)

        frame = panel(width=content.width + 1.8, height=content.height + 1.2,
                       fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)
        frame.move_to(content.get_center())

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(block1, shift=UP * 0.1), run_time=0.6)
        self.wait(2.6)
        self.play(FadeIn(block2, shift=UP * 0.1), run_time=0.6)
        self.wait(2.0)

        question_box = box_around(block2, buff=0.16, color=PALETTE["gold"])
        self.play(Create(question_box), run_time=0.3)
        # sum of plays = 0.3+0.6+0.6+0.3 = 1.8s, waits above = 4.6s (2.6+2.0);
        # remainder set by 18.6
        self.wait(12.2)


# --------------------------------------------------------------------------- #
# B09 -- SIGN-OFF: @HumanitariansAI, explained with Claude Code, in for Sai
# Pranavi J. Narration ("Explained with Claude Code.") is short by
# design -- the approved beat sheet's exact text -- so this card is a brief,
# clean flash, not an extended hold.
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
        # sum of plays = 0.5s; remainder set by 1.51
        self.wait(1.01)
