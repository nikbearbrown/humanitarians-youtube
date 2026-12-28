"""
Vertical (9:16, native-portrait) Manim scenes for
2026-12-15-training-serving-skew / "Training-Serving Skew: When Two Copies
of the Same Logic Quietly Disagree" -- the full-length companion built for
`./art vertical` (NOT a Shorts-style crop/cut of the landscape master; see
RENDER-TARGETS.md §3 and PIPELINE-SAFETY.md's "Isolated portrait companions"
section).

This is a true portrait RE-LAYOUT of all 10 landscape beats (../scenes.py),
not a crop: every panel/row/card below is re-composed for a tall, narrow
canvas -- narrower max widths (MAX_W), label-over-value STACKING instead of
label-beside-value rows (a portrait canvas has much less horizontal room
than vertical), and frame/panel dimensions pre-emptively capped so nothing
overflows a 2160x3840 safe area. Same content, same claims, same sourcing as
../scenes.py and ../FACTCHECK.md -- only the composition changes per aspect.

TIMING STATUS -- AUDIO-LOCKED: every self.wait() value below is tuned to this
beat's *measured* Kokoro af_bella actual_duration_s (beat_sheet.json),
matching ../scenes.py's own values beat-for-beat (23.26/33.48/30.53/31.92/
31.94/33.10/30.26/14.42/1.51s for B01-B09; B00 is a fixed 4.0s silent track).
Narration was generated directly by a human operator in their own foreground
session on 2026-12-16, after this session's own earlier attempts were
correctly declined by Claude Code's auto-mode oversight classifier pending
genuine human involvement -- see BUILD-LOG.md / FRICTIONAL.md for the full,
honest account of that sequence. Durations were independently re-verified
against the real mp3 files via ffprobe before being applied here.

See ../scenes.py's own module docstring for the full per-beat class list,
sourcing notes, and the training-serving-skew / mycroft-J1 real-world-note
background -- not repeated here.
"""

from manim import *
import numpy as np

# PORTRAIT FRAME-WIDTH FIX (real bug, found and fixed during this build):
# Manim does NOT auto-derive the logical config.frame_width from a portrait
# pixel resolution passed via `-r 2160,3840` -- config.pixel_width/height
# update, config.aspect_ratio correctly becomes 0.5625, but config.frame_width
# silently stays at its 16:9 default (14.222...) unless set explicitly. Left
# unfixed, every mobject's coordinates are placed in a logical frame nearly
# 3.2x too WIDE for the actual tall canvas, so real content renders as a tiny,
# centered island with enormous letterboxing -- confirmed via GATE V, which
# caught this as a genuine, uniform ~5-9% canvas-fill MAJOR defect across all
# 10 beats on first render (see BUILD-LOG.md). Matches the same fix
# `runtime/qc/manim_layout_audit.py` applies for its own portrait probes
# (frame_height=8.0, frame_width=4.5). Must run before any Scene's construct()
# computes geometry, hence placed here at import time, right after pixel
# config is known.
if config.pixel_height > config.pixel_width:
    config.frame_height = 8.0
    config.frame_width = config.frame_height * (config.pixel_width / config.pixel_height)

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
MAX_W = 3.4   # portrait safe-width cap -- narrower than landscape's ~11.6-12.6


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
        width=min(width, 3.8), height=min(height, 6.8), corner_radius=corner_radius,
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


def stat_row(label, value, label_color, value_color, font_size=20, value_font_size=None):
    """Portrait idiom: label STACKED OVER value (never side-by-side) --
    there isn't enough horizontal room on a narrow canvas for the landscape
    file's beside-each-other arrangement."""
    value_font_size = value_font_size or font_size
    label_t = fit(T(label, color=label_color, font_size=font_size - 2, font=MONO, weight="BOLD"))
    value_t = fit(T(value, color=value_color, font_size=value_font_size, font=MONO, weight="BOLD"))
    return VGroup(label_t, value_t).arrange(DOWN, buff=0.12, aligned_edge=LEFT)


def metric_panel(label_text, label_color, row_group, fill, stroke, buff=0.3):
    label = fit(T(label_text, color=label_color, font_size=16, font=MONO, weight="BOLD"))
    content = VGroup(label, row_group).arrange(DOWN, buff=0.28)
    box = panel(width=content.width + 0.7, height=content.height + 0.5,
                fill=fill, stroke=stroke, corner_radius=0.15, opacity=1.0)
    box.move_to(content.get_center())
    return VGroup(box, content), box, content


def code_block(file_label, code_lines, code_color):
    lbl = fit(T(file_label, color=PALETTE["sage"], font_size=13, font=MONO))
    lines = VGroup(*[
        fit(T(l, color=code_color, font_size=16, font=MONO, weight="BOLD"), MAX_W) for l in code_lines
    ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    return VGroup(lbl, lines).arrange(DOWN, buff=0.1, aligned_edge=LEFT)


class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title_line1 = fit(T("Training-Serving", color=PALETTE["ink"], font_size=34, weight="BOLD"))
        title_line2 = fit(T("Skew:", color=PALETTE["ink"], font_size=34, weight="BOLD"))
        title_line3 = fit(T("When Two Copies of the", color=PALETTE["ink"], font_size=24, weight="BOLD"))
        title_line4 = fit(T("Same Logic Quietly Disagree", color=PALETTE["ink"], font_size=24, weight="BOLD"))
        title = VGroup(title_line1, title_line2, title_line3, title_line4).arrange(DOWN, buff=0.28)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)
        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=26))
        VGroup(top_rule, title, bottom_rule, handle).arrange(DOWN, buff=0.7).move_to(ORIGIN)
        frame = panel(width=3.6, height=6.6, fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)
        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.6)
        self.play(Create(bottom_rule), FadeIn(handle, shift=UP * 0.1), run_time=0.4)
        self.wait(2.4)


class B01_ExecSummary(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        top_rule = Line(LEFT * 1.4, RIGHT * 1.4, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 1.4, RIGHT * 1.4, color=PALETTE["gold"], stroke_width=3)
        badge = Circle(radius=0.5, color=PALETTE["teal"], fill_color=PALETTE["teal"], fill_opacity=0.15, stroke_width=3)
        initials = T("SPJ", color=PALETTE["teal"], font_size=26, font=MONO, weight="BOLD")
        initials.move_to(badge.get_center())
        badge_group = VGroup(badge, initials)
        name = fit(T("Sai Pranavi J.", color=PALETTE["ink"], font_size=32, weight="BOLD"))
        role = fit(T("Humanitarians AI Fellow", color=PALETTE["slate"], font_size=18))
        name_block = VGroup(badge_group, name, role).arrange(DOWN, buff=0.18)
        summary_lines = [
            "This video: training-serving skew",
            "— the same feature or logic,",
            "computed twice, that was meant",
            "to stay identical but drifted",
            "apart, and why production ML",
            "teams treat it as a named hazard.",
        ]
        summary = VGroup(*[fit(T(l, color=PALETTE["ink"], font_size=22)) for l in summary_lines]).arrange(DOWN, buff=0.14)
        VGroup(top_rule, name_block, summary, bottom_rule).arrange(DOWN, buff=0.5).move_to(ORIGIN)
        frame = panel(width=3.6, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)
        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(VGroup(name, role), shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        self.wait(21.16)


class B02_TwoImplementationsHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]
        title = fit(T("One feature.", color=PALETTE["bg"], font_size=28))
        title2 = fit(T("Two implementations.", color=PALETTE["bg"], font_size=28))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.1)
        title_block.to_edge(UP, buff=0.5)
        self.play(Write(title_block), run_time=0.5)
        self.wait(0.4)

        rows = VGroup(
            stat_row("TRAINING (OFFLINE):", "batch job, history", PALETTE["bg"], PALETTE["teal_on_ink"], font_size=15),
            stat_row("SERVING (ONLINE):", "live, request time", PALETTE["bg"], PALETTE["sage"], font_size=15),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "TWO IMPLEMENTATIONS", PALETTE["gold"], rows, fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title_block, DOWN, buff=0.5)
        self.play(Create(panel_box), run_time=0.4)
        self.wait(0.17)
        self.play(FadeIn(panel_content, lag_ratio=0.12), run_time=0.8)
        self.wait(0.7)

        trend = fit(T("TODAY: BOTH AGREE", color=PALETTE["gold"], font_size=18, font=MONO, weight="BOLD"))
        trend.next_to(panel_group, DOWN, buff=0.45)
        self.play(FadeIn(trend), run_time=0.4)
        self.wait(0.4)

        looks_good = fit(T("'SAME FEATURE' AND 'TWO", color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD"))
        correct_tag = fit(T("COPIES THAT MATCH' DIFFER", color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD"))
        text_block = VGroup(looks_good, correct_tag).arrange(DOWN, buff=0.15)
        text_block.next_to(trend, DOWN, buff=0.35)
        self.play(FadeIn(text_block), run_time=0.5)
        self.wait(0.4)

        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule.next_to(text_block, DOWN, buff=0.35)
        same_tag = fit(T("NO SHARED FUNCTION.", color=PALETTE["sage"], font_size=16, font=MONO))
        same_tag.next_to(bottom_rule, DOWN, buff=0.3)
        self.play(Create(bottom_rule), FadeIn(same_tag), run_time=0.4)
        self.wait(0.3)

        qmark = T("?", color=PALETTE["gold"], font_size=150, weight="BOLD")
        overlay_line1 = fit(T("Same feature.", color=PALETTE["bg"], font_size=38, weight="BOLD"))
        overlay_line2 = fit(T("Or two implementations", color=PALETTE["bg"], font_size=28, weight="BOLD"))
        overlay_line3 = fit(T("that match today?", color=PALETTE["bg"], font_size=28, weight="BOLD"))
        overlay_text = VGroup(overlay_line1, overlay_line2, overlay_line3).arrange(DOWN, buff=0.22)
        disambig = fit(T("(Not a general duplicated-rule", color=PALETTE["sage"], font_size=16))
        disambig2 = fit(T("smell — see last week. ML's", color=PALETTE["sage"], font_size=16))
        disambig3 = fit(T("own named term.)", color=PALETTE["sage"], font_size=16))
        disambig_block = VGroup(disambig, disambig2, disambig3).arrange(DOWN, buff=0.1)
        top_rule2 = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=3)
        bottom_rule2 = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=3)
        overlay = VGroup(top_rule2, qmark, overlay_text, disambig_block, bottom_rule2).arrange(DOWN, buff=0.85).move_to(ORIGIN)

        content_group = VGroup(title_block, panel_group, trend, text_block, bottom_rule, same_tag)
        self.play(FadeOut(content_group), run_time=0.5)
        self.play(FadeIn(overlay, scale=1.1), run_time=0.6)
        self.wait(0.3)
        self.play(FadeIn(disambig_block), run_time=0.3)
        self.wait(26.41)


class B03_ThreeSkewTypesFramework(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = fit(T("Three named kinds", color=PALETTE["ink"], font_size=24, weight="BOLD"))
        title2 = fit(T("of skew, first:", color=PALETTE["ink"], font_size=24, weight="BOLD"))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.08)
        title_block.to_edge(UP, buff=0.55)
        self.play(Write(title_block), run_time=0.5)
        self.wait(0.5)

        def test_card(num, head, body_text):
            badge = Square(side_length=0.42, color=PALETTE["teal"], stroke_width=3, fill_color=PALETTE["teal"], fill_opacity=0.12)
            badge_num = T(str(num), color=PALETTE["teal"], font_size=18, font=MONO, weight="BOLD")
            badge_num.move_to(badge.get_center())
            head_t = fit(T(head, color=PALETTE["teal"], font_size=20, weight="BOLD"))
            head_row = VGroup(VGroup(badge, badge_num), head_t).arrange(RIGHT, buff=0.2)
            body_t = fit(T(body_text, color=PALETTE["ink"], font_size=15))
            row = VGroup(head_row, body_t).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            body_t.align_to(head_t, LEFT)
            return row

        card1 = test_card(1, "Schema Skew", "Training/serving inputs don't share one schema.")
        card2 = test_card(2, "Feature Skew", "Inputs agree; feature CODE differs between paths.")
        card3 = test_card(3, "Distribution Skew", "Code is identical; serving's stats have drifted.")

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        list_panel = panel(width=cards.width + 0.6, height=cards.height + 0.8,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN)
        cards.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.wait(0.2)
        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(5.0)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(6.0)
        self.play(FadeIn(card3, shift=UP * 0.1), run_time=0.5)
        self.wait(7.0)

        closing = fit(T("B04 is a feature skew.", color=PALETTE["gold"], font_size=18, weight="BOLD"))
        closing.to_edge(DOWN, buff=0.6)
        self.play(Write(closing), run_time=0.5)
        self.wait(8.93)


class B04_RecencyScoreSkew(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]
        title = fit(T("Two implementations,", color=PALETTE["bg"], font_size=22, weight="BOLD"))
        title2 = fit(T("one intended feature.", color=PALETTE["bg"], font_size=22, weight="BOLD"))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.08)
        title_block.to_edge(UP, buff=0.5)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.next_to(title_block, DOWN, buff=0.2)
        self.play(Write(title_block), Create(top_rule), run_time=0.5)
        self.wait(1.2)

        panel_label = fit(T("20 CUSTOMERS — REAL RUN", color=PALETTE["gold"], font_size=14, font=MONO, weight="BOLD"))
        panel_label.next_to(top_rule, DOWN, buff=0.3)
        self.play(FadeIn(panel_label), run_time=0.3)

        req1_row = stat_row("ORDINARY (14):", "AGREE 14/14", PALETTE["bg"], PALETTE["teal_on_ink"], font_size=16)
        req2_row = stat_row("NO-HISTORY (6):", "SERVE FILLS 0", PALETTE["bg"], PALETTE["gold"], font_size=16)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        box = panel(width=rows.width + 0.6, height=rows.height + 0.4, fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"], corner_radius=0.15, opacity=1.0)
        box.next_to(panel_label, DOWN, buff=0.25)
        rows.move_to(box.get_center())
        self.play(Create(box), FadeIn(rows, lag_ratio=0.1), run_time=0.8)
        self.wait(1.9)

        pressure = stat_row("TRAINING (NO HISTORY):", "999 (MAX STALE)", PALETTE["sage"], PALETTE["gold"], font_size=15)
        pressure.next_to(box, DOWN, buff=0.4)
        self.play(FadeIn(pressure), run_time=0.4)
        self.wait(1.5)

        rank_before = stat_row("SERVING (NO HISTORY):", "[EXPECTED: 999]", PALETTE["sage"], PALETTE["sage"], font_size=15)
        rank_before.next_to(pressure, DOWN, buff=0.4)
        self.play(FadeIn(rank_before), run_time=0.4)
        self.wait(1.5)

        rank_after_val = T("[ACTUAL: 0, 6/6]", color=PALETTE["crimson"], font_size=15, font=MONO, weight="BOLD")
        rank_after_val.move_to(rank_before[1].get_center())
        self.play(FadeOut(rank_before[1]), FadeIn(rank_after_val), run_time=0.4)
        self.wait(1.5)

        gap_tag = fit(T("AGREES TODAY —", color=PALETTE["crimson"], font_size=15, font=MONO, weight="BOLD"))
        gap_tag2 = fit(T("NOT THE SAME CODE", color=PALETTE["crimson"], font_size=15, font=MONO, weight="BOLD"))
        gap_block = VGroup(gap_tag, gap_tag2).arrange(DOWN, buff=0.08)
        gap_block.next_to(rank_before, DOWN, buff=0.4)
        gap_box = box_around(gap_block, buff=0.14, color=PALETTE["crimson"])
        self.play(FadeIn(gap_block), run_time=0.3)
        self.play(Create(gap_box), run_time=0.3)
        self.wait(1.7)

        closing = fit(T("Same customer, opposite signals.", color=PALETTE["gold"], font_size=16))
        closing.to_edge(DOWN, buff=0.55)
        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.next_to(closing, UP, buff=0.2)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        self.wait(18.72)


class B05_SharedFeatureHolds(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = fit(T("Same customers — one", color=PALETTE["ink"], font_size=21, weight="BOLD"))
        title2 = fit(T("shared function now.", color=PALETTE["ink"], font_size=21, weight="BOLD"))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.08)
        title_block.to_edge(UP, buff=0.5)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["slate"], stroke_width=2.5)
        top_rule.next_to(title_block, DOWN, buff=0.2)
        self.play(Write(title_block), Create(top_rule), run_time=0.5)
        self.wait(0.9)

        panel_label = fit(T("BOTH CALL compute_recency_score()", color=PALETTE["slate"], font_size=12, font=MONO, weight="BOLD"))
        panel_label.next_to(top_rule, DOWN, buff=0.3)
        self.play(FadeIn(panel_label), run_time=0.3)

        req1_row = stat_row("ORDINARY (14):", "AGREE 14/14", PALETTE["ink"], PALETTE["teal"], font_size=16)
        req2_row = stat_row("NO-HISTORY (6):", "NOW AGREE 6/6", PALETTE["ink"], PALETTE["teal"], font_size=16)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        box = panel(width=rows.width + 0.6, height=rows.height + 0.4, fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        box.next_to(panel_label, DOWN, buff=0.25)
        rows.move_to(box.get_center())
        self.play(Create(box), FadeIn(rows, lag_ratio=0.1), run_time=0.8)
        self.wait(1.4)

        pressure = stat_row("SKEW ACROSS ALL 20:", "0 / 20", PALETTE["teal"], PALETTE["slate"], font_size=16)
        pressure.next_to(box, DOWN, buff=0.4)
        self.play(FadeIn(pressure), run_time=0.4)
        self.wait(1.1)

        rank = stat_row("WHY ZERO:", "ONE FUNCTION, A GUARANTEE", PALETTE["teal"], PALETTE["slate"], font_size=14)
        rank.next_to(pressure, DOWN, buff=0.4)
        self.play(FadeIn(rank), run_time=0.4)
        self.wait(2.1)

        caught_tag = fit(T("ONE DEFINITION —", color=PALETTE["teal"], font_size=15, font=MONO, weight="BOLD"))
        caught_tag2 = fit(T("CANNOT SKEW", color=PALETTE["teal"], font_size=15, font=MONO, weight="BOLD"))
        caught_block = VGroup(caught_tag, caught_tag2).arrange(DOWN, buff=0.08)
        caught_block.next_to(rank, DOWN, buff=0.4)
        caught_box = box_around(caught_block, buff=0.14, color=PALETTE["teal"])
        self.play(FadeIn(caught_block), run_time=0.3)
        self.play(Create(caught_box), run_time=0.3)
        self.wait(1.3)

        closing = fit(T("One place, both pipelines change.", color=PALETTE["ink"], font_size=15))
        closing.to_edge(DOWN, buff=0.55)
        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["slate"], stroke_width=2.5)
        bottom_rule.next_to(closing, UP, buff=0.2)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        self.wait(21.64)


class B06_RegIntelRealWorldNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = fit(T("A real gap —", color=PALETTE["ink"], font_size=22, weight="BOLD"))
        title2 = fit(T("fixed today.", color=PALETTE["ink"], font_size=22, weight="BOLD"))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.08)
        title_block.to_edge(UP, buff=0.5)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.next_to(title_block, DOWN, buff=0.2)
        self.play(Write(title_block), Create(top_rule), run_time=0.5)
        self.wait(0.6)

        file_tag = fit(T("Generate HTML Report node (J1)", color=PALETTE["slate"], font_size=14, font=MONO, weight="BOLD"))
        file_tag.next_to(top_rule, DOWN, buff=0.3)
        self.play(FadeIn(file_tag), run_time=0.4)
        self.wait(0.6)

        block1 = code_block("BEFORE (J1's stale copy)", [
            "items.filter(i =>", "  i.json.urgency_score > 6)",
        ], PALETTE["crimson"])
        block2 = code_block("AFTER (J1's fix, today)", [
            "items.filter(i =>", "  i.json.impact_level ===", "  'Critical' || 'High')",
        ], PALETTE["teal"])
        code_rows = VGroup(block1, block2).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        code_panel = panel(width=code_rows.width + 0.6, height=code_rows.height + 0.5, fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.15, opacity=1.0)
        code_panel.next_to(file_tag, DOWN, buff=0.3)
        code_rows.move_to(code_panel.get_center())

        self.play(Create(code_panel), run_time=0.4)
        self.play(FadeIn(block1, shift=UP * 0.08), run_time=0.5)
        box12 = box_around(block1, buff=0.1, color=PALETTE["crimson"])
        self.play(Create(box12), run_time=0.3)
        self.wait(1.8)
        self.play(FadeIn(block2, shift=UP * 0.08), run_time=0.5)
        box34 = box_around(block2, buff=0.1, color=PALETTE["teal_on_ink"])
        self.play(Create(box34), run_time=0.3)
        self.wait(2.0)

        tag1 = fit(T("411 ROWS: 119 → 131", color=PALETTE["gold"], font_size=13, font=MONO, weight="BOLD"))
        tag1.next_to(code_panel, DOWN, buff=0.3)
        self.play(FadeIn(tag1), run_time=0.4)
        self.wait(1.9)

        tag2 = fit(T("12-ROW GAP · 0 EXCLUDED", color=PALETTE["sage"], font_size=13, font=MONO, weight="BOLD"))
        tag2.next_to(tag1, DOWN, buff=0.2)
        self.play(FadeIn(tag2), run_time=0.4)
        self.wait(1.7)

        closing = fit(T("A 4th copy — fixed today.", color=PALETTE["ink"], font_size=15))
        closing.to_edge(DOWN, buff=0.55)
        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.next_to(closing, UP, buff=0.2)
        self.play(FadeIn(closing, shift=UP * 0.1), Create(bottom_rule), run_time=0.4)
        self.wait(20.4)


class B07_SkewAuditChecklist(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title = fit(T("Try this today:", color=PALETTE["ink"], font_size=24))
        title.to_edge(UP, buff=0.55)
        self.play(Write(title), run_time=0.5)
        self.wait(0.6)

        def checklist_item(text):
            box = Square(side_length=0.6, color=PALETTE["teal"], stroke_width=4, fill_opacity=0)
            check = fit(T(text, color=PALETTE["ink"], font_size=16))
            row = VGroup(box, check).arrange(DOWN, buff=0.15)
            return row, box

        row1, box1 = checklist_item("Find a feature/rule computed twice.")
        row2, box2 = checklist_item("One shared function, or two copies?")
        row3, box3 = checklist_item("Collapse to one source, don't remind.")

        items = VGroup(row1, row2, row3).arrange(DOWN, buff=0.55)
        list_panel = panel(width=items.width + 0.8, height=items.height + 0.6,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN)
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
        self.wait(8.0)
        self.play(Create(mark2), run_time=0.3)
        self.wait(8.0)
        self.play(Create(mark3), run_time=0.3)
        self.wait(8.0)

        closing1 = fit(T("Don't remind — share", color=PALETTE["ink"], font_size=16))
        closing2 = fit(T("the definition instead.", color=PALETTE["ink"], font_size=16))
        closing_block = VGroup(closing1, closing2).arrange(DOWN, buff=0.1)
        closing_block.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(closing_block, shift=UP * 0.1), run_time=0.4)
        self.wait(2.06)


class B08_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]
        line1 = fit(T("Two implementations of", color=PALETTE["bg"], font_size=26, weight="BOLD"))
        line1b = fit(T("the same feature are", color=PALETTE["bg"], font_size=26, weight="BOLD"))
        line1c = fit(T("already broken.", color=PALETTE["bg"], font_size=26, weight="BOLD"))
        line2 = fit(T("It was never if they'd", color=PALETTE["gold"], font_size=22))
        line2b = fit(T("skew — only when, and", color=PALETTE["gold"], font_size=22))
        line2c = fit(T("whether anyone noticed.", color=PALETTE["gold"], font_size=22, weight="BOLD"))

        block1 = VGroup(line1, line1b, line1c).arrange(DOWN, buff=0.34)
        block2 = VGroup(line2, line2b, line2c).arrange(DOWN, buff=0.32)
        content = VGroup(block1, block2).arrange(DOWN, buff=1.15).move_to(ORIGIN)

        frame = panel(width=content.width + 0.8, height=content.height + 1.3, fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)
        frame.move_to(content.get_center())

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(block1, shift=UP * 0.1), run_time=0.6)
        self.wait(1.6)
        self.play(FadeIn(block2, shift=UP * 0.1), run_time=0.6)
        self.wait(1.2)

        question_box = box_around(block2, buff=0.16, color=PALETTE["gold"])
        self.play(Create(question_box), run_time=0.3)
        self.wait(9.82)


class B09_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=62))
        accent = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)
        fixed_line = fit(T("explained with", color=PALETTE["ink"], font_size=38))
        fixed_line2 = fit(T("Claude Code", color=PALETTE["ink"], font_size=38))
        tagline = fit(T("in for", color=PALETTE["ink"], font_size=32))
        tagline2 = fit(T("Sai Pranavi J.", color=PALETTE["ink"], font_size=32))
        fixed_block = VGroup(fixed_line, fixed_line2).arrange(DOWN, buff=0.18)
        tagline_block = VGroup(tagline, tagline2).arrange(DOWN, buff=0.18)
        content = VGroup(handle, accent, fixed_block, tagline_block).arrange(DOWN, buff=1.0).move_to(ORIGIN)

        frame_w = min(content.width + 1.0, 3.8)
        frame_h = min(content.height + 1.4, 7.0)
        frame = panel(width=frame_w, height=frame_h, fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.5)
        self.wait(1.01)
