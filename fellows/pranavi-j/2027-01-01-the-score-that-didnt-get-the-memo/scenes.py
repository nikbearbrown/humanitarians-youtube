"""
Manim scenes for 2027-01-01-the-score-that-didnt-get-the-memo
"The Score That Didn't Get the Memo"

Built under the toolkit's submission spec (effective 2026-09-07): see
brutalist/docs/FELLOWS-SUBMISSION.md and PIPELINE-SAFETY.md.

B00_TitleCard          — silent title card (TITLE)
B01_ExecSummary        — spoken personal-intro card, incl. required verbatim
                         intro line (EXEC-SUMMARY)
B02_TwoListsOneFlag    — the real mechanism's shape: two independently-written
                         keyword lists for the same two concepts (enforcement:
                         7 broader words vs. 3 narrower words; fraud: 6 vs. 2),
                         the missing words flagged (HOOK)
B03_TwoSourcesOfTruth  — the real extractKeywords() broader keywordCategories
                         lines and the real calculateBasicUrgency() narrower
                         inline text.includes() checks, pre-fix (SETUP)
B04_OneSourceOfTruth   — the real diff: calculateBasicUrgency gains a
                         keywordMatches parameter, its two narrower inline
                         checks replaced by keywordMatches.enforcement /
                         keywordMatches.fraud (DISCOVERY-FIX)
B05_CorrectedNine      — this session's own live re-derivation against the
                         real mycroft_intelligence DB: 411 total / 3 excluded
                         fixture rows / 408 reproducible / 9 corrected
                         urgency_score / 0 impact_level changes, pushed to
                         fork remote (VERIFICATION)
B06_HonestLimits       — 2 honest-limit cards, full weight: everything
                         downstream of urgency_score/impact_level untouched,
                         and the 3 non-reproducible fixture rows left as-is,
                         disclosed but not corrected (HONEST-LIMITS)
B07_Statement          — takeaway statement card (TAKEAWAY)
B08_BrandOutro         — @HumanitariansAI sign-off (SIGN-OFF)

All 9 beats are self-contained Manim scenes, no pantry stills, no Remotion.
Palette + house idioms (fit(), T(), panel(), box_around()) copied verbatim
from this fellow's closest sibling — 2026-12-23-the-tier-that-couldnt-exist
(K1, this build's direct template) — for visual consistency across the series.
Plain Text (Pango) throughout, never Integer/DecimalNumber/MathTex — no LaTeX
installed.

Every quoted code line (B03/B04's mechanism and diff) and every count/result
(B02's keyword-list counts, B05's live-DB re-derivation) is verbatim from the
real source cited in SOURCES.md:
  - scripts/regulatory-intel/workflow.dev.json ("Keyword Analysis & Urgency
    Scoring" node, pre-fix 4bd9a74-parent state and current d80ad57 — read-
    only, not modified by this build; the fix is already committed AND
    pushed)
  - scripts/regulatory-intel/L1-VERIFICATION.md (the bug mechanism, the
    pre-fix condition, the diff, the verification narrative)
  - this session's own live psql queries + Python re-derivation against
    localhost:5431/mycroft_intelligence (411 total; 3 non-reproducible
    fixture rows 2/3/4; 408 reproducible; 9 corrected ids
    112/153/338/347/483/555/1008/1028/1093; 0 impact_level changes —
    an exact match to L1-VERIFICATION.md's own reported figures)
Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement
cards, which are intentionally shorter restatements of their own spoken
narration (same convention as every sibling reel) — the spoken VO itself
also paraphrases code identifiers into plain English (per FACTCHECK.md),
while the ON-SCREEN code/diff/table text is verbatim throughout.

TIMING NOTE: self.wait()/run_time values are tuned to each beat's *measured*
Kokoro audio duration (beat_sheet.json -> actual_duration_s), generated
2027-01-01 via generate_audio_kokoro.py, not a pre-audio estimate, per the
toolkit's audio-first rule:
B00=4.101224 B01=22.68 B02=28.368 B03=24.936 B04=18.864 B05=40.896 B06=30.624
B07=9.192 B08=1.512. Every self.play(run_time=...)/self.wait() value in each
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

        title_lines = ["The Score That", "Didn't Get the Memo"]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=40, weight="BOLD"), 12.0) for l in title_lines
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
# line + one-line thesis). measured audio: 22.68s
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
            "This video: a bug (L1) where two",
            "independently-written keyword",
            "lists for the same two concepts",
            "disagreed — letting a flagged",
            "item's score miss what it was",
            "flagged for.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=24), 11.4) for l in summary_lines
        ]).arrange(DOWN, buff=0.14)

        VGroup(top_rule, header_row, summary, bottom_rule).arrange(DOWN, buff=0.5).move_to(ORIGIN)

        frame = panel(width=11.6, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(name_block, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        # sum of plays = 0.3+0.3+0.4+0.5+0.6 = 2.1s; remainder tuned to the
        # measured 22.68s Kokoro length (22.68 - 2.1 = 20.58)
        self.wait(20.58)


# --------------------------------------------------------------------------- #
# B02 — HOOK: two independently-written keyword lists for the same two
# concepts — enforcement: 7 broader words vs. 3 narrower words (4 missing);
# fraud: 6 broader words vs. 2 narrower words (4 missing). The missing words
# are what the scorer's own narrower check never sees.
# [Source: L1-VERIFICATION.md "The bug"; this session's own read of
# workflow.dev.json]
# measured audio: 28.368s
# --------------------------------------------------------------------------- #
class B02_TwoListsOneFlag(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("One concept. Two keyword lists.",
                       color=PALETTE["bg"], font_size=38), 12.2)

        def list_column(heading, broader_n, narrower_n, missing_n, color):
            head = T(heading, color=color, font_size=26, font=MONO, weight="BOLD")

            def mini(label, count):
                lab = T(label, color=PALETTE["bg"], font_size=19, font=MONO)
                cnt = T(str(count), color=color, font_size=50, font=MONO, weight="BOLD")
                blk = VGroup(lab, cnt).arrange(DOWN, buff=0.24)
                bg = panel(width=2.7, height=blk.height + 0.8, fill=PALETTE["ink"], stroke=color)
                blk.move_to(bg.get_center())
                return VGroup(bg, blk)

            broader = mini("broader list", broader_n)
            narrower = mini("narrower list", narrower_n)
            pair = VGroup(broader, narrower).arrange(RIGHT, buff=0.4)

            missing = fit(T(f"{missing_n} words never move the score",
                            color=PALETTE["crimson"], font_size=21, weight="BOLD"), 6.0)

            col = VGroup(head, pair, missing).arrange(DOWN, buff=0.4)
            return col, narrower

        enf_col, enf_narrow = list_column("ENFORCEMENT", 7, 3, 4, PALETTE["sage"])
        fraud_col, fraud_narrow = list_column("FRAUD", 6, 2, 4, PALETTE["teal_on_ink"])

        columns = VGroup(enf_col, fraud_col).arrange(RIGHT, buff=0.8)
        fit(columns, 12.0)

        zinger = fit(T("Flagged correctly. Scored wrong.",
                        color=PALETTE["crimson"], font_size=40, weight="BOLD"), 12.2)

        content = VGroup(title, columns, zinger).arrange(DOWN, buff=0.65)
        if content.height > 7.0:
            content.scale_to_fit_height(7.0)
        content.move_to(ORIGIN)

        enf_flag = box_around(enf_narrow, buff=0.08, color=PALETTE["crimson"])
        fraud_flag = box_around(fraud_narrow, buff=0.08, color=PALETTE["crimson"])
        enf_flag.move_to(enf_narrow.get_center())
        fraud_flag.move_to(fraud_narrow.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(0.6)
        self.play(FadeIn(enf_col), FadeIn(fraud_col), run_time=0.5)
        self.wait(0.4)
        self.play(Create(enf_flag), Create(fraud_flag), run_time=0.4)
        self.wait(0.5)
        self.play(Write(zinger), run_time=0.6)
        # sum of plays = 0.5+0.5+0.4+0.6 = 2.0s; waits above = 0.6+0.4+0.5 = 1.5s;
        # remainder tuned to the measured 28.368s Kokoro length
        # (28.368 - 2.0 - 1.5 = 24.868), plus a +0.2s render-safety buffer: this
        # scene's raw Manim-rendered duration landed a single frame short of its
        # frame-ceil render_duration_s target, and compile.py's small-delta
        # retime path (setpts slow-down to stretch into an exact match) drops
        # the boundary frame in that direction — confirmed via direct ffprobe
        # comparison of manim/B02.mp4 vs. clips/B02.mp4 during this build (see
        # BUILD-LOG.md/FRICTIONAL.md). Padding the raw render past the target
        # (instead of just under it) moves this beat onto the proven-safe
        # compress/trim path; the extra 0.2s is an unnarrated hold, not lost
        # content.
        self.wait(25.068)


# --------------------------------------------------------------------------- #
# B03 — SETUP: the real extractKeywords() broader keywordCategories lines and
# the real calculateBasicUrgency() narrower inline text.includes() checks,
# pre-fix — two independently-written lists for the same two concepts.
# [Source: workflow.dev.json "Keyword Analysis & Urgency Scoring" jsCode,
# pre-fix state; L1-VERIFICATION.md "The bug"]
# measured audio: 24.936s
# --------------------------------------------------------------------------- #
class B03_TwoSourcesOfTruth(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Two lists, one concept, free to disagree.",
                       color=PALETTE["ink"], font_size=30), 12.8)

        enf_broad = T("enforcement: [..., 'violation', 'sanctioned', 'charged', 'settled']",
                       color=PALETTE["slate"], font_size=16, font=MONO, weight="BOLD")
        fraud_broad = T("fraud: [..., 'misrepresentation', 'ponzi', 'insider trading', 'scheme']",
                         color=PALETTE["slate"], font_size=16, font=MONO, weight="BOLD")
        broad_lines = VGroup(enf_broad, fraud_broad).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        broad_panel = panel(width=max(broad_lines.width + 1.2, 11.8), height=broad_lines.height + 0.75,
                             fill=PALETTE["ink"], stroke=PALETTE["slate"])
        broad_lines.move_to(broad_panel.get_center())
        block1 = VGroup(broad_panel, broad_lines)
        cap1 = fit(T("extractKeywords() — sets is_enforcement / the fraud flag (authoritative)",
                      color=PALETTE["slate"], font_size=19), 12.0)

        enf_narrow = T("if (text.includes('enforcement') || ...('penalty') || ...('fine')) score += 2;",
                        color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        fraud_narrow = T("if (text.includes('fraud') || text.includes('manipulation')) score += 1;",
                          color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        narrow_lines = VGroup(enf_narrow, fraud_narrow).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        narrow_panel = panel(width=max(narrow_lines.width + 1.2, 11.8), height=narrow_lines.height + 0.75,
                              fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        narrow_lines.move_to(narrow_panel.get_center())
        block2 = VGroup(narrow_panel, narrow_lines)
        cap2 = fit(T("calculateBasicUrgency() — its own separate, narrower, hard-coded check",
                      color=PALETTE["crimson"], font_size=19), 12.0)

        zinger = fit(T("Written independently. Free to drift.",
                        color=PALETTE["slate"], font_size=28, weight="BOLD"), 12.5)

        content = VGroup(title, block1, cap1, block2, cap2, zinger).arrange(DOWN, buff=0.38)
        if content.height > 6.7:
            content.scale_to_fit_height(6.7)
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
# B04 — DISCOVERY/FIX: the real diff — calculateBasicUrgency gains a
# keywordMatches parameter, its two narrower inline checks replaced by
# keywordMatches.enforcement / keywordMatches.fraud.
# [Source: L1-VERIFICATION.md "The fix", commit d80ad57]
# measured audio: 18.864s
# --------------------------------------------------------------------------- #
class B04_OneSourceOfTruth(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("One list. One source of truth.",
                       color=PALETTE["ink"], font_size=28), 12.4)
        title.to_edge(UP, buff=0.95)
        self.play(Write(title), run_time=0.5)
        self.wait(0.6)

        sig_minus = T("- function calculateBasicUrgency(title, content) {",
                       color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        sig_plus = T("+ function calculateBasicUrgency(title, content, keywordMatches) {",
                      color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")

        enf_minus = T("-   if (text.includes('enforcement') || ...) score += 2;",
                       color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        enf_plus = T("+   if (keywordMatches.enforcement) score += 2;",
                      color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")

        fraud_minus = T("-   if (text.includes('fraud') || ...) score += 1;",
                         color=PALETTE["crimson"], font_size=16, font=MONO, weight="BOLD")
        fraud_plus = T("+   if (keywordMatches.fraud) score += 1;",
                        color=PALETTE["sage"], font_size=16, font=MONO, weight="BOLD")

        pairs = [(sig_minus, sig_plus), (enf_minus, enf_plus), (fraud_minus, fraud_plus)]
        pair_groups = []
        for minus, plus in pairs:
            minus_box = box_around(minus, buff=0.07, color=PALETTE["crimson"])
            plus_box = box_around(plus, buff=0.07, color=PALETTE["sage"])
            pair_groups.append(VGroup(
                VGroup(minus, minus_box), VGroup(plus, plus_box)
            ).arrange(DOWN, buff=0.16, aligned_edge=LEFT))

        diff_block = VGroup(*pair_groups).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        diff_panel = panel(width=max(diff_block.width + 1.0, 12.0), height=diff_block.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        diff_group = fit(diff_group, 12.6)
        diff_group.next_to(title, DOWN, buff=0.4)

        footnote = fit(T("determineImpactLevel's thresholds and the call site: untouched by this fix.",
                          color=PALETTE["slate"], font_size=18), 12.2)
        footnote.next_to(diff_group, DOWN, buff=0.35)

        self.play(Create(diff_panel), run_time=0.3)
        for minus_plus in pair_groups:
            self.play(FadeIn(minus_plus), run_time=0.45)
            self.wait(0.35)
        self.play(FadeIn(footnote, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.3+0.45*3+0.4 = 2.55s
        # waits above = 0.6+0.35*3 = 1.65s; remainder tuned to the
        # measured 18.864s Kokoro length (18.864 - 2.55 - 1.65 = 14.664),
        # plus a +0.2s render-safety buffer (same frame-boundary/retime-direction
        # issue as B02 above — see that beat's comment and BUILD-LOG.md).
        self.wait(14.864)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: this session's own live re-derivation against the real
# mycroft_intelligence DB, from the real stored title/content text, not a
# re-aggregation of stored numeric columns.
# [Source: this session's own psql + Python re-derivation against
# localhost:5431/mycroft_intelligence; L1-VERIFICATION.md "Verification"]
# measured audio: 40.896s
# --------------------------------------------------------------------------- #
class B05_CorrectedNine(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Re-derived from the real text. A clean 9.",
                       color=PALETTE["ink"], font_size=32), 12.8)

        def row(label, result, color):
            lab = fit(T(label, color=PALETTE["bg"], font_size=21, font=MONO), 8.6)
            res = fit(T(result, color=color, font_size=24, font=MONO, weight="BOLD"), 4.6)
            return VGroup(lab, res).arrange(RIGHT, buff=0.5)

        rows = VGroup(
            row("Total rows, live", "411", PALETTE["gold"]),
            row("Hand-seeded fixture rows, excluded", "3", PALETTE["crimson"]),
            row("Reproducible rows", "408", PALETTE["sage"]),
            row("Get a corrected urgency_score", "9 rows", PALETTE["sage"]),
            row("Change impact_level", "0 rows", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        rows_panel = panel(width=max(rows.width + 1.3, 12.2), height=rows.height + 1.05,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        nine_box = box_around(rows[3], buff=0.12, color=PALETTE["gold"])
        nine_box.move_to(rows[3].get_center())

        totals = fit(T("Committed and pushed to the fork remote — no caveat.",
                       color=PALETTE["slate"], font_size=26, weight="BOLD"), 12.3)

        block = VGroup(title, rows_group, totals).arrange(DOWN, buff=0.45)
        if block.height > 6.7:
            block.scale_to_fit_height(6.7)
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
# B06 — HONEST-LIMITS: 2 honest-limit cards, side by side, full weight.
# [Source: L1-VERIFICATION.md "What's NOT touched"; this session's own
# git fetch/log on feature/regulatory-intelligence-hardening]
# measured audio: 30.624s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=34, weight="BOLD"), 11.5)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(1.2)

        def limit_card(heading, lines, color):
            head = fit(T(heading, color=color, font_size=17, weight="BOLD", line_spacing=1.2), 5.8)
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=15, line_spacing=1.2), 5.8) for l in lines
            ]).arrange(DOWN, buff=0.13, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.24, aligned_edge=LEFT)
            bg = panel(width=6.1, height=content.height + 0.6, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            "1. Everything downstream\nof urgency_score/impact_level",
            ["determineImpactLevel's own thresholds", "(K1, already fixed), extractKeywords",
             "itself, the 4 purely informational", "categories (compliance/crypto/",
             "securities/derivatives), and every", "downstream reader — all untouched.",
             "This fix only corrects what the", "score is allowed to count."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            "2. 3 fixture rows,\nleft exactly as stored",
            ["Ids 2/3/4 predate this code", "entirely — no version of this",
             "function can derive them from", "their real stored content.",
             "Flagged here for visibility,", "not corrected."],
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
        # waits above = 1.2+2.6+2.6 = 6.4s; remainder tuned to the measured
        # 30.624s Kokoro length (30.624 - 2.2 - 6.4 = 22.024), plus a +0.2s
        # render-safety buffer (same frame-boundary/retime-direction issue as
        # B02 above — see that beat's comment and BUILD-LOG.md).
        self.wait(22.224)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: statement card.
# measured audio: 9.192s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "Two keyword lists for",
            "one concept is one list",
            "away from drifting again.",
        ]
        line2 = [
            "A bug that flags it right",
            "and scores it wrong",
            "is still a bug.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=28), 11.8) for l in lines
        ]).arrange(DOWN, buff=0.24)
        bottom = VGroup(*[
            # crimson, not gold: gold is this file's PALETTE fill-only color
            # and a direct gold-on-cream text line is a known low-contrast
            # defect in this fellow's sibling reels — crimson is already
            # proven legible as text on "bg" elsewhere in this file.
            fit(T(l, color=PALETTE["crimson"], font_size=24, weight="BOLD"), 11.8) for l in line2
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
        # tuned to the measured 9.192s Kokoro length (9.192 - 1.7 - 1.0 = 6.492)
        self.wait(6.492)


# --------------------------------------------------------------------------- #
# B08 — SIGN-OFF: @HumanitariansAI, explained with Claude Code, in for Sai
# Pranavi J. Very short beat (1.512s measured) — narration is just
# "Explained with Claude Code."
# measured audio: 1.512s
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
        # sum of plays = 0.45s; remainder tuned to the measured 1.512s Kokoro length,
        # plus a +0.2s render-safety buffer (same frame-boundary/retime-direction
        # issue as B02 above — see that beat's comment and BUILD-LOG.md).
        self.wait(1.262)
