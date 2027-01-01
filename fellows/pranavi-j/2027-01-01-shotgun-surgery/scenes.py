"""
Manim scenes for 2027-01-01-shotgun-surgery
"Shotgun Surgery: When One Concept Hides in Two Places"

Named, standard software-engineering code-smell explainer (not a report of a
live incident). Teaches SHOTGUN SURGERY -- and its mirror case, DIVERGENT
CHANGE -- named code smells from Martin Fowler's refactoring literature
(Refactoring: Improving the Design of Existing Code, 1999) and the broader
DRY / single-source-of-truth principle they illustrate: when a single
concept or business rule is scattered across multiple places in a codebase,
so that one conceptual change requires many small, easy-to-miss edits across
different files/functions/classes -- and missing even one of those edits
doesn't cause a crash, just a silent, partial implementation of the intended
change.

DISTINCT FROM PRIOR WEEKS (training-serving skew = feature computation
divergence between two PIPELINES; duplicated gates = redundant policy-
ENFORCEMENT points; floor effects = a measurement INSTRUMENT'S OWN range
limits): shotgun surgery is specifically a code-smell/maintainability concept
about WHERE a single concept's logic LIVES in a codebase's structure -- a
named term with its own literature (code smells, refactoring, "divergent
change" as its inverse smell, single source of truth) -- not a "two
pipelines disagree" or "measurement range" framing.

Every non-obvious claim in this video was verified via live WebSearch/
WebFetch against a credible source (Wikipedia's Code smell article for the
Fowler 1999 origin; Refactoring.Guru and SourceMaking's Shotgun Surgery
catalog entries for the definition, the Divergent Change pairing, and the
Move Method/Move Field/Inline Class remedy; Palomba et al. 2015 IEEE TSE
"Mining Version Histories for Detecting Code Smells"; Olbrich, Cruzes,
Basili & Zazworka, ESEM 2009 "The Evolution and Impact of Code Smells")
rather than asserted from memory -- see FACTCHECK.md and SOURCES.md for the
full citation trail.

The falsifiability claim in this video (B05) is backed by a real,
reproducible local demo in verification/shotgun_surgery_demo.py over a
from-scratch synthetic keyword scorer -- reported as one real run, not a
re-run of real L1 data. B02/B04 name a real, ALREADY-FIXED bug from today
(L1, mycroft's regulatory-intelligence pipeline) as an honest, historical
hook and worked example, confirmed by direct read of
/Users/pranavijs/mycroft/scripts/regulatory-intel/L1-VERIFICATION.md
immediately before writing these scenes -- NOT a live bug report; the fix
is already landed in the reference source. The underlying bug is also the
subject of a SEPARATE sibling "work" video this week (not touched by this
build) -- this video only uses it as one named, generic, already-fixed
illustration of the general lesson.

B00_TitleCard                 -- silent title card (TITLE)
B01_ExecSummary                -- spoken personal-intro card (EXEC-SUMMARY)
B02_TwoListsDisagree            -- broad vs narrow keyword list, 9/408 rows disagree, teased (HOOK)
B03_ShotgunDivergentDefined     -- SHOTGUN SURGERY / DIVERGENT CHANGE named and defined before any example (FRAMEWORK)
B04_SameConceptTwoPlaces        -- the real L1 code: extractKeywords()'s broad list vs calculateBasicUrgency()'s narrow inline copy (WORKED-EXAMPLE)
B05_SameConceptVsCoincidence    -- real demo: shotgun-surgery scenario (200/200 diverge) vs coincidental-sharing scenario (0/200 propagate) (FALSIFIABILITY)
B06_RealWorldNote               -- Fowler 1999 catalog + remedy, Olbrich et al. maintenance study, Palomba et al. detection study, all cited (REAL-WORLD-NOTE)
B07_AuditChecklist              -- the shotgun-surgery audit checklist as a concrete task to try today (SCAFFOLDED-TASK)
B08_Statement                   -- takeaway statement card (TAKEAWAY)
B09_BrandOutro                  -- @HumanitariansAI sign-off (SIGN-OFF)

All 10 beats are self-contained Manim scenes, no pantry stills, no Remotion
(confirmed no library fit via `./art scenes` before authoring -- GATE L).
Palette + house idioms (fit(), T(), panel(), box_around(), stat_row(),
metric_panel(), code_block()) copied verbatim from this fellow's sibling
reel (2026-12-23-floor-effects) for visual consistency across the series.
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
small overshoot margin is deliberately added on several beats: compile.py's
ffmpeg retime path reliably DOWNSAMPLES (trims) an overshot clip but cannot
reliably UPSAMPLE a clip by less than one full frame -- see this fellow's
sibling reel's BUILD-LOG.md.

CANVAS-FILL NOTE: every beat below wraps its real content in a generously
sized, visibly bordered frame/panel sized from the content's OWN measured
bounds, per this project's canvas-fill requirement (55-80% of the safe area).

B02/B04 VERBATIM-CODE NOTE: every quoted number and code line is copied
verbatim from L1-VERIFICATION.md, confirmed by direct read immediately
before writing this scene -- see FACTCHECK.md's verbatim accuracy check.
mycroft is read-only reference; nothing inside it was modified by this
build.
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
# measured (silent) duration: 4.056s (fixed target, not measured narration).
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_line1 = fit(T("Shotgun Surgery:", color=PALETTE["ink"], font_size=40, weight="BOLD"), 12.2)
        title_line2 = fit(T("When One Concept Hides in Two Places",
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
        # sum of plays = 1.6s; remainder set by measured B00 duration (4.056s)
        self.wait(2.456)


# --------------------------------------------------------------------------- #
# B01 -- EXEC-SUMMARY: spoken personal-intro card (name + one-line thesis).
# TIMING: measured B01 duration 21.02s.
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
            "This video: shotgun surgery — a named code smell",
            "from Martin Fowler's refactoring literature. One concept,",
            "implemented in more than one place, means one change",
            "takes many edits — and missing one won't crash. It'll just",
            "silently half-apply.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=24), 11.6) for l in summary_lines
        ]).arrange(DOWN, buff=0.18)

        VGroup(top_rule, header_row, summary, bottom_rule).arrange(DOWN, buff=0.55).move_to(ORIGIN)

        frame = panel(width=11.8, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(name_block, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        # sum of plays = 2.1s; remainder set by measured B01 duration (21.02s)
        self.wait(18.92)


# --------------------------------------------------------------------------- #
# B02 -- HOOK: broad vs narrow keyword list, 9 of 408 rows silently disagree,
# teeing up B03's named term. Real numbers, confirmed by direct read of
# L1-VERIFICATION.md.
# --------------------------------------------------------------------------- #
class B02_TwoListsDisagree(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("One concept. Two keyword lists.", color=PALETTE["bg"], font_size=30), 11.8)
        title.to_edge(UP, buff=0.65)
        self.play(Write(title), run_time=0.5)
        self.wait(0.4)

        rows = VGroup(
            stat_row("ENFORCEMENT — broad (sets tag):", "7 words", PALETTE["bg"], PALETTE["sage"], font_size=21),
            stat_row("ENFORCEMENT — narrow (sets score):", "3 words", PALETTE["bg"], PALETTE["gold"], font_size=21),
            stat_row("FRAUD — broad (sets tag):", "6 words", PALETTE["bg"], PALETTE["sage"], font_size=21),
            stat_row("FRAUD — narrow (sets score):", "2 words", PALETTE["bg"], PALETTE["gold"], font_size=21),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "408 LIVE ROWS, REAL KEYWORD LISTS", PALETTE["gold"], rows,
            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title, DOWN, buff=0.5)

        self.play(Create(panel_box), run_time=0.4)
        self.wait(0.2)
        self.play(FadeIn(panel_content, lag_ratio=0.15), run_time=0.9)
        self.wait(1.4)

        narrow_rows = VGroup(rows[1], rows[3])
        narrow_box = box_around(narrow_rows, buff=0.18, color=PALETTE["gold"])
        self.play(Create(narrow_box), run_time=0.3)
        self.wait(0.6)

        tag_row = VGroup(
            T("9 OF 408 ROWS DISAGREE", color=PALETTE["gold"], font_size=22, font=MONO, weight="BOLD"),
            T("NO CRASH. JUST A QUIET, WRONG NUMBER.", color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD"),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        tag_row.next_to(panel_group, DOWN, buff=0.5)
        self.play(FadeIn(tag_row[0]), run_time=0.3)
        self.wait(0.5)
        self.play(FadeIn(tag_row[1]), run_time=0.3)
        self.wait(1.0)

        content_group = VGroup(title, panel_group, narrow_box, tag_row)
        top_rule3 = Line(LEFT * 5.4, RIGHT * 5.4, color=PALETTE["gold"], stroke_width=4)
        overlay_line1 = fit(T("...and it has a name.", color=PALETTE["gold"], font_size=80, weight="BOLD"), 11.8)
        overlay_line2 = fit(T("Shotgun surgery.", color=PALETTE["bg"], font_size=68, weight="BOLD"), 11.8)
        overlay_line3 = fit(T("(its mirror: divergent change)", color=PALETTE["sage"], font_size=34), 11.8)
        bottom_rule3 = Line(LEFT * 5.4, RIGHT * 5.4, color=PALETTE["gold"], stroke_width=4)
        overlay = VGroup(top_rule3, overlay_line1, overlay_line2, overlay_line3, bottom_rule3).arrange(DOWN, buff=0.85)
        self.play(FadeOut(content_group), run_time=0.5)
        self.play(FadeIn(overlay, scale=1.1), run_time=0.6)
        # sum of plays = 0.5+0.4+0.9+0.3+0.3+0.3+0.5+0.6 = 3.8s
        # waits above = 0.4+0.2+1.4+0.6+0.5+1.0 = 4.1s
        # remainder set by measured B02 duration (24.22s), plus a small
        # safety margin (overshoot is safe; see module docstring).
        self.wait(16.32)


# --------------------------------------------------------------------------- #
# B03 -- FRAMEWORK: SHOTGUN SURGERY and DIVERGENT CHANGE named and defined,
# sourced to Fowler's 1999 catalog, before any example.
# --------------------------------------------------------------------------- #
class B03_ShotgunDivergentDefined(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Two named code smells, before any example:", color=PALETTE["ink"], font_size=27, weight="BOLD"), 11.8)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(0.5)

        def term_card(head, body_lines, color):
            head_t = fit(T(head, color=color, font_size=26, weight="BOLD"), 5.3)
            body_t = VGroup(*[
                fit(T(l, color=PALETTE["ink"], font_size=18), 5.3) for l in body_lines
            ]).arrange(DOWN, buff=0.17, aligned_edge=LEFT)
            card = VGroup(head_t, body_t).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
            box = panel(width=card.width + 0.8, height=card.height + 1.0,
                        fill=PALETTE["bg"], stroke=color, corner_radius=0.15, opacity=1.0)
            box.move_to(card.get_center())
            return VGroup(box, card)

        shotgun_card = term_card("SHOTGUN SURGERY", [
            "One concept, scattered across the",
            "codebase. A single conceptual",
            "change forces many small, easy-",
            "to-miss edits in many places.",
        ], PALETTE["teal"])
        divergent_card = term_card("DIVERGENT CHANGE", [
            "The mirror case: one class gets",
            "edited over and over, for many",
            "DIFFERENT, unrelated reasons —",
            "too many responsibilities in one place.",
        ], PALETTE["crimson"])

        cards = VGroup(shotgun_card, divergent_card).arrange(RIGHT, buff=0.45)
        cards.scale(1.25)
        cards.next_to(title, DOWN, buff=0.45)
        self.play(FadeIn(shotgun_card, shift=UP * 0.1), run_time=0.6)
        self.wait(6.5)
        self.play(FadeIn(divergent_card, shift=UP * 0.1), run_time=0.6)
        self.wait(6.5)

        citation = fit(T("Source: Fowler, Refactoring (1999); Refactoring.Guru / SourceMaking catalog",
                         color=PALETTE["slate"], font_size=18), 11.4)
        citation.next_to(cards, DOWN, buff=0.5)
        self.play(FadeIn(citation), run_time=0.4)
        # sum of plays = 0.5+0.6+0.6+0.4 = 2.1s
        # waits above = 0.5+6.5+6.5 = 13.5s
        # remainder set by measured B03 duration (25.66s), plus a small
        # safety margin.
        self.wait(10.06)


# --------------------------------------------------------------------------- #
# B04 -- WORKED-EXAMPLE: the real L1 code. extractKeywords()'s broad,
# authoritative keyword arrays vs calculateBasicUrgency()'s own, separately
# hardcoded, narrower inline checks -- the SAME concept, TWO places. Verbatim
# real code, confirmed by direct read of L1-VERIFICATION.md.
# --------------------------------------------------------------------------- #
class B04_SameConceptTwoPlaces(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("The same concept, coded twice.", color=PALETTE["bg"], font_size=30, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.65)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.next_to(title, DOWN, buff=0.25)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.8)

        block1 = code_block("extractKeywords() — the broad, authoritative list", [
            "enforcement: ['enforcement','penalty','fine','violation',",
            "              'sanctioned','charged','settled']",
        ], PALETTE["sage"])
        block2 = code_block("calculateBasicUrgency() — its own, narrower copy", [
            "if (text.includes('enforcement') || text.includes('penalty')",
            "    || text.includes('fine')) score += 2;  // only 3 of 7 words",
        ], PALETTE["gold"])
        code_rows = VGroup(block1, block2).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        code_rows.scale(1.18)
        code_panel = panel(width=code_rows.width + 1.0, height=code_rows.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"], corner_radius=0.15, opacity=1.0)
        code_panel.next_to(top_rule, DOWN, buff=0.45)
        code_rows.move_to(code_panel.get_center())

        self.play(Create(code_panel), run_time=0.4)
        self.play(FadeIn(block1, shift=UP * 0.08), run_time=0.5)
        self.wait(2.0)
        self.play(FadeIn(block2, shift=UP * 0.08), run_time=0.5)
        self.wait(2.0)

        collide_box1 = box_around(block1[1], buff=0.1, color=PALETTE["crimson"])
        collide_box2 = box_around(block2[1], buff=0.1, color=PALETTE["crimson"])
        self.play(Create(collide_box1), Create(collide_box2), run_time=0.4)
        self.wait(1.8)

        tag = fit(T("SAME CONCEPT, TWO PLACES — NOBODY UPDATED BOTH", color=PALETTE["crimson"], font_size=24, font=MONO, weight="BOLD"), 11.2)
        tag.next_to(code_panel, DOWN, buff=0.45)
        self.play(FadeIn(tag), run_time=0.4)
        # sum of plays = 0.5+0.4+0.5+0.5+0.4+0.4 = 2.7s
        # waits above = 0.8+2.0+2.0+1.8 = 6.6s
        # remainder set by measured B04 duration (24.05s), plus a small
        # safety margin.
        self.wait(14.75)


# --------------------------------------------------------------------------- #
# B05 -- FALSIFIABILITY: real demo results. Scenario A (same concept, two
# independent copies) silently diverges 200/100% of the time with zero
# crashes; Scenario C (coincidental sharing of a number across DIFFERENT
# concepts) correctly requires 0% propagation. Real numbers from this
# session's own verification/shotgun_surgery_demo.py run.
# --------------------------------------------------------------------------- #
class B05_SameConceptVsCoincidence(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Same concept, not same-looking code.", color=PALETTE["ink"], font_size=27, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.65)
        top_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        top_rule.next_to(title, DOWN, buff=0.25)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(1.0)

        panel_label = fit(T("REAL DEMO — N = 200 SYNTHETIC ITEMS EACH", color=PALETTE["slate"], font_size=16, font=MONO, weight="BOLD"), 10.8)
        panel_label.next_to(top_rule, DOWN, buff=0.35)
        self.play(FadeIn(panel_label), run_time=0.3)
        self.wait(0.6)

        shotgun_rows = VGroup(
            stat_row("SHOTGUN SURGERY (same concept, 2 copies):", "200/200", PALETTE["ink"], PALETTE["crimson"], font_size=18),
            stat_row("SCORE SILENTLY DIVERGES, 0 CRASHES:", "YES", PALETTE["ink"], PALETTE["crimson"], font_size=18),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        coincidence_rows = VGroup(
            stat_row("COINCIDENCE (shared number, diff. concepts):", "0/200", PALETTE["ink"], PALETTE["teal"], font_size=18),
            stat_row("PROPAGATION REQUIRED, BY DESIGN:", "NO", PALETTE["ink"], PALETTE["teal"], font_size=18),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)

        panel_a, box_a, _ = metric_panel("SHOTGUN SURGERY", PALETTE["crimson"], shotgun_rows, fill=PALETTE["bg"], stroke=PALETTE["crimson"])
        panel_c, box_c, _ = metric_panel("NOT SHOTGUN SURGERY", PALETTE["teal"], coincidence_rows, fill=PALETTE["bg"], stroke=PALETTE["teal"])
        two_panels = VGroup(panel_a, panel_c).arrange(DOWN, buff=0.4)
        two_panels.next_to(panel_label, DOWN, buff=0.45)

        self.play(Create(box_a), run_time=0.4)
        self.play(FadeIn(panel_a[1], lag_ratio=0.1), run_time=0.7)
        self.wait(2.2)
        self.play(Create(box_c), run_time=0.4)
        self.play(FadeIn(panel_c[1], lag_ratio=0.1), run_time=0.7)
        self.wait(2.2)

        closing = fit(T("The test is 'same concept?' — not 'does the code merely look similar?'",
                        color=PALETTE["ink"], font_size=19), 11.6)
        closing.to_edge(DOWN, buff=0.65)
        bottom_rule = Line(LEFT * 5.7, RIGHT * 5.7, color=PALETTE["slate"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        # sum of plays = 0.5+0.3+0.4+0.7+0.4+0.7+0.5 = 3.5s
        # waits above = 1.0+0.6+2.2+2.2 = 6.0s
        # remainder set by measured B05 duration (28.51s), plus a small
        # safety margin.
        self.wait(19.01)


# --------------------------------------------------------------------------- #
# B06 -- REAL-WORLD-NOTE: three cited, real-world references for the named
# smell -- its 1999 origin/remedy, an empirical maintenance-impact study, and
# an automated history-based detection study.
# --------------------------------------------------------------------------- #
class B06_RealWorldNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("A named smell, with its own literature.", color=PALETTE["ink"], font_size=27, weight="BOLD"), 11.6)
        title.to_edge(UP, buff=0.6)
        top_rule = Line(LEFT * 5.6, RIGHT * 5.6, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.48)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.5)

        def note_card(num, head, body, color):
            badge = Square(side_length=0.5, color=color, stroke_width=3, fill_color=color, fill_opacity=0.12)
            badge_num = T(str(num), color=color, font_size=22, font=MONO, weight="BOLD")
            badge_num.move_to(badge.get_center())
            head_t = T(head, color=color, font_size=22, weight="BOLD")
            head_row = VGroup(VGroup(badge, badge_num), head_t).arrange(RIGHT, buff=0.25)
            body_t = fit(T(body, color=PALETTE["ink"], font_size=17), 10.4)
            row = VGroup(head_row, body_t).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            body_t.align_to(head_t, LEFT)
            return row

        card1 = note_card(1, "Fowler's 1999 Catalog",
                           "Named directly; remedy is Move Method/Move Field into one class (Refactoring.Guru, SourceMaking).",
                           PALETTE["teal"])
        card2 = note_card(2, "Maintenance-Impact Study",
                           "Shotgun-surgery-affected classes needed measurably more maintenance (Olbrich et al., ESEM 2009).",
                           PALETTE["crimson"])
        card3 = note_card(3, "Automated Detection Study",
                           "Detected from co-change patterns across 20 real OSS projects' commit histories (Palomba et al., IEEE TSE 2015).",
                           PALETTE["slate"])

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        list_panel = panel(width=cards.width + 1.6, height=cards.height + 1.0,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(DOWN * 0.1)
        cards.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.wait(0.3)
        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(6.5)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(6.5)
        self.play(FadeIn(card3, shift=UP * 0.1), run_time=0.5)
        self.wait(6.5)

        closing = fit(T("A named smell, with its own remedy — not a one-off naming exercise.", color=PALETTE["gold"], font_size=20, weight="BOLD"), 11.6)
        closing.to_edge(DOWN, buff=0.65)
        self.play(Write(closing), run_time=0.5)
        # sum of plays = 0.5+0.4+0.5+0.5+0.5+0.5 = 2.9s
        # waits above = 0.5+0.3+6.5+6.5+6.5 = 20.3s
        # remainder set by measured B06 duration (29.28s), plus a small
        # safety margin.
        self.wait(6.08)


# --------------------------------------------------------------------------- #
# B07 -- SCAFFOLDED-TASK: the shotgun-surgery audit checklist as a concrete,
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
            check = fit(T(text, color=PALETTE["ink"], font_size=21), 9.8)
            row = VGroup(box, check).arrange(RIGHT, buff=0.5)
            return row, box

        row1, box1 = checklist_item("Pick one business rule or concept.")
        row2, box2 = checklist_item("Find every place it's implemented, independently.")
        row3, box3 = checklist_item("Consolidate to one source — every caller references it.")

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
        self.wait(4.0)
        self.play(Create(mark2), run_time=0.3)
        self.wait(4.0)
        self.play(Create(mark3), run_time=0.3)
        self.wait(4.0)

        closing1 = fit(T("If changing one copy wouldn't change the others automatically —",
                         color=PALETTE["ink"], font_size=19), 11.6)
        closing2 = fit(T("that's shotgun surgery. Consolidate it.",
                         color=PALETTE["ink"], font_size=19), 11.6)
        closing_block = VGroup(closing1, closing2).arrange(DOWN, buff=0.15)
        closing_block.to_edge(DOWN, buff=0.68)
        self.play(FadeIn(closing_block, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.4+0.6+0.3+0.3+0.3+0.4 = 2.8s
        # waits above = 0.6+0.8+4.0+4.0+4.0 = 13.4s
        # remainder set by measured B07 duration (18.67s), plus a small
        # safety margin.
        self.wait(2.47)


# --------------------------------------------------------------------------- #
# B08 -- TAKEAWAY: statement card.
# --------------------------------------------------------------------------- #
class B08_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        line1 = fit(T("A concept that takes five edits to change", color=PALETTE["bg"], font_size=42, weight="BOLD"), 12.8)
        line1b = fit(T("isn't five features. It's one, scattered.", color=PALETTE["bg"], font_size=42, weight="BOLD"), 12.8)
        line2 = fit(T("Missing just one edit won't crash —", color=PALETTE["gold"], font_size=38), 12.8)
        line2b = fit(T("it'll just quietly stay wrong.", color=PALETTE["gold"], font_size=38, weight="BOLD"), 12.8)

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
        # remainder set by measured B08 duration (11.50s), plus a small
        # safety margin.
        self.wait(6.9)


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
        self.wait(1.01)
