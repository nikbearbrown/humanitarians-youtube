"""scenes.py — Manim scenes for from-rules-to-rag (cli-explainer).
7 Manim beats (B01, B04, B07, B08, B09, B10, B11); the other 7 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent marks the
mechanism at work in each era (the matched keyword, the biggest count, the similar pair, the
strongest attention line) and every failure stamp.
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every demo number on screen is read at render time from the real script output in
`py/*.out` (eliza_rule, bigram, vectors, attention). Paper facts (dates, 175B, quotes) are
constants below, each traced in FACTCHECK.md. B11's callback reads the previous reel's real
outputs (why-rag-came-into-picture/py/*.out).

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

# The reel folder holds the data (py/) and the timing (beat_sheet.json). run.sh's Gate A/W
# pre-flights execute an ISOLATED COPY of scenes.py in a temp dir, so fall back to the
# reel's real location for those.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-02-from-rules-to-rag")
HERE = Path(__file__).resolve().parent
if not (HERE / "py").is_dir():
    HERE = _REEL
PREV = HERE.parent / "2026-10-26-why-rag-came-into-picture" / "py"   # last reel's real outputs
CREAM = "#FAF9F5"; INK = "#3D3929"; TERRACOTTA = "#D97757"
SEC = "#6B6357"; RULE_C = "#D9D4C7"; PALE = "#E8E3D6"
MONO = "PT Mono"

# ── data: the real outputs ────────────────────────────────────────────────────


def out_text(name, d=None):
    return ((d or HERE / "py") / name).read_text().strip()


# eliza_rule.out: "<input> -> <reply>" × 3
ELIZA = [tuple(l.split(" -> ", 1)) for l in out_text("eliza_rule.out").splitlines()]
assert len(ELIZA) == 3 and ELIZA[2][1] == "(no rule matches)"

# bigram.out
_bg = out_text("bigram.out")
NEW_TOTAL = int(re.search(r"new -> \S+ \d+ of (\d+)", _bg).group(1))
NEW_TOP = [(w, int(n)) for w, n in re.findall(r"^  new (\S+) (\d+)$", _bg, re.M)]
UNSEEN = float(re.search(r"unseen pairs ([\d.]+)%", _bg).group(1))
FELL = {a: int(n) for a, n in re.findall(r"^(stock|shares) fell (\d+)$", _bg, re.M)}
assert NEW_TOP[0][0] == "york" and len(NEW_TOP) == 4 and set(FELL) == {"stock", "shares"}

# vectors.out
_vx = out_text("vectors.out")
SIM = {(a, b): float(x) for a, b, x in re.findall(r"^(\w+) (\w+) ([\d.]+)$", _vx, re.M)}
STOCK5 = [float(x) for x in re.search(r"stock \[([^\]]+)\]", _vx).group(1).split()]
assert len(STOCK5) == 5 and ("stock", "shares") in SIM

# attention.out: the "all 12" block (average of all 12 layers × 12 heads)
_at = out_text("attention.out").split("all 12\n", 1)[1].split("disclosure", 1)[0]
ATT = [(t, float(x)) for t, x in re.findall(r"^\s+(\S+)\s+([\d.]+)$", _at, re.M)]
ATT_WORDS = [(t, x) for t, x in ATT if t not in ("[CLS]", "[SEP]")]
TOP_WORD = max((p for p in ATT_WORDS if p[0] not in (".", "'", "it")), key=lambda p: p[1])
assert TOP_WORD[0] == "animal"

# last reel's callback
try:
    PREV_MEM = out_text("memory_only.out", PREV)
    PREV_PAGE = out_text("with_page.out", PREV)
except FileNotFoundError:
    PREV = _REEL.parent / "2026-10-26-why-rag-came-into-picture" / "py"
    PREV_MEM = out_text("memory_only.out", PREV)
    PREV_PAGE = out_text("with_page.out", PREV)

assert "López Obrador" in PREV_MEM and "Sheinbaum" in PREV_PAGE

# paper facts (FACTCHECK.md S1–S11)
ERAS = [("1966", "rules"), ("1990", "counts"), ("2013", "vectors"),
        ("2017", "attention"), ("2020", "scale"), ("2020", "lookup")]
GPT3_PARAMS = "175 billion"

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


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_SixAnswers(Scene):
    """PROBLEM — one question, six dated answers; each failure led to the next."""

    def construct(self):
        c = Clock(self, "B01")
        q = Text("What should the machine say next?", color=INK, font_size=48, weight="BOLD")
        q.move_to([0, 2.1, 0])
        c.run(Write(q), rt=1.2)

        XS = [-5.25 + i * 2.1 for i in range(6)]
        Y = -0.35
        line = Line([-5.9, Y, 0], [5.9, Y, 0], color=INK, stroke_width=5)
        stops = VGroup()
        for x, (yr, mech) in zip(XS, ERAS):
            d = Dot([x, Y, 0], radius=0.11, color=TERRACOTTA)
            y = Text(yr, color=INK, font_size=34, weight="BOLD").next_to(d, UP, buff=0.25)
            m = Text(mech, color=SEC, font_size=30).next_to(d, DOWN, buff=0.25)
            stops.add(VGroup(d, y, m))
        c.run(Create(line), rt=0.5)
        c.run(LaggedStart(*[FadeIn(s, shift=UP * 0.15) for s in stops], lag_ratio=0.25), rt=2.2)

        c.until("Each answer failed")
        arcs = VGroup(*[CurvedArrow([XS[i] + 0.3, Y - 0.95, 0], [XS[i + 1] - 0.3, Y - 0.95, 0],
                                    angle=0.9, color=TERRACOTTA, stroke_width=5, tip_length=0.18)
                        for i in range(5)])
        cap = itext("each failure is the next one's reason", 30, SEC).move_to([0, -2.6, 0])
        c.run(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.2), FadeIn(cap), rt=1.6)
        c.pad()


# ── B04 — OUTPUT, cycle 1: era 1 ──────────────────────────────────────────────

def words_row(s, size, color=INK):
    """One Text line with per-word glyph slices (Text glyphs skip spaces)."""
    t = Text(s, color=color, font_size=size)
    parts, i = [], 0
    for tok in s.split():
        parts.append((t[i:i + len(tok)], tok)); i += len(tok)
    return t, parts


class B04_RuleBreaks(Scene):
    """OUTPUT, cycle 1 — the rebuilt rule on three real inputs: works, no grammar, no meaning."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("eliza_rule.out", "ONE RULE, REBUILT"))
        src = VGroup(stext("Weizenbaum's rule (Comm. ACM, Jan 1966):", 20, SEC, font=MONO),
                     stext("(0 YOU 0 ME) → (WHAT MAKES YOU THINK I 3 YOU)", 20, INK, font=MONO)
                     ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([-6.0, 2.35, 0], aligned_edge=LEFT)
        self.add(src)
        YS = [1.15, -0.45, -2.0]
        rows = []
        for (inp, rep), y in zip(ELIZA, YS):
            t, parts = words_row(inp, 34)
            t.move_to([-6.0, y + 0.3, 0], aligned_edge=LEFT)
            r = stext("→ " + rep, 26, INK, font=MONO).move_to([-5.6, y - 0.32, 0], aligned_edge=LEFT)
            rows.append((t, parts, r))

        def show(k):
            t, parts, r = rows[k]
            keys = [m for m, w in parts if _w(w) in ("you", "me")]
            c.run(FadeIn(t, shift=RIGHT * 0.1), rt=0.5)
            if keys:
                c.run(*[m.animate.set_color(TERRACOTTA) for m in keys], rt=0.4)
            if len(keys) == 2:                       # the middle piece the rule pastes in
                n = [_w(w) for _, w in parts]
                i = n.index("you"); j = n.index("me", i)
                mid = VGroup(*[m for m, _ in parts[i + 1:j]])
                box = SurroundingRectangle(mid, color=INK, stroke_width=3, buff=0.06, corner_radius=0.05)
                c.run(Create(box), rt=0.4)
            c.run(FadeIn(r, shift=RIGHT * 0.1), rt=0.5)

        c.until("On his own example")
        show(0)
        ok = Text("✓", color=TERRACOTTA, font_size=44, weight="BOLD").next_to(rows[0][2], RIGHT, buff=0.3)
        c.run(FadeIn(ok), rt=0.3)

        c.until("But You are not")
        show(1)
        st1 = stamp("no grammar", 34, 4).move_to([3.6, YS[1] + 0.35, 0])
        c.run(FadeIn(st1, scale=1.3), rt=0.4)

        c.until("And I feel hated")
        show(2)
        st2 = stamp("no meaning", 34, -4).move_to([3.6, YS[2] + 0.35, 0])
        c.run(FadeIn(st2, scale=1.3), rt=0.4)

        c.until("It never knew")
        cap = Text("pattern ≠ meaning", color=INK, font_size=40, weight="BOLD").move_to([2.1, -2.95, 0])
        c.run(Write(cap), rt=0.8)
        c.pad()


# ── B07 — OUTPUT, cycle 2: era 2 ──────────────────────────────────────────────

class B07_CountsBreak(Scene):
    """OUTPUT, cycle 2 — counting works ("new york"), then breaks: unseen pairs, stock ≠ shares."""

    def construct(self):
        c = Clock(self, "B07")
        self.add(receipt("bigram.out", "REAL TEXT · WSJ SAMPLE"))

        c.until("After new")
        head = Text("after “new”, what came next?", color=INK, font_size=34, weight="BOLD")
        head.move_to([-3.1, 2.2, 0])
        head.align_to([-6.0, 0, 0], LEFT)
        bars = VGroup()
        top = NEW_TOP[0][1]
        for k, (w, n) in enumerate(NEW_TOP):
            y = 1.35 - k * 0.62
            lab = Text(w, color=INK, font_size=30).move_to([-4.3, y, 0], aligned_edge=RIGHT)
            b = bar(n, top, 3.6, TERRACOTTA if k == 0 else RULE_C).move_to([-4.05, y, 0], aligned_edge=LEFT)
            num = stext(str(n), 26, INK, weight="BOLD").next_to(b, RIGHT, buff=0.15)
            bars.add(VGroup(lab, b, num))
        tot = stext(f"of {NEW_TOTAL} times “new” appeared", 24, SEC).move_to([-6.0, -1.25, 0], aligned_edge=LEFT)
        c.run(FadeIn(head), rt=0.4)
        c.run(GrowFromEdge(bars[0][1], LEFT), FadeIn(bars[0][0]), FadeIn(bars[0][2]), rt=0.6)
        c.run(*[GrowFromEdge(b[1], LEFT) for b in bars[1:]], *[FadeIn(b[0]) for b in bars[1:]],
              *[FadeIn(b[2]) for b in bars[1:]], FadeIn(tot), rt=0.7)

        c.until("But about half")
        big = Text(f"{UNSEEN:.1f}%", color=TERRACOTTA, font_size=96, weight="BOLD").move_to([3.6, 1.35, 0])
        bl = VGroup(stext("of word pairs in held-out text", 26, INK),
                    stext("never appeared in the counts", 26, INK)).arrange(DOWN, buff=0.08)
        bl.next_to(big, DOWN, buff=0.2)
        c.run(FadeIn(big, scale=1.15), FadeIn(bl), rt=0.7)

        c.until("It saw stock fell")
        r1 = VGroup(Text("stock fell", color=INK, font_size=34, weight="BOLD"),
                    Text(f"seen {FELL['stock']}×", color=INK, font_size=30)).arrange(RIGHT, buff=0.4)
        r2 = VGroup(Text("shares fell", color=INK, font_size=34, weight="BOLD"),
                    Text(f"seen {FELL['shares']}×", color=TERRACOTTA, font_size=30, weight="BOLD")
                    ).arrange(RIGHT, buff=0.4)
        rr = VGroup(r1, r2).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([1.0, -1.55, 0], aligned_edge=LEFT)
        c.run(FadeIn(r1, shift=UP * 0.1), rt=0.5)
        c.run(FadeIn(r2, shift=UP * 0.1), rt=0.5)

        c.until("To a counter")
        st = stamp("stock ≠ shares", 34, -4).move_to([3.1, -2.75, 0])
        q = VGroup(itext("“n-gram models are linguistically", 22, SEC),
                   itext("simpleminded” — Brown et al. 1990", 22, SEC)
                   ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([-6.0, -2.3, 0], aligned_edge=LEFT)
        c.run(FadeIn(st, scale=1.3), FadeIn(q), rt=0.6)
        c.pad()


# ── B08 — era 3: word vectors ─────────────────────────────────────────────────

class B08_WordVectors(Scene):
    """ERA 3 — each word becomes a learned list of numbers; similar company, similar lists."""

    def construct(self):
        c = Clock(self, "B08")
        t = title("word2vec · 2013", "Mikolov et al. · trained to predict each word's neighbors")
        c.run(FadeIn(t, shift=DOWN * 0.1), rt=0.6)

        c.until("Every word gets")
        w = Text("stock", color=INK, font_size=44, weight="BOLD").move_to([-4.9, 1.2, 0])
        nums = "[ " + ",  ".join(f"{x:.2f}" for x in STOCK5) + ",  …  ]"
        v = stext(nums, 24, INK, font=MONO).next_to(w, RIGHT, buff=0.4)
        n50 = itext("50 numbers per word (the real first five)", 24, SEC).next_to(v, DOWN, buff=0.15).align_to(v, LEFT)
        c.run(Write(w), rt=0.5)
        c.run(FadeIn(v, shift=RIGHT * 0.2), FadeIn(n50), rt=0.9)

        c.until("Words in similar company")
        sc = Text("similar company → similar lists", color=INK, font_size=34, weight="BOLD").move_to([0, 0.05, 0])
        c.run(FadeIn(sc, shift=UP * 0.1), rt=0.6)

        c.until("In real vectors")
        pairs = [("stock", "shares"), ("stock", "banana"), ("cat", "dog"), ("cat", "car")]
        rows = VGroup()
        for k, p in enumerate(pairs):
            x = -6.0 if k < 2 else 0.3
            y = -0.95 - (k % 2) * 0.6
            s = SIM[p]
            hi = s == max(SIM[q] for q in (pairs[0:2] if k < 2 else pairs[2:4]))
            lab = Text(f"{p[0]} · {p[1]}", color=INK, font_size=28).move_to([x, y, 0], aligned_edge=LEFT)
            b = bar(s, 1.0, 2.3, TERRACOTTA if hi else RULE_C, h=0.36).move_to([x + 2.45, y, 0], aligned_edge=LEFT)
            num = stext(f"{s:.3f}", 24, INK, weight="BOLD").next_to(b, RIGHT, buff=0.12)
            rows.add(VGroup(lab, b, num))
        src = stext("real vectors: GloVe (2014), a close follow-up · similarity 0–1",
                    20, SEC, font=MONO).move_to([-0.6, -2.2, 0])
        c.run(FadeIn(src), *[FadeIn(r[0]) for r in rows], rt=0.4)
        c.run(*[GrowFromEdge(r[1], LEFT) for r in rows[:2]], *[FadeIn(r[2]) for r in rows[:2]], rt=0.6)
        c.run(*[GrowFromEdge(r[1], LEFT) for r in rows[2:]], *[FadeIn(r[2]) for r in rows[2:]], rt=0.6)

        c.until("The catch")
        st = stamp("one fixed list per word, whatever the sentence", 30, 2).move_to([-0.6, -2.95, 0])
        c.run(FadeIn(st, scale=1.15), rt=0.6)
        c.pad()


# ── B09 — era 4: attention ────────────────────────────────────────────────────

class B09_Attention(Scene):
    """ERA 4 — one running memory vs. every word at once; the real BERT row for 'it'."""

    def construct(self):
        c = Clock(self, "B09")
        t = title("the Transformer · 2017", "Vaswani et al. · attention: 2014 · attention-only: 2017")
        c.run(FadeIn(t, shift=DOWN * 0.1), rt=0.6)

        toks = [tok for tok, _ in ATT_WORDS]
        W = VGroup(*[Text(tok, color=INK, font_size=30) for tok in toks]).arrange(RIGHT, buff=0.34)
        if W.width > 12.4:
            W.scale_to_fit_width(12.4)
        W.move_to([0, -0.85, 0])
        W.align_to(W[0], DOWN)                       # one baseline-ish row

        # before: one word at a time into one running memory
        c.until("Older models read")
        box = RoundedRectangle(corner_radius=0.15, width=2.2, height=0.9, color=INK, stroke_width=4)
        box.move_to([0, 1.0, 0])
        mem = stext("one running memory", 22, SEC).next_to(box, UP, buff=0.12)
        c.run(Create(box), FadeIn(mem), rt=0.5)
        feed = [Arrow(w.get_top(), box.get_bottom(), color=SEC, stroke_width=3, buff=0.1,
                      max_tip_length_to_length_ratio=0.08) for w in W]
        c.run(LaggedStart(*[AnimationGroup(FadeIn(w), GrowArrow(a)) for w, a in zip(W, feed)],
                          lag_ratio=0.35), rt=2.4)

        # after: every word at once, weighted by relevance
        c.until("A Transformer sees")
        c.run(FadeOut(VGroup(box, mem, *feed)), rt=0.4)
        c.run(*[Indicate(w, color=TERRACOTTA, scale_factor=1.08) for w in W], rt=0.6)

        c.until("For each word")
        i = toks.index("it")
        wmax = max(x for _, x in ATT_WORDS)
        lines = VGroup()
        for k, (tok, x) in enumerate(ATT_WORDS):
            if k == i:
                continue
            p0 = W[i].get_top() + UP * 0.08
            p1 = W[k].get_top() + UP * 0.08
            p0[1] = p1[1] = W.get_top()[1] + 0.08
            h = UP * (0.35 + 0.14 * abs(k - i))
            a = CubicBezier(p0, p0 + h, p1 + h, p1)
            top = tok == TOP_WORD[0]
            a.set_stroke(TERRACOTTA if top else SEC, width=1.5 + 14 * x / wmax, opacity=0.95 if top else 0.6)
            lines.add(a)
        W[i].set_color(TERRACOTTA)
        c.run(LaggedStart(*[Create(a) for a in lines], lag_ratio=0.05), rt=1.4)
        key = stext("line thickness = real attention weight from “it”", 22, SEC).next_to(W, DOWN, buff=0.3)
        c.run(FadeIn(key), rt=0.5)

        c.until("That's attention")
        lab = Text("score every word → rebuild as a weighted mix", color=INK, font_size=32, weight="BOLD")
        lab.move_to([0, -2.0, 0])
        c.run(FadeIn(lab, shift=UP * 0.1), rt=0.5)

        c.until("In a real one")
        k = toks.index(TOP_WORD[0])
        ring = SurroundingRectangle(W[k], color=TERRACOTTA, stroke_width=5, buff=0.08, corner_radius=0.06)
        val = stext(f"{TOP_WORD[1]:.3f}", 22, TERRACOTTA, weight="BOLD").next_to(ring, DOWN, buff=0.08)
        disc = stext("BERT base (2018) · average of 12 layers · not proof it understands", 20, SEC, font=MONO)
        disc.move_to([-0.8, -2.65, 0])
        c.run(Create(ring), FadeIn(val), key.animate.set_opacity(0), FadeIn(disc), rt=0.6)
        c.pad()


# ── B10 — era 5: scale ────────────────────────────────────────────────────────

class B10_Scale(Scene):
    """ERA 5 — same next-word task, 175B numbers, a smooth error curve, tasks from examples."""

    def construct(self):
        c = Clock(self, "B10")
        t = title("GPT-3 · 2020", "Brown et al. · same task: predict the next word")
        c.run(FadeIn(t, shift=DOWN * 0.1), rt=0.6)

        c.until("but with 175")
        big = Text(GPT3_PARAMS, color=TERRACOTTA, font_size=64, weight="BOLD").move_to([-3.2, 1.25, 0])
        sub = Text("adjustable numbers", color=INK, font_size=34).next_to(big, DOWN, buff=0.12)
        c.run(FadeIn(big, scale=1.15), FadeIn(sub), rt=0.7)

        c.until("Error falls")
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 10, 1], x_length=4.2, y_length=2.4,
                  axis_config={"color": INK, "stroke_width": 4, "include_ticks": False,
                               "tip_length": 0.18}).move_to([3.6, 0.75, 0])
        curve = ax.plot(lambda x: 8.6 / (1 + 0.9 * x) ** 0.8 + 0.6, x_range=[0.05, 9.6],
                        color=TERRACOTTA, stroke_width=6)
        xl = stext("size, data, compute →", 22, SEC).next_to(ax, DOWN, buff=0.12)
        yl = stext("error", 22, SEC).next_to(ax, LEFT, buff=0.12).shift(UP * 0.8)
        kp = VGroup(stext("Kaplan et al. 2020 · a power law", 18, SEC, font=MONO),
                    stext("(shape only, no data points)", 18, SEC, font=MONO)
                    ).arrange(DOWN, buff=0.05).next_to(xl, DOWN, buff=0.1)
        c.run(Create(ax), FadeIn(xl), FadeIn(yl), rt=0.6)
        c.run(Create(curve), FadeIn(kp), rt=1.2)

        c.until("And it learned")
        l1 = stext("a task + a few examples + the new case", 24, INK, weight="BOLD")
        l2 = itext("“specified purely via text interaction”", 20, SEC)
        l3 = itext("“without any gradient updates or fine-tuning”", 20, SEC)
        g = VGroup(l1, l2, l3).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        g.move_to([-6.0 + 0.3, -1.45, 0], aligned_edge=LEFT)
        card = RoundedRectangle(corner_radius=0.15, width=g.width + 0.6, height=g.height + 0.45,
                                color=INK, stroke_width=3, fill_color=WHITE, fill_opacity=1).move_to(g)
        c.run(FadeIn(card), FadeIn(g, shift=UP * 0.1), rt=0.7)

        c.until("But its knowledge")
        st = stamp("knowledge frozen at training", 30, 4).move_to([2.3, -2.6, 0])
        c.run(FadeIn(st, scale=1.2), rt=0.5)
        c.pad()


# ── B11 — SUMMARY: era 6 + the chain ──────────────────────────────────────────

class B11_TheChain(Scene):
    """SUMMARY — RAG looks things up (last reel's real result), then the whole chain."""

    def construct(self):
        c = Clock(self, "B11")
        t = title("RAG · 2020", "Lewis et al. · look things up when the question arrives")
        c.run(FadeIn(t, shift=DOWN * 0.1), rt=0.6)

        c.until("In my last video")
        r1 = VGroup(stext("no page:", 26, SEC, font=MONO),
                    Text("López Obrador", color=INK, font_size=34, weight="BOLD"),
                    Text("✗", color=TERRACOTTA, font_size=34, weight="BOLD")).arrange(RIGHT, buff=0.3)
        r2 = VGroup(stext("one page:", 26, SEC, font=MONO),
                    Text(PREV_PAGE.rstrip("."), color=TERRACOTTA, font_size=34, weight="BOLD"),
                    Text("✓", color=TERRACOTTA, font_size=34, weight="BOLD")).arrange(RIGHT, buff=0.3)
        rr = VGroup(r1, r2).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, 1.15, 0])
        note = stext("same model · why-rag-came-into-picture, real outputs", 20, SEC, font=MONO)
        note.next_to(rr, DOWN, buff=0.15)
        c.run(FadeIn(r1, shift=UP * 0.1), rt=0.5)
        c.run(FadeIn(r2, shift=UP * 0.1), FadeIn(note), rt=0.5)

        c.until("Rules counts vectors")
        XS = [-5.25 + i * 2.1 for i in range(6)]
        Y = -1.25
        boxes = VGroup()
        for x, (yr, mech) in zip(XS, ERAS):
            m = Text(mech, color=INK, font_size=25, weight="BOLD")
            y = stext(yr, 20, SEC, font=MONO)
            g = VGroup(m, y).arrange(DOWN, buff=0.06)
            r = RoundedRectangle(corner_radius=0.12, width=1.6, height=1.0, color=INK, stroke_width=3)
            r.move_to([x, Y, 0]); g.move_to(r)
            boxes.add(VGroup(r, g))
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.04,
                                color=TERRACOTTA, stroke_width=5, max_tip_length_to_length_ratio=0.5)
                          for i in range(5)])
        c.run(LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in boxes], lag_ratio=0.2), rt=1.6)
        c.run(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), rt=1.0)
        cap = itext("each step fixed what the last one couldn't do", 28, SEC).move_to([0, -2.55, 0])
        c.run(FadeIn(cap), rt=0.5)
        c.pad()
