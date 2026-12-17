"""
Manim scenes for 2026-12-02-the-alert-that-trusted-the-wrong-score
"The Alert That Trusted the Wrong Score"

Built under the toolkit's submission spec (effective 2026-09-07): see
brutalist/docs/FELLOWS-SUBMISSION.md and PIPELINE-SAFETY.md. B00 is a
declared-silent beat (audio_policy: "silence" in beat_sheet.json, real
silent mp3 generated via ffmpeg anullsrc) per build_safety.py's gate that
hard-fails any undeclared silent required-audio beat.

B00_TitleCard          — silent title card (TITLE)
B01_ExecSummary         — spoken personal-intro card, incl. required verbatim
                          intro line (EXEC-SUMMARY)
B02_WrongFieldHook      — the real mechanism: one IF node gate reads
                          urgency_score only, never impact_level (HOOK)
B03_KeywordMismatch     — the real determineImpactLevel()/
                          calculateBasicUrgency() keyword-list mismatch that
                          lets the two fields disagree (SETUP)
B04_TheGateDiff         — the real diff: number condition -> string regex
                          condition, llm_downgrade/combineOperation unchanged
                          (DISCOVERY-FIX)
B05_LiveGateComparison  — this session's own live query against the real
                          mycroft_intelligence DB: 119 -> 131, 12 newly
                          included / 0 newly excluded (VERIFICATION)
B06_HonestLimits        — 2 honest-limit cards, full weight: scoring itself
                          untouched; committed locally, not yet pushed
                          (HONEST-LIMITS)
B07_Statement           — takeaway statement card (TAKEAWAY)
B08_BrandOutro          — @HumanitariansAI sign-off (SIGN-OFF)

All 9 beats are self-contained Manim scenes, no pantry stills, no Remotion.
Palette + house idioms (fit(), T(), panel(), box_around()) copied verbatim
from this fellow's closest siblings — 2026-11-24-the-chat-that-remembered-
what-you-forgot (G1), 2026-11-19-the-dashboard-that-forgot-what-day-it-was
(F1), 2026-11-03-the-dashboard-that-disagreed-with-its-own-alerts (D1) — for
visual consistency across the series. Plain Text (Pango) throughout, never
Integer/DecimalNumber/MathTex — no LaTeX installed.

Every quoted code line (B02/B03/B04's mechanism, keyword lists and diff) and
every count/result (B05's live-DB table) is verbatim from the real source
cited in SOURCES.md:
  - scripts/regulatory-intel/workflow.dev.json ("High Priority Filter" node,
    post-fix; the scorer node's jsCode: determineImpactLevel(),
    calculateBasicUrgency(), keywordCategories.fraud — read-only, not
    modified by this build; the fix is already committed, ea887d4)
  - scripts/regulatory-intel/H1-VERIFICATION.md (the bug mechanism, the
    pre-fix condition block, the diff, the verification narrative)
  - this session's own live psql query against localhost:5431/
    mycroft_intelligence (119 -> 131, 12 newly included / 0 newly excluded,
    cross-checked against H1-VERIFICATION.md's own reported numbers)
Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement
cards, which are intentionally shorter restatements of their own spoken
narration (same convention as every sibling reel) — the spoken VO itself
also paraphrases code identifiers into plain English (per FACTCHECK.md),
while the ON-SCREEN code/diff/table text is verbatim throughout.

TIMING NOTE: self.wait()/run_time values are tuned to each beat's *measured*
Kokoro audio duration (beat_sheet.json -> actual_duration_s), not a
pre-audio estimate, per the toolkit's audio-first rule:
B00=4.101224 B01=22.06 B02=26.95 B03=28.44 B04=26.02 B05=29.93 B06=28.34
B07=12.58 B08=1.51. Every self.play(run_time=...)/self.wait() value in each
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

        title_lines = ["The Alert That Trusted", "the Wrong Score"]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=42, weight="BOLD"), 12.0) for l in title_lines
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
# line + one-line thesis). measured audio: 22.06s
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
            "This video: a bug (H1) where the one",
            "gate deciding who gets an alert email",
            "checked a numeric score, and never",
            "checked the severity label this whole",
            "system already trusts — so Critical",
            "items could quietly never alert.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=24), 11.4) for l in summary_lines
        ]).arrange(DOWN, buff=0.16)

        VGroup(top_rule, header_row, summary, bottom_rule).arrange(DOWN, buff=0.55).move_to(ORIGIN)

        frame = panel(width=11.6, height=6.9, fill=PALETTE["bg"], stroke=PALETTE["gold"],
                       corner_radius=0.2, opacity=0.0)
        frame.set_stroke(width=2.5)

        self.play(Create(frame), run_time=0.3)
        self.play(Create(top_rule), run_time=0.3)
        self.play(Create(badge), FadeIn(initials), run_time=0.4)
        self.play(FadeIn(name_block, shift=UP * 0.1), run_time=0.5)
        self.play(FadeIn(summary, shift=UP * 0.1), Create(bottom_rule), run_time=0.6)
        # sum of plays = 0.3+0.3+0.4+0.5+0.6 = 2.1s; remainder tuned to the
        # measured 22.06s Kokoro length (22.06 - 2.1 = 19.96)
        self.wait(19.96)


# --------------------------------------------------------------------------- #
# B02 — HOOK: the real mechanism — one IF node gate reads urgency_score
# only, never impact_level. [Source: H1-VERIFICATION.md "The bug";
# workflow.dev.json "High Priority Filter" node + connections]
# measured audio: 26.95s
# --------------------------------------------------------------------------- #
class B02_WrongFieldHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("One gate. Two fields. Only one gets read.",
                       color=PALETTE["bg"], font_size=30), 12.4)

        item = T("every scraped item", color=PALETTE["bg"], font_size=21, font=MONO)
        item_panel = panel(width=item.width + 1.0, height=item.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        item.move_to(item_panel.get_center())
        item_group = VGroup(item_panel, item)

        gate_lines = [
            T('"High Priority Filter" (IF node):', color=PALETTE["teal_on_ink"], font_size=18,
              font=MONO, weight="BOLD"),
            T("urgency_score > 6", color=PALETTE["bg"], font_size=22, font=MONO, weight="BOLD"),
            T("impact_level: (never read)", color=PALETTE["crimson"], font_size=19, font=MONO),
        ]
        gate_block = VGroup(*gate_lines).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        gate_panel = panel(width=gate_block.width + 1.0, height=gate_block.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        gate_block.move_to(gate_panel.get_center())
        gate_group = VGroup(gate_panel, gate_block)
        unread_box = box_around(gate_lines[2], buff=0.08, color=PALETTE["crimson"])

        email = T("Generate Email", color=PALETTE["bg"], font_size=21, font=MONO)
        email_panel = panel(width=email.width + 1.0, height=email.height + 0.8,
                             fill=PALETTE["ink"], stroke=PALETTE["sage"])
        email.move_to(email_panel.get_center())
        email_group = VGroup(email_panel, email)

        arrow1 = Arrow(LEFT * 1.3, RIGHT * 1.3, color=PALETTE["bg"], stroke_width=4, buff=0)
        arrow2 = Arrow(LEFT * 1.3, RIGHT * 1.3, color=PALETTE["bg"], stroke_width=4, buff=0)
        flow = VGroup(item_group, arrow1, gate_group, arrow2, email_group).arrange(RIGHT, buff=0.55)
        fit(flow, 12.4)

        zinger = fit(T("Two fields, computed by two different rules — and this gate only ever listened to one.",
                        color=PALETTE["teal_on_ink"], font_size=25, weight="BOLD"), 12.4)

        content = VGroup(title, flow, zinger).arrange(DOWN, buff=1.15)
        if content.height > 6.6:
            content.scale_to_fit_height(6.6)
        content.move_to(ORIGIN)
        unread_box.move_to(gate_lines[2].get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.1)
        self.play(FadeIn(item_group, shift=RIGHT * 0.1), run_time=0.3)
        self.play(GrowArrow(arrow1), run_time=0.25)
        self.play(FadeIn(gate_group, shift=RIGHT * 0.1), run_time=0.4)
        self.wait(1.2)
        self.play(Create(unread_box), run_time=0.4)
        self.wait(1.3)
        self.play(GrowArrow(arrow2), run_time=0.25)
        self.play(FadeIn(email_group, shift=RIGHT * 0.1), run_time=0.3)
        self.wait(1.0)
        self.play(Write(zinger), run_time=0.7)
        # sum of plays = 0.5+0.3+0.25+0.4+0.4+0.25+0.3+0.7 = 3.1s
        # waits above = 1.1+1.2+1.3+1.0 = 4.6s; remainder tuned to the
        # measured 26.95s Kokoro length (26.95 - 3.1 - 4.6 = 19.25)
        self.wait(19.25)


# --------------------------------------------------------------------------- #
# B03 — SETUP: the real determineImpactLevel()/calculateBasicUrgency()
# keyword-list mismatch. [Source: workflow.dev.json scorer node's jsCode;
# H1-VERIFICATION.md]
# measured audio: 28.44s
# --------------------------------------------------------------------------- #
class B03_KeywordMismatch(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Two functions. Two keyword lists.",
                       color=PALETTE["ink"], font_size=32), 12.6)

        # Left: determineImpactLevel's fraud category (6 keywords) -> Critical.
        left_header = T("scorer jsCode, fraud keywords ->", color=PALETTE["teal_on_ink"],
                         font_size=16, font=MONO, weight="BOLD")
        left_header2 = T("determineImpactLevel(): 'Critical'", color=PALETTE["teal_on_ink"],
                          font_size=16, font=MONO, weight="BOLD")
        kw_all = ["fraud,", "misrepresentation,", "ponzi,", "manipulation,",
                  "insider trading,", "scheme"]
        kw_core = {"fraud,", "manipulation,"}
        kw_mobs = []
        for w in kw_all:
            color = PALETTE["bg"] if w in kw_core else PALETTE["crimson"]
            weight = "NORMAL" if w in kw_core else "BOLD"
            kw_mobs.append(T(w, color=color, font_size=19, font=MONO, weight=weight))
        kw_block = VGroup(*kw_mobs).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        left_block = VGroup(left_header, left_header2, kw_block).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        left_panel = panel(width=left_block.width + 1.0, height=left_block.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["crimson"])
        left_block.move_to(left_panel.get_center())
        left_group = VGroup(left_panel, left_block)

        # Right: calculateBasicUrgency's narrower bump (only 2 of those words).
        right_header = T("calculateBasicUrgency():", color=PALETTE["teal_on_ink"], font_size=16,
                          font=MONO, weight="BOLD")
        right_line1 = T("score = 5  // baseline", color=PALETTE["bg"], font_size=19, font=MONO)
        right_line2 = T('if (text.includes("fraud") ||', color=PALETTE["sage"], font_size=18,
                         font=MONO)
        right_line3 = T('    text.includes("manipulation"))', color=PALETTE["sage"], font_size=18,
                         font=MONO)
        right_line4 = T("  score += 1   // only these 2 words", color=PALETTE["sage"], font_size=18,
                         font=MONO)
        right_block = VGroup(right_header, right_line1, right_line2, right_line3, right_line4).arrange(
            DOWN, buff=0.28, aligned_edge=LEFT)
        right_panel = panel(width=right_block.width + 1.0, height=right_block.height + 0.8,
                             fill=PALETTE["ink"], stroke=PALETTE["sage"])
        right_block.move_to(right_panel.get_center())
        right_group = VGroup(right_panel, right_block)

        row = VGroup(left_group, right_group).arrange(RIGHT, buff=0.6)

        caption = fit(T('"Ponzi scheme" / "insider trading" -> Critical, score never moves past 5-6.',
                        color=PALETTE["crimson"], font_size=23), 12.4)

        content = VGroup(title, row, caption).arrange(DOWN, buff=0.55)
        if content.height > 6.6:
            content.scale_to_fit_height(6.6)
        content.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(0.9)
        self.play(Create(left_panel), run_time=0.3)
        self.play(FadeIn(left_block), run_time=0.6)
        self.wait(1.3)

        extra_words = VGroup(*[m for w, m in zip(kw_all, kw_mobs) if w not in kw_core])
        extra_box = box_around(extra_words, buff=0.1, color=PALETTE["crimson"])
        self.play(Create(extra_box), run_time=0.4)
        self.wait(1.2)

        self.play(FadeIn(right_group, shift=UP * 0.1), run_time=0.5)
        self.wait(1.4)

        self.play(FadeIn(caption, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.3+0.6+0.4+0.5+0.4 = 2.7s
        # waits above = 0.9+1.3+1.2+1.4 = 4.8s; remainder tuned to
        # the measured 28.44s Kokoro length (28.44 - 2.7 - 4.8 = 20.94)
        self.wait(20.94)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: the real diff, number condition -> string regex
# condition, llm_downgrade/combineOperation unchanged.
# [Source: H1-VERIFICATION.md "The fix", commit ea887d4]
# measured audio: 26.02s
# --------------------------------------------------------------------------- #
class B04_TheGateDiff(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("One field swapped. Nothing else.",
                       color=PALETTE["ink"], font_size=28), 12.4)
        title.to_edge(UP, buff=0.65)
        self.play(Write(title), run_time=0.5)
        self.wait(0.9)

        minus_str1 = '- "number": [{ "value1": "urgency_score",'
        minus_str2 = '-   "operation": "larger", "value2": 6 }]'
        minus_line1 = T(minus_str1, color=PALETTE["crimson"], font_size=17, font=MONO, weight="BOLD")
        minus_line2 = T(minus_str2, color=PALETTE["crimson"], font_size=17, font=MONO, weight="BOLD")
        minus_lines = VGroup(minus_line1, minus_line2).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        minus_box = box_around(minus_lines, buff=0.09, color=PALETTE["crimson"])
        minus_box._qc_intentional = True
        minus_block = VGroup(minus_lines, minus_box)

        plus_str1 = '+ "string": [{ "value1": "impact_level",'
        plus_str2 = '+   "operation": "regex", "value2": "^(Critical|High)$" }]'
        plus_line1 = T(plus_str1, color=PALETTE["sage"], font_size=17, font=MONO, weight="BOLD")
        plus_line2 = T(plus_str2, color=PALETTE["sage"], font_size=15, font=MONO, weight="BOLD")
        plus_lines = VGroup(plus_line1, plus_line2).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        plus_box = box_around(plus_lines, buff=0.09, color=PALETTE["sage"])
        plus_box._qc_intentional = True
        plus_block = VGroup(plus_lines, plus_box)

        unchanged = T('"boolean": [{ "value1": "llm_downgrade", "value2": false }]',
                      color=PALETTE["bg"], font_size=15, font=MONO)
        unchanged2 = T('"combineOperation": "all"', color=PALETTE["bg"], font_size=17, font=MONO)

        diff_block = VGroup(minus_block, plus_block, unchanged, unchanged2).arrange(
            DOWN, buff=0.3, aligned_edge=LEFT)

        diff_panel = panel(width=max(diff_block.width + 1.0, 11.6), height=diff_block.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        diff_group.next_to(title, DOWN, buff=0.5)

        footnote = fit(T("llm_downgrade and combineOperation: \"all\" — untouched, still ANDed in.",
                          color=PALETTE["slate"], font_size=20), 12.2)
        footnote.next_to(diff_group, DOWN, buff=0.45)

        self.play(Create(diff_panel), run_time=0.3)
        self.play(FadeIn(minus_lines), run_time=0.3)
        self.play(Create(minus_box), run_time=0.3)
        self.wait(1.1)
        self.play(FadeIn(plus_lines), run_time=0.4)
        self.play(Create(plus_box), run_time=0.3)
        self.wait(1.1)
        self.play(FadeIn(unchanged), FadeIn(unchanged2), run_time=0.4)
        self.wait(1.2)
        self.play(FadeIn(footnote, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.3+0.3+0.3+0.4+0.3+0.4+0.4 = 2.9s
        # waits above = 0.9+1.1+1.1+1.2 = 4.3s; remainder tuned to
        # the measured 26.02s Kokoro length (26.02 - 2.9 - 4.3 = 18.82)
        self.wait(18.82)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: this session's own live query against the real
# mycroft_intelligence DB. [Source: this session's own psql query against
# localhost:5431/mycroft_intelligence; H1-VERIFICATION.md "Why this matters"]
# measured audio: 29.93s
# --------------------------------------------------------------------------- #
class B05_LiveGateComparison(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Ran against the live DB. 411 rows.",
                       color=PALETTE["ink"], font_size=28), 12.6)

        def row(label, result, color):
            lab = fit(T(label, color=PALETTE["bg"], font_size=18, font=MONO), 7.6)
            res = fit(T(result, color=color, font_size=20, font=MONO, weight="BOLD"), 4.6)
            return VGroup(lab, res).arrange(RIGHT, buff=0.45)

        rows = VGroup(
            row("Old gate (urgency_score > 6)", "119 pass", PALETTE["crimson"]),
            row("New gate (impact_level in Crit/High)", "131 pass", PALETTE["sage"]),
            row("Newly included / newly excluded", "12 / 0", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        rows_panel = panel(width=max(rows.width + 0.9, 11.6), height=rows.height + 0.75,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        example_header = T("2 of the 12 newly-included rows:", color=PALETTE["teal_on_ink"],
                            font_size=16, font=MONO, weight="BOLD")
        ex1 = fit(T('id 153  Critical  score 5  "SEC Charges 21 Individuals... Insider Trading Scheme"',
                     color=PALETTE["bg"], font_size=14, font=MONO), 11.4)
        ex2 = fit(T('id 322  Critical  score 6  "Illinois advisor indicted in $4M Ponzi fraud scheme"',
                     color=PALETTE["bg"], font_size=14, font=MONO), 11.4)
        example_block = VGroup(example_header, ex1, ex2).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        example_panel = panel(width=max(example_block.width + 0.7, 11.6), height=example_block.height + 0.5,
                               fill=PALETTE["ink"], stroke=PALETTE["gold"])
        example_block.move_to(example_panel.get_center())
        example_group = VGroup(example_panel, example_block)

        totals = fit(T("strict superset — a widening, never a trade-off", color=PALETTE["slate"],
                       font_size=24, weight="BOLD"), 11.8)

        block = VGroup(title, rows_group, example_group, totals).arrange(DOWN, buff=0.38)
        if block.height > 6.7:
            block.scale_to_fit_height(6.7)
        block.move_to(ORIGIN)

        new_row_box = box_around(rows[1], buff=0.1, color=PALETTE["sage"])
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
        # sum of plays = 0.5+0.4+0.3+0.5+0.4 = 2.1s
        # waits above = 1.1+1.5+1.0+1.6 = 5.2s; remainder tuned to
        # the measured 29.93s Kokoro length (29.93 - 2.1 - 5.2 = 22.63)
        self.wait(22.63)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: 2 honest-limit cards, side by side, full weight.
# [Source: H1-VERIFICATION.md "What's NOT touched"; this session's own
# git log/status on feature/regulatory-intelligence-hardening]
# measured audio: 28.34s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=34, weight="BOLD"), 11.5)
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(1.3)

        def limit_card(heading, lines, color):
            head = fit(T(heading, color=color, font_size=18, weight="BOLD", line_spacing=1.2), 5.6)
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=16, line_spacing=1.2), 5.6) for l in lines
            ]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            bg = panel(width=6.0, height=content.height + 0.6, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            "1. Scoring itself is\nout of scope here",
            ["determineImpactLevel() and the", "urgency-score keyword lists (G1/D1's", "domain) are unchanged — this", "changes which field gates alerting."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            "2. Committed locally,\nnot pushed yet",
            ["Commit ea887d4 sits on this feature", "branch, on top of G1 — it has NOT", "been pushed to the fork remote.", "Pushing is a human decision."],
            PALETTE["crimson"],
        )
        cards = VGroup(card1, card2).arrange(RIGHT, buff=0.5)
        cards.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.3)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.3)

        divider = Line(LEFT * 3.0, RIGHT * 3.0, color=PALETTE["gold"], stroke_width=2.5)
        divider.next_to(cards, DOWN, buff=0.35)
        closing = fit(T("Full weight. Neither one softened.", color=PALETTE["teal_on_ink"], font_size=22, weight="BOLD"), 11.5)
        closing.next_to(divider, DOWN, buff=0.3)

        self.play(Create(divider), run_time=0.3)
        self.play(FadeIn(closing, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.5+0.5+0.3+0.4 = 2.2s
        # waits above = 1.3+2.3+2.3 = 5.9s; remainder tuned to the measured
        # 28.34s Kokoro length (28.34 - 2.2 - 5.9 = 20.24)
        self.wait(20.24)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: statement card.
# measured audio: 12.58s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "A gate is only as",
            "good as the field",
            "it reads.",
        ]
        line2 = [
            "Checking a number that's",
            "supposed to track severity",
            "isn't the same as checking",
            "severity.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=32), 11.8) for l in lines
        ]).arrange(DOWN, buff=0.28)
        bottom = VGroup(*[
            # crimson, not gold: gold is this file's PALETTE fill-only color
            # and a direct gold-on-cream text line is a known low-contrast
            # defect in this fellow's sibling reels — crimson is already
            # proven legible as text on "bg" elsewhere in this file.
            fit(T(l, color=PALETTE["crimson"], font_size=25, weight="BOLD"), 11.8) for l in line2
        ]).arrange(DOWN, buff=0.24)

        content = VGroup(top, bottom).arrange(DOWN, buff=0.65).move_to(ORIGIN)
        frame_w = max(content.width + 1.4, 11.8)
        frame_h = max(content.height + 1.1, 6.2)
        frame = panel(width=frame_w, height=frame_h,
                      fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        divider = Line(LEFT * 2.6, RIGHT * 2.6, color=PALETTE["gold"], stroke_width=2.5)
        divider.move_to(np.array(top.get_bottom()) / 2 + np.array(bottom.get_top()) / 2)

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(top, shift=UP * 0.1), run_time=0.6)
        self.wait(1.1)
        self.play(Create(divider), run_time=0.2)
        self.play(FadeIn(bottom, shift=UP * 0.1), run_time=0.6)
        # sum of plays = 0.3+0.6+0.2+0.6 = 1.7s; waits above = 1.1s; remainder
        # tuned to the measured 12.58s Kokoro length (12.58 - 1.7 - 1.1 = 9.78)
        self.wait(9.78)


# --------------------------------------------------------------------------- #
# B08 — SIGN-OFF: @HumanitariansAI, explained with Claude Code, in for Sai
# Pranavi J. Very short beat (1.51s measured) — narration is just
# "Explained with Claude Code."
# measured audio: 1.51s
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
        # sum of plays = 0.45s; remainder tuned to the measured 1.51s Kokoro length
        self.wait(1.06)
