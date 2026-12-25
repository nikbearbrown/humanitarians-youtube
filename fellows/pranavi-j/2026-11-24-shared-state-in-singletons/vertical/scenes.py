"""
Manim scenes -- 9:16 PORTRAIT VERTICAL COMPANION derived from
2026-11-24-shared-state-in-singletons
"Shared Mutable State in Singletons: Reused Isn't Reset"

Built via `./art vertical` (runtime/scripts/shorts.py --vertical), the
full-length portrait companion command -- NOT a Shorts-style cut: no beats
dropped, no duration cap, no rewritten outro, no added endcard (built with
--no-endcard --handle "@HumanitariansAI" explicitly, since shorts.py's
default handle is @nikbearbrown and defaults to adding a silent endcard even
under --vertical). All 10 parent beats are kept; every mp3 is reused
byte-for-byte from the parent's mp3/ folder. Every beat here is a Manim
GRAPHIC beat, so each class below is a genuine portrait RE-LAYOUT of the
parent ../scenes.py composition, authored by hand for a narrow portrait
canvas (rendered at 2160x3840 for the true 4K vertical final), not a
mechanical crop.

PORTRAIT GEOMETRY: Manim keeps frame_height fixed at 8 regardless of aspect,
so the parent file's y-axis safe/hard bounds carry over unchanged; only
frame_width shrinks (~4.5 instead of 14.222). MAX_W = 3.4 is this file's
general content-width budget, copied from this fellow's sibling reels' own
portrait-redesign convention (2026-11-19-embedding-model-staleness/vertical/
scenes.py, 2026-11-13-context-window-limits/vertical/scenes.py).

Beat-by-beat redesign notes:
  B00 TitleCard              -- title re-wrapped onto 3 narrower lines.
  B01 ExecSummary             -- badge stacked ABOVE name/role; summary re-wrapped (5 lines).
  B02 LooksFreshHook           -- singleton panel narrowed; trailing tags stacked (already DOWN in landscape).
  B03 ThreeQuestionsFramework   -- already single-column; each card's body re-wrapped onto 2-3 lines.
  B04 SilentContamination        -- panel narrowed (smaller fonts, tighter padding), rows stacked.
  B05 ExplicitResetHolds           -- same narrowed panel + reset/result tags stacked, not inline.
  B06 MycroftRealWorldNote           -- code-quote panel narrowed; one quoted line per row, highlight boxes kept.
  B07 AuditChecklist                   -- already single-column; items re-wrapped narrower.
  B08 Statement                          -- centered text, re-wrapped onto narrower lines.
  B09 BrandOutro                          -- unchanged composition; widths trimmed.

Every element within a beat is positioned by chaining `next_to()` off the
block above it (never hand-picked absolute y-coordinates) -- the sibling
reels' BUILD-LOGs document real title/content collisions from absolute
coordinates not accounting for how real rendered heights combine once a
layout is redesigned for a narrow canvas.

Palette/MONO/fit()/T()/panel()/box_around()/stat_row()/metric_panel() are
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
# (exactly what runtime/scripts/run.sh invokes) leaves frame_width at the
# 16:9 DEFAULT (14.222...) even though the render is portrait -- every
# coordinate in this file is designed against a ~4.5-wide frame, so without
# this fix everything would render far too small and clustered dead-center.
# Copied verbatim from both sibling reels' vertical/scenes.py, which found
# and documented this exact bug. VERIFIED present and active here (not just
# commented) -- see FRICTIONAL.md for the explicit confirmation step.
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
    """Always renders Text at a large, hinting-safe font_size, then scales geometrically
    to the visually-intended size -- avoids a real Pango/Cairo small-font-size artifact
    that inserts visual gaps inside words (e.g. "video" -> "v ideo") when Text() is
    created directly at a small font_size."""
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
    value_t = T(value, color=value_color, font_size=value_font_size, font=MONO, weight="BOLD")
    return VGroup(label_t, value_t).arrange(DOWN, buff=0.12, aligned_edge=LEFT)


def metric_panel(label_text, label_color, row_group, fill, stroke, buff=0.25):
    label = fit(T(label_text, color=label_color, font_size=15, font=MONO, weight="BOLD"), MAX_W)
    content = VGroup(label, row_group).arrange(DOWN, buff=0.26)
    box = panel(width=content.width + 0.5, height=content.height + 0.4,
                fill=fill, stroke=stroke, corner_radius=0.12, opacity=1.0)
    box.move_to(content.get_center())
    return VGroup(box, content), box, content


# --------------------------------------------------------------------------- #
# B00 -- TITLE: silent, 3 narrower lines + handle.
# measured (silent) duration: 4.152s
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_line1 = fit(T("Shared Mutable State", color=PALETTE["ink"], font_size=32, weight="BOLD"), MAX_W)
        title_line2 = fit(T("in Singletons:", color=PALETTE["ink"], font_size=32, weight="BOLD"), MAX_W)
        title_line3 = fit(T("Reused Isn't Reset", color=PALETTE["ink"], font_size=28, weight="BOLD"), MAX_W)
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
        self.wait(2.552)


# --------------------------------------------------------------------------- #
# B01 -- EXEC-SUMMARY: badge stacked ABOVE name/role; summary re-wrapped.
# measured audio: 21.74s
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
            "This video: shared mutable",
            "state in singletons — an",
            "object built once, reused for",
            "every request, can silently",
            "carry state between calls.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=20), MAX_W) for l in summary_lines
        ]).arrange(DOWN, buff=0.14)

        content = VGroup(top_rule, header_col, summary, bottom_rule).arrange(DOWN, buff=0.4).move_to(ORIGIN)

        # Real GATE V edge-bleed BLOCKER found and fixed here: a fixed
        # height=7.3 put this card's frame half-height (3.65) past the
        # portrait safe half-height (3.4, confirmed via the real
        # manim_layout_audit.py --portrait safe-area printout), crossing the
        # top/bottom title-safe edge by ~0.25 units. Capped at 6.6 (half 3.3,
        # inside the 3.4 safe bound) instead of guessing a slightly-smaller
        # fixed number. See FRICTIONAL.md.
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
        self.wait(19.64)


# --------------------------------------------------------------------------- #
# B02 -- HOOK: singleton panel narrowed; tags stacked (already DOWN).
# measured audio: 32.52s
# --------------------------------------------------------------------------- #
class B02_LooksFreshHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("One singleton.", color=PALETTE["bg"], font_size=26), MAX_W)
        title2 = fit(T("Many requests.", color=PALETTE["bg"], font_size=26), MAX_W)
        title_block = VGroup(title, title2).arrange(DOWN, buff=0.1)
        title_block.to_edge(UP, buff=0.7)
        self.play(Write(title_block), run_time=0.5)
        self.wait(0.5)

        rows = VGroup(
            stat_row("BUILT:", "ONCE, AT STARTUP", PALETTE["bg"], PALETTE["teal_on_ink"]),
            stat_row("REUSED FOR:", "EVERY REQUEST", PALETTE["bg"], PALETTE["sage"]),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "THE SINGLETON (ONE INSTANCE)", PALETTE["gold"], rows,
            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title_block, DOWN, buff=0.45)

        self.play(Create(panel_box), run_time=0.4)
        self.wait(0.2)
        self.play(FadeIn(panel_content, lag_ratio=0.12), run_time=0.8)
        self.wait(0.8)

        trend_label = fit(T("EFFICIENT BECAUSE:", color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD"), MAX_W)
        trend_row = fit(T("IT'S REUSED", color=PALETTE["gold"], font_size=18, font=MONO, weight="BOLD"), MAX_W)
        trend_block = VGroup(trend_label, trend_row).arrange(DOWN, buff=0.1)
        trend_block.next_to(panel_group, DOWN, buff=0.4)
        self.play(FadeIn(trend_block), run_time=0.4)
        self.wait(0.5)

        looks_good = fit(T("'REUSED' AND 'RESET'", color=PALETTE["sage"], font_size=18, font=MONO, weight="BOLD"), MAX_W)
        looks_good.next_to(trend_block, DOWN, buff=0.28)
        self.play(FadeIn(looks_good), run_time=0.4)
        correct_tag = fit(T("ARE NOT THE SAME THING", color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        correct_tag.next_to(looks_good, DOWN, buff=0.2)
        self.play(FadeIn(correct_tag), run_time=0.3)
        self.wait(0.5)

        bottom_rule = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)
        bottom_rule.next_to(correct_tag, DOWN, buff=0.35)
        same_tag = fit(T("BUT CODE OFTEN ASSUMES IT.", color=PALETTE["sage"], font_size=16, font=MONO), MAX_W)
        same_tag.next_to(bottom_rule, DOWN, buff=0.3)
        self.play(Create(bottom_rule), FadeIn(same_tag), run_time=0.4)
        self.wait(0.3)

        # Real GATE V underfill MAJOR found and fixed here: the original
        # qmark/text/rule sizes + buff=0.7 only reached 48% of the portrait
        # safe area (min 55%) at both sampled times. Fixed with genuine
        # added content mass -- larger real qmark/text, wider real rules,
        # more real spacing -- never a padding rectangle. See FRICTIONAL.md.
        qmark = T("?", color=PALETTE["gold"], font_size=160, weight="BOLD")
        overlay_line1 = fit(T("Reused.", color=PALETTE["bg"], font_size=42, weight="BOLD"), MAX_W)
        overlay_line2 = fit(T("Was it actually reset?", color=PALETTE["bg"], font_size=34, weight="BOLD"), MAX_W)
        overlay_text = VGroup(overlay_line1, overlay_line2).arrange(DOWN, buff=0.25)
        top_rule2 = Line(LEFT * 1.8, RIGHT * 1.8, color=PALETTE["gold"], stroke_width=3)
        bottom_rule2 = Line(LEFT * 1.8, RIGHT * 1.8, color=PALETTE["gold"], stroke_width=3)
        overlay = VGroup(top_rule2, qmark, overlay_text, bottom_rule2).arrange(DOWN, buff=1.05).move_to(ORIGIN)

        content_group = VGroup(title_block, panel_group, trend_block, looks_good, correct_tag, bottom_rule, same_tag)
        self.play(FadeOut(content_group), run_time=0.5)
        self.play(FadeIn(overlay, scale=1.1), run_time=0.6)
        self.wait(25.42)


# --------------------------------------------------------------------------- #
# B03 -- FRAMEWORK: already single-column; each card's body re-wrapped.
# measured audio: 45.24s
# --------------------------------------------------------------------------- #
class B03_ThreeQuestionsFramework(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title1 = fit(T("Three questions,", color=PALETTE["ink"], font_size=26, weight="BOLD"), MAX_W)
        title2 = fit(T("before any example:", color=PALETTE["ink"], font_size=26, weight="BOLD"), MAX_W)
        title = VGroup(title1, title2).arrange(DOWN, buff=0.1)
        title.to_edge(UP, buff=0.6)
        self.play(Write(title), run_time=0.5)
        self.wait(0.7)

        def test_card(num, head_lines, body_lines):
            badge = Square(side_length=0.42, color=PALETTE["teal"], stroke_width=3,
                            fill_color=PALETTE["teal"], fill_opacity=0.12)
            badge_num = T(str(num), color=PALETTE["teal"], font_size=18, font=MONO, weight="BOLD")
            badge_num.move_to(badge.get_center())
            badge_group = VGroup(badge, badge_num)
            head_t = VGroup(*[fit(T(l, color=PALETTE["teal"], font_size=20, weight="BOLD"), MAX_W - 0.5) for l in head_lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            head_row = VGroup(badge_group, head_t).arrange(RIGHT, buff=0.2, aligned_edge=UP)
            body_t = VGroup(*[fit(T(l, color=PALETTE["ink"], font_size=16), MAX_W) for l in body_lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            row = VGroup(head_row, body_t).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            body_t.align_to(head_row, LEFT)
            return row

        card1 = test_card(1, ["Trace the", "Constructor"],
                           ["Does 'fresh' come from an", "independent resource, or a cache?"])
        card2 = test_card(2, ["Name the", "Boundary"],
                           ["Is this state request-scoped,", "or process-scoped? Say so."])
        card3 = test_card(3, ["Watch for", "Silence"],
                           ["When state leaks, does it error,", "or just answer worse?"])

        cards = VGroup(card1, card2, card3).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        list_panel = panel(width=cards.width + 0.8, height=cards.height + 0.7,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.next_to(title, DOWN, buff=0.4)
        cards.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.wait(0.25)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(12.13)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(12.13)
        self.play(FadeIn(card3, shift=UP * 0.1), run_time=0.5)
        self.wait(12.13)

        closing1 = fit(T("A boundary you didn't name", color=PALETTE["gold"], font_size=18, weight="BOLD"), MAX_W)
        closing2 = fit(T("is a boundary you didn't enforce.", color=PALETTE["gold"], font_size=18, weight="BOLD"), MAX_W)
        closing = VGroup(closing1, closing2).arrange(DOWN, buff=0.08)
        closing.to_edge(DOWN, buff=0.65)
        self.play(Write(closing), run_time=0.5)
        self.wait(5.00)


# --------------------------------------------------------------------------- #
# B04 -- WORKED-EXAMPLE: panel narrowed, rows stacked.
# measured audio: 44.42s
# --------------------------------------------------------------------------- #
class B04_SilentContamination(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title1 = fit(T("A singleton's", color=PALETTE["bg"], font_size=24, weight="BOLD"), MAX_W)
        title2 = fit(T("'rebuild()' call.", color=PALETTE["bg"], font_size=24, weight="BOLD"), MAX_W)
        title = VGroup(title1, title2).arrange(DOWN, buff=0.08)
        title.to_edge(UP, buff=0.6)
        top_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.8)

        req1_row = stat_row("REQUEST 1 (FEED SET A):", "COUNT = 1", PALETTE["bg"], PALETTE["teal_on_ink"])
        req2_row = stat_row("REQUEST 2 (FEED SET B):", "COUNT = 2", PALETTE["bg"], PALETTE["gold"])
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "NaiveRebuildStore -- REAL RUN", PALETTE["gold"], rows,
            fill=PALETTE["ink"], stroke=PALETTE["teal_on_ink"])
        panel_group.next_to(title, DOWN, buff=0.4)

        self.play(FadeIn(panel_content[0]), run_time=0.3)
        self.play(Create(panel_box), FadeIn(panel_content[1], lag_ratio=0.1), run_time=0.8)
        self.wait(1.5)

        pressure_label = fit(T("REQUEST 2 QUERY:", color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        pressure_val = fit(T("'ACME FRAUD?'", color=PALETTE["gold"], font_size=16, font=MONO, weight="BOLD"), MAX_W)
        pressure_block = VGroup(pressure_label, pressure_val).arrange(DOWN, buff=0.08)
        pressure_block.next_to(panel_group, DOWN, buff=0.4)
        self.play(FadeIn(pressure_block), run_time=0.4)
        self.wait(1.2)

        rank_label = fit(T("RESULTS RETURNED:", color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        rank_val_before = fit(T("[feedB]", color=PALETTE["sage"], font_size=17, font=MONO, weight="BOLD"), MAX_W)
        rank_row = VGroup(rank_label, rank_val_before).arrange(DOWN, buff=0.08)
        rank_row.next_to(pressure_block, DOWN, buff=0.45)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(1.4)

        rank_val_after = fit(T("[feedA, feedB]", color=PALETTE["crimson"], font_size=17, font=MONO, weight="BOLD"), MAX_W)
        rank_val_after.move_to(rank_val_before.get_center())
        self.play(FadeOut(rank_val_before), FadeIn(rank_val_after), run_time=0.4)
        self.wait(1.3)

        gap_tag = fit(T("LOOKS FRESH — ISN'T", color=PALETTE["crimson"], font_size=17, font=MONO, weight="BOLD"), MAX_W)
        gap_tag.next_to(rank_row, DOWN, buff=0.4)
        gap_box = box_around(gap_tag, buff=0.12, color=PALETTE["crimson"])
        self.play(FadeIn(gap_tag), run_time=0.3)
        self.play(Create(gap_box), run_time=0.3)
        self.wait(1.6)

        closing1 = fit(T("Feed A, deselected last request,", color=PALETTE["gold"], font_size=16), MAX_W)
        closing2 = fit(T("is still answering this one.", color=PALETTE["gold"], font_size=16), MAX_W)
        closing = VGroup(closing1, closing2).arrange(DOWN, buff=0.06)
        closing.to_edge(DOWN, buff=0.68)
        bottom_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        self.wait(32.72)


# --------------------------------------------------------------------------- #
# B05 -- FALSIFIABILITY: same narrowed panel + reset/result tags stacked.
# measured audio: 35.5s
# --------------------------------------------------------------------------- #
class B05_ExplicitResetHolds(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title1 = fit(T("Same call shape —", color=PALETTE["ink"], font_size=22, weight="BOLD"), MAX_W)
        title2 = fit(T("one explicit reset added.", color=PALETTE["ink"], font_size=22, weight="BOLD"), MAX_W)
        title = VGroup(title1, title2).arrange(DOWN, buff=0.08)
        title.to_edge(UP, buff=0.6)
        top_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["slate"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.6)

        req1_row = stat_row("REQUEST 1 (FEED SET A):", "COUNT = 1", PALETTE["ink"], PALETTE["teal"])
        req2_row = stat_row("REQUEST 2 (FEED SET B):", "COUNT = 1", PALETTE["ink"], PALETTE["slate"])
        rows = VGroup(req1_row, req2_row).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        panel_group, panel_box, panel_content = metric_panel(
            "ExplicitResetStore -- REAL RUN", PALETTE["slate"], rows,
            fill=PALETTE["bg"], stroke=PALETTE["slate"])
        panel_group.next_to(title, DOWN, buff=0.4)

        self.play(FadeIn(panel_content[0]), run_time=0.3)
        self.play(Create(panel_box), FadeIn(panel_content[1], lag_ratio=0.1), run_time=0.8)
        self.wait(0.4)

        check_box = Rectangle(width=req2_row.width + 0.25, height=req2_row.height + 0.15,
                               stroke_color=PALETTE["gold"], stroke_width=3, fill_opacity=0)
        check_box.move_to(req2_row.get_center())
        check_tag = fit(T("STALE COLLECTION DELETED FIRST", color=PALETTE["gold"], font_size=13, font=MONO, weight="BOLD"), MAX_W)
        check_tag.next_to(panel_group, DOWN, buff=0.3)
        self.play(Create(check_box), FadeIn(check_tag), run_time=0.4)
        self.wait(0.8)

        rank_label = fit(T("REQUEST 2 QUERY:", color=PALETTE["teal"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        rank_val = fit(T("'ACME FRAUD?'", color=PALETTE["slate"], font_size=16, font=MONO, weight="BOLD"), MAX_W)
        rank_row = VGroup(rank_label, rank_val).arrange(DOWN, buff=0.08)
        rank_row.next_to(VGroup(panel_group, check_tag), DOWN, buff=0.4)
        self.play(FadeIn(rank_row), run_time=0.4)
        self.wait(0.9)

        results_label = fit(T("RESULTS RETURNED:", color=PALETTE["teal"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        results_val = fit(T("[feedB]", color=PALETTE["slate"], font_size=17, font=MONO, weight="BOLD"), MAX_W)
        results_row = VGroup(results_label, results_val).arrange(DOWN, buff=0.08)
        results_row.next_to(rank_row, DOWN, buff=0.35)
        self.play(FadeIn(results_row), run_time=0.4)
        self.wait(0.5)

        caught_tag = fit(T("EXPLICIT RESET — NOTHING LEAKS", color=PALETTE["teal"], font_size=15, font=MONO, weight="BOLD"), MAX_W)
        caught_tag.next_to(results_row, DOWN, buff=0.4)
        caught_box = box_around(caught_tag, buff=0.12, color=PALETTE["teal"])
        self.play(FadeIn(caught_tag), run_time=0.3)
        self.play(Create(caught_box), run_time=0.3)
        self.wait(1.3)

        closing1 = fit(T("Same singleton — the boundary", color=PALETTE["ink"], font_size=18, weight="BOLD"), MAX_W)
        closing2 = fit(T("was enforced, not assumed.", color=PALETTE["ink"], font_size=18, weight="BOLD"), MAX_W)
        closing = VGroup(closing1, closing2).arrange(DOWN, buff=0.08)
        closing.to_edge(DOWN, buff=0.65)
        bottom_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["slate"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(Write(closing), Create(bottom_rule), run_time=0.5)
        self.wait(27.10)


# --------------------------------------------------------------------------- #
# B06 -- REAL-WORLD-NOTE: code-quote panel narrowed, one quoted line per row.
# measured audio: 45.65s
# --------------------------------------------------------------------------- #
class B06_MycroftRealWorldNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title1 = fit(T("A real bug —", color=PALETTE["ink"], font_size=22, weight="BOLD"), MAX_W)
        title2 = fit(T("found and fixed this week.", color=PALETTE["ink"], font_size=22, weight="BOLD"), MAX_W)
        title = VGroup(title1, title2).arrange(DOWN, buff=0.08)
        title.to_edge(UP, buff=0.62)
        top_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=2.5)
        top_rule.to_edge(UP, buff=0.5)
        self.play(Write(title), Create(top_rule), run_time=0.5)
        self.wait(0.6)

        file_tag = fit(T("rag.py — mycroft / Regulatory_QA", color=PALETTE["slate"], font_size=14, font=MONO, weight="BOLD"), MAX_W)
        file_tag.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(file_tag), run_time=0.4)
        self.wait(0.6)

        def code_block(file_label, code_lines, code_color):
            # Never build an empty-string Text("") continuation label --
            # Manim's Text("") has no points, so it's never repositioned by
            # arrange(), yet VGroup.height/get_top()/get_bottom() still fold
            # its origin-anchored bounding box into the group's extent,
            # silently inflating box_around()'s computed box height -- a
            # real bug the landscape ../scenes.py build hit and fixed first;
            # applied here from the start so it never needed re-discovering.
            lbl = fit(T(file_label, color=PALETTE["sage"], font_size=12, font=MONO), MAX_W)
            lines = VGroup(*[
                fit(T(l, color=code_color, font_size=15, font=MONO, weight="BOLD"), MAX_W) for l in code_lines
            ]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            return VGroup(lbl, lines).arrange(DOWN, buff=0.08, aligned_edge=LEFT)

        # Every quoted fragment below is an EXACT verbatim substring copied
        # from the real, live rag.py source (confirmed by direct read;
        # see FACTCHECK.md's verbatim accuracy check) -- no elided/
        # compressed/paraphrased lines (an earlier draft used fabricated
        # "..." elisions here; fixed to quote only genuinely verbatim
        # fragments, matching ../scenes.py's own fix).
        block1 = code_block("rag.py — build_vectorstore()", [
            "self.vectorstore = Chroma.from_documents(",
            "persist_directory=None",
        ], PALETTE["crimson"])
        block2 = code_block("rag.py — the fix (G1)", [
            "if self.vectorstore is not None:",
            'self.vectorstore._client.delete_collection("regulatory_feeds")',
        ], PALETTE["teal"])
        code_rows = VGroup(block1, block2).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        code_panel = panel(width=code_rows.width + 0.5, height=code_rows.height + 0.5,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.15, opacity=1.0)
        code_panel.next_to(file_tag, DOWN, buff=0.35)
        code_rows.move_to(code_panel.get_center())

        self.play(Create(code_panel), run_time=0.4)
        self.play(FadeIn(block1, shift=UP * 0.06), run_time=0.5)
        box_bug = box_around(block1, buff=0.1, color=PALETTE["crimson"])
        self.play(Create(box_bug), run_time=0.3)
        self.wait(1.7)
        self.play(FadeIn(block2, shift=UP * 0.06), run_time=0.5)
        box_fix = box_around(block2, buff=0.1, color=PALETTE["teal_on_ink"])
        self.play(Create(box_fix), run_time=0.3)
        self.wait(1.9)

        tag1 = fit(T("CHROMADB CACHED THE COLLECTION", color=PALETTE["gold"], font_size=13, font=MONO, weight="BOLD"), MAX_W)
        tag1b = fit(T("BY SETTINGS", color=PALETTE["gold"], font_size=13, font=MONO, weight="BOLD"), MAX_W)
        tag1_block = VGroup(tag1, tag1b).arrange(DOWN, buff=0.04)
        tag1_block.next_to(code_panel, DOWN, buff=0.3)
        self.play(FadeIn(tag1_block), run_time=0.4)
        self.wait(1.8)

        tag2 = fit(T("NOT BY THE OBJECT'S OWN IDENTITY", color=PALETTE["sage"], font_size=13, font=MONO, weight="BOLD"), MAX_W)
        tag2.next_to(tag1_block, DOWN, buff=0.22)
        self.play(FadeIn(tag2), run_time=0.4)
        self.wait(1.6)

        closing1 = fit(T("Already fixed — one explicit", color=PALETTE["ink"], font_size=15), MAX_W)
        closing2 = fit(T("teardown line, before rebuilding.", color=PALETTE["ink"], font_size=15), MAX_W)
        closing = VGroup(closing1, closing2).arrange(DOWN, buff=0.06)
        closing.to_edge(DOWN, buff=0.68)
        bottom_rule = Line(LEFT * 1.6, RIGHT * 1.6, color=PALETTE["gold"], stroke_width=2.5)
        bottom_rule.to_edge(DOWN, buff=0.5)
        self.play(FadeIn(closing, shift=UP * 0.1), Create(bottom_rule), run_time=0.4)
        self.wait(33.35)


# --------------------------------------------------------------------------- #
# B07 -- SCAFFOLDED-TASK: already single-column; items re-wrapped narrower.
# measured audio: 33.79s
# --------------------------------------------------------------------------- #
class B07_AuditChecklist(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Try this today:", color=PALETTE["ink"], font_size=26), MAX_W)
        title.to_edge(UP, buff=0.6)
        self.play(Write(title), run_time=0.5)
        self.wait(0.6)

        # Real GATE V underfill MAJOR found and fixed here: at the 50%
        # sample (before the closing text appears), this panel alone only
        # reached 55% of the portrait safe area -- right at the floor, and
        # measured just under it. Fixed with genuine added content mass --
        # larger real checkbox/text, more real spacing between items --
        # never a padding rectangle. See FRICTIONAL.md.
        def checklist_item(lines):
            box = Square(side_length=0.62, color=PALETTE["teal"], stroke_width=4, fill_opacity=0)
            check = VGroup(*[fit(T(l, color=PALETTE["ink"], font_size=19), MAX_W - 0.8) for l in lines]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            row = VGroup(box, check).arrange(RIGHT, buff=0.3, aligned_edge=UP)
            return row, box

        row1, box1 = checklist_item(["Find every singleton", "built once at start-up."])
        row2, box2 = checklist_item(["Check: does 'fresh' come", "from a cache you don't own?"])
        row3, box3 = checklist_item(["Name the boundary —", "request- or process-scoped?"])

        items = VGroup(row1, row2, row3).arrange(DOWN, aligned_edge=LEFT, buff=0.65)
        # Real GATE V edge-bleed BLOCKER found and fixed here: an uncapped
        # width=items.width+0.7 put this panel's half-width past the
        # portrait safe half-width (1.95) by ~0.1 units at both sampled
        # times. Capped at 3.8 (half 1.9) -- matches B09's own defensive
        # min() pattern, applied here after finding the real defect instead
        # of copying it proactively everywhere. See FRICTIONAL.md.
        list_panel = panel(width=min(items.width + 0.7, 3.8), height=items.height + 0.6,
                            fill=PALETTE["bg"], stroke=PALETTE["slate"], corner_radius=0.15, opacity=1.0)
        list_panel.next_to(title, DOWN, buff=0.5)
        items.move_to(list_panel.get_center())

        self.play(Create(list_panel), run_time=0.4)
        self.play(FadeIn(items), run_time=0.6)
        self.wait(0.7)

        def make_check(box):
            c1 = Line(box.get_corner(DL), box.get_center(), color=PALETTE["teal"], stroke_width=4)
            c2 = Line(box.get_center(), box.get_corner(UR), color=PALETTE["teal"], stroke_width=4)
            return VGroup(c1, c2)

        mark1, mark2, mark3 = make_check(box1), make_check(box2), make_check(box3)

        self.play(Create(mark1), run_time=0.3)
        self.wait(8.23)
        self.play(Create(mark2), run_time=0.3)
        self.wait(8.23)
        self.play(Create(mark3), run_time=0.3)
        self.wait(8.23)

        closing1 = fit(T("If you can't name the boundary", color=PALETTE["ink"], font_size=16), MAX_W)
        closing2 = fit(T("with a word, not a guess —", color=PALETTE["ink"], font_size=16), MAX_W)
        closing3 = fit(T("that's the one to fix first.", color=PALETTE["ink"], font_size=16), MAX_W)
        closing_block = VGroup(closing1, closing2, closing3).arrange(DOWN, buff=0.08)
        closing_block.to_edge(DOWN, buff=0.65)
        self.play(FadeIn(closing_block, shift=UP * 0.1), run_time=0.4)
        self.wait(5.00)


# --------------------------------------------------------------------------- #
# B08 -- TAKEAWAY: centered text, re-wrapped onto narrower lines.
# measured audio: 20.86s
# --------------------------------------------------------------------------- #
class B08_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        # Real GATE V underfill MAJOR found and fixed here: after capping
        # the frame width (edge-bleed fix above), fill dropped to 52% of
        # the portrait safe area (min 55%). Fixed with genuine added
        # content mass -- larger real text, more real spacing between the
        # two blocks -- never a padding rectangle. See FRICTIONAL.md.
        line1 = fit(T("A singleton being reused,", color=PALETTE["bg"], font_size=27), MAX_W)
        line1b = fit(T("and a singleton being reset,", color=PALETTE["bg"], font_size=27), MAX_W)
        line1c = fit(T("are two different properties.", color=PALETTE["bg"], font_size=27, weight="BOLD"), MAX_W)
        line2 = fit(T("Identity doesn't imply", color=PALETTE["gold"], font_size=29), MAX_W)
        line2b = fit(T("independence. Only a direct", color=PALETTE["gold"], font_size=29), MAX_W)
        line2c = fit(T("comparison catches the drift.", color=PALETTE["gold"], font_size=29, weight="BOLD"), MAX_W)

        block1 = VGroup(line1, line1b, line1c).arrange(DOWN, buff=0.22)
        block2 = VGroup(line2, line2b, line2c).arrange(DOWN, buff=0.25)
        content = VGroup(block1, block2).arrange(DOWN, buff=1.0).move_to(ORIGIN)

        # Real GATE V edge-bleed BLOCKER found and fixed here: an uncapped
        # width=content.width+0.7 put this frame's half-width past the
        # portrait safe half-width (1.95) by ~0.1 units. Capped at 3.8
        # (half 1.9), matching B09's own defensive min() pattern. See
        # FRICTIONAL.md.
        frame = panel(width=min(content.width + 0.7, 3.8), height=content.height + 0.8,
                       fill=PALETTE["ink"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)
        frame.move_to(content.get_center())

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(block1, shift=UP * 0.1), run_time=0.6)
        self.wait(2.6)
        self.play(FadeIn(block2, shift=UP * 0.1), run_time=0.6)
        self.wait(2.0)

        question_box = box_around(block2, buff=0.14, color=PALETTE["gold"])
        self.play(Create(question_box), run_time=0.3)
        self.wait(14.46)


# --------------------------------------------------------------------------- #
# B09 -- SIGN-OFF: unchanged composition; widths trimmed.
# measured audio: 1.51s
# --------------------------------------------------------------------------- #
class B09_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        # Real GATE V underfill MAJOR found and fixed here: the original
        # sizes + buff=0.5 only reached 42% of the portrait safe area (min
        # 55%) at both sampled times. Fixed with genuine added content mass
        # -- larger real text, more real spacing -- never a padding
        # rectangle. See FRICTIONAL.md.
        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=54), MAX_W + 0.3)
        accent = Line(LEFT * 1.3, RIGHT * 1.3, color=PALETTE["gold"], stroke_width=3)
        fixed_line = fit(T("explained with Claude Code", color=PALETTE["ink"], font_size=30), MAX_W)
        tagline = fit(T("in for Sai Pranavi J.", color=PALETTE["ink"], font_size=28), MAX_W)
        content = VGroup(handle, accent, fixed_line, tagline).arrange(DOWN, buff=1.0).move_to(ORIGIN)

        frame_w = min(content.width + 0.7, 3.9)
        frame_h = min(content.height + 0.8, 7.2)
        frame = panel(width=frame_w, height=frame_h,
                       fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.5)
        self.wait(1.01)
