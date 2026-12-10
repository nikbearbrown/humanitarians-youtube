"""
Manim scenes — 9:16 PORTRAIT VERTICAL COMPANION derived from
2026-12-07-the-review-that-never-got-the-memo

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
(leaves ~0.15 margin on each side). Every side-by-side layout in the parent
(B02's two-node row, B03's condition/branches row, B06's 2-card row) is
re-composed here as a single vertical chain / stacked column instead —
matching this fellow's sibling reels' own portrait-redesign convention.

This file proactively applies every systemic portrait fix this fellow's
sibling reels' vertical builds already documented finding the hard way (see
the H1 reel's own FRICTIONAL.md), rather than re-discovering them beat by
beat:
  - CRITICAL PORTRAIT FIX (see below): config.frame_width/frame_height
    explicitly patched BEFORE any coordinate math in this file — this is
    the single most recurring toolkit bug (a comment alone is not a fix).
  - buff=0.68 floor for any 2-line title.to_edge(UP) (portrait safe-area);
    this file avoids to_edge(UP) entirely in favor of a single centered
    VGroup per beat, per the lesson below.
  - a height cap (scale_to_fit_height) on any multi-panel vertical stack,
    using the real portrait title-safe budget (+/-3.4y, 6.8 total; NOT the
    8.0 frame hard-edge) so there's always room below it for a following
    caption and the gate's real safe area is respected, not just this
    beat's own decorative frame.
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
  B02 SiblingNodesHook      — parent's two-node side-by-side row ->
                              stacked column (updated node, then unchanged
                              node, flagged condition below it).
  B03 StructuralGap         — parent's condition/branches row -> stacked
                              column (condition panel, then both branches
                              stacked).
  B04 TheGateDiff           — parent's diff block, re-wrapped narrower,
                              same single-column shape, height-capped.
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
canvas.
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

        title_lines = ["The Review That", "Never Got", "the Memo"]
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
# measured audio: 23.54s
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
            "(I1) where the gate",
            "deciding who gets a",
            "false-positive safety",
            "check still read last",
            "week's old field, after",
            "a sibling gate moved",
            "on — so twelve items",
            "became permanently",
            "un-reviewable.",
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
        self.wait(21.44)


# --------------------------------------------------------------------------- #
# B02 — HOOK: parent's two-node side-by-side row -> stacked column.
# measured audio: 25.30s
# --------------------------------------------------------------------------- #
class B02_SiblingNodesHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title_lines = ["Two gates.", "One got the memo."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["bg"], font_size=23)) for l in title_lines
        ]).arrange(DOWN, buff=0.14)

        left_tag = T("UPDATED (H1)", color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        left_name = T('"High Priority Filter"', color=PALETTE["bg"], font_size=17, font=MONO, weight="BOLD")
        left_cond = T("impact_level in", color=PALETTE["sage"], font_size=17, font=MONO)
        left_cond2 = T("('Critical','High')", color=PALETTE["sage"], font_size=17, font=MONO)
        left_block = VGroup(left_tag, left_name, left_cond, left_cond2).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        left_panel = panel(width=left_block.width + 0.65, height=left_block.height + 0.55,
                            fill=PALETTE["ink"], stroke=PALETTE["sage"])
        left_block.move_to(left_panel.get_center())
        left_group = VGroup(left_panel, left_block)

        right_tag = T("UNCHANGED", color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        right_name = T('"Layer 2 - LLM Re-Score"', color=PALETTE["bg"], font_size=17, font=MONO, weight="BOLD")
        right_cond = T("urgency_score > 6", color=PALETTE["crimson"], font_size=17, font=MONO, weight="BOLD")
        right_block = VGroup(right_tag, right_name, right_cond).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        right_panel = panel(width=right_block.width + 0.65, height=right_block.height + 0.55,
                             fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        right_block.move_to(right_panel.get_center())
        right_group = VGroup(right_panel, right_block)

        flag_box = box_around(right_cond, buff=0.09, color=PALETTE["crimson"])

        stack = VGroup(left_group, right_group).arrange(DOWN, buff=0.38)

        zinger_lines = ["Last week's fix updated", "one gate. The other kept", "reading the old field."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["teal_on_ink"], font_size=18, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.12)

        block = VGroup(title, stack, zinger).arrange(DOWN, buff=0.34)
        if block.height > 6.7:
            block.scale_to_fit_height(6.7)
        block.move_to(ORIGIN)
        flag_box.move_to(right_cond.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.0)
        self.play(Create(left_panel), run_time=0.3)
        self.play(FadeIn(left_block, shift=UP * 0.1), run_time=0.5)
        self.wait(1.0)
        self.play(Create(right_panel), run_time=0.3)
        self.play(FadeIn(right_block, shift=UP * 0.1), run_time=0.5)
        self.wait(0.3)
        self.play(Create(flag_box), run_time=0.4)
        self.wait(1.3)
        self.play(Write(zinger), run_time=0.7)
        self.wait(18.5)


# --------------------------------------------------------------------------- #
# B03 — SETUP: parent's condition/branches row -> stacked column.
# measured audio: 30.70s
# --------------------------------------------------------------------------- #
class B03_StructuralGap(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Twelve items.", "One structural gap."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=20)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        cond = T("if (urgency_score > 6) {", color=PALETTE["crimson"], font_size=14, font=MONO, weight="BOLD")
        cond2 = T("// stale check", color=PALETTE["crimson"], font_size=13, font=MONO)
        cond_lines = VGroup(cond, cond2).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        cond_panel = panel(width=cond_lines.width + 0.5, height=cond_lines.height + 0.35,
                            fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        cond_lines.move_to(cond_panel.get_center())
        cond_group = VGroup(cond_panel, cond_lines)

        branch1_lines = [
            T("reviewed ->", color=PALETTE["teal_on_ink"], font_size=13, font=MONO, weight="BOLD"),
            T("Ollama safety check", color=PALETTE["bg"], font_size=13, font=MONO),
        ]
        branch1 = VGroup(*branch1_lines).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        branch1_panel = panel(width=branch1.width + 0.45, height=branch1.height + 0.35,
                               fill=PALETTE["ink"], stroke=PALETTE["sage"])
        branch1.move_to(branch1_panel.get_center())
        branch1_group = VGroup(branch1_panel, branch1)

        branch2_lines = [
            T("not reviewed ->", color=PALETTE["crimson"], font_size=13, font=MONO, weight="BOLD"),
            T("llm_downgrade:", color=PALETTE["bg"], font_size=13, font=MONO),
            T("false (always)", color=PALETTE["bg"], font_size=13, font=MONO),
        ]
        branch2 = VGroup(*branch2_lines).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        branch2_panel = panel(width=branch2.width + 0.45, height=branch2.height + 0.35,
                               fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        branch2.move_to(branch2_panel.get_center())
        branch2_group = VGroup(branch2_panel, branch2)

        flag_box = box_around(VGroup(branch2_lines[1], branch2_lines[2]), buff=0.06, color=PALETTE["crimson"])

        branches = VGroup(branch1_group, branch2_group).arrange(DOWN, buff=0.22)

        caption_lines = ["Score 5-6, Critical/High", "impact -> lands here", "every time."]
        caption = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=15)) for l in caption_lines
        ]).arrange(DOWN, buff=0.08)

        zinger_lines = ["No safety net is possible", "once an item was never", "reviewed."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=15, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.08)

        block = VGroup(title, cond_group, branches, caption, zinger).arrange(DOWN, buff=0.22)
        if block.height > 6.7:
            block.scale_to_fit_height(6.7)
        block.move_to(ORIGIN)
        flag_box.move_to(VGroup(branch2_lines[1], branch2_lines[2]).get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(0.9)
        self.play(Create(cond_panel), run_time=0.3)
        self.play(FadeIn(cond_lines), run_time=0.3)
        self.wait(1.0)
        self.play(FadeIn(branch1_group, shift=DOWN * 0.1), run_time=0.45)
        self.play(FadeIn(branch2_group, shift=DOWN * 0.1), run_time=0.45)
        self.wait(1.2)
        self.play(Create(flag_box), run_time=0.4)
        self.wait(1.3)
        self.play(FadeIn(caption, shift=UP * 0.1), run_time=0.5)
        self.wait(1.2)
        self.play(Write(zinger), run_time=0.6)
        self.wait(21.6)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: narrower single column, height-capped.
# measured audio: 19.30s
# --------------------------------------------------------------------------- #
class B04_TheGateDiff(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["One field swapped.", "Nothing else."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=25)) for l in title_lines
        ]).arrange(DOWN, buff=0.14)

        minus_line = T("- if (urgency_score", color=PALETTE["crimson"], font_size=16,
                       font=MONO, weight="BOLD")
        minus_line2 = T("-     > 6) {", color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        minus_lines = VGroup(minus_line, minus_line2).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        minus_box = box_around(minus_lines, buff=0.09, color=PALETTE["crimson"])
        minus_box._qc_intentional = True
        minus_block = VGroup(minus_lines, minus_box)

        plus_line1 = T("+ if (impact_level ===", color=PALETTE["sage"], font_size=16,
                       font=MONO, weight="BOLD")
        plus_line2 = T("+     'Critical' ||", color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        plus_line3 = T("+     impact_level ===", color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        plus_line4 = T("+     'High') {", color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")
        plus_lines = VGroup(plus_line1, plus_line2, plus_line3, plus_line4).arrange(DOWN, buff=0.13, aligned_edge=LEFT)
        plus_box = box_around(plus_lines, buff=0.09, color=PALETTE["sage"])
        plus_box._qc_intentional = True
        plus_block = VGroup(plus_lines, plus_box)

        unchanged = T("// Ollama call, fail-open,", color=PALETTE["bg"], font_size=15, font=MONO)
        unchanged2 = T("// output fields — untouched", color=PALETTE["bg"], font_size=15, font=MONO)

        diff_block = VGroup(minus_block, plus_block, unchanged, unchanged2).arrange(
            DOWN, buff=0.26, aligned_edge=LEFT)

        diff_panel = panel(width=diff_block.width + 0.7, height=diff_block.height + 0.55,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        fit(diff_group, MAX_W)  # width safety: scale_to_fit_height below only caps
                                 # height, so the widest element (this panel) must
                                 # be explicitly capped to the portrait safe width
                                 # or it can edge-bleed even after the height cap.

        footnote_lines = ["Only which items enter", "this branch changes."]
        footnote = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=18)) for l in footnote_lines
        ]).arrange(DOWN, buff=0.12)

        block = VGroup(title, diff_group, footnote).arrange(DOWN, buff=0.36)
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
        self.wait(12.5)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: parent's rows-table -> narrower stacked-rows panel.
# measured audio: 22.27s
# --------------------------------------------------------------------------- #
class B05_LiveGateComparison(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Ran against the live", "DB. 411 rows."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=25)) for l in title_lines
        ]).arrange(DOWN, buff=0.14)

        def row(label_lines, result, color):
            lab = VGroup(*[
                T(l, color=PALETTE["bg"], font_size=15, font=MONO) for l in label_lines
            ]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            res = T(result, color=color, font_size=20, font=MONO, weight="BOLD")
            return VGroup(lab, res).arrange(DOWN, buff=0.13, aligned_edge=LEFT)

        rows = VGroup(
            row(["Old re-score gate:", "urgency_score > 6"], "119 pass", PALETTE["crimson"]),
            row(["New re-score gate:", "impact_level Crit/High"], "131 pass", PALETTE["sage"]),
            row(["Parity w/ 131 alerting"], "exact match", PALETTE["sage"]),
            row(["Covered / regressions:"], "12 / 0", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.34, aligned_edge=LEFT)
        rows_panel = panel(width=rows.width + 0.75, height=rows.height + 0.6,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        new_row_box = box_around(rows[1], buff=0.1, color=PALETTE["sage"])
        new_row_box.move_to(rows[1].get_center())

        totals_lines = ["Parity restored —", "same rows, same", "gate, finally."]
        totals = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=21, weight="BOLD")) for l in totals_lines
        ]).arrange(DOWN, buff=0.13)

        block = VGroup(title, rows_group, totals).arrange(DOWN, buff=0.3)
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
        self.wait(17.37)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: 2 cards, side by side -> stacked column.
# measured audio: 28.63s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=24, weight="BOLD"))

        def limit_card(heading_lines, lines, color):
            head = VGroup(*[
                fit(T(l, color=color, font_size=14, weight="BOLD")) for l in heading_lines
            ]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=12)) for l in lines
            ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            bg = panel(width=3.5, height=content.height + 0.45, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            ["1. Everything else", "here is untouched"],
            ["Ollama prompt, fail-open", "handling, output fields,", "High Priority Filter itself,", "scoring itself — none of it."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            ["2. No claim of an", "observed incident"],
            ["Closes a confirmed", "structural gap, verified", "live — not a false positive", "caught slipping through."],
            PALETTE["crimson"],
        )
        cards = VGroup(card1, card2).arrange(DOWN, buff=0.24)

        divider = Line(LEFT * 1.4, RIGHT * 1.4, color=PALETTE["gold"], stroke_width=2.5)
        closing_lines = ["Full weight.", "Neither one softened."]
        closing = VGroup(*[
            fit(T(l, color=PALETTE["teal_on_ink"], font_size=16, weight="BOLD")) for l in closing_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, cards, divider, closing).arrange(DOWN, buff=0.3)
        if block.height > 6.6:
            block.scale_to_fit_height(6.6)
        block.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(1.3)
        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.3)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.3)
        self.play(Create(divider), run_time=0.3)
        self.play(FadeIn(closing, shift=UP * 0.1), run_time=0.4)
        self.wait(20.53)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: statement card, narrower.
# measured audio: 11.95s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "When one gate's",
            "rule changes, every",
            "sibling gate reading",
            "a different field is",
            "still checking",
            "something that",
            "quietly stopped",
            "being true.",
        ]
        line2 = [
            "A fix that unlocks new",
            "alerts has to carry its",
            "safety net with it.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=22)) for l in lines
        ]).arrange(DOWN, buff=0.16)
        bottom = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=19, weight="BOLD")) for l in line2
        ]).arrange(DOWN, buff=0.16)

        content = VGroup(top, bottom).arrange(DOWN, buff=0.5).move_to(ORIGIN)
        frame_w = min(content.width + 0.8, 3.9)
        frame_h = min(content.height + 0.7, 6.9)
        frame = panel(width=frame_w, height=frame_h,
                      fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        divider = Line(LEFT * 1.2, RIGHT * 1.2, color=PALETTE["gold"], stroke_width=2.5)
        divider.move_to(np.array(top.get_bottom()) / 2 + np.array(bottom.get_top()) / 2)

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(top, shift=UP * 0.1), run_time=0.6)
        self.wait(1.1)
        self.play(Create(divider), run_time=0.2)
        self.play(FadeIn(bottom, shift=UP * 0.1), run_time=0.6)
        self.wait(9.15)


# --------------------------------------------------------------------------- #
# B08 — SIGN-OFF: widths trimmed. measured audio: 1.51s
# --------------------------------------------------------------------------- #
class B08_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=54))
        accent = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)
        fixed_line = fit(T("explained with", color=PALETTE["ink"], font_size=36))
        fixed_line2 = fit(T("Claude Code", color=PALETTE["ink"], font_size=36))
        tagline = fit(T("in for Sai Pranavi J.", color=PALETTE["ink"], font_size=28))
        content = VGroup(handle, accent, fixed_line, fixed_line2, tagline).arrange(
            DOWN, buff=0.55).move_to(ORIGIN)

        frame_w = min(content.width + 0.7, 3.9)
        frame_h = min(content.height + 0.6, 6.9)
        frame = panel(width=frame_w, height=frame_h,
                       fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.45)
        self.wait(1.06)
