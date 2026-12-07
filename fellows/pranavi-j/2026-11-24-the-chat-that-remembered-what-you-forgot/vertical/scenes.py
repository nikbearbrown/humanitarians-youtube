"""
Manim scenes — 9:16 PORTRAIT VERTICAL COMPANION derived from
2026-11-24-the-chat-that-remembered-what-you-forgot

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
(B02's 3-tile row, B03's code/singleton-panel row plus call panel, B04's
diff-panel plus kept-row) is re-composed here as a single vertical chain /
stacked column instead — matching this fellow's sibling reels' own
portrait-redesign convention.

This file proactively applies every systemic portrait fix this fellow's
sibling reels' vertical builds already documented finding the hard way (see
the F1 and D1 reels' own FRICTIONAL.md), rather than re-discovering them
beat by beat:
  - CRITICAL PORTRAIT FIX (see below): config.frame_width/frame_height
    explicitly patched BEFORE any coordinate math in this file — this is
    the single most recurring toolkit bug (a comment alone is not a fix).
  - buff=0.68 floor for any 2-line title.to_edge(UP) (portrait safe-area).
  - caption/footer positioned via next_to(panel, DOWN, buff=...), never an
    independently-placed to_edge(DOWN), so it cannot overlap a stack whose
    exact height depends on its own content.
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
    own documented underfill defect before ever rendering this aspect.

Beat-by-beat redesign notes:
  B00 TitleCard                  — unchanged 3-line title, narrowed.
  B01 ExecSummary                 — badge stacked ABOVE name/role; summary
                                     re-wrapped across more/narrower lines.
  B02 SharedClientHook             — parent's 3-tile horizontal row ->
                                     stacked column.
  B03 SingletonAndCall              — parent's code-panel/singleton-panel
                                     row -> stacked column (code, then
                                     singleton, then call panel below);
                                     code re-wrapped across narrower lines
                                     — same verbatim substrings, height-
                                     capped stack.
  B04 TwoLineFix                   — parent's diff-panel + kept-row ->
                                     single narrower column, kept-row cards
                                     stacked instead of side by side.
  B05 LeakVerificationTable          — parent's rows-table panel -> narrower
                                     stacked-rows panel, same real numbers.
  B06 HonestLimits                 — parent's 2-card side-by-side -> stacked
                                     column.
  B07 Statement                   — unchanged composition; narrower,
                                     re-wrapped.
  B08 BrandOutro                   — unchanged composition; widths trimmed.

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
# (a docstring/comment alone, with no actual code, does nothing) — the fix
# below is real executed code, verified by printing config.frame_width
# during this session's build (see FRICTIONAL.md) before trusting it.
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
# B00 — TITLE: silent opening card. measured (silent) duration: 4.104s.
# --------------------------------------------------------------------------- #
class B00_TitleCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["The Chat That", "Remembered", "What You Forgot"]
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
        self.wait(2.504)


# --------------------------------------------------------------------------- #
# B01 — EXEC-SUMMARY: badge stacked above name/role; summary re-wrapped.
# measured audio: 18.84s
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
            "This video: a chat",
            "backend whose so-called",
            "fresh vectorstore wasn't",
            "fresh at all — every",
            "rebuild quietly kept",
            "every earlier turn's",
            "deselected feeds, so a",
            "user could get answers",
            "quoting documents",
            "they'd removed.",
        ]
        summary = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=19)) for l in summary_lines
        ]).arrange(DOWN, buff=0.11)

        block = VGroup(top_rule, name_block, summary, bottom_rule).arrange(DOWN, buff=0.3)
        # GATE V true-master fix (see F1/D1 FRICTIONAL.md): the real
        # title-SAFE area budget is +/-3.4y (6.8 total), not the 8.0 frame
        # hard-edge — 6.5 keeps a verified margin inside the real safe area
        # even though a taller block might still look fine inside this
        # beat's own decorative gold frame.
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
        self.wait(16.74)


# --------------------------------------------------------------------------- #
# B02 — HOOK: parent's 3-tile row -> stacked column.
# measured audio: 28.46s
# --------------------------------------------------------------------------- #
class B02_SharedClientHook(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title_lines = ["One engine instance.", "Every chat request."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["bg"], font_size=20)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        def tile(heading, value, color, val_fs=17):
            head_txt = fit(T(heading, color=PALETTE["bg"], font_size=14, line_spacing=1.2))
            val_txt = fit(T(value, color=color, font_size=val_fs, font=MONO, weight="BOLD"))
            content = VGroup(head_txt, val_txt).arrange(DOWN, buff=0.2)
            bg = panel(width=3.5, height=content.height + 0.5, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        t_implies = tile("persist_directory=None\nimplies:", "a fresh, isolated store", PALETTE["sage"], val_fs=15)
        t_reality = tile("chromadb's SharedSystem-\nClient caches by settings:", "same client, same process", PALETTE["crimson"], val_fs=15)
        t_result = tile("get_or_create_collection(\n\"regulatory_feeds\"):", "same collection, every call", PALETTE["crimson"], val_fs=15)
        tiles = VGroup(t_implies, t_reality, t_result).arrange(DOWN, buff=0.2)
        t_result_box = box_around(t_result, buff=0.08, color=PALETTE["crimson"])

        zinger_lines = ["Every \"fresh\" rebuild just hands", "back the collection that's", "always been there."]
        zinger = VGroup(*[
            fit(T(l, color=PALETTE["teal_on_ink"], font_size=16, weight="BOLD")) for l in zinger_lines
        ]).arrange(DOWN, buff=0.1)

        block = VGroup(title, tiles, zinger).arrange(DOWN, buff=0.35)
        if block.height > 6.5:
            block.scale_to_fit_height(6.5)
        block.move_to(ORIGIN)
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
        self.wait(22.26)


# --------------------------------------------------------------------------- #
# B03 — SETUP: parent's code/singleton row -> stacked column, call panel
# below. measured audio: 23.78s
# --------------------------------------------------------------------------- #
class B03_SingletonAndCall(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["One instance. Every", "request rebuilds it."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=21)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        code_header = T("rag.py, build_vectorstore()", color=PALETTE["teal_on_ink"], font_size=15,
                         font=MONO, weight="BOLD")
        code_line1 = T("self.vectorstore =", color=PALETTE["bg"], font_size=15, font=MONO)
        code_line1b = T("  Chroma.from_documents(", color=PALETTE["bg"], font_size=15, font=MONO)
        code_line2 = T('  collection_name=', color=PALETTE["bg"], font_size=15, font=MONO)
        code_line2b = T('    "regulatory_feeds",', color=PALETTE["bg"], font_size=15, font=MONO)
        code_line3 = T("  persist_directory=None", color=PALETTE["crimson"], font_size=15,
                       font=MONO, weight="BOLD")
        code_line3b = T(")", color=PALETTE["bg"], font_size=15, font=MONO)
        code_block = VGroup(code_header, code_line1, code_line1b, code_line2, code_line2b,
                             code_line3, code_line3b).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        code_panel = panel(width=code_block.width + 0.5, height=code_block.height + 0.45,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        code_block.move_to(code_panel.get_center())
        code_group = VGroup(code_panel, code_block)

        singleton_header = T("rag.py (singleton)", color=PALETTE["teal_on_ink"], font_size=15,
                          font=MONO, weight="BOLD")
        singleton_line1 = T("_rag_engine = None", color=PALETTE["bg"], font_size=15, font=MONO)
        singleton_line2 = T("if _rag_engine is None:", color=PALETTE["crimson"], font_size=15,
                         font=MONO, weight="BOLD")
        singleton_line3 = T("  _rag_engine =", color=PALETTE["crimson"], font_size=15,
                         font=MONO, weight="BOLD")
        singleton_line3b = T("    RegulatoryRAG()", color=PALETTE["crimson"], font_size=15,
                         font=MONO, weight="BOLD")
        singleton_block = VGroup(singleton_header, singleton_line1, singleton_line2, singleton_line3,
                              singleton_line3b).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        singleton_panel = panel(width=singleton_block.width + 0.5, height=singleton_block.height + 0.45,
                             fill=PALETTE["ink"], stroke=PALETTE["slate"])
        singleton_block.move_to(singleton_panel.get_center())
        singleton_group = VGroup(singleton_panel, singleton_block)

        call_header = T("routers/chat.py, every request", color=PALETTE["teal_on_ink"],
                         font_size=15, font=MONO, weight="BOLD")
        call_line1 = T("rag = get_rag_engine()", color=PALETTE["sage"], font_size=15, font=MONO)
        call_line2 = T("rag.build_vectorstore(feeds)", color=PALETTE["sage"], font_size=15, font=MONO)
        call_line3 = T("await rag.query(question)", color=PALETTE["sage"], font_size=15, font=MONO)
        call_line4 = T("// no ids= — never replaces", color=PALETTE["bg"], font_size=14, font=MONO)
        call_block = VGroup(call_header, call_line1, call_line2, call_line3, call_line4).arrange(
            DOWN, buff=0.18, aligned_edge=LEFT)
        call_panel = panel(width=call_block.width + 0.5, height=call_block.height + 0.45,
                            fill=PALETTE["ink"], stroke=PALETTE["sage"])
        call_block.move_to(call_panel.get_center())
        call_group = VGroup(call_panel, call_block)

        stack = VGroup(code_group, singleton_group, call_group).arrange(DOWN, buff=0.24)
        stack.next_to(title, DOWN, buff=0.32)

        box_persist = box_around(code_line3, buff=0.06, color=PALETTE["crimson"])
        box_persist._qc_intentional = True
        box_singleton = box_around(VGroup(singleton_line2, singleton_line3, singleton_line3b),
                                buff=0.06, color=PALETTE["crimson"])
        box_singleton._qc_intentional = True

        caption_lines = ["One shared instance.", "No ID ever replaces another."]
        caption = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=16)) for l in caption_lines
        ]).arrange(DOWN, buff=0.1)
        caption.next_to(stack, DOWN, buff=0.28)

        # CANVAS-FILL + SAFE-AREA FIX: center the whole title+stack+caption
        # group on ORIGIN with an explicit height cap (+/-3.4y, 6.8 total
        # real safe budget), not a top-anchored title — the systemic
        # underfill/edge-bleed fix this file's module docstring describes.
        full_block = VGroup(title, stack, caption, box_persist, box_singleton)
        if full_block.height > 6.6:
            full_block.scale_to_fit_height(6.6)
        full_block.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(1.0)
        self.play(Create(code_panel), run_time=0.3)
        self.play(FadeIn(code_block), run_time=0.5)
        self.wait(1.0)
        self.play(FadeIn(singleton_group, shift=UP * 0.1), run_time=0.4)
        self.wait(1.2)
        self.play(Create(box_persist), Create(box_singleton), run_time=0.5)
        self.wait(1.3)
        self.play(FadeIn(call_group, shift=UP * 0.1), run_time=0.5)
        self.wait(1.5)
        self.play(FadeIn(caption, shift=UP * 0.1), run_time=0.4)
        self.wait(14.68)


# --------------------------------------------------------------------------- #
# B04 — DISCOVERY/FIX: narrower single column, kept-row cards stacked.
# measured audio: 25.01s
# --------------------------------------------------------------------------- #
class B04_TwoLineFix(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Two lines. Clear the", "stale state first."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=19)) for l in title_lines
        ]).arrange(DOWN, buff=0.1)

        unchanged = T("documents =", color=PALETTE["bg"], font_size=14, font=MONO)
        unchanged1b = T("  self.create_documents(feeds)", color=PALETTE["bg"], font_size=14, font=MONO)
        unchanged_block = VGroup(unchanged, unchanged1b).arrange(DOWN, buff=0.1, aligned_edge=LEFT)

        plus_line1 = T("+ if self.vectorstore is", color=PALETTE["sage"], font_size=14,
                       font=MONO, weight="BOLD")
        plus_line1b = T("+   not None:", color=PALETTE["sage"], font_size=14,
                        font=MONO, weight="BOLD")
        plus_line2 = T("+   self.vectorstore._client.", color=PALETTE["sage"], font_size=14,
                       font=MONO, weight="BOLD")
        plus_line2b = T('+   delete_collection(', color=PALETTE["sage"], font_size=14,
                        font=MONO, weight="BOLD")
        plus_line2c = T('+   "regulatory_feeds")', color=PALETTE["sage"], font_size=14,
                        font=MONO, weight="BOLD")
        plus_lines = VGroup(plus_line1, plus_line1b, plus_line2, plus_line2b, plus_line2c).arrange(
            DOWN, buff=0.1, aligned_edge=LEFT)
        plus_box = box_around(plus_lines, buff=0.08, color=PALETTE["sage"])
        plus_box._qc_intentional = True
        plus_block = VGroup(plus_lines, plus_box)

        unchanged2 = T("self.vectorstore =", color=PALETTE["bg"], font_size=14, font=MONO)
        unchanged2b = T("  Chroma.from_documents(...)", color=PALETTE["bg"], font_size=14, font=MONO)
        unchanged2_block = VGroup(unchanged2, unchanged2b).arrange(DOWN, buff=0.1, aligned_edge=LEFT)

        diff_block = VGroup(unchanged_block, plus_block, unchanged2_block).arrange(
            DOWN, buff=0.22, aligned_edge=LEFT)
        diff_panel = panel(width=diff_block.width + 0.5, height=diff_block.height + 0.4,
                            fill=PALETTE["ink"], stroke=PALETTE["gold"])
        diff_block.move_to(diff_panel.get_center())
        diff_group = VGroup(diff_panel, diff_block)
        diff_group.next_to(title, DOWN, buff=0.32)

        card1_lines = ["create_documents(),", "chunking, embeddings:", "UNCHANGED"]
        card2_lines = ["query()'s prompt + Ollama,", "E1's 10-feed cap, D1/F1's", "severity: UNCHANGED"]
        card1 = VGroup(*[
            T(s, color=PALETTE["sage"], font_size=13, font=MONO) for s in card1_lines
        ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        card2 = VGroup(*[
            T(s, color=PALETTE["sage"], font_size=13, font=MONO) for s in card2_lines
        ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        card1_panel = panel(width=card1.width + 0.4, height=card1.height + 0.3,
                             fill=PALETTE["ink"], stroke=PALETTE["sage"])
        card1.move_to(card1_panel.get_center())
        card2_panel = panel(width=card2.width + 0.4, height=card2.height + 0.3,
                             fill=PALETTE["ink"], stroke=PALETTE["sage"])
        card2.move_to(card2_panel.get_center())
        kept_stack = VGroup(VGroup(card1_panel, card1), VGroup(card2_panel, card2)).arrange(
            DOWN, buff=0.2)
        kept_stack.next_to(diff_group, DOWN, buff=0.28)

        footnote_lines = ["Clears stale state between calls —", "a correctly isolated turn is untouched."]
        footnote = VGroup(*[
            fit(T(l, color=PALETTE["slate"], font_size=13)) for l in footnote_lines
        ]).arrange(DOWN, buff=0.1)
        footnote.next_to(kept_stack, DOWN, buff=0.26)

        # CANVAS-FILL + SAFE-AREA FIX: GATE B caught the footnote bleeding
        # past the real portrait safe bottom edge (box bottom -3.47, safe
        # half-height 3.4) — a top-anchored title.to_edge(UP) chain left no
        # height budget for the footnote below it. Fixed the same way B03's
        # vertical redesign was fixed proactively: build title+diff+kept-
        # cards+footnote as ONE group and center it as a whole on ORIGIN,
        # with an explicit height cap using the real safe budget (+/-3.4y,
        # 6.8 total), deferring the title's Write() animation until after
        # the full layout is computed. See FRICTIONAL.md.
        full_block = VGroup(title, diff_group, kept_stack, footnote)
        if full_block.height > 6.6:
            full_block.scale_to_fit_height(6.6)
        full_block.move_to(ORIGIN)

        self.play(Write(title), run_time=0.5)
        self.wait(0.9)
        self.play(Create(diff_panel), run_time=0.3)
        self.play(FadeIn(unchanged_block), run_time=0.4)
        self.play(FadeIn(plus_lines), run_time=0.4)
        self.play(Create(plus_box), FadeIn(unchanged2_block), run_time=0.4)
        self.wait(1.3)
        self.play(FadeIn(kept_stack, shift=UP * 0.1), run_time=0.5)
        self.wait(1.2)
        self.play(FadeIn(footnote, shift=UP * 0.1), run_time=0.4)
        self.wait(18.71)


# --------------------------------------------------------------------------- #
# B05 — VERIFICATION: narrower stacked-rows panel.
# measured audio: 30.98s
# --------------------------------------------------------------------------- #
class B05_LeakVerificationTable(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title_lines = ["Ran against the real libraries.", "Both versions."]
        title = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=20)) for l in title_lines
        ]).arrange(DOWN, buff=0.12)

        def row(label, result, color):
            lab = fit(T(label, color=PALETTE["bg"], font_size=14, font=MONO))
            res = fit(T(result, color=color, font_size=16, font=MONO, weight="BOLD"))
            return VGroup(lab, res).arrange(DOWN, buff=0.08, aligned_edge=LEFT)

        rows = VGroup(
            row("Pre-fix, turn-2 count", "2 (not reset)", PALETTE["crimson"]),
            row("Post-fix, turn-2 count", "1 (reset)", PALETTE["sage"]),
            row("Feed-B-only turn query", "A+B -> B only", PALETTE["sage"]),
        ).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        rows_panel = panel(width=rows.width + 0.5, height=rows.height + 0.5,
                            fill=PALETTE["ink"], stroke=PALETTE["slate"])
        rows.move_to(rows_panel.get_center())
        rows_group = VGroup(rows_panel, rows)

        match_lines = ["matches this week's own", "G1-VERIFICATION.md narrative"]
        match_block = VGroup(*[
            T(l, color=PALETTE["teal_on_ink"], font_size=12, font=MONO, weight="BOLD") for l in match_lines
        ]).arrange(DOWN, buff=0.1)
        match_panel = panel(width=match_block.width + 0.5, height=match_block.height + 0.4,
                             fill=PALETTE["ink"], stroke=PALETTE["gold"])
        match_block.move_to(match_panel.get_center())
        match_group = VGroup(match_panel, match_block)

        totals = fit(T("8 / 8 assertions pass", color=PALETTE["slate"], font_size=22, font=MONO,
                       weight="BOLD"))

        block = VGroup(title, rows_group, match_group, totals).arrange(DOWN, buff=0.3)
        if block.height > 7.0:
            block.scale_to_fit_height(7.0)
        block.move_to(ORIGIN)

        new_row_box = box_around(rows[0], buff=0.08, color=PALETTE["crimson"])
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
        self.wait(24.08)


# --------------------------------------------------------------------------- #
# B06 — HONEST-LIMITS: 2 cards stacked instead of side by side.
# measured audio: 25.32s
# --------------------------------------------------------------------------- #
class B06_HonestLimits(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["ink"]

        title = fit(T("Two honest limits.", color=PALETTE["bg"], font_size=26, weight="BOLD"))
        title.to_edge(UP, buff=0.68)
        self.play(Write(title), run_time=0.5)
        self.wait(1.3)

        def limit_card(heading, lines, color):
            head = fit(T(heading, color=color, font_size=15, weight="BOLD", line_spacing=1.2))
            body = VGroup(*[
                fit(T(l, color=PALETTE["bg"], font_size=13, line_spacing=1.2)) for l in lines
            ]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            content = VGroup(head, body).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            bg = panel(width=3.6, height=content.height + 0.4, fill=PALETTE["ink"], stroke=color)
            content.move_to(bg.get_center())
            return VGroup(bg, content)

        card1 = limit_card(
            "1. No live backend/\nHTTP session",
            ["Verified by reproducing the fix's", "exact logic in an isolated", "harness — not the live FastAPI", "app. No server up this round."],
            PALETTE["teal_on_ink"],
        )
        card2 = limit_card(
            "2. source_distribution's\nown 30-day window (F1)",
            ["Same staleness risk flagged", "when F1 closed — not touched", "this round. A reasonable", "follow-up, not required here."],
            PALETTE["crimson"],
        )
        cards = VGroup(card1, card2).arrange(DOWN, buff=0.3)
        cards.next_to(title, DOWN, buff=0.45)

        self.play(FadeIn(card1, shift=UP * 0.1), run_time=0.5)
        self.wait(2.2)
        self.play(FadeIn(card2, shift=UP * 0.1), run_time=0.5)
        self.wait(2.2)

        divider = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=2.5)
        divider.next_to(cards, DOWN, buff=0.3)
        closing = fit(T("Full weight. Neither softened.", color=PALETTE["teal_on_ink"], font_size=18,
                        weight="BOLD"))
        closing.next_to(divider, DOWN, buff=0.25)

        self.play(Create(divider), run_time=0.3)
        self.play(FadeIn(closing, shift=UP * 0.1), run_time=0.4)
        self.wait(17.42)


# --------------------------------------------------------------------------- #
# B07 — TAKEAWAY: statement card, narrower, re-wrapped.
# measured audio: 14.69s
# --------------------------------------------------------------------------- #
class B07_Statement(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        lines = [
            "A \"fresh\" rebuild is",
            "only as fresh as",
            "the client",
            "underneath it.",
        ]
        line2 = [
            "A shared client",
            "remembers every turn",
            "you forgot to clear —",
            "for the life of",
            "the process.",
        ]
        top = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=24)) for l in lines
        ]).arrange(DOWN, buff=0.2)
        bottom = VGroup(*[
            fit(T(l, color=PALETTE["crimson"], font_size=19, weight="BOLD")) for l in line2
        ]).arrange(DOWN, buff=0.18)

        content = VGroup(top, bottom).arrange(DOWN, buff=0.5).move_to(ORIGIN)
        frame_w = max(content.width + 0.8, 3.9)
        frame_h = max(content.height + 0.8, 6.8)
        frame = panel(width=frame_w, height=frame_h,
                      fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        divider = Line(LEFT * 1.3, RIGHT * 1.3, color=PALETTE["gold"], stroke_width=2.5)
        divider.move_to(np.array(top.get_bottom()) / 2 + np.array(bottom.get_top()) / 2)

        self.play(Create(frame), run_time=0.3)
        self.play(FadeIn(top, shift=UP * 0.1), run_time=0.6)
        self.wait(1.3)
        self.play(Create(divider), run_time=0.2)
        self.play(FadeIn(bottom, shift=UP * 0.1), run_time=0.6)
        self.wait(11.69)


# --------------------------------------------------------------------------- #
# B08 — SIGN-OFF: widths trimmed for portrait.
# measured audio: 1.51s
# --------------------------------------------------------------------------- #
class B08_BrandOutro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        # CANVAS-FILL FIX: applying the sibling reels' documented B08
        # underfill lesson proactively — large type split across more
        # lines (vertical space used, not just horizontal) and generous
        # buffs; fit()'s MAX_W cap still keeps every line inside the safe
        # width regardless of font_size.
        handle = fit(T("@HumanitariansAI", color=PALETTE["slate"], font_size=56))
        accent = Line(LEFT * 1.5, RIGHT * 1.5, color=PALETTE["gold"], stroke_width=3)
        fixed_lines = ["explained with", "Claude Code"]
        fixed_line = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=34)) for l in fixed_lines
        ]).arrange(DOWN, buff=0.22)
        tagline_lines = ["in for", "Sai Pranavi J."]
        tagline = VGroup(*[
            fit(T(l, color=PALETTE["ink"], font_size=30)) for l in tagline_lines
        ]).arrange(DOWN, buff=0.2)
        content = VGroup(handle, accent, fixed_line, tagline).arrange(DOWN, buff=0.85).move_to(ORIGIN)

        frame_w = min(content.width + 0.8, 4.0)
        frame_h = min(content.height + 0.8, 7.2)
        frame = panel(width=frame_w, height=frame_h,
                       fill=PALETTE["bg"], stroke=PALETTE["gold"], corner_radius=0.2, opacity=0.0)
        frame.move_to(content.get_center())
        frame.set_stroke(width=2.5)

        self.play(Create(frame), FadeIn(content, shift=UP * 0.1), run_time=0.45)
        self.wait(1.06)
