"""scenes.py — Manim scenes for why-two-ai-chats-never-give-the-same-answer-twice (cli-explainer).
7 Manim beats (B01, B04, B07, B08, B11, B12, B13); the other 9 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent marks the
road not taken / the less likely pick (the comma runs, "Yes", the 35 flips).
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every sentence, percentage and tally on screen is read at render time from the real
outputs in `py/*.out` (llama3.2 via Ollama; see FACTCHECK.md), with asserts. The temperature bars
in B08 are `reshape.out` — computed from the model's real odds, and labelled as computed.

Every scene carries the "Supriya" corner handle (PM requirement 4 / LOGO LAW).

TIMING: DUR is read from beat_sheet.json — `actual_duration_s` once audio exists,
`estimated_duration_s` before. Narration cues are placed by the cue phrase's word
position in that beat's narration_text, scaled to DUR, so regenerated audio
re-times the scenes without hand edits. Never hand-trim an mp4.
"""
from manim import *
from pathlib import Path
import ast
import json
import numpy as np
import re

# run.sh's Gate A/W pre-flights execute an ISOLATED COPY of scenes.py in a temp dir,
# so fall back to the reel's real location for those.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-12-21-why-two-ai-chats-never-give-the-same-answer-twice")
HERE = Path(__file__).resolve().parent
if not (HERE / "py").is_dir():
    HERE = _REEL
CREAM = "#FAF9F5"; INK = "#3D3929"; TERRACOTTA = "#D97757"
SEC = "#6B6357"; RULE_C = "#D9D4C7"; PALE = "#E8E3D6"
PALE_TXT = "#857D70"   # dimmed text, still >3:1 on cream
MONO = "PT Mono"

# ── data: the real outputs ────────────────────────────────────────────────────


def out_text(rel):
    return (HERE / rel).read_text().strip()


def runs(rel):
    """runs.py / runs_t0.py output → (list of 10 answers, distinct count)."""
    s = out_text(rel)
    ans = re.findall(r"^run +\d+: (.+)$", s, re.M)
    n = int(re.search(r"distinct answers: (\d+) of 10", s).group(1))
    assert len(ans) == 10 and len(set(ans)) == n
    return ans, n


_TOK = re.compile(r"""('(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*") (\d+\.\d)%""")


def odds_row(line):
    """"'tok' 48.9%  ',' 45.6%" → [(' tok', 48.9), …] (tokens are Python reprs)."""
    return [(ast.literal_eval(t), float(p)) for t, p in _TOK.findall(line)]


def peek(rel):
    return [odds_row(l) for l in out_text(rel).splitlines()]


QUESTION = "Write one sentence about the ocean."
OCEAN, OCEAN_N = runs("py/ocean_default.out")
OCEAN_T0, OCEAN_T0_N = runs("py/ocean_t0.out")
CAN, CAN_N = runs("py/canberra_default.out")
HOT, HOT_N = runs("py/hotdog_default.out")
assert OCEAN_N == 10 and OCEAN_T0_N == 1 and CAN_N == 1 and HOT_N == 10
IS_RUNS = [i for i, a in enumerate(OCEAN) if a.startswith("The ocean is")]
COMMA_RUNS = [i for i, a in enumerate(OCEAN) if a.startswith("The ocean,")]
assert len(IS_RUNS) == 7 and len(COMMA_RUNS) == 3

P_OCEAN = peek("py/peek_ocean.out")
FORK = P_OCEAN[2]                       # the third word
assert [t for t, _ in FORK] == [" is", ",", " covers"] and FORK[0][1] == 48.9 and FORK[1][1] == 45.6
W1, W2 = P_OCEAN[0][0], P_OCEAN[1][0]   # ('The', 100.0), (' ocean', 97.4)

P_CAN = peek("py/peek_canberra.out")
CANBERRA = next(r for r in P_CAN if r[0][0] == " Canberra")
assert CANBERRA[0][1] == 100.0

HOT_Q = "Is a hot dog a sandwich? Answer yes or no, then give one reason."
HOT_YES = [i for i, a in enumerate(HOT) if a.startswith("Yes")]
assert HOT_YES == [4]                   # run 5

_rs = out_text("py/reshape.out")
RESHAPE = {float(m.group(1)): odds_row(m.group(2)) for m in re.finditer(r"^T=([\d.]+): (.+)$", _rs, re.M)}
RAW = odds_row(re.search(r"^raw: +(.+)$", _rs, re.M).group(1))
assert RAW[0] == ("No", 82.6) and RAW[1] == ("Yes", 17.4)
assert RESHAPE[0.8][0] == ("No", 87.5) and RESHAPE[0.8][1] == ("Yes", 12.5)
P_HOT_FIRST = peek("py/peek_hotdog.out")[0]
assert P_HOT_FIRST[:2] == RAW[:2]    # peek.py and reshape.py saw the same odds

_ct = out_text("py/count.out")
COUNT_T0 = ast.literal_eval(re.search(r"temperature 0: (\{.+\})", _ct).group(1))
COUNT_DEF = ast.literal_eval(re.search(r"default: (\{.+\})", _ct).group(1))
assert COUNT_T0 == {"No": 300} and COUNT_DEF == {"Yes": 35, "No": 265}
N_COUNT = sum(COUNT_DEF.values())

S4_SRC = "Thinking Machines Lab · Defeating Nondeterminism in LLM Inference (2025)"
S2_SRC = "Jurafsky & Martin · Speech and Language Processing, §7.6"


def words(s, n):
    w = s.split()
    return " ".join(w[:n]) + (" …" if len(w) > n else "")


def shown(tok):
    """How a token is written on screen: quotes make the leading space / comma visible."""
    return "“" + tok.strip() + "”" if tok.strip() else "“ ”"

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
    by regex on the class line — and each opens with `c = Clock(self, "B0X")`."""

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

_REAL_MANIM = getattr(Text, "__module__", "").startswith("manim.mobject")


def stext(s, size, color=SEC, **kw):
    """Small upright Text built at 3× and scaled down (Pango mis-spaces small Text at 4K).
    Gate A's stand-in Manim has a no-op scale(), so it gets the true size directly."""
    if not _REAL_MANIM:
        return Text(s, color=color, font_size=size, **kw)
    return Text(s, color=color, font_size=size * 3, **kw).scale(1 / 3)


def itext(s, size, color=SEC):
    """Italic Text built at 3× and scaled down (same Pango issue, italics worst)."""
    if not _REAL_MANIM:
        return Text(s, color=color, font_size=size, slant="ITALIC")
    return Text(s, color=color, font_size=size * 3, slant="ITALIC").scale(1 / 3)


def mono(s, size, color=INK, weight="NORMAL"):
    return stext(s, size, color, font=MONO, weight=weight)


def fit(m, maxw):
    if _REAL_MANIM and m.width > maxw:
        m.scale_to_fit_width(maxw)
    return m


def stamp(word, size=36, angle=5, color=TERRACOTTA):
    t = Text(word, color=color, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=color, stroke_width=5, buff=0.13, corner_radius=0.08)
    return VGroup(b, t).rotate(angle * DEGREES)


def chip(s, size=20):
    t = stext(s, size, TERRACOTTA, font=MONO, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=3, buff=0.1, corner_radius=0.06)
    return VGroup(b, t)


def quote(q, src, size=20):
    """A verbatim source line with its source chip underneath."""
    return VGroup(itext(q, size, INK), chip(src, size - 2)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)


def receipt(fname, label):
    f = stext(fname, 24, SEC, font=MONO)
    return VGroup(f, chip(label)).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.9)


def card(m, color=RULE_C, pad=0.28):
    fr = RoundedRectangle(width=m.width + 2 * pad, height=m.height + 2 * pad, corner_radius=0.1,
                          stroke_color=color, stroke_width=3).move_to(m)
    return VGroup(fr, m)


LX = -6.0   # left text edge


def left(m, y, x=LX):
    """Place m with its left edge at x and its centre at height y."""
    return m.move_to([0, y, 0]).align_to([x, 0, 0], LEFT)


def mark(ok, size=34):
    return Text("✓" if ok else "✗", color=INK if ok else TERRACOTTA, font_size=size, weight="BOLD")


def usd(x):
    return f"${x:,.2f}"


def tally_badge(n, of=10, ok=True, size=60):
    big = Text(f"{n} of {of}", color=INK if ok else TERRACOTTA, font_size=size, weight="BOLD")
    small = stext("runs right", 26, SEC, weight="BOLD")
    return VGroup(big, small).arrange(DOWN, buff=0.12)



# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────


def chat_window(title, reply, x, width=4.9):
    head = stext(title, 22, SEC, weight="BOLD")
    q = card(stext(QUESTION, 22, INK, weight="BOLD"), RULE_C, 0.14)
    body = VGroup(*[stext(l, 28, INK) for l in wrap_words(reply, 30)]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    g = VGroup(head, q, body).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    q.align_to(g, RIGHT)
    frame = RoundedRectangle(width=max(width, g.width + 0.5), height=g.height + 0.6, corner_radius=0.16,
                             stroke_color=RULE_C, stroke_width=3).move_to(g)
    g.shift(RIGHT * (frame.get_left()[0] + 0.3 - g.get_left()[0]))
    return VGroup(frame, g).move_to([x, 0.55, 0]), q, body


def wrap_words(text, n):
    out, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    out.append(cur)
    return out


def die(size=1.2, pips=5, color=INK):
    sq = RoundedRectangle(width=size, height=size, corner_radius=size * 0.18, stroke_color=color, stroke_width=5)
    d = size * 0.27
    spots = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)],
             4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)],
             6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}[pips]
    return VGroup(sq, *[Dot([a * d, b * d, 0], radius=size * 0.07, color=color) for a, b in spots])


class B01_Problem(Scene):
    """PROBLEM — the same question twice, two different answers. Broken? No: dice, on purpose."""

    def construct(self):
        c = Clock(self, "B01")
        a, qa, ba = chat_window("chat 1", words(OCEAN[IS_RUNS[0]], 16), -3.2)
        b, qb, bb = chat_window("chat 2", words(OCEAN[COMMA_RUNS[0]], 16), 3.2)
        c.run(FadeIn(a[0]), FadeIn(a[1][0]), FadeIn(qa), rt=0.5)
        c.run(AddTextLetterByLetter(ba[0]), *[FadeIn(l) for l in ba[1:]], rt=1.2)
        c.until("then ask again")
        c.run(FadeIn(b[0]), FadeIn(b[1][0]), FadeIn(qb), rt=0.5)
        c.run(AddTextLetterByLetter(bb[0]), *[FadeIn(l) for l in bb[1:]], rt=1.2)
        neq = Text("≠", color=TERRACOTTA, font_size=64, weight="BOLD").move_to([0, 0.55, 0])
        c.until("A different answer")
        c.run(FadeIn(neq, scale=1.4), rt=0.4)
        s1 = stamp("broken?", 30, -5, SEC).move_to([-3.3, -2.55, 0])
        s2 = stamp("making things up?", 30, 4, SEC).move_to([1.0, -2.55, 0])
        c.until("Is it broken")
        c.run(FadeIn(s1, scale=1.1), rt=0.3)
        c.until("Making things up")
        c.run(FadeIn(s2, scale=1.1), rt=0.3)
        nei = stamp("neither", 30, 3, INK).move_to([-1.15, -2.55, 0])
        c.until("Neither")
        c.run(s1.animate.set_opacity(0.25), s2.animate.set_opacity(0.25), rt=0.3)
        c.run(FadeOut(s1), FadeOut(s2), FadeIn(nei, scale=1.1), rt=0.3)
        d = die(1.1, 5).move_to([3.0, -2.45, 0])
        c.until("It's rolling dice")
        self.add(d)
        c.run(Rotate(d, angle=2 * TAU), rt=1.0)
        lab = stamp("on purpose", 32, -4).next_to(d, LEFT, buff=0.35)
        c.until("on purpose")
        c.run(FadeOut(nei), FadeIn(lab, scale=1.1), rt=0.4)
        c.pad()


# ── B04 — OUTPUT, cycle 1: ten runs, ten sentences ────────────────────────────


class B04_TenSentences(Scene):
    """OUTPUT, cycle 1 — the ten real sentences at default settings; two families of openings."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("py/ocean_default.out", "DEFAULT SETTINGS · 10 RUNS"))
        rows = VGroup()
        for i, a in enumerate(OCEAN):
            head = "The ocean," if i in COMMA_RUNS else "The ocean is"
            rest = words(a[len(head):].strip(), 9)
            r = VGroup(mono(f"run {i + 1:2}", 22, SEC, "BOLD"),
                       stext(head, 28, INK, weight="BOLD"),
                       stext(rest, 28, INK)).arrange(RIGHT, buff=0.22)
            rows.add(r)
        rows.arrange(DOWN, buff=0.17, aligned_edge=LEFT)
        fit(rows, 8.6)
        left(rows, -0.2)
        c.run(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.12), rt=2.0)
        badge = VGroup(Text(f"{OCEAN_N} of 10", color=TERRACOTTA, font_size=64, weight="BOLD"),
                       stext("different", 28, SEC, weight="BOLD")).arrange(DOWN, buff=0.1).move_to([4.75, 1.3, 0])
        c.run(FadeIn(badge, scale=1.1), rt=0.4)
        c.until("Most start")
        hl_is = [SurroundingRectangle(rows[i][1], color=INK, stroke_width=3, buff=0.06) for i in IS_RUNS]
        c.run(*[Create(h) for h in hl_is], rt=0.5)
        t_is = stext(f"{len(IS_RUNS)} × “The ocean is”", 28, INK, weight="BOLD").move_to([4.75, -0.2, 0])
        c.run(FadeIn(t_is), rt=0.3)
        c.until("A few start")
        hl_c = [SurroundingRectangle(rows[i][1], color=TERRACOTTA, stroke_width=3, buff=0.06) for i in COMMA_RUNS]
        c.run(*[Create(h) for h in hl_c], *[rows[i][1].animate.set_color(TERRACOTTA) for i in COMMA_RUNS], rt=0.5)
        t_c = stext(f"{len(COMMA_RUNS)} × “The ocean,”", 28, TERRACOTTA, weight="BOLD").move_to([4.75, -0.85, 0])
        c.run(FadeIn(t_c), rt=0.3)
        why = Text("why?", color=INK, font_size=60, weight="BOLD").move_to([4.75, -2.0, 0])
        c.until("Why")
        c.run(FadeIn(why, scale=1.2), rt=0.3)
        c.pad()


# ── B07 — OUTPUT, the check: the real fork ────────────────────────────────────


def hbars(rows, y0, maxw=6.0, h=0.62, gap=0.32, x0=-3.0, colors=None, size=40):
    """Horizontal odds bars: label | bar | percent. Returns (group, bars list)."""
    g = VGroup(); bars = []
    for k, (tok, p) in enumerate(rows):
        y = y0 - k * (h + gap)
        col = (colors or [INK, TERRACOTTA, SEC])[k]
        lab = mono(shown(tok), size, col, "BOLD")
        lab.move_to([x0 - 0.3, y, 0]).align_to([x0 - 0.3, 0, 0], RIGHT)
        bar = Rectangle(width=max(0.02, maxw * p / 100), height=h, fill_color=col, fill_opacity=0.9,
                        stroke_width=0).move_to([x0, y, 0]).align_to([x0, 0, 0], LEFT)
        pct = stext(f"{p:.1f}%", size - 6, col, weight="BOLD").next_to(bar, RIGHT, buff=0.2)
        g.add(VGroup(lab, bar, pct)); bars.append(bar)
    return g, bars


class B07_TheFork(Scene):
    """The real odds, word by word; the near coin-flip at word 3; a weighted pick; two roads, 7 and 3."""

    def construct(self):
        c = Clock(self, "B07")
        self.add(receipt("py/peek_ocean.out", "THE MODEL'S REAL ODDS"))
        w1 = VGroup(Text(W1[0].strip(), color=INK, font_size=60, weight="BOLD"), stext(f"{W1[1]:.1f}%", 22, SEC, weight="BOLD")
                    ).arrange(DOWN, buff=0.1)
        w2 = VGroup(Text(W2[0].strip(), color=INK, font_size=60, weight="BOLD"), stext(f"{W2[1]:.1f}%", 22, SEC, weight="BOLD")
                    ).arrange(DOWN, buff=0.1)
        blank = VGroup(Text("___", color=TERRACOTTA, font_size=60, weight="BOLD"), stext("word 3", 22, TERRACOTTA, weight="BOLD")
                       ).arrange(DOWN, buff=0.1)
        sent = VGroup(w1, w2, blank).arrange(RIGHT, buff=0.45, aligned_edge=DOWN)
        left(sent, 1.75)
        c.run(FadeIn(w1), rt=0.3)
        c.run(FadeIn(w2), rt=0.3)
        c.run(FadeIn(blank), rt=0.3)
        g, bars = hbars(FORK, 0.55, maxw=6.0, h=0.56, gap=0.26, x0=-2.6)
        for row in g:
            row[1].save_state(); row[1].stretch_to_fit_width(0.02).align_to([-2.6, 0, 0], LEFT)
        c.until("Here's the third word")
        c.run(*[FadeIn(r[0]) for r in g], rt=0.3)
        c.run(*[Restore(r[1]) for r in g], *[FadeIn(r[2]) for r in g], rt=1.0)
        flip = stamp("nearly a coin flip", 30, -4).move_to([4.45, 1.75, 0])
        c.until("Nearly a coin flip")
        c.run(FadeIn(flip, scale=1.1), rt=0.4)

        idea = VGroup(stext("no finished answer stored:", 26, SEC, weight="BOLD"),
                      stext("odds at every word → one picked at random, weighted by the odds", 26, INK, weight="BOLD")
                      ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        left(idea, -2.55)
        c.until("A model doesn't look up")
        c.run(FadeIn(idea[0]), rt=0.4)
        c.until("At every word")
        c.run(FadeIn(idea[1]), rt=0.5)
        # a weighted pick: a pointer that sweeps the bars and settles on the winner of this run
        ptr = Triangle(color=INK, fill_opacity=1).scale(0.16).rotate(PI / 2)
        ys = [r[1].get_center()[1] for r in g]
        ptr.move_to([max(r[2].get_right()[0] for r in g) + 0.45, ys[0], 0])
        c.until("one is picked at random")
        c.run(FadeIn(ptr), rt=0.2)
        for y in [ys[1], ys[0], ys[2], ys[1], ys[0]]:
            c.run(ptr.animate.move_to([ptr.get_center()[0], y, 0]), rt=0.22)
        c.run(Indicate(g[0], color=INK, scale_factor=1.05), rt=0.5)
        chip_wp = chip("strictly: word pieces (“tokens”)", 18).move_to([3.6, -1.6, 0])
        c.until("Strictly, word pieces")
        c.run(FadeIn(chip_wp), rt=0.4)

        # two roads
        c.until("One different pick here")
        c.run(FadeOut(flip), FadeOut(idea), FadeOut(ptr), FadeOut(chip_wp), FadeOut(g), rt=0.4)
        road_is = VGroup(stext("“The ocean is a vast and …”", 30, INK, weight="BOLD"),
                         stext(f"{len(IS_RUNS)} of my 10 runs", 24, SEC, weight="BOLD")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        road_c = VGroup(stext("“The ocean, covering over 70% of …”", 30, TERRACOTTA, weight="BOLD"),
                        stext(f"{len(COMMA_RUNS)} of my 10 runs", 24, SEC, weight="BOLD")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        road_is.move_to([1.6, 0.55, 0]).align_to([-0.6, 0, 0], LEFT)
        road_c.move_to([1.6, -1.35, 0]).align_to([-0.6, 0, 0], LEFT)
        origin = blank.get_bottom() + DOWN * 0.15
        a1 = Arrow(origin, road_is.get_left(), color=INK, stroke_width=6, buff=0.15)
        a2 = Arrow(origin, road_c.get_left(), color=TERRACOTTA, stroke_width=6, buff=0.15)
        c.run(GrowArrow(a1), GrowArrow(a2), rt=0.6)
        c.until("seven runs went")
        c.run(FadeIn(road_is, shift=RIGHT * 0.2), rt=0.4)
        c.until("three went comma")
        c.run(FadeIn(road_c, shift=RIGHT * 0.2), rt=0.4)
        c.pad()


# ── B08 — TEMPERATURE ─────────────────────────────────────────────────────────


def vbars(no, yes, base=-2.3, maxh=2.5, x_no=-3.3, x_yes=-1.2, w=1.35):
    bn = Rectangle(width=w, height=max(0.02, maxh * no / 100), fill_color=INK, fill_opacity=0.9, stroke_width=0)
    by = Rectangle(width=w, height=max(0.02, maxh * yes / 100), fill_color=TERRACOTTA, fill_opacity=0.9, stroke_width=0)
    bn.move_to([x_no, base, 0], aligned_edge=DOWN); by.move_to([x_yes, base, 0], aligned_edge=DOWN)
    pn = Text(f"{no:.1f}%", color=INK, font_size=40, weight="BOLD").next_to(bn, UP, buff=0.15)
    py = Text(f"{yes:.1f}%", color=TERRACOTTA, font_size=40, weight="BOLD").next_to(by, UP, buff=0.15)
    return VGroup(bn, by, pn, py)


class B08_Temperature(Scene):
    """The real hot-dog first-word odds, reshaped by the temperature dial (computed, labelled so)."""

    def construct(self):
        c = Clock(self, "B08")
        self.add(receipt("py/reshape.out", "COMPUTED FROM THE REAL ODDS"))
        title = left(Text("temperature", color=INK, font_size=64, weight="BOLD"), 2.05)
        c.run(FadeIn(title), rt=0.5)
        q = left(stext(f"“{HOT_Q}”", 28, INK, weight="BOLD"), 1.3)
        c.until("A yes-or-no question")
        c.run(FadeIn(q), rt=0.5)
        axis = Line([-4.3, -2.3, 0], [-0.2, -2.3, 0], color=SEC, stroke_width=3)
        ln = mono("“No”", 30, INK, "BOLD").move_to([-3.3, -2.7, 0])
        ly = mono("“Yes”", 30, TERRACOTTA, "BOLD").move_to([-1.2, -2.7, 0])
        note = stext("first word of the answer", 20, SEC, weight="BOLD").move_to([-2.25, -3.1, 0])
        bars = vbars(RAW[0][1], RAW[1][1])

        # the dial: a horizontal scale 0 … 2 with a needle
        dx0, dx1, dy = 1.4, 6.0, -0.1
        X = lambda T: dx0 + (T / 2.0) * (dx1 - dx0)
        scale_ = Line([dx0, dy, 0], [dx1, dy, 0], color=SEC, stroke_width=4)
        ticks = VGroup(*[VGroup(Line([X(T), dy - 0.1, 0], [X(T), dy + 0.1, 0], color=SEC, stroke_width=3),
                                mono(f"{T:g}", 22, SEC).move_to([X(T), dy - 0.38, 0])) for T in (0, 0.5, 1, 1.5, 2)])
        dial_lab = stext("the temperature dial", 22, SEC, weight="BOLD").move_to([(dx0 + dx1) / 2, dy - 0.8, 0])
        needle = Triangle(color=TERRACOTTA, fill_opacity=1).scale(0.17).rotate(PI).move_to([X(1.0), dy + 0.3, 0])
        read = stext("1.0 = the model's raw odds", 30, INK, weight="BOLD").move_to([(dx0 + dx1) / 2, dy - 1.4, 0])
        lab = stext("bars computed from the model's real odds", 20, SEC, weight="BOLD").move_to([(dx0 + dx1) / 2 - 0.2, -2.05, 0])
        c.until("The real odds for")
        c.run(Create(axis), FadeIn(ln), FadeIn(ly), FadeIn(note), rt=0.4)
        c.run(GrowFromEdge(bars[0], DOWN), FadeIn(bars[2]), rt=0.6)
        c.until("Yes, seventeen")
        c.run(GrowFromEdge(bars[1], DOWN), FadeIn(bars[3]), rt=0.5)
        c.run(Create(scale_), FadeIn(ticks), FadeIn(dial_lab), FadeIn(needle), FadeIn(read), FadeIn(lab), rt=0.5)

        def go(T, text, rt=0.7, vals=None):
            no, yes = vals if vals else (RESHAPE[T][0][1], next(p for t, p in RESHAPE[T] if t == "Yes"))
            new = vbars(no, yes)
            r = stext(text, 30, INK, weight="BOLD").move_to(read)
            c.run(Transform(bars, new), needle.animate.move_to([X(T), dy + 0.3, 0]), Transform(read, r), rt=rt)

        c.until("Turn the temperature down")
        go(0.5, "0.5: the favorite grows")
        go(0.2, "0.2: almost all “No”")
        c.until("at zero")
        go(0.0, "0: always the top choice", vals=(100.0, 0.0))
        c.until("Turn it up")
        go(1.5, "1.5: the odds flatten")
        go(2.0, "2.0: flatter still")
        c.until("The default here")
        go(0.8, "0.8: the default", rt=0.8)
        tag = stamp("default", 24, -4).next_to(needle, UP, buff=0.12)
        trim = VGroup(stext("the app also trims very unlikely words", 20, SEC), stext("(top-k 40, top-p 0.9)", 20, SEC, font=MONO)
                     ).arrange(DOWN, buff=0.06).move_to([(dx0 + dx1) / 2 - 1.0, -2.6, 0])
        c.run(FadeIn(tag, scale=1.1), FadeIn(trim), rt=0.4)
        c.pad()


# ── B11 — OUTPUT, the revision: temperature 0 ─────────────────────────────────


class B11_SameEveryTime(Scene):
    """Temperature 0: ten runs, one answer — and a rerun is byte-identical."""

    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("py/ocean_t0.out", "TEMPERATURE 0 · 10 RUNS"))
        rows = VGroup(*[VGroup(mono(f"run {i + 1:2}", 22, SEC, "BOLD"), stext(words(a, 11), 28, INK))
                        .arrange(RIGHT, buff=0.22) for i, a in enumerate(OCEAN_T0)]).arrange(DOWN, buff=0.17, aligned_edge=LEFT)
        left(fit(rows, 9.0), -0.35)
        c.run(LaggedStart(*[FadeIn(r, shift=DOWN * 0.15) for r in rows], lag_ratio=0.1), rt=1.6)
        badge = VGroup(Text(f"{OCEAN_T0_N} of 10", color=INK, font_size=64, weight="BOLD"),
                       stext("distinct", 28, SEC, weight="BOLD")).arrange(DOWN, buff=0.1).move_to([4.9, 0.6, 0])
        c.run(FadeIn(badge, scale=1.1), rt=0.4)
        again = VGroup(stext("ran it again →", 26, SEC, weight="BOLD"),
                       stext("identical ✓", 34, INK, weight="BOLD")).arrange(DOWN, buff=0.1).move_to([4.9, -1.0, 0])
        c.until("I ran it again")
        c.run(FadeIn(again[0]), rt=0.3)
        c.until("identical, down to")
        c.run(FadeIn(again[1], scale=1.1), rt=0.4)
        nodice = stamp("no dice roll", 28, -4).move_to([4.9, -2.35, 0])
        c.until("No dice roll")
        c.run(FadeIn(nodice, scale=1.1), rt=0.4)
        c.pad()


# ── B12 — WHICH QUESTIONS WOBBLE ──────────────────────────────────────────────


class B12_WhichWobble(Scene):
    """At the default setting: Canberra (100%) never moves; the hot dog (82.6/17.4) flips 35 in 300."""

    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("py/canberra_*.out · py/count.out", "DEFAULT SETTINGS"))
        div = Line([0.15, 2.35, 0], [0.15, -1.45, 0], color=RULE_C, stroke_width=3)
        # left: Canberra
        lq = left(stext("“What is the capital of Australia?”", 26, INK, weight="BOLD"), 2.0)
        c.until("The capital of Australia")
        c.run(Create(div), FadeIn(lq), rt=0.4)
        cg, _ = hbars(CANBERRA[:2], 1.2, maxw=2.1, h=0.42, gap=0.18, x0=-3.6, colors=[INK, SEC], size=24)
        c.until("Canberra, at a")
        c.run(FadeIn(cg), rt=0.6)
        ten = VGroup(*[stext(words(a, 6), 20, INK) for a in CAN[:3]], stext("…", 20, SEC)
                     ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        lres = VGroup(stext("10 runs → 1 answer", 30, INK, weight="BOLD"), ten).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        left(lres, -0.75)
        c.until("ten identical answers")
        c.run(FadeIn(lres), rt=0.5)
        # right: the hot dog, 300 runs
        rq = left(stext("“Is a hot dog a sandwich?”", 26, INK, weight="BOLD"), 2.0, x=0.55)
        c.until("The hot dog")
        c.run(FadeIn(rq), rt=0.4)
        cols, rows_ = 25, 12
        dots = VGroup()
        for k in range(N_COUNT):
            r, q = divmod(k, cols)
            yes = k >= COUNT_DEF["No"]
            dots.add(Dot([0.75 + q * 0.2, 1.4 - r * 0.2, 0], radius=0.065, color=TERRACOTTA if yes else INK))
        c.until("In three hundred runs")
        c.run(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.004), rt=1.6)
        tally = VGroup(stext(f"{COUNT_DEF['No']} “No”", 28, INK, weight="BOLD"),
                       stext(f"{COUNT_DEF['Yes']} “Yes”", 28, TERRACOTTA, weight="BOLD"),
                       ).arrange(RIGHT, buff=0.3)
        tally = VGroup(tally, stext(f"{100 * COUNT_DEF['Yes'] / N_COUNT:.1f}% “Yes”  (computed from the odds: {RESHAPE[0.8][1][1]:.1f}%)", 20, SEC)
                       ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        left(tally, -1.5, x=0.75)
        c.until("it said yes")
        c.run(FadeIn(tally), rt=0.5)
        msg = VGroup(stext("the dice only matter where the model is unsure", 30, INK, weight="BOLD"),
                     stext("→ and then the answer itself can flip", 30, TERRACOTTA, weight="BOLD")).arrange(RIGHT, buff=0.3)
        left(fit(msg, 12.2), -2.2)
        c.until("The dice only matter")
        c.run(FadeIn(msg[0]), rt=0.5)
        c.until("and then the answer")
        c.run(FadeIn(msg[1]), rt=0.4)
        cav = VGroup(stext("caveat: hosted chatbots can vary even at temperature 0 (server-side, not the dice)", 20, INK, weight="BOLD"),
                     chip(S4_SRC, 16)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        left(fit(cav, 10.2), -2.92)
        c.until("One caveat")
        c.run(FadeIn(cav), rt=0.5)
        c.pad()


# ── B13 — SUMMARY ─────────────────────────────────────────────────────────────


class B13_Summary(Scene):
    """odds at every word → a weighted dice roll → temperature = how loaded. Differences = uncertainty."""

    def construct(self):
        c = Clock(self, "B13")

        def box(t, sub, color=INK):
            g = VGroup(Text(t, color=color, font_size=38, weight="BOLD"), stext(sub, 22, SEC, weight="BOLD")).arrange(DOWN, buff=0.14)
            fr = RoundedRectangle(width=3.6, height=1.9, corner_radius=0.14, stroke_color=color, stroke_width=4).move_to(g)
            return VGroup(fr, g)

        b1 = box("odds", "at every word").move_to([-4.3, 1.0, 0])
        b2 = box("a dice roll", "weighted by the odds").move_to([0, 1.0, 0])
        b3 = box("temperature", "how loaded the dice are", TERRACOTTA).move_to([4.3, 1.0, 0])
        a1 = Arrow(b1.get_right(), b2.get_left(), color=SEC, stroke_width=5, buff=0.1)
        a2 = Arrow(b2.get_right(), b3.get_left(), color=SEC, stroke_width=5, buff=0.1)
        c.until("at every word")
        c.run(FadeIn(b1), rt=0.5)
        c.until("An answer is")
        c.run(GrowArrow(a1), FadeIn(b2), Rotate(die(0.7, 3).move_to([0, -0.6, 0]), angle=TAU), rt=0.8)
        c.until("and temperature sets")
        c.run(GrowArrow(a2), FadeIn(b3), rt=0.6)
        g1 = Text("different answers ≠ a glitch", color=PALE_TXT, font_size=40, weight="BOLD").move_to([0, -1.5, 0])
        g2 = Text("= where the model was unsure", color=TERRACOTTA, font_size=48, weight="BOLD").move_to([0, -2.35, 0])
        c.until("Different answers aren't")
        c.run(FadeIn(g1), rt=0.5)
        c.until("They show where")
        c.run(FadeIn(g2, shift=UP * 0.1), rt=0.5)
        c.pad()
