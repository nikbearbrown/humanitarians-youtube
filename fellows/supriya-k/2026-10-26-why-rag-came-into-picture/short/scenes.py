"""scenes.py — portrait (9:16) Manim scenes for why-rag-came-into-picture/short.
Full-length short (no beats cut): all 5 Manim beats re-laid-out for portrait —
B01, B04, B07, B08, B09. Not shrunk copies of the landscape scenes: the portrait
frame is narrow in x (frame_width=4.5, safe ±1.95) and unchanged in y
(frame_height=8.0, safe ±3.4), so every layout is restacked vertically. B01's
timeline runs top to bottom; B08's bars get their labels above them.

DATA + TIMING come from the landscape ../scenes.py (imported, not copied): the same
answers read from ../py/*.out at render time, the same dates and paper numbers, the
same measured audio durations and narration-cue placement. Scene classes must be
declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
"""
from manim import *
from pathlib import Path
import importlib.util

# `manim -r 2160,3840` does NOT reset the coordinate frame to portrait — without
# these two lines every scene below renders in the 16:9 default space.
config.frame_width = 4.5
config.frame_height = 8.0

# Import the landscape module for data/timing. run.sh's Gate A/W pre-flights run an
# ISOLATED COPY of this file in a temp dir, so fall back to the reel's real location.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-10-26-why-rag-came-into-picture")
_parent = Path(__file__).resolve().parent.parent / "scenes.py"
if not _parent.is_file() or not (_parent.parent / "py").is_dir():
    _parent = _REEL / "scenes.py"
_spec = importlib.util.spec_from_file_location("landscape_scenes", _parent)
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)

# Pango kerns small Text badly at 4K portrait sizes (seen by frame on what-is-rag-eli5).
# Every Text here is built at 3x and scaled down; the call sites keep the Text(...) form
# so Gate W still reads them.
_PangoText = Text
_REAL_MANIM = getattr(_PangoText, "__module__", "").startswith("manim.mobject")


def Text(s, font_size=48, **kw):
    if not _REAL_MANIM:  # Gate A's stand-in Manim (no-op scale()): give it the true visual size
        return _PangoText(s, font_size=font_size, **kw)
    return _PangoText(s, font_size=font_size * 3, **kw).scale(1 / 3)


CREAM, INK, TERRACOTTA, SEC, RULE_C, PALE, MONO = L.CREAM, L.INK, L.TERRACOTTA, L.SEC, L.RULE_C, L.PALE, L.MONO
itext, wrap, rag = L.itext, L.wrap, L.rag
SAFE_X = 1.9     # layout edge: 0.05 inside the ±1.95 portrait safe area (Gate B is strict at the edge)


def fit(m, w=2 * SAFE_X):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def handle(scene):
    """Visible author handle, lower-right inside the portrait safe area."""
    h = Text("Supriya", color=SEC, font_size=20, weight="BOLD").set_opacity(0.8)
    h.move_to([SAFE_X, -3.25, 0], aligned_edge=RIGHT)
    scene.add(h)
    return h


class Clock(L.Clock):
    """The landscape clock (same cues, same DUR) with the portrait handle."""

    def __init__(self, scene, bid):
        self.s, self.bid, self.t = scene, bid, 0.0
        self.DUR = L.dur(bid)
        scene.camera.background_color = CREAM
        handle(scene)


def rows(text, n, size, color=INK, weight="NORMAL", buff=0.08):
    return VGroup(*[Text(l, color=color, font_size=size, weight=weight) for l in wrap(text, n)]
                  ).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def receipt(fname, y=3.25):
    f = Text(fname, font=MONO, color=SEC, font_size=15)
    chip = Text("REAL MODEL · REAL NEWS", font=MONO, color=TERRACOTTA, font_size=13, weight="BOLD")
    box = SurroundingRectangle(chip, color=TERRACOTTA, stroke_width=2, buff=0.07, corner_radius=0.04)
    return fit(VGroup(f, VGroup(box, chip)).arrange(RIGHT, buff=0.18).move_to([0, y, 0]))


def question_card(size=24, y=2.75):
    t = Text(rag.Q, color=INK, font_size=size, weight="BOLD")
    label = Text("Q", font=MONO, color=TERRACOTTA, font_size=size, weight="BOLD")
    return fit(VGroup(label, t).arrange(RIGHT, buff=0.14).move_to([0, y, 0]))


def bubble(body, pad=0.22, tag="AI says"):
    box = RoundedRectangle(corner_radius=0.12, width=body.width + 2 * pad, height=body.height + 1.6 * pad,
                           color=INK, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to(body)
    t = Text(tag, font=MONO, color=SEC, font_size=15).next_to(box, UP, buff=0.07).align_to(box, LEFT)
    return VGroup(t, box, body)


def page_card(text, label, n=22, size=22, accent=TERRACOTTA):
    body = rows(text, n, size)
    card = RoundedRectangle(corner_radius=0.12, width=body.width + 0.45, height=body.height + 0.4,
                            color=accent, stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to(body)
    lab = Text(label, font=MONO, color=accent, font_size=15, weight="BOLD")
    lab.next_to(card, UP, buff=0.07).align_to(card, LEFT)
    return VGroup(lab, card, body)


def stamp(word, size=26, angle=5):
    t = Text(word, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=4, buff=0.09, corner_radius=0.05)
    return VGroup(b, t).rotate(angle * DEGREES)


def source_slot(filled=None):
    lab = Text("source:", font=MONO, color=SEC, font_size=17, weight="BOLD")
    if filled is None:
        inner = itext("none: just memory", 17, SEC)
        box = DashedVMobject(RoundedRectangle(corner_radius=0.08, width=inner.width + 0.35,
                                              height=0.46, color=SEC, stroke_width=2), num_dashes=30)
    else:
        inner = Text(filled, color=TERRACOTTA, font_size=17, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.08, width=inner.width + 0.35, height=0.46,
                               color=TERRACOTTA, stroke_width=3)
    inner.move_to(box)
    return VGroup(lab, VGroup(box, inner)).arrange(RIGHT, buff=0.15)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_StoppedReading(Scene):
    """PROBLEM — the friend who stopped reading; the dates run top to bottom."""

    def construct(self):
        c = Clock(self, "B01")
        pal = L.friend(0.5)
        books = L.book_stack(7, w=1.0, h=0.14).next_to(pal, RIGHT, buff=0.2, aligned_edge=DOWN)
        who = VGroup(pal, books).move_to([0, 2.1, 0])
        lab = itext("has read millions of pages", 19, SEC).next_to(who, DOWN, buff=0.2)
        c.run(FadeIn(pal, shift=UP * 0.1), rt=0.5)
        c.run(LaggedStart(*[FadeIn(b, shift=DOWN * 0.15) for b in books], lag_ratio=0.12),
              FadeIn(lab), rt=1.4)

        c.until("they stop reading")
        st = stamp("stopped reading", 24, 4).next_to(lab, DOWN, buff=0.18)
        c.run(FadeIn(st, scale=1.3), rt=0.5)

        c.until("Everything they know")
        know = VGroup(Text("everything it knows:", color=INK, font_size=21, weight="BOLD"),
                      Text("from before that day", color=INK, font_size=21, weight="BOLD")
                      ).arrange(DOWN, buff=0.07).next_to(st, DOWN, buff=0.18)
        c.run(Write(know), rt=1.0)

        # the timeline, top to bottom (not to scale: the last gap is six days)
        c.until("An AI model works")
        AX, Y0, Y1 = -0.6, -0.75, -3.0
        YS = [-1.0, -1.98, -2.78]
        axis = Line([AX, Y0, 0], [AX, Y1, 0], color=INK, stroke_width=4)
        c.run(Create(axis), rt=0.7)

        def tick(y, date, cap, color):
            t = Line([AX - 0.13, y, 0], [AX + 0.13, y, 0], color=color, stroke_width=6)
            d = Text(date, color=color, font_size=22, weight="BOLD").next_to(t, RIGHT, buff=0.15)
            d.shift(UP * 0.1)
            k = Text(cap, color=SEC, font_size=16).next_to(d, DOWN, buff=0.06).align_to(d, LEFT)
            return VGroup(t, d, k)

        c.until("The one on my computer")
        t1 = tick(YS[0], L.CUTOFF, "llama3.2's reading stops", INK)
        c.run(FadeIn(t1, shift=LEFT * 0.1), rt=0.6)
        c.until("It came out")
        t2 = tick(YS[1], L.RELEASED, "llama3.2 comes out", INK)
        c.run(FadeIn(t2, shift=LEFT * 0.1), rt=0.6)
        c.until("Six days later")
        t3 = tick(YS[2], L.NEW_PRES, "Mexico's new president", TERRACOTTA)
        brace = BraceBetweenPoints([AX - 0.2, YS[1], 0], [AX - 0.2, YS[2], 0], direction=LEFT, color=TERRACOTTA)
        gap = VGroup(Text(f"{L.GAP_DAYS}", color=TERRACOTTA, font_size=24, weight="BOLD"),
                     Text("days", color=TERRACOTTA, font_size=17, weight="BOLD")
                     ).arrange(DOWN, buff=0.03).next_to(brace, LEFT, buff=0.08)
        c.run(FadeIn(t3, shift=LEFT * 0.1), rt=0.6)
        c.run(FadeIn(brace), Write(gap), rt=0.7)
        src = VGroup(Text("dates: Llama 3.2 model card ·", font=MONO, color=SEC, font_size=12),
                     Text("inauguration · not to scale", font=MONO, color=SEC, font_size=12)
                     ).arrange(DOWN, buff=0.04, aligned_edge=LEFT).move_to([-SAFE_X, 3.2, 0], aligned_edge=LEFT)
        c.run(FadeIn(src), rt=0.4)
        c.pad()


# ── B04 — OUTPUT, cycle 1 ─────────────────────────────────────────────────────

class B04_OutOfDate(Scene):
    """OUTPUT, cycle 1 — the real memory-only reply, out of date, with no source."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("memory_only.out"))
        qg = question_card()
        c.run(FadeIn(qg, shift=DOWN * 0.1), rt=0.5)

        c.until("sounding completely sure")
        reply = rows(L.MEMORY, 24, 23, INK, "BOLD").move_to([0, 1.35, 0])
        ans = bubble(reply)
        c.run(FadeIn(ans[0]), FadeIn(ans[1]), rt=0.4)
        c.run(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.05) for r in reply], lag_ratio=0.5), rt=1.6)

        c.until("That was true when")
        true_then = VGroup(itext(f"true in {L.CUTOFF},", 18, SEC), itext("when its reading stopped", 18, SEC)
                           ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        true_then.next_to(ans[1], DOWN, buff=0.6).align_to(ans[1], LEFT)
        c.run(FadeIn(true_then, shift=UP * 0.05), rt=0.5)

        c.until("It isn't now")
        st = stamp("OUT OF DATE", 22, -5).move_to(ans[1].get_corner(DR) + LEFT * 1.25 + DOWN * 0.25)
        c.run(FadeIn(st, scale=1.3), rt=0.5)

        c.until("Claudia Sheinbaum took office")
        now = VGroup(Text(f"Since {L.NEW_PRES}:", color=TERRACOTTA, font_size=26, weight="BOLD"),
                     Text("Claudia Sheinbaum", color=INK, font_size=28, weight="BOLD")
                     ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        now.next_to(true_then, DOWN, buff=0.35).align_to(ans[1], LEFT)
        c.run(true_then.animate.set_opacity(0.6), Write(now), rt=1.0)

        c.until("And it can't tell us")
        slot = source_slot().next_to(now, DOWN, buff=0.35).align_to(ans[1], LEFT)
        c.run(FadeIn(slot[0]), Create(slot[1][0]), rt=0.7)
        c.until("It just remembers")
        c.run(FadeIn(slot[1][1]), rt=0.5)
        c.pad()


# ── B07 — OUTPUT, cycle 2 ─────────────────────────────────────────────────────

class B07_WithPage(Scene):
    """OUTPUT, cycle 2 — the page sits above, the answer below, an arrow back up to it."""

    def construct(self):
        c = Clock(self, "B07")
        self.add(receipt("with_page.out"))
        qg = question_card()
        page = page_card(rag.PAGE_2024, "the page", n=22, size=23).move_to([0, 1.45, 0])
        rule = VGroup(*[Text(l, font=MONO, color=SEC, font_size=14) for l in wrap("+ " + rag.RULE, 24)]
                      ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        rule.next_to(page, DOWN, buff=0.18).align_to(page[1], LEFT)
        c.run(FadeIn(qg, shift=DOWN * 0.1), FadeIn(page, shift=DOWN * 0.15), FadeIn(rule), rt=0.8)

        c.until("Now it says")
        say = Text(L.WITH_PAGE, color=TERRACOTTA, font_size=27, weight="BOLD")
        ans = bubble(say, pad=0.25).move_to([0, -1.25, 0])
        c.run(FadeIn(ans, shift=UP * 0.1), rt=0.6)

        c.until("Nothing inside the model")
        same = itext("same model, unchanged", 18, SEC).next_to(ans[1], DOWN, buff=0.15).align_to(ans[1], LEFT)
        c.run(FadeIn(same, shift=UP * 0.05), rt=0.5)

        c.until("It had the right page")
        ax = page[1].get_right()[0] - 0.25
        arrow = Arrow([ax, ans[1].get_top()[1], 0], [ax, page[1].get_bottom()[1], 0],
                      color=TERRACOTTA, stroke_width=6, buff=0.06, max_tip_length_to_length_ratio=0.15)
        c.run(GrowArrow(arrow), Indicate(page[1], color=TERRACOTTA, scale_factor=1.04), rt=0.8)

        c.until("we can point to")
        slot = source_slot("that page").move_to([-0.3, -2.55, 0])
        c.run(FadeIn(slot, shift=UP * 0.05), rt=0.6)
        c.pad()


# ── B08 — PROOF ───────────────────────────────────────────────────────────────

class B08_SwapPage(Scene):
    """PROOF — swap in the 2018 page; then the paper's hot-swap, bars labeled from above."""

    def construct(self):
        c = Clock(self, "B08")
        tag = receipt("swap.out")
        self.add(tag)
        new = page_card(rag.PAGE_2024, "page · 2024", n=22, size=22).move_to([0, 1.75, 0])
        c.run(FadeIn(new), rt=0.5)

        c.until("Swap it for")
        old = page_card(rag.PAGE_2018, "page · 2018", n=22, size=22, accent=INK).move_to(new)
        c.run(FadeOut(new, shift=DOWN * 0.25), FadeIn(old, shift=DOWN * 0.25), rt=0.8)

        c.until("Now it says")
        say = rows(L.SWAPPED, 22, 23, INK, "BOLD")
        ans = bubble(say).move_to([0, -0.4, 0])
        c.run(FadeIn(ans, shift=UP * 0.1), rt=0.6)

        c.until("The answer follows the page")
        cap = VGroup(Text("the answer", color=INK, font_size=28, weight="BOLD"),
                     Text("follows the page", color=INK, font_size=28, weight="BOLD")
                     ).arrange(DOWN, buff=0.08).move_to([0, -2.1, 0])
        ul = Line(cap.get_corner(DL) + DOWN * 0.08, cap.get_corner(DR) + DOWN * 0.08, color=TERRACOTTA, stroke_width=5)
        c.run(Write(cap), Create(ul), rt=0.9)

        # ── the paper's version, at scale ──
        c.until("The researchers who named")
        c.run(FadeOut(VGroup(old, ans, cap, ul, tag)), rt=0.6)
        head = VGroup(Text("Lewis et al. 2020", color=INK, font_size=28, weight="BOLD"),
                      Text("the same test, at scale", color=INK, font_size=24, weight="BOLD")
                      ).arrange(DOWN, buff=0.08).move_to([0, 2.95, 0])
        sub = VGroup(itext("swap the pages, ask about", 17, SEC), itext("leaders who changed", 17, SEC)
                     ).arrange(DOWN, buff=0.04).next_to(head, DOWN, buff=0.12)
        c.run(FadeIn(head, shift=DOWN * 0.1), FadeIn(sub), rt=0.7)

        c.until("They swapped a 2016")
        W100, X0 = 3.0, -SAFE_X
        ys = [1.15, 0.45, -0.75, -1.45]
        bars = VGroup()
        for (lab, pct, match), y in zip(L.HOTSWAP, ys):
            col = TERRACOTTA if match else SEC
            l = Text(lab, font=MONO, color=INK, font_size=14).move_to([X0, y + 0.22, 0], aligned_edge=LEFT)
            r = Rectangle(width=W100 * pct / 100, height=0.26, stroke_width=0, fill_color=col,
                          fill_opacity=1).move_to([X0, y - 0.08, 0], aligned_edge=LEFT)
            n = Text(f"{pct}%", color=col, font_size=22, weight="BOLD").next_to(r, RIGHT, buff=0.1)
            bars.add(VGroup(l, r, n))
        groups = VGroup(Text("pages match the year", color=TERRACOTTA, font_size=17, weight="BOLD")
                        .move_to([X0, 1.72, 0], aligned_edge=LEFT),
                        Text("pages don't match", color=SEC, font_size=17, weight="BOLD")
                        .move_to([X0, -0.18, 0], aligned_edge=LEFT))
        c.run(FadeIn(groups), *[FadeIn(b[0]) for b in bars], rt=0.6)
        c.run(*[GrowFromEdge(b[1], LEFT) for b in bars], *[FadeIn(b[2]) for b in bars], rt=1.2)

        c.until("82 world leaders")
        n82 = VGroup(Text(f"{L.LEADERS} world leaders ·", font=MONO, color=SEC, font_size=14),
                     Text("% answered correctly", font=MONO, color=SEC, font_size=14)
                     ).arrange(DOWN, buff=0.04, aligned_edge=LEFT).move_to([X0, -2.1, 0], aligned_edge=LEFT)
        c.run(FadeIn(n82), rt=0.5)

        c.until("The answers moved")
        c.run(*[Indicate(b[1], color=TERRACOTTA, scale_factor=1.05) for b in bars[:2]], rt=0.8)

        c.until("No retraining")
        st = stamp("no retraining", 26, 4).move_to([0.75, -2.65, 0])
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.pad()


# ── B09 — SUMMARY ─────────────────────────────────────────────────────────────

class B09_ThreeProblems(Scene):
    """SUMMARY — the paper's three problems stacked, each with what a page changes."""

    def construct(self):
        c = Clock(self, "B09")
        title = Text("Why RAG?", color=INK, font_size=44, weight="BOLD").move_to([0, 3.0, 0])
        c.run(Write(title), rt=0.7)

        c.until("In 2020")
        src = VGroup(Text("Lewis et al. 2020 — three", font=MONO, color=SEC, font_size=14),
                     Text("problems, in their words", font=MONO, color=SEC, font_size=14)
                     ).arrange(DOWN, buff=0.04).next_to(title, DOWN, buff=0.12)
        c.run(FadeIn(src), rt=0.5)

        YS = [1.6, 0.3, -1.0]
        fixes = ["swap a page", "point to the page", "answer from the page"]
        cues = ["You can't easily update", "It can't show where", "And it may make"]
        cards = []
        for y, q, fx in zip(YS, L.QUOTES, fixes):
            body = VGroup(*[itext(l, 17, INK) for l in wrap("“" + q.replace("“", "‘").replace("”", "’") + "”", 30)]
                          ).arrange(DOWN, buff=0.04)
            box = RoundedRectangle(corner_radius=0.1, width=2 * SAFE_X, height=body.height + 0.3, color=RULE_C,
                                   stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to([0, y + 0.18, 0])
            body.move_to(box)
            f = VGroup(Text("→", color=TERRACOTTA, font_size=22, weight="BOLD"),
                       Text(fx, color=TERRACOTTA, font_size=22, weight="BOLD")).arrange(RIGHT, buff=0.1)
            f.next_to(box, DOWN, buff=0.1).align_to(box, LEFT).shift(RIGHT * 0.15)
            cards.append((VGroup(box, body), f))
        for (card, f), cu in zip(cards, cues):
            c.until(cu)
            c.run(FadeIn(card, shift=DOWN * 0.1), rt=0.6)
            c.run(FadeIn(f, shift=RIGHT * 0.1), rt=0.5)

        c.until("Rag doesn't throw")
        mem = Text("memory +", color=INK, font_size=24, weight="BOLD")
        pg = Text("pages you can change and check", color=TERRACOTTA, font_size=20, weight="BOLD")
        combo = VGroup(mem, pg).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([-SAFE_X, -2.15, 0], aligned_edge=LEFT)
        c.run(FadeIn(mem), rt=0.5)
        c.until("It adds pages")
        c.run(Write(pg), rt=0.9)

        c.until("But a wrong page")
        row = VGroup(Text("wrong page", color=INK, font_size=21, weight="BOLD"),
                     Arrow(LEFT * 0.3, RIGHT * 0.3, color=TERRACOTTA, stroke_width=5, buff=0),
                     Text("wrong answer", color=TERRACOTTA, font_size=21, weight="BOLD")
                     ).arrange(RIGHT, buff=0.12)
        fit(row).move_to([-SAFE_X, -2.8, 0], aligned_edge=LEFT)
        c.run(FadeIn(row), rt=0.8)

        c.until("so keep the pages right")
        keep = Text("keep the pages right.", color=INK, font_size=24, weight="BOLD").move_to(row, aligned_edge=LEFT)
        c.run(FadeOut(row, shift=UP * 0.1), FadeIn(keep, shift=UP * 0.1), rt=0.7)
        c.pad()
