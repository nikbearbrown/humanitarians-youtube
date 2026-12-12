"""
Manim scenes — 9:16 PORTRAIT VERTICAL COMPANION derived from
2026-12-02-the-alert-that-trusted-the-wrong-score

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
(B02's item/gate/email row, B03's keyword-list/score-bump row, B04's diff
block, B06's 2-card row) is re-composed here as a single vertical chain /
stacked column instead — matching this fellow's sibling reels' own
portrait-redesign convention.

This file proactively applies every systemic portrait fix this fellow's
sibling reels' vertical builds already documented finding the hard way (see
the G1/F1/D1 reels' own FRICTIONAL.md), rather than re-discovering them
beat by beat:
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
  B00 TitleCard            — unchanged 3-line title, narrowed.
  B01 ExecSummary           — badge stacked above name/role; summary
                              re-wrapped across narrower lines.
  B02 WrongFieldHook        — parent's item/gate/email horizontal row ->
                              stacked column (item, then gate panel with
                              impact_level flagged, then email panel).
  B03 KeywordMismatch       — parent's 2-column keyword-list/score-bump row
                              -> stacked column (fraud keywords panel on
                              top, score-bump panel below).
  B04 TheGateDiff           — parent's diff block, re-wrapped narrower,
                              same single-column shape, height-capped.
  B05 LiveGateComparison    — parent's rows-table panel -> narrower
                              stacked-rows panel, same real numbers; example
                              rows re-wrapped across 2 lines each.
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

        title_lines = ["The Alert That", "Trusted the", "Wrong Score"]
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
# measured audio: 22.06s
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
            "(H1) where the one",
            "gate deciding who",
            "gets an alert email",
            "checked a numeric",
            "score, and never",
            "checked the severity",
            "label this whole",
            "system already",
            "trusts — so Critical",
            "items could quietly",
            "never alert.",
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
        self.wait(19.96)


# --------------------------------------------------------------------------- #
# B02 — HOOK: parent's item/gate/email row -> stacked column.
# measured audio: 26.95s
# --------------------------------------------------------------------------- #
class B02_WrongFieldHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title_lines = ["One gate. Two fields.", "Only one gets read."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["bg"], font_size=19)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        item = T("every scraped item", color=PALETTE["bg"], font_size=15, font=MONO)
        item_panel = panel(width=item.width + 0.5, height=item.height + 0.4,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        item.move_to(item_panel.get_center())
        item_group = VGroup(item_panel, item)

        gate_lines = [
            T('"High Priority Filter":', color=PALETTE["teal_on_ink"], font_size=14,
              font=MONO, weight="BOLD"),
            T("urgency_score > 6", color=PALETTE["bg"], font_size=16, font=MONO, weight="BOLD"),
            T("impact_level: never read", color=PALETTE["crimson"], font_size=14, font=MONO),
        ]
        gate_block = VGroup(*gate_lines).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        gate_panel = panel(width=gate_block.width + 0.5, height=gate_block.height + 0.45,
                            fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        gate_block.move_to(gate_panel.get_center())
        gate_group = VGroup(gate_panel, gate_block)
        unread_box = box_around(gate_lines[2], buff=0.07, color=PALETTE["crimson"])

        email = T("Generate Email", color=PALETTE["bg"], font_size=15, font=MONO)
        email_panel = panel(width=email.width + 0.5, height=email.height + 0.4,
                             fill=PALETTE["ink"], stroke=PALETTE["sage"])
        email.move_to(email_panel.get_center())
        email_group = VGroup(email_panel, email)

        arrow1 = Arrow(UP * 0.35, DOWN * 0.35, color=PALETTE["bg"], stroke_width=3, buff=0)
        arrow2 = Arrow(UP * 0.35, DOWN * 0.35, color=PALETTE["bg"], stroke_width=3, buff=0)
        flow = VGroup(item_group, arrow1, gate_group, arrow2, email_group).arrange(DOWN, buff=0.22)

        zinger_lines = ["Two fields, two rules —", "this gate only ever", "listened to one."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["teal_on_ink"], font_size=16, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, flow, zinger).arrange(DOWN, buff=0.3)
        if block.height > 6.6:
            block.scale_to_fit_height(6.6)
        block.move_to(ORIGIN)
        unread_box.move_to(gate_lines[2].get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.1)
        self.play(FadeIn(item_group, shift=UP * 0.1), run_time=0.3)
        self.play(GrowArrow(arrow1), run_time=0.25)
        self.play(FadeIn(gate_group, shift=UP * 0.1), run_time=0.4)
        self.wait(1.2)
        self.play(Create(unread_box), run_time=0.4)
        self.wait(1.3)
        self.play(GrowArrow(arrow2), run_time=0.25)
        self.play(FadeIn(email_group, shift=UP * 0.1), run_time=0.3)
        self.wait(1.0)
        self.play(Write(zinger), run_time=0.7)
        self.wait(19.25)


# --------------------------------------------------------------------------- #
# B03 — SETUP: parent's keyword-list/score-bump row -> stacked column.
# measured audio: 28.44s
# --------------------------------------------------------------------------- #
class B03_KeywordMismatch(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Two functions.", "Two keyword lists."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=20)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        left_header = T("fraud keywords ->", color=PALETTE["teal_on_ink"],
                         font_size=13, font=MONO, weight="BOLD")
        left_header2 = T("'Critical':", color=PALETTE["teal_on_ink"],
                          font_size=13, font=MONO, weight="BOLD")
        kw_all = ["fraud,", "misrepresentation,", "ponzi,", "manipulation,",
                  "insider trading,", "scheme"]
        kw_core = {"fraud,", "manipulation,"}
        kw_mobs = []
        for w in kw_all:
            color = PALETTE["bg"] if w in kw_core else PALETTE["crimson"]
            weight = "NORMAL" if w in kw_core else "BOLD"
            kw_mobs.append(T(w, color=color, font_size=15, font=MONO, weight=weight))
        kw_block = VGroup(*kw_mobs).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        left_block = VGroup(left_header, left_header2, kw_block).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        left_panel = panel(width=left_block.width + 0.5, height=left_block.height + 0.4,
                            fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        left_block.move_to(left_panel.get_center())
        left_group = VGroup(left_panel, left_block)

        right_header = T("score bump:", color=PALETTE["teal_on_ink"], font_size=13,
                          font=MONO, weight="BOLD")
        right_line1 = T("baseline = 5", color=PALETTE["bg"], font_size=15, font=MONO)
        right_line2 = T('if "fraud" or', color=PALETTE["sage"], font_size=14, font=MONO)
        right_line3 = T('  "manipulation":', color=PALETTE["sage"], font_size=14, font=MONO)
        right_line4 = T("  score += 1", color=PALETTE["sage"], font_size=14, font=MONO)
        right_line5 = T("  (only 2 words)", color=PALETTE["sage"], font_size=13, font=MONO)
        right_block = VGroup(right_header, right_line1, right_line2, right_line3, right_line4,
                              right_line5).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        right_panel = panel(width=right_block.width + 0.5, height=right_block.height + 0.4,
                             fill=PALETTE["ink"], stroke=PALETTE["sage"])
        right_block.move_to(right_panel.get_center())
        right_group = VGroup(right_panel, right_block)

        stack = VGroup(left_group, right_group).arrange(DOWN, buff=0.22)

        caption_lines = ['"Ponzi scheme" ->', "Critical, score never", "moves past 5-6."]
        caption = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=16)) for l in caption_lines
        ]).arrange(DOWN, buff=0.1)

        extra_words = VGroup(*[m for w, m in zip(kw_all, kw_mobs) if w not in kw_core])
        extra_box = box_around(extra_words, buff=0.08, color=PALETTE["crimson"])

        full_block = VGroup(title, stack, caption, extra_box)
        block = VGroup(title, stack, caption).arrange(DOWN, buff=0.3)
        if block.height > 6.6:
            block.scale_to_fit_height(6.6)
        block.move_to(ORIGIN)
        extra_box.move_to(extra_words.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(0.9)
        self.play(Create(left_panel), run_time=0.3)
        self.play(FadeIn(left_block), run_time=0.6)
        self.wait(1.3)
        self.play(Create(extra_box), run_time=0.4)
        self.wait(1.2)
        self.play(FadeIn(right_group, shift=UP * 0.1), run_time=0.5)
        self.wait(1.4)
        self.play(FadeIn(caption, shift=UP * 0.1), run_time=0.4)
        self.wait(20.94)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: narrower single column, height-capped.
# measured audio: 26.02s
# --------------------------------------------------------------------------- #
class B04_TheGateDiff(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["One field swapped.", "Nothing else."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=20)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        minus_line1 = T('- "number": urgency_score', color=PALETTE["crimson"], font_size=14,
                        font=MONO, weight="BOLD")
        minus_line2 = T('-   > 6', color=PALETTE["crimson"], font_size=14, font=MONO, weight="BOLD")
        minus_lines = VGroup(minus_line1, minus_line2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        minus_box = box_around(minus_lines, buff=0.07, color=PALETTE["crimson"])
        minus_box._qc_intentional = True
        minus_block = VGroup(minus_lines, minus_box)

        plus_line1 = T('+ "string": impact_level', color=PALETTE["sage"], font_size=14,
                       font=MONO, weight="BOLD")
        plus_line2 = T('+   regex "^(Critical|', color=PALETTE["sage"], font_size=13,
                       font=MONO, weight="BOLD")
        plus_line3 = T('+   High)$"', color=PALETTE["sage"], font_size=13, font=MONO, weight="BOLD")
        plus_lines = VGroup(plus_line1, plus_line2, plus_line3).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        plus_box = box_around(plus_lines, buff=0.07, color=PALETTE["sage"])
        plus_box._qc_intentional = True
        plus_block = VGroup(plus_lines, plus_box)

        unchanged = T('"boolean": llm_downgrade', color=PALETTE["bg"], font_size=13, font=MONO)
        unchanged1b = T("  = false", color=PALETTE["bg"], font_size=13, font=MONO)
        unchanged2 = T('combineOperation: "all"', color=PALETTE["bg"], font_size=14, font=MONO)

        diff_block = VGroup(minus_block, plus_block, unchanged, unchanged1b, unchanged2).arrange(
            DOWN, buff=0.22, aligned_edge=LEFT)

        diff_panel = panel(width=diff_block.width + 0.5, height=diff_block.height + 0.4,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)

        footnote_lines = ["llm_downgrade + combine-", "Operation: untouched,", "still ANDed in."]
        footnote = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=15)) for l in footnote_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, diff_group, footnote).arrange(DOWN, buff=0.32)
        if block.height > 6.6:
            block.scale_to_fit_height(6.6)
        block.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(0.9)
        self.play(Create(diff_panel), run_time=0.3)
        self.play(FadeIn(minus_lines), run_time=0.3)
        self.play(Create(minus_box), run_time=0.3)
        self.wait(1.1)
        self.play(FadeIn(plus_lines), run_time=0.4)
        self.play(Create(plus_box), run_time=0.3)
        self.wait(1.1)
        self.play(FadeIn(unchanged), FadeIn(unchanged1b), FadeIn(unchanged2), run_time=0.4)
        self.wait(1.2)
        self.play(FadeIn(footnote, shift=UP * 0.1), run_time=0.4)
        self.wait(18.82)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: parent's rows-table -> narrower stacked-rows panel.
# measured audio: 29.93s
# --------------------------------------------------------------------------- #
class B05_LiveGateComparison(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Ran against the live", "DB. 411 rows."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=19)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        def row(label_lines, result, color):
            lab = VGroup(*[
                T(l, color=PALETTE["bg"], font_size=13, font=MONO) for l in label_lines
            ]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            res = T(result, color=color, font_size=17, font=MONO, weight="BOLD")
            return VGroup(lab, res).arrange(DOWN, buff=0.1, aligned_edge=LEFT)

        rows = VGroup(
            row(["Old gate:", "urgency_score > 6"], "119 pass", PALETTE["crimson"]),
            row(["New gate:", "impact_level Crit/High"], "131 pass", PALETTE["sage"]),
            row(["Newly incl. / excl.:"], "12 / 0", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        rows_panel = panel(width=rows.width + 0.5, height=rows.height + 0.4,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        example_header = T("2 of 12 newly included:", color=PALETTE["teal_on_ink"],
                            font_size=13, font=MONO, weight="BOLD")
        ex1a = T('id 153 Critical score 5', color=PALETTE["bg"], font_size=12, font=MONO)
        ex1b = T('"...Insider Trading Scheme"', color=PALETTE["bg"], font_size=12, font=MONO)
        ex2a = T('id 322 Critical score 6', color=PALETTE["bg"], font_size=12, font=MONO)
        ex2b = T('"...$4M Ponzi fraud scheme"', color=PALETTE["bg"], font_size=12, font=MONO)
        example_block = VGroup(example_header, ex1a, ex1b, ex2a, ex2b).arrange(
            DOWN, buff=0.14, aligned_edge=LEFT)
        example_panel = panel(width=example_block.width + 0.5, height=example_block.height + 0.4,
                               fill=PALETTE["ink"], stroke=PALETTE["gold"])
        example_block.move_to(example_panel.get_center())
        example_group = VGroup(example_panel, example_block)

        totals_lines = ["strict superset —", "a widening, never", "a trade-off"]
        totals = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=18, weight="BOLD")) for l in totals_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, rows_group, example_group, totals).arrange(DOWN, buff=0.3)
        if block.height > 6.7:
            block.scale_to_fit_height(6.7)
        block.move_to(ORIGIN)

        new_row_box = box_around(rows[1], buff=0.08, color=PALETTE["sage"])
        new_row_box.move_to(rows[1].get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.1)
        self.play(FadeIn(rows_group, shift=UP * 0.1), run_time=0.4)
        self.wait(1.5)
        self.play(Create(new_row_box), run_time=0.3)
        self.wait(1.0)
        self.play(FadeIn(example_group, shift=UP * 0.1), run_time=0.5)
        self.wait(1.6)
        self.play(FadeIn(totals, shift=UP * 0.1), run_time=0.4)
        self.wait(22.63)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: 2 cards, side by side -> stacked column.
# measured audio: 28.34s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=24, weight="BOLD"))

        def limit_card(heading_lines, lines, color):
            head = VGroup(*[
                fit(T(l, color=color, font_size=15, weight="BOLD")) for l in heading_lines
            ]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=13)) for l in lines
            ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            bg = panel(width=3.5, height=content.height + 0.45, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            ["1. Scoring itself is", "out of scope here"],
            ["determineImpactLevel()", "and the urgency-score", "keyword lists (G1/D1's", "domain) are unchanged."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            ["2. Committed locally,", "not pushed yet"],
            ["Commit ea887d4 sits on", "this feature branch, on", "top of G1 — NOT pushed", "to the fork remote."],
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
        self.wait(20.24)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: statement card, narrower.
# measured audio: 12.58s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = ["A gate is only", "as good as the", "field it reads."]
        line2 = [
            "Checking a number",
            "that's supposed to",
            "track severity isn't",
            "the same as checking",
            "severity.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=31)) for l in lines
        ]).arrange(DOWN, buff=0.3)
        bottom = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=24, weight="BOLD")) for l in line2
        ]).arrange(DOWN, buff=0.22)

        content = VGroup(top, bottom).arrange(DOWN, buff=0.75).move_to(ORIGIN)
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
        self.wait(9.78)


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
