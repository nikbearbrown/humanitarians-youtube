"""
Vertical (9:16, native-portrait) Manim scenes for 2026-12-23-floor-effects /
"Floor Effects: When a Measurement's Minimum Erases the Category Below It" --
the full-length companion built for `./art vertical` (NOT a Shorts-style
crop/cut of the landscape master; see RENDER-TARGETS.md Sec.3).

This is a true portrait RE-LAYOUT of all 10 landscape beats (../scenes.py),
not a crop: every panel/row/card below is re-composed for a tall, narrow
canvas -- narrower max widths (MAX_W), label-over-value STACKING instead of
label-beside-value rows, side-by-side cards turned into a stacked DOWN list,
and frame/panel dimensions pre-emptively capped so nothing overflows a
2160x3840 safe area. Same content, same claims, same sourcing as ../scenes.py
and ../FACTCHECK.md -- only the composition changes per aspect.

TIMING STATUS -- AUDIO-LOCKED: every self.wait() value below matches
../scenes.py's own values beat-for-beat (same measured Kokoro af_bella
actual_duration_s, same mp3 files, copied verbatim into vertical/mp3/) --
the choreography (number/order of self.play() steps) is unchanged per beat,
only the spatial layout and font sizes differ, so the same arithmetic holds.

See ../scenes.py's own module docstring for the full per-beat class list,
sourcing notes, and the floor-effects / mycroft-K1 real-world hook
background -- not repeated here.
"""

from manim import *
import numpy as np

# PORTRAIT FRAME-WIDTH FIX (checked explicitly before rendering, per this
# project's house rule): Manim does NOT auto-derive the logical
# config.frame_width from a portrait pixel resolution passed via
# `-r 2160,3840` -- config.pixel_width/height update, config.aspect_ratio
# correctly becomes 0.5625, but config.frame_width silently stays at its
# 16:9 default (14.222...) unless set explicitly. Left unfixed, every
# mobject's coordinates are placed in a logical frame nearly 3.2x too WIDE
# for the actual tall canvas, producing a tiny, centered island on an
# otherwise-empty canvas (the exact bug this fellow's sibling reel's
# BUILD-LOG.md documents hitting and fixing on 2026-12-16). Matches the same
# fix `runtime/qc/manim_layout_audit.py` applies for its own portrait probes
# (frame_height=8.0, frame_width=4.5). Must run before any Scene's
# construct() computes geometry, hence placed here at import time, right
# after pixel config is known.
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
    """Portrait idiom: label STACKED OVER value (never side-by-side)."""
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


# --------------------------------------------------------------------------- #
# B00 -- TITLE (silent, 4.127347s target)
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        title_line1 = fit(T("Floor Effects:", color=PALETTE["ink"], font_size=32, weight="BOLD"))
        title_line2 = fit(T("When a Measurement's", color=PALETTE["ink"], font_size=22, weight="BOLD"))
        title_line3 = fit(T("Minimum Erases the", color=PALETTE["ink"], font_size=22, weight="BOLD"))
        title_line4 = fit(T("Category Below It", color=PALETTE["ink"], font_size=22, weight="BOLD"))
        title = VGroup(title_line1, title_line2, title_line3, title_line4).arrange(DOWN, buff=0.26)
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
        self.wait(2.527347)


# --------------------------------------------------------------------------- #
# B01 -- EXEC-SUMMARY (20.76s target)
# --------------------------------------------------------------------------- #
class B01_ExecSummary(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        top_rule = Line(LEFT * 1.4, RIGHT * 1.4, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 1.4, RIGHT * 1.4, color=PALETTE["gold"], stroke_width=3)

        badge = Circle(radius=0.4, color=PALETTE["teal"], fill_color=PALETTE["teal"], fill_opacity=0.15, stroke_width=3)
        initials = T("SPJ", color=PALETTE["teal"], font_size=22, font=MONO, weight="BOLD")
        initials.move_to(badge.get_center())
        badge_group = VGroup(badge, initials)

        name = fit(T("Sai Pranavi J.", color=PALETTE["ink"], font_size=28, weight="BOLD"))
        role = fit(T("Humanitarians AI Fellow", color=PALETTE["slate"], font_size=17))
        name_block = VGroup(badge_group, name, role).arrange(DOWN, buff=0.18)

        summary_lines = [
            "This video: floor effects —",
            "a named problem in",
            "psychometrics and",
            "measurement design. An",
            "instrument's own lowest",
            "possible score sits at or",
            "above a category's real",
            "boundary, compressing real",
            "variation out of sight.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=18)) for l in summary_lines
        ]).arrange(DOWN, buff=0.1)

        VGroup(top_rule, name_block, summary, bottom_rule).arrange(DOWN, buff=0.35).move_to(ORIGIN)

        frame = panel(width=3.6, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(name_block, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        self.wait(18.66)


# --------------------------------------------------------------------------- #
# B02 -- HOOK (22.34s target)
# --------------------------------------------------------------------------- #
class B02_TheImpossibleZero(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Four severity tiers.", color=PALETTE["bg"], font_size=24))
        title2 = fit(T("One of them is empty.", color=PALETTE["bg"], font_size=24))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.08)
        title_block.to_edge(UP, buff=0.5)
        self.play(Write(title_block), run_time=0.5)
        self.wait(0.4)

        rows = VGroup(
            stat_row("CRITICAL:", "33", PALETTE["bg"], PALETTE["sage"], font_size=20),
            stat_row("HIGH:", "98", PALETTE["bg"], PALETTE["sage"], font_size=20),
            stat_row("MEDIUM:", "280", PALETTE["bg"], PALETTE["sage"], font_size=20),
            stat_row("LOW:", "0", PALETTE["bg"], PALETTE["gold"], font_size=20),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "411 LIVE ROWS", PALETTE["gold"], rows, fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title_block, DOWN, buff=0.45)

        self.play(Create(panel_box), run_time=0.4)
        self.wait(0.2)
        self.play(FadeIn(panel_content, lag_ratio=0.15), run_time=0.9)
        self.wait(1.4)

        low_row = rows[3]
        low_box = box_around(low_row, buff=0.1, color=PALETTE["gold"])
        self.play(Create(low_box), run_time=0.3)
        self.wait(0.6)

        tag_row = VGroup(
            fit(T("RARE = UNUSUAL", color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")),
            fit(T("ALWAYS ZERO = IMPOSSIBLE", color=PALETTE["gold"], font_size=16, font=MONO, weight="BOLD")),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        tag_row.next_to(panel_group, DOWN, buff=0.4)
        self.play(FadeIn(tag_row[0]), run_time=0.3)
        self.wait(0.5)
        self.play(FadeIn(tag_row[1]), run_time=0.3)
        self.wait(1.0)

        content_group = VGroup(title_block, panel_group, low_box, tag_row)
        top_rule3 = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=4)
        overlay_line1 = fit(T("...and it", color=PALETTE["gold"], font_size=46, weight="BOLD"))
        overlay_line2 = fit(T("has a name.", color=PALETTE["gold"], font_size=46, weight="BOLD"))
        overlay_line3 = fit(T("A floor effect.", color=PALETTE["bg"], font_size=38, weight="BOLD"))
        overlay_line4 = fit(T("(and its mirror:", color=PALETTE["sage"], font_size=22))
        overlay_line5 = fit(T("a ceiling effect)", color=PALETTE["sage"], font_size=22))
        bottom_rule3 = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=4)
        overlay = VGroup(top_rule3, overlay_line1, overlay_line2, overlay_line3,
                          overlay_line4, overlay_line5, bottom_rule3).arrange(DOWN, buff=0.55)
        self.play(FadeOut(content_group), run_time=0.5)
        self.play(FadeIn(overlay, scale=1.1), run_time=0.6)
        self.wait(14.49)


# --------------------------------------------------------------------------- #
# B03 -- FRAMEWORK (20.59s target) -- the two term cards STACK (DOWN) in
# portrait instead of landscape's side-by-side RIGHT arrangement.
# --------------------------------------------------------------------------- #
class B03_FloorCeilingDefined(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Two named terms,", color=PALETTE["ink"], font_size=22, weight="BOLD"))
        title2 = fit(T("before any example:", color=PALETTE["ink"], font_size=22, weight="BOLD"))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.08)
        title_block.to_edge(UP, buff=0.5)
        self.play(Write(title_block), run_time=0.5)
        self.wait(0.5)

        def term_card(head, body_lines, color):
            head_t = fit(T(head, color=color, font_size=26, weight="BOLD"))
            body_t = VGroup(*[
                fit(T(l, color=PALETTE["ink"], font_size=18)) for l in body_lines
            ]).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            card = VGroup(head_t, body_t).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
            box = panel(width=card.width + 0.6, height=card.height + 0.7,
                        fill=PALETTE["bg"], stroke=color, corner_radius=0.15, opacity=1.0)
            box.move_to(card.get_center())
            return VGroup(box, card)

        floor_card = term_card("FLOOR EFFECT", [
            "Instrument's own minimum",
            "sits at/above the lowest",
            "category's real boundary —",
            "that category is invisible.",
        ], PALETTE["teal"])
        ceiling_card = term_card("CEILING EFFECT", [
            "Mirror case: scores pile",
            "up at the instrument's own",
            "maximum — the HIGHEST",
            "category can't be told apart.",
        ], PALETTE["crimson"])

        cards = VGroup(floor_card, ceiling_card).arrange(DOWN, buff=0.5)
        cards.next_to(title_block, DOWN, buff=0.4)
        self.play(FadeIn(floor_card, shift=UP * 0.1), run_time=0.6)
        self.wait(5.0)
        self.play(FadeIn(ceiling_card, shift=UP * 0.1), run_time=0.6)
        self.wait(5.0)

        citation = fit(T("Source: Wikipedia; Utrecht Univ. Matilda ref.", color=PALETTE["slate"], font_size=13))
        citation.next_to(cards, DOWN, buff=0.4)
        self.play(FadeIn(citation), run_time=0.4)
        self.wait(8.09)


# --------------------------------------------------------------------------- #
# B04 -- WORKED-EXAMPLE (22.22s target)
# --------------------------------------------------------------------------- #
class B04_FloorMeetsBoundary(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("The floor, in the", color=PALETTE["bg"], font_size=22, weight="BOLD"))
        title2 = fit(T("real code.", color=PALETTE["bg"], font_size=22, weight="BOLD"))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.08)
        title_block.to_edge(UP, buff=0.5)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.next_to(title_block, DOWN, buff=0.2)
        self.play(Write(title_block), Create(top_rule), run_time=0.5)
        self.wait(0.8)

        block1 = code_block("calculateBasicUrgency() — baseline", [
            "let urgencyScore = 5;",
            "// baseline — only ever adds",
        ], PALETTE["sage"])
        block2 = code_block("determineImpactLevel() — Medium", [
            "if (urgencyScore >= 5)",
            "  return 'Medium';",
        ], PALETTE["gold"])
        code_rows = VGroup(block1, block2).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        code_panel = panel(width=code_rows.width + 0.6, height=code_rows.height + 0.5,
                            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"], corner_radius=0.15, opacity=1.0)
        code_panel.next_to(top_rule, DOWN, buff=0.4)
        code_rows.move_to(code_panel.get_center())

        self.play(Create(code_panel), run_time=0.4)
        self.play(FadeIn(block1, shift=UP * 0.08), run_time=0.5)
        self.wait(2.0)
        self.play(FadeIn(block2, shift=UP * 0.08), run_time=0.5)
        self.wait(2.0)

        five_a = block1[1][0]
        five_b = block2[1][0]
        collide_box1 = box_around(five_a, buff=0.05, color=PALETTE["crimson"])
        collide_box2 = box_around(five_b, buff=0.05, color=PALETTE["crimson"])
        self.play(Create(collide_box1), Create(collide_box2), run_time=0.4)
        self.wait(1.8)

        tag = fit(T("FLOOR = BOUNDARY", color=PALETTE["crimson"], font_size=17, font=MONO, weight="BOLD"))
        tag2 = fit(T("A TEXTBOOK FLOOR EFFECT", color=PALETTE["crimson"], font_size=15, font=MONO, weight="BOLD"))
        tag_block = VGroup(tag, tag2).arrange(DOWN, buff=0.1)
        tag_block.next_to(code_panel, DOWN, buff=0.4)
        self.play(FadeIn(tag_block), run_time=0.4)
        self.wait(13.02)


# --------------------------------------------------------------------------- #
# B05 -- FALSIFIABILITY (26.42s target) -- the two scenario panels already
# STACK (DOWN) in landscape too; portrait just narrows/shrinks them.
# --------------------------------------------------------------------------- #
class B05_RareVsImpossible(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Rare still happens.", color=PALETTE["ink"], font_size=20, weight="BOLD"))
        title2 = fit(T("Impossible never does.", color=PALETTE["ink"], font_size=20, weight="BOLD"))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.08)
        title_block.to_edge(UP, buff=0.5)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["slate"], stroke_width=2.5)
        top_rule.next_to(title_block, DOWN, buff=0.18)
        self.play(Write(title_block), Create(top_rule), run_time=0.5)
        self.wait(1.0)

        panel_label = fit(T("REAL DEMO — N=100,000 EACH", color=PALETTE["slate"], font_size=13, font=MONO, weight="BOLD"))
        panel_label.next_to(top_rule, DOWN, buff=0.25)
        self.play(FadeIn(panel_label), run_time=0.3)
        self.wait(0.6)

        floor_rows = VGroup(
            stat_row("FLOOR EFFECT:", "0 / 100,000", PALETTE["ink"], PALETTE["crimson"], font_size=16),
            stat_row("PROVEN FOR ALL INPUTS:", "YES", PALETTE["ink"], PALETTE["crimson"], font_size=16),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        rare_rows = VGroup(
            stat_row("MERELY RARE (p=0.004):", "387 / 100,000", PALETTE["ink"], PALETTE["teal"], font_size=16),
            stat_row("REACHABLE W/ ENOUGH DATA:", "YES", PALETTE["ink"], PALETTE["teal"], font_size=16),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)

        panel_a, box_a, _ = metric_panel("SCENARIO A", PALETTE["crimson"], floor_rows, fill=PALETTE["bg"], stroke=PALETTE["crimson"])
        panel_c, box_c, _ = metric_panel("SCENARIO C", PALETTE["teal"], rare_rows, fill=PALETTE["bg"], stroke=PALETTE["teal"])
        two_panels = VGroup(panel_a, panel_c).arrange(DOWN, buff=0.3)
        two_panels.next_to(panel_label, DOWN, buff=0.35)

        self.play(Create(box_a), run_time=0.4)
        self.play(FadeIn(panel_a[1], lag_ratio=0.1), run_time=0.7)
        self.wait(2.2)
        self.play(Create(box_c), run_time=0.4)
        self.play(FadeIn(panel_c[1], lag_ratio=0.1), run_time=0.7)
        self.wait(2.2)

        closing = fit(T("Provable from the formula —", color=PALETTE["ink"], font_size=16))
        closing2 = fit(T("before touching live data.", color=PALETTE["ink"], font_size=16))
        closing_block = VGroup(closing, closing2).arrange(DOWN, buff=0.08)
        closing_block.to_edge(DOWN, buff=0.5)
        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["slate"], stroke_width=2.5)
        bottom_rule.next_to(closing_block, UP, buff=0.15)
        self.play(Write(closing_block), Create(bottom_rule), run_time=0.5)
        self.wait(17.1)


# --------------------------------------------------------------------------- #
# B06 -- REAL-WORLD-NOTE (25.78s target) -- three cards already STACK (DOWN)
# in landscape; portrait just narrows/shrinks them.
# --------------------------------------------------------------------------- #
class B06_RealWorldNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Same mechanism,", color=PALETTE["ink"], font_size=21, weight="BOLD"))
        title2 = fit(T("three instruments.", color=PALETTE["ink"], font_size=21, weight="BOLD"))
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.08)
        title_block.to_edge(UP, buff=0.48)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.next_to(title_block, DOWN, buff=0.18)
        self.play(Write(title_block), Create(top_rule), run_time=0.5)
        self.wait(0.5)

        def note_card(num, head, body, color):
            badge = Square(side_length=0.36, color=color, stroke_width=3, fill_color=color, fill_opacity=0.12)
            badge_num = T(str(num), color=color, font_size=16, font=MONO, weight="BOLD")
            badge_num.move_to(badge.get_center())
            head_t = fit(T(head, color=color, font_size=17, weight="BOLD"))
            head_row = VGroup(VGroup(badge, badge_num), head_t).arrange(RIGHT, buff=0.18)
            body_t = fit(T(body, color=PALETTE["ink"], font_size=13))
            row = VGroup(head_row, body_t).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            body_t.align_to(head_t, LEFT)
            return row

        card1 = note_card(1, "Standardized Testing",
                           "Too-easy tests ceiling-compress scores at the top (Koedel & Betts).",
                           PALETTE["teal"])
        card2 = note_card(2, "Clinical Outcome Scales",
                           "89,205 real patients scored near-perfect — a ceiling effect (Duke CEMMT, Cook 2025).",
                           PALETTE["crimson"])
        card3 = note_card(3, "AI Benchmarks",
                           "Benchmarks trend toward saturation over time (Ott et al. 2022).",
                           PALETTE["slate"])

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        list_panel = panel(width=cards.width + 0.6, height=cards.height + 0.7,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.next_to(top_rule, DOWN, buff=0.3)
        cards.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.wait(0.3)
        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(6.0)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(6.0)
        self.play(FadeIn(card3, shift=UP * 0.1), run_time=0.5)
        self.wait(6.0)

        closing = fit(T("Same mechanism, different instruments.", color=PALETTE["gold"], font_size=16, weight="BOLD"))
        closing.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), run_time=0.5)
        self.wait(4.2)


# --------------------------------------------------------------------------- #
# B07 -- SCAFFOLDED-TASK (20.18s target)
# --------------------------------------------------------------------------- #
class B07_AuditChecklist(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Try this today:", color=PALETTE["ink"], font_size=24))
        title.to_edge(UP, buff=0.55)
        self.play(Write(title), run_time=0.5)
        self.wait(0.6)

        def checklist_item(text):
            box = Square(side_length=0.6, color=PALETTE["teal"], stroke_width=4, fill_opacity=0)
            check = fit(T(text, color=PALETTE["ink"], font_size=15))
            row = VGroup(box, check).arrange(RIGHT, buff=0.3)
            return row, box

        row1, box1 = checklist_item("Find the instrument's own min/max.")
        row2, box2 = checklist_item("Find your lowest/highest boundary.")
        row3, box3 = checklist_item("Compare — before touching data.")

        items = VGroup(row1, row2, row3).arrange(DOWN, aligned_edge=LEFT, buff=0.7)
        list_panel = panel(width=items.width + 0.8, height=items.height + 0.6,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.next_to(title, DOWN, buff=0.4)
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
        self.wait(5.0)
        self.play(Create(mark2), run_time=0.3)
        self.wait(5.0)
        self.play(Create(mark3), run_time=0.3)
        self.wait(5.0)

        closing1 = fit(T("Provable from the formula —", color=PALETTE["ink"], font_size=14))
        closing2 = fit(T("no live data needed to be real.", color=PALETTE["ink"], font_size=14))
        closing_block = VGroup(closing1, closing2).arrange(DOWN, buff=0.1)
        closing_block.to_edge(DOWN, buff=0.55)
        self.play(FadeIn(closing_block, shift=UP * 0.1), run_time=0.4)
        self.wait(0.98)


# --------------------------------------------------------------------------- #
# B08 -- TAKEAWAY (9.07s target)
# --------------------------------------------------------------------------- #
class B08_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        line1 = fit(T("A category a scorer", color=PALETTE["bg"], font_size=34, weight="BOLD"))
        line1b = fit(T("can never reach isn't rare.", color=PALETTE["bg"], font_size=30, weight="BOLD"))
        line1c = fit(T("It's invisible by construction.", color=PALETTE["bg"], font_size=28, weight="BOLD"))
        line2 = fit(T("Check the floor against", color=PALETTE["gold"], font_size=28))
        line2b = fit(T("the boundary — before you", color=PALETTE["gold"], font_size=28))
        line2c = fit(T("trust what's missing.", color=PALETTE["gold"], font_size=28, weight="BOLD"))

        block1 = VGroup(line1, line1b, line1c).arrange(DOWN, buff=0.3)
        block2 = VGroup(line2, line2b, line2c).arrange(DOWN, buff=0.26)
        content = VGroup(block1, block2).arrange(DOWN, buff=0.85).move_to(ORIGIN)

        frame = panel(width=content.width + 0.8, height=content.height + 0.7,
                       fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)
        frame.move_to(content.get_center())

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(block1, shift=UP * 0.1), run_time=0.6)
        self.wait(1.6)
        self.play(FadeIn(block2, shift=UP * 0.1), run_time=0.6)
        self.wait(1.2)

        question_box = box_around(block2, buff=0.12, color=PALETTE["gold"])
        self.play(Create(question_box), run_time=0.3)
        self.wait(4.53)


# --------------------------------------------------------------------------- #
# B09 -- SIGN-OFF (1.51s target)
# --------------------------------------------------------------------------- #
class B09_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=58))
        accent = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=5)
        fixed_line = fit(T("explained with", color=PALETTE["ink"], font_size=40))
        fixed_line2 = fit(T("Claude Code", color=PALETTE["ink"], font_size=40))
        tagline = fit(T("in for Sai Pranavi J.", color=PALETTE["ink"], font_size=34))
        content = VGroup(handle, accent, fixed_line, fixed_line2, tagline).arrange(DOWN, buff=0.65).move_to(ORIGIN)

        frame_w = min(content.width + 0.8, 3.8)
        frame_h = min(content.height + 0.6, 6.8)
        frame = panel(width=frame_w, height=frame_h,
                       fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.5)
        self.wait(1.12)
