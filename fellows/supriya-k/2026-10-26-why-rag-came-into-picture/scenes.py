"""scenes.py — Manim scenes for why-rag-came-into-picture (cli-explainer).
5 Manim beats (B01, B04, B07, B08, B09); the other 7 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent marks
what's NEW or WRONG-BECAUSE-OLD: the out-of-date stamp, the page that fixes it, the paper's
matched-pages bars.
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every model answer on screen is read at render time from the real script output
in `py/*.out`, and the question and pages come from `py/rag.py` (ACTUAL-CODE LAW) — nothing
typed in by hand. The dates (Llama 3.2 model card; the Oct 1, 2024 inauguration) and the
paper's numbers and quotes (Lewis et al. 2020) are constants below, each traced in FACTCHECK.md.

Every scene carries the "Supriya" corner handle (PM requirement 4 / LOGO LAW).

TIMING: DUR is read from beat_sheet.json — `actual_duration_s` once audio exists,
`estimated_duration_s` before. Narration cues are placed by the cue phrase's word
position in that beat's narration_text, scaled to DUR, so regenerated audio
re-times the scenes without hand edits. Never hand-trim an mp4.
"""
from manim import *
from pathlib import Path
import json
import sys

# The reel folder holds the data (py/) and the timing (beat_sheet.json). run.sh's Gate A/W
# pre-flights execute an ISOLATED COPY of scenes.py in a temp dir, so fall back to the
# reel's real location for those.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-10-26-why-rag-came-into-picture")
HERE = Path(__file__).resolve().parent
if not (HERE / "py").is_dir():
    HERE = _REEL
CREAM = "#FAF9F5"; INK = "#3D3929"; TERRACOTTA = "#D97757"
SEC = "#6B6357"; RULE_C = "#D9D4C7"; PALE = "#E8E3D6"
MONO = "PT Mono"

# ── data: the real code and its real output ───────────────────────────────────

sys.path.insert(0, str(HERE / "py"))
import rag                                           # noqa: E402  (Q, PAGE_2024, PAGE_2018, RULE)


def out_text(name):
    return (HERE / "py" / name).read_text().strip()


MEMORY = out_text("memory_only.out")                 # López Obrador … since December 1, 2018.
WITH_PAGE = out_text("with_page.out")                # Claudia Sheinbaum.
SWAPPED = out_text("swap.out")                       # López Obrador is the President of Mexico.
assert "López Obrador" in MEMORY and "Sheinbaum" in WITH_PAGE and "López Obrador" in SWAPPED

# Dates — Llama 3.2 model card (FACTCHECK S2) and the inauguration (S3, S4).
CUTOFF = "Dec 2023"; RELEASED = "Sept 25, 2024"; NEW_PRES = "Oct 1, 2024"; GAP_DAYS = 6
# Lewis et al. 2020, "Index hot-swapping" (FACTCHECK S1): % correct, by index year vs leader year.
LEADERS = 82
HOTSWAP = [("2016 pages · 2016 leaders", 70, True), ("2018 pages · 2018 leaders", 68, True),
           ("2018 pages · 2016 leaders", 12, False), ("2016 pages · 2018 leaders", 4, False)]
# Lewis et al. 2020, Introduction — verbatim fragments (shown in outer quotes, so the
# paper's own “hallucinations” nests as ‘hallucinations’).
QUOTES = ["cannot easily expand or revise their memory",
          "can't straightforwardly provide insight into their predictions",
          "may produce “hallucinations”"]

# ── timing: from the beat sheet ───────────────────────────────────────────────

BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}


def dur(bid):
    b = BEATS[bid]
    return float(b.get("actual_duration_s") or b["estimated_duration_s"])


def _w(s):
    return s.strip(".,:;?!\"'").lower()


def cue(bid, phrase):
    """Seconds into the beat where `phrase` starts, by word position in the narration."""
    words = BEATS[bid]["narration_text"].split()
    target = phrase.split()
    for i in range(len(words) - len(target) + 1):
        if [_w(w) for w in words[i:i + len(target)]] == [_w(t) for t in target]:
            return dur(bid) * i / len(words)
    raise ValueError(f"{bid}: cue phrase not in narration: {phrase!r}")


class Clock:
    """A beat's running clock. Scenes stay plain `(Scene)` subclasses — run.sh finds them
    by regex on the class line — and each opens with `c = Clock(self, "B0X")`.
    `until(phrase)` waits to that cue; `pad()` holds to the end of the beat's audio."""

    def __init__(self, scene, bid):
        self.s, self.bid, self.t = scene, bid, 0.0
        self.DUR = dur(bid)
        scene.camera.background_color = CREAM
        handle(scene)

    def run(self, *anims, rt=0.6):
        self.s.play(*anims, run_time=rt); self.t += rt

    def until(self, phrase):
        at = cue(self.bid, phrase)
        if at > self.t:
            self.s.wait(at - self.t); self.t = at

    def pad(self):
        self.s.wait(max(0.4, self.DUR - self.t - 0.2))


def handle(scene):
    """Visible author handle, lower-right inside the safe area, on from frame 0."""
    h = Text("Supriya", color=SEC, font_size=26, weight="BOLD").set_opacity(0.8)
    h.to_corner(DR, buff=0.9)
    scene.add(h)
    return h


# ── shared visuals ────────────────────────────────────────────────────────────

def itext(s, size, color=SEC):
    """Italic Text built at 3× and scaled down: Pango drops word spacing in small italic
    Text at 4K (seen on ab-testing-can-lie-to-you), large-then-scale renders clean."""
    return Text(s, color=color, font_size=size * 3, slant="ITALIC").scale(1 / 3)


_REAL_MANIM = getattr(Text, "__module__", "").startswith("manim.mobject")


def stext(s, size, color=SEC, **kw):
    """Small upright Text built at 3× and scaled down (Pango mis-spaces small Text at 4K:
    "llama3 .2", "Mexi co's"). Gate A's stand-in Manim has a no-op scale(), so it gets the
    true size directly."""
    if not _REAL_MANIM:
        return Text(s, color=color, font_size=size, **kw)
    return Text(s, color=color, font_size=size * 3, **kw).scale(1 / 3)


def wrap(text, n):
    out, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    out.append(cur)
    return out


def rows(text, n, size, color=INK, weight="NORMAL"):
    """Wrapped text: one Text per line, left-aligned."""
    return VGroup(*[Text(l, color=color, font_size=size, weight=weight) for l in wrap(text, n)]
                  ).arrange(DOWN, buff=0.16, aligned_edge=LEFT)


def receipt(fname):
    """Upper-left receipt: which output file, and that it's a real model run."""
    f = Text(fname, font=MONO, color=SEC, font_size=26)
    chip = Text("REAL MODEL · REAL NEWS", font=MONO, color=TERRACOTTA, font_size=22, weight="BOLD")
    box = SurroundingRectangle(chip, color=TERRACOTTA, stroke_width=3, buff=0.1, corner_radius=0.06)
    g = VGroup(f, VGroup(box, chip)).arrange(RIGHT, buff=0.3)
    return g.to_corner(UL, buff=0.9)


def question_card(size=40, x=0.0, y=2.45):
    t = Text(rag.Q, color=INK, font_size=size, weight="BOLD")
    label = Text("Q", font=MONO, color=TERRACOTTA, font_size=size, weight="BOLD")
    return VGroup(label, t).arrange(RIGHT, buff=0.3).move_to([x, y, 0])


def bubble(body, w=None, pad=0.5, tag="AI says"):
    """A white answer box around `body`, with a small mono tag above its left edge."""
    w = w or body.width + 2 * pad
    box = RoundedRectangle(corner_radius=0.22, width=w, height=body.height + 2 * pad * 0.8,
                           color=INK, stroke_width=4, fill_color=WHITE, fill_opacity=1)
    box.move_to(body)
    t = Text(tag, font=MONO, color=SEC, font_size=24).next_to(box, UP, buff=0.12).align_to(box, LEFT)
    return VGroup(t, box, body)


def page_card(text, label, n=24, size=36, accent=TERRACOTTA):
    body = rows(text, n, size)
    card = RoundedRectangle(corner_radius=0.18, width=body.width + 0.9, height=body.height + 0.8,
                            color=accent, stroke_width=6, fill_color=WHITE, fill_opacity=1).move_to(body)
    lab = Text(label, font=MONO, color=accent, font_size=24, weight="BOLD")
    lab.next_to(card, UP, buff=0.12).align_to(card, LEFT)
    return VGroup(lab, card, body)


def stamp(word, size=40, angle=5):
    t = Text(word, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=5, buff=0.15, corner_radius=0.08)
    return VGroup(b, t).rotate(angle * DEGREES)


def source_slot(filled=None):
    """'source:' + a slot: dashed and empty for a memory answer, or holding the page."""
    lab = Text("source:", font=MONO, color=SEC, font_size=28, weight="BOLD")
    if filled is None:
        inner = itext("none: just memory", 28, SEC)
        box = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=inner.width + 0.6,
                                              height=0.75, color=SEC, stroke_width=3), num_dashes=40)
    else:
        inner = Text(filled, color=TERRACOTTA, font_size=28, weight="BOLD")
        box = RoundedRectangle(corner_radius=0.12, width=inner.width + 0.6, height=0.75,
                               color=TERRACOTTA, stroke_width=4)
    inner.move_to(box)
    return VGroup(lab, VGroup(box, inner)).arrange(RIGHT, buff=0.25)


def friend(scale=1.0):
    head = Circle(0.55, color=INK, stroke_width=6, fill_color=PALE, fill_opacity=1)
    body = RoundedRectangle(corner_radius=0.5, width=1.9, height=1.5, color=INK, stroke_width=6,
                            fill_color=PALE, fill_opacity=1).next_to(head, DOWN, buff=0.1)
    return VGroup(body, head).scale(scale)


def book_stack(n=7, w=1.9, h=0.26):
    cols = [INK, SEC, TERRACOTTA, RULE_C, INK, SEC, PALE]
    return VGroup(*[RoundedRectangle(corner_radius=0.04, width=w - (i % 3) * 0.18, height=h,
                                     stroke_color=INK, stroke_width=2,
                                     fill_color=cols[i % len(cols)], fill_opacity=1)
                    for i in range(n)]).arrange(UP, buff=0.04)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_StoppedReading(Scene):
    """PROBLEM — the friend who read millions of pages, then stopped; the real dates."""

    def construct(self):
        c = Clock(self, "B01")
        pal = friend(0.95).move_to([-5.45, 2.05, 0])
        books = book_stack(8).next_to(pal, RIGHT, buff=0.35, aligned_edge=DOWN)
        lab = itext("has read millions of pages", 32, SEC).next_to(VGroup(pal, books), RIGHT, buff=0.6)
        lab.align_to(books, UP)
        c.run(FadeIn(pal, shift=UP * 0.2), rt=0.5)
        c.run(LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in books], lag_ratio=0.12),
              FadeIn(lab), rt=1.4)

        c.until("they stop reading")
        st = stamp("stopped reading", 34, 4).next_to(lab, DOWN, buff=0.2).align_to(lab, LEFT)
        c.run(FadeIn(st, scale=1.3), rt=0.5)

        c.until("Everything they know")
        know = Text("everything it knows: from before that day", color=INK, font_size=30, weight="BOLD")
        know.next_to(st, DOWN, buff=0.25).align_to(lab, LEFT)
        c.run(Write(know), rt=1.0)

        # the timeline (not to scale: the last gap is six days)
        c.until("An AI model works")
        TY = -1.55
        XS = [-4.6, 1.2, 4.6]
        axis = Line([-5.9, TY, 0], [5.9, TY, 0], color=INK, stroke_width=5)
        c.run(Create(axis), rt=0.7)

        def tick(x, date, cap, color):
            t = Line([x, TY - 0.22, 0], [x, TY + 0.22, 0], color=color, stroke_width=8)
            d = Text(date, color=color, font_size=36, weight="BOLD").next_to(t, UP, buff=0.18)
            k = VGroup(*[stext(l, 26) for l in cap]).arrange(DOWN, buff=0.08)
            k.next_to(t, DOWN, buff=0.22)
            return VGroup(t, d, k)

        c.until("The one on my computer")
        t1 = tick(XS[0], CUTOFF, ["llama3.2's reading", "stops here"], INK)
        c.run(FadeIn(t1, shift=UP * 0.1), rt=0.6)
        c.until("It came out")
        t2 = tick(XS[1], RELEASED, ["llama3.2", "comes out"], INK)
        c.run(FadeIn(t2, shift=UP * 0.1), rt=0.6)
        c.until("Six days later")
        t3 = tick(XS[2], NEW_PRES, ["Mexico's new", "president takes office"], TERRACOTTA)
        brace = BraceBetweenPoints([XS[1], TY - 0.05, 0], [XS[2], TY - 0.05, 0], direction=UP, color=TERRACOTTA)
        brace.shift(UP * 1.15)
        gap = Text(f"{GAP_DAYS} days", color=TERRACOTTA, font_size=34, weight="BOLD").next_to(brace, UP, buff=0.12)
        c.run(FadeIn(t3, shift=UP * 0.1), rt=0.6)
        c.run(FadeIn(brace), Write(gap), rt=0.7)
        src = Text("dates: Llama 3.2 model card · inauguration · not to scale", font=MONO,
                   color=SEC, font_size=20).move_to([-1.2, -3.25, 0])
        c.run(FadeIn(src), rt=0.4)
        c.pad()


# ── B04 — OUTPUT, cycle 1 ─────────────────────────────────────────────────────

class B04_OutOfDate(Scene):
    """OUTPUT, cycle 1 — the real memory-only reply, out of date, with no source."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("memory_only.out"))
        qg = question_card(40, x=0, y=2.25)
        c.run(FadeIn(qg, shift=DOWN * 0.1), rt=0.5)

        c.until("sounding completely sure")
        reply = rows(MEMORY, 44, 40, INK, "BOLD").move_to([0, 0.55, 0])
        ans = bubble(reply, pad=0.5)
        c.run(FadeIn(ans[0]), FadeIn(ans[1]), rt=0.4)
        c.run(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in reply], lag_ratio=0.5), rt=1.6)

        c.until("That was true when")
        true_then = itext(f"true in {CUTOFF}, when its reading stopped", 30, SEC)
        true_then.next_to(ans[1], DOWN, buff=0.3).align_to(ans[1], LEFT)
        c.run(FadeIn(true_then, shift=UP * 0.1), rt=0.5)

        c.until("It isn't now")
        st = stamp("OUT OF DATE", 48, -5).move_to(ans[1].get_corner(DR) + LEFT * 1.9 + DOWN * 0.45)
        c.run(FadeIn(st, scale=1.3), rt=0.5)

        c.until("Claudia Sheinbaum took office")
        now = VGroup(Text(f"Since {NEW_PRES}:", color=TERRACOTTA, font_size=40, weight="BOLD"),
                     Text("Claudia Sheinbaum", color=INK, font_size=40, weight="BOLD")
                     ).arrange(RIGHT, buff=0.3).next_to(true_then, DOWN, buff=0.35).align_to(ans[1], LEFT)
        c.run(true_then.animate.set_opacity(0.6), Write(now), rt=1.0)

        c.until("And it can't tell us")
        slot = source_slot().next_to(now, DOWN, buff=0.4).align_to(ans[1], LEFT)
        c.run(FadeIn(slot[0]), Create(slot[1][0]), rt=0.7)
        c.until("It just remembers")
        c.run(FadeIn(slot[1][1]), rt=0.5)
        c.pad()


# ── B07 — OUTPUT, cycle 2 ─────────────────────────────────────────────────────

class B07_WithPage(Scene):
    """OUTPUT, cycle 2 — same model, one dated page + the rule → 'Claudia Sheinbaum.'"""

    def construct(self):
        c = Clock(self, "B07")
        self.add(receipt("with_page.out"))
        qg = question_card(40, x=0, y=2.25)
        page = page_card(rag.PAGE_2024, "the page", n=22, size=30).move_to([-3.6, 0.3, 0])
        rule = VGroup(*[Text(l, font=MONO, color=SEC, font_size=24) for l in wrap("+ " + rag.RULE, 30)]
                      ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        rule.next_to(page, DOWN, buff=0.3).align_to(page, LEFT)
        c.run(FadeIn(qg, shift=DOWN * 0.1), FadeIn(page, shift=RIGHT * 0.3), FadeIn(rule), rt=0.8)

        c.until("Now it says")
        say = Text(WITH_PAGE, color=TERRACOTTA, font_size=46, weight="BOLD")
        ans = bubble(say, pad=0.45).move_to([3.15, 0.3, 0])
        c.run(FadeIn(ans, shift=UP * 0.15), rt=0.6)

        c.until("Nothing inside the model")
        same = itext("same model, unchanged", 30, SEC).next_to(ans[1], DOWN, buff=0.3).align_to(ans[1], LEFT)
        c.run(FadeIn(same, shift=UP * 0.1), rt=0.5)

        c.until("It had the right page")
        arrow = Arrow(ans[1].get_left(), page[1].get_right(), color=TERRACOTTA, stroke_width=8, buff=0.1)
        c.run(GrowArrow(arrow), Indicate(page[1], color=TERRACOTTA, scale_factor=1.04), rt=0.8)

        c.until("we can point to")
        slot = source_slot("that page").move_to([1.6, -2.75, 0])
        c.run(FadeIn(slot, shift=UP * 0.1), rt=0.6)
        c.pad()


# ── B08 — PROOF ───────────────────────────────────────────────────────────────

class B08_SwapPage(Scene):
    """PROOF — swap in the 2018 page: the answer follows. Then the paper's hot-swap, at scale."""

    def construct(self):
        c = Clock(self, "B08")
        tag = receipt("swap.out")
        self.add(tag)
        new = page_card(rag.PAGE_2024, "page · 2024", n=24, size=34).move_to([-3.2, 0.9, 0])
        c.run(FadeIn(new), rt=0.5)

        c.until("Swap it for")
        old = page_card(rag.PAGE_2018, "page · 2018", n=24, size=34, accent=INK).move_to(new)
        c.run(FadeOut(new, shift=DOWN * 0.4), FadeIn(old, shift=DOWN * 0.4), rt=0.8)

        c.until("Now it says")
        say = rows(SWAPPED, 24, 38, INK, "BOLD")
        ans = bubble(say, pad=0.5).move_to([3.2, 0.75, 0])
        c.run(FadeIn(ans, shift=UP * 0.15), rt=0.6)

        c.until("The answer follows the page")
        cap = Text("the answer follows the page", color=INK, font_size=44, weight="BOLD").move_to([0, -1.6, 0])
        ul = Line(cap.get_corner(DL) + DOWN * 0.12, cap.get_corner(DR) + DOWN * 0.12, color=TERRACOTTA, stroke_width=6)
        c.run(Write(cap), Create(ul), rt=0.9)

        # ── the paper's version, at scale ──
        c.until("The researchers who named")
        c.run(FadeOut(VGroup(old, ans, cap, ul, tag)), rt=0.6)
        head = Text("Lewis et al. 2020 · the same test, at scale", color=INK, font_size=40, weight="BOLD")
        head.move_to([0, 2.85, 0])
        sub = itext("swap the pages, ask about leaders who changed", 28, SEC).next_to(head, DOWN, buff=0.2)
        c.run(FadeIn(head, shift=DOWN * 0.1), FadeIn(sub), rt=0.7)

        c.until("They swapped a 2016")
        LX, BX, W100 = -6.0, -0.75, 5.6
        ys = [1.05, 0.2, -0.95, -1.8]
        bars = VGroup()
        for (lab, pct, match), y in zip(HOTSWAP, ys):
            col = TERRACOTTA if match else SEC
            l = Text(lab, font=MONO, color=INK, font_size=24).move_to([LX, y, 0], aligned_edge=LEFT)
            r = Rectangle(width=W100 * pct / 100, height=0.52, stroke_width=0, fill_color=col,
                          fill_opacity=1).move_to([BX, y, 0], aligned_edge=LEFT)
            n = Text(f"{pct}%", color=col, font_size=36, weight="BOLD").next_to(r, RIGHT, buff=0.2)
            bars.add(VGroup(l, r, n))
        groups = VGroup(Text("pages match the year", color=TERRACOTTA, font_size=26, weight="BOLD")
                        .move_to([LX, 1.65, 0], aligned_edge=LEFT),
                        Text("pages don't match", color=SEC, font_size=26, weight="BOLD")
                        .move_to([LX, -0.35, 0], aligned_edge=LEFT))
        c.run(FadeIn(groups), *[FadeIn(b[0]) for b in bars], rt=0.6)
        c.run(*[GrowFromEdge(b[1], LEFT) for b in bars], *[FadeIn(b[2]) for b in bars], rt=1.2)

        c.until("82 world leaders")
        n82 = Text(f"{LEADERS} world leaders · % answered correctly", font=MONO, color=SEC, font_size=24)
        n82.move_to([LX, -2.5, 0], aligned_edge=LEFT)
        c.run(FadeIn(n82), rt=0.5)

        c.until("The answers moved")
        c.run(*[Indicate(b[1], color=TERRACOTTA, scale_factor=1.05) for b in bars[:2]], rt=0.8)

        c.until("No retraining")
        st = stamp("no retraining", 44, 4).move_to([3.75, -1.4, 0])
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.pad()


# ── B09 — SUMMARY ─────────────────────────────────────────────────────────────

class B09_ThreeProblems(Scene):
    """SUMMARY — the paper's three problems (its own words) → what a page changes."""

    def construct(self):
        c = Clock(self, "B09")
        title = Text("Why RAG?", color=INK, font_size=68, weight="BOLD").move_to([0, 2.9, 0])
        c.run(Write(title), rt=0.7)

        c.until("In 2020")
        src = Text("Lewis et al. 2020 — three problems, in their words", font=MONO, color=SEC,
                   font_size=24).next_to(title, DOWN, buff=0.2)
        c.run(FadeIn(src), rt=0.5)

        XS = [-4.25, 0.0, 4.25]
        fixes = ["swap a page", "point to the page", "answer from the page"]
        cues = ["You can't easily update", "It can't show where", "And it may make"]
        cards = []
        for x, q, fx in zip(XS, QUOTES, fixes):
            body = VGroup(*[itext(l, 28, INK) for l in wrap("“" + q.replace("“", "‘").replace("”", "’") + "”", 22)]
                          ).arrange(DOWN, buff=0.1)
            box = RoundedRectangle(corner_radius=0.18, width=3.8, height=1.75, color=RULE_C,
                                   stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to([x, 1.05, 0])
            body.move_to(box)
            arr = Arrow([x, 0.1, 0], [x, -0.55, 0], color=TERRACOTTA, stroke_width=8, buff=0)
            f = Text(fx, color=TERRACOTTA, font_size=30, weight="BOLD").move_to([x, -0.9, 0])
            cards.append((VGroup(box, body), arr, f))
        for (card, arr, f), cu in zip(cards, cues):
            c.until(cu)
            c.run(FadeIn(card, shift=DOWN * 0.15), rt=0.6)
            c.run(GrowArrow(arr), FadeIn(f, shift=UP * 0.1), rt=0.6)

        c.until("Rag doesn't throw")
        mem = Text("memory", color=INK, font_size=40, weight="BOLD")
        plus = Text("+", color=INK, font_size=48, weight="BOLD")
        pg = Text("pages you can change and check", color=TERRACOTTA, font_size=40, weight="BOLD")
        combo = VGroup(mem, plus, pg).arrange(RIGHT, buff=0.3).move_to([-0.6, -1.95, 0])
        c.run(FadeIn(mem), rt=0.5)
        c.until("It adds pages")
        c.run(FadeIn(plus), Write(pg), rt=0.9)

        c.until("But a wrong page")
        wp = Text("wrong page", color=INK, font_size=40, weight="BOLD")
        ar = Arrow(LEFT * 0.6, RIGHT * 0.6, color=TERRACOTTA, stroke_width=8, buff=0)
        wa = Text("wrong answer", color=TERRACOTTA, font_size=40, weight="BOLD")
        row = VGroup(wp, ar, wa).arrange(RIGHT, buff=0.35).move_to([-1.0, -2.9, 0])
        c.run(FadeIn(wp), GrowArrow(ar), FadeIn(wa), rt=0.8)

        c.until("so keep the pages right")
        keep = Text("keep the pages right.", color=INK, font_size=40, weight="BOLD").move_to(row)
        c.run(FadeOut(row, shift=UP * 0.2), FadeIn(keep, shift=UP * 0.2), rt=0.7)
        c.pad()
