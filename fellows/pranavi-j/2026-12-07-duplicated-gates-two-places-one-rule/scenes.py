"""
Manim scenes for 2026-12-07-duplicated-gates-two-places-one-rule
"Duplicated Gates: When the Same Rule Lives in Two Places"

General software-engineering/AI-pipeline topic explainer (not a report of a
live bug). Teaches a reusable 3-question test -- Name the Rule / Count the
Copies / Collapse to One Source -- for reasoning about any system where the
same business rule or invariant must be checked in more than one place: two
pipeline stages, two services, two functions. Encoding that single rule as
two separate, independently-maintained copies of the same condition creates
a SYNCHRONIZATION HAZARD -- nothing forces the two copies to stay equal, so
the first time either one changes without the other, they silently diverge.
This is the "shotgun surgery" / duplicated-logic code smell from software
engineering, applied to a data/ML pipeline context. The robust fix is not
"remember to update both" (that is the failure mode, not the fix) -- it is a
SINGLE source of truth: the rule defined once, both gates reading from it, so
a future change is structurally incapable of updating only one copy.

DISTINCT FROM LAST WEEK (2026-12-02-multi-head-models-score-vs-label): that
video is about TWO INDEPENDENTLY-COMPUTED signals over the same input that
were NEVER MEANT to be identical, only correlated (a numeric score and a
categorical label built from different logic for different purposes). THIS
video is about ONE conceptual rule/invariant that WAS meant to be identical
in both places -- both gates are supposed to mean exactly the same thing,
"is this alert-worthy?" -- and drifted apart because nothing enforced that
identity. See FACTCHECK.md #5 for the full disambiguation; B02's disambig tag
states it on screen.

The ONE quantified claim in this video (B04/B05's mechanism) is backed by a
real, reproducible local demo in verification/ over a from-scratch toy
dataset -- reported as one real run, not a general benchmark. B06 names a
real, ALREADY-FIXED bug from today (I1, a reference project's
regulatory-intelligence alert pipeline) as an honest real-world illustration,
confirmed by direct source read -- NOT a live bug report; the fix is already
landed in the reference source (see FACTCHECK.md #3). The underlying bug is
also the subject of a SEPARATE sibling "work" video this week
(../2026-12-07-the-review-that-never-got-the-memo/, not touched by this
build) -- this video only uses it as one named, generic, already-fixed
illustration of the general lesson.

B00_TitleCard                   -- silent title card (TITLE)
B01_ExecSummary                 -- spoken personal-intro card (EXEC-SUMMARY)
B02_TwoCopiesHook                -- one rule, two copies -- same rule or just matching today? (HOOK)
B03_ThreeQuestionsFramework     -- all 3 tests shown together, before any example (FRAMEWORK)
B04_DuplicatedGatesDrift         -- two unsynchronized gates silently drift on 6 edge cases (WORKED-EXAMPLE)
B05_SingleSourceHolds             -- the same toy set, one shared predicate, nothing drifts (FALSIFIABILITY)
B06_RegIntelRealWorldNote       -- I1's real, already-fixed gate gap, verbatim-quoted (REAL-WORLD-NOTE)
B07_AuditChecklist              -- the 3 tests as a concrete task to try today (SCAFFOLDED-TASK)
B08_Statement                   -- takeaway statement card (TAKEAWAY)
B09_BrandOutro                  -- @HumanitariansAI sign-off (SIGN-OFF)

All 10 beats are self-contained Manim scenes, no pantry stills, no
Remotion (confirmed no library fit via `./art scenes` before authoring --
GATE L). Palette + house idioms (fit(), T(), panel(), box_around(),
stat_row(), metric_panel(), code_block()) copied from this fellow's sibling
reel (2026-12-02-multi-head-models-score-vs-label) for visual consistency
across the series. Plain Text (Pango) throughout, never Integer/
DecimalNumber/MathTex -- no LaTeX installed; every string shown is a plain
Text string.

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

B06 ON-SCREEN QUOTE NOTE: every quoted JS condition fragment is copied
verbatim -- one real, standalone line at a time, never a fabricated
compound/elided line -- from the real diff shown in I1-VERIFICATION.md
(/Users/pranavijs/mycroft/scripts/regulatory-intel/I1-VERIFICATION.md),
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
    created directly at a small font_size. See the sibling reel's BUILD-LOG.md for the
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
    reel (a gate/condition/count fact shown as a label + its current value),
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
    """A file label over a stack of real, non-empty, verbatim code/JS
    lines -- never an empty-string Text() continuation label (a real bug
    the sibling reel's BUILD-LOG documents: Text("")'s origin-anchored empty
    bounding box silently inflates a later box_around()'s computed height)."""
    lbl = T(file_label, color=PALETTE["sage"], font_size=16, font=MONO)
    lines = VGroup(*[
        fit(T(l, color=code_color, font_size=20, font=MONO, weight="BOLD"), 10.8) for l in code_lines
    ]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    return VGroup(lbl, lines).arrange(DOWN, buff=0.1, aligned_edge=LEFT)


# --------------------------------------------------------------------------- #
# B00 -- TITLE: silent opening card, video title + @HumanitariansAI, no VO.
# measured (silent) duration: fixed target, not measured narration.
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_line1 = fit(T("Duplicated Gates:", color=PALETTE["ink"], font_size=38, weight="BOLD"), 12.2)
        title_line2 = fit(T("When the Same Rule Lives in Two Places", color=PALETTE["ink"], font_size=30, weight="BOLD"), 12.2)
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
        # sum of plays = 1.6s; remainder tuned to the measured silent track duration
        self.wait(2.4)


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
            "This video: duplicated gates — one rule",
            "checked in two places, copied instead of",
            "shared, and 3 checks for catching the",
            "moment nothing keeps the copies in sync.",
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
        # sum of plays = 2.1s; remainder set by measured B01 duration
        self.wait(20.39)


# --------------------------------------------------------------------------- #
# B02 -- HOOK: a generic "one rule, two copies" panel, then an overlay posing
# the real question: the same rule, or just two copies that match today?
# Includes a small disambiguation tag against last week's multi-head-models
# topic per FACTCHECK.md #5.
# [Source: FACTCHECK.md #1 -- generic/hypothetical, no real vendor named]
# --------------------------------------------------------------------------- #
class B02_TwoCopiesHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("One rule. Two copies.", color=PALETTE["bg"], font_size=32), 11.8)
        title.to_edge(UP, buff=0.65)
        self.play(Write(title), run_time=0.5)
        self.wait(0.433)

        rows = VGroup(
            stat_row("ALERT GATE:", "impact_level IN {CRIT,HIGH}", PALETTE["bg"], PALETTE["teal_on_ink"], font_size=18),
            stat_row("REVIEW GATE:", "urgency_score > 6", PALETTE["bg"], PALETTE["sage"], font_size=18),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "TWO COPIES, ONE INTENDED RULE", PALETTE["gold"], rows,
            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title, DOWN, buff=0.6)

        self.play(Create(panel_box), run_time=0.4)
        self.wait(0.173)
        self.play(FadeIn(panel_content, lag_ratio=0.12), run_time=0.8)
        self.wait(0.692)

        trend_label = T("TODAY:", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        trend_row = T("BOTH COPIES AGREE", color=PALETTE["gold"], font_size=22, font=MONO, weight="BOLD")
        trend_block = VGroup(trend_label, trend_row).arrange(RIGHT, buff=0.35)
        trend_block.next_to(panel_group, DOWN, buff=0.55)
        self.play(FadeIn(trend_block), run_time=0.4)
        self.wait(0.433)

        looks_good = T("'THE SAME RULE' AND 'TWO COPIES", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        looks_good.next_to(trend_block, DOWN, buff=0.3)
        self.play(FadeIn(looks_good), run_time=0.4)
        correct_tag = T("THAT CURRENTLY MATCH' ARE NOT THE SAME", color=PALETTE["sage"], font_size=18, font=MONO, weight="BOLD")
        correct_tag.next_to(looks_good, DOWN, buff=0.22)
        self.play(FadeIn(correct_tag), run_time=0.3)
        self.wait(0.433)

        bottom_rule = Line(LEFT * 5.5, RIGHT * 5.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule.next_to(correct_tag, DOWN, buff=0.4)
        same_tag = fit(T("NOTHING CONNECTS THEM. NO SHARED CALL.", color=PALETTE["sage"], font_size=20, font=MONO), 11.0)
        same_tag.next_to(bottom_rule, DOWN, buff=0.35)
        self.play(Create(bottom_rule), FadeIn(same_tag), run_time=0.4)
        self.wait(0.26)

        # fluent + plausible, but the hook's whole point: fade content OUT fully
        # before fading the overlay IN (never a dim-behind-overlay trick that
        # leaves underlying Text mobjects at fill_opacity=1).
        qmark = T("?", color=PALETTE["gold"], font_size=150, weight="BOLD")
        overlay_line1 = fit(T("Same rule.", color=PALETTE["bg"], font_size=44, weight="BOLD"), 10.5)
        overlay_line2 = fit(T("Or just two copies that match today?", color=PALETTE["bg"], font_size=38, weight="BOLD"), 10.5)
        overlay_text = VGroup(overlay_line1, overlay_line2).arrange(DOWN, buff=0.2)
        disambig = fit(T("(Not two signals that only correlate — see last week. These two were meant to be identical.)",
                          color=PALETTE["sage"], font_size=16), 11.0)
        top_rule2 = Line(LEFT * 5.5, RIGHT * 5.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule2 = Line(LEFT * 5.5, RIGHT * 5.5, color=PALETTE["gold"], stroke_width=3)
        overlay = VGroup(top_rule2, qmark, overlay_text, disambig, bottom_rule2).arrange(DOWN, buff=0.7).move_to(ORIGIN)

        content_group = VGroup(title, panel_group, trend_block, looks_good, correct_tag, bottom_rule, same_tag)
        self.play(FadeOut(content_group), run_time=0.5)
        self.play(FadeIn(overlay, scale=1.1), run_time=0.6)
        self.wait(0.26)
        self.play(FadeIn(disambig), run_time=0.3)
        # sum of plays = 0.5+0.4+0.8+0.4+0.4+0.3+0.4+0.5+0.6+0.3 = 4.6s
        # waits above = 0.5+0.2+0.8+0.5+0.5+0.3+0.3 = 3.1s
        # remainder set by measured B02 duration
        self.wait(19.216)


# --------------------------------------------------------------------------- #
# B03 -- FRAMEWORK: all 3 tests shown together, before any example.
# --------------------------------------------------------------------------- #
class B03_ThreeQuestionsFramework(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Three questions, before any example:", color=PALETTE["ink"], font_size=30, weight="BOLD"), 11.8)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(0.546)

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

        card1 = test_card(1, "Name the Rule",
                           "What's the actual invariant being checked, in plain language?")
        card2 = test_card(2, "Count the Copies",
                           "How many places encode this exact rule independently? >1 is a hazard.")
        card3 = test_card(3, "Collapse to One Source",
                           "One shared constant/predicate both read — or two literals that match today?")

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        list_panel = panel(width=cards.width + 1.6, height=cards.height + 1.1,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(DOWN * 0.15)
        cards.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.wait(0.195)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(8.971)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(8.971)
        self.play(FadeIn(card3, shift=UP * 0.1), run_time=0.5)
        self.wait(8.971)

        closing = fit(T("A rule copied instead of shared is a rule you haven't enforced.",
                        color=PALETTE["gold"], font_size=22, weight="BOLD"), 11.6)
        closing.to_edge(DOWN, buff=0.68)
        self.play(Write(closing), run_time=0.5)
        # sum of plays = 0.5+0.4+0.5+0.5+0.5+0.5 = 2.9s
        # waits above = 0.7+0.25+3*11.5 = 35.45
        # remainder set by measured B03 duration, plus a +0.15s safety margin
        # (compile.py's ffmpeg retime path cannot reliably UPSAMPLE a clip by
        # less than one full frame -- confirmed empirically: B03's raw manim
        # render landed 2 frames under its ceil-rounded render_duration_s
        # target, and the sub-frame "setpts stretch" retime branch silently
        # failed to add the missing frame(s), producing a clip 0.083s short
        # and failing compile.py's verify_output duration check. Overshooting
        # here is always safe -- the DOWNSAMPLE/trim path is confirmed
        # reliable (exercised successfully by B00/B01/B02/B04/B05/B08) and
        # compile.py trims the overshoot to the exact audio-driven target.
        self.wait(2.616)


# --------------------------------------------------------------------------- #
# B04 -- WORKED-EXAMPLE: 20 toy items, two gates meant to encode the same
# rule ("is this alert-worthy?"). alert_gate checks the NEW rule
# (impact_level in {Critical,High}); review_gate_stale is a SEPARATE copy
# that was never updated, still checking the OLD rule (urgency_score > 6).
# Ordinary items agree, but 6 constructed edge-case items trip the new rule
# without tripping the old one -- the gates silently diverge. Tagged AGREES
# TODAY -- NOT THE SAME COPY. Real numbers from verification/demo_output.txt.
# [Source: FACTCHECK.md #4 -- real, reproducible local demo]
# --------------------------------------------------------------------------- #
class B04_DuplicatedGatesDrift(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two gates, one intended rule.", color=PALETTE["bg"], font_size=30, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.68)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(1.069)

        panel_label = T("20 TOY ITEMS -- REAL RUN", color=PALETTE["gold"], font_size=18, font=MONO, weight="BOLD")
        panel_label.move_to([0, 2.3, 0])
        self.play(FadeIn(panel_label), run_time=0.3)

        req1_row = stat_row("ORDINARY ITEMS (14):", "AGREE 14/14", PALETTE["bg"], PALETTE["teal_on_ink"], font_size=22)
        req2_row = stat_row("EDGE-CASE ITEMS (6):", "REVIEW_GATE STILL OLD", PALETTE["bg"], PALETTE["gold"], font_size=18)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        box = panel(width=rows.width + 0.9, height=rows.height + 0.55,
                    fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"], corner_radius=0.15, opacity=1.0)
        box.next_to(panel_label, DOWN, buff=0.3)
        rows.move_to(box.get_center())

        self.play(Create(box), FadeIn(rows, lag_ratio=0.1), run_time=0.8)
        self.wait(1.737)

        pressure_label = T("EDGE-CASE ALERT_GATE:", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        pressure_val = T("YES (IMPACT=CRITICAL)", color=PALETTE["gold"], font_size=18, font=MONO, weight="BOLD")
        pressure_block = VGroup(pressure_label, pressure_val).arrange(RIGHT, buff=0.35)
        pressure_block.next_to(box, DOWN, buff=0.5)
        self.play(FadeIn(pressure_block), run_time=0.4)
        self.wait(1.336)

        rank_label = T("REVIEW_GATE_STALE SAYS:", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        rank_val_before = T("[EXPECTED: YES, 6/6]", color=PALETTE["sage"], font_size=18, font=MONO, weight="BOLD")
        rank_row = VGroup(rank_label, rank_val_before).arrange(RIGHT, buff=0.35)
        rank_row.next_to(pressure_block, DOWN, buff=0.55)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(1.336)

        rank_val_after = T("[ACTUAL: NO, 0/6]", color=PALETTE["crimson"], font_size=18, font=MONO, weight="BOLD")
        rank_val_after.move_to(rank_val_before.get_center())
        self.play(FadeOut(rank_val_before), FadeIn(rank_val_after), run_time=0.4)
        self.wait(1.336)

        gap_tag = T("AGREES TODAY — NOT THE SAME COPY", color=PALETTE["crimson"], font_size=18, font=MONO, weight="BOLD")
        gap_tag.next_to(rank_row, DOWN, buff=0.45)
        gap_box = box_around(gap_tag, buff=0.14, color=PALETTE["crimson"])
        self.play(FadeIn(gap_tag), run_time=0.3)
        self.play(Create(gap_box), run_time=0.3)
        self.wait(1.603)

        closing = fit(T("Six items alert with zero chance of ever reaching the safety check.",
                        color=PALETTE["gold"], font_size=19), 11.6)
        closing.to_edge(DOWN, buff=0.68)
        bottom_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        # sum of plays = 0.5+0.3+0.8+0.4+0.4+0.4+0.3+0.3+0.5 = 3.7s
        # waits above = 0.8+1.3+1.0+1.0+1.0+1.2 = 6.3s
        # remainder set by measured B04 duration
        self.wait(23.153)


# --------------------------------------------------------------------------- #
# B05 -- FALSIFIABILITY: the identical 20-item toy set as B04 -- the ONLY
# change is both gates now call a single shared predicate,
# is_alert_worthy(). Nothing is missed and nothing can drift. Tagged ONE
# SOURCE -- CANNOT DRIFT. Real numbers from the SAME real demo's second
# analysis pass (verification/demo_output.txt).
# --------------------------------------------------------------------------- #
class B05_SingleSourceHolds(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Same items — both gates share one function.", color=PALETTE["ink"], font_size=25, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.65)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.848)

        panel_label = T("20 TOY ITEMS -- REAL RUN (BOTH GATES CALL is_alert_worthy())",
                         color=PALETTE["slate"], font_size=14, font=MONO, weight="BOLD")
        panel_label = fit(panel_label, 10.6)
        panel_label.move_to([0, 2.2, 0])
        self.play(FadeIn(panel_label), run_time=0.3)

        req1_row = stat_row("ORDINARY ITEMS (14):", "AGREE 14/14", PALETTE["ink"], PALETTE["teal"], font_size=22)
        req2_row = stat_row("EDGE-CASE ITEMS (6):", "NOW AGREE 6/6", PALETTE["ink"], PALETTE["teal"], font_size=22)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        box = panel(width=rows.width + 0.9, height=rows.height + 0.55,
                    fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        box.next_to(panel_label, DOWN, buff=0.3)
        rows.move_to(box.get_center())

        self.play(Create(box), FadeIn(rows, lag_ratio=0.1), run_time=0.8)
        self.wait(1.378)

        pressure_label = T("ALERTS-BUT-NEVER-REVIEWED GAP:", color=PALETTE["teal"], font_size=18, font=MONO, weight="BOLD")
        pressure_val = T("0 / 20", color=PALETTE["slate"], font_size=22, font=MONO, weight="BOLD")
        pressure_block = VGroup(pressure_label, pressure_val).arrange(RIGHT, buff=0.35)
        pressure_block.next_to(box, DOWN, buff=0.5)
        self.play(FadeIn(pressure_block), run_time=0.4)
        self.wait(1.06)

        rank_label = T("WHY ZERO:", color=PALETTE["teal"], font_size=20, font=MONO, weight="BOLD")
        rank_val = fit(T("ONE FUNCTION — A GUARANTEE, NOT A RE-MATCH", color=PALETTE["slate"], font_size=16, font=MONO, weight="BOLD"), 7.6)
        rank_row = VGroup(rank_label, rank_val).arrange(RIGHT, buff=0.35)
        rank_row.next_to(pressure_block, DOWN, buff=0.55)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(2.126)

        caught_tag = T("ONE SOURCE — CANNOT DRIFT", color=PALETTE["teal"], font_size=18, font=MONO, weight="BOLD")
        caught_tag.next_to(rank_row, DOWN, buff=0.45)
        caught_box = box_around(caught_tag, buff=0.14, color=PALETTE["teal"])
        self.play(FadeIn(caught_tag), run_time=0.3)
        self.play(Create(caught_box), run_time=0.3)
        self.wait(1.272)

        closing = fit(T("The rule changes once, in one place — both gates change with it.",
                        color=PALETTE["ink"], font_size=20), 11.6)
        closing.to_edge(DOWN, buff=0.65)
        bottom_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        # sum of plays = 0.5+0.3+0.8+0.4+0.4+0.3+0.3+0.5 = 3.5s
        # waits above = 0.848+1.378+1.06+2.126+1.272 = 6.684s
        # remainder set by measured B05 duration (29.45s total)
        self.wait(19.266)


# --------------------------------------------------------------------------- #
# B06 -- REAL-WORLD-NOTE: a real, ALREADY-FIXED bug from today (I1) --
# mycroft's regulatory-intel alert pipeline had exactly this shape (one gate
# updated to a new business rule, a sibling gate's own separate copy of the
# same rule left stale) -- confirmed fixed in the live source
# (I1-VERIFICATION.md). Every quoted line is a genuine, verbatim, standalone
# line from that file's own diff (see FACTCHECK.md's verbatim accuracy
# check) -- never a fabricated compound line.
# --------------------------------------------------------------------------- #
class B06_RegIntelRealWorldNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("A real gap — found and fixed today.", color=PALETTE["ink"], font_size=28, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.6)
        top_rule = Line(LEFT * 5.6, RIGHT * 5.6, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.611)

        file_tag = T("workflow.dev.json — mycroft / regulatory-intel (I1)", color=PALETTE["slate"], font_size=18, font=MONO, weight="BOLD")
        file_tag = fit(file_tag, 11.2)
        file_tag.next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(file_tag), run_time=0.4)
        self.wait(0.611)

        # Every quoted fragment below is one genuine, standalone, verbatim
        # line copied directly from the real diff shown in
        # I1-VERIFICATION.md's "The fix" section -- confirmed by direct read
        # immediately before writing this scene; see FACTCHECK.md's verbatim
        # accuracy check. No elided/compressed/paraphrased lines. Both lines
        # are the SAME node's (Layer 2 - LLM Re-Score) own gate condition,
        # before and after I1's fix -- the sibling High Priority Filter node
        # (H1's own fix, last week) is described narratively, never quoted
        # as code here, since I1-VERIFICATION.md does not reproduce its JSON.
        block1 = code_block("Layer 2 - LLM Re-Score — BEFORE (I1's stale copy)", [
            "if (json.urgency_score > 6) {",
        ], PALETTE["crimson"])
        block2 = code_block("Layer 2 - LLM Re-Score — AFTER (I1's fix, today)", [
            "if (json.impact_level === 'Critical' ||",
            "    json.impact_level === 'High') {",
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
        self.wait(1.731)
        self.play(FadeIn(block2, shift=UP * 0.08), run_time=0.5)
        box34 = box_around(block2, buff=0.1, color=PALETTE["teal_on_ink"])
        self.play(Create(box34), run_time=0.3)
        self.wait(1.934)

        tag1 = fit(T("411 REAL ROWS: OLD GATE REVIEWS 119 · NEW RULE ALERTS 131", color=PALETTE["gold"], font_size=15, font=MONO, weight="BOLD"), 11.4)
        tag1.next_to(code_panel, DOWN, buff=0.4)
        self.play(FadeIn(tag1), run_time=0.4)
        self.wait(1.832)

        tag2 = fit(T("12-ROW GAP: ALERT, NEVER REVIEWED · 0 NEWLY EXCLUDED", color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD"), 11.4)
        tag2.next_to(tag1, DOWN, buff=0.28)
        self.play(FadeIn(tag2), run_time=0.4)
        self.wait(1.629)

        closing = fit(T("Already fixed — the review gate now reads the same rule the alert gate reads.",
                        color=PALETTE["ink"], font_size=18), 11.6)
        closing.to_edge(DOWN, buff=0.68)
        bottom_rule = Line(LEFT * 5.6, RIGHT * 5.6, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(closing, shift=UP * 0.1), Create(bottom_rule), run_time=0.4)
        # sum of plays = 0.5+0.4+0.4+0.5+0.3+0.5+0.3+0.4+0.4+0.4 = 4.1s
        # waits above = 0.6+0.6+1.7+1.9+1.8+1.6 = 8.2s
        # remainder set by measured B06 duration, plus a +0.15s safety margin
        # (see B03's comment: compile.py's retime path cannot reliably
        # upsample a sub-frame shortfall; raw manim output must meet or
        # exceed the ceil-rounded target so the confirmed-reliable
        # downsample/trim path is used instead).
        self.wait(21.712)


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
        self.wait(0.647)

        def checklist_item(text):
            box = Square(side_length=0.85, color=PALETTE["teal"], stroke_width=4, fill_opacity=0)
            check = fit(T(text, color=PALETTE["ink"], font_size=22), 9.8)
            row = VGroup(box, check).arrange(RIGHT, buff=0.5)
            return row, box

        row1, box1 = checklist_item("Find every rule checked in more than one place.")
        row2, box2 = checklist_item("Is there one shared definition, or a copied condition?")
        row3, box3 = checklist_item("Collapse two copies into one source — don't just remind.")

        items = VGroup(row1, row2, row3).arrange(DOWN, aligned_edge=LEFT, buff=0.9)
        list_panel = panel(width=items.width + 1.8, height=items.height + 0.7,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(UP * 0.05)
        items.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.play(FadeIn(items), run_time=0.6)
        self.wait(0.755)

        def make_check(box):
            c1 = Line(box.get_corner(DL), box.get_center(), color=PALETTE["teal"], stroke_width=4)
            c2 = Line(box.get_center(), box.get_corner(UR), color=PALETTE["teal"], stroke_width=4)
            return VGroup(c1, c2)

        mark1, mark2, mark3 = make_check(box1), make_check(box2), make_check(box3)

        self.play(Create(mark1), run_time=0.3)
        self.wait(7.874)
        self.play(Create(mark2), run_time=0.3)
        self.wait(7.874)
        self.play(Create(mark3), run_time=0.3)
        self.wait(7.874)

        closing1 = fit(T("Don't add a reminder to keep two copies in sync — that's the failure",
                         color=PALETTE["ink"], font_size=19), 11.6)
        closing2 = fit(T("mode, not the fix. Share the definition instead.",
                         color=PALETTE["ink"], font_size=19), 11.6)
        closing_block = VGroup(closing1, closing2).arrange(DOWN, buff=0.15)
        closing_block.to_edge(DOWN, buff=0.68)
        self.play(FadeIn(closing_block, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.4+0.6+0.3+0.3+0.3+0.4 = 2.8s
        # waits above = 0.6+0.7+3*7.3 = 23.2
        # remainder set by measured B07 duration, plus a +0.15s safety margin
        # (see B03's comment).
        self.wait(2.306)


# --------------------------------------------------------------------------- #
# B08 -- TAKEAWAY: statement card.
# --------------------------------------------------------------------------- #
class B08_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        line1 = fit(T("Two copies of the same rule", color=PALETTE["bg"], font_size=42, weight="BOLD"), 12.6)
        line1b = fit(T("are already broken.", color=PALETTE["bg"], font_size=42, weight="BOLD"), 12.6)
        line2 = fit(T("It was never if they'd drift —", color=PALETTE["gold"], font_size=38), 12.6)
        line2b = fit(T("only when, and whether anyone would notice.", color=PALETTE["gold"], font_size=36, weight="BOLD"), 12.6)

        block1 = VGroup(line1, line1b).arrange(DOWN, buff=0.45)
        block2 = VGroup(line2, line2b).arrange(DOWN, buff=0.35)
        content = VGroup(block1, block2).arrange(DOWN, buff=1.1).move_to(ORIGIN)

        frame = panel(width=content.width + 1.8, height=content.height + 1.2,
                       fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)
        frame.move_to(content.get_center())

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(block1, shift=UP * 0.1), run_time=0.6)
        self.wait(1.593)
        self.play(FadeIn(block2, shift=UP * 0.1), run_time=0.6)
        self.wait(1.226)

        question_box = box_around(block2, buff=0.16, color=PALETTE["gold"])
        self.play(Create(question_box), run_time=0.3)
        # sum of plays = 0.3+0.6+0.6+0.3 = 1.8s, waits above = 4.6s (2.6+2.0);
        # remainder set by measured B08 duration
        self.wait(7.721)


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
        # sum of plays = 0.5s; remainder set by measured B09 duration, plus
        # a +0.15s safety margin (see B03's comment).
        self.wait(1.16)
