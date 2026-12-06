"""scenes.py — Manim scenes for why-ai-cant-count-letters (cli-explainer).
8 Manim beats (B01, B04, B05, B06, B09, B10, B11, B12); the other 7 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent marks the
letter being counted (the r's), the model's wrong answers, and every failure stamp.
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every demo number and every token on screen is read at render time from the real
script output in `py/*.out` (strawberry, tokens, count38, letters). Paper facts (quotes, years)
are constants below, each traced in FACTCHECK.md.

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
import re

# The reel folder holds the data (py/) and the timing (beat_sheet.json). run.sh's Gate A/W
# pre-flights execute an ISOLATED COPY of scenes.py in a temp dir, so fall back to the
# reel's real location for those.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-09-why-ai-cant-count-letters")
HERE = Path(__file__).resolve().parent
if not (HERE / "py").is_dir():
    HERE = _REEL
CREAM = "#FAF9F5"; INK = "#3D3929"; TERRACOTTA = "#D97757"
SEC = "#6B6357"; RULE_C = "#D9D4C7"; PALE = "#E8E3D6"
MONO = "PT Mono"

# ── data: the real outputs ────────────────────────────────────────────────────


def out_text(name):
    return (HERE / "py" / name).read_text().strip()


# strawberry.out: Q/A pairs, then Python's count
_sb = out_text("strawberry.out")
QA = re.findall(r"^Q: (.*?)\nA: (.*?)(?=\nQ: |\nPython )", _sb, re.M | re.S)
PY_COUNT = int(re.search(r'count\("r"\): (\d+)', _sb).group(1))
ASK_Q, ASK_A = QA[0]                       # the bare-number question → "2"
BARE_A = QA[2][1]                          # same, no quote marks → "2"
SPELLED = QA[3][1].splitlines()[-1]        # "S-T-R-A-W-B-E-R-R-Y"
assert ASK_A == "2" and BARE_A == "2" and SPELLED == "S-T-R-A-W-B-E-R-R-Y" and PY_COUNT == 3

# tokens.out
_tk = out_text("tokens.out")
VOCAB = int(re.search(r"vocabulary size: (\d+)", _tk).group(1))
ROWS = {ast.literal_eval(k): ast.literal_eval(v)
        for k, v in re.findall(r"^('.*?') (\[.*\])$", _tk, re.M)}
INQ_QUOTED, INQ_BARE = [ast.literal_eval(v) for v in re.findall(r"^in the question: (\[.*\])$", _tk, re.M)]
SPACED_TOKS = ROWS["s t r a w b e r r y"]
CHECK = [(int(a), int(b)) for a, b in re.findall(r"ollama: (\d+) tokenizer: (\d+)", _tk)]
assert [t for t, _ in INQ_QUOTED] == ["str", "aw", "berry"] and len(INQ_BARE) == 1
assert len(SPACED_TOKS) == 10 and all(a == b for a, b in CHECK)

# count38.out
_c38 = out_text("count38.out")
WORDS38 = re.findall(r"^(\w+)\s+(\w) true=(\d+) plain=(\S+) spaced=(\S+) steps=(\S+)$", _c38, re.M)
N38 = int(re.search(r"^words: (\d+)$", _c38, re.M).group(1))
RIGHT38 = {k: int(n) for k, n in re.findall(r"^(plain|spaced|steps) correct: (\d+)/", _c38, re.M)}
SAID2 = int(re.search(r"plain answered 2: (\d+)/", _c38).group(1))
THREE_UP = tuple(int(x) for x in re.search(r"letter 3\+ times: (\d+)/(\d+)", _c38).groups())
HITS2 = sum(1 for w, l, t, p, s, st in WORDS38 if p == t == "2")
SPACED_SB = next(s for w, l, t, p, s, st in WORDS38 if w == "strawberry")
assert len(WORDS38) == N38 == 38 and RIGHT38 == {"plain": 14, "spaced": 5, "steps": 31}
assert SAID2 == 30 and THREE_UP == (1, 18) and HITS2 == 13 and SPACED_SB == "4"

# letters.out: the letter-by-letter answer, then its tokens
_lt_ans, _lt_tok = out_text("letters.out").split("---- chunks of that answer ----\n")
STEP_LINES = re.findall(r"^(\d+)\. (\w)$", _lt_ans, re.M)
STEP_TOTAL = int(re.search(r"Total: (\d+)", _lt_ans).group(1))
LT_TOKS = ast.literal_eval(_lt_tok.strip())
R_ID = next(i for s, i in LT_TOKS if s == " R")
assert "".join(l for _, l in STEP_LINES) == "STRAWBERRY" and STEP_TOTAL == 3
assert sum(1 for s, _ in LT_TOKS if s == " R") == 3

# paper facts (FACTCHECK.md S2, S6, S8, S9, S10)
FU_QUOTE = "models are capable of recognizing the letters but not counting them"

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


def title(s, sub=None):
    t = Text(s, color=INK, font_size=40, weight="BOLD").move_to([0, 2.95, 0])
    if sub is None:
        return VGroup(t)
    return VGroup(t, stext(sub, 22, SEC, font=MONO).next_to(t, DOWN, buff=0.16))


def stamp(word, size=36, angle=5):
    t = Text(word, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=5, buff=0.13, corner_radius=0.08)
    return VGroup(b, t).rotate(angle * DEGREES)


def chip(s, size=20):
    t = stext(s, size, TERRACOTTA, font=MONO, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=3, buff=0.1, corner_radius=0.06)
    return VGroup(b, t)


def receipt(fname, label):
    f = stext(fname, 24, SEC, font=MONO)
    return VGroup(f, chip(label)).arrange(RIGHT, buff=0.3).to_corner(UL, buff=0.9)


def bar(value, vmax, width, color, h=0.42):
    return Rectangle(width=max(0.04, width * value / vmax), height=h, stroke_width=0,
                     fill_color=color, fill_opacity=1)




def word(s, size, color=INK, font=MONO, weight="BOLD"):
    """One word as glyphs (no spaces), so single letters can be lit."""
    return Text(s, color=color, font_size=size, font=font, weight=weight)


def light_rs(t, s, color=TERRACOTTA):
    """The glyphs of every r/R in the word `s` drawn as `t` (no spaces in s)."""
    return VGroup(*[t[i] for i, ch in enumerate(s) if ch in "rR"])


def tile(s, size=40, fill=PALE, color=INK, pad=0.16):
    t = Text(s, color=color, font_size=size, font=MONO, weight="BOLD")
    ref = Text("bdy", font_size=size, font=MONO, weight="BOLD").height
    b = RoundedRectangle(width=max(t.width + 2 * pad, 0.55), height=ref + 2 * pad + 0.1,
                         corner_radius=0.1, stroke_color=INK, stroke_width=3,
                         fill_color=fill, fill_opacity=0)
    t.move_to(b)
    return VGroup(b, t)


def tiles(parts, size=40, buff=0.14):
    return VGroup(*[tile(p.replace(" ", "␣"), size) for p in parts]).arrange(RIGHT, buff=buff)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_SaysTwo(Scene):
    """PROBLEM — the real question and answer (2), the truth (3), and the perfect spelling."""

    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("strawberry.out", "LLAMA3.2 · ON MY LAPTOP · TEMP 0"))
        q1, q2 = ASK_Q.split("?", 1)
        cut = q1.index(" appear")
        q = VGroup(stext(q1[:cut], 26, INK, font=MONO), stext(q1[cut + 1:] + "?", 26, INK, font=MONO),
                   stext(q2.strip(), 26, SEC, font=MONO)
                   ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([0, 1.85, 0]).align_to([-6.0, 0, 0], LEFT)
        c.run(FadeIn(q, shift=RIGHT * 0.1), rt=0.8)

        c.until("It said two")
        lab = Text("llama3.2:", color=SEC, font_size=34, font=MONO).move_to([0, 0.2, 0]).align_to([-6.0, 0, 0], LEFT)
        ans = Text(ASK_A, color=TERRACOTTA, font_size=120, weight="BOLD").next_to(lab, RIGHT, buff=0.35)
        c.run(FadeIn(lab), FadeIn(ans, scale=1.3), rt=0.5)

        c.until("There are three")
        w = word("strawberry", 72).move_to([3.15, 0.55, 0])
        rs = light_rs(w, "strawberry")
        c.run(FadeIn(w), rt=0.4)
        c.run(rs.animate.set_color(TERRACOTTA), rt=0.4)
        true = Text(f"true: {PY_COUNT}", color=INK, font_size=40, weight="BOLD").next_to(w, DOWN, buff=0.3)
        st = stamp("wrong", 34, -5).next_to(ans, RIGHT, buff=0.5)
        c.run(FadeIn(true), FadeIn(st, scale=1.3), rt=0.5)

        c.until("Yet ask it")
        sq = stext(QA[3][0], 26, SEC, font=MONO).move_to([0, -1.65, 0]).align_to([-6.0, 0, 0], LEFT)
        sp = Text(SPELLED, color=INK, font_size=48, font=MONO, weight="BOLD")
        sp.move_to([0, -2.55, 0]).align_to([-6.0, 0, 0], LEFT)
        c.run(FadeIn(sq), rt=0.4)
        c.run(AddTextLetterByLetter(sp), rt=1.2)
        ok = Text("✓ perfect", color=INK, font_size=36, weight="BOLD").next_to(sp, RIGHT, buff=0.4)
        c.run(FadeIn(ok), rt=0.3)
        c.pad()


# ── B04 — OUTPUT, cycle 1: what it sees ───────────────────────────────────────

class B04_WhatItSees(Scene):
    """OUTPUT, cycle 1 — strawberry → str | aw | berry → 496 · 675 · 15717. No r in a number."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("tokens.out", "THE MODEL'S OWN TOKENIZER"))
        w = word("strawberry", 96).move_to([0, 1.9, 0])
        c.run(FadeIn(w), rt=0.5)

        c.until("arrives as three tokens")
        tl = tiles([t for t, _ in INQ_QUOTED], 64, buff=0.6).move_to([0, 0.35, 0])
        arr = Arrow([0, 1.35, 0], [0, 0.95, 0], color=INK, stroke_width=5, buff=0, tip_length=0.2)
        c.run(GrowArrow(arr), rt=0.3)
        c.run(LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in tl], lag_ratio=0.35), rt=1.2)
        lab = stext("3 tokens", 26, SEC).next_to(tl, RIGHT, buff=0.4)
        c.run(FadeIn(lab), rt=0.3)

        c.until("Each one becomes")
        nums = VGroup()
        for t, (_, i) in zip(tl, INQ_QUOTED):
            n = Text(str(i), color=TERRACOTTA, font_size=60, font=MONO, weight="BOLD")
            n.move_to([t.get_x(), tl.get_bottom()[1] - 1.05, 0])
            a = Arrow(t.get_bottom(), n.get_top(), color=INK, stroke_width=4, buff=0.1, tip_length=0.16)
            nums.add(VGroup(a, n))
        c.run(LaggedStart(*[FadeIn(n, shift=DOWN * 0.15) for n in nums], lag_ratio=0.3), rt=1.0)

        c.until("The model never receives")
        box = SurroundingRectangle(VGroup(*[n[1] for n in nums]), color=INK, stroke_width=4,
                                   buff=0.22, corner_radius=0.1)
        bl = stext("all the model receives", 26, INK, weight="BOLD").next_to(box, DOWN, buff=0.15)
        c.run(w.animate.set_opacity(0.25), tl.animate.set_opacity(0.25), Create(box), FadeIn(bl), rt=0.7)

        c.until("There's no r")
        rs = light_rs(w, "strawberry")
        c.run(rs.animate.set_fill(TERRACOTTA, opacity=1), rt=0.4)
        st = stamp("no r to count", 34, -4).next_to(bl, DOWN, buff=0.3)
        c.run(FadeIn(st, scale=1.3), rt=0.4)
        c.pad()


# ── B05 — why chunks ──────────────────────────────────────────────────────────

MERGES = [list("strawberry"),
          ["st", "r", "aw", "be", "r", "r", "y"],
          ["str", "aw", "ber", "ry"],
          ["str", "aw", "berry"]]


class B05_WhyChunks(Scene):
    """Why chunks: merging common neighbours (illustration), the real list size, and the
    two real cuts of the same word — both still answered 2."""

    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("tokens.out", f"VOCABULARY: {VOCAB:,} TOKENS"))
        lab = VGroup(Text("illustration", color=TERRACOTTA, font_size=26, weight="BOLD"),
                     stext("merge the most common neighbours, again and again", 24, SEC),
                     stext("(byte pair encoding · Sennrich et al. 2016)", 20, SEC, font=MONO)
                     ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([0, 2.0, 0]).align_to([-6.0, 0, 0], LEFT)
        rows = [tiles(m, 40, buff=0.12).move_to([1.2, 0.45, 0]).align_to([-6.0, 0, 0], LEFT) for m in MERGES]
        c.run(FadeIn(lab), FadeIn(rows[0]), rt=0.6)
        c.until("so frequent words")
        prev = rows[0]
        for k, r in enumerate(rows[1:], 1):
            for tl, part in zip(r, MERGES[k]):        # outline the pieces this step merged
                if part not in MERGES[k - 1]:
                    tl[0].set_stroke(TERRACOTTA, width=5)
            c.run(FadeOut(prev), rt=0.25)
            c.run(FadeIn(r), rt=0.35)
            prev = r
        cnt = stext(f"{len(MERGES[0])} pieces → {len(MERGES[-1])} tokens", 26, INK, weight="BOLD")
        cnt.next_to(rows[-1], RIGHT, buff=0.5)
        c.until("and text gets shorter")
        c.run(FadeIn(cnt), rt=0.4)

        c.until("Drop the quote marks")
        Y1, Y2 = -0.95, -2.05
        q1 = Text('"strawberry"', color=INK, font_size=34, font=MONO).move_to([0, Y1, 0]).align_to([-6.0, 0, 0], LEFT)
        t1 = tiles([t for t, _ in INQ_QUOTED], 34).next_to(q1, RIGHT, buff=0.45)
        q2 = Text("strawberry", color=INK, font_size=34, font=MONO).move_to([0, Y2, 0]).align_to([-6.0, 0, 0], LEFT)
        t2 = tiles([t for t, _ in INQ_BARE], 34).next_to(q2, RIGHT, buff=0.45).align_to(t1, LEFT)
        n1 = stext("3 tokens", 24, SEC).next_to(t1, RIGHT, buff=0.3)
        n2 = stext(f"1 token ({INQ_BARE[0][1]})", 24, SEC).next_to(t2, RIGHT, buff=0.3).align_to(n1, LEFT)
        leg = stext("␣ = a space, part of the token", 22, SEC).move_to([0, -2.85, 0]).align_to([-6.0, 0, 0], LEFT)
        c.run(FadeIn(q1), FadeIn(t1), FadeIn(n1), rt=0.5)
        c.run(FadeIn(q2), FadeIn(t2), FadeIn(n2), FadeIn(leg), rt=0.5)

        c.until("Still, two")
        a1 = Text(f"→ {ASK_A}", color=TERRACOTTA, font_size=48, weight="BOLD").move_to([0, Y1, 0]).align_to([4.6, 0, 0], LEFT)
        a2 = Text(f"→ {BARE_A}", color=TERRACOTTA, font_size=48, weight="BOLD").move_to([0, Y2, 0]).align_to([4.6, 0, 0], LEFT)
        c.run(FadeIn(a1, scale=1.2), FadeIn(a2, scale=1.2), rt=0.5)
        c.pad()


# ── B06 — how it spells ───────────────────────────────────────────────────────

class B06_HowItSpells(Scene):
    """Spelling is recalled (learned indirectly), not looked at."""

    def construct(self):
        c = Clock(self, "B06")
        berry = next((t, i) for t, i in INQ_QUOTED if t == "berry")
        box = RoundedRectangle(width=3.6, height=2.2, corner_radius=0.15, stroke_color=INK,
                               stroke_width=5, fill_color=PALE, fill_opacity=0).move_to([-3.75, 0.6, 0])
        idn = Text(str(berry[1]), color=INK, font_size=64, font=MONO, weight="BOLD").move_to(box)
        cap = stext("token “berry”, as the model gets it", 24, SEC).next_to(box, DOWN, buff=0.25)
        c.run(FadeIn(box), FadeIn(idn), FadeIn(cap), rt=0.6)

        c.until("Studies find")
        note = VGroup(stext("learned about it:", 26, SEC),
                      Text("b · e · r · r · y", color=INK, font_size=44, font=MONO, weight="BOLD")
                      ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0, 1.25, 0]).align_to([-1.2, 0, 0], LEFT)
        arr = Arrow(box.get_right(), note.get_left(), color=SEC, stroke_width=4, buff=0.25, tip_length=0.18)
        src = VGroup(stext("learned indirectly, from patterns in training text", 24, INK),
                     chip("Kaushal & Mahowald, NAACL 2022")).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        src.next_to(note, DOWN, buff=0.35).align_to(note, LEFT)
        c.run(GrowArrow(arr), FadeIn(note), rt=0.7)
        c.run(FadeIn(src), rt=0.5)

        c.until("It can recall")
        r1 = Text("recall a spelling  ✓", color=INK, font_size=40, weight="BOLD")
        r2 = Text("look at the letters  ✗", color=TERRACOTTA, font_size=40, weight="BOLD")
        rr = VGroup(r1, r2).arrange(RIGHT, buff=0.7).move_to([-0.6, -2.45, 0])
        c.run(FadeIn(r1, shift=UP * 0.1), rt=0.5)
        c.until("It never looks")
        c.run(FadeIn(r2, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B09 — OUTPUT, cycle 2: three ways ─────────────────────────────────────────

class B09_ThreeWays(Scene):
    """OUTPUT, cycle 2 — 38 words, three ways: plain 14, spaced 5, letter by letter 31."""

    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("count38.out", f"{N38} WORDS · 3 WAYS"))
        disc = itext("38 common words with repeated letters (hard case)", 24, SEC)
        disc.move_to([0, -3.0, 0]).align_to([-6.0, 0, 0], LEFT)
        self.add(disc)
        W = 5.4
        X0 = -2.4
        spec = [("plain", "plain question", 1.85), ("spaced", "s t r a w …", -0.55),
                ("steps", "letter by letter", -1.75)]
        made = {}
        for k, name, y in spec:
            lab = Text(name, color=INK, font_size=30, weight="BOLD").move_to([X0 - 0.3, y, 0], aligned_edge=RIGHT)
            track = Rectangle(width=W, height=0.5, stroke_color=RULE_C, stroke_width=2).move_to([0, y, 0]).align_to([X0, 0, 0], LEFT)
            b = bar(RIGHT38[k], N38, W, TERRACOTTA if k == "steps" else INK, h=0.5).move_to([0, y, 0]).align_to([X0, 0, 0], LEFT)
            num = Text(f"{RIGHT38[k]}/{N38}", color=INK, font_size=34, weight="BOLD").next_to(track, RIGHT, buff=0.25)
            made[k] = (lab, track, b, num)

        def grow(k):
            lab, track, b, num = made[k]
            c.run(FadeIn(lab), FadeIn(track), rt=0.3)
            c.run(GrowFromEdge(b, LEFT), FadeIn(num), rt=0.6)

        grow("plain")
        c.until("It said two")
        n1 = stext(f"answered “2” for {SAID2} of {N38} · {HITS2} of its {RIGHT38['plain']} hits were a 2", 24, INK)
        n1.move_to([0, 1.25, 0]).align_to([X0, 0, 0], LEFT)
        c.run(FadeIn(n1), rt=0.4)
        c.until("A letter three")
        n2 = stext(f"letter 3+ times: {THREE_UP[0]} of {THREE_UP[1]}", 24, TERRACOTTA, weight="BOLD")
        n2.move_to([0, 0.85, 0]).align_to([X0, 0, 0], LEFT)
        c.run(FadeIn(n2), rt=0.4)
        c.until("Spaced: five")
        grow("spaced")
        c.until("Worse")
        st = stamp("worse", 30, -5).next_to(made["spaced"][3], RIGHT, buff=0.3)
        c.run(FadeIn(st, scale=1.3), rt=0.3)
        c.until("Letter by letter")
        grow("steps")
        c.pad()


# ── B10 — the twist ───────────────────────────────────────────────────────────

class B10_TheTwist(Scene):
    """Handing it letters wasn't enough: spaced strawberry → 4. Fu et al. 2024."""

    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("count38.out", "SPACED LETTERS"))
        sp = tiles([t for t, _ in SPACED_TOKS], 40, buff=0.1).move_to([-1.0, 1.7, 0])
        sl = stext("10 tokens · one letter each · ␣ = a space", 24, SEC).next_to(sp, DOWN, buff=0.2)
        c.run(LaggedStart(*[FadeIn(t) for t in sp[:5]], lag_ratio=0.15), rt=0.45)
        c.run(LaggedStart(*[FadeIn(t) for t in sp[5:]], lag_ratio=0.15), FadeIn(sl), rt=0.45)
        rs = VGroup(*[t for t, (s, _) in zip(sp, SPACED_TOKS) if s.strip() == "r"])
        c.run(*[r[0].animate.set_fill(TERRACOTTA, 0.35) for r in rs], rt=0.4)

        c.until("with spaces, strawberry became")
        a = Text(f"→ {SPACED_SB}", color=TERRACOTTA, font_size=72, weight="BOLD").next_to(sp, RIGHT, buff=0.4)
        t = Text(f"true: {PY_COUNT}", color=INK, font_size=34, weight="BOLD").next_to(a, DOWN, buff=0.15)
        c.run(FadeIn(a, scale=1.3), FadeIn(t), rt=0.5)

        c.until("A study of many")
        q = VGroup(itext("“" + FU_QUOTE[:40].rsplit(" ", 1)[0], 34, INK),
                   itext(FU_QUOTE[len(FU_QUOTE[:40].rsplit(" ", 1)[0]) + 1:] + "”", 34, INK)
                   ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([0, -0.75, 0]).align_to([-6.0, 0, 0], LEFT)
        src = chip("Fu et al. 2024 · many models").next_to(q, DOWN, buff=0.25).align_to(q, LEFT)
        c.run(FadeIn(q), FadeIn(src), rt=0.7)

        c.until("especially letters")
        h = Text("hardest: letters that appear more than twice", color=TERRACOTTA, font_size=32,
                 weight="BOLD").move_to([0, -2.75, 0]).align_to([-6.0, 0, 0], LEFT)
        c.run(FadeIn(h, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B11 — what helped ─────────────────────────────────────────────────────────

class B11_SlowDown(Scene):
    """Letter by letter: the real answer, each R its own token, Total: 3 — still 7/38 wrong."""

    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("letters.out", "ITS REAL ANSWER"))
        rows = VGroup()
        for n, l in STEP_LINES:
            rows.add(Text(f"{n:>2}. {l}", color=INK, font_size=26, font=MONO))
        cols = rows.arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([0, 0.15, 0]).align_to([-6.0, 0, 0], LEFT)
        tot = Text(f"Total: {STEP_TOTAL}", color=INK, font_size=36, font=MONO, weight="BOLD")
        tot.next_to(cols, DOWN, buff=0.25).align_to(cols, LEFT)

        c.until("A model rereads")
        rd = VGroup(stext("a model reads back everything it has written", 26, INK),
                    chip("Vaswani et al. 2017")).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        rd.move_to([0, 2.0, 0]).align_to([-1.6, 0, 0], LEFT)
        c.run(FadeIn(rd), rt=0.4)
        c.run(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in rows], lag_ratio=0.25), rt=2.0)

        c.until("becomes a token")
        rr = [r for r, (_, l) in zip(rows, STEP_LINES) if l == "R"]
        tags = VGroup()
        for r in rr:
            r[-1].set_color(TERRACOTTA)
            tg = stext(f"token {R_ID}", 20, TERRACOTTA, font=MONO, weight="BOLD").next_to(r, RIGHT, buff=0.2)
            tags.add(tg)
        c.run(*[FadeIn(t) for t in tags], rt=0.5)

        c.until("Then it counts three")
        c.run(FadeIn(tot, shift=UP * 0.1), rt=0.4)
        ch = chip("writing steps out first · Wei et al. 2022").move_to([0, 0.6, 0]).align_to([-1.6, 0, 0], LEFT)
        c.run(FadeIn(ch), rt=0.4)

        c.until("Still, seven")
        big = Text(f"{RIGHT38['steps']}/{N38}", color=INK, font_size=72, weight="BOLD").move_to([0.2, -1.2, 0])
        st = stamp(f"{N38 - RIGHT38['steps']} still wrong", 32, -4).next_to(big, RIGHT, buff=0.4)
        c.run(FadeIn(big), FadeIn(st, scale=1.3), rt=0.6)
        c.pad()


# ── B12 — SUMMARY ─────────────────────────────────────────────────────────────

class B12_UseATool(Scene):
    """SUMMARY — a program counts characters (3, every time); the model reads chunks."""

    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("strawberry.out", "PYTHON"))
        code = Text('"strawberry".count("r")', color=INK, font_size=48, font=MONO).move_to([-1.4, 1.8, 0])
        c.run(AddTextLetterByLetter(code), rt=1.0)
        c.until("Python says three")
        res = Text(f"→ {PY_COUNT}", color=TERRACOTTA, font_size=72, weight="BOLD").next_to(code, RIGHT, buff=0.5)
        ev = stext("every letter, every time", 26, SEC).next_to(code, DOWN, buff=0.25)
        c.run(FadeIn(res, scale=1.3), FadeIn(ev), rt=0.5)

        c.until("The model reads chunks")
        steps = ["reads chunks", "recalls spellings", "often miscounts"]
        ch = VGroup()
        for k, s in enumerate(steps):
            ch.add(Text(s, color=TERRACOTTA if k == 2 else INK, font_size=38, weight="BOLD"))
        ch.arrange(RIGHT, buff=1.1).move_to([0, -0.6, 0])
        arrows = VGroup(*[Arrow(ch[i].get_right(), ch[i + 1].get_left(), color=SEC, stroke_width=4,
                                buff=0.15, tip_length=0.18) for i in range(2)])
        c.run(FadeIn(ch[0]), rt=0.3)
        c.run(GrowArrow(arrows[0]), FadeIn(ch[1]), rt=0.4)
        c.until("so it often")
        c.run(GrowArrow(arrows[1]), FadeIn(ch[2]), rt=0.4)
        best = stext(f"best method here: {RIGHT38['steps']}/{N38}", 26, SEC).next_to(ch, DOWN, buff=0.3)
        c.run(FadeIn(best), rt=0.3)

        c.until("For an exact count")
        t = Text("exact count → use a tool", color=INK, font_size=48, weight="BOLD").move_to([0, -2.55, 0])
        c.run(Write(t), rt=0.8)
        c.pad()
