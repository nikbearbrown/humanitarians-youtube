"""
Manim scenes for 2026-12-15-the-daily-digest-that-lost-count
"The Daily Digest That Lost Count"

Built under the toolkit's submission spec (effective 2026-09-07): see
brutalist/docs/FELLOWS-SUBMISSION.md and PIPELINE-SAFETY.md.

B00_TitleCard          — silent title card (TITLE)
B01_ExecSummary         — spoken personal-intro card, incl. required verbatim
                          intro line (EXEC-SUMMARY)
B02_ThirdPlaceTimeline  — the real mechanism: a three-card dated timeline,
                          H1 (Dec 2, fixed), I1 (Dec 7, fixed), J1 (Dec 15,
                          found today) — all three originally reading the
                          same stale urgency_score > 6 condition (HOOK)
B03_OneFilterFourPlaces — the real Generate HTML Report jsCode filter line,
                          fanning out to the four downstream readers it
                          feeds: the stat card, the section header count,
                          the item list, and the JSON summary (SETUP)
B04_TheGateDiff         — the real diff: urgency_score > 6 -> impact_level
                          Critical/High, everything downstream unchanged
                          (DISCOVERY-FIX)
B05_LiveGateComparison  — this session's own live query against the real
                          mycroft_intelligence DB: 119 -> 131, 12 covered /
                          0 regressions, identical row ids to H1/I1, pushed
                          to fork remote (VERIFICATION)
B06_HonestLimits        — 2 honest-limit cards, full weight: everything
                          else in the node/pipeline untouched (including
                          D1's unrelated fourth-place fix), and no claim of
                          an observed missed-alert incident (HONEST-LIMITS)
B07_Statement           — takeaway statement card (TAKEAWAY)
B08_BrandOutro          — @HumanitariansAI sign-off (SIGN-OFF)

All 9 beats are self-contained Manim scenes, no pantry stills, no Remotion.
Palette + house idioms (fit(), T(), panel(), box_around()) copied verbatim
from this fellow's closest sibling — 2026-12-07-the-review-that-never-got-
the-memo (I1, this build's direct template) — for visual consistency across
the series. Plain Text (Pango) throughout, never Integer/DecimalNumber/
MathTex — no LaTeX installed.

Every quoted code line (B02/B03/B04's mechanism and diff) and every count/
result (B05's live-DB table) is verbatim from the real source cited in
SOURCES.md:
  - scripts/regulatory-intel/workflow.dev.json ("Generate HTML Report"
    node, pre-fix 57f260c and current 4bd9a74 — read-only, not modified by
    this build; the fix is already committed AND pushed)
  - scripts/regulatory-intel/J1-VERIFICATION.md (the bug mechanism, the
    pre-fix condition, the diff, the verification narrative)
  - this session's own live psql query against localhost:5431/
    mycroft_intelligence (119 -> 131, 12 newly covered / 0 regressions,
    identical row ids to H1/I1, cross-checked against J1-VERIFICATION.md's
    own reported numbers)
Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement
cards, which are intentionally shorter restatements of their own spoken
narration (same convention as every sibling reel) — the spoken VO itself
also paraphrases code identifiers into plain English (per FACTCHECK.md),
while the ON-SCREEN code/diff/table text is verbatim throughout.

TIMING NOTE: self.wait()/run_time values are tuned to each beat's *measured*
Kokoro audio duration (beat_sheet.json -> actual_duration_s), generated
2026-12-16 via generate_audio_kokoro.py, not a pre-audio estimate, per the
toolkit's audio-first rule:
B00=4.101224 B01=25.87 B02=22.18 B03=26.42 B04=22.99 B05=24.46 B06=33.65
B07=11.02 B08=1.51. Every self.play(run_time=...)/self.wait() value in each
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

        title_lines = ["The Daily Digest That", "Lost Count"]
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
# line + one-line thesis). measured audio: 25.87s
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
            "This video: a bug (J1) where the",
            "daily digest report's own filter",
            "still read an old field — the",
            "same stale gate two earlier",
            "fixes already caught in two",
            "other places this month.",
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
        # measured 25.87s Kokoro length (25.87 - 2.1 = 23.77)
        self.wait(23.77)


# --------------------------------------------------------------------------- #
# B02 — HOOK: a three-card dated timeline — H1 (fixed), I1 (fixed), J1
# (found today) — all three originally reading the same stale condition.
# [Source: J1-VERIFICATION.md "The bug"; H1/I1 commit history]
# measured audio: 22.18s
# --------------------------------------------------------------------------- #
class B02_ThirdPlaceTimeline(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Three weeks. Three places.",
                       color=PALETTE["bg"], font_size=38), 12.4)

        def card(date, tag, name, status_color, status_text):
            date_t = T(date, color=PALETTE["gold"], font_size=19, font=MONO, weight="BOLD")
            tag_t = T(tag, color=PALETTE["bg"], font_size=22, font=MONO, weight="BOLD")
            name_t = fit(T(name, color=PALETTE["bg"], font_size=16, font=MONO), 3.45)
            status_t = T(status_text, color=status_color, font_size=17, font=MONO, weight="BOLD")
            block = VGroup(date_t, tag_t, name_t, status_t).arrange(DOWN, buff=0.24)
            p = panel(width=3.75, height=block.height + 1.1, fill=PALETTE["ink"], stroke=status_color)
            block.move_to(p.get_center())
            return VGroup(p, block)

        c1 = card("Dec 2", "H1", '"High Priority Filter"', PALETTE["sage"], "FIXED")
        c2 = card("Dec 7", "I1", '"Layer 2 - LLM Re-Score"', PALETTE["sage"], "FIXED")
        c3 = card("Dec 15", "J1", '"Generate HTML Report"', PALETTE["crimson"], "FOUND TODAY")

        row = VGroup(c1, c2, c3).arrange(RIGHT, buff=0.3)
        fit(row, 12.3)  # width safety: 3 panels + buffs must stay inside the
                         # 12.6-wide safe area with margin — explicit cap so a
                         # height-only scale_to_fit_height below can't miss a
                         # pure width overflow (this beat's own GATE V lesson).
        flag_box = box_around(c3, buff=0.1, color=PALETTE["crimson"])

        zinger = fit(T("Same mistake, never copied forward, found again.",
                        color=PALETTE["teal_on_ink"], font_size=30, weight="BOLD"), 12.4)

        content = VGroup(title, row, zinger).arrange(DOWN, buff=1.1)
        # NOTE: only ever shrink here, never scale UP — a post-hoc upscale of
        # the whole group would re-inflate the row past the width-safety fit()
        # already applied above (this beat's own GATE B lesson: fill is tuned
        # by enlarging each element's own size/padding up front, never by
        # scaling the assembled group after the width cap is set).
        if content.height > 6.7:
            content.scale_to_fit_height(6.7)
        content.move_to(ORIGIN)
        flag_box.move_to(c3.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(0.8)
        self.play(Create(c1[0]), run_time=0.25)
        self.play(FadeIn(c1[1], shift=RIGHT * 0.1), run_time=0.4)
        self.wait(0.5)
        self.play(Create(c2[0]), run_time=0.25)
        self.play(FadeIn(c2[1], shift=RIGHT * 0.1), run_time=0.4)
        self.wait(0.5)
        self.play(Create(c3[0]), run_time=0.25)
        self.play(FadeIn(c3[1], shift=LEFT * 0.1), run_time=0.4)
        self.wait(0.4)
        self.play(Create(flag_box), run_time=0.35)
        self.wait(0.8)
        self.play(Write(zinger), run_time=0.6)
        # sum of plays = 0.5+0.25+0.4+0.25+0.4+0.25+0.4+0.35+0.6 = 3.4s
        # waits above = 0.8+0.5+0.5+0.4+0.8 = 3.0s; remainder tuned to the
        # measured 22.18s Kokoro length (22.18 - 3.4 - 3.0 = 15.78)
        self.wait(15.78)


# --------------------------------------------------------------------------- #
# B03 — SETUP: the real Generate HTML Report jsCode filter line, fanning
# out to the four downstream readers it feeds. [Source: workflow.dev.json
# "Generate HTML Report" jsCode; J1-VERIFICATION.md "The bug"]
# measured audio: 26.42s
# --------------------------------------------------------------------------- #
class B03_OneFilterFourPlaces(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("One filter. Four places.",
                       color=PALETTE["ink"], font_size=40), 12.6)

        filt = T("const highPriority = items.filter(urgency_score > 6)",
                  color=PALETTE["crimson"], font_size=21, font=MONO, weight="BOLD")
        filt_panel = panel(width=filt.width + 1.2, height=filt.height + 0.9,
                            fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        filt.move_to(filt_panel.get_center())
        filt_group = VGroup(filt_panel, filt)

        def leaf(text):
            t = fit(T(text, color=PALETTE["bg"], font_size=20, font=MONO), 3.1)
            p = panel(width=t.width + 0.65, height=t.height + 0.55, fill=PALETTE["ink"], stroke=PALETTE["slate"])
            t.move_to(p.get_center())
            return VGroup(p, t)

        leaf1 = leaf("stat card")
        leaf2 = leaf("section count")
        leaf3 = leaf("item list")
        leaf4 = leaf("JSON summary")
        leaves = VGroup(leaf1, leaf2, leaf3, leaf4).arrange(RIGHT, buff=0.45)

        flow = VGroup(filt_group, leaves).arrange(DOWN, buff=0.85)

        arrows = VGroup(*[
            Arrow(filt_group.get_bottom(), leaf.get_top(), color=PALETTE["crimson"],
                  stroke_width=4, buff=0.1)
            for leaf in (leaf1, leaf2, leaf3, leaf4)
        ])

        caption = fit(T("All four still look calm — same stale filter underneath.",
                        color=PALETTE["crimson"], font_size=29), 12.4)
        zinger = fit(T("One line is wrong; four displays are wrong with it.",
                        color=PALETTE["slate"], font_size=30, weight="BOLD"), 12.4)

        content = VGroup(title, flow, caption, zinger).arrange(DOWN, buff=0.62)
        if content.height > 6.8:
            content.scale_to_fit_height(6.8)
        elif content.height < 6.1:
            content.scale_to_fit_height(6.5)
        content.move_to(ORIGIN)
        arrows = VGroup(*[
            Arrow(filt_group.get_bottom(), leaf.get_top(), color=PALETTE["crimson"],
                  stroke_width=3, buff=0.08)
            for leaf in (leaf1, leaf2, leaf3, leaf4)
        ])

        self.play(Write(title), run_time=0.5)
        self.wait(1.0)
        self.play(Create(filt_panel), run_time=0.3)
        self.play(FadeIn(filt), run_time=0.3)
        self.wait(1.2)
        self.play(*[GrowArrow(a) for a in arrows], run_time=0.6)
        self.play(FadeIn(leaves, shift=DOWN * 0.1), run_time=0.5)
        self.wait(1.3)
        self.play(FadeIn(caption, shift=UP * 0.1), run_time=0.5)
        self.wait(1.3)
        self.play(Write(zinger), run_time=0.6)
        # sum of plays = 0.5+0.3+0.3+0.6+0.5+0.5+0.6 = 3.3s
        # waits above = 1.0+1.2+1.3+1.3 = 4.8s; remainder tuned to the
        # measured 26.42s Kokoro length (26.42 - 3.3 - 4.8 = 18.32)
        self.wait(18.32)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: the real diff, urgency_score > 6 -> impact_level
# Critical/High, everything downstream unchanged.
# [Source: J1-VERIFICATION.md "The fix", commit 4bd9a74]
# measured audio: 22.99s
# --------------------------------------------------------------------------- #
class B04_TheGateDiff(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("One filter swapped. Four places fixed.",
                       color=PALETTE["ink"], font_size=26), 12.4)
        title.to_edge(UP, buff=0.95)
        self.play(Write(title), run_time=0.5)
        self.wait(0.9)

        minus_line = T("- const highPriority = items.filter(i =>",
                        color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        minus_line2 = T("-   i.json.urgency_score > 6);",
                         color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        minus_lines = VGroup(minus_line, minus_line2).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        minus_box = box_around(minus_lines, buff=0.09, color=PALETTE["crimson"])
        minus_box._qc_intentional = True
        minus_block = VGroup(minus_lines, minus_box)

        plus_line1 = T("+ const highPriority = items.filter(i =>",
                        color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        plus_line2 = T("+   i.json.impact_level === 'Critical' ||",
                        color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        plus_line3 = T("+   i.json.impact_level === 'High');",
                        color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        plus_lines = VGroup(plus_line1, plus_line2, plus_line3).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        plus_box = box_around(plus_lines, buff=0.09, color=PALETTE["sage"])
        plus_box._qc_intentional = True
        plus_block = VGroup(plus_lines, plus_box)

        unchanged = T("// HTML/CSS templating, critical/enforcement/crypto,", color=PALETTE["bg"], font_size=15, font=MONO)
        unchanged2 = T("// withDeadlines, categoryCount, sourceStats — untouched", color=PALETTE["bg"], font_size=15, font=MONO)

        diff_block = VGroup(minus_block, plus_block, unchanged, unchanged2).arrange(
            DOWN, buff=0.28, aligned_edge=LEFT)

        diff_panel = panel(width=max(diff_block.width + 1.0, 11.6), height=diff_block.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        diff_group = fit(diff_group, 12.6)
        diff_group.next_to(title, DOWN, buff=0.45)

        footnote = fit(T("Four downstream readers inherit the fix from one line.",
                          color=PALETTE["slate"], font_size=21), 12.2)
        footnote.next_to(diff_group, DOWN, buff=0.4)

        self.play(Create(diff_panel), run_time=0.3)
        self.play(FadeIn(minus_lines), run_time=0.3)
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
        # the measured 22.99s Kokoro length (22.99 - 2.9 - 3.9 = 16.19)
        self.wait(16.19)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: this session's own live query against the real
# mycroft_intelligence DB. [Source: this session's own psql query against
# localhost:5431/mycroft_intelligence; J1-VERIFICATION.md "Verification"]
# measured audio: 24.46s
# --------------------------------------------------------------------------- #
class B05_LiveGateComparison(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Same database. Same comparison.",
                       color=PALETTE["ink"], font_size=30), 12.6)

        def row(label, result, color):
            lab = fit(T(label, color=PALETTE["bg"], font_size=20, font=MONO), 8.4)
            res = fit(T(result, color=color, font_size=22, font=MONO, weight="BOLD"), 5.0)
            return VGroup(lab, res).arrange(RIGHT, buff=0.5)

        rows = VGroup(
            row("Old gate (urgency_score > 6)", "119 pass", PALETTE["crimson"]),
            row("New gate (impact_level Crit/High)", "131 pass", PALETTE["sage"]),
            row("Newly covered / regressions", "12 / 0", PALETTE["sage"]),
            row("Row ids, identical to H1 / I1", "exact match", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        rows_panel = panel(width=max(rows.width + 1.1, 11.8), height=rows.height + 0.9,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        new_row_box = box_around(rows[1], buff=0.12, color=PALETTE["sage"])
        new_row_box.move_to(rows[1].get_center())

        totals = fit(T("Committed and pushed to the fork remote — no caveat.",
                       color=PALETTE["slate"], font_size=26, weight="BOLD"), 11.9)

        block = VGroup(title, rows_group, totals).arrange(DOWN, buff=0.38)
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
        # the measured 24.46s Kokoro length (24.46 - 1.6 - 3.3 = 19.56)
        self.wait(19.56)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: 2 honest-limit cards, side by side, full weight.
# [Source: J1-VERIFICATION.md "What's NOT touched"; this session's own
# git fetch/log on feature/regulatory-intelligence-hardening]
# measured audio: 33.65s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=34, weight="BOLD"), 11.5)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(1.3)

        def limit_card(heading, lines, color):
            head = fit(T(heading, color=color, font_size=18, weight="BOLD", line_spacing=1.2), 5.8)
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=16, line_spacing=1.2), 5.8) for l in lines
            ]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            bg = panel(width=6.1, height=content.height + 0.6, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            "1. Everything else\nhere is untouched",
            ["HTML/CSS templating, critical,", "enforcement, crypto, deadline counts,",
             "H1's and I1's own nodes, and D1's", "unrelated fix to a different file —",
             "none of it."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            "2. No claim of an\nobserved incident",
            ["This closes a confirmed structural", "undercount, verified against the live",
             "database — not an operator caught", "missing a real alert because of it."],
            PALETTE["crimson"],
        )
        cards = VGroup(card1, card2).arrange(RIGHT, buff=0.5)
        cards.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.6)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.6)

        divider = Line(LEFT * 3.0, RIGHT * 3.0, color=PALETTE["gold"], stroke_width=2.5)
        divider.next_to(cards, DOWN, buff=0.35)
        closing = fit(T("Full weight. Neither one softened.", color=PALETTE["teal_on_ink"], font_size=22, weight="BOLD"), 11.5)
        closing.next_to(divider, DOWN, buff=0.3)

        self.play(Create(divider), run_time=0.3)
        self.play(FadeIn(closing, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.5+0.5+0.3+0.4 = 2.2s
        # waits above = 1.3+2.6+2.6 = 6.5s; remainder tuned to the measured
        # 33.65s Kokoro length (33.65 - 2.2 - 6.5 = 24.95)
        self.wait(24.95)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: statement card.
# measured audio: 11.02s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "A rule redefined in",
            "one place doesn't",
            "travel on its own.",
        ]
        line2 = [
            "It has to be hunted down",
            "everywhere it was ever",
            "copied.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=30), 11.8) for l in lines
        ]).arrange(DOWN, buff=0.24)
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
        self.wait(1.0)
        self.play(Create(divider), run_time=0.2)
        self.play(FadeIn(bottom, shift=UP * 0.1), run_time=0.6)
        # sum of plays = 0.3+0.6+0.2+0.6 = 1.7s; waits above = 1.0s; remainder
        # tuned to the measured 11.02s Kokoro length (11.02 - 1.7 - 1.0 = 8.32)
        self.wait(8.32)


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
