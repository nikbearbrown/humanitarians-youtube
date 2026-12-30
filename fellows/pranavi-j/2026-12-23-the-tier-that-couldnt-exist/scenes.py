"""
Manim scenes for 2026-12-23-the-tier-that-couldnt-exist
"The Tier That Couldn't Exist"

Built under the toolkit's submission spec (effective 2026-09-07): see
brutalist/docs/FELLOWS-SUBMISSION.md and PIPELINE-SAFETY.md.

B00_TitleCard           — silent title card (TITLE)
B01_ExecSummary         — spoken personal-intro card, incl. required verbatim
                          intro line (EXEC-SUMMARY)
B02_TheImpossibleZero   — the real mechanism's effect: the live impact_level
                          distribution (33/98/280/0 of 411) — 0 Low called out
                          as structurally impossible, not merely rare (HOOK)
B03_FloorMeetsThreshold — the real calculateBasicUrgency baseline-score line
                          and the real determineImpactLevel Medium-threshold
                          line, collapsed onto the same number, 5 (SETUP)
B04_OneCharacterFix     — the real diff: Medium threshold >= 5 -> >= 6,
                          High/Critical thresholds and OR-conditions
                          unchanged beneath it (DISCOVERY-FIX)
B05_CleanPartition      — this session's own live query against the real
                          mycroft_intelligence DB: 234 Medium->Low / 6 stays
                          elevated / 171 unaffected = 411, pushed to fork
                          remote (VERIFICATION)
B06_HonestLimits        — 2 honest-limit cards, full weight: everything
                          downstream of impact_level untouched, and the
                          separate keyword-list asymmetry flagged but not
                          fixed here (HONEST-LIMITS)
B07_Statement           — takeaway statement card (TAKEAWAY)
B08_BrandOutro          — @HumanitariansAI sign-off (SIGN-OFF)

All 9 beats are self-contained Manim scenes, no pantry stills, no Remotion.
Palette + house idioms (fit(), T(), panel(), box_around()) copied verbatim
from this fellow's closest sibling — 2026-12-15-the-daily-digest-that-lost-
count (J1, this build's direct template) — for visual consistency across
the series. Plain Text (Pango) throughout, never Integer/DecimalNumber/
MathTex — no LaTeX installed.

Every quoted code line (B03/B04's mechanism and diff) and every count/result
(B02's live distribution, B05's live-DB partition table) is verbatim from the
real source cited in SOURCES.md:
  - scripts/regulatory-intel/workflow.dev.json ("Keyword Analysis & Urgency
    Scoring" node, pre-fix 4bd9a74-parent state and current 68f7c2f —
    read-only, not modified by this build; the fix is already committed AND
    pushed)
  - scripts/regulatory-intel/K1-VERIFICATION.md (the bug mechanism, the
    pre-fix condition, the diff, the verification narrative)
  - this session's own live psql queries against localhost:5431/
    mycroft_intelligence (33/98/280/0 of 411; 234/6/171 partition,
    cross-checked against K1-VERIFICATION.md's own reported numbers)
Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement
cards, which are intentionally shorter restatements of their own spoken
narration (same convention as every sibling reel) — the spoken VO itself
also paraphrases code identifiers into plain English (per FACTCHECK.md),
while the ON-SCREEN code/diff/table text is verbatim throughout.

TIMING NOTE: self.wait()/run_time values are tuned to each beat's *measured*
Kokoro audio duration (beat_sheet.json -> actual_duration_s), generated
2026-12-23 via generate_audio_kokoro.py, not a pre-audio estimate, per the
toolkit's audio-first rule:
B00=4.101224 B01=21.43 B02=17.40 B03=26.11 B04=23.47 B05=34.03 B06=40.87
B07=11.11 B08=1.51. Every self.play(run_time=...)/self.wait() value in each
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

        title_lines = ["The Tier That", "Couldn't Exist"]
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
# line + one-line thesis). measured audio: 21.43s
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
            "This video: a bug (K1) where the",
            "severity scorer's own baseline",
            "score equaled its Medium",
            "threshold — making the Low tier",
            "mathematically unreachable.",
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
        # measured 21.43s Kokoro length (21.43 - 2.1 = 19.33)
        self.wait(19.33)


# --------------------------------------------------------------------------- #
# B02 — HOOK: the live impact_level distribution (33/98/280/0 of 411) — 0 Low
# called out as structurally impossible, not merely rare.
# [Source: K1-VERIFICATION.md "The bug"; this session's own live psql query]
# measured audio: 17.40s
# --------------------------------------------------------------------------- #
class B02_TheImpossibleZero(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Four tiers. One was never reachable.",
                       color=PALETTE["bg"], font_size=30), 12.4)

        def tier(name, count, color, flag=False):
            name_t = T(name, color=PALETTE["bg"], font_size=20, font=MONO, weight="BOLD")
            count_t = T(str(count), color=color, font_size=44, font=MONO, weight="BOLD")
            block = VGroup(name_t, count_t).arrange(DOWN, buff=0.28)
            p = panel(width=2.65, height=block.height + 0.9, fill=PALETTE["ink"], stroke=color)
            block.move_to(p.get_center())
            group = VGroup(p, block)
            if flag:
                group._qc_flag = True
            return group

        t1 = tier("CRITICAL", 33, PALETTE["sage"])
        t2 = tier("HIGH", 98, PALETTE["sage"])
        t3 = tier("MEDIUM", 280, PALETTE["sage"])
        t4 = tier("LOW", 0, PALETTE["crimson"], flag=True)

        row = VGroup(t1, t2, t3, t4).arrange(RIGHT, buff=0.35)
        fit(row, 12.3)  # width safety: 4 panels + buffs must stay inside the
                         # 12.6-wide safe area with margin (this beat's own
                         # GATE V lesson, proactively applied here).
        flag_box = box_around(t4, buff=0.1, color=PALETTE["crimson"])

        total_t = fit(T("411 rows, live.", color=PALETTE["gold"], font_size=22), 11.0)

        zinger = fit(T("Not rare. Impossible.",
                        color=PALETTE["crimson"], font_size=34, weight="BOLD"), 12.4)

        content = VGroup(title, row, total_t, zinger).arrange(DOWN, buff=0.55)
        if content.height > 6.7:
            content.scale_to_fit_height(6.7)
        content.move_to(ORIGIN)
        flag_box.move_to(t4.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(0.6)
        self.play(Create(t1[0]), FadeIn(t1[1]), run_time=0.35)
        self.play(Create(t2[0]), FadeIn(t2[1]), run_time=0.35)
        self.play(Create(t3[0]), FadeIn(t3[1]), run_time=0.35)
        self.wait(0.3)
        self.play(Create(t4[0]), FadeIn(t4[1]), run_time=0.35)
        self.play(Create(flag_box), run_time=0.3)
        self.wait(0.4)
        self.play(FadeIn(total_t, shift=UP * 0.1), run_time=0.4)
        self.wait(0.5)
        self.play(Write(zinger), run_time=0.6)
        # sum of plays = 0.5+0.35*4+0.3+0.4+0.6 = 3.2s
        # waits above = 0.6+0.3+0.4+0.5 = 1.8s; remainder tuned to the
        # measured 17.40s Kokoro length (17.40 - 3.2 - 1.8 = 12.40)
        self.wait(12.40)


# --------------------------------------------------------------------------- #
# B03 — SETUP: the real calculateBasicUrgency baseline-score line and the
# real determineImpactLevel Medium-threshold line, collapsed onto the same
# number. [Source: workflow.dev.json "Keyword Analysis & Urgency Scoring"
# jsCode; K1-VERIFICATION.md "The bug"]
# measured audio: 26.11s
# --------------------------------------------------------------------------- #
class B03_FloorMeetsThreshold(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("The floor and the threshold are the same number.",
                       color=PALETTE["ink"], font_size=32), 12.8)

        line1 = T("let score = 5; // baseline", color=PALETTE["slate"], font_size=25, font=MONO, weight="BOLD")
        line1_panel = panel(width=line1.width + 1.2, height=line1.height + 0.85,
                             fill=PALETTE["ink"], stroke=PALETTE["slate"])
        line1.move_to(line1_panel.get_center())
        block1 = VGroup(line1_panel, line1)
        cap1 = fit(T("calculateBasicUrgency() — only ever adds, never subtracts",
                      color=PALETTE["slate"], font_size=21), 12.0)

        line2 = T("if (urgencyScore >= 5) return 'Medium';", color=PALETTE["crimson"], font_size=25, font=MONO, weight="BOLD")
        line2_panel = panel(width=line2.width + 1.2, height=line2.height + 0.85,
                             fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        line2.move_to(line2_panel.get_center())
        block2 = VGroup(line2_panel, line2)
        cap2 = fit(T("determineImpactLevel() — the Medium bucket's own threshold",
                      color=PALETTE["crimson"], font_size=21), 12.0)

        five_a = T("5", color=PALETTE["gold"], font_size=38, font=MONO, weight="BOLD")
        five_b = T("5", color=PALETTE["gold"], font_size=38, font=MONO, weight="BOLD")
        equals = T("=", color=PALETTE["bg"], font_size=32, font=MONO, weight="BOLD")
        collapse_row = VGroup(five_a, equals, five_b).arrange(RIGHT, buff=0.4)
        collapse_panel = panel(width=collapse_row.width + 1.3, height=collapse_row.height + 0.75,
                                fill=PALETTE["ink"], stroke=PALETTE["gold"])
        collapse_row.move_to(collapse_panel.get_center())
        collapse_group = VGroup(collapse_panel, collapse_row)

        zinger = fit(T("Zero-signal items are already at the qualifying score.",
                        color=PALETTE["slate"], font_size=29, weight="BOLD"), 12.5)

        content = VGroup(title, block1, cap1, block2, cap2, collapse_group, zinger).arrange(
            DOWN, buff=0.4)
        if content.height > 6.6:
            content.scale_to_fit_height(6.6)
        content.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(0.8)
        self.play(Create(line1_panel), run_time=0.3)
        self.play(FadeIn(line1), run_time=0.3)
        self.play(FadeIn(cap1, shift=UP * 0.05), run_time=0.4)
        self.wait(1.0)
        self.play(Create(line2_panel), run_time=0.3)
        self.play(FadeIn(line2), run_time=0.3)
        self.play(FadeIn(cap2, shift=UP * 0.05), run_time=0.4)
        self.wait(1.0)
        self.play(Create(collapse_panel), run_time=0.3)
        self.play(FadeIn(five_a), FadeIn(equals), FadeIn(five_b), run_time=0.5)
        self.wait(1.3)
        self.play(Write(zinger), run_time=0.6)
        # sum of plays = 0.5+0.3+0.3+0.4+0.3+0.3+0.4+0.3+0.5+0.6 = 3.9s
        # waits above = 0.8+1.0+1.0+1.3 = 4.1s; remainder tuned to the
        # measured 26.11s Kokoro length (26.11 - 3.9 - 4.1 = 18.11)
        self.wait(18.11)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: the real diff, Medium threshold >= 5 -> >= 6,
# High/Critical thresholds and OR-conditions unchanged beneath it.
# [Source: K1-VERIFICATION.md "The fix", commit 68f7c2f]
# measured audio: 23.47s
# --------------------------------------------------------------------------- #
class B04_OneCharacterFix(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("One character. One tier, finally reachable.",
                       color=PALETTE["ink"], font_size=25), 12.4)
        title.to_edge(UP, buff=0.95)
        self.play(Write(title), run_time=0.5)
        self.wait(0.9)

        unchanged_top1 = T("  if (urgencyScore >= 9 || isFraud) return 'Critical';",
                            color=PALETTE["bg"], font_size=15, font=MONO)
        unchanged_top2 = T("  if (urgencyScore >= 7 || isEnforcement) return 'High';",
                            color=PALETTE["bg"], font_size=15, font=MONO)

        minus_line = T("- if (urgencyScore >= 5) return 'Medium';",
                        color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        minus_box = box_around(minus_line, buff=0.09, color=PALETTE["crimson"])
        minus_box._qc_intentional = True
        minus_block = VGroup(minus_line, minus_box)

        plus_line = T("+ if (urgencyScore >= 6) return 'Medium';",
                       color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        plus_box = box_around(plus_line, buff=0.09, color=PALETTE["sage"])
        plus_box._qc_intentional = True
        plus_block = VGroup(plus_line, plus_box)

        unchanged_bottom = T("  return 'Low';", color=PALETTE["bg"], font_size=15, font=MONO)

        diff_block = VGroup(unchanged_top1, unchanged_top2, minus_block, plus_block,
                             unchanged_bottom).arrange(DOWN, buff=0.26, aligned_edge=LEFT)

        diff_panel = panel(width=max(diff_block.width + 1.0, 11.6), height=diff_block.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        diff_group = fit(diff_group, 12.6)
        diff_group.next_to(title, DOWN, buff=0.45)

        footnote = fit(T("High, Critical, and the enforcement/fraud OR-conditions don't move.",
                          color=PALETTE["slate"], font_size=20), 12.2)
        footnote.next_to(diff_group, DOWN, buff=0.4)

        self.play(Create(diff_panel), run_time=0.3)
        self.play(FadeIn(unchanged_top1), FadeIn(unchanged_top2), run_time=0.4)
        self.wait(0.8)
        self.play(FadeIn(minus_line), run_time=0.3)
        self.play(Create(minus_box), run_time=0.3)
        self.wait(1.0)
        self.play(FadeIn(plus_line), run_time=0.3)
        self.play(Create(plus_box), run_time=0.3)
        self.wait(1.0)
        self.play(FadeIn(unchanged_bottom), run_time=0.3)
        self.wait(0.8)
        self.play(FadeIn(footnote, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.3+0.4+0.3+0.3+0.3+0.3+0.3+0.4 = 3.1s
        # waits above = 0.9+0.8+1.0+1.0+0.8 = 4.5s; remainder tuned to
        # the measured 23.47s Kokoro length (23.47 - 3.1 - 4.5 = 15.87)
        self.wait(15.87)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: this session's own live query against the real
# mycroft_intelligence DB. [Source: this session's own psql query against
# localhost:5431/mycroft_intelligence; K1-VERIFICATION.md "Verification"]
# measured audio: 34.03s
# --------------------------------------------------------------------------- #
class B05_CleanPartition(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Checked live. A clean partition.",
                       color=PALETTE["ink"], font_size=36), 12.8)

        def row(label, result, color):
            lab = fit(T(label, color=PALETTE["bg"], font_size=23, font=MONO), 8.8)
            res = fit(T(result, color=color, font_size=26, font=MONO, weight="BOLD"), 5.0)
            return VGroup(lab, res).arrange(RIGHT, buff=0.55)

        rows = VGroup(
            row("Medium -> Low (no real signal)", "234 rows", PALETTE["crimson"]),
            row("Stays elevated (OR-conditions)", "6 rows", PALETTE["sage"]),
            row("Unaffected (score >= 6 already)", "171 rows", PALETTE["sage"]),
            row("Total, all accounted for", "411 rows", PALETTE["gold"]),
        ).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        rows_panel = panel(width=max(rows.width + 1.3, 12.0), height=rows.height + 1.1,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        total_box = box_around(rows[3], buff=0.14, color=PALETTE["gold"])
        total_box.move_to(rows[3].get_center())

        totals = fit(T("Committed and pushed to the fork remote — no caveat.",
                       color=PALETTE["slate"], font_size=28, weight="BOLD"), 12.3)

        block = VGroup(title, rows_group, totals).arrange(DOWN, buff=0.48)
        if block.height > 6.6:
            block.scale_to_fit_height(6.6)
        block.move_to(ORIGIN)
        total_box.move_to(rows[3].get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.0)
        self.play(FadeIn(rows_group, shift=UP * 0.1), run_time=0.4)
        self.wait(1.3)
        self.play(Create(total_box), run_time=0.3)
        self.wait(1.2)
        self.play(FadeIn(totals, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.4+0.3+0.4 = 1.6s
        # waits above = 1.0+1.3+1.2 = 3.5s; remainder tuned to
        # the measured 34.03s Kokoro length (34.03 - 1.6 - 3.5 = 28.93)
        self.wait(28.93)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: 2 honest-limit cards, side by side, full weight.
# [Source: K1-VERIFICATION.md "What's NOT touched"; this session's own
# git fetch/log on feature/regulatory-intelligence-hardening]
# measured audio: 40.87s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=34, weight="BOLD"), 11.5)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(1.3)

        def limit_card(heading, lines, color):
            head = fit(T(heading, color=color, font_size=17, weight="BOLD", line_spacing=1.2), 5.8)
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=15, line_spacing=1.2), 5.8) for l in lines
            ]).arrange(DOWN, buff=0.13, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
            bg = panel(width=6.1, height=content.height + 0.6, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            "1. Everything downstream\nof impact_level",
            ["calculateBasicUrgency's own scoring,", "the High/Critical thresholds and their",
             "OR-conditions, the alert filter, the", "re-score layer, the email + HTML", "report, the dashboard's stats endpoint —",
             "all untouched. They already read", "impact_level correctly; this only fixes", "what it's allowed to say."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            "2. A separate asymmetry,\nnot fixed here",
            ["Scoring's own keyword lists are", "narrower than the broader lists used",
             "for the enforcement/fraud flags", "themselves — a real inconsistency,",
             "noticed but out of today's scope."],
            PALETTE["crimson"],
        )
        cards = VGroup(card1, card2).arrange(RIGHT, buff=0.5)
        cards.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.8)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.8)

        divider = Line(LEFT * 3.0, RIGHT * 3.0, color=PALETTE["gold"], stroke_width=2.5)
        divider.next_to(cards, DOWN, buff=0.35)
        closing = fit(T("Full weight. Neither one softened.", color=PALETTE["teal_on_ink"], font_size=22, weight="BOLD"), 11.5)
        closing.next_to(divider, DOWN, buff=0.3)

        self.play(Create(divider), run_time=0.3)
        self.play(FadeIn(closing, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.5+0.5+0.3+0.4 = 2.2s
        # waits above = 1.3+2.8+2.8 = 6.9s; remainder tuned to the measured
        # 40.87s Kokoro length (40.87 - 2.2 - 6.9 = 31.77)
        self.wait(31.77)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: statement card.
# measured audio: 11.11s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "A tier that's defined",
            "but can never be",
            "assigned is still broken.",
        ]
        line2 = [
            "A floor and a threshold",
            "sharing one number by",
            "coincidence is still a bug.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=28), 11.8) for l in lines
        ]).arrange(DOWN, buff=0.24)
        bottom = VGroup(*[
            # crimson, not gold: gold is this file's PALETTE fill-only color
            # and a direct gold-on-cream text line is a known low-contrast
            # defect in this fellow's sibling reels — crimson is already
            # proven legible as text on "bg" elsewhere in this file.
            fit(T(l, color=PALETTE["crimson"], font_size=24, weight="BOLD"), 11.8) for l in line2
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
        self.wait(1.0)
        self.play(Create(divider), run_time=0.2)
        self.play(FadeIn(bottom, shift=UP * 0.1), run_time=0.6)
        # sum of plays = 0.3+0.6+0.2+0.6 = 1.7s; waits above = 1.0s; remainder
        # tuned to the measured 11.11s Kokoro length (11.11 - 1.7 - 1.0 = 8.41)
        self.wait(8.41)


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
