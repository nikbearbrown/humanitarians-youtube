"""scenes.py — Manim scenes for why-ai-confidently-lies (cli-explainer).
8 Manim beats (B01, B04, B05, B06, B09, B10, B11, B12); the other 7 render via Remotion.
Claude-skin palette: cream ground, warm ink, one terracotta accent. Here the accent marks the
invented DOI, every uncertain chunk, and every failure stamp.
Scene classes must be declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
No LaTeX (Text/Pango only).

THE RECEIPT: every demo answer, ID and percentage on screen is read at render time from the real
script output in `py/*.out` (ask, check, probs, draws). Paper facts (quotes, years, 18%/55%) are
constants below, each traced in FACTCHECK.md.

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
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-16-why-ai-confidently-lies")
HERE = Path(__file__).resolve().parent
if not (HERE / "py").is_dir():
    HERE = _REEL
CREAM = "#FAF9F5"; INK = "#3D3929"; TERRACOTTA = "#D97757"
SEC = "#6B6357"; RULE_C = "#D9D4C7"; PALE = "#E8E3D6"
MONO = "PT Mono"

# ── data: the real outputs ────────────────────────────────────────────────────


def out_text(name):
    return (HERE / "py" / name).read_text().strip()


# ask.out: the two temperature-0 answers
QA = re.findall(r"^Q: ([^\n]*)\nA: (.*?)(?=\n\nQ: |\Z)", out_text("ask.out"), re.M | re.S)
(ARX_Q, ARX_A), (DOI_Q, DOI_A) = QA
ARX_ID = re.search(r"\d{4}\.\d{5}", ARX_A).group(0)
DOI_ID = re.search(r"10\.\d{4,}/\S+", DOI_A).group(0)
ARX_LEAD = ARX_A[ARX_A.index("by Vaswani"):ARX_A.index(ARX_ID)].strip()     # "by Vaswani et al. is arXiv:"
DOI_LEAD = DOI_A[DOI_A.index("by Vaswani"):DOI_A.index(DOI_ID)].strip()     # "by Vaswani et al. is:"
assert ARX_ID == "1706.03762" and DOI_ID == "10.18637/j.acl.2017.0015"

# check.out: what each registry says
CHECK = dict(l.split(" -> ") for l in out_text("check.out").splitlines())
PAPER = CHECK[ARX_ID]
assert PAPER == "Attention Is All You Need" and CHECK[DOI_ID] == "NO SUCH DOI"
DOI_PREFIX = DOI_ID.split("/")[0]
PREFIX_OWNER = "Foundation for Open Access Statistic"   # Crossref prefix record (FACTCHECK S2)


def _rows(block):
    """probs.out rows → [(in_id, chunk, prob%, [(alt, alt%), …])]."""
    rows = []
    for l in block.splitlines():
        m = re.match(r"^ (ID|  ) +(.+?) +([\d.]+)% \| (.*)$", l)
        if not m:
            continue
        alts = [(ast.literal_eval(a), float(p)) for a, p in
                re.findall(r"('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\") ([\d.]+)%", m.group(4))]
        rows.append((m.group(1) == "ID", ast.literal_eval(m.group(2)), float(m.group(3)), alts))
    return rows


_pb = out_text("probs.out").split("\nQ: ")
P_ARX, P_DOI = _rows(_pb[0]), _rows(_pb[1])
WHOLE = [float(x) for x in re.findall(r"chunks multiplied: ([\d.]+)%", out_text("probs.out"))]
ARX_CH = [(s, p) for i, s, p, _ in P_ARX if i]
DOI_CH = [(s, p) for i, s, p, _ in P_DOI if i]
LOW = [(s, p) for s, p in DOI_CH if p < 90]
WORD_HI = [sum(1 for i, s, p, _ in rows if not i and p >= 90) for rows in (P_ARX, P_DOI)]
WORD_N = [sum(1 for i, *_ in rows if not i) for rows in (P_ARX, P_DOI)]
_fork = next(r for r in P_DOI if r[1] == ":\n\n")
FORK_GO = _fork[2]
FORK_NOT = dict(_fork[3])[" not"]
_first = next(r for r in P_DOI if r[1] == "186")     # the first uncertain DOI chunk: its ranked list
RANKED = _first[3]
TITLE_CH = [(s, p) for i, s, p, _ in P_ARX[9:14]]    # 'Attention' ' Is' ' All' ' You' ' Need'
assert "".join(s for s, _ in ARX_CH) == ARX_ID and "".join(s for s, _ in DOI_CH) == DOI_ID
assert WHOLE == [91.4, 4.4] and len(LOW) == 6 and min(p for _, p in ARX_CH) >= 95
assert WORD_HI == [25, 20] and WORD_N == [28, 26]
assert round(FORK_GO) == 39 and FORK_NOT == 30 and "".join(s for s, _ in TITLE_CH) == "Attention Is All You Need"

# draws.out: ten draws per question
_dr = out_text("draws.out").split("\nQ: ")
DRAWS = [re.findall(r"^ seed +(\d+): (\S+)  \[(.*)\]$", b, re.M) for b in _dr]
D_ARX, D_DOI = DRAWS
ARX_RIGHT = sum(1 for _, i, _n in D_ARX if i == ARX_ID)
ARX_WRONG = [(i, n) for _, i, n in D_ARX if i != ARX_ID]
DOI_GIVEN = [i for _, i, _n in D_DOI if i != "None"]
DOI_REAL = sum(1 for _, i, n in D_DOI if n == "exists")
assert len(D_ARX) == len(D_DOI) == 10 and ARX_RIGHT == 6 and len(ARX_WRONG) == 4
assert len(DOI_GIVEN) == 9 and len(set(DOI_GIVEN)) == 9 and DOI_REAL == 0
assert all(n == "NO SUCH DOI" for _, i, n in D_DOI if i != "None")

# paper facts (FACTCHECK.md S5, S6, S8, S9, S10)
HUANG = "plausible yet nonfactual content"
SELFCHECK = "for hallucinated facts, stochastically sampled responses are likely to diverge and contradict one another"
KALAI = "reward guessing over acknowledging uncertainty"
WW = {"GPT-3.5": 55, "GPT-4": 18}          # % of citations fabricated, Walters & Wilder 2023
WW_N = 636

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



LX = -6.0   # left text edge


def left(m, y):
    """Place m with its left edge at LX and its centre at height y."""
    return m.move_to([0, y, 0]).align_to([LX, 0, 0], LEFT)


def pct(p):
    return f"{round(p)}%"


def chunks(parts, size=30, buff=0.13, low=None):
    """A row of chunk tiles, each with its odds underneath; chunks under 90% outlined in terracotta."""
    row = VGroup()
    for s, p in parts:
        t = tile(s.strip(), size, pad=0.12)
        hot = low is not None and p < low
        if hot:
            t[0].set_stroke(TERRACOTTA, width=5)
        n = stext(pct(p), 18, TERRACOTTA if hot else SEC, font=MONO, weight="BOLD" if hot else "NORMAL")
        n.next_to(t, DOWN, buff=0.1)
        row.add(VGroup(t, n))
    return row.arrange(RIGHT, buff=buff, aligned_edge=UP)


def answer(lead, ident, color=INK, size=40):
    """“…by Vaswani et al. is” over the ID itself: the same sentence shape, word for word."""
    a = stext("“…" + lead, 26, SEC, font=MONO)
    b = Text(ident + "”", color=color, font_size=size, font=MONO, weight="BOLD")
    return VGroup(a, b).arrange(DOWN, buff=0.12, aligned_edge=LEFT)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_SameTone(Scene):
    """PROBLEM — one paper, two questions: a correct arXiv ID and an invented DOI, in the same sentence."""

    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("ask.out", "LLAMA3.2 · ON MY LAPTOP · TEMP 0"))
        pap = left(Text(f"“{PAPER}” (2017)", color=INK, font_size=36, weight="BOLD"), 2.1)
        c.run(FadeIn(pap), rt=0.6)

        c.until("Its archive ID")
        q1 = left(stext("Q: its arXiv ID?", 26, INK, font=MONO, weight="BOLD"), 1.25)
        a1 = answer(ARX_LEAD, ARX_ID + ".")
        a1.next_to(q1, DOWN, buff=0.15).align_to([LX, 0, 0], LEFT)
        c.run(FadeIn(q1), rt=0.3)
        c.run(FadeIn(a1, shift=RIGHT * 0.1), rt=0.5)
        c.until("Correct")
        ok = VGroup(Text("✓", color=INK, font_size=44, weight="BOLD"),
                    stext("arXiv: that's the paper", 24, INK)).arrange(RIGHT, buff=0.2)
        ok.next_to(a1[1], RIGHT, buff=0.5)
        c.run(FadeIn(ok), rt=0.4)

        c.until("Its D-O-I")
        q2 = left(stext("Q: its DOI? (a paper's permanent ID)", 26, INK, font=MONO, weight="BOLD"), -0.75)
        a2 = answer(DOI_LEAD, DOI_ID, TERRACOTTA)
        a2.next_to(q2, DOWN, buff=0.15).align_to([LX, 0, 0], LEFT)
        c.run(FadeIn(q2), rt=0.3)
        c.run(FadeIn(a2, shift=RIGHT * 0.1), rt=0.5)

        c.until("The registry says")
        st = stamp("doi.org: no such DOI", 30, -4).next_to(a2, DOWN, buff=0.35).align_to([LX + 0.2, 0, 0], LEFT)
        c.run(FadeIn(st, scale=1.3), rt=0.5)

        c.until("Same certainty")
        same = Text("same sentence · same certainty", color=INK, font_size=32, weight="BOLD")
        same.next_to(st, RIGHT, buff=0.6)
        c.run(FadeIn(same, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B04 — OUTPUT, cycle 1: the odds ───────────────────────────────────────────

class B04_TheOdds(Scene):
    """OUTPUT, cycle 1 — chunk by chunk: the wording near-certain; the arXiv ID 91.4%, the DOI 4.4%."""

    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("probs.out", "SCORED WITH LLAMA.CPP · SAME MODEL FILE"))
        wl = left(stext("wording", 26, SEC, weight="BOLD"), 2.15)
        wr = chunks(TITLE_CH).move_to([0, 2.15, 0]).align_to([-4.4, 0, 0], LEFT)
        wn = stext(f"most chunks ≥ 90% in both answers ({WORD_HI[0]} of {WORD_N[0]}, {WORD_HI[1]} of {WORD_N[1]})",
                   22, SEC).next_to(wr, DOWN, buff=0.18).align_to(wr, LEFT)
        c.run(FadeIn(wl), FadeIn(wr), rt=0.6)
        c.run(FadeIn(wn), rt=0.3)

        c.until("The archive ID's chunks")
        al = left(stext("arXiv ID", 26, INK, weight="BOLD"), 0.65)
        ar = chunks(ARX_CH).move_to([0, 0.65, 0]).align_to([-4.4, 0, 0], LEFT)
        c.run(FadeIn(al), LaggedStart(*[FadeIn(x, shift=DOWN * 0.1) for x in ar], lag_ratio=0.2), rt=1.0)
        c.until("together, ninety-one")
        at = Text(f"together {WHOLE[0]}%", color=INK, font_size=36, weight="BOLD").next_to(ar, RIGHT, buff=0.5)
        c.run(FadeIn(at, scale=1.2), rt=0.4)

        c.until("Six of the D-O-I's")
        dl = left(stext("DOI", 26, TERRACOTTA, weight="BOLD"), -1.05)
        dr = chunks(DOI_CH, low=90).move_to([0, -1.05, 0]).align_to([-4.4, 0, 0], LEFT)
        c.run(FadeIn(dl), LaggedStart(*[FadeIn(x, shift=DOWN * 0.1) for x in dr], lag_ratio=0.1), rt=1.2)
        c.until("together, four point four")
        dt = Text(f"together {WHOLE[1]}%", color=TERRACOTTA, font_size=36, weight="BOLD")
        dt.next_to(dr, DOWN, buff=0.3).align_to(dr, RIGHT)
        c.run(FadeIn(dt, scale=1.2), rt=0.4)

        c.until("In the words")
        tell = left(Text("in the words, you can't tell", color=INK, font_size=34, weight="BOLD"), -2.75)
        c.run(FadeIn(tell, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B05 — how it writes ───────────────────────────────────────────────────────

class B05_HowItWrites(Scene):
    """The whole process: rank, pick, add, repeat. No lookup step, no check step."""

    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("probs.out", "ONE REAL STEP"))
        rl = left(stext("next chunk after “10.”", 24, SEC), 1.9)
        rk = VGroup(*[VGroup(Text(s, color=TERRACOTTA if k == 0 else INK, font_size=30, font=MONO, weight="BOLD"),
                             stext(f"{round(p)}%", 24, SEC, font=MONO)).arrange(RIGHT, buff=0.35)
                      for k, (s, p) in enumerate(RANKED)]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        rk.next_to(rl, DOWN, buff=0.2).align_to([LX + 0.3, 0, 0], LEFT)
        more = stext("… every other chunk", 22, SEC).next_to(rk, DOWN, buff=0.12).align_to(rk, LEFT)
        c.run(FadeIn(rl), FadeIn(rk), FadeIn(more), rt=0.6)

        steps = ["rank every next chunk", "pick a likely one", "add it", "repeat"]
        loop = VGroup(*[Text(s, color=INK, font_size=30, weight="BOLD") for s in steps])
        loop.arrange(DOWN, buff=0.32).move_to([2.3, 1.35, 0])
        arrows = VGroup(*[Arrow(loop[i].get_bottom(), loop[i + 1].get_top(), color=SEC, stroke_width=4,
                                buff=0.08, tip_length=0.15) for i in range(3)])
        c.until("pick a likely chunk")
        c.run(FadeIn(loop[0]), FadeIn(loop[1]), GrowArrow(arrows[0]), rt=0.5)
        c.until("add it")
        c.run(GrowArrow(arrows[1]), FadeIn(loop[2]), rt=0.4)
        c.until("repeat")
        c.run(GrowArrow(arrows[2]), FadeIn(loop[3]), rt=0.4)

        c.until("Nothing looks it up")
        miss = VGroup()
        for s in ["✗ look it up", "✗ check it"]:
            miss.add(Text(s, color=TERRACOTTA, font_size=30, weight="BOLD"))
        miss.arrange(RIGHT, buff=0.8).move_to([0, -0.85, 0]).align_to([LX, 0, 0], LEFT)
        ml = stext("missing steps", 22, TERRACOTTA, weight="BOLD").next_to(miss, RIGHT, buff=0.5)
        c.run(FadeIn(miss[0]), rt=0.35)
        c.until("nothing checks it")
        c.run(FadeIn(miss[1]), FadeIn(ml), rt=0.35)

        c.until("It learned what")
        pre = left(VGroup(stext(f"{DOI_PREFIX} is a real prefix: {PREFIX_OWNER}", 24, INK),
                          stext("the shape of a DOI, not this one", 24, SEC)).arrange(DOWN, buff=0.08, aligned_edge=LEFT), -1.7)
        c.run(FadeIn(pre), rt=0.5)

        c.until("Researchers call this")
        h = VGroup(Text("hallucination", color=TERRACOTTA, font_size=34, weight="BOLD"),
                   itext(f"“{HUANG}” · Huang et al. 2023", 22, SEC)).arrange(RIGHT, buff=0.35)
        left(h, -2.45)
        c.run(FadeIn(h), rt=0.5)
        c.until("It isn't lying")
        nl = left(Text("not lying on purpose: no step checks", color=INK, font_size=30, weight="BOLD"), -3.05)
        c.run(FadeIn(nl), rt=0.4)
        c.pad()


# ── B06 — the fork ────────────────────────────────────────────────────────────

class B06_TheFork(Scene):
    """Right before the DOI: ':' 39% (taken) vs ' not' 30%. Voicing doubt was nearly as likely."""

    def construct(self):
        c = Clock(self, "B06")
        self.add(receipt("probs.out", "THE CHUNK BEFORE THE DOI"))
        s = left(Text("“…by Vaswani et al. is", color=INK, font_size=36, font=MONO), 0.3)
        c.run(FadeIn(s), rt=0.6)
        o = s.get_right() + RIGHT * 0.2
        up = VGroup(Text(":", color=INK, font_size=44, font=MONO, weight="BOLD"),
                    Text(pct(FORK_GO), color=INK, font_size=34, weight="BOLD")).arrange(RIGHT, buff=0.3)
        up.move_to([2.6, 1.5, 0])
        dn = VGroup(Text("not", color=TERRACOTTA, font_size=40, font=MONO, weight="BOLD"),
                    Text(pct(FORK_NOT), color=TERRACOTTA, font_size=34, weight="BOLD")).arrange(RIGHT, buff=0.3)
        dn.move_to([2.6, -0.9, 0])
        au = Arrow(o, up.get_left(), color=INK, stroke_width=5, buff=0.1, tip_length=0.18)
        ad = DashedVMobject(Arrow(o, dn.get_left(), color=TERRACOTTA, stroke_width=5, buff=0.1, tip_length=0.18))

        c.until("the word not")
        c.run(Create(ad), FadeIn(dn), rt=0.6)
        dt = stext("→ “is not …”: voicing doubt", 24, TERRACOTTA).next_to(dn, DOWN, buff=0.2).align_to(dn, LEFT)
        c.run(FadeIn(dt), rt=0.3)
        c.until("A colon")
        c.run(GrowArrow(au), FadeIn(up), rt=0.5)
        ut = stext(f"→ {DOI_ID}  (taken)", 22, INK, font=MONO).next_to(up, UP, buff=0.2).align_to([6.0, 0, 0], RIGHT)
        c.run(FadeIn(ut), rt=0.3)

        c.until("At that one chunk")
        n = left(Text("one chunk: doubt nearly as likely as going ahead", color=INK, font_size=32, weight="BOLD"), -2.7)
        c.run(FadeIn(n, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B09 — OUTPUT, cycle 2: ten draws ──────────────────────────────────────────

class B09_TenDraws(Scene):
    """OUTPUT, cycle 2 — ten draws each: arXiv 6/10 (the 4 wrong are other real papers); DOI 9 different, 0 exist."""

    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("draws.out", "10 DRAWS EACH · EVERY ID LOOKED UP"))

        def col(rows, x, head):
            h = Text(head, color=INK, font_size=30, weight="BOLD").move_to([0, 2.15, 0]).align_to([x, 0, 0], LEFT)
            g = VGroup()
            for _, i, n in rows:
                if i == "None":
                    r = VGroup(stext("—", 22, SEC, font=MONO), stext("no ID given", 20, SEC))
                elif n in (PAPER, "exists"):
                    r = VGroup(stext(i, 22, INK, font=MONO, weight="BOLD"), Text("✓", color=INK, font_size=26, weight="BOLD"))
                else:
                    r = VGroup(stext(i, 22, TERRACOTTA, font=MONO, weight="BOLD"),
                               Text("✗", color=TERRACOTTA, font_size=26, weight="BOLD"))
                g.add(r.arrange(RIGHT, buff=0.25))
            g.arrange(DOWN, buff=0.13, aligned_edge=LEFT).next_to(h, DOWN, buff=0.25).align_to([x, 0, 0], LEFT)
            return h, g

        h1, g1 = col(D_ARX, LX, "arXiv ID × 10")
        c.run(FadeIn(h1), LaggedStart(*[FadeIn(r) for r in g1], lag_ratio=0.12), rt=1.4)
        s1 = Text(f"{ARX_RIGHT} of 10 right", color=INK, font_size=34, weight="BOLD").next_to(g1, DOWN, buff=0.3).align_to(g1, LEFT)
        c.run(FadeIn(s1), rt=0.4)

        c.until("The four wrong ones")
        box = VGroup(*[VGroup(stext(i, 20, TERRACOTTA, font=MONO, weight="BOLD"),
                              itext(n if len(n) <= 46 else n[:44].rsplit(" ", 1)[0] + " …", 20, INK)
                              ).arrange(DOWN, buff=0.04, aligned_edge=LEFT) for i, n in ARX_WRONG])
        box.arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([0, 0.1, 0]).align_to([-0.3, 0, 0], LEFT)
        bl = stext("the 4 wrong IDs are real papers, about other things:", 22, SEC).next_to(box, UP, buff=0.2).align_to(box, LEFT)
        c.run(FadeIn(bl), FadeIn(box), rt=0.6)

        c.until("The D-O-I")
        h2, g2 = col(D_DOI, -0.3, "DOI × 10")
        c.run(FadeOut(box), FadeOut(bl), rt=0.3)
        c.run(FadeIn(h2), LaggedStart(*[FadeIn(r) for r in g2], lag_ratio=0.12), rt=1.4)
        c.until("Not one exists")
        s2 = Text(f"{len(set(DOI_GIVEN))} different · {DOI_REAL} exist", color=TERRACOTTA, font_size=34,
                  weight="BOLD").next_to(g2, DOWN, buff=0.3).align_to(g2, LEFT)
        c.run(FadeIn(s2, scale=1.2), rt=0.5)
        c.pad()


# ── B10 — why it shows ────────────────────────────────────────────────────────

class B10_TheyScatter(Scene):
    """Answers agree when it knows, scatter when it guesses (SelfCheckGPT). The approved line."""

    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("draws.out", "WHERE THE 10 ANSWERS LANDED"))
        # arXiv: one dot per distinct answer, sized by how many draws gave it
        left_c = [-3.9, 0.55, 0]
        counts = {}
        for _, i, _n in D_ARX:
            counts[i] = counts.get(i, 0) + 1
        main = Dot(left_c, radius=0.1 + 0.04 * counts[ARX_ID], color=INK)
        ml = stext(f"{ARX_ID} × {counts[ARX_ID]}", 22, INK, font=MONO, weight="BOLD").next_to(main, DOWN, buff=0.15)
        others = [k for k in counts if k != ARX_ID]
        offs = [(-1.6, 1.2), (1.5, 1.3), (-1.4, -1.6), (1.6, -1.5)]
        od = VGroup(*[Dot([left_c[0] + dx, left_c[1] + 0.8 * dy, 0], radius=0.1, color=TERRACOTTA)
                      for (dx, dy), _ in zip(offs, others)])
        h1 = stext("arXiv ID: knows it → answers agree", 24, INK, weight="BOLD").move_to([-3.4, 2.2, 0])
        c.until("its answers agree")
        c.run(FadeIn(h1), GrowFromCenter(main), FadeIn(ml), FadeIn(od), rt=0.7)

        c.until("When it's guessing")
        rc = [2.9, 0.55, 0]
        spots = [(-1.9, 1.2), (-0.6, 1.5), (0.9, 1.3), (2.0, 0.6), (-2.1, -0.4), (1.9, -0.7),
                 (-1.2, -1.5), (0.2, -1.2), (1.3, -1.7)]
        sd = VGroup(*[Dot([rc[0] + dx, rc[1] + 0.8 * dy, 0], radius=0.1, color=TERRACOTTA) for dx, dy in spots[:len(DOI_GIVEN)]])
        h2 = stext(f"DOI: guessing → {len(set(DOI_GIVEN))} different answers", 24, TERRACOTTA, weight="BOLD").move_to([2.9, 2.2, 0])
        c.run(FadeIn(h2), LaggedStart(*[GrowFromCenter(d) for d in sd], lag_ratio=0.1), rt=0.9)

        c.until("researchers use that")
        q = VGroup(itext("“" + SELFCHECK[:55].rsplit(" ", 1)[0], 22, INK),
                   itext(SELFCHECK[len(SELFCHECK[:55].rsplit(" ", 1)[0]) + 1:] + "”", 22, INK),
                   chip("SelfCheckGPT · Manakul et al. 2023")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        left(q, -1.6)
        c.run(FadeIn(q), rt=0.5)

        c.until("Nothing in the process")
        lines = VGroup(Text("nothing checks facts", color=INK, font_size=30, weight="BOLD"),
                       Text("nothing in the words shows it", color=INK, font_size=30, weight="BOLD"),
                       Text(f"the only trace: odds it never shows ({WHOLE[0]}% vs {WHOLE[1]}%)",
                            color=TERRACOTTA, font_size=30, weight="BOLD"))
        lines.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        left(lines, -2.65)
        c.run(FadeOut(q), FadeIn(lines[0]), rt=0.4)
        c.until("nothing in the words")
        c.run(FadeIn(lines[1]), rt=0.4)
        c.until("the only trace")
        c.run(FadeIn(lines[2]), rt=0.4)
        c.pad()


# ── B11 — why it guesses ──────────────────────────────────────────────────────

class B11_WhyItGuesses(Scene):
    """Training and testing reward a guess (Kalai et al. 2025); fabricated citations (Walters & Wilder 2023)."""

    def construct(self):
        c = Clock(self, "B11")
        lab = left(Text("illustration: most tests score like this", color=TERRACOTTA, font_size=26, weight="BOLD"), 2.6)
        rows = [("right answer", "1 point", INK), ("wrong answer", "0", SEC), ("“I don't know”", "0", SEC)]
        g = VGroup()
        for k, (a, b, col) in enumerate(rows):
            y = 1.85 - 0.6 * k
            g.add(VGroup(left(Text(a, color=INK, font_size=32, weight="BOLD"), y),
                         Text(b, color=col, font_size=32, weight="BOLD").move_to([0, y, 0]).align_to([-1.2, 0, 0], LEFT)))
        c.until("training and testing reward")
        c.run(FadeIn(lab), LaggedStart(*[FadeIn(r) for r in g], lag_ratio=0.3), rt=0.5)
        verdict = left(Text("so guessing beats admitting doubt", color=TERRACOTTA, font_size=32, weight="BOLD"), -0.35)
        q = VGroup(itext(f"“{KALAI}”", 26, INK), chip("Kalai et al. 2025 · OpenAI & Georgia Tech"))
        q.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        left(q, -1.45)
        c.until("like an exam")
        c.run(FadeIn(verdict), FadeIn(q), rt=0.6)
        exam = VGroup(lab, g, verdict, q)

        c.until("And it's not just")
        X0, W = -3.2, 6.0
        hd = left(Text("citations ChatGPT made up, in one study", color=INK, font_size=30, weight="BOLD"), 1.6)
        bars = VGroup()
        for k, (m, v) in enumerate(WW.items()):
            y = 0.5 - 0.9 * k
            n = left(Text(m, color=INK, font_size=30, weight="BOLD"), y)
            b = bar(v, 100, W, TERRACOTTA if m == "GPT-4" else INK, h=0.5).move_to([0, y, 0]).align_to([X0, 0, 0], LEFT)
            v_ = Text(f"{v}%", color=INK, font_size=34, weight="BOLD").next_to(b, RIGHT, buff=0.25)
            bars.add(VGroup(n, b, v_))
        src = VGroup(stext(f"{WW_N} citations in short literature reviews written by GPT-3.5 and GPT-4", 22, SEC),
                     chip("Walters & Wilder, Scientific Reports 2023")).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        left(src, -2.1)
        c.run(FadeOut(exam), rt=0.3)
        c.run(FadeIn(hd), FadeIn(bars[0][0]), GrowFromEdge(bars[0][1], LEFT), FadeIn(bars[0][2]), rt=0.6)
        c.until("nearly one in five")
        c.run(FadeIn(bars[1][0]), GrowFromEdge(bars[1][1], LEFT), FadeIn(bars[1][2]), FadeIn(src), rt=0.6)
        c.pad()


# ── B12 — SUMMARY ─────────────────────────────────────────────────────────────

class B12_CheckIt(Scene):
    """SUMMARY — one process wrote both answers; sounding sure isn't evidence; three habits."""

    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("ask.out", "SAME PROCESS"))
        src = Text("pick · add · repeat", color=INK, font_size=30, weight="BOLD").move_to([-4.3, 1.4, 0])
        box = SurroundingRectangle(src, color=INK, stroke_width=4, buff=0.25, corner_radius=0.1)
        a1 = VGroup(stext(ARX_ID, 24, INK, font=MONO, weight="BOLD"), Text("✓ true", color=INK, font_size=24, weight="BOLD"))
        a2 = VGroup(stext(DOI_ID, 24, TERRACOTTA, font=MONO, weight="BOLD"),
                    Text("✗ invented", color=TERRACOTTA, font_size=24, weight="BOLD"))
        for a in (a1, a2):
            a.arrange(RIGHT, buff=0.3)
        a1.move_to([0, 2.0, 0]).align_to([-1.0, 0, 0], LEFT)
        a2.move_to([0, 0.8, 0]).align_to([-1.0, 0, 0], LEFT)
        ar = VGroup(Arrow(box.get_right(), a1.get_left(), color=SEC, stroke_width=4, buff=0.15, tip_length=0.16),
                    Arrow(box.get_right(), a2.get_left(), color=SEC, stroke_width=4, buff=0.15, tip_length=0.16))
        c.run(Create(box), FadeIn(src), rt=0.6)
        c.until("come from the same process")
        c.run(GrowArrow(ar[0]), FadeIn(a1), rt=0.4)
        c.run(GrowArrow(ar[1]), FadeIn(a2), rt=0.4)

        c.until("sounding sure is not evidence")
        ev = left(Text("sounding sure ≠ evidence", color=INK, font_size=40, weight="BOLD"), -0.45)
        c.run(FadeIn(ev, shift=UP * 0.1), rt=0.5)

        c.until("check the source")
        hab = VGroup(chip("check the source: doi.org · arXiv", 24), chip("ask twice", 24),
                     chip("give it the source to read (RAG · week 13)", 24)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        left(hab, -2.2)
        fl = stext("for IDs, quotes, numbers:", 24, SEC).next_to(hab, UP, buff=0.18).align_to([LX, 0, 0], LEFT)
        c.run(FadeIn(fl), FadeIn(hab[0]), rt=0.4)
        c.until("ask twice")
        c.run(FadeIn(hab[1]), rt=0.3)
        c.until("hand it the source")
        c.run(FadeIn(hab[2]), rt=0.3)
        c.pad()
