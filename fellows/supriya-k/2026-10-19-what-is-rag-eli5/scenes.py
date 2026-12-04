"""scenes.py — Manim scenes for what-is-rag-eli5 (cli-explainer).
5 Manim beats (B01, B04, B07, B08, B09); the other 7 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent
always marks a MATCH — a word the page finder counted — so the bus page's four "the"s
(B04) and the hamster page's "hamster"/"eat" (B07) read in the colour alone.
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every score, page and answer on screen is parsed at render time from the
real script output in `py/*.out`, and the word highlighting uses the real `words()`
and `LITTLE` from `py/rag.py` / `py/rag_v2.py` (ACTUAL-CODE LAW) — nothing typed in by
hand. The pages are made up on purpose and carry a "TOY EXAMPLE" tag.

Every scene carries the "Supriya" corner handle (PM requirement 4 / LOGO LAW).

TIMING: DUR is read from beat_sheet.json — `actual_duration_s` once audio exists,
`estimated_duration_s` before. Narration cues are placed by the cue phrase's word
position in that beat's narration_text, scaled to DUR, so regenerated audio
re-times the scenes without hand edits. Never hand-trim an mp4.
"""
from manim import *
from pathlib import Path
import json
import re
import sys

# The reel folder holds the data (py/) and the timing (beat_sheet.json). run.sh's Gate A/W
# pre-flights execute an ISOLATED COPY of scenes.py in a temp dir, so fall back to the
# reel's real location for those.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-10-19-what-is-rag-eli5")
HERE = Path(__file__).resolve().parent
if not (HERE / "py").is_dir():
    HERE = _REEL
CREAM = "#FAF9F5"; INK = "#3D3929"; TERRACOTTA = "#D97757"
SEC = "#6B6357"; RULE_C = "#D9D4C7"; PALE = "#E8E3D6"
MONO = "PT Mono"

# ── data: the real code and its real output ───────────────────────────────────

sys.path.insert(0, str(HERE / "py"))
import rag                                           # noqa: E402  (PAGES, RULE, words)
import rag_v2                                        # noqa: E402  (q, LITTLE)


def out_text(name):
    return (HERE / "py" / name).read_text()


def parse_run(name):
    """[(score, page), ...] and the answer, from a rag_v1/rag_v2/swap .out file."""
    rows, answer = [], None
    for line in out_text(name).splitlines():
        if line.startswith("-> "):
            answer = line[3:].strip()
        elif line.strip():
            s, page = line.split(" ", 1)
            rows.append((int(s), page))
    assert len(rows) == 4 and answer, name
    return rows, answer


MEMORY = out_text("memory_only.out").strip()
V1, V1_ANS = parse_run("rag_v1.out")
V2, V2_ANS = parse_run("rag_v2.out")
SW, SW_ANS = parse_run("swap.out")
Q = rag_v2.q
Q_ALL = set(rag.words(Q))                            # v1 counts every question word
Q_BIG = Q_ALL - rag_v2.LITTLE                        # v2 skips the little words
assert [p for _, p in V1] == rag.PAGES == [p for _, p in V2]


def norm(token):
    w = rag.words(token)
    return w[0] if w else ""


# Receipt checks: highlighted matches must add up to the printed scores.
for (s, p) in V1:
    assert sum(norm(t) in Q_ALL for t in p.split()) == s
for (s, p) in V2:
    assert sum(norm(t) in Q_BIG for t in p.split()) == s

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


def toy_tag(fname):
    """Upper-left receipt: which output file, and that the pages are made up."""
    f = Text(fname, font=MONO, color=SEC, font_size=26)
    chip = Text("TOY EXAMPLE", font=MONO, color=TERRACOTTA, font_size=22, weight="BOLD")
    box = SurroundingRectangle(chip, color=TERRACOTTA, stroke_width=3, buff=0.1, corner_radius=0.06)
    g = VGroup(f, VGroup(box, chip)).arrange(RIGHT, buff=0.3)
    return g.to_corner(UL, buff=0.9)


def word_lines(text, max_chars, size, color=INK):
    """Text as one Text per word, wrapped at max_chars — so single words can be lit up.
    Returns (group, [(word_mobject, normalized_word), ...])."""
    lines, cur = [], []
    for tok in text.split():
        if cur and len(" ".join(cur + [tok])) > max_chars:
            lines.append(cur); cur = []
        cur.append(tok)
    lines.append(cur)
    rows, toks = VGroup(), []
    for line in lines:
        row = Text(" ".join(line), color=color, font_size=size)
        i = 0                                        # Text glyphs skip spaces
        for tok in line:
            toks.append((row[i:i + len(tok)], norm(tok))); i += len(tok)
        rows.add(row)
    rows.arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    return rows, toks


PAGE_W, PAGE_H = 2.8, 2.2
PAGE_XS = [-4.65, -1.55, 1.55, 4.65]
PAGE_Y = 0.75


def page_card(text, x, y=PAGE_Y, w=PAGE_W, h=PAGE_H, size=30, max_chars=15):
    card = RoundedRectangle(corner_radius=0.16, width=w, height=h, color=RULE_C, stroke_width=4,
                            fill_color=WHITE, fill_opacity=1).move_to([x, y, 0])
    body, toks = word_lines(text, max_chars, size)
    if body.width > w - 0.45:
        body.scale_to_fit_width(w - 0.45)
    body.move_to(card)
    return VGroup(card, body), toks


def shelf(pages):
    """The four page cards + a shelf line under them."""
    line = Line([-6.2, PAGE_Y - PAGE_H / 2 - 0.12, 0], [6.2, PAGE_Y - PAGE_H / 2 - 0.12, 0],
                color=INK, stroke_width=6)
    cards, toks = VGroup(), []
    for x, (_, p) in zip(PAGE_XS, pages):
        c, t = page_card(p, x)
        cards.add(c); toks.append(t)
    return line, cards, toks


SQ, SQ_GAP, BLOCK_Y = 0.36, 0.08, -1.05


def score_blocks(n, x):
    """n terracotta squares under a page (one per match) + the number."""
    num = Text(str(n), font=MONO, color=INK if n else SEC, font_size=44, weight="BOLD")
    if n == 0:
        return VGroup(num).move_to([x, BLOCK_Y, 0])
    sqs = VGroup(*[Square(SQ, stroke_width=0, fill_color=TERRACOTTA, fill_opacity=1)
                   for _ in range(n)]).arrange(RIGHT, buff=SQ_GAP)
    return VGroup(num, sqs).arrange(RIGHT, buff=0.3).move_to([x, BLOCK_Y, 0])


def question_card(size=40, x=2.4, y=2.95):
    """'What does the hamster eat?' — words as glyph slices, so little words can grey out."""
    t = Text(Q, color=INK, font_size=size, weight="BOLD")
    words, i = [], 0
    for tok in Q.split():
        words.append(t[i:i + len(tok)]); i += len(tok)
    label = Text("Q", font=MONO, color=TERRACOTTA, font_size=size, weight="BOLD")
    g = VGroup(label, t).arrange(RIGHT, buff=0.3).move_to([x, y, 0])
    return g, words


def answer_box(text, x=-2.2, y=-2.65, size=46, color=INK, w=None):
    t = Text(text, color=color, font_size=size, weight="BOLD")
    w = w or t.width + 1.0
    box = RoundedRectangle(corner_radius=0.22, width=w, height=t.height + 0.6, color=INK,
                           stroke_width=4, fill_color=WHITE, fill_opacity=1).move_to([x, y, 0])
    t.move_to(box)
    tag = Text("AI says", font=MONO, color=SEC, font_size=24).next_to(box, UP, buff=0.12).align_to(box, LEFT)
    return VGroup(tag, box, t)


def hamster(scale=1.0):
    """A small drawn hamster: body, ears, eye, terracotta nose."""
    body = Ellipse(width=1.6, height=1.1, color=INK, stroke_width=5, fill_color=PALE, fill_opacity=1)
    ear1 = Circle(0.2, color=INK, stroke_width=5, fill_color=PALE, fill_opacity=1).move_to(body.get_top() + LEFT * 0.15 + DOWN * 0.05)
    ear2 = ear1.copy().shift(RIGHT * 0.45)
    eye = Dot(body.get_center() + RIGHT * 0.42 + UP * 0.1, radius=0.07, color=INK)
    nose = Dot(body.get_right() + LEFT * 0.06, radius=0.08, color=TERRACOTTA)
    return VGroup(ear1, ear2, body, eye, nose).scale(scale)


def friend(scale=1.0):
    """A simple friend figure: head + shoulders."""
    head = Circle(0.55, color=INK, stroke_width=6, fill_color=PALE, fill_opacity=1)
    body = RoundedRectangle(corner_radius=0.5, width=1.9, height=1.5, color=INK, stroke_width=6,
                            fill_color=PALE, fill_opacity=1).next_to(head, DOWN, buff=0.1)
    return VGroup(body, head).scale(scale)


def book_stack(n=7, w=1.9, h=0.26):
    cols = [INK, SEC, TERRACOTTA, RULE_C, INK, SEC, PALE]
    books = VGroup(*[RoundedRectangle(corner_radius=0.04, width=w - (i % 3) * 0.18, height=h,
                                      stroke_color=INK, stroke_width=2,
                                      fill_color=cols[i % len(cols)], fill_opacity=1)
                     for i in range(n)]).arrange(UP, buff=0.04)
    return books


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_FromMemory(Scene):
    """PROBLEM — a clever friend answers from memory; the real AI's no-pages reply."""

    def construct(self):
        c = Clock(self, "B01")
        pal = friend(1.0).move_to([-4.9, -0.4, 0])
        books = book_stack().next_to(pal, RIGHT, buff=0.35, aligned_edge=DOWN)
        lab = itext("has read lots of books", 30, SEC).next_to(VGroup(pal, books), DOWN, buff=0.35)
        c.run(FadeIn(pal, shift=UP * 0.2), rt=0.6)
        c.run(LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in books], lag_ratio=0.15),
              FadeIn(lab), rt=1.2)

        c.until("they answer from memory")
        think = VGroup(*[Circle(r, color=SEC, stroke_width=3) for r in (0.08, 0.13)])
        think[0].move_to(pal[1].get_top() + UP * 0.25 + RIGHT * 0.35)
        think[1].move_to(pal[1].get_top() + UP * 0.55 + RIGHT * 0.6)
        mem = Text("from memory", color=SEC, font_size=30, weight="BOLD")
        cloud = RoundedRectangle(corner_radius=0.35, width=mem.width + 0.6, height=0.8, color=SEC,
                                 stroke_width=3).move_to(think[1].get_center() + UP * 0.6 + RIGHT * 0.5)
        mem.move_to(cloud)
        c.run(FadeIn(think), FadeIn(cloud), Write(mem), rt=0.8)

        c.until("So I asked")
        qg, _ = question_card(size=38, x=2.6, y=2.85)
        tag = Text("local AI · no pages · real output", font=MONO, color=SEC, font_size=22)
        tag.next_to(qg, DOWN, buff=0.25).align_to(qg, LEFT)
        c.run(FadeIn(tag), rt=0.4)
        c.until("what does the hamster eat")
        c.run(Write(qg), rt=1.0)

        c.until("It said")
        reply, _ = word_lines(MEMORY, 34, 30)
        bubble = RoundedRectangle(corner_radius=0.25, width=6.9, height=reply.height + 0.6, color=INK,
                                  stroke_width=4, fill_color=WHITE, fill_opacity=1)
        bubble.move_to([2.75, 0.3, 0])
        reply.move_to(bubble)
        tail = Polygon(bubble.get_left() + UP * 0.2, bubble.get_left() + DOWN * 0.25,
                       bubble.get_left() + LEFT * 0.5 + DOWN * 0.45, color=INK, stroke_width=4,
                       fill_color=WHITE, fill_opacity=1)
        c.run(FadeIn(tail), FadeIn(bubble), rt=0.4)
        c.run(LaggedStart(*[FadeIn(row, shift=RIGHT * 0.1) for row in reply], lag_ratio=0.5), rt=2.6)

        c.until("Fine for most hamsters")
        ok = Text("fine for most hamsters", color=SEC, font_size=28).next_to(bubble, DOWN, buff=0.25).align_to(bubble, LEFT)
        c.run(FadeIn(ok, shift=UP * 0.1), rt=0.5)

        c.until("But I meant")
        ham = hamster(0.85).move_to([-0.6, -2.6, 0])
        ours = Text("our class hamster?", color=INK, font_size=36, weight="BOLD").next_to(ham, RIGHT, buff=0.4)
        c.run(FadeIn(ham, shift=UP * 0.2), Write(ours), rt=0.9)

        c.until("It answered from memory anyway")
        stamp = Text("from memory", color=TERRACOTTA, font_size=40, weight="BOLD")
        sbox = SurroundingRectangle(stamp, color=TERRACOTTA, stroke_width=5, buff=0.15, corner_radius=0.08)
        st = VGroup(sbox, stamp).rotate(4 * DEGREES).move_to(bubble.get_corner(DR) + LEFT * 1.6 + DOWN * 0.5)
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.pad()


# ── B04 — OUTPUT, cycle 1 ─────────────────────────────────────────────────────

def build_shelf_scene(c, run, fname):
    """Shared opening for B04/B07: tag, question, four pages on the shelf."""
    c.s.add(toy_tag(fname))
    qg, qwords = question_card(size=40)
    line, cards, toks = shelf(run)
    return qg, qwords, line, cards, toks


class B04_WrongPage(Scene):
    """OUTPUT, cycle 1 — raw word counts: the bus page wins on 'the' ×4 → 'I don't know.'"""

    def construct(self):
        c = Clock(self, "B04")
        qg, qwords, line, cards, toks = build_shelf_scene(c, V1, "rag_v1.out")
        c.run(FadeIn(qg), Create(line), LaggedStart(*[FadeIn(k, shift=DOWN * 0.2) for k in cards],
                                                     lag_ratio=0.1), rt=0.8)
        # count: every match lights up, then its blocks appear
        lit = [[m for m, w in t if w in Q_ALL] for t in toks]
        blocks = VGroup(*[score_blocks(s, x) for x, (s, _) in zip(PAGE_XS, V1)])
        c.run(*[m.animate.set_color(TERRACOTTA) for page in lit for m in page],
              *[w.animate.set_color(TERRACOTTA) for w in qwords], rt=0.5)
        c.run(LaggedStart(*[FadeIn(b, shift=UP * 0.15) for b in blocks], lag_ratio=0.15), rt=0.8)

        win = max(range(4), key=lambda i: V1[i][0])
        c.until("The bus page wins")
        ring = SurroundingRectangle(cards[win][0], color=TERRACOTTA, stroke_width=8, buff=0.06, corner_radius=0.2)
        c.run(Create(ring), *[cards[i].animate.set_opacity(0.35) for i in range(4) if i != win],
              *[blocks[i].animate.set_opacity(0.35) for i in range(4) if i != win], rt=0.7)

        c.until("It has the word")
        thes = [m for m, w in toks[win] if w == "the"]
        c.run(*[Indicate(m, color=TERRACOTTA, scale_factor=1.5) for m in thes], rt=1.0)
        n_the = Text(f'"the" × {len(thes)}', font=MONO, color=TERRACOTTA, font_size=34, weight="BOLD")
        n_the.next_to(blocks[win], DOWN, buff=0.25)
        c.run(FadeIn(n_the, shift=UP * 0.1), rt=0.4)

        c.until("So the AI reads")
        rule = VGroup(Text("rag.py  RULE", font=MONO, color=SEC, font_size=22, weight="BOLD"),
                      *[Text(l, font=MONO, color=SEC, font_size=22) for l in wrap(rag.RULE, 22)]
                      ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([1.6, -2.7, 0])
        c.run(FadeIn(rule), rt=0.5)
        c.until("says")
        ans = answer_box(V1_ANS, x=-3.4)
        c.run(FadeIn(ans, shift=UP * 0.15), rt=0.6)

        c.until("But it's the wrong page")
        wrong = Text("wrong page", color=TERRACOTTA, font_size=40, weight="BOLD")
        wb = SurroundingRectangle(wrong, color=TERRACOTTA, stroke_width=5, buff=0.12, corner_radius=0.08)
        st = VGroup(wb, wrong).rotate(-5 * DEGREES).move_to(cards[win].get_top() + UP * 0.32)
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.pad()


def wrap(text, n):
    out, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    out.append(cur)
    return out


# ── B07 — OUTPUT, cycle 2 ─────────────────────────────────────────────────────

class B07_RightPage(Scene):
    """OUTPUT, cycle 2 — skip the little words: 1/0/2/0, the hamster page wins."""

    def construct(self):
        c = Clock(self, "B07")
        qg, qwords, line, cards, toks = build_shelf_scene(c, V2, "rag_v2.out")
        # open on the v1 state, so the change is visible
        lit1 = [[m for m, w in t if w in Q_ALL] for t in toks]
        for page in lit1:
            for m in page:
                m.set_color(TERRACOTTA)
        for w in qwords:
            w.set_color(TERRACOTTA)
        old = VGroup(*[score_blocks(s, x) for x, (s, _) in zip(PAGE_XS, V1)])
        c.run(FadeIn(qg), Create(line), FadeIn(cards), FadeIn(old), rt=0.7)

        c.until("Count again")
        qtoks = [(w, norm(t)) for w, t in zip(qwords, Q.split())]
        little_q = [w for w, n in qtoks if n not in Q_BIG]
        little_p = [m for t in toks for m, w in t if w in Q_ALL and w not in Q_BIG]
        new = VGroup(*[score_blocks(s, x) for x, (s, _) in zip(PAGE_XS, V2)])
        c.run(*[w.animate.set_color(RULE_C) for w in little_q],
              *[m.animate.set_fill(INK, opacity=0.45) for m in little_p], rt=0.7)
        c.run(*[ReplacementTransform(o, n) for o, n in zip(old, new)], rt=0.8)

        bus = max(range(4), key=lambda i: V1[i][0])
        win = max(range(4), key=lambda i: V2[i][0])
        c.until("The bus page drops")
        c.run(Indicate(new[bus], color=SEC), cards[bus].animate.set_opacity(0.35), rt=0.7)

        c.until("The hamster page wins")
        ring = SurroundingRectangle(cards[win][0], color=TERRACOTTA, stroke_width=8, buff=0.06, corner_radius=0.2)
        c.run(Create(ring), *[cards[i].animate.set_opacity(0.35) for i in range(4) if i not in (win,)],
              *[new[i].animate.set_opacity(0.35) for i in range(4) if i != win], rt=0.7)
        c.run(*[Indicate(m, color=TERRACOTTA, scale_factor=1.4) for m, w in toks[win] if w in Q_BIG], rt=0.7)

        c.until("The AI reads it")
        ans = answer_box(V2_ANS, x=-2.6)
        c.run(FadeIn(ans, shift=UP * 0.15), rt=0.6)

        c.until("That's our hamster")
        ham = hamster(0.7).next_to(ans, RIGHT, buff=0.6)
        tick = Text("our hamster", color=TERRACOTTA, font_size=34, weight="BOLD").next_to(ham, RIGHT, buff=0.3)
        c.run(FadeIn(ham, shift=UP * 0.15), Write(tick), rt=0.6)
        c.pad()


# ── B08 — PROOF ───────────────────────────────────────────────────────────────

class B08_SwapPage(Scene):
    """PROOF — change one page to 'peas'; same question; the answer follows the page."""

    def construct(self):
        c = Clock(self, "B08")
        self.add(toy_tag("swap.out"))
        old_p = V2[2][1]; new_p = SW[2][1]
        card, toks = page_card(old_p, x=-3.3, y=0.2, w=5.8, h=3.4, size=44, max_chars=24)
        card[1].next_to(card[0].get_top(), DOWN, buff=0.5).align_to(card[0], LEFT).shift(RIGHT * 0.35)
        lab = Text("page 3", font=MONO, color=SEC, font_size=28).next_to(card, UP, buff=0.25).align_to(card, LEFT)
        BW = Text(V2_ANS, font_size=40, weight="BOLD").width + 0.9
        before = answer_box(V2_ANS, x=2.95, y=1.15, size=40, w=BW)
        before[0].become(Text("before", font=MONO, color=SEC, font_size=24).next_to(before[1], UP, buff=0.15).align_to(before[1], LEFT))
        c.run(FadeIn(card), FadeIn(lab), FadeIn(before), rt=0.7)

        c.until("I changed one page")
        keep = len(new_p.split()) - 1                # shared prefix: "Our hamster likes to eat"
        gone = [m for m, _ in toks[keep:]]
        strikes = VGroup(*[Line(m.get_left(), m.get_right(), color=TERRACOTTA, stroke_width=7) for m in gone])
        c.run(Create(strikes), *[m.animate.set_opacity(0.35) for m in gone], rt=0.8)
        peas = Text(new_p.split()[-1], color=TERRACOTTA, font_size=56, weight="BOLD")
        peas.next_to(card[1], DOWN, buff=0.4).align_to(card[1], LEFT)
        c.run(Write(peas), rt=0.7)

        c.until("Same question")
        qg, _ = question_card(size=40)
        c.run(FadeIn(qg, shift=DOWN * 0.1), rt=0.5)

        c.until("Now it says")
        after = answer_box(SW_ANS, x=2.95, y=-0.75, size=64, color=TERRACOTTA, w=BW)
        after[0].become(Text("after", font=MONO, color=SEC, font_size=24).next_to(after[1], UP, buff=0.15).align_to(after[1], LEFT))
        c.run(before.animate.set_opacity(0.35), FadeIn(after, shift=UP * 0.15), rt=0.7)

        c.until("The answer came from")
        cap = Text("the answer follows the page", color=INK, font_size=44, weight="BOLD").move_to([-0.6, -2.6, 0])
        ul = Line(cap.get_corner(DL) + DOWN * 0.12, cap.get_corner(DR) + DOWN * 0.12, color=TERRACOTTA, stroke_width=6)
        c.run(Write(cap), Create(ul), rt=0.9)
        c.pad()


# ── B09 — SUMMARY ─────────────────────────────────────────────────────────────

class B09_FindAddAnswer(Scene):
    """SUMMARY — RAG = find · add · answer; wrong page → wrong answer."""

    def construct(self):
        c = Clock(self, "B09")
        title = Text("RAG", color=INK, font_size=72, weight="BOLD").move_to([0, 3.0, 0])
        c.run(Write(title), rt=0.7)

        XS = [-4.3, 0.0, 4.3]
        big = ["Retrieval", "Augmented", "Generation"]
        small = ["find", "add", "answer"]
        cues = ["Find the right pages", "Add them to the question", "Then answer from those pages"]
        c.until("It stands for")
        heads = VGroup(*[Text(b, color=SEC, font_size=40, weight="BOLD").move_to([x, 2.05, 0])
                         for x, b in zip(XS, big)])
        for h in heads[1:]:
            h.align_to(heads[0], UP)                 # "Augmented" has a descender
        c.run(LaggedStart(*[FadeIn(h, shift=DOWN * 0.1) for h in heads], lag_ratio=0.25), rt=1.0)

        # icons
        def mini_page(text="", w=1.1, h=1.4):
            r = RoundedRectangle(corner_radius=0.1, width=w, height=h, color=INK, stroke_width=4,
                                 fill_color=WHITE, fill_opacity=1)
            lines = VGroup(*[Line(LEFT * w * 0.3, RIGHT * w * 0.3, color=RULE_C, stroke_width=5)
                             for _ in range(4)]).arrange(DOWN, buff=h * 0.13).move_to(r)
            return VGroup(r, lines)

        find_icon = VGroup(*[mini_page() for _ in range(4)]).arrange(RIGHT, buff=0.12)
        find_icon[2][0].set_stroke(TERRACOTTA, 6)
        find_icon.scale_to_fit_width(3.9).move_to([XS[0], -0.3, 0])
        add_icon = VGroup(mini_page(), Text("+", color=INK, font_size=60, weight="BOLD"),
                          RoundedRectangle(corner_radius=0.1, width=1.1, height=0.7, color=TERRACOTTA,
                                           stroke_width=5).add(Text("Q", font=MONO, color=TERRACOTTA, font_size=36, weight="BOLD"))
                          ).arrange(RIGHT, buff=0.2).move_to([XS[1], -0.3, 0])
        add_note = itext("an open-book test", 28, SEC).next_to(add_icon, DOWN, buff=0.3)
        bub = RoundedRectangle(corner_radius=0.3, width=2.6, height=1.2, color=INK, stroke_width=4,
                               fill_color=WHITE, fill_opacity=1)
        bub_t = Text("from the page", color=INK, font_size=28, weight="BOLD").move_to(bub)
        ans_icon = VGroup(bub, bub_t).move_to([XS[2], -0.3, 0])
        icons = [find_icon, add_icon, ans_icon]

        for i in range(3):
            c.until(cues[i])
            g = Text(small[i], color=TERRACOTTA, font_size=52, weight="BOLD").move_to([XS[i], 1.25, 0])
            g.align_to([0, 1.0, 0], DOWN)                # shared baseline (no descenders)
            anims = [heads[i].animate.set_color(INK), Write(g), FadeIn(icons[i], shift=UP * 0.15)]
            if i == 0:
                anims.append(find_icon[2].animate.shift(UP * 0.25))
            if i == 1:
                anims.append(FadeIn(add_note))
            c.run(*anims, rt=0.8)

        c.until("Real ones search far more pages")
        real = itext("real ones: far more pages, smarter matching", 30, SEC).move_to([0, -1.95, 0])
        c.run(FadeIn(real, shift=UP * 0.1), rt=0.6)

        c.until("And if a page is wrong")
        wp = Text("wrong page", color=INK, font_size=44, weight="BOLD")
        arr = Arrow(LEFT * 0.6, RIGHT * 0.6, color=TERRACOTTA, stroke_width=8, buff=0)
        wa = Text("wrong answer", color=TERRACOTTA, font_size=44, weight="BOLD")
        row = VGroup(wp, arr, wa).arrange(RIGHT, buff=0.35).move_to([-0.9, -2.75, 0])
        c.run(FadeIn(wp), GrowArrow(arr), FadeIn(wa), real.animate.set_opacity(0.5), rt=0.8)

        c.until("So keep your shelf right")
        keep = Text("keep your shelf right.", color=INK, font_size=44, weight="BOLD").move_to(row)
        c.run(FadeOut(row, shift=UP * 0.2), FadeIn(keep, shift=UP * 0.2), rt=0.7)
        c.pad()
