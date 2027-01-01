"""
Manim scenes — 9:16 PORTRAIT VERTICAL COMPANION derived from
2027-01-01-the-score-that-didnt-get-the-memo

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
(B02's 2-column keyword-list row, B03's two-block comparison, B06's 2-card
row) is re-composed here as a single vertical chain / stacked column instead
— matching this fellow's sibling reels' own portrait-redesign convention.

This file proactively applies every systemic portrait fix this fellow's
sibling reels' vertical builds already documented finding the hard way (see
the K1 reel's own FRICTIONAL.md/BUILD-LOG.md, whose vertical B03/B04/B08 hit
real GATE V underfill on first pass and were fixed by enlarging fonts/
padding) — this file starts from those already-proven font sizes/paddings
for the equivalent dense beats (B03 code comparison, B04 diff block, B08
brand card) rather than re-discovering the same underfill the hard way:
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
    single widest element in any beat (the K1 sibling's B02 lesson: a
    height cap alone does not catch a panel that grows too WIDE after a
    font-size fix).
  - generous internal buffs/padding and enlarged type (16-17pt+ for dense
    code/table beats, not 12-14pt) on every beat, so real content fills
    60-80% of the safe area (canvas-fill requirement) — never an invisible
    spacer used only to pass a metric.
  - the whole visible block (title through closing caption) built as one
    centered VGroup rather than top-anchored, avoiding the sibling reels'
    own documented underfill/edge-bleed defect before ever rendering this
    aspect.

Beat-by-beat redesign notes:
  B00 TitleCard            — 3-line title, narrowed.
  B01 ExecSummary           — badge stacked above name/role; summary
                               re-wrapped across narrower lines.
  B02 TwoListsOneFlag       — parent's 2-column keyword-list row -> stacked
                               column (enforcement block, then fraud block).
  B03 TwoSourcesOfTruth     — parent's two labeled code blocks -> stacked
                               column, same real word-count comparison.
  B04 OneSourceOfTruth      — parent's 3-pair diff block -> narrower, same
                               single-column shape, height- AND
                               width-capped (the K1 sibling's B04 lesson).
  B05 CorrectedNine         — parent's rows-table panel -> narrower
                               stacked-rows panel, same real numbers.
  B06 HonestLimits          — parent's 2-card side-by-side -> stacked
                               column.
  B07 Statement             — unchanged composition; narrower, re-wrapped.
  B08 BrandOutro            — unchanged composition; widths trimmed (the
                               K1 sibling's B08 lesson: add fill via
                               inter-element buff, not font size alone,
                               once MAX_W is maxed out).

Palette/MONO/fit()/T()/panel()/box_around() are copied verbatim from
../scenes.py for visual continuity. See ../scenes.py for the full beat-by-
beat build history (timing derivations, source citations) — nothing about
WHAT is said or WHEN changes here, only how it is laid out for the narrow
canvas. TIMING: identical measured Kokoro durations as the parent (same
mp3/ files, reused byte-for-byte): B00=4.101224 B01=22.68 B02=28.368
B03=24.936 B04=18.864 B05=40.896 B06=30.624 B07=9.192 B08=1.512.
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

        title_lines = ["The Score That", "Didn't Get", "the Memo"]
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
# measured audio: 22.68s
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
            "(L1) where two",
            "independently-",
            "written keyword",
            "lists for the same",
            "concept disagreed",
            "— a flagged item's",
            "score missed it.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=19)) for l in summary_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(top_rule, name_block, summary, bottom_rule).arrange(DOWN, buff=0.3)
        if block.height > 6.6:
            block.scale_to_fit_height(6.6)
        block.move_to(ORIGIN)

        frame = panel(width=3.9, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(VGroup(name, role), shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        # sum of plays = 2.1s; remainder tuned to the measured 22.68s Kokoro
        # length (22.68 - 2.1 = 20.58)
        self.wait(20.58)


# --------------------------------------------------------------------------- #
# B02 — HOOK: parent's 2-column keyword-list row -> stacked column
# (enforcement block, then fraud block).
# measured audio: 28.368s
# --------------------------------------------------------------------------- #
class B02_TwoListsOneFlag(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title_lines = ["One concept.", "Two keyword lists."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["bg"], font_size=22)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        def list_block(heading, broader_n, narrower_n, missing_n, color):
            head = fit(T(heading, color=color, font_size=18, font=MONO, weight="BOLD"))

            def mini(label, count):
                lab = fit(T(label, color=PALETTE["bg"], font_size=13, font=MONO))
                cnt = T(str(count), color=color, font_size=28, font=MONO, weight="BOLD")
                blk = VGroup(lab, cnt).arrange(DOWN, buff=0.14)
                bg = panel(width=1.55, height=blk.height + 0.4, fill=PALETTE["ink"], stroke=color)
                blk.move_to(bg.get_center())
                return VGroup(bg, blk)

            broader = mini("broader", broader_n)
            narrower = mini("narrower", narrower_n)
            pair = VGroup(broader, narrower).arrange(RIGHT, buff=0.25)
            fit(pair, MAX_W)

            missing = fit(T(f"{missing_n} words never move it",
                            color=PALETTE["crimson"], font_size=14, weight="BOLD"))

            blk = VGroup(head, pair, missing).arrange(DOWN, buff=0.18)
            return blk, narrower

        enf_block, enf_narrow = list_block("ENFORCEMENT", 7, 3, 4, PALETTE["sage"])
        fraud_block, fraud_narrow = list_block("FRAUD", 6, 2, 4, PALETTE["teal_on_ink"])

        stack = VGroup(enf_block, fraud_block).arrange(DOWN, buff=0.4)

        zinger_lines = ["Flagged right.", "Scored wrong."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=24, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, stack, zinger).arrange(DOWN, buff=0.35)
        if block.height > 6.8:
            block.scale_to_fit_height(6.8)
        block.move_to(ORIGIN)

        enf_flag = box_around(enf_narrow, buff=0.07, color=PALETTE["crimson"])
        fraud_flag = box_around(fraud_narrow, buff=0.07, color=PALETTE["crimson"])
        enf_flag.move_to(enf_narrow.get_center())
        fraud_flag.move_to(fraud_narrow.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(0.6)
        self.play(FadeIn(enf_block), run_time=0.4)
        self.play(Create(enf_flag), run_time=0.3)
        self.wait(0.4)
        self.play(FadeIn(fraud_block), run_time=0.4)
        self.play(Create(fraud_flag), run_time=0.3)
        self.wait(0.4)
        self.play(Write(zinger), run_time=0.6)
        # sum of plays = 0.5+0.4+0.3+0.4+0.3+0.6 = 2.5s
        # waits above = 0.6+0.4+0.4 = 1.4s; remainder tuned to the measured
        # 28.368s Kokoro length (28.368 - 2.5 - 1.4 = 24.468), plus a +0.2s
        # render-safety buffer: this beat's raw Manim-rendered duration landed a
        # single frame short of its frame-ceil render_duration_s target in the
        # landscape build, and compile.py's small-delta retime path (setpts
        # slow-down to stretch into an exact match) drops the boundary frame in
        # that direction — applied proactively here too (same parent-beat
        # audio/timing) rather than re-discovering it on this aspect (see
        # ../BUILD-LOG.md/../FRICTIONAL.md).
        self.wait(24.668)


# --------------------------------------------------------------------------- #
# B03 — SETUP: parent's two labeled code blocks -> stacked column, same real
# word-count comparison. measured audio: 24.936s
# --------------------------------------------------------------------------- #
class B03_TwoSourcesOfTruth(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Two lists, one", "concept, free to", "disagree."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=27)) for l in title_lines
        ]).arrange(DOWN, buff=0.13)

        broad1 = fit(T("enforcement:", color=PALETTE["slate"], font_size=19, font=MONO, weight="BOLD"))
        broad2 = fit(T("7 words tracked", color=PALETTE["slate"], font_size=19, font=MONO, weight="BOLD"))
        broad3 = fit(T("fraud: 6 words", color=PALETTE["slate"], font_size=19, font=MONO, weight="BOLD"))
        broad_lines = VGroup(broad1, broad2, broad3).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        broad_panel = panel(width=broad_lines.width + 0.6, height=broad_lines.height + 0.55,
                             fill=PALETTE["ink"], stroke=PALETTE["slate"])
        broad_lines.move_to(broad_panel.get_center())
        block1 = VGroup(broad_panel, broad_lines)
        cap1_lines = ["extractKeywords() —", "sets the flags", "(authoritative)"]
        cap1 = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=17)) for l in cap1_lines
        ]).arrange(DOWN, buff=0.08)

        narrow1 = fit(T("enforcement check:", color=PALETTE["crimson"], font_size=19, font=MONO, weight="BOLD"))
        narrow2 = fit(T("only 3 words", color=PALETTE["crimson"], font_size=19, font=MONO, weight="BOLD"))
        narrow3 = fit(T("fraud check: only 2", color=PALETTE["crimson"], font_size=19, font=MONO, weight="BOLD"))
        narrow_lines = VGroup(narrow1, narrow2, narrow3).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        narrow_panel = panel(width=narrow_lines.width + 0.6, height=narrow_lines.height + 0.55,
                              fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        narrow_lines.move_to(narrow_panel.get_center())
        block2 = VGroup(narrow_panel, narrow_lines)
        cap2_lines = ["calculateBasicUrgency()", "— its own separate,", "narrower, hard-coded check"]
        cap2 = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=17)) for l in cap2_lines
        ]).arrange(DOWN, buff=0.08)

        zinger_lines = ["Written separately.", "Free to drift."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=23, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.13)

        content = VGroup(title, block1, cap1, block2, cap2, zinger).arrange(DOWN, buff=0.3)
        # height cap 6.6 (not 7.0): the real portrait title-safe y-budget is
        # +/-3.4 (6.8 total) — 7.0 overflowed it by 0.1 on both the title (top)
        # and zinger (bottom), caught by GATE B's layout audit before ever
        # rendering the true master (see BUILD-LOG.md/FRICTIONAL.md).
        if content.height > 6.6:
            content.scale_to_fit_height(6.6)
        content.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(0.8)
        self.play(Create(broad_panel), run_time=0.3)
        self.play(FadeIn(broad_lines), run_time=0.4)
        self.play(FadeIn(cap1, shift=UP * 0.05), run_time=0.4)
        self.wait(1.0)
        self.play(Create(narrow_panel), run_time=0.3)
        self.play(FadeIn(narrow_lines), run_time=0.4)
        self.play(FadeIn(cap2, shift=UP * 0.05), run_time=0.4)
        self.wait(1.0)
        self.play(Write(zinger), run_time=0.6)
        # sum of plays = 0.5+0.3+0.4+0.4+0.3+0.4+0.4+0.6 = 3.3s
        # waits above = 0.8+1.0+1.0 = 2.8s; remainder tuned to the
        # measured 24.936s Kokoro length (24.936 - 3.3 - 2.8 = 18.836)
        self.wait(18.836)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: parent's 3-pair diff block -> narrower single column.
# measured audio: 18.864s
# --------------------------------------------------------------------------- #
class B04_OneSourceOfTruth(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["One list. One", "source of truth."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=22)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        def diff_pair(minus_lines, plus_lines):
            minus = VGroup(*[
                fit(T(l, color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD"))
                for l in minus_lines
            ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            plus = VGroup(*[
                fit(T(l, color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD"))
                for l in plus_lines
            ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            minus_box = box_around(minus, buff=0.08, color=PALETTE["crimson"])
            plus_box = box_around(plus, buff=0.08, color=PALETTE["sage"])
            return VGroup(VGroup(minus, minus_box), VGroup(plus, plus_box)).arrange(
                DOWN, buff=0.18, aligned_edge=LEFT)

        pair1 = diff_pair(
            ["- calculateBasicUrgency(", "  title, content) {"],
            ["+ calculateBasicUrgency(", "  title, content,", "  keywordMatches) {"],
        )
        pair2 = diff_pair(
            ["- if (text.includes(", "  'enforcement'...))"],
            ["+ if (keywordMatches.", "  enforcement)"],
        )
        pair3 = diff_pair(
            ["- if (text.includes(", "  'fraud'...))"],
            ["+ if (keywordMatches.", "  fraud)"],
        )

        diff_block = VGroup(pair1, pair2, pair3).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        diff_panel = panel(width=diff_block.width + 0.6, height=diff_block.height + 0.7,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        diff_group = fit(diff_group, MAX_W)

        footnote_lines = ["determineImpactLevel and", "the call site: untouched."]
        footnote = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=17)) for l in footnote_lines
        ]).arrange(DOWN, buff=0.1)

        # Whole-block centered VGroup (title through footnote), not a fixed
        # title.to_edge(UP) + independently height-capped diff_group: with 3
        # diff pairs (vs. the K1 sibling's simpler 1-pair layout) a fixed top
        # anchor plus a generous inner height cap pushed the footnote off the
        # bottom of the frame entirely (GATE B caught this as a real
        # off-frame error on the true master, first pass — see
        # BUILD-LOG.md/FRICTIONAL.md). Capping the WHOLE assembled block at
        # the real portrait title-safe budget (6.6, not the 8.0 frame
        # hard-edge) keeps every element inside +/-3.4y with room to spare.
        content = VGroup(title, diff_group, footnote).arrange(DOWN, buff=0.4)
        if content.height > 6.6:
            content.scale_to_fit_height(6.6)
        content.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(0.6)
        self.play(Create(diff_panel), run_time=0.3)
        for pair in (pair1, pair2, pair3):
            self.play(FadeIn(pair), run_time=0.45)
            self.wait(0.35)
        self.play(FadeIn(footnote, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.3+0.45*3+0.4 = 2.55s
        # waits above = 0.6+0.35*3 = 1.65s; remainder tuned to the
        # measured 18.864s Kokoro length (18.864 - 2.55 - 1.65 = 14.664), plus a
        # +0.2s render-safety buffer (same frame-boundary/retime-direction issue
        # as B02 above — see that beat's comment and ../BUILD-LOG.md).
        self.wait(14.864)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: parent's rows-table panel -> narrower stacked-rows
# panel, same real numbers. measured audio: 40.896s
# --------------------------------------------------------------------------- #
class B05_CorrectedNine(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Re-derived from the", "real text. A clean 9."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=21)) for l in title_lines
        ]).arrange(DOWN, buff=0.1)

        def row(label_lines, result, color):
            lab = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=14, font=MONO)) for l in label_lines
            ]).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            res = fit(T(result, color=color, font_size=21, font=MONO, weight="BOLD"))
            block = VGroup(lab, res).arrange(DOWN, buff=0.13)
            return block

        rows = VGroup(
            row(["Total rows, live"], "411", PALETTE["gold"]),
            row(["Fixture rows,", "excluded"], "3", PALETTE["crimson"]),
            row(["Reproducible rows"], "408", PALETTE["sage"]),
            row(["Corrected", "urgency_score"], "9 rows", PALETTE["sage"]),
            row(["Changed", "impact_level"], "0 rows", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.26)
        rows_panel = panel(width=max(rows.width + 0.7, MAX_W), height=rows.height + 0.6,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        nine_box = box_around(rows[3], buff=0.1, color=PALETTE["gold"])
        nine_box.move_to(rows[3].get_center())

        totals_lines = ["Pushed to the fork", "remote. No caveat."]
        totals = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=17, weight="BOLD")) for l in totals_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, rows_group, totals).arrange(DOWN, buff=0.3)
        if block.height > 6.9:
            block.scale_to_fit_height(6.9)
        block.move_to(ORIGIN)
        nine_box.move_to(rows[3].get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.0)
        self.play(FadeIn(rows_group, shift=UP * 0.1), run_time=0.4)
        self.wait(1.3)
        self.play(Create(nine_box), run_time=0.3)
        self.wait(1.2)
        self.play(FadeIn(totals, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.4+0.3+0.4 = 1.6s
        # waits above = 1.0+1.3+1.2 = 3.5s; remainder tuned to
        # the measured 40.896s Kokoro length (40.896 - 1.6 - 3.5 = 35.796)
        self.wait(35.796)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: parent's 2-card side-by-side -> stacked column.
# measured audio: 30.624s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=26, weight="BOLD"))
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(1.2)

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
            ["1. Everything downstream", "of urgency_score/impact_level"],
            ["determineImpactLevel's own", "thresholds (K1), extractKeywords",
             "itself, the 4 informational", "categories, every downstream",
             "reader — all untouched."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            ["2. 3 fixture rows, left", "exactly as stored"],
            ["Ids 2/3/4 predate this code", "entirely — no version of this",
             "function can derive them.", "Flagged, not corrected."],
            PALETTE["crimson"],
        )
        stack = VGroup(card1, card2).arrange(DOWN, buff=0.3)
        stack.next_to(title, DOWN, buff=0.4)
        if stack.height > 6.0:
            stack.scale_to_fit_height(6.0)
            stack.next_to(title, DOWN, buff=0.4)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.6)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.6)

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
        # waits above = 1.2+2.6+2.6 = 6.4s; remainder tuned to the measured
        # 30.624s Kokoro length (30.624 - 2.2 - 6.4 = 22.024), plus a +0.2s
        # render-safety buffer (same frame-boundary/retime-direction issue as
        # B02 above — see that beat's comment and ../BUILD-LOG.md).
        self.wait(22.224)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: unchanged composition; narrower, re-wrapped.
# measured audio: 9.192s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "Two keyword lists",
            "for one concept",
            "is one list away",
            "from drifting",
            "again.",
        ]
        line2 = [
            "A bug that flags",
            "it right and scores",
            "it wrong is still",
            "a bug.",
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
        # tuned to the measured 9.192s Kokoro length (9.192 - 1.7 - 1.0 = 6.492)
        self.wait(6.492)


# --------------------------------------------------------------------------- #
# B08 — SIGN-OFF: unchanged composition; widths trimmed.
# measured audio: 1.512s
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
        # sum of plays = 0.45s; remainder tuned to the measured 1.512s Kokoro length,
        # plus a +0.2s render-safety buffer (same frame-boundary/retime-direction
        # issue as B02 above — see that beat's comment and ../BUILD-LOG.md).
        self.wait(1.262)
