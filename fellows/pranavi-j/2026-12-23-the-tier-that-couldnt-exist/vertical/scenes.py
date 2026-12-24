"""
Manim scenes — 9:16 PORTRAIT VERTICAL COMPANION derived from
2026-12-23-the-tier-that-couldnt-exist

Built via `./art vertical` (runtime/scripts/shorts.py --vertical), the
full-length portrait companion command — NOT a Shorts-style cut: no beats
dropped, no duration cap, no rewritten outro, no added endcard (see
brutalist/docs/PIPELINE-SAFETY.md, "Isolated portrait companions and
Shorts"). All 9 parent beats are kept; every mp3 is reused byte-for-byte
from the parent's mp3/ folder (see vertical/beat_sheet.json, written by
shorts.py). Every beat here is a Manim GRAPHIC beat, so THE REFORMAT RULE's
auto center-cut never applies (generated graphics are never cropped) — each
class below is a genuine portrait RE-LAYOUT of the parent ../scenes.py
composition, authored by hand for a 2160x3840 canvas, not a mechanical crop.

PORTRAIT GEOMETRY: Manim keeps frame_height fixed at 8 regardless of aspect
(so the parent file's y-axis safe/hard bounds carry over broadly unchanged;
only frame_width shrinks). What changes is frame_width: ~4.5 instead of
14.222 — a hard edge of only +/-2.25 and a safe half-width of ~1.95 (vs the
parent's +/-6.3). MAX_W = 3.6 is this file's general content-width budget
(leaves ~0.15 margin on each side). Every multi-element row in the parent
(B02's 4-tier row, B03's two-line-collapse, B06's 2-card row) is
re-composed here as a single vertical chain / stacked column instead —
matching this fellow's sibling reels' own portrait-redesign convention.

This file proactively applies every systemic portrait fix this fellow's
sibling reels' vertical builds already documented finding the hard way (see
the J1 reel's own FRICTIONAL.md), rather than re-discovering them beat by
beat:
  - CRITICAL PORTRAIT FIX (see below): config.frame_width/frame_height
    explicitly patched BEFORE any coordinate math in this file — this is
    the single most recurring toolkit bug (a comment alone is not a fix).
    Verified actually applied at runtime this build (printed
    config.frame_width before trusting it — see FRICTIONAL.md).
  - buff >= 0.68 floor for any 2-line title.to_edge(UP) in portrait; this
    file avoids to_edge(UP) entirely in favor of a single centered VGroup
    per beat, per the lesson below (except B04, which anchors its title
    with the proven 0.95 top buff from the landscape sibling's own fix).
  - a height cap (scale_to_fit_height) on any multi-panel vertical stack,
    using the real portrait title-safe budget (+/-3.4y, 6.8 total; NOT the
    8.0 frame hard-edge) so there's always room below it for a following
    caption, PLUS an explicit fit(group, MAX_W) width-safety call on the
    single widest element in any beat (the landscape sibling's B02 lesson:
    a height cap alone does not catch a panel that grows too WIDE after a
    font-size fix).
  - generous internal buffs/padding and enlarged type on every beat, so
    real content fills 60-80% of the safe area (canvas-fill requirement) --
    never an invisible spacer used only to pass a metric.
  - the whole visible block (title through closing caption) built as one
    centered VGroup rather than top-anchored, avoiding the sibling reels'
    own documented underfill/edge-bleed defect before ever rendering this
    aspect.

Beat-by-beat redesign notes:
  B00 TitleCard             — unchanged 2-line title, narrowed.
  B01 ExecSummary            — badge stacked above name/role; summary
                                re-wrapped across narrower lines.
  B02 TheImpossibleZero      — parent's 4-tile row -> stacked column
                                (Critical, High, Medium, Low, flag on Low).
  B03 FloorMeetsThreshold    — parent's two labeled code lines -> stacked
                                column, same collapsed-5=5 panel below.
  B04 OneCharacterFix        — parent's diff block -> narrower, same
                                single-column shape, height- AND
                                width-capped (see CRITICAL PORTRAIT FIX note).
  B05 CleanPartition         — parent's rows-table panel -> narrower
                                stacked-rows panel, same real numbers.
  B06 HonestLimits           — parent's 2-card side-by-side -> stacked
                                column.
  B07 Statement              — unchanged composition; narrower, re-wrapped.
  B08 BrandOutro             — unchanged composition; widths trimmed.

Palette/MONO/fit()/T()/panel()/box_around() are copied verbatim from
../scenes.py for visual continuity. See ../scenes.py for the full beat-by-
beat build history (timing derivations, source citations) — nothing about
WHAT is said or WHEN changes here, only how it is laid out for the narrow
canvas. TIMING: identical measured Kokoro durations as the parent (same
mp3/ files, reused byte-for-byte): B00=4.101224 B01=21.43 B02=17.40
B03=26.11 B04=23.47 B05=34.03 B06=40.87 B07=11.11 B08=1.51.
"""

from manim import *
import numpy as np

# CRITICAL PORTRAIT FIX: manim's CLI only derives frame_width from the pixel
# aspect ratio ONCE, inside ManimConfig.digest_parser() at startup — BEFORE
# the -r/--resolution CLI flag is applied (that happens later, in
# digest_args(), via plain pixel_width/pixel_height property setters that do
# NOT recompute frame_width). So a bare `manim -r 2160,3840 scenes.py B00`
# (exactly what runtime/scripts/run.sh invokes) leaves frame_width at the
# 16:9 DEFAULT (14.222...) even though the render is portrait — every
# coordinate in this file is designed against a 4.5-wide frame, so without
# this fix everything would render ~3.2x too small and clustered dead-center.
# This is the single most recurring toolkit bug across prior weeks' builds
# (a docstring/comment alone, with no actual code, does nothing) — verified
# by printing config.frame_width during this session's build before trusting
# it (see FRICTIONAL.md/BUILD-LOG.md).
if config.pixel_height > config.pixel_width:
    config.frame_height = 8.0
    config.frame_width = config.frame_height * config.pixel_width / config.pixel_height

PALETTE = {
    "bg":     "#F3EBDD",
    "ink":    "#2F2A26",
    "teal":   "#1F4E5F",
    "teal_on_ink": "#5FB8CC",
    "crimson": "#E4572E",
    "slate":  "#29335C",
    "gold":   "#F3A712",
    "sage":   "#A8C686",
}

MONO = "Courier New"

MAX_W = 3.6   # general portrait content-width budget (safe half-width 1.95)


def fit(mob, max_w=MAX_W):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


SAFE_TEXT_BASE = 48

def T(text, font_size=48, **kwargs):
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


def box_around(mob, buff=0.1, color=None):
    r = Rectangle(
        width=mob.width + 2 * buff, height=mob.height + 2 * buff,
        stroke_color=color or PALETTE["gold"], stroke_width=3, fill_opacity=0,
    )
    r.move_to(mob.get_center())
    return r


# --------------------------------------------------------------------------- #
# B00 — TITLE: silent opening card. measured (silent) duration: 4.101224s.
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["The Tier That", "Couldn't", "Exist"]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=32, weight="BOLD")) for l in title_lines
        ]).arrange(DOWN, buff=0.22)

        top_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=3)
        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=26))

        VGroup(top_rule, title, bottom_rule, handle).arrange(DOWN, buff=0.5).move_to(ORIGIN)

        frame = panel(width=3.9, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.6)
        self.play(Create(bottom_rule), FadeIn(handle, shift=UP * 0.1), run_time=0.4)
        self.wait(2.501224)


# --------------------------------------------------------------------------- #
# B01 — EXEC-SUMMARY: badge stacked above name/role; summary re-wrapped.
# measured audio: 21.43s
# --------------------------------------------------------------------------- #
class B01_ExecSummary(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        top_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=3)

        badge = Circle(radius=0.5, color=PALETTE["teal"], fill_color=PALETTE["teal"],
                        fill_opacity=0.15, stroke_width=3)
        initials = T("SPJ", color=PALETTE["teal"], font_size=26, font=MONO, weight="BOLD")
        initials.move_to(badge.get_center())
        badge_group = VGroup(badge, initials)

        name = fit(T("Sai Pranavi J.", color=PALETTE["ink"], font_size=34, weight="BOLD"))
        role = fit(T("Humanitarians AI Fellow", color=PALETTE["slate"], font_size=18))
        name_block = VGroup(badge_group, name, role).arrange(DOWN, buff=0.18)

        summary_lines = [
            "This video: a bug",
            "(K1) where the",
            "severity scorer's",
            "own baseline score",
            "equaled its Medium",
            "threshold — making",
            "the Low tier",
            "mathematically",
            "unreachable.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=18)) for l in summary_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(top_rule, name_block, summary, bottom_rule).arrange(DOWN, buff=0.3)
        if block.height > 6.5:
            block.scale_to_fit_height(6.5)
        block.move_to(ORIGIN)

        frame = panel(width=3.9, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(VGroup(name, role), shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        # sum of plays = 2.1s; remainder tuned to the measured 21.43s Kokoro
        # length (21.43 - 2.1 = 19.33)
        self.wait(19.33)


# --------------------------------------------------------------------------- #
# B02 — HOOK: parent's 4-tile row -> stacked column.
# measured audio: 17.40s
# --------------------------------------------------------------------------- #
class B02_TheImpossibleZero(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title_lines = ["Four tiers.", "One unreachable."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["bg"], font_size=22)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        def tier(name, count, color, flag=False):
            name_t = T(name, color=PALETTE["bg"], font_size=16, font=MONO, weight="BOLD")
            count_t = T(str(count), color=color, font_size=28, font=MONO, weight="BOLD")
            row = VGroup(name_t, count_t).arrange(RIGHT, buff=0.3)
            p = panel(width=max(row.width + 0.5, 3.2), height=row.height + 0.35,
                      fill=PALETTE["ink"], stroke=color)
            row.move_to(p.get_center())
            group = VGroup(p, row)
            fit(group, MAX_W)
            return group

        t1 = tier("CRITICAL", 33, PALETTE["sage"])
        t2 = tier("HIGH", 98, PALETTE["sage"])
        t3 = tier("MEDIUM", 280, PALETTE["sage"])
        t4 = tier("LOW", 0, PALETTE["crimson"], flag=True)

        stack = VGroup(t1, t2, t3, t4).arrange(DOWN, buff=0.2)
        flag_box = box_around(t4, buff=0.08, color=PALETTE["crimson"])

        total_t = fit(T("411 rows, live.", color=PALETTE["gold"], font_size=18))

        zinger_lines = ["Not rare.", "Impossible."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=24, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, stack, total_t, zinger).arrange(DOWN, buff=0.3)
        if block.height > 6.7:
            block.scale_to_fit_height(6.7)
        block.move_to(ORIGIN)
        flag_box.move_to(t4.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(0.5)
        self.play(Create(t1[0]), FadeIn(t1[1]), run_time=0.3)
        self.play(Create(t2[0]), FadeIn(t2[1]), run_time=0.3)
        self.play(Create(t3[0]), FadeIn(t3[1]), run_time=0.3)
        self.wait(0.3)
        self.play(Create(t4[0]), FadeIn(t4[1]), run_time=0.3)
        self.play(Create(flag_box), run_time=0.3)
        self.wait(0.4)
        self.play(FadeIn(total_t, shift=UP * 0.1), run_time=0.4)
        self.wait(0.4)
        self.play(Write(zinger), run_time=0.6)
        # sum of plays = 0.5+0.3*4+0.3+0.4+0.6 = 3.6s
        # waits above = 0.5+0.3+0.4+0.4 = 1.6s; remainder tuned to the
        # measured 17.40s Kokoro length (17.40 - 3.6 - 1.6 = 12.20)
        self.wait(12.20)


# --------------------------------------------------------------------------- #
# B03 — SETUP: parent's two labeled code lines -> stacked column, same
# collapsed-5=5 panel below. measured audio: 26.11s
# --------------------------------------------------------------------------- #
class B03_FloorMeetsThreshold(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["The floor and the", "threshold are the", "same number."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=27)) for l in title_lines
        ]).arrange(DOWN, buff=0.13)

        line1 = fit(T("let score = 5;", color=PALETTE["slate"], font_size=21, font=MONO, weight="BOLD"))
        line1_panel = panel(width=line1.width + 0.65, height=line1.height + 0.55,
                             fill=PALETTE["ink"], stroke=PALETTE["slate"])
        line1.move_to(line1_panel.get_center())
        block1 = VGroup(line1_panel, line1)
        cap1 = fit(T("baseline: never subtracts", color=PALETTE["slate"], font_size=18))

        line2 = fit(T("if (score>=5)", color=PALETTE["crimson"], font_size=21, font=MONO, weight="BOLD"))
        line2b = fit(T("return 'Medium';", color=PALETTE["crimson"], font_size=21, font=MONO, weight="BOLD"))
        line2_group = VGroup(line2, line2b).arrange(DOWN, buff=0.13)
        line2_panel = panel(width=line2_group.width + 0.65, height=line2_group.height + 0.55,
                             fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        line2_group.move_to(line2_panel.get_center())
        block2 = VGroup(line2_panel, line2_group)
        cap2 = fit(T("Medium's own threshold", color=PALETTE["crimson"], font_size=18))

        five_a = T("5", color=PALETTE["gold"], font_size=34, font=MONO, weight="BOLD")
        five_b = T("5", color=PALETTE["gold"], font_size=34, font=MONO, weight="BOLD")
        equals = T("=", color=PALETTE["bg"], font_size=28, font=MONO, weight="BOLD")
        collapse_row = VGroup(five_a, equals, five_b).arrange(RIGHT, buff=0.32)
        collapse_panel = panel(width=collapse_row.width + 0.9, height=collapse_row.height + 0.6,
                                fill=PALETTE["ink"], stroke=PALETTE["gold"])
        collapse_row.move_to(collapse_panel.get_center())
        collapse_group = VGroup(collapse_panel, collapse_row)

        zinger_lines = ["Zero-signal items", "already qualify."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=23, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.13)

        content = VGroup(title, block1, cap1, block2, cap2, collapse_group, zinger).arrange(
            DOWN, buff=0.28)
        if content.height > 7.0:
            content.scale_to_fit_height(7.0)
        content.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(0.8)
        self.play(Create(line1_panel), run_time=0.3)
        self.play(FadeIn(line1), run_time=0.3)
        self.play(FadeIn(cap1, shift=UP * 0.05), run_time=0.4)
        self.wait(1.0)
        self.play(Create(line2_panel), run_time=0.3)
        self.play(FadeIn(line2_group), run_time=0.3)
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
# B04 — DISCOVERY/FIX: parent's diff block -> narrower single column.
# measured audio: 23.47s
# --------------------------------------------------------------------------- #
class B04_OneCharacterFix(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["One character.", "One tier, reachable."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=20)) for l in title_lines
        ]).arrange(DOWN, buff=0.1)
        title.to_edge(UP, buff=0.95)
        self.play(Write(title), run_time=0.5)
        self.wait(0.9)

        unchanged_top1 = fit(T("if (>=9||fraud)", color=PALETTE["bg"], font_size=16, font=MONO))
        unchanged_top1b = fit(T("return 'Critical';", color=PALETTE["bg"], font_size=16, font=MONO))
        unchanged_top2 = fit(T("if (>=7||enforce)", color=PALETTE["bg"], font_size=16, font=MONO))
        unchanged_top2b = fit(T("return 'High';", color=PALETTE["bg"], font_size=16, font=MONO))

        minus_line = fit(T("- if (score>=5)", color=PALETTE["crimson"], font_size=17, font=MONO, weight="BOLD"))
        minus_line2 = fit(T("  return 'Medium';", color=PALETTE["crimson"], font_size=17, font=MONO, weight="BOLD"))
        minus_lines = VGroup(minus_line, minus_line2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        minus_box = box_around(minus_lines, buff=0.09, color=PALETTE["crimson"])
        minus_box._qc_intentional = True
        minus_block = VGroup(minus_lines, minus_box)

        plus_line = fit(T("+ if (score>=6)", color=PALETTE["sage"], font_size=17, font=MONO, weight="BOLD"))
        plus_line2 = fit(T("  return 'Medium';", color=PALETTE["sage"], font_size=17, font=MONO, weight="BOLD"))
        plus_lines = VGroup(plus_line, plus_line2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        plus_box = box_around(plus_lines, buff=0.09, color=PALETTE["sage"])
        plus_box._qc_intentional = True
        plus_block = VGroup(plus_lines, plus_box)

        unchanged_bottom = fit(T("return 'Low';", color=PALETTE["bg"], font_size=16, font=MONO))

        diff_block = VGroup(unchanged_top1, unchanged_top1b, unchanged_top2, unchanged_top2b,
                             minus_block, plus_block, unchanged_bottom).arrange(
            DOWN, buff=0.25, aligned_edge=LEFT)

        diff_panel = panel(width=diff_block.width + 0.8, height=diff_block.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        diff_group = fit(diff_group, MAX_W)
        if diff_group.height > 6.1:
            diff_group.scale_to_fit_height(6.1)
        diff_group.next_to(title, DOWN, buff=0.4)

        footnote_lines = ["High/Critical and the OR-", "conditions don't move."]
        footnote = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=18)) for l in footnote_lines
        ]).arrange(DOWN, buff=0.1)
        footnote.next_to(diff_group, DOWN, buff=0.35)

        self.play(Create(diff_panel), run_time=0.3)
        self.play(FadeIn(unchanged_top1), FadeIn(unchanged_top1b), FadeIn(unchanged_top2),
                   FadeIn(unchanged_top2b), run_time=0.4)
        self.wait(0.8)
        self.play(FadeIn(minus_lines), run_time=0.3)
        self.play(Create(minus_box), run_time=0.3)
        self.wait(1.0)
        self.play(FadeIn(plus_lines), run_time=0.3)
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
# B05 — VERIFICATION: parent's rows-table panel -> narrower stacked-rows
# panel, same real numbers. measured audio: 34.03s
# --------------------------------------------------------------------------- #
class B05_CleanPartition(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Checked live.", "A clean partition."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=22)) for l in title_lines
        ]).arrange(DOWN, buff=0.1)

        def row(label_lines, result, color):
            lab = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=13, font=MONO)) for l in label_lines
            ]).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
            res = fit(T(result, color=color, font_size=20, font=MONO, weight="BOLD"))
            block = VGroup(lab, res).arrange(DOWN, buff=0.12)
            return block

        rows = VGroup(
            row(["Medium -> Low"], "234 rows", PALETTE["crimson"]),
            row(["Stays elevated"], "6 rows", PALETTE["sage"]),
            row(["Unaffected"], "171 rows", PALETTE["sage"]),
            row(["Total, all rows"], "411 rows", PALETTE["gold"]),
        ).arrange(DOWN, buff=0.28)
        rows_panel = panel(width=max(rows.width + 0.7, MAX_W), height=rows.height + 0.6,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        total_box = box_around(rows[3], buff=0.1, color=PALETTE["gold"])
        total_box.move_to(rows[3].get_center())

        totals_lines = ["Pushed to the fork", "remote. No caveat."]
        totals = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=17, weight="BOLD")) for l in totals_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, rows_group, totals).arrange(DOWN, buff=0.3)
        if block.height > 6.8:
            block.scale_to_fit_height(6.8)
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
# B06 — HONEST-LIMITS: parent's 2-card side-by-side -> stacked column.
# measured audio: 40.87s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=26, weight="BOLD"))
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(1.3)

        def limit_card(heading_lines, lines, color):
            head = VGroup(*[
                fit(T(l, color=color, font_size=14, weight="BOLD")) for l in heading_lines
            ]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=12)) for l in lines
            ]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            bg = panel(width=MAX_W, height=content.height + 0.4, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            ["1. Everything downstream", "of impact_level"],
            ["Scoring logic, High/Critical", "thresholds + OR-conditions,",
             "alert filter, re-score layer,", "email + HTML report,",
             "dashboard stats — all untouched."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            ["2. A separate asymmetry,", "not fixed here"],
            ["Scoring's keyword lists are", "narrower than the broader lists",
             "used for enforcement/fraud", "flags — noticed, out of scope."],
            PALETTE["crimson"],
        )
        stack = VGroup(card1, card2).arrange(DOWN, buff=0.3)
        stack.next_to(title, DOWN, buff=0.4)
        if stack.height > 6.0:
            stack.scale_to_fit_height(6.0)
            stack.next_to(title, DOWN, buff=0.4)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.8)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.8)

        divider = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        divider.next_to(stack, DOWN, buff=0.3)
        closing_lines = ["Full weight.", "Neither one softened."]
        closing = VGroup(*[
            fit(T(l, color=PALETTE["teal_on_ink"], font_size=18, weight="BOLD")) for l in closing_lines
        ]).arrange(DOWN, buff=0.08)
        closing.next_to(divider, DOWN, buff=0.25)

        self.play(Create(divider), run_time=0.3)
        self.play(FadeIn(closing, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.5+0.5+0.3+0.4 = 2.2s
        # waits above = 1.3+2.8+2.8 = 6.9s; remainder tuned to the measured
        # 40.87s Kokoro length (40.87 - 2.2 - 6.9 = 31.77)
        self.wait(31.77)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: unchanged composition; narrower, re-wrapped.
# measured audio: 11.11s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "A tier that's",
            "defined but can",
            "never be assigned",
            "is still broken.",
        ]
        line2 = [
            "A floor and a",
            "threshold sharing",
            "one number by",
            "coincidence is",
            "still a bug.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=22)) for l in lines
        ]).arrange(DOWN, buff=0.14)
        bottom = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=19, weight="BOLD")) for l in line2
        ]).arrange(DOWN, buff=0.14)

        content = VGroup(top, bottom).arrange(DOWN, buff=0.35).move_to(ORIGIN)
        frame_w = max(content.width + 0.6, MAX_W)
        frame_h = max(content.height + 0.8, 6.4)
        frame = panel(width=frame_w, height=frame_h,
                      fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        divider = Line(LEFT * 1.2, RIGHT * 1.2, color=PALETTE["gold"], stroke_width=2.5)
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
# B08 — SIGN-OFF: unchanged composition; widths trimmed.
# measured audio: 1.51s
# --------------------------------------------------------------------------- #
class B08_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=56))
        accent = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=3)
        fixed_lines = ["explained with", "Claude Code"]
        fixed_line = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=36)) for l in fixed_lines
        ]).arrange(DOWN, buff=0.16)
        tagline = fit(T("in for Sai Pranavi J.", color=PALETTE["ink"], font_size=26))
        content = VGroup(handle, accent, fixed_line, tagline).arrange(DOWN, buff=1.15).move_to(ORIGIN)

        frame_w = min(content.width + 0.7, MAX_W)
        frame_h = min(content.height + 0.7, 7.2)
        frame = panel(width=frame_w, height=frame_h,
                       fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.45)
        # sum of plays = 0.45s; remainder tuned to the measured 1.51s Kokoro length
        self.wait(1.06)
