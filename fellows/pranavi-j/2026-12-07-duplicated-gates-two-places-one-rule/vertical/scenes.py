"""
Manim scenes -- 9:16 PORTRAIT VERTICAL COMPANION derived from
2026-12-07-duplicated-gates-two-places-one-rule
"Duplicated Gates: When the Same Rule Lives in Two Places"

Built via `./art vertical` (runtime/scripts/shorts.py --vertical), the
full-length portrait companion command -- NOT a Shorts-style cut: no beats
dropped, no duration cap, no rewritten outro, no added endcard. All 10
parent beats are kept; every mp3 is reused byte-for-byte from the parent's
mp3/ folder. Every beat here is a Manim GRAPHIC beat, so each class below is
a genuine portrait RE-LAYOUT of the parent ../scenes.py composition,
authored by hand for a narrow portrait canvas (rendered at 2160x3840 for the
true 4K vertical final), not a mechanical crop.

PORTRAIT GEOMETRY: Manim keeps frame_height fixed at 8 regardless of aspect,
so the parent file's y-axis safe/hard bounds carry over unchanged; only
frame_width shrinks (~4.5 instead of 14.222). MAX_W = 3.4 is this file's
general content-width budget, copied from this fellow's sibling reel's own
portrait-redesign convention. Frame/panel widths and heights are
pre-emptively CAPPED (min(..., 3.9) / min(..., 6.6)) from the start -- the
sibling reel's BUILD-LOG/FRICTIONAL.md document a real GATE V edge-bleed
BLOCKER from an uncapped width/height computed only from content bounds;
this file applies the already-known fix from the start rather than
re-discovering it.

Beat-by-beat redesign notes:
  B00 TitleCard                 -- title re-wrapped onto 3 narrower lines.
  B01 ExecSummary                -- badge stacked ABOVE name/role; summary re-wrapped (5 lines).
  B02 TwoCopiesHook                -- two-copies panel narrowed; tags stacked (already DOWN in landscape).
  B03 ThreeQuestionsFramework       -- already single-column; each card's body re-wrapped onto 2-3 lines.
  B04 DuplicatedGatesDrift           -- panel narrowed (smaller fonts, tighter padding), rows stacked.
  B05 SingleSourceHolds                -- same narrowed panel + result tags stacked, not inline.
  B06 RegIntelRealWorldNote               -- code-quote panel narrowed; one quoted line per row, highlight boxes kept.
  B07 AuditChecklist                       -- already single-column; items re-wrapped narrower.
  B08 Statement                               -- centered text, re-wrapped onto narrower lines.
  B09 BrandOutro                                -- unchanged composition; widths trimmed.

Every element within a beat is positioned by chaining `next_to()` off the
block above it (never hand-picked absolute y-coordinates). Palette/MONO/
fit()/T()/panel()/box_around()/stat_row()/metric_panel()/code_block() are
copied from ../scenes.py for visual continuity. Nothing about WHAT is said
or WHEN changes here -- every self.play/self.wait duration matches
../scenes.py beat-for-beat (verified via the same sum-of-plays-and-waits
regex check used for the landscape file), so total runtime matches the
landscape master exactly -- only how it is laid out for the narrow canvas.
"""

from manim import *
import numpy as np

# CRITICAL PORTRAIT FIX: manim's CLI only derives frame_width from the pixel
# aspect ratio ONCE, inside ManimConfig.digest_parser() at startup -- BEFORE
# the -r/--resolution CLI flag is applied (that happens later, in
# digest_args(), via plain pixel_width/pixel_height property setters that do
# NOT recompute frame_width). So a bare `manim -r 2160,3840 scenes.py B00`
# leaves frame_width at the 16:9 DEFAULT (14.222...) even though the render
# is portrait -- every coordinate in this file is designed against a
# ~4.5-wide frame, so without this fix everything would render far too
# small and clustered dead-center. Copied verbatim from the sibling reel's
# own vertical/scenes.py, which found and documented this exact bug.
if config.pixel_height > config.pixel_width:
    config.frame_height = 8.0
    config.frame_width = config.frame_height * config.pixel_width / config.pixel_height

PALETTE = {
    "bg":     "#F3EBDD",  # CREAM
    "ink":    "#2F2A26",  # INK
    "teal":   "#1F4E5F",  # good / CVD-safe cool -- only ever legible on "bg"
    "teal_on_ink": "#5FB8CC",  # lightened teal for ink backgrounds (6.23:1)
    "crimson": "#E4572E", # bad / CVD-safe warm -- safe as a STROKE/accent on
                          # ink; avoid as TEXT color on ink (0.28 sep).
    "slate":  "#29335C",  # structure -- 0.04 luminance sep on ink (broken);
                          # use "sage" for any note/tag text on ink.
    "gold":   "#F3A712",  # fill/stroke/accent; also safe as alert TEXT on ink.
    "sage":   "#A8C686",  # human / growth / confirmed; safe secondary text on ink.
}

MONO = "Courier New"
MAX_W = 3.4   # general portrait content-width budget (safe half-width ~1.95)


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


SAFE_TEXT_BASE = 48  # empirically confirmed clean; Pango/Cairo hinting artifact appears at font_size <= ~24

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


def stat_row(label, value, label_color, value_color, font_size=18, value_font_size=None):
    """Portrait variant: label STACKED OVER value (not beside it) -- the
    narrow ~4.5-unit portrait frame can't fit a long label and a value on
    one line the way the landscape file's side-by-side row does."""
    value_font_size = value_font_size or font_size
    label_t = fit(T(label, color=label_color, font_size=font_size - 2, font=MONO, weight="BOLD"), MAX_W)
    value_t = fit(T(value, color=value_color, font_size=value_font_size, font=MONO, weight="BOLD"), MAX_W)
    return VGroup(label_t, value_t).arrange(DOWN, buff=0.12, aligned_edge=LEFT)


def metric_panel(label_text, label_color, row_group, fill, stroke, buff=0.25):
    label = fit(T(label_text, color=label_color, font_size=15, font=MONO, weight="BOLD"), MAX_W)
    content = VGroup(label, row_group).arrange(DOWN, buff=0.26)
    box = panel(width=min(content.width + 0.5, 3.8), height=min(content.height + 0.4, 6.6),
                fill=fill, stroke=stroke, corner_radius=0.12, opacity=1.0)
    box.move_to(content.get_center())
    return VGroup(box, content), box, content


def code_block(file_label, code_lines, code_color):
    lbl = fit(T(file_label, color=PALETTE["sage"], font_size=14, font=MONO), MAX_W)
    lines = VGroup(*[
        fit(T(l, color=code_color, font_size=16, font=MONO, weight="BOLD"), MAX_W) for l in code_lines
    ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    return VGroup(lbl, lines).arrange(DOWN, buff=0.08, aligned_edge=LEFT)


# --------------------------------------------------------------------------- #
# B00 -- TITLE: silent, 3 narrower lines + handle. measured: 4.0s
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_line1 = fit(T("Duplicated Gates:", color=PALETTE["ink"], font_size=26, weight="BOLD"), MAX_W)
        title_line2 = fit(T("When the Same Rule", color=PALETTE["ink"], font_size=24, weight="BOLD"), MAX_W)
        title_line3 = fit(T("Lives in Two Places", color=PALETTE["ink"], font_size=24, weight="BOLD"), MAX_W)
        title = VGroup(title_line1, title_line2, title_line3).arrange(DOWN, buff=0.22)

        top_rule = Line(LEFT * 1.4, RIGHT * 1.4, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 1.4, RIGHT * 1.4, color=PALETTE["gold"], stroke_width=3)
        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=26), MAX_W)

        VGroup(top_rule, title, bottom_rule, handle).arrange(DOWN, buff=0.7).move_to(ORIGIN)

        frame = panel(width=3.7, height=6.8, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.6)
        self.play(Create(bottom_rule), FadeIn(handle, shift=UP * 0.1), run_time=0.4)
        self.wait(2.4)


# --------------------------------------------------------------------------- #
# B01 -- EXEC-SUMMARY: badge stacked ABOVE name/role; summary re-wrapped.
# measured audio: 22.49s
# --------------------------------------------------------------------------- #
class B01_ExecSummary(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)

        badge = Circle(radius=0.5, color=PALETTE["teal"], fill_color=PALETTE["teal"],
                        fill_opacity=0.15, stroke_width=3)
        initials = T("SPJ", color=PALETTE["teal"], font_size=26, font=MONO, weight="BOLD")
        initials.move_to(badge.get_center())
        badge_group = VGroup(badge, initials)

        name = fit(T("Sai Pranavi J.", color=PALETTE["ink"], font_size=32, weight="BOLD"), MAX_W)
        role = fit(T("Humanitarians AI Fellow", color=PALETTE["slate"], font_size=18), MAX_W)
        name_block = VGroup(name, role).arrange(DOWN, buff=0.12)
        header_col = VGroup(badge_group, name_block).arrange(DOWN, buff=0.3)

        summary_lines = [
            "This video: duplicated",
            "gates — one rule",
            "checked in two places,",
            "copied instead of",
            "shared.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=20), MAX_W) for l in summary_lines
        ]).arrange(DOWN, buff=0.14)

        content = VGroup(top_rule, header_col, summary, bottom_rule).arrange(DOWN, buff=0.4).move_to(ORIGIN)

        frame_h = min(content.height + 0.9, 6.6)
        frame = panel(width=3.8, height=frame_h, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(name_block, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        self.wait(20.39)


# --------------------------------------------------------------------------- #
# B02 -- HOOK: two-copies panel narrowed; tags stacked. measured audio: 26.5s
# --------------------------------------------------------------------------- #
class B02_TwoCopiesHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("One rule.", color=PALETTE["bg"], font_size=26), MAX_W)
        title2 = fit(T("Two copies.", color=PALETTE["bg"], font_size=26), MAX_W)
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.1)
        title_block.to_edge(UP, buff=0.7)
        self.play(Write(title_block), run_time=0.5)
        self.wait(0.433)

        rows = VGroup(
            stat_row("ALERT GATE:", "impact_level CRIT/HIGH", PALETTE["bg"], PALETTE["teal_on_ink"]),
            stat_row("REVIEW GATE:", "urgency_score > 6", PALETTE["bg"], PALETTE["sage"]),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "TWO COPIES, ONE RULE", PALETTE["gold"], rows,
            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title_block, DOWN, buff=0.5)

        self.play(Create(panel_box), run_time=0.4)
        self.wait(0.173)
        self.play(FadeIn(panel_content, lag_ratio=0.12), run_time=0.8)
        self.wait(0.692)

        trend_label = T("TODAY:", color=PALETTE["sage"], font_size=18, font=MONO, weight="BOLD")
        trend_row = T("BOTH AGREE", color=PALETTE["gold"], font_size=18, font=MONO, weight="BOLD")
        trend_block = VGroup(trend_label, trend_row).arrange(DOWN, buff=0.12)
        trend_block.next_to(panel_group, DOWN, buff=0.45)
        self.play(FadeIn(trend_block), run_time=0.4)
        self.wait(0.433)

        looks_good = fit(T("'SAME RULE' / 'TWO", color=PALETTE["sage"], font_size=18, font=MONO, weight="BOLD"), MAX_W)
        looks_good.next_to(trend_block, DOWN, buff=0.25)
        self.play(FadeIn(looks_good), run_time=0.4)
        correct_tag = fit(T("COPIES THAT MATCH' DIFFER", color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        correct_tag.next_to(looks_good, DOWN, buff=0.18)
        self.play(FadeIn(correct_tag), run_time=0.3)
        self.wait(0.433)

        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule.next_to(correct_tag, DOWN, buff=0.3)
        same_tag1 = fit(T("NOTHING CONNECTS", color=PALETTE["sage"], font_size=16, font=MONO), MAX_W)
        same_tag2 = fit(T("THEM. NO SHARED CALL.", color=PALETTE["sage"], font_size=16, font=MONO), MAX_W)
        same_tag = VGroup(same_tag1, same_tag2).arrange(DOWN, buff=0.08)
        same_tag.next_to(bottom_rule, DOWN, buff=0.25)
        self.play(Create(bottom_rule), FadeIn(same_tag), run_time=0.4)
        self.wait(0.26)

        qmark = T("?", color=PALETTE["gold"], font_size=170, weight="BOLD")
        overlay_line1 = fit(T("Same rule.", color=PALETTE["bg"], font_size=38, weight="BOLD"), MAX_W)
        overlay_line2 = fit(T("Or just two copies", color=PALETTE["bg"], font_size=34, weight="BOLD"), MAX_W)
        overlay_line3 = fit(T("that match today?", color=PALETTE["bg"], font_size=34, weight="BOLD"), MAX_W)
        overlay_text = VGroup(overlay_line1, overlay_line2, overlay_line3).arrange(DOWN, buff=0.18)
        disambig1 = fit(T("(Not two signals that only", color=PALETTE["sage"], font_size=16), MAX_W)
        disambig2 = fit(T("correlate — see last week.", color=PALETTE["sage"], font_size=16), MAX_W)
        disambig3 = fit(T("These were meant identical.)", color=PALETTE["sage"], font_size=16), MAX_W)
        disambig = VGroup(disambig1, disambig2, disambig3).arrange(DOWN, buff=0.08)
        top_rule2 = Line(LEFT * 1.8, RIGHT * 1.8, color=PALETTE["gold"], stroke_width=3)
        bottom_rule2 = Line(LEFT * 1.8, RIGHT * 1.8, color=PALETTE["gold"], stroke_width=3)
        overlay = VGroup(top_rule2, qmark, overlay_text, disambig, bottom_rule2).arrange(DOWN, buff=0.5).move_to(ORIGIN)

        content_group = VGroup(title_block, panel_group, trend_block, looks_good, correct_tag, bottom_rule, same_tag)
        self.play(FadeOut(content_group), run_time=0.5)
        self.play(FadeIn(overlay, scale=1.1), run_time=0.6)
        self.wait(0.26)
        self.play(FadeIn(disambig), run_time=0.3)
        self.wait(19.216)


# --------------------------------------------------------------------------- #
# B03 -- FRAMEWORK: already single-column; cards re-wrapped onto 2-3 lines.
# measured audio: 33.02s
# --------------------------------------------------------------------------- #
class B03_ThreeQuestionsFramework(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title1 = fit(T("Three questions,", color=PALETTE["ink"], font_size=26, weight="BOLD"), MAX_W)
        title2 = fit(T("before any example:", color=PALETTE["ink"], font_size=26, weight="BOLD"), MAX_W)
        title = VGroup(title1, title2).arrange(DOWN, buff=0.1)
        title.to_edge(UP, buff=0.65)
        self.play(Write(title), run_time=0.5)
        self.wait(0.546)

        def test_card(num, head, body_lines):
            badge = Square(side_length=0.42, color=PALETTE["teal"], stroke_width=3,
                            fill_color=PALETTE["teal"], fill_opacity=0.12)
            badge_num = T(str(num), color=PALETTE["teal"], font_size=18, font=MONO, weight="BOLD")
            badge_num.move_to(badge.get_center())
            badge_group = VGroup(badge, badge_num)
            head_t = fit(T(head, color=PALETTE["teal"], font_size=20, weight="BOLD"), MAX_W - 0.6)
            head_row = VGroup(badge_group, head_t).arrange(RIGHT, buff=0.2)
            body_rows = VGroup(*[
                fit(T(l, color=PALETTE["ink"], font_size=15), MAX_W) for l in body_lines
            ]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            row = VGroup(head_row, body_rows).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            body_rows.align_to(head_row, LEFT)
            return row

        card1 = test_card(1, "Name the Rule",
                           ["What's the actual", "invariant being", "checked, plainly?"])
        card2 = test_card(2, "Count the Copies",
                           ["How many places encode", "this exact rule", "independently?"])
        card3 = test_card(3, "Collapse to One Source",
                           ["One shared constant", "both read — or two", "literals that match?"])

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        list_panel = panel(width=min(cards.width + 0.7, 3.9), height=min(cards.height + 0.6, 6.6),
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(DOWN * 0.1)
        cards.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.wait(0.195)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(8.971)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(8.971)
        self.play(FadeIn(card3, shift=UP * 0.1), run_time=0.5)
        self.wait(8.971)

        closing1 = fit(T("A rule copied instead", color=PALETTE["gold"], font_size=16, weight="BOLD"), MAX_W)
        closing2 = fit(T("of shared is unenforced.", color=PALETTE["gold"], font_size=16, weight="BOLD"), MAX_W)
        closing = VGroup(closing1, closing2).arrange(DOWN, buff=0.08)
        closing.to_edge(DOWN, buff=0.65)
        self.play(Write(closing), run_time=0.5)
        self.wait(2.616)


# --------------------------------------------------------------------------- #
# B04 -- WORKED-EXAMPLE: panel narrowed, rows stacked. measured audio: 35.47s
# --------------------------------------------------------------------------- #
class B04_DuplicatedGatesDrift(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title1 = fit(T("Two gates,", color=PALETTE["bg"], font_size=22, weight="BOLD"), MAX_W)
        title2 = fit(T("one intended rule.", color=PALETTE["bg"], font_size=22, weight="BOLD"), MAX_W)
        title = VGroup(title1, title2).arrange(DOWN, buff=0.08)
        title.to_edge(UP, buff=0.65)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.next_to(title, DOWN, buff=0.18)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(1.069)

        panel_label = fit(T("20 TOY ITEMS -- REAL RUN", color=PALETTE["gold"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        panel_label.next_to(top_rule, DOWN, buff=0.3)
        self.play(FadeIn(panel_label), run_time=0.3)

        req1_row = stat_row("ORDINARY (14):", "AGREE 14/14", PALETTE["bg"], PALETTE["teal_on_ink"], font_size=17)
        req2_row = stat_row("EDGE-CASE (6):", "REVIEW_GATE STILL OLD", PALETTE["bg"], PALETTE["gold"], font_size=15)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        box = panel(width=min(rows.width + 0.5, 3.8), height=min(rows.height + 0.4, 2.2),
                    fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"], corner_radius=0.12, opacity=1.0)
        box.next_to(panel_label, DOWN, buff=0.25)
        rows.move_to(box.get_center())

        self.play(Create(box), FadeIn(rows, lag_ratio=0.1), run_time=0.8)
        self.wait(1.737)

        pressure_label = fit(T("EDGE-CASE ALERT_GATE:", color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        pressure_val = fit(T("YES (IMPACT=CRITICAL)", color=PALETTE["gold"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        pressure_block = VGroup(pressure_label, pressure_val).arrange(DOWN, buff=0.1)
        pressure_block.next_to(box, DOWN, buff=0.35)
        self.play(FadeIn(pressure_block), run_time=0.4)
        self.wait(1.336)

        rank_label = fit(T("REVIEW_GATE_STALE SAYS:", color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        rank_val_before = fit(T("[EXPECTED: YES, 6/6]", color=PALETTE["sage"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        rank_row = VGroup(rank_label, rank_val_before).arrange(DOWN, buff=0.1)
        rank_row.next_to(pressure_block, DOWN, buff=0.35)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(1.336)

        rank_val_after = fit(T("[ACTUAL: NO, 0/6]", color=PALETTE["crimson"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        rank_val_after.move_to(rank_val_before.get_center())
        self.play(FadeOut(rank_val_before), FadeIn(rank_val_after), run_time=0.4)
        self.wait(1.336)

        gap_tag1 = fit(T("AGREES TODAY —", color=PALETTE["crimson"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        gap_tag2 = fit(T("NOT THE SAME COPY", color=PALETTE["crimson"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        gap_tag = VGroup(gap_tag1, gap_tag2).arrange(DOWN, buff=0.06)
        gap_tag.next_to(rank_row, DOWN, buff=0.35)
        gap_box = box_around(gap_tag, buff=0.12, color=PALETTE["crimson"])
        self.play(FadeIn(gap_tag), run_time=0.3)
        self.play(Create(gap_box), run_time=0.3)
        self.wait(1.603)

        closing1 = fit(T("Six items alert with zero", color=PALETTE["gold"], font_size=15), MAX_W)
        closing2 = fit(T("chance of a safety check.", color=PALETTE["gold"], font_size=15), MAX_W)
        closing = VGroup(closing1, closing2).arrange(DOWN, buff=0.08)
        closing.to_edge(DOWN, buff=0.6)
        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.next_to(closing, UP, buff=0.15)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        self.wait(23.153)


# --------------------------------------------------------------------------- #
# B05 -- FALSIFIABILITY: identical narrowed panel, result tags stacked.
# measured audio: 29.45s
# --------------------------------------------------------------------------- #
class B05_SingleSourceHolds(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title1 = fit(T("Same items —", color=PALETTE["ink"], font_size=20, weight="BOLD"), MAX_W)
        title2 = fit(T("both gates share", color=PALETTE["ink"], font_size=20, weight="BOLD"), MAX_W)
        title3 = fit(T("one function.", color=PALETTE["ink"], font_size=20, weight="BOLD"), MAX_W)
        title = VGroup(title1, title2, title3).arrange(DOWN, buff=0.06)
        title.to_edge(UP, buff=0.6)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["slate"], stroke_width=2.5)
        top_rule.next_to(title, DOWN, buff=0.18)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.848)

        panel_label1 = fit(T("20 TOY ITEMS -- REAL RUN", color=PALETTE["slate"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        panel_label2 = fit(T("(BOTH CALL is_alert_worthy())", color=PALETTE["slate"], font_size=11, font=MONO, weight="BOLD"), MAX_W)
        panel_label = VGroup(panel_label1, panel_label2).arrange(DOWN, buff=0.06)
        panel_label.next_to(top_rule, DOWN, buff=0.22)
        self.play(FadeIn(panel_label), run_time=0.3)

        req1_row = stat_row("ORDINARY (14):", "AGREE 14/14", PALETTE["ink"], PALETTE["teal"], font_size=17)
        req2_row = stat_row("EDGE-CASE (6):", "NOW AGREE 6/6", PALETTE["ink"], PALETTE["teal"], font_size=17)
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        box = panel(width=min(rows.width + 0.5, 3.8), height=min(rows.height + 0.4, 2.2),
                    fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.12, opacity=1.0)
        box.next_to(panel_label, DOWN, buff=0.18)
        rows.move_to(box.get_center())

        self.play(Create(box), FadeIn(rows, lag_ratio=0.1), run_time=0.8)
        self.wait(1.378)

        pressure_label = fit(T("GAP (ALERT, NEVER", color=PALETTE["teal"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        pressure_val = fit(T("REVIEWED): 0 / 20", color=PALETTE["slate"], font_size=16, font=MONO, weight="BOLD"), MAX_W)
        pressure_block = VGroup(pressure_label, pressure_val).arrange(DOWN, buff=0.1)
        pressure_block.next_to(box, DOWN, buff=0.25)
        self.play(FadeIn(pressure_block), run_time=0.4)
        self.wait(1.06)

        rank_label = fit(T("WHY ZERO:", color=PALETTE["teal"], font_size=16, font=MONO, weight="BOLD"), MAX_W)
        rank_val1 = fit(T("ONE FUNCTION —", color=PALETTE["slate"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        rank_val2 = fit(T("NOT A RE-MATCH", color=PALETTE["slate"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        rank_val = VGroup(rank_val1, rank_val2).arrange(DOWN, buff=0.05)
        rank_row = VGroup(rank_label, rank_val).arrange(DOWN, buff=0.1)
        rank_row.next_to(pressure_block, DOWN, buff=0.25)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(2.126)

        caught_tag1 = fit(T("ONE SOURCE —", color=PALETTE["teal"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        caught_tag2 = fit(T("CANNOT DRIFT", color=PALETTE["teal"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        caught_tag = VGroup(caught_tag1, caught_tag2).arrange(DOWN, buff=0.06)
        caught_tag.next_to(rank_row, DOWN, buff=0.3)
        caught_box = box_around(caught_tag, buff=0.12, color=PALETTE["teal"])
        self.play(FadeIn(caught_tag), run_time=0.3)
        self.play(Create(caught_box), run_time=0.3)
        self.wait(1.272)

        closing1 = fit(T("The rule changes once —", color=PALETTE["ink"], font_size=15), MAX_W)
        closing2 = fit(T("both gates change with it.", color=PALETTE["ink"], font_size=15), MAX_W)
        closing = VGroup(closing1, closing2).arrange(DOWN, buff=0.06)
        closing.to_edge(DOWN, buff=0.6)
        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["slate"], stroke_width=2.5)
        bottom_rule.next_to(closing, UP, buff=0.15)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        self.wait(19.266)


# --------------------------------------------------------------------------- #
# B06 -- REAL-WORLD-NOTE: code-quote panel narrowed, one line per row.
# measured audio: 34.01s
# --------------------------------------------------------------------------- #
class B06_RegIntelRealWorldNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title1 = fit(T("A real gap —", color=PALETTE["ink"], font_size=22, weight="BOLD"), MAX_W)
        title2 = fit(T("fixed today.", color=PALETTE["ink"], font_size=22, weight="BOLD"), MAX_W)
        title = VGroup(title1, title2).arrange(DOWN, buff=0.08)
        title.to_edge(UP, buff=0.62)
        top_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.next_to(title, DOWN, buff=0.15)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.611)

        file_tag1 = fit(T("workflow.dev.json", color=PALETTE["slate"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        file_tag2 = fit(T("mycroft (I1)", color=PALETTE["slate"], font_size=13, font=MONO, weight="BOLD"), MAX_W)
        file_tag = VGroup(file_tag1, file_tag2).arrange(DOWN, buff=0.05)
        file_tag.next_to(top_rule, DOWN, buff=0.25)
        self.play(FadeIn(file_tag), run_time=0.4)
        self.wait(0.611)

        block1 = code_block("Layer 2 - LLM Re-Score, BEFORE", [
            "if (json.urgency_score",
            "    > 6) {",
        ], PALETTE["crimson"])
        block2 = code_block("Layer 2 - LLM Re-Score, AFTER", [
            "if (json.impact_level",
            "    === 'Critical' ||",
            "    ...=== 'High') {",
        ], PALETTE["teal"])
        code_rows = VGroup(block1, block2).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        code_panel = panel(width=min(code_rows.width + 0.5, 3.9), height=min(code_rows.height + 0.4, 3.3),
                            fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.12, opacity=1.0)
        code_panel.next_to(file_tag, DOWN, buff=0.3)
        code_rows.move_to(code_panel.get_center())

        self.play(Create(code_panel), run_time=0.4)
        self.play(FadeIn(block1, shift=UP * 0.08), run_time=0.5)
        box12 = box_around(block1, buff=0.08, color=PALETTE["crimson"])
        self.play(Create(box12), run_time=0.3)
        self.wait(1.731)
        self.play(FadeIn(block2, shift=UP * 0.08), run_time=0.5)
        box34 = box_around(block2, buff=0.08, color=PALETTE["teal_on_ink"])
        self.play(Create(box34), run_time=0.3)
        self.wait(1.934)

        tag1a = fit(T("411 ROWS: REVIEW 119,", color=PALETTE["gold"], font_size=13, font=MONO, weight="BOLD"), MAX_W)
        tag1b = fit(T("ALERT 131", color=PALETTE["gold"], font_size=13, font=MONO, weight="BOLD"), MAX_W)
        tag1 = VGroup(tag1a, tag1b).arrange(DOWN, buff=0.04)
        tag1.next_to(code_panel, DOWN, buff=0.3)
        self.play(FadeIn(tag1), run_time=0.4)
        self.wait(1.832)

        tag2a = fit(T("12-ROW GAP · 0", color=PALETTE["sage"], font_size=13, font=MONO, weight="BOLD"), MAX_W)
        tag2b = fit(T("NEWLY EXCLUDED", color=PALETTE["sage"], font_size=13, font=MONO, weight="BOLD"), MAX_W)
        tag2 = VGroup(tag2a, tag2b).arrange(DOWN, buff=0.04)
        tag2.next_to(tag1, DOWN, buff=0.2)
        self.play(FadeIn(tag2), run_time=0.4)
        self.wait(1.629)

        closing1 = fit(T("Already fixed — same", color=PALETTE["ink"], font_size=15), MAX_W)
        closing2 = fit(T("rule, both gates now.", color=PALETTE["ink"], font_size=15), MAX_W)
        closing = VGroup(closing1, closing2).arrange(DOWN, buff=0.06)
        closing.to_edge(DOWN, buff=0.72)
        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.next_to(closing, UP, buff=0.12)
        self.play(FadeIn(closing, shift=UP * 0.1), Create(bottom_rule), run_time=0.4)
        self.wait(21.712)


# --------------------------------------------------------------------------- #
# B07 -- SCAFFOLDED-TASK: already single-column; items re-wrapped narrower.
# measured audio: 29.98s
# --------------------------------------------------------------------------- #
class B07_AuditChecklist(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Try this today:", color=PALETTE["ink"], font_size=26), MAX_W)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(0.647)

        def checklist_item(lines):
            box = Square(side_length=0.55, color=PALETTE["teal"], stroke_width=4, fill_opacity=0)
            check_rows = VGroup(*[
                fit(T(l, color=PALETTE["ink"], font_size=15), MAX_W - 0.7) for l in lines
            ]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            row = VGroup(box, check_rows).arrange(RIGHT, buff=0.3)
            return row, box

        row1, box1 = checklist_item(["Find every rule checked", "in more than one place."])
        row2, box2 = checklist_item(["One shared definition,", "or a copied condition?"])
        row3, box3 = checklist_item(["Collapse two copies into", "one source — don't just remind."])

        items = VGroup(row1, row2, row3).arrange(DOWN, aligned_edge=LEFT, buff=0.55)
        list_panel = panel(width=min(items.width + 0.8, 3.9), height=min(items.height + 0.5, 6.4),
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.move_to(ORIGIN).shift(UP * 0.0)
        items.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.play(FadeIn(items), run_time=0.6)
        self.wait(0.755)

        def make_check(box):
            c1 = Line(box.get_corner(DL), box.get_center(), color=PALETTE["teal"], stroke_width=4)
            c2 = Line(box.get_center(), box.get_corner(UR), color=PALETTE["teal"], stroke_width=4)
            return VGroup(c1, c2)

        mark1, mark2, mark3 = make_check(box1), make_check(box2), make_check(box3)

        self.play(Create(mark1), run_time=0.3)
        self.wait(7.874)
        self.play(Create(mark2), run_time=0.3)
        self.wait(7.874)
        self.play(Create(mark3), run_time=0.3)
        self.wait(7.874)

        closing1 = fit(T("Don't add a reminder to", color=PALETTE["ink"], font_size=15), MAX_W)
        closing2 = fit(T("keep two copies in sync —", color=PALETTE["ink"], font_size=15), MAX_W)
        closing3 = fit(T("share the definition instead.", color=PALETTE["ink"], font_size=15), MAX_W)
        closing_block = VGroup(closing1, closing2, closing3).arrange(DOWN, buff=0.08)
        closing_block.to_edge(DOWN, buff=0.65)
        self.play(FadeIn(closing_block, shift=UP * 0.1), run_time=0.4)
        self.wait(2.306)


# --------------------------------------------------------------------------- #
# B08 -- TAKEAWAY: centered text, re-wrapped onto narrower lines.
# measured audio: 12.34s
# --------------------------------------------------------------------------- #
class B08_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        line1a = fit(T("Two copies of", color=PALETTE["bg"], font_size=34, weight="BOLD"), MAX_W)
        line1b = fit(T("the same rule", color=PALETTE["bg"], font_size=34, weight="BOLD"), MAX_W)
        line1c = fit(T("are already broken.", color=PALETTE["bg"], font_size=30, weight="BOLD"), MAX_W)
        line2a = fit(T("It was never if", color=PALETTE["gold"], font_size=24), MAX_W)
        line2b = fit(T("they'd drift — only", color=PALETTE["gold"], font_size=24), MAX_W)
        line2c = fit(T("when, and whether", color=PALETTE["gold"], font_size=24, weight="BOLD"), MAX_W)
        line2d = fit(T("anyone would notice.", color=PALETTE["gold"], font_size=24, weight="BOLD"), MAX_W)

        block1 = VGroup(line1a, line1b, line1c).arrange(DOWN, buff=0.16)
        block2 = VGroup(line2a, line2b, line2c, line2d).arrange(DOWN, buff=0.14)
        content = VGroup(block1, block2).arrange(DOWN, buff=0.75).move_to(ORIGIN)

        frame = panel(width=min(content.width + 0.8, 3.9), height=min(content.height + 0.8, 6.6),
                       fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)
        frame.move_to(content.get_center())

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(block1, shift=UP * 0.1), run_time=0.6)
        self.wait(1.593)
        self.play(FadeIn(block2, shift=UP * 0.1), run_time=0.6)
        self.wait(1.226)

        question_box = box_around(block2, buff=0.14, color=PALETTE["gold"])
        self.play(Create(question_box), run_time=0.3)
        self.wait(7.721)


# --------------------------------------------------------------------------- #
# B09 -- SIGN-OFF: unchanged composition; widths trimmed. measured: 1.51s
# --------------------------------------------------------------------------- #
class B09_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        handle_l1 = fit(T("@Humanitarians", color=PALETTE["slate"], font_size=72), MAX_W)
        handle_l2 = fit(T("AI", color=PALETTE["slate"], font_size=72), MAX_W)
        handle = VGroup(handle_l1, handle_l2).arrange(DOWN, buff=0.1)
        accent = Line(LEFT * 1.7, RIGHT * 1.7, color=PALETTE["gold"], stroke_width=3)
        fixed_line1 = fit(T("explained with", color=PALETTE["ink"], font_size=40), MAX_W)
        fixed_line2 = fit(T("Claude Code", color=PALETTE["ink"], font_size=40), MAX_W)
        fixed_line = VGroup(fixed_line1, fixed_line2).arrange(DOWN, buff=0.1)
        tagline1 = fit(T("in for", color=PALETTE["ink"], font_size=34), MAX_W)
        tagline2 = fit(T("Sai Pranavi J.", color=PALETTE["ink"], font_size=34), MAX_W)
        tagline = VGroup(tagline1, tagline2).arrange(DOWN, buff=0.1)
        content = VGroup(handle, accent, fixed_line, tagline).arrange(DOWN, buff=0.85).move_to(ORIGIN)

        frame_w = min(content.width + 0.5, 3.9)
        frame_h = min(content.height + 0.5, 6.9)
        frame = panel(width=frame_w, height=frame_h,
                       fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.5)
        self.wait(1.16)
