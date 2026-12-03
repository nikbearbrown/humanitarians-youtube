"""
Manim scenes for 2026-11-24-the-chat-that-remembered-what-you-forgot
"The Chat That Remembered What You Forgot"

Built under the toolkit's submission spec (effective 2026-09-07): see
brutalist/docs/FELLOWS-SUBMISSION.md and PIPELINE-SAFETY.md. B00 is a
declared-silent beat (audio_policy: "silence" in beat_sheet.json, real
silent mp3 generated via ffmpeg anullsrc) per build_safety.py's gate that
hard-fails any undeclared silent required-audio beat.

B00_TitleCard                  — silent title card (TITLE)
B01_ExecSummary                 — spoken personal-intro card (EXEC-SUMMARY)
B02_SharedClientHook            — the singleton + persist_directory=None +
                                   chromadb SharedSystemClient mechanism:
                                   the arithmetic that guarantees a shared
                                   collection (HOOK)
B03_SingletonAndCall             — the real pre-fix build_vectorstore()
                                   body, the real _rag_engine singleton,
                                   and chat.py's real ask_question() call
                                   sequence (SETUP)
B04_TwoLineFix                   — the real two-line diff adding the
                                   delete_collection guard; what was
                                   deliberately left alone (DISCOVERY-FIX)
B05_LeakVerificationTable         — this session's real before/after live
                                   chromadb/langchain harness results
                                   (VERIFICATION)
B06_HonestLimits                 — 2 honest-limit cards, full weight
                                   (HONEST-LIMITS)
B07_Statement                    — takeaway statement card (TAKEAWAY)
B08_BrandOutro                   — @HumanitariansAI sign-off (SIGN-OFF)

All 9 beats are self-contained Manim scenes, no pantry stills, no Remotion.
Palette + house idioms (fit(), T(), panel(), box_around()) copied from this
fellow's closest siblings,
"Weekly STEM video Engineering work: Weekly work video"/scenes.py (F1) and
2026-11-03-the-dashboard-that-disagreed-with-its-own-alerts/scenes.py (D1),
for visual consistency across the series. Plain Text (Pango) throughout,
never Integer/DecimalNumber/MathTex — no LaTeX installed.

Every quoted code line (B02/B03's mechanism and code, B04's diff) and every
count/result (B05's live-harness table) is verbatim from the real source
cited in SOURCES.md:
  - Regulatory_QA/backend/app/rag.py ("RegulatoryRAG.build_vectorstore()",
    "_rag_engine"/"get_rag_engine()", read-only, not modified by this
    build — the fix is already committed, ae470ff)
  - Regulatory_QA/backend/app/routers/chat.py ("ask_question()" call
    sequence, read-only)
  - scripts/regulatory-intel/G1-VERIFICATION.md (the bug mechanism, the
    diff, the verification narrative)
  - verification/verify_vectorstore_leak_output.txt (this session's own
    live chromadb/langchain harness run)
Nothing paraphrased except the B01/B02/B06/B07 on-screen summary/statement
cards, which are intentionally shorter restatements of their own spoken
narration (same convention as every sibling reel) — the spoken VO itself
also paraphrases code identifiers into plain English (per FACTCHECK.md),
while the ON-SCREEN code/diff/table text is verbatim throughout.

TIMING NOTE: self.wait()/run_time values are tuned to each beat's *measured*
Kokoro audio duration (beat_sheet.json -> actual_duration_s), not the
pre-audio estimate, per the toolkit's audio-first rule: B00=4.104 B01=18.84
B02=28.46 B03=23.78 B04=25.01 B05=30.98 B06=25.32 B07=14.69 B08=1.51. Every
self.play(run_time=...)/self.wait() value in each scene below was summed
against these measured durations before rendering (see BUILD-LOG.md /
FRICTIONAL.md). compile.py time-stretches the rendered clip a small amount
to match render_duration_s exactly (frame-ceil of the measured audio), so
exact-to-the-millisecond scene timing is not required, but close timing
keeps that stretch negligible.

CANVAS-FILL NOTE: every beat below wraps its real content in a generously
sized, visibly bordered frame/panel sized from the content's OWN measured
bounds (never an oversized invisible rectangle used only to pass a metric)
per this project's canvas-fill requirement (60-80% of the safe area), and
builds its whole visible block as one centered VGroup (title through
closing caption) rather than top-anchoring, per the sibling reels'
documented underfill lessons — applied proactively here rather than
re-discovered.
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
# measured (silent) duration: 4.104s — fixed target, not measured narration.
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["The Chat That Remembered", "What You Forgot"]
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
        # sum of plays = 1.6s; remainder tuned to the measured 4.104s silent track
        self.wait(2.504)


# --------------------------------------------------------------------------- #
# B01 — EXEC-SUMMARY: spoken personal-intro card (name + one-line thesis).
# measured audio: 18.84s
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
            "This video: a chat backend whose",
            "so-called fresh vectorstore wasn't",
            "fresh at all — every rebuild quietly",
            "kept every earlier turn's deselected",
            "feeds, so a user could get answers",
            "quoting documents they'd removed.",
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
        # measured 18.84s Kokoro length (18.84 - 2.1 = 16.74)
        self.wait(16.74)


# --------------------------------------------------------------------------- #
# B02 — HOOK: the singleton + persist_directory=None + chromadb
# SharedSystemClient mechanism — the arithmetic that guarantees a shared
# collection. [Source: rag.py; G1-VERIFICATION.md "The bug"]
# measured audio: 28.46s
# --------------------------------------------------------------------------- #
class B02_SharedClientHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("One engine instance. Every chat request.",
                       color=PALETTE["bg"], font_size=26), 12.2)

        def tile(heading, value, color, val_fs=20):
            head_txt = fit(T(heading, color=PALETTE["bg"], font_size=15, line_spacing=1.2), 3.9)
            val_txt = fit(T(value, color=color, font_size=val_fs, font=MONO, weight="BOLD"), 3.9)
            content = VGroup(head_txt, val_txt).arrange(DOWN, buff=0.28)
            bg = panel(width=4.1, height=content.height + 0.9, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        t_implies = tile("persist_directory=None\nimplies:", "a fresh, isolated\nstore", PALETTE["sage"], val_fs=18)
        t_reality = tile("chromadb's SharedSystem-\nClient caches by settings:", "same client,\nsame process", PALETTE["crimson"], val_fs=18)
        t_result = tile("get_or_create_collection(\n\"regulatory_feeds\"):", "same collection,\nevery call", PALETTE["crimson"], val_fs=18)
        tiles = VGroup(t_implies, t_reality, t_result).arrange(RIGHT, buff=0.3)
        fit(tiles, 12.4)
        t_result_box = box_around(t_result, buff=0.1, color=PALETTE["crimson"])

        zinger = fit(T("Every \"fresh\" rebuild just hands back the collection that's always been there.",
                        color=PALETTE["teal_on_ink"], font_size=25, weight="BOLD"), 12.2)

        content = VGroup(title, tiles, zinger).arrange(DOWN, buff=0.8).move_to(ORIGIN)
        t_result_box.move_to(t_result.get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.2)
        self.play(FadeIn(t_implies, shift=UP * 0.1), run_time=0.3)
        self.wait(0.8)
        self.play(FadeIn(t_reality, shift=UP * 0.1), run_time=0.3)
        self.wait(0.8)
        self.play(FadeIn(t_result, shift=UP * 0.1), run_time=0.3)
        self.play(Create(t_result_box), run_time=0.3)
        self.wait(1.0)
        self.play(Write(zinger), run_time=0.7)
        # sum of plays = 0.5+0.3+0.3+0.3+0.3+0.7 = 2.4s
        # waits above = 1.2+0.8+0.8+1.0 = 3.8s; remainder tuned to the
        # measured 28.46s Kokoro length (28.46 - 2.4 - 3.8 = 22.26)
        self.wait(22.26)


# --------------------------------------------------------------------------- #
# B03 — SETUP: the real pre-fix build_vectorstore() body, the real
# _rag_engine singleton, and chat.py's real ask_question() call sequence.
# [Source: Regulatory_QA/backend/app/rag.py (pre-fix), routers/chat.py;
# G1-VERIFICATION.md]
# measured audio: 23.78s
# --------------------------------------------------------------------------- #
class B03_SingletonAndCall(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("One instance. Every request rebuilds it.",
                       color=PALETTE["ink"], font_size=28), 12.4)
        title.to_edge(UP, buff=0.7)
        self.play(Write(title), run_time=0.5)
        self.wait(1.0)

        # Top-left: the real pre-fix build_vectorstore() rebuild call.
        code_header = T("rag.py, build_vectorstore() (pre-fix):",
                         color=PALETTE["teal_on_ink"], font_size=15, font=MONO, weight="BOLD")
        code_line1 = T("self.vectorstore = Chroma.from_documents(",
                       color=PALETTE["bg"], font_size=15, font=MONO)
        code_line2 = T('  collection_name="regulatory_feeds",',
                       color=PALETTE["bg"], font_size=15, font=MONO)
        code_line3 = T("  persist_directory=None",
                       color=PALETTE["crimson"], font_size=15, font=MONO, weight="BOLD")
        code_line3b = T(")", color=PALETTE["bg"], font_size=15, font=MONO)
        code_block = VGroup(code_header, code_line1, code_line2, code_line3, code_line3b).arrange(
            DOWN, buff=0.22, aligned_edge=LEFT)
        code_panel = panel(width=code_block.width + 0.6, height=code_block.height + 0.5,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        code_block.move_to(code_panel.get_center())
        code_group = VGroup(code_panel, code_block)

        # Top-right: the real module-level singleton.
        singleton_header = T("rag.py (module-level singleton):", color=PALETTE["teal_on_ink"], font_size=15,
                          font=MONO, weight="BOLD")
        singleton_line1 = T("_rag_engine = None", color=PALETTE["bg"], font_size=15, font=MONO)
        singleton_line2 = T("def get_rag_engine() -> RegulatoryRAG:", color=PALETTE["bg"], font_size=15, font=MONO)
        singleton_line3 = T("  if _rag_engine is None:", color=PALETTE["crimson"], font_size=15,
                         font=MONO, weight="BOLD")
        singleton_line4 = T("    _rag_engine = RegulatoryRAG()", color=PALETTE["crimson"],
                         font_size=15, font=MONO, weight="BOLD")
        singleton_block = VGroup(singleton_header, singleton_line1, singleton_line2, singleton_line3,
                              singleton_line4).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        singleton_panel = panel(width=singleton_block.width + 0.6, height=singleton_block.height + 0.5,
                             fill=PALETTE["ink"], stroke=PALETTE["slate"])
        singleton_block.move_to(singleton_panel.get_center())
        singleton_group = VGroup(singleton_panel, singleton_block)

        top_row = VGroup(code_group, singleton_group).arrange(RIGHT, buff=0.5)

        # Bottom: the real chat.py call sequence — one singleton, every request.
        call_header = T("routers/chat.py, ask_question() (every request):", color=PALETTE["teal_on_ink"],
                         font_size=15, font=MONO, weight="BOLD")
        call_line1 = T("rag = get_rag_engine()", color=PALETTE["sage"], font_size=15, font=MONO)
        call_line2 = T("rag.build_vectorstore(feeds)", color=PALETTE["sage"], font_size=15, font=MONO)
        call_line3 = T("result = await rag.query(query.question)", color=PALETTE["sage"],
                       font_size=15, font=MONO)
        call_line4 = T("// no ids= passed — new docs never replace old ones", color=PALETTE["bg"],
                       font_size=14, font=MONO)
        call_block = VGroup(call_header, call_line1, call_line2, call_line3, call_line4).arrange(
            DOWN, buff=0.22, aligned_edge=LEFT)
        call_panel = panel(width=call_block.width + 0.6, height=call_block.height + 0.5,
                            fill=PALETTE["ink"], stroke=PALETTE["sage"])
        call_block.move_to(call_panel.get_center())
        call_group = VGroup(call_panel, call_block)

        block = VGroup(top_row, call_group).arrange(DOWN, buff=0.4)
        block.next_to(title, DOWN, buff=0.4)

        self.play(Create(code_panel), run_time=0.3)
        self.play(FadeIn(code_block), run_time=0.5)
        self.wait(1.0)
        self.play(FadeIn(singleton_group, shift=UP * 0.1), run_time=0.4)
        self.wait(1.2)

        box_persist = box_around(code_line3, buff=0.07, color=PALETTE["crimson"])
        box_persist._qc_intentional = True
        box_singleton = box_around(VGroup(singleton_line3, singleton_line4), buff=0.07, color=PALETTE["crimson"])
        box_singleton._qc_intentional = True
        self.play(Create(box_persist), Create(box_singleton), run_time=0.5)
        self.wait(1.3)

        self.play(FadeIn(call_group, shift=UP * 0.1), run_time=0.5)
        self.wait(1.5)

        caption = fit(T("One shared instance. No ID ever replaces another.",
                        color=PALETTE["crimson"], font_size=21), 12.0)
        caption.to_edge(DOWN, buff=0.65)
        self.play(FadeIn(caption, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.3+0.5+0.4+0.5+0.5+0.4 = 3.1s
        # waits above = 1.0+1.0+1.2+1.3+1.5 = 6.0s; remainder tuned to
        # the measured 23.78s Kokoro length (23.78 - 3.1 - 6.0 = 14.68)
        self.wait(14.68)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: the real two-line diff adding the delete_collection
# guard. [Source: G1-VERIFICATION.md, "The fix"]
# measured audio: 25.01s
# --------------------------------------------------------------------------- #
class B04_TwoLineFix(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Two lines. Clear the stale state first.",
                       color=PALETTE["ink"], font_size=28), 12.4)
        title.to_edge(UP, buff=0.7)
        self.play(Write(title), run_time=0.5)
        self.wait(0.9)

        unchanged = T("documents = self.create_documents(feeds)",
                      color=PALETTE["bg"], font_size=20, font=MONO)

        plus_str1 = "+ if self.vectorstore is not None:"
        plus_str2 = '+     self.vectorstore._client.delete_collection("regulatory_feeds")'

        plus_line1 = T(plus_str1, color=PALETTE["sage"], font_size=20, font=MONO, weight="BOLD")
        plus_line2 = T(plus_str2, color=PALETTE["sage"], font_size=18, font=MONO, weight="BOLD")
        plus_lines = VGroup(plus_line1, plus_line2).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        plus_box = box_around(plus_lines, buff=0.1, color=PALETTE["sage"])
        plus_box._qc_intentional = True  # deliberately marks the added lines, not a text underline
        plus_block = VGroup(plus_lines, plus_box)

        unchanged2 = T("self.vectorstore = Chroma.from_documents(...)",
                       color=PALETTE["bg"], font_size=20, font=MONO)

        diff_block = VGroup(unchanged, plus_block, unchanged2).arrange(DOWN, buff=0.3, aligned_edge=LEFT)

        # CANVAS-FILL: applying the sibling reels' own documented underfill
        # lesson proactively — a minimum panel width floor (11.4, not just
        # content-width + padding) plus large fonts throughout, not an
        # invisible spacer used only to pass the metric.
        diff_panel = panel(width=max(diff_block.width + 1.0, 11.4), height=diff_block.height + 0.8,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        diff_group.next_to(title, DOWN, buff=0.5)

        left_card_lines = [
            "create_documents(), chunking,",
            "embeddings: UNCHANGED",
        ]
        right_card_lines = [
            "query()'s prompt + Ollama call,",
            "E1's 10-feed cap, D1/F1's",
            "severity queries: UNCHANGED",
        ]
        left_card = VGroup(*[
            T(s, color=PALETTE["sage"], font_size=19, font=MONO) for s in left_card_lines
        ]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        right_card = VGroup(*[
            T(s, color=PALETTE["sage"], font_size=19, font=MONO) for s in right_card_lines
        ]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        left_panel = panel(width=max(left_card.width + 0.7, 5.4), height=left_card.height + 0.55,
                            fill=PALETTE["ink"], stroke=PALETTE["sage"])
        left_card.move_to(left_panel.get_center())
        right_panel = panel(width=max(right_card.width + 0.7, 5.8), height=right_card.height + 0.55,
                             fill=PALETTE["ink"], stroke=PALETTE["sage"])
        right_card.move_to(right_panel.get_center())
        kept_row = VGroup(VGroup(left_panel, left_card), VGroup(right_panel, right_card)).arrange(
            RIGHT, buff=0.5)
        kept_row.next_to(diff_group, DOWN, buff=0.45)

        footnote = fit(T("Clears stale state between calls — a correctly isolated turn is untouched.",
                          color=PALETTE["slate"], font_size=20), 12.2)
        footnote.next_to(kept_row, DOWN, buff=0.4)

        self.play(Create(diff_panel), run_time=0.3)
        self.play(FadeIn(unchanged), run_time=0.4)
        self.play(FadeIn(plus_lines), run_time=0.4)
        self.play(Create(plus_box), FadeIn(unchanged2), run_time=0.4)
        self.wait(1.3)
        self.play(FadeIn(kept_row, shift=UP * 0.1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeIn(footnote, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.3+0.4+0.4+0.4+0.5+0.4 = 2.9s
        # waits above = 0.9+1.3+1.2 = 3.4s; remainder tuned to
        # the measured 25.01s Kokoro length (25.01 - 2.9 - 3.4 = 18.71)
        self.wait(18.71)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: this session's real before/after live chromadb/
# langchain harness run. [Source: verification/verify_vectorstore_leak_output.txt]
# measured audio: 30.98s
# --------------------------------------------------------------------------- #
class B05_LeakVerificationTable(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = fit(T("Ran against the real libraries. Both versions.",
                       color=PALETTE["ink"], font_size=28), 12.6)

        def row(label, result, color):
            lab = fit(T(label, color=PALETTE["bg"], font_size=19, font=MONO), 8.0)
            res = fit(T(result, color=color, font_size=20, font=MONO, weight="BOLD"), 4.4)
            line = VGroup(lab, res).arrange(RIGHT, buff=0.45)
            return line

        rows = VGroup(
            row("Pre-fix, turn-2 count", "2 (not reset)", PALETTE["crimson"]),
            row("Post-fix, turn-2 count", "1 (reset)", PALETTE["sage"]),
            row("Feed-B-only turn query", "A+B -> B only", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        rows_panel = panel(width=max(rows.width + 0.9, 11.4), height=rows.height + 0.75,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        match_line = T("matches this week's own G1-VERIFICATION.md narrative exactly",
                        color=PALETTE["teal_on_ink"], font_size=17, font=MONO, weight="BOLD")
        match_panel = panel(width=max(match_line.width + 0.9, 11.0), height=match_line.height + 0.6,
                             fill=PALETTE["ink"], stroke=PALETTE["gold"])
        match_line.move_to(match_panel.get_center())
        match_group = VGroup(match_panel, match_line)

        totals = fit(T("8 / 8 assertions pass", color=PALETTE["slate"], font_size=32, font=MONO,
                       weight="BOLD"), 11.8)

        block = VGroup(title, rows_group, match_group, totals).arrange(DOWN, buff=0.4)
        if block.height > 6.6:
            block.scale_to_fit_height(6.6)
        block.move_to(ORIGIN)

        new_row_box = box_around(rows[0], buff=0.1, color=PALETTE["crimson"])
        new_row_box.move_to(rows[0].get_center())

        self.play(Write(title), run_time=0.5)
        self.wait(1.1)
        self.play(FadeIn(rows_group, shift=UP * 0.1), run_time=0.4)
        self.wait(1.6)
        self.play(Create(new_row_box), run_time=0.3)
        self.wait(0.8)
        self.play(FadeIn(match_group, shift=UP * 0.1), run_time=0.4)
        self.wait(1.4)
        self.play(FadeIn(totals, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.4+0.3+0.4+0.4 = 2.0s
        # waits above = 1.1+1.6+0.8+1.4 = 4.9s; remainder tuned to
        # the measured 30.98s Kokoro length (30.98 - 2.0 - 4.9 = 24.08)
        self.wait(24.08)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: 2 honest-limit cards, side by side, full weight.
# [Source: G1-VERIFICATION.md "Verification"; RUN_LOG.md 2026-11-24
# "Open issues"]
# measured audio: 25.32s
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
            "1. No live backend/\nHTTP session",
            ["Verified by reproducing the fix's", "exact logic in an isolated harness —", "not the live FastAPI app itself.", "No server process was up this round."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            "2. source_distribution's\nown 30-day window (F1)",
            ["Same staleness risk flagged when", "F1 closed — not touched this round.", "A reasonable follow-up, not", "required to close this bug."],
            PALETTE["crimson"],
        )
        cards = VGroup(card1, card2).arrange(RIGHT, buff=0.5)
        cards.next_to(title, DOWN, buff=0.5)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.2)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.2)

        divider = Line(LEFT * 3.0, RIGHT * 3.0, color=PALETTE["gold"], stroke_width=2.5)
        divider.next_to(cards, DOWN, buff=0.35)
        closing = fit(T("Full weight. Neither one softened.", color=PALETTE["teal_on_ink"], font_size=22, weight="BOLD"), 11.5)
        closing.next_to(divider, DOWN, buff=0.3)

        self.play(Create(divider), run_time=0.3)
        self.play(FadeIn(closing, shift=UP * 0.1), run_time=0.4)
        # sum of plays = 0.5+0.5+0.5+0.3+0.4 = 2.2s
        # waits above = 1.3+2.2+2.2 = 5.7s; remainder tuned to the measured
        # 25.32s Kokoro length (25.32 - 2.2 - 5.7 = 17.42)
        self.wait(17.42)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: statement card.
# measured audio: 14.69s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "A \"fresh\" rebuild is",
            "only as fresh as the",
            "client underneath it.",
        ]
        line2 = [
            "A shared client remembers",
            "every turn you forgot to",
            "clear — for the life of",
            "the process.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=32), 11.8) for l in lines
        ]).arrange(DOWN, buff=0.28)
        bottom = VGroup(*[
            # crimson, not gold: gold is this file's PALETTE fill-only color
            # and a direct gold-on-cream text line is a known low-contrast
            # defect in this fellow's sibling reels — crimson is already
            # proven legible as text on "bg" elsewhere in this file (B03/B04
            # captions).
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
        self.wait(1.3)
        self.play(Create(divider), run_time=0.2)
        self.play(FadeIn(bottom, shift=UP * 0.1), run_time=0.6)
        # sum of plays = 0.3+0.6+0.2+0.6 = 1.7s; waits above = 1.3s; remainder
        # tuned to the measured 14.69s Kokoro length (14.69 - 1.7 - 1.3 = 11.69)
        self.wait(11.69)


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
