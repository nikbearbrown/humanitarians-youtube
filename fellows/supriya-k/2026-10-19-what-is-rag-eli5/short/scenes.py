"""scenes.py — portrait (9:16) Manim scenes for what-is-rag-eli5/short.
Full-length short (no beats cut): all 5 Manim beats re-laid-out for portrait —
B01, B04, B07, B08, B09. Not shrunk copies of the landscape scenes: the portrait
frame is narrow in x (frame_width=4.5, safe ±1.95) and unchanged in y
(frame_height=8.0, safe ±3.4), so every layout is restacked vertically. The four
pages on the shelf (B04, B07) become four rows, each with its score beside it.

DATA + TIMING come from the landscape ../scenes.py (imported, not copied): the
same scores and answers parsed from ../py/*.out at render time, the same measured
audio durations, the same narration-cue placement. Scene classes must be declared
as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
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
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-10-19-what-is-rag-eli5")
_parent = Path(__file__).resolve().parent.parent / "scenes.py"
if not _parent.is_file() or not (_parent.parent / "py").is_dir():
    _parent = _REEL / "scenes.py"
_spec = importlib.util.spec_from_file_location("landscape_scenes", _parent)
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)

# Pango kerns small Text badly at 4K portrait sizes ("H amsters", "ty p ically" — seen by
# frame on the first 9:16 render). Every Text here is built at 3x and scaled down, the same
# fix as L.itext(); the call sites keep the Text(...) form so Gate W still reads them.
_PangoText = Text


_REAL_MANIM = getattr(_PangoText, "__module__", "").startswith("manim.mobject")


def Text(s, font_size=48, **kw):
    if not _REAL_MANIM:  # Gate A's stand-in Manim (no-op scale()): give it the true visual size
        return _PangoText(s, font_size=font_size, **kw)
    return _PangoText(s, font_size=font_size * 3, **kw).scale(1 / 3)


CREAM, INK, TERRACOTTA, SEC, RULE_C, PALE, MONO = L.CREAM, L.INK, L.TERRACOTTA, L.SEC, L.RULE_C, L.PALE, L.MONO
itext, norm = L.itext, L.norm
Q, Q_ALL, Q_BIG = L.Q, L.Q_ALL, L.Q_BIG
SAFE_X = 1.9     # layout edge: 0.05 inside the ±1.95 portrait safe area (Gate B is strict at the edge)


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


def word_lines(text, max_chars, size, color=INK, buff=0.07):
    """Portrait version of L.word_lines (tighter line gap). Words are glyph slices."""
    lines, cur = [], []
    for tok in text.split():
        if cur and len(" ".join(cur + [tok])) > max_chars:
            lines.append(cur); cur = []
        cur.append(tok)
    lines.append(cur)
    rows, toks = VGroup(), []
    for line in lines:
        row = Text(" ".join(line), color=color, font_size=size)
        i = 0
        for tok in line:
            toks.append((row[i:i + len(tok)], norm(tok))); i += len(tok)
        rows.add(row)
    rows.arrange(DOWN, buff=buff, aligned_edge=LEFT)
    return rows, toks


def toy_tag(fname, y=3.25):
    f = Text(fname, font=MONO, color=SEC, font_size=16)
    chip = Text("TOY EXAMPLE", font=MONO, color=TERRACOTTA, font_size=14, weight="BOLD")
    box = SurroundingRectangle(chip, color=TERRACOTTA, stroke_width=2, buff=0.07, corner_radius=0.04)
    return VGroup(f, VGroup(box, chip)).arrange(RIGHT, buff=0.2).move_to([0, y, 0])


def question_card(size=26, y=2.82):
    t = Text(Q, color=INK, font_size=size, weight="BOLD")
    words, i = [], 0
    for tok in Q.split():
        words.append(t[i:i + len(tok)]); i += len(tok)
    label = Text("Q", font=MONO, color=TERRACOTTA, font_size=size, weight="BOLD")
    g = VGroup(label, t).arrange(RIGHT, buff=0.15).move_to([0, y, 0])
    if g.width > 2 * SAFE_X:
        g.scale_to_fit_width(2 * SAFE_X)
    return g, words


def answer_box(text, y=-2.8, size=28, color=INK, w=None, x=None):
    t = Text(text, color=color, font_size=size, weight="BOLD")
    w = w or t.width + 0.5
    box = RoundedRectangle(corner_radius=0.12, width=w, height=t.height + 0.32, color=INK,
                           stroke_width=3, fill_color=WHITE, fill_opacity=1)
    box.move_to([x if x is not None else -SAFE_X + w / 2, y, 0])
    t.move_to(box)
    tag = Text("AI says", font=MONO, color=SEC, font_size=15).next_to(box, UP, buff=0.08).align_to(box, LEFT)
    return VGroup(tag, box, t)


# ── the shelf as four rows ────────────────────────────────────────────────────

ROW_W, ROW_H, ROW_GAP = 2.75, 0.8, 0.08
ROW_X = -SAFE_X + ROW_W / 2
ROW_YS = [2.05 - i * (ROW_H + ROW_GAP) for i in range(4)]
SCORE_X = 1.4
SQ = 0.15


def row_card(text, y):
    card = RoundedRectangle(corner_radius=0.08, width=ROW_W, height=ROW_H, color=RULE_C, stroke_width=3,
                            fill_color=WHITE, fill_opacity=1).move_to([ROW_X, y, 0])
    body, toks = word_lines(text, 22, 17)
    if body.width > ROW_W - 0.25:
        body.scale_to_fit_width(ROW_W - 0.25)
    if body.height > ROW_H - 0.14:
        body.scale_to_fit_height(ROW_H - 0.14)
    body.move_to(card).align_to(card, LEFT).shift(RIGHT * 0.12)
    return VGroup(card, body), toks


def shelf(run):
    cards, toks = VGroup(), []
    for y, (_, p) in zip(ROW_YS, run):
        c, t = row_card(p, y)
        cards.add(c); toks.append(t)
    return cards, toks


def score_blocks(n, y):
    num = Text(str(n), font=MONO, color=INK if n else SEC, font_size=30, weight="BOLD")
    if n == 0:
        return VGroup(num).move_to([SCORE_X - 0.35, y, 0])
    sqs = VGroup(*[Square(SQ, stroke_width=0, fill_color=TERRACOTTA, fill_opacity=1)
                   for _ in range(n)]).arrange_in_grid(rows=2 if n > 2 else 1, buff=0.04)
    g = VGroup(num, sqs).arrange(RIGHT, buff=0.12)
    return g.move_to([SCORE_X, y, 0]).align_to([SCORE_X - 0.5, 0, 0], LEFT)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_FromMemory(Scene):
    """PROBLEM — a clever friend answers from memory; the real AI's no-pages reply."""

    def construct(self):
        c = Clock(self, "B01")
        pal = L.friend(0.5).move_to([-1.2, 1.25, 0])
        books = L.book_stack(n=6, w=1.0, h=0.14).next_to(pal, RIGHT, buff=0.2, aligned_edge=DOWN)
        lab = itext("has read lots of books", 18, SEC).next_to(VGroup(pal, books), DOWN, buff=0.18)
        c.run(FadeIn(pal, shift=UP * 0.15), rt=0.6)
        c.run(LaggedStart(*[FadeIn(b, shift=DOWN * 0.2) for b in books], lag_ratio=0.15),
              FadeIn(lab), rt=1.2)

        c.until("they answer from memory")
        mem = Text("from memory", color=SEC, font_size=18, weight="BOLD")
        cloud = RoundedRectangle(corner_radius=0.2, width=mem.width + 0.3, height=0.45, color=SEC,
                                 stroke_width=2).move_to([1.05, 2.0, 0])
        mem.move_to(cloud)
        dots = VGroup(Circle(0.04, color=SEC, stroke_width=2).move_to([0.05, 1.68, 0]),
                      Circle(0.065, color=SEC, stroke_width=2).move_to([0.25, 1.8, 0]))
        c.run(FadeIn(dots), FadeIn(cloud), Write(mem), rt=0.8)

        c.until("So I asked")
        qg, _ = question_card(size=24, y=3.05)
        tag = Text("local AI · no pages · real output", font=MONO, color=SEC, font_size=13).move_to([0, 2.68, 0])
        c.run(FadeIn(tag), rt=0.4)
        c.until("what does the hamster eat")
        c.run(Write(qg), rt=1.0)

        c.until("It said")
        reply, _ = word_lines(L.MEMORY, 30, 18, buff=0.06)
        bubble = RoundedRectangle(corner_radius=0.15, width=2 * SAFE_X, height=reply.height + 0.35, color=INK,
                                  stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to([0, -0.55, 0])
        if reply.width > bubble.width - 0.3:
            reply.scale_to_fit_width(bubble.width - 0.3)
        reply.move_to(bubble)
        tail = Polygon(bubble.get_top() + LEFT * 1.25, bubble.get_top() + LEFT * 0.85,
                       bubble.get_top() + LEFT * 1.2 + UP * 0.3, color=INK, stroke_width=3,
                       fill_color=WHITE, fill_opacity=1)
        c.run(FadeIn(tail), FadeIn(bubble), rt=0.4)
        c.run(LaggedStart(*[FadeIn(row, shift=RIGHT * 0.05) for row in reply], lag_ratio=0.5), rt=2.6)

        c.until("Fine for most hamsters")
        ok = Text("fine for most hamsters", color=SEC, font_size=17).next_to(bubble, DOWN, buff=0.12).align_to(bubble, LEFT)
        c.run(FadeIn(ok, shift=UP * 0.05), rt=0.5)

        c.until("But I meant")
        ham = L.hamster(0.42).move_to([-1.5, -2.8, 0])
        ours = Text("our class hamster?", color=INK, font_size=24, weight="BOLD").next_to(ham, RIGHT, buff=0.2)
        c.run(FadeIn(ham, shift=UP * 0.1), Write(ours), rt=0.9)

        c.until("It answered from memory anyway")
        stamp = Text("from memory", color=TERRACOTTA, font_size=24, weight="BOLD")
        sbox = SurroundingRectangle(stamp, color=TERRACOTTA, stroke_width=3, buff=0.08, corner_radius=0.05)
        st = VGroup(sbox, stamp).rotate(5 * DEGREES).move_to([0.85, -2.2, 0])
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.pad()


# ── B04 — OUTPUT, cycle 1 ─────────────────────────────────────────────────────

class B04_WrongPage(Scene):
    """OUTPUT, cycle 1 — raw word counts: the bus page wins on 'the' ×4 → 'I don't know.'"""

    def construct(self):
        c = Clock(self, "B04")
        self.add(toy_tag("rag_v1.out"))
        qg, qwords = question_card()
        cards, toks = shelf(L.V1)
        c.run(FadeIn(qg), LaggedStart(*[FadeIn(k, shift=DOWN * 0.1) for k in cards], lag_ratio=0.1), rt=0.8)
        lit = [[m for m, w in t if w in Q_ALL] for t in toks]
        blocks = VGroup(*[score_blocks(s, y) for y, (s, _) in zip(ROW_YS, L.V1)])
        c.run(*[m.animate.set_color(TERRACOTTA) for page in lit for m in page],
              *[w.animate.set_color(TERRACOTTA) for w in qwords], rt=0.5)
        c.run(LaggedStart(*[FadeIn(b, shift=LEFT * 0.1) for b in blocks], lag_ratio=0.15), rt=0.8)

        win = max(range(4), key=lambda i: L.V1[i][0])
        c.until("The bus page wins")
        ring = SurroundingRectangle(cards[win][0], color=TERRACOTTA, stroke_width=5, buff=0.03, corner_radius=0.1)
        c.run(Create(ring), *[cards[i].animate.set_opacity(0.35) for i in range(4) if i != win],
              *[blocks[i].animate.set_opacity(0.35) for i in range(4) if i != win], rt=0.7)

        c.until("It has the word")
        thes = [m for m, w in toks[win] if w == "the"]
        c.run(*[Indicate(m, color=TERRACOTTA, scale_factor=1.5) for m in thes], rt=1.0)
        n_the = Text(f'"the" × {len(thes)}', font=MONO, color=TERRACOTTA, font_size=22, weight="BOLD")
        n_the.move_to([0, ROW_YS[-1] - ROW_H / 2 - 0.25, 0])
        c.run(FadeIn(n_the, shift=UP * 0.05), rt=0.4)

        c.until("So the AI reads")
        rule = VGroup(Text("rag.py  RULE", font=MONO, color=SEC, font_size=13, weight="BOLD"),
                      *[Text(l, font=MONO, color=SEC, font_size=13) for l in L.wrap(L.rag.RULE, 32)]
                      ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        rule.move_to([0, n_the.get_bottom()[1] - 0.12 - rule.height / 2, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        c.run(FadeIn(rule), rt=0.5)
        c.until("says")
        ans = answer_box(L.V1_ANS, y=-2.9)
        c.run(FadeIn(ans, shift=UP * 0.1), rt=0.6)

        c.until("But it's the wrong page")
        wrong = Text("wrong page", color=TERRACOTTA, font_size=22, weight="BOLD")
        wb = SurroundingRectangle(wrong, color=TERRACOTTA, stroke_width=3, buff=0.06, corner_radius=0.05)
        st = VGroup(wb, wrong).rotate(-5 * DEGREES)
        st.move_to([SAFE_X - st.width / 2 - 0.05, ans[0].get_center()[1] - 0.05, 0])
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.pad()


# ── B07 — OUTPUT, cycle 2 ─────────────────────────────────────────────────────

class B07_RightPage(Scene):
    """OUTPUT, cycle 2 — skip the little words: 1/0/2/0, the hamster page wins."""

    def construct(self):
        c = Clock(self, "B07")
        self.add(toy_tag("rag_v2.out"))
        qg, qwords = question_card()
        cards, toks = shelf(L.V2)
        for t in toks:
            for m, w in t:
                if w in Q_ALL:
                    m.set_color(TERRACOTTA)
        for w in qwords:
            w.set_color(TERRACOTTA)
        old = VGroup(*[score_blocks(s, y) for y, (s, _) in zip(ROW_YS, L.V1)])
        c.run(FadeIn(qg), FadeIn(cards), FadeIn(old), rt=0.7)

        c.until("Count again")
        little_q = [w for w, t in zip(qwords, Q.split()) if norm(t) not in Q_BIG]
        little_p = [m for t in toks for m, w in t if w in Q_ALL and w not in Q_BIG]
        new = VGroup(*[score_blocks(s, y) for y, (s, _) in zip(ROW_YS, L.V2)])
        c.run(*[w.animate.set_color(RULE_C) for w in little_q],
              *[m.animate.set_fill(INK, opacity=0.45) for m in little_p], rt=0.7)
        c.run(*[ReplacementTransform(o, n) for o, n in zip(old, new)], rt=0.8)

        bus = max(range(4), key=lambda i: L.V1[i][0])
        win = max(range(4), key=lambda i: L.V2[i][0])
        c.until("The bus page drops")
        c.run(Indicate(new[bus], color=SEC), cards[bus].animate.set_opacity(0.35), rt=0.7)

        c.until("The hamster page wins")
        ring = SurroundingRectangle(cards[win][0], color=TERRACOTTA, stroke_width=5, buff=0.03, corner_radius=0.1)
        c.run(Create(ring), *[cards[i].animate.set_opacity(0.35) for i in range(4) if i != win],
              *[new[i].animate.set_opacity(0.35) for i in range(4) if i != win], rt=0.7)
        c.run(*[Indicate(m, color=TERRACOTTA, scale_factor=1.4) for m, w in toks[win] if w in Q_BIG], rt=0.7)

        c.until("The AI reads it")
        ans = answer_box(L.V2_ANS, y=-2.0, size=24)
        c.run(FadeIn(ans, shift=UP * 0.1), rt=0.6)

        c.until("That's our hamster")
        ham = L.hamster(0.38).move_to([-1.55, -2.85, 0])
        tick = Text("our hamster", color=TERRACOTTA, font_size=24, weight="BOLD").next_to(ham, RIGHT, buff=0.18)
        c.run(FadeIn(ham, shift=UP * 0.1), Write(tick), rt=0.6)
        c.pad()


# ── B08 — PROOF ───────────────────────────────────────────────────────────────

class B08_SwapPage(Scene):
    """PROOF — change one page to 'peas'; same question; the answer follows the page."""

    def construct(self):
        c = Clock(self, "B08")
        self.add(toy_tag("swap.out"))
        old_p, new_p = L.V2[2][1], L.SW[2][1]
        card = RoundedRectangle(corner_radius=0.12, width=2 * SAFE_X, height=2.05, color=RULE_C, stroke_width=3,
                                fill_color=WHITE, fill_opacity=1).move_to([0, 1.2, 0])
        body, toks = word_lines(old_p, 24, 30, buff=0.1)
        if body.width > card.width - 0.4:
            body.scale_to_fit_width(card.width - 0.4)
        body.next_to(card.get_top(), DOWN, buff=0.25).align_to(card, LEFT).shift(RIGHT * 0.2)
        lab = Text("page 3", font=MONO, color=SEC, font_size=16).next_to(card, UP, buff=0.1).align_to(card, LEFT)
        bw = min(Text(L.V2_ANS, font_size=26, weight="BOLD").width + 0.5, 2 * SAFE_X)
        before = answer_box(L.V2_ANS, y=-0.6, size=26, w=bw, x=0)
        before[0].become(Text("before", font=MONO, color=SEC, font_size=15).next_to(before[1], UP, buff=0.08).align_to(before[1], LEFT))
        c.run(FadeIn(card), FadeIn(body), FadeIn(lab), FadeIn(before), rt=0.7)

        c.until("I changed one page")
        keep = len(new_p.split()) - 1
        gone = [m for m, _ in toks[keep:]]
        strikes = VGroup(*[Line(m.get_left(), m.get_right(), color=TERRACOTTA, stroke_width=4) for m in gone])
        c.run(Create(strikes), *[m.animate.set_opacity(0.35) for m in gone], rt=0.8)
        peas = Text(new_p.split()[-1], color=TERRACOTTA, font_size=40, weight="BOLD")
        peas.next_to(body, DOWN, buff=0.18).align_to(body, LEFT)
        c.run(Write(peas), rt=0.7)

        c.until("Same question")
        qg, _ = question_card(y=2.82)
        c.run(FadeIn(qg, shift=DOWN * 0.05), rt=0.5)

        c.until("Now it says")
        after = answer_box(L.SW_ANS, y=-1.75, size=44, color=TERRACOTTA, w=bw, x=0)
        after[0].become(Text("after", font=MONO, color=SEC, font_size=15).next_to(after[1], UP, buff=0.08).align_to(after[1], LEFT))
        c.run(before.animate.set_opacity(0.35), FadeIn(after, shift=UP * 0.1), rt=0.7)

        c.until("The answer came from")
        cap = VGroup(Text("the answer follows", color=INK, font_size=30, weight="BOLD"),
                     Text("the page", color=INK, font_size=30, weight="BOLD")).arrange(DOWN, buff=0.08).move_to([0, -2.6, 0])
        ul = Line(cap[1].get_corner(DL) + DOWN * 0.07, cap[1].get_corner(DR) + DOWN * 0.07, color=TERRACOTTA, stroke_width=4)
        c.run(Write(cap), Create(ul), rt=0.9)
        c.pad()


# ── B09 — SUMMARY ─────────────────────────────────────────────────────────────

class B09_FindAddAnswer(Scene):
    """SUMMARY — RAG = find · add · answer, stacked; wrong page → wrong answer."""

    def construct(self):
        c = Clock(self, "B09")
        title = Text("RAG", color=INK, font_size=56, weight="BOLD").move_to([0, 3.0, 0])
        c.run(Write(title), rt=0.7)

        YS = [1.75, 0.35, -1.05]
        big = ["Retrieval", "Augmented", "Generation"]
        small = ["find", "add", "answer"]
        cues = ["Find the right pages", "Add them to the question", "Then answer from those pages"]
        LX = -SAFE_X
        c.until("It stands for")
        heads = VGroup(*[Text(b, color=SEC, font_size=24, weight="BOLD") for b in big])
        for h, y in zip(heads, YS):
            h.move_to([0, y + 0.25, 0]).align_to([LX, 0, 0], LEFT)
        c.run(LaggedStart(*[FadeIn(h, shift=DOWN * 0.05) for h in heads], lag_ratio=0.25), rt=1.0)

        def mini_page(w=0.5, h=0.65):
            r = RoundedRectangle(corner_radius=0.05, width=w, height=h, color=INK, stroke_width=2.5,
                                 fill_color=WHITE, fill_opacity=1)
            ls = VGroup(*[Line(LEFT * w * 0.3, RIGHT * w * 0.3, color=RULE_C, stroke_width=3)
                          for _ in range(4)]).arrange(DOWN, buff=h * 0.12).move_to(r)
            return VGroup(r, ls)

        IX = 0.95
        find_icon = VGroup(*[mini_page() for _ in range(4)]).arrange(RIGHT, buff=0.06)
        find_icon[2][0].set_stroke(TERRACOTTA, 4)
        find_icon.scale_to_fit_width(1.9).move_to([IX, YS[0], 0])
        qbox = RoundedRectangle(corner_radius=0.05, width=0.55, height=0.38, color=TERRACOTTA, stroke_width=3)
        qbox.add(Text("Q", font=MONO, color=TERRACOTTA, font_size=20, weight="BOLD").move_to(qbox))
        add_icon = VGroup(mini_page(), Text("+", color=INK, font_size=34, weight="BOLD"), qbox
                          ).arrange(RIGHT, buff=0.1).move_to([IX, YS[1], 0])
        add_note = itext("an open-book test", 16, SEC).next_to(add_icon, DOWN, buff=0.1)
        bub = RoundedRectangle(corner_radius=0.15, width=1.75, height=0.6, color=INK, stroke_width=2.5,
                               fill_color=WHITE, fill_opacity=1)
        ans_icon = VGroup(bub, Text("from the page", color=INK, font_size=17, weight="BOLD").move_to(bub)).move_to([IX, YS[2], 0])
        icons = [find_icon, add_icon, ans_icon]

        for i in range(3):
            c.until(cues[i])
            g = Text(small[i], color=TERRACOTTA, font_size=36, weight="BOLD")
            ref = Text("find", font_size=36, weight="BOLD").next_to(heads[i], DOWN, buff=0.14)
            g.align_to(ref, DOWN).align_to([LX, 0, 0], LEFT)     # shared baseline
            anims = [heads[i].animate.set_color(INK), Write(g), FadeIn(icons[i], shift=UP * 0.1)]
            if i == 0:
                anims.append(find_icon[2].animate.shift(UP * 0.15))
            if i == 1:
                anims.append(FadeIn(add_note))
            c.run(*anims, rt=0.8)

        c.until("Real ones search far more pages")
        real = VGroup(itext("real ones: far more pages,", 17, SEC), itext("smarter matching", 17, SEC)
                      ).arrange(DOWN, buff=0.05).move_to([0, -2.05, 0])
        c.run(FadeIn(real, shift=UP * 0.05), rt=0.6)

        c.until("And if a page is wrong")
        wp = Text("wrong page", color=INK, font_size=26, weight="BOLD")
        arr = Arrow(LEFT * 0.3, RIGHT * 0.3, color=TERRACOTTA, stroke_width=5, buff=0, max_tip_length_to_length_ratio=0.35)
        wa = Text("wrong answer", color=TERRACOTTA, font_size=26, weight="BOLD")
        row = VGroup(wp, arr, wa).arrange(RIGHT, buff=0.12).move_to([0, -2.75, 0])
        if row.width > 2 * SAFE_X:
            row.scale_to_fit_width(2 * SAFE_X)
        c.run(FadeIn(wp), GrowArrow(arr), FadeIn(wa), real.animate.set_opacity(0.5), rt=0.8)

        c.until("So keep your shelf right")
        keep = Text("keep your shelf right.", color=INK, font_size=28, weight="BOLD").move_to(row)
        c.run(FadeOut(row, shift=UP * 0.1), FadeIn(keep, shift=UP * 0.1), rt=0.7)
        c.pad()
