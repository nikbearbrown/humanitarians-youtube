"""
Manim scenes for 2026-12-07-the-review-that-never-got-the-memo
"The Review That Never Got the Memo"

Built under the toolkit's submission spec (effective 2026-09-07): see
brutalist/docs/FELLOWS-SUBMISSION.md and PIPELINE-SAFETY.md. B00 is a
declared-silent beat (audio_policy: "silence" in beat_sheet.json, real
silent mp3 generated via ffmpeg anullsrc) per build_safety.py's gate that
hard-fails any undeclared silent required-audio beat.

B00_TitleCard          — silent title card (TITLE)
B01_ExecSummary         — spoken personal-intro card, incl. required verbatim
                          intro line (EXEC-SUMMARY)
B02_SiblingNodesHook    — the real mechanism: two sibling n8n nodes, one
                          gate updated by H1, the other still reading the
                          old field (HOOK)
B03_StructuralGap       — the real Layer 2 jsCode condition and its two
                          branches: the 12 H1-unlocked items fall into the
                          unconditional "not reviewed" branch every time
                          (SETUP)
B04_TheGateDiff         — the real diff: urgency_score > 6 -> impact_level
                          Critical/High, everything downstream unchanged
                          (DISCOVERY-FIX)
B05_LiveGateComparison  — this session's own live query against the real
                          mycroft_intelligence DB: 119 -> 131, exact parity
                          with the 131 alerting rows, 12 covered / 0
                          regressions (VERIFICATION)
B06_HonestLimits        — 2 honest-limit cards, full weight: everything
                          else in the node/pipeline untouched; no claim of
                          an observed production incident (HONEST-LIMITS)
B07_Statement           — takeaway statement card (TAKEAWAY)
B08_BrandOutro          — @HumanitariansAI sign-off (SIGN-OFF)

All 9 beats are self-contained Manim scenes, no pantry stills, no Remotion.
Palette + house idioms (fit(), T(), panel(), box_around()) copied verbatim
from this fellow's closest sibling — 2026-12-02-the-alert-that-trusted-the-
wrong-score (H1, this build's direct template) — for visual consistency
across the series. Plain Text (Pango) throughout, never Integer/
DecimalNumber/MathTex — no LaTeX installed.

Every quoted code line (B02/B03/B04's mechanism and diff) and every count/
result (B05's live-DB table) is verbatim from the real source cited in
SOURCES.md:
  - scripts/regulatory-intel/workflow.dev.json ("High Priority Filter" and
    "Layer 2 - LLM Re-Score" nodes, pre-fix ea887d4 and current 57f260c —
    read-only, not modified by this build; the fix is already committed
    AND pushed)
  - scripts/regulatory-intel/I1-VERIFICATION.md (the bug mechanism, the
    pre-fix condition, the diff, the verification narrative)
  - this session's own live psql query against localhost:5431/
    mycroft_intelligence (119 -> 131, exact parity with the 131 alerting
    rows, 12 newly covered / 0 regressions, cross-checked against
    I1-VERIFICATION.md's own reported numbers)
Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement
cards, which are intentionally shorter restatements of their own spoken
narration (same convention as every sibling reel) — the spoken VO itself
also paraphrases code identifiers into plain English (per FACTCHECK.md),
while the ON-SCREEN code/diff/table text is verbatim throughout.

TIMING NOTE: self.wait()/run_time values are tuned to each beat's *measured*
Kokoro audio duration (beat_sheet.json -> actual_duration_s), not a
pre-audio estimate, per the toolkit's audio-first rule:
B00=4.101224 B01=23.54 B02=25.30 B03=30.70 B04=19.30 B05=22.27 B06=28.63
B07=11.95 B08=1.51. Every self.play(run_time=...)/self.wait() value in each
scene below was summed against these measured durations before rendering
(see BUILD-LOG.md / FRICTIONAL.md). compile.py time-stretches the rendered
clip a small amount to match render_duration_s exactly (frame-ceil of the
measured audio), so exact-to-the-millisecond scene timing is not required,
but close timing keeps that stretch negligible.

CANVAS-FILL NOTE: every beat below wraps its real content in a generously
sized, visibly bordered frame/panel sized from the content's OWN measured
bounds (never an oversized invisible rectangle used only to pass a metric)
per this project's canvas-fill requirement (60-80% of the safe area), and
builds its whole visible block as one centered VGroup (title through
closing caption) rather than top-anchoring, per the sibling reels'
documented underfill/edge-bleed lessons — applied proactively here rather
than re-discovered.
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
    "crimson": "#E4572E", # bad / CVD-safe warm
    "slate":  "#29335C",  # structure
    "gold":   "#F3A712",  # fill only — never text color
    "sage":   "#A8C686",  # human / growth
}

MONO = "Courier New"


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


SAFE_TEXT_BASE = 48  # empirically confirmed clean; Pango/Cairo hinting artifact appears at font_size <= ~24

def T(text, font_size=48, **kwargs):
    """Always renders Text at a large, hinting-safe font_size, then scales geometrically
    to the visually-intended size — avoids a real Pango/Cairo small-font-size artifact
    that inserts visual gaps inside words (e.g. "video" -> "v ideo") when Text() is
    created directly at a small font_size. See sibling reels' BUILD-LOG.md for the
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


# --------------------------------------------------------------------------- #
# B00 — TITLE: silent opening card, video title + @HumanitariansAI, no VO.
# measured (silent) duration: 4.101224s — fixed target, not measured narration.
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["The Review That Never", "Got the Memo"]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=42, weight="BOLD"), 12.0) for l in title_lines
        ]).arrange(DOWN, buff=0.28)

        top_rule = Line(LEFT * 2.6, RIGHT * 2.6, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 2.6, RIGHT * 2.6, color=PALETTE["gold"], stroke_width=3)
        handle = T("@HumanitariansAI", color=PALETTE["slate"], font_size=38)

        VGroup(top_rule, title, bottom_rule, handle).arrange(DOWN, buff=0.8).move_to(ORIGIN)

        frame = panel(width=11.6, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.6)
        self.play(Create(bottom_rule), FadeIn(handle, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 1.6s; remainder tuned to the measured 4.101224s silent track
        self.wait(2.501224)


# --------------------------------------------------------------------------- #
# B01 — EXEC-SUMMARY: spoken personal-intro card (required verbatim intro
# line + one-line thesis). measured audio: 23.54s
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
            "This video: a bug (I1) where the",
            "gate deciding who gets a false-",
            "positive safety check still read",
            "last week's old field, after a",
            "sibling gate moved on — so twelve",
            "items became permanently un-reviewable.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=24), 11.4) for l in summary_lines
        ]).arrange(DOWN, buff=0.16)

        VGroup(top_rule, header_row, summary, bottom_rule).arrange(DOWN, buff=0.55).move_to(ORIGIN)

        frame = panel(width=11.6, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(name_block, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        # sum of plays = 0.3+0.3+0.4+0.5+0.6 = 2.1s; remainder tuned to the
        # measured 23.54s Kokoro length (23.54 - 2.1 = 21.44)
        self.wait(21.44)


# --------------------------------------------------------------------------- #
# B02 — HOOK: the two real sibling nodes — one gate updated by H1, the
# other still reading the old field. [Source: I1-VERIFICATION.md "The bug";
# workflow.dev.json "High Priority Filter" + "Layer 2 - LLM Re-Score" nodes]
# measured audio: 25.30s
# --------------------------------------------------------------------------- #
class B02_SiblingNodesHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two gates. One got the memo.",
                       color=PALETTE["bg"], font_size=36), 12.4)

        # Left: High Priority Filter — UPDATED by H1.
        left_tag = T("UPDATED (H1)", color=PALETTE["sage"], font_size=19, font=MONO, weight="BOLD")
        left_name = T('"High Priority Filter"', color=PALETTE["bg"], font_size=23, font=MONO, weight="BOLD")
        left_cond = T("impact_level in", color=PALETTE["sage"], font_size=22, font=MONO)
        left_cond2 = T("('Critical','High')", color=PALETTE["sage"], font_size=22, font=MONO)
        left_block = VGroup(left_tag, left_name, left_cond, left_cond2).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        left_panel = panel(width=left_block.width + 1.15, height=left_block.height + 0.95,
                            fill=PALETTE["ink"], stroke=PALETTE["sage"])
        left_block.move_to(left_panel.get_center())
        left_group = VGroup(left_panel, left_block)

        # Right: Layer 2 - LLM Re-Score — UNCHANGED, still the old field.
        right_tag = T("UNCHANGED", color=PALETTE["crimson"], font_size=19, font=MONO, weight="BOLD")
        right_name = T('"Layer 2 - LLM Re-Score"', color=PALETTE["bg"], font_size=23, font=MONO, weight="BOLD")
        right_cond = T("urgency_score > 6", color=PALETTE["crimson"], font_size=22, font=MONO, weight="BOLD")
        right_block = VGroup(right_tag, right_name, right_cond).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        right_panel = panel(width=right_block.width + 1.15, height=right_block.height + 0.95,
                             fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        right_block.move_to(right_panel.get_center())
        right_group = VGroup(right_panel, right_block)

        row = VGroup(left_group, right_group).arrange(RIGHT, buff=0.9)
        flag_box = box_around(right_cond, buff=0.1, color=PALETTE["crimson"])

        zinger = fit(T("Last week's fix updated one gate. The other kept reading the old field.",
                        color=PALETTE["teal_on_ink"], font_size=29, weight="BOLD"), 12.4)

        content = VGroup(title, row, zinger).arrange(DOWN, buff=0.75)
        if content.height > 6.7:
            content.scale_to_fit_height(6.7)
        content.move_to(ORIGIN)
        flag_box.move_to(right_cond.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.0)
        self.play(Create(left_panel), run_time=0.3)
        self.play(FadeIn(left_block, shift=RIGHT * 0.1), run_time=0.5)
        self.wait(1.0)
        self.play(Create(right_panel), run_time=0.3)
        self.play(FadeIn(right_block, shift=LEFT * 0.1), run_time=0.5)
        self.wait(0.3)
        self.play(Create(flag_box), run_time=0.4)
        self.wait(1.3)
        self.play(Write(zinger), run_time=0.7)
        # sum of plays = 0.5+0.3+0.5+0.3+0.5+0.4+0.7 = 3.2s
        # waits above = 1.0+1.0+0.3+1.3 = 3.6s; remainder tuned to the
        # measured 25.30s Kokoro length (25.30 - 3.2 - 3.6 = 18.5)
        self.wait(18.5)


# --------------------------------------------------------------------------- #
# B03 — SETUP: the real Layer 2 jsCode condition and its two branches — the
# 12 H1-unlocked items fall into the unconditional "not reviewed" branch
# every time. [Source: workflow.dev.json "Layer 2 - LLM Re-Score" jsCode;
# I1-VERIFICATION.md "Why this matters"]
# measured audio: 30.70s
# --------------------------------------------------------------------------- #
class B03_StructuralGap(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Twelve items. One structural gap.",
                       color=PALETTE["ink"], font_size=34), 12.6)

        cond = T("if (urgency_score > 6) {  // stale check",
                  color=PALETTE["crimson"], font_size=21, font=MONO, weight="BOLD")
        cond_panel = panel(width=cond.width + 1.1, height=cond.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        cond.move_to(cond_panel.get_center())
        cond_group = VGroup(cond_panel, cond)

        branch1_lines = [
            T("reviewed ->", color=PALETTE["teal_on_ink"], font_size=19, font=MONO, weight="BOLD"),
            T("Ollama safety check", color=PALETTE["bg"], font_size=19, font=MONO),
        ]
        branch1 = VGroup(*branch1_lines).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        branch1_panel = panel(width=branch1.width + 1.0, height=branch1.height + 0.75,
                               fill=PALETTE["ink"], stroke=PALETTE["sage"])
        branch1.move_to(branch1_panel.get_center())
        branch1_group = VGroup(branch1_panel, branch1)

        branch2_lines = [
            T("not reviewed ->", color=PALETTE["crimson"], font_size=19, font=MONO, weight="BOLD"),
            T("llm_downgrade: false (always)", color=PALETTE["bg"], font_size=19, font=MONO),
        ]
        branch2 = VGroup(*branch2_lines).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        branch2_panel = panel(width=branch2.width + 1.0, height=branch2.height + 0.75,
                               fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        branch2.move_to(branch2_panel.get_center())
        branch2_group = VGroup(branch2_panel, branch2)

        branches = VGroup(branch1_group, branch2_group).arrange(RIGHT, buff=0.75)
        flag_box = box_around(branch2_lines[1], buff=0.1, color=PALETTE["crimson"])

        arrow_l = Arrow(UP * 0.35, DOWN * 0.35, color=PALETTE["sage"], stroke_width=4, buff=0)
        arrow_r = Arrow(UP * 0.35, DOWN * 0.35, color=PALETTE["crimson"], stroke_width=4, buff=0)

        caption = fit(T("Score 5-6, Critical/High impact -> lands here every time.",
                        color=PALETTE["crimson"], font_size=26), 12.4)
        zinger = fit(T("No safety net is possible once an item was never reviewed.",
                        color=PALETTE["slate"], font_size=26, weight="BOLD"), 12.4)

        flow = VGroup(cond_group, VGroup(arrow_l, arrow_r).arrange(RIGHT, buff=2.6), branches).arrange(DOWN, buff=0.35)

        content = VGroup(title, flow, caption, zinger).arrange(DOWN, buff=0.42)
        if content.height > 6.8:
            content.scale_to_fit_height(6.8)
        content.move_to(ORIGIN)
        flag_box.move_to(branch2_lines[1].get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(0.9)
        self.play(Create(cond_group), run_time=0.3)
        self.play(FadeIn(cond_group[1]), run_time=0.3)
        self.wait(1.0)
        self.play(GrowArrow(arrow_l), FadeIn(branch1_group, shift=DOWN * 0.1), run_time=0.45)
        self.play(GrowArrow(arrow_r), FadeIn(branch2_group, shift=DOWN * 0.1), run_time=0.45)
        self.wait(1.2)
        self.play(Create(flag_box), run_time=0.4)
        self.wait(1.3)
        self.play(FadeIn(caption, shift=UP * 0.1), run_time=0.5)
        self.wait(1.2)
        self.play(Write(zinger), run_time=0.6)
        # sum of plays = 0.5+0.3+0.3+0.45+0.45+0.4+0.5+0.6 = 3.5s
        # waits above = 0.9+1.0+1.2+1.3+1.2 = 5.6s; remainder tuned to
        # the measured 30.70s Kokoro length (30.70 - 3.5 - 5.6 = 21.6)
        self.wait(21.6)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: the real diff, urgency_score > 6 -> impact_level
# Critical/High, everything downstream unchanged.
# [Source: I1-VERIFICATION.md "The fix", commit 57f260c]
# measured audio: 19.30s
# --------------------------------------------------------------------------- #
class B04_TheGateDiff(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("One field swapped. Nothing else.",
                       color=PALETTE["ink"], font_size=28), 12.4)
        title.to_edge(UP, buff=0.65)
        self.play(Write(title), run_time=0.5)
        self.wait(0.9)

        minus_line = T("- if (json.urgency_score > 6) {",
                        color=PALETTE["crimson"], font_size=18, font=MONO, weight="BOLD")
        minus_box = box_around(minus_line, buff=0.09, color=PALETTE["crimson"])
        minus_box._qc_intentional = True
        minus_block = VGroup(minus_line, minus_box)

        plus_line1 = T("+ if (json.impact_level === 'Critical' ||",
                        color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        plus_line2 = T("+     json.impact_level === 'High') {",
                        color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        plus_lines = VGroup(plus_line1, plus_line2).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        plus_box = box_around(plus_lines, buff=0.09, color=PALETTE["sage"])
        plus_box._qc_intentional = True
        plus_block = VGroup(plus_lines, plus_box)

        unchanged = T("// Ollama call, fail-open handling,", color=PALETTE["bg"], font_size=16, font=MONO)
        unchanged2 = T("// llm_reviewed/llm_downgrade fields — untouched", color=PALETTE["bg"], font_size=16, font=MONO)

        diff_block = VGroup(minus_block, plus_block, unchanged, unchanged2).arrange(
            DOWN, buff=0.3, aligned_edge=LEFT)

        diff_panel = panel(width=max(diff_block.width + 1.0, 11.6), height=diff_block.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        diff_group.next_to(title, DOWN, buff=0.5)

        footnote = fit(T("Only which items enter this branch changes.",
                          color=PALETTE["slate"], font_size=22), 12.2)
        footnote.next_to(diff_group, DOWN, buff=0.45)

        self.play(Create(diff_panel), run_time=0.3)
        self.play(FadeIn(minus_line), run_time=0.3)
        self.play(Create(minus_box), run_time=0.3)
        self.wait(1.0)
        self.play(FadeIn(plus_lines), run_time=0.4)
        self.play(Create(plus_box), run_time=0.3)
        self.wait(1.0)
        self.play(FadeIn(unchanged), FadeIn(unchanged2), run_time=0.4)
        self.wait(1.0)
        self.play(FadeIn(footnote, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.3+0.3+0.3+0.4+0.3+0.4+0.4 = 2.9s
        # waits above = 0.9+1.0+1.0+1.0 = 3.9s; remainder tuned to
        # the measured 19.30s Kokoro length (19.30 - 2.9 - 3.9 = 12.5)
        self.wait(12.5)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: this session's own live query against the real
# mycroft_intelligence DB. [Source: this session's own psql query against
# localhost:5431/mycroft_intelligence; I1-VERIFICATION.md "Verification"]
# measured audio: 22.27s
# --------------------------------------------------------------------------- #
class B05_LiveGateComparison(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Ran against the live DB. 411 rows.",
                       color=PALETTE["ink"], font_size=32), 12.6)

        def row(label, result, color):
            lab = fit(T(label, color=PALETTE["bg"], font_size=21, font=MONO), 8.6)
            res = fit(T(result, color=color, font_size=23, font=MONO, weight="BOLD"), 4.8)
            return VGroup(lab, res).arrange(RIGHT, buff=0.5)

        rows = VGroup(
            row("Old re-score gate (urgency_score > 6)", "119 pass", PALETTE["crimson"]),
            row("New re-score gate (impact_level Crit/High)", "131 pass", PALETTE["sage"]),
            row("Parity with the 131 rows that alert", "exact match", PALETTE["sage"]),
            row("Newly covered / regressions", "12 / 0", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        rows_panel = panel(width=max(rows.width + 1.1, 11.8), height=rows.height + 0.95,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        new_row_box = box_around(rows[1], buff=0.12, color=PALETTE["sage"])
        new_row_box.move_to(rows[1].get_center())

        totals = fit(T("Parity restored — same rows, same gate, finally.",
                       color=PALETTE["slate"], font_size=28, weight="BOLD"), 11.9)

        block = VGroup(title, rows_group, totals).arrange(DOWN, buff=0.4)
        if block.height > 6.8:
            block.scale_to_fit_height(6.8)
        block.move_to(ORIGIN)
        new_row_box.move_to(rows[1].get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.0)
        self.play(FadeIn(rows_group, shift=UP * 0.1), run_time=0.4)
        self.wait(1.3)
        self.play(Create(new_row_box), run_time=0.3)
        self.wait(1.0)
        self.play(FadeIn(totals, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.4+0.3+0.4 = 1.6s
        # waits above = 1.0+1.3+1.0 = 3.3s; remainder tuned to
        # the measured 22.27s Kokoro length (22.27 - 1.6 - 3.3 = 17.37)
        self.wait(17.37)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: 2 honest-limit cards, side by side, full weight.
# [Source: I1-VERIFICATION.md "What's NOT touched"; this session's own
# git fetch/log on feature/regulatory-intelligence-hardening]
# measured audio: 28.63s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=34, weight="BOLD"), 11.5)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(1.3)

        def limit_card(heading, lines, color):
            head = fit(T(heading, color=color, font_size=18, weight="BOLD", line_spacing=1.2), 5.6)
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=16, line_spacing=1.2), 5.6) for l in lines
            ]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            bg = panel(width=6.0, height=content.height + 0.6, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            "1. Everything else\nhere is untouched",
            ["Ollama prompt, fail-open handling,", "output fields, High Priority Filter", "itself, and how impact_level or", "urgency_score get computed — none of it."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            "2. No claim of an\nobserved incident",
            ["This closes a confirmed structural", "gap, verified against the live", "database — not a false positive", "caught slipping through in production."],
            PALETTE["crimson"],
        )
        cards = VGroup(card1, card2).arrange(RIGHT, buff=0.5)
        cards.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.3)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.3)

        divider = Line(LEFT * 3.0, RIGHT * 3.0, color=PALETTE["gold"], stroke_width=2.5)
        divider.next_to(cards, DOWN, buff=0.35)
        closing = fit(T("Full weight. Neither one softened.", color=PALETTE["teal_on_ink"], font_size=22, weight="BOLD"), 11.5)
        closing.next_to(divider, DOWN, buff=0.3)

        self.play(Create(divider), run_time=0.3)
        self.play(FadeIn(closing, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.5+0.5+0.3+0.4 = 2.2s
        # waits above = 1.3+2.3+2.3 = 5.9s; remainder tuned to the measured
        # 28.63s Kokoro length (28.63 - 2.2 - 5.9 = 20.53)
        self.wait(20.53)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: statement card.
# measured audio: 11.95s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "When one gate's rule",
            "changes, every sibling",
            "gate reading a different",
            "field is still checking",
            "something that quietly",
            "stopped being true.",
        ]
        line2 = [
            "A fix that unlocks new alerts",
            "has to carry its safety net",
            "with it.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=28), 11.8) for l in lines
        ]).arrange(DOWN, buff=0.22)
        bottom = VGroup(*[
            # crimson, not gold: gold is this file's PALETTE fill-only color
            # and a direct gold-on-cream text line is a known low-contrast
            # defect in this fellow's sibling reels — crimson is already
            # proven legible as text on "bg" elsewhere in this file.
            fit(T(l, color=PALETTE["crimson"], font_size=25, weight="BOLD"), 11.8) for l in line2
        ]).arrange(DOWN, buff=0.24)

        content = VGroup(top, bottom).arrange(DOWN, buff=0.55).move_to(ORIGIN)
        frame_w = max(content.width + 1.4, 11.8)
        frame_h = max(content.height + 1.1, 6.4)
        frame = panel(width=frame_w, height=frame_h,
                      fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        divider = Line(LEFT * 2.6, RIGHT * 2.6, color=PALETTE["gold"], stroke_width=2.5)
        divider.move_to(np.array(top.get_bottom()) / 2 + np.array(bottom.get_top()) / 2)

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(top, shift=UP * 0.1), run_time=0.6)
        self.wait(1.1)
        self.play(Create(divider), run_time=0.2)
        self.play(FadeIn(bottom, shift=UP * 0.1), run_time=0.6)
        # sum of plays = 0.3+0.6+0.2+0.6 = 1.7s; waits above = 1.1s; remainder
        # tuned to the measured 11.95s Kokoro length (11.95 - 1.7 - 1.1 = 9.15)
        self.wait(9.15)


# --------------------------------------------------------------------------- #
# B08 — SIGN-OFF: @HumanitariansAI, explained with Claude Code, in for Sai
# Pranavi J. Very short beat (1.51s measured) — narration is just
# "Explained with Claude Code."
# measured audio: 1.51s
# --------------------------------------------------------------------------- #
class B08_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=86), 11.6)
        accent = Line(LEFT * 3.6, RIGHT * 3.6, color=PALETTE["gold"], stroke_width=3)
        fixed_line = fit(T("explained with Claude Code", color=PALETTE["ink"], font_size=46), 11.0)
        tagline = fit(T(
            "in for Sai Pranavi J.", color=PALETTE["ink"], font_size=40
        ), 11.0)
        content = VGroup(handle, accent, fixed_line, tagline).arrange(DOWN, buff=0.85).move_to(ORIGIN)

        frame_w = min(content.width + 1.8, 12.4)
        frame_h = min(content.height + 1.1, 7.2)
        frame = panel(width=frame_w, height=frame_h,
                       fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.45)
        # sum of plays = 0.45s; remainder tuned to the measured 1.51s Kokoro length
        self.wait(1.06)
