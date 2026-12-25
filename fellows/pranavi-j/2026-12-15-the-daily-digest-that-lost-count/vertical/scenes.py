"""
Manim scenes — 9:16 PORTRAIT VERTICAL COMPANION derived from
2026-12-15-the-daily-digest-that-lost-count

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
(B02's 3-card row, B03's filter-with-4-leaves fan-out, B06's 2-card row) is
re-composed here as a single vertical chain / stacked column instead —
matching this fellow's sibling reels' own portrait-redesign convention.

This file proactively applies every systemic portrait fix this fellow's
sibling reels' vertical builds already documented finding the hard way (see
the I1 reel's own FRICTIONAL.md), rather than re-discovering them beat by
beat:
  - CRITICAL PORTRAIT FIX (see below): config.frame_width/frame_height
    explicitly patched BEFORE any coordinate math in this file — this is
    the single most recurring toolkit bug (a comment alone is not a fix).
    Verified actually applied at runtime this build (printed
    config.frame_width before trusting it — see FRICTIONAL.md).
  - buff >= 0.68 floor for any 2-line title.to_edge(UP) in portrait; this
    file avoids to_edge(UP) entirely in favor of a single centered VGroup
    per beat, per the lesson below.
  - a height cap (scale_to_fit_height) on any multi-panel vertical stack,
    using the real portrait title-safe budget (+/-3.4y, 6.8 total; NOT the
    8.0 frame hard-edge) so there's always room below it for a following
    caption, PLUS an explicit fit(group, MAX_W) width-safety call on the
    single widest element in any beat (the landscape sibling's B04 lesson:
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
  B00 TitleCard            — unchanged 2-line title, narrowed.
  B01 ExecSummary           — badge stacked above name/role; summary
                              re-wrapped across narrower lines.
  B02 ThirdPlaceTimeline    — parent's 3-card row -> stacked column
                              (H1, then I1, then J1, flag box on J1).
  B03 OneFilterFourPlaces   — parent's filter-with-4-leaves fan-out ->
                              filter panel, then the four downstream
                              readers stacked in a single column below it.
  B04 TheGateDiff           — parent's diff block, re-wrapped narrower,
                              same single-column shape, height- AND
                              width-capped (see CRITICAL PORTRAIT FIX note).
  B05 LiveGateComparison    — parent's rows-table panel -> narrower
                              stacked-rows panel, same real numbers.
  B06 HonestLimits          — parent's 2-card side-by-side -> stacked
                              column.
  B07 Statement             — unchanged composition; narrower, re-wrapped.
  B08 BrandOutro            — unchanged composition; widths trimmed.

Palette/MONO/fit()/T()/panel()/box_around() are copied verbatim from
../scenes.py for visual continuity. See ../scenes.py for the full beat-by-
beat build history (timing derivations, source citations) — nothing about
WHAT is said or WHEN changes here, only how it is laid out for the narrow
canvas. TIMING: identical measured Kokoro durations as the parent (same
mp3/ files, reused byte-for-byte): B00=4.101224 B01=25.87 B02=22.18
B03=26.42 B04=22.99 B05=24.46 B06=33.65 B07=11.02 B08=1.51.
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

        title_lines = ["The Daily Digest", "That Lost", "Count"]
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
# measured audio: 25.87s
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
            "(J1) where the daily",
            "digest report's own",
            "filter still read an",
            "old field — the same",
            "stale gate two earlier",
            "fixes already caught",
            "in two other places",
            "this month.",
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
        self.wait(23.77)


# --------------------------------------------------------------------------- #
# B02 — HOOK: parent's 3-card row -> stacked column (H1, I1, J1).
# measured audio: 22.18s
# --------------------------------------------------------------------------- #
class B02_ThirdPlaceTimeline(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title_lines = ["Three weeks.", "Three places."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["bg"], font_size=22)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        def card(date, tag, name, status_color, status_text):
            date_t = T(date, color=PALETTE["gold"], font_size=15, font=MONO, weight="BOLD")
            tag_t = T(tag, color=PALETTE["bg"], font_size=17, font=MONO, weight="BOLD")
            name_t = fit(T(name, color=PALETTE["bg"], font_size=13, font=MONO))
            status_t = T(status_text, color=status_color, font_size=14, font=MONO, weight="BOLD")
            row = VGroup(date_t, tag_t).arrange(RIGHT, buff=0.25)
            block = VGroup(row, name_t, status_t).arrange(DOWN, buff=0.12)
            p = panel(width=max(block.width + 0.5, 3.3), height=block.height + 0.4,
                      fill=PALETTE["ink"], stroke=status_color)
            block.move_to(p.get_center())
            group = VGroup(p, block)
            fit(group, MAX_W)  # width safety: block.width can approach MAX_W on
                                # its own (name_t is fit() to MAX_W already), so
                                # the +0.5 padding on the panel itself can push a
                                # single card past the portrait safe width before
                                # this explicit cap (the landscape sibling beat's
                                # own GATE V lesson, applied here proactively).
            return group

        c1 = card("Dec 2", "H1", '"High Priority Filter"', PALETTE["sage"], "FIXED")
        c2 = card("Dec 7", "I1", '"Layer 2 - LLM Re-Score"', PALETTE["sage"], "FIXED")
        c3 = card("Dec 15", "J1", '"Generate HTML Report"', PALETTE["crimson"], "FOUND TODAY")

        stack = VGroup(c1, c2, c3).arrange(DOWN, buff=0.22)
        flag_box = box_around(c3, buff=0.08, color=PALETTE["crimson"])

        zinger_lines = ["Same mistake, never copied", "forward, found again."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["teal_on_ink"], font_size=17, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, stack, zinger).arrange(DOWN, buff=0.3)
        if block.height > 6.7:
            block.scale_to_fit_height(6.7)
        block.move_to(ORIGIN)
        flag_box.move_to(c3.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(0.8)
        self.play(Create(c1[0]), run_time=0.25)
        self.play(FadeIn(c1[1], shift=UP * 0.1), run_time=0.4)
        self.wait(0.5)
        self.play(Create(c2[0]), run_time=0.25)
        self.play(FadeIn(c2[1], shift=UP * 0.1), run_time=0.4)
        self.wait(0.5)
        self.play(Create(c3[0]), run_time=0.25)
        self.play(FadeIn(c3[1], shift=UP * 0.1), run_time=0.4)
        self.wait(0.4)
        self.play(Create(flag_box), run_time=0.35)
        self.wait(0.8)
        self.play(Write(zinger), run_time=0.6)
        self.wait(15.78)


# --------------------------------------------------------------------------- #
# B03 — SETUP: parent's filter-with-4-leaves fan-out -> stacked column.
# measured audio: 26.42s
# --------------------------------------------------------------------------- #
class B03_OneFilterFourPlaces(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["One filter.", "Four places."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=22)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        filt1 = T("highPriority = items.filter(", color=PALETTE["crimson"], font_size=13, font=MONO, weight="BOLD")
        filt2 = T("urgency_score > 6)", color=PALETTE["crimson"], font_size=13, font=MONO, weight="BOLD")
        filt_lines = VGroup(filt1, filt2).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        filt_panel = panel(width=filt_lines.width + 0.45, height=filt_lines.height + 0.35,
                            fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        filt_lines.move_to(filt_panel.get_center())
        filt_group = VGroup(filt_panel, filt_lines)
        fit(filt_group, MAX_W)  # width safety: unfit mono code lines can run
                                 # close to the portrait budget on their own.

        def leaf(text):
            t = T(text, color=PALETTE["bg"], font_size=14, font=MONO)
            p = panel(width=t.width + 0.4, height=t.height + 0.3, fill=PALETTE["ink"], stroke=PALETTE["slate"])
            t.move_to(p.get_center())
            group = VGroup(p, t)
            fit(group, MAX_W)
            return group

        leaf1 = leaf("stat card")
        leaf2 = leaf("section count")
        leaf3 = leaf("item list")
        leaf4 = leaf("JSON summary")
        leaves = VGroup(leaf1, leaf2, leaf3, leaf4).arrange(DOWN, buff=0.14)

        arrow = Arrow(UP * 0.3, DOWN * 0.3, color=PALETTE["crimson"], stroke_width=3, buff=0)

        flow = VGroup(filt_group, arrow, leaves).arrange(DOWN, buff=0.2)

        caption_lines = ["All four still look calm —", "same stale filter underneath."]
        caption = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=15)) for l in caption_lines
        ]).arrange(DOWN, buff=0.08)

        zinger_lines = ["One line is wrong; four", "displays are wrong with it."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=16, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.08)

        block = VGroup(title, flow, caption, zinger).arrange(DOWN, buff=0.26)
        if block.height > 6.8:
            block.scale_to_fit_height(6.8)
        block.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(1.0)
        self.play(Create(filt_panel), run_time=0.3)
        self.play(FadeIn(filt_lines), run_time=0.3)
        self.wait(1.2)
        self.play(GrowArrow(arrow), run_time=0.4)
        self.play(FadeIn(leaves, shift=DOWN * 0.1), run_time=0.5)
        self.wait(1.3)
        self.play(FadeIn(caption, shift=UP * 0.1), run_time=0.5)
        self.wait(1.3)
        self.play(Write(zinger), run_time=0.6)
        self.wait(18.32)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: narrower single column, height- AND width-capped.
# measured audio: 22.99s
# --------------------------------------------------------------------------- #
class B04_TheGateDiff(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["One filter swapped.", "Four places fixed."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=20)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        minus_line = T("- highPriority = items", color=PALETTE["crimson"], font_size=13,
                       font=MONO, weight="BOLD")
        minus_line2 = T("-   .filter(urgency_score", color=PALETTE["crimson"], font_size=13, font=MONO, weight="BOLD")
        minus_line3 = T("-   > 6)", color=PALETTE["crimson"], font_size=13, font=MONO, weight="BOLD")
        minus_lines = VGroup(minus_line, minus_line2, minus_line3).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        minus_box = box_around(minus_lines, buff=0.08, color=PALETTE["crimson"])
        minus_box._qc_intentional = True
        minus_block = VGroup(minus_lines, minus_box)

        plus_line1 = T("+ highPriority = items", color=PALETTE["sage"], font_size=13,
                       font=MONO, weight="BOLD")
        plus_line2 = T("+   .filter(impact_level", color=PALETTE["sage"], font_size=13, font=MONO, weight="BOLD")
        plus_line3 = T("+   === 'Critical' ||", color=PALETTE["sage"], font_size=13, font=MONO, weight="BOLD")
        plus_line4 = T("+   impact_level ===", color=PALETTE["sage"], font_size=13, font=MONO, weight="BOLD")
        plus_line5 = T("+   'High')", color=PALETTE["sage"], font_size=13, font=MONO, weight="BOLD")
        plus_lines = VGroup(plus_line1, plus_line2, plus_line3, plus_line4, plus_line5).arrange(
            DOWN, buff=0.1, aligned_edge=LEFT)
        plus_box = box_around(plus_lines, buff=0.08, color=PALETTE["sage"])
        plus_box._qc_intentional = True
        plus_block = VGroup(plus_lines, plus_box)

        unchanged = T("// HTML/CSS, other stats —", color=PALETTE["bg"], font_size=12, font=MONO)
        unchanged2 = T("// untouched", color=PALETTE["bg"], font_size=12, font=MONO)

        diff_block = VGroup(minus_block, plus_block, unchanged, unchanged2).arrange(
            DOWN, buff=0.22, aligned_edge=LEFT)

        diff_panel = panel(width=diff_block.width + 0.6, height=diff_block.height + 0.5,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        fit(diff_group, MAX_W)  # width safety: scale_to_fit_height below only caps
                                 # height, so the widest element (this panel) must
                                 # be explicitly capped to the portrait safe width
                                 # or it can edge-bleed even after the height cap
                                 # (the landscape sibling's own documented B04
                                 # lesson from a prior week, applied proactively).

        footnote_lines = ["Four downstream readers", "inherit the fix from one line."]
        footnote = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=15)) for l in footnote_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, diff_group, footnote).arrange(DOWN, buff=0.3)
        if block.height > 6.7:
            block.scale_to_fit_height(6.7)
        block.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(0.9)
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
        self.wait(14.69)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: narrower stacked-rows panel, same real numbers.
# measured audio: 24.46s
# --------------------------------------------------------------------------- #
class B05_LiveGateComparison(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Same database.", "Same comparison."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=28)) for l in title_lines
        ]).arrange(DOWN, buff=0.16)

        def row(label, result, color):
            lab = fit(T(label, color=PALETTE["bg"], font_size=16, font=MONO))
            res = T(result, color=color, font_size=20, font=MONO, weight="BOLD")
            return VGroup(lab, res).arrange(DOWN, buff=0.1)

        rows = VGroup(
            row("Old gate (urgency > 6)", "119 pass", PALETTE["crimson"]),
            row("New gate (impact Crit/High)", "131 pass", PALETTE["sage"]),
            row("Newly covered / regressions", "12 / 0", PALETTE["sage"]),
            row("Row ids vs H1 / I1", "exact match", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        rows_panel = panel(width=rows.width + 0.65, height=rows.height + 0.6,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)
        fit(rows_group, MAX_W)

        new_row_box = box_around(rows[1], buff=0.08, color=PALETTE["sage"])
        new_row_box.move_to(rows[1].get_center())

        totals_lines = ["Pushed to the fork", "remote — no caveat."]
        totals = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=22, weight="BOLD")) for l in totals_lines
        ]).arrange(DOWN, buff=0.14)

        block = VGroup(title, rows_group, totals).arrange(DOWN, buff=0.55)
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
        self.wait(19.56)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: parent's 2-card row -> stacked column.
# measured audio: 33.65s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=34, weight="BOLD"))

        def limit_card(heading_lines, body_lines, color):
            head = VGroup(*[
                T(l, color=color, font_size=18, weight="BOLD") for l in heading_lines
            ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=16)) for l in body_lines
            ]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            bg = panel(width=min(content.width + 0.6, MAX_W + 0.3), height=content.height + 0.55,
                       fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            ["1. Everything else here", "is untouched"],
            ["HTML/CSS templating, critical,", "enforcement, crypto, deadlines,",
             "H1's/I1's own nodes, and D1's", "unrelated fix elsewhere — none", "of it."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            ["2. No claim of an", "observed incident"],
            ["This closes a confirmed", "structural undercount, verified", "against the live database —",
             "not an operator missing a", "real alert because of it."],
            PALETTE["crimson"],
        )
        stack = VGroup(card1, card2).arrange(DOWN, buff=0.4)

        divider = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=2.5)
        closing = fit(T("Full weight. Neither softened.", color=PALETTE["teal_on_ink"], font_size=22, weight="BOLD"))

        block = VGroup(title, stack, divider, closing).arrange(DOWN, buff=0.4)
        if block.height > 6.6:
            block.scale_to_fit_height(6.6)
        block.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(1.3)
        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.6)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.6)
        self.play(Create(divider), run_time=0.3)
        self.play(FadeIn(closing, shift=UP * 0.1), run_time=0.4)
        self.wait(24.95)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: unchanged composition, narrower, re-wrapped.
# measured audio: 11.02s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "A rule redefined",
            "in one place",
            "doesn't travel",
            "on its own.",
        ]
        line2 = [
            "It has to be hunted",
            "down everywhere it",
            "was ever copied.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=34)) for l in lines
        ]).arrange(DOWN, buff=0.24)
        bottom = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=27, weight="BOLD")) for l in line2
        ]).arrange(DOWN, buff=0.22)

        content = VGroup(top, bottom).arrange(DOWN, buff=0.65).move_to(ORIGIN)
        frame_w = min(content.width + 0.8, 3.9)
        frame_h = min(content.height + 0.8, 6.9)
        frame = panel(width=frame_w, height=frame_h,
                      fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        divider = Line(LEFT * 1.4, RIGHT * 1.4, color=PALETTE["gold"], stroke_width=2.5)
        divider.move_to(np.array(top.get_bottom()) / 2 + np.array(bottom.get_top()) / 2)

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(top, shift=UP * 0.1), run_time=0.6)
        self.wait(1.0)
        self.play(Create(divider), run_time=0.2)
        self.play(FadeIn(bottom, shift=UP * 0.1), run_time=0.6)
        self.wait(8.32)


# --------------------------------------------------------------------------- #
# B08 — SIGN-OFF: unchanged composition, widths trimmed.
# measured audio: 1.51s
# --------------------------------------------------------------------------- #
class B08_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=50))
        accent = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=3)
        fixed_line_1 = fit(T("explained with", color=PALETTE["ink"], font_size=34))
        fixed_line_2 = fit(T("Claude Code", color=PALETTE["ink"], font_size=34))
        fixed_line = VGroup(fixed_line_1, fixed_line_2).arrange(DOWN, buff=0.2)
        tagline = fit(T("in for Sai Pranavi J.", color=PALETTE["ink"], font_size=30))
        content = VGroup(handle, accent, fixed_line, tagline).arrange(DOWN, buff=0.95).move_to(ORIGIN)

        frame_w = min(content.width + 0.6, 3.9)
        frame_h = min(content.height + 0.6, 6.9)
        frame = panel(width=frame_w, height=frame_h,
                       fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.45)
        self.wait(1.06)
