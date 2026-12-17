"""
Manim scenes for 2026-11-24-shared-state-in-singletons
"Shared Mutable State in Singletons: Reused Isn't Reset"

General AI/ML/software-reliability topic explainer (not a report of a live
bug). Teaches a reusable 3-question test -- Trace the Constructor / Name the
Boundary / Watch for Silence -- for reasoning about shared mutable state in
singletons: a singleton (one instance shared across every request a process
handles -- common for expensive-to-construct objects like ML model
wrappers, DB connection managers, or vector-store engines) is efficient
precisely because it's reused, but "reused" and "reset" are different
properties, and code often assumes resetting happens implicitly when it
doesn't. A method that looks like it rebuilds fresh state can still carry
forward contamination if the underlying library/resource it wraps caches by
some identity/key independent of the object reference. Distinct from this
fellow's eleven earlier videos -- not hallucination, not tokenization, not
lost-in-the-middle, not chain-of-thought faithfulness, not calibration, not
in-context learning limits, not Goodhart's Law, not context window limits,
not embeddings generally, and not embedding model staleness (that video is
about a stored vector INDEX containing two incompatible embedding-model
GEOMETRIES; this video is about object/process LIFECYCLE and state
ownership -- a different failure class, see FACTCHECK.md #5). The ONE
quantified claim in this video (B04/B05's mechanism) is backed by a real,
reproducible local demo in verification/ using the real chromadb library --
reported as one real run, not a general benchmark. B06 names a real,
ALREADY-FIXED bug from this week (G1, mycroft's rag.py) as an honest
real-world illustration, confirmed by direct source read -- NOT a live bug
report; the fix is already landed in the reference source (see
FACTCHECK.md #3).

B00_TitleCard                   -- silent title card (TITLE)
B01_ExecSummary                 -- spoken personal-intro card (EXEC-SUMMARY)
B02_LooksFreshHook              -- one singleton, many requests -- reused or reset? (HOOK)
B03_ThreeQuestionsFramework     -- all 3 tests shown together, before any example (FRAMEWORK)
B04_SilentContamination         -- the naive pattern silently accumulates state (WORKED-EXAMPLE)
B05_ExplicitResetHolds          -- the same pattern, but with one explicit reset (FALSIFIABILITY)
B06_MycroftRealWorldNote        -- rag.py's real, already-fixed bug, verbatim-quoted (REAL-WORLD-NOTE)
B07_AuditChecklist              -- the 3 tests as a concrete task to try today (SCAFFOLDED-TASK)
B08_Statement                   -- takeaway statement card (TAKEAWAY)
B09_BrandOutro                  -- @HumanitariansAI sign-off (SIGN-OFF)

All 10 beats are self-contained Manim scenes, no pantry stills, no
Remotion. Palette + house idioms (fit(), T(), panel(), box_around(),
stat_row(), metric_panel()) copied from this fellow's sibling reels
(2026-11-19-embedding-model-staleness, 2026-11-13-context-window-limits)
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
Framing rules (top_rule/bottom_rule) on structure beats use a 0.5-unit buff
from the frame edge -- computed from final_frame_check.py's own SAFE
constants (a flat 5% margin on an 8-unit frame_height, i.e. a safe
half-height of 3.6), not guessed -- per the sibling reels' documented
edge-bleed fix, applied here from the start rather than re-discovered.

B06 ON-SCREEN CODE QUOTE NOTE: every quoted line is copied verbatim from the
real, ALREADY-FIXED live source (mycroft's Core_Components/Regulatory_QA/
backend/app/rag.py), confirmed by direct read immediately before writing
this scene -- see FACTCHECK.md's verbatim accuracy check. mycroft is
read-only reference; nothing inside it was modified.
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
    reel (a request/state/count fact shown as a label + its current
    value), reused across B02/B04/B05."""
    value_font_size = value_font_size or font_size
    label_t = T(label, color=label_color, font_size=font_size - 4, font=MONO, weight="BOLD")
    value_t = T(value, color=value_color, font_size=value_font_size, font=MONO, weight="BOLD")
    return VGroup(label_t, value_t).arrange(RIGHT, buff=0.35)


def metric_panel(label_text, label_color, row_group, fill, stroke, buff=0.3):
    """A bordered panel holding a label over a stack of stat_row()s -- used
    by B02/B04/B05. Returns (full_group, box, content) so callers can
    animate label/rows/box separately. content[1] is the row_group itself
    (NOT double-indexed) -- the sibling reels' BUILD-LOGs document a real
    content-correctness bug from an extra index into this exact return
    contract; this file indexes it directly."""
    label = T(label_text, color=label_color, font_size=18, font=MONO, weight="BOLD")
    content = VGroup(label, row_group).arrange(DOWN, buff=0.32)
    box = panel(width=content.width + 0.9, height=content.height + 0.55,
                fill=fill, stroke=stroke, corner_radius=0.15, opacity=1.0)
    box.move_to(content.get_center())
    return VGroup(box, content), box, content


# --------------------------------------------------------------------------- #
# B00 -- TITLE: silent opening card, video title + @HumanitariansAI, no VO.
# measured (silent) duration: 4.152s -- fixed target, not measured narration.
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_line1 = fit(T("Shared Mutable State in Singletons:", color=PALETTE["ink"], font_size=36, weight="BOLD"), 12.2)
        title_line2 = fit(T("Reused Isn't Reset", color=PALETTE["ink"], font_size=34, weight="BOLD"), 12.2)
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
            "This video: shared mutable state in",
            "singletons — why an object built once and",
            "reused across every request can silently",
            "carry state between calls, and 3 checks for it.",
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
        # sum of plays = 2.1s; remainder set by 21.74
        self.wait(19.64)


# --------------------------------------------------------------------------- #
# B02 -- HOOK: a generic "one singleton, many requests" panel, then an
# overlay posing the real question: reused, or actually reset?
# [Source: FACTCHECK.md #1 -- generic/hypothetical, no real vendor named]
# --------------------------------------------------------------------------- #
class B02_LooksFreshHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("One singleton. Many requests.", color=PALETTE["bg"], font_size=32), 11.8)
        title.to_edge(UP, buff=0.65)
        self.play(Write(title), run_time=0.5)
        self.wait(0.5)

        rows = VGroup(
            stat_row("BUILT:", "ONCE, AT STARTUP", PALETTE["bg"], PALETTE["teal_on_ink"]),
            stat_row("REUSED FOR:", "EVERY REQUEST", PALETTE["bg"], PALETTE["sage"]),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "THE SINGLETON (ONE INSTANCE)", PALETTE["gold"], rows,
            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title, DOWN, buff=0.6)

        self.play(Create(panel_box), run_time=0.4)
        self.wait(0.2)
        self.play(FadeIn(panel_content, lag_ratio=0.12), run_time=0.8)
        self.wait(0.8)

        trend_label = T("EFFICIENT BECAUSE:", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        trend_row = T("IT'S REUSED", color=PALETTE["gold"], font_size=22, font=MONO, weight="BOLD")
        trend_block = VGroup(trend_label, trend_row).arrange(RIGHT, buff=0.35)
        trend_block.next_to(panel_group, DOWN, buff=0.55)
        self.play(FadeIn(trend_block), run_time=0.4)
        self.wait(0.5)

        # stacked DOWN, not chained RIGHT -- each line centers independently
        # at x=0 under trend_block, so no accumulated rightward drift can
        # push a later tag off-frame.
        looks_good = T("'REUSED' AND 'RESET'", color=PALETTE["sage"], font_size=22, font=MONO, weight="BOLD")
        looks_good.next_to(trend_block, DOWN, buff=0.3)
        self.play(FadeIn(looks_good), run_time=0.4)
        correct_tag = T("ARE NOT THE SAME THING", color=PALETTE["sage"], font_size=18, font=MONO, weight="BOLD")
        correct_tag.next_to(looks_good, DOWN, buff=0.22)
        self.play(FadeIn(correct_tag), run_time=0.3)
        self.wait(0.5)

        bottom_rule = Line(LEFT * 5.5, RIGHT * 5.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule.next_to(correct_tag, DOWN, buff=0.4)
        same_tag = fit(T("BUT CODE OFTEN ASSUMES THE SECOND.", color=PALETTE["sage"], font_size=20, font=MONO), 11.0)
        same_tag.next_to(bottom_rule, DOWN, buff=0.35)
        self.play(Create(bottom_rule), FadeIn(same_tag), run_time=0.4)
        self.wait(0.3)

        # fluent + plausible, but the hook's whole point: fade content OUT fully
        # before fading the overlay IN (never a dim-behind-overlay trick that
        # leaves underlying Text mobjects at fill_opacity=1).
        qmark = T("?", color=PALETTE["gold"], font_size=150, weight="BOLD")
        overlay_line1 = fit(T("Reused.", color=PALETTE["bg"], font_size=44, weight="BOLD"), 10.5)
        overlay_line2 = fit(T("Was it actually reset?", color=PALETTE["bg"], font_size=44, weight="BOLD"), 10.5)
        overlay_text = VGroup(overlay_line1, overlay_line2).arrange(DOWN, buff=0.2)
        top_rule2 = Line(LEFT * 5.5, RIGHT * 5.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule2 = Line(LEFT * 5.5, RIGHT * 5.5, color=PALETTE["gold"], stroke_width=3)
        overlay = VGroup(top_rule2, qmark, overlay_text, bottom_rule2).arrange(DOWN, buff=1.1).move_to(ORIGIN)

        content_group = VGroup(title, panel_group, trend_block, looks_good, correct_tag, bottom_rule, same_tag)
        self.play(FadeOut(content_group), run_time=0.5)
        self.play(FadeIn(overlay, scale=1.1), run_time=0.6)
        # sum of plays = 0.5+0.4+0.8+0.4+0.4+0.3+0.4+0.5+0.6 = 4.3s
        # waits above = 0.5+0.2+0.8+0.5+0.5+0.3 = 2.8s
        # remainder set by 32.52
        self.wait(25.42)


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

        card1 = test_card(1, "Trace the Constructor",
                           "Does 'fresh' come from an independent resource, or a cache?")
        card2 = test_card(2, "Name the Boundary",
                           "Is this state request-scoped, or process-scoped? Say so.")
        card3 = test_card(3, "Watch for Silence",
                           "When state leaks, does it error, or just answer worse?")

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.55, aligned_edge=LEFT)
        list_panel = panel(width=cards.width + 1.6, height=cards.height + 1.1,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(DOWN * 0.15)
        cards.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.wait(0.25)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(12.13)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(12.13)
        self.play(FadeIn(card3, shift=UP * 0.1), run_time=0.5)
        self.wait(12.13)

        closing = fit(T("A boundary you didn't name is a boundary you didn't enforce.",
                        color=PALETTE["gold"], font_size=22, weight="BOLD"), 11.6)
        closing.to_edge(DOWN, buff=0.68)
        self.play(Write(closing), run_time=0.5)
        # sum of plays = 0.5+0.4+0.5+0.5+0.5+0.5 = 2.9s
        # waits above = 0.7+0.25+3*12.13
        # remainder set by 45.24
        self.wait(5.00)


# --------------------------------------------------------------------------- #
# B04 -- WORKED-EXAMPLE: a singleton wrapping a vector store, built once,
# reused for every request after. Its rebuild() method constructs a brand
# new client object every call -- that part really is fresh -- but the
# underlying library caches by its own key, so the collection count climbs
# from 1 to 2 and a stale document leaks into an unrelated later request.
# Tagged LOOKS FRESH -- ISN'T. Real numbers from verification/demo_output.txt.
# [Source: FACTCHECK.md #4 -- real, reproducible local demo]
# --------------------------------------------------------------------------- #
class B04_SilentContamination(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("A singleton's 'rebuild()' call.", color=PALETTE["bg"], font_size=30, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.68)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.8)

        req1_row = stat_row("REQUEST 1 (FEED SET A):", "COUNT = 1", PALETTE["bg"], PALETTE["teal_on_ink"], font_size=22)
        req2_row = stat_row("REQUEST 2 (FEED SET B):", "COUNT = 2", PALETTE["bg"], PALETTE["gold"], font_size=22)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "NaiveRebuildStore -- REAL RUN", PALETTE["gold"], rows,
            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.move_to([0, 1.55, 0])

        self.play(FadeIn(panel_content[0]), run_time=0.3)
        self.play(Create(panel_box), FadeIn(panel_content[1], lag_ratio=0.1), run_time=0.8)
        self.wait(1.5)

        pressure_label = T("REQUEST 2 QUERY:", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        pressure_val = T("'ACME FRAUD?'", color=PALETTE["gold"], font_size=20, font=MONO, weight="BOLD")
        pressure_block = VGroup(pressure_label, pressure_val).arrange(RIGHT, buff=0.35)
        pressure_block.next_to(panel_group, DOWN, buff=0.5)
        self.play(FadeIn(pressure_block), run_time=0.4)
        self.wait(1.2)

        rank_label = T("RESULTS RETURNED:", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        rank_val_before = T("[feedB]", color=PALETTE["sage"], font_size=22, font=MONO, weight="BOLD")
        rank_row = VGroup(rank_label, rank_val_before).arrange(RIGHT, buff=0.35)
        rank_row.next_to(pressure_block, DOWN, buff=0.55)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(1.4)

        rank_val_after = T("[feedA, feedB]", color=PALETTE["crimson"], font_size=22, font=MONO, weight="BOLD")
        rank_val_after.move_to(rank_val_before.get_center())
        self.play(FadeOut(rank_val_before), FadeIn(rank_val_after), run_time=0.4)
        self.wait(1.3)

        gap_tag = T("LOOKS FRESH — ISN'T", color=PALETTE["crimson"], font_size=20, font=MONO, weight="BOLD")
        gap_tag.next_to(rank_row, DOWN, buff=0.45)
        gap_box = box_around(gap_tag, buff=0.14, color=PALETTE["crimson"])
        self.play(FadeIn(gap_tag), run_time=0.3)
        self.play(Create(gap_box), run_time=0.3)
        self.wait(1.6)

        closing = fit(T("Feed A, deselected last request, is still answering this one.",
                        color=PALETTE["gold"], font_size=20), 11.6)
        closing.to_edge(DOWN, buff=0.68)
        bottom_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        # sum of plays = 0.5+0.3+0.8+0.4+0.4+0.4+0.3+0.3+0.5 = 3.9s
        # waits above = 0.8+1.5+1.2+1.4+1.3+1.6 = 7.8s
        # remainder set by 44.42
        self.wait(32.72)


# --------------------------------------------------------------------------- #
# B05 -- FALSIFIABILITY: the identical two-request scenario as B04, the
# identical underlying library, the identical constructor-call shape -- the
# ONLY change is one explicit reset step before rebuilding. Nothing leaks.
# Tagged EXPLICIT RESET -- NOTHING LEAKS. Real numbers from the SAME real
# demo's second run (verification/demo_output.txt).
# --------------------------------------------------------------------------- #
class B05_ExplicitResetHolds(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Same call shape — one explicit reset added.", color=PALETTE["ink"], font_size=27, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.65)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.6)

        req1_row = stat_row("REQUEST 1 (FEED SET A):", "COUNT = 1", PALETTE["ink"], PALETTE["teal"], font_size=22)
        req2_row = stat_row("REQUEST 2 (FEED SET B):", "COUNT = 1", PALETTE["ink"], PALETTE["slate"], font_size=22)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "ExplicitResetStore -- REAL RUN", PALETTE["slate"], rows,
            fill=PALETTE["bg"], stroke=PALETTE["slate"])
        panel_group.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(panel_content[0]), run_time=0.3)
        self.play(Create(panel_box), FadeIn(panel_content[1], lag_ratio=0.1), run_time=0.8)
        self.wait(0.4)

        check_box = Rectangle(width=req2_row.width + 0.3, height=req2_row.height + 0.18,
                               stroke_color=PALETTE["gold"], stroke_width=3, fill_opacity=0)
        check_box.move_to(req2_row.get_center())
        check_tag = T("STALE COLLECTION DELETED FIRST", color=PALETTE["gold"], font_size=16, font=MONO, weight="BOLD")
        check_tag.next_to(panel_group, DOWN, buff=0.3)
        self.play(Create(check_box), FadeIn(check_tag), run_time=0.4)
        self.wait(0.8)

        rank_label = T("REQUEST 2 QUERY:", color=PALETTE["teal"], font_size=20, font=MONO, weight="BOLD")
        rank_val = T("'ACME FRAUD?'", color=PALETTE["slate"], font_size=20, font=MONO, weight="BOLD")
        rank_row = VGroup(rank_label, rank_val).arrange(RIGHT, buff=0.35)
        rank_row.next_to(VGroup(panel_group, check_tag), DOWN, buff=0.5)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(0.9)

        results_label = T("RESULTS RETURNED:", color=PALETTE["teal"], font_size=20, font=MONO, weight="BOLD")
        results_val = T("[feedB]", color=PALETTE["slate"], font_size=22, font=MONO, weight="BOLD")
        results_row = VGroup(results_label, results_val).arrange(RIGHT, buff=0.35)
        results_row.next_to(rank_row, DOWN, buff=0.4)
        self.play(FadeIn(results_row), run_time=0.4)
        self.wait(0.5)

        caught_tag = T("EXPLICIT RESET — NOTHING LEAKS", color=PALETTE["teal"], font_size=18, font=MONO, weight="BOLD")
        caught_tag.next_to(results_row, DOWN, buff=0.45)
        caught_box = box_around(caught_tag, buff=0.14, color=PALETTE["teal"])
        self.play(FadeIn(caught_tag), run_time=0.3)
        self.play(Create(caught_box), run_time=0.3)
        self.wait(1.3)

        closing = fit(T("Same singleton — the boundary was enforced, not assumed.",
                        color=PALETTE["ink"], font_size=22, weight="BOLD"), 11.6)
        closing.to_edge(DOWN, buff=0.65)
        bottom_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        # sum of plays = 0.5+0.3+0.8+0.4+0.4+0.4+0.3+0.3+0.5 = 3.9s
        # waits above = 0.6+0.4+0.8+0.9+0.5+1.3 = 4.5s
        # remainder set by 35.5
        self.wait(27.10)


# --------------------------------------------------------------------------- #
# B06 -- REAL-WORLD-NOTE: a real, ALREADY-FIXED bug from this week (G1) --
# mycroft's rag.py had this exact shape (singleton RAG engine, rebuild()
# looked fresh, wasn't) -- confirmed fixed in the live source. Every quoted
# line is verbatim from the real source, confirmed by direct read (see
# FACTCHECK.md's verbatim accuracy check).
# --------------------------------------------------------------------------- #
class B06_MycroftRealWorldNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("A real bug — found and fixed this week.", color=PALETTE["ink"], font_size=28, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.6)
        top_rule = Line(LEFT * 5.6, RIGHT * 5.6, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.6)

        file_tag = T("rag.py — mycroft / Regulatory_QA backend", color=PALETTE["slate"], font_size=20, font=MONO, weight="BOLD")
        file_tag.next_to(title, DOWN, buff=0.4)
        self.play(FadeIn(file_tag), run_time=0.4)
        self.wait(0.6)

        def code_block(file_label, code_lines, code_color):
            # PALETTE["slate"] is documented as broken contrast on an ink
            # background -- use "sage" for any note/tag text on ink.
            # NOTE: never build an empty-string Text("") continuation
            # label -- Manim's Text("") has no points, so it's never
            # repositioned by arrange(), yet VGroup.height/get_top()/
            # get_bottom() still fold its origin-anchored bounding box into
            # the group's extent, silently inflating a later box_around()'s
            # computed box height -- a real bug this exact build hit (GATE B,
            # "label on a curve/line" at the row3 boundary) and fixed by
            # switching to one real label plus a list of real, non-empty
            # code-line Texts, with no empty-string Text() anywhere. See
            # FRICTIONAL.md.
            lbl = T(file_label, color=PALETTE["sage"], font_size=16, font=MONO)
            lines = VGroup(*[
                fit(T(l, color=code_color, font_size=20, font=MONO, weight="BOLD"), 10.8) for l in code_lines
            ]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            return VGroup(lbl, lines).arrange(DOWN, buff=0.1, aligned_edge=LEFT)

        # Every quoted fragment below is an EXACT verbatim substring copied
        # from the real, live rag.py source (confirmed by direct read
        # immediately before writing this scene; see FACTCHECK.md's
        # verbatim accuracy check) -- no elided/compressed/paraphrased
        # lines (an earlier draft used a fabricated "..., persist_directory
        # =None)" compound line; fixed to quote two real, separate
        # substrings instead, matching the sibling reel's own convention of
        # quoting only genuinely verbatim fragments).
        block1 = code_block("rag.py — build_vectorstore()", [
            "self.vectorstore = Chroma.from_documents(",
            "persist_directory=None",
        ], PALETTE["crimson"])
        block2 = code_block("rag.py — the fix (G1)", [
            "if self.vectorstore is not None:",
            'self.vectorstore._client.delete_collection("regulatory_feeds")',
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

        tag1 = fit(T("CHROMADB CACHED THE COLLECTION BY SETTINGS", color=PALETTE["gold"], font_size=16, font=MONO, weight="BOLD"), 11.4)
        tag1.next_to(code_panel, DOWN, buff=0.4)
        self.play(FadeIn(tag1), run_time=0.4)
        self.wait(1.8)

        tag2 = fit(T("NOT BY THE PYTHON OBJECT'S OWN IDENTITY", color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD"), 11.4)
        tag2.next_to(tag1, DOWN, buff=0.28)
        self.play(FadeIn(tag2), run_time=0.4)
        self.wait(1.6)

        closing = fit(T("Already fixed — one explicit teardown line, before rebuilding.",
                        color=PALETTE["ink"], font_size=20), 11.6)
        closing.to_edge(DOWN, buff=0.68)
        bottom_rule = Line(LEFT * 5.6, RIGHT * 5.6, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(closing, shift=UP * 0.1), Create(bottom_rule), run_time=0.4)
        # sum of plays = 0.5+0.4+0.4+0.5+0.3+0.5+0.3+0.4+0.4+0.4 = 4.1s
        # waits above = 0.6+0.6+1.7+1.9+1.8+1.6 = 8.2s
        # remainder set by 45.65
        self.wait(33.35)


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
            check = fit(T(text, color=PALETTE["ink"], font_size=26), 9.8)
            row = VGroup(box, check).arrange(RIGHT, buff=0.5)
            return row, box

        row1, box1 = checklist_item("Find every singleton built once at start-up.")
        row2, box2 = checklist_item("Check: does 'fresh' come from a cache you don't own?")
        row3, box3 = checklist_item("Name the boundary — request-scoped, or process-scoped?")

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
        self.wait(8.23)
        self.play(Create(mark2), run_time=0.3)
        self.wait(8.23)
        self.play(Create(mark3), run_time=0.3)
        self.wait(8.23)

        closing1 = fit(T("If you can't name the boundary with a word, not a guess —",
                         color=PALETTE["ink"], font_size=20), 11.6)
        closing2 = fit(T("that's the singleton to fix first.",
                         color=PALETTE["ink"], font_size=20), 11.6)
        closing_block = VGroup(closing1, closing2).arrange(DOWN, buff=0.15)
        closing_block.to_edge(DOWN, buff=0.68)
        self.play(FadeIn(closing_block, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.4+0.6+0.3+0.3+0.3+0.4 = 2.8s
        # waits above = 0.6+0.7+3*8.23
        # remainder set by 33.79
        self.wait(5.00)


# --------------------------------------------------------------------------- #
# B08 -- TAKEAWAY: statement card.
# --------------------------------------------------------------------------- #
class B08_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        line1 = fit(T("A singleton being reused, and a singleton", color=PALETTE["bg"], font_size=32), 12.4)
        line1b = fit(T("being reset, are two different properties.", color=PALETTE["bg"], font_size=32, weight="BOLD"), 12.4)
        line2 = fit(T("Identity doesn't imply independence.", color=PALETTE["gold"], font_size=36), 12.4)
        line2b = fit(T("Only a direct comparison catches the drift.", color=PALETTE["gold"], font_size=36, weight="BOLD"), 12.4)

        block1 = VGroup(line1, line1b).arrange(DOWN, buff=0.4)
        block2 = VGroup(line2, line2b).arrange(DOWN, buff=0.45)
        content = VGroup(block1, block2).arrange(DOWN, buff=1.0).move_to(ORIGIN)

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
        # remainder set by 20.86
        self.wait(14.46)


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
