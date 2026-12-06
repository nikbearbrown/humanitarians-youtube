"""scenes.py — portrait (9:16) Manim scenes for why-ai-confidently-lies/short.
Full-length short (no beats cut): all 8 Manim beats re-laid-out for portrait. The frame is
narrow in x (frame_width=4.5, safe ±1.95) and unchanged in y (frame_height=8.0, safe ±3.4),
so every layout is restacked vertically: rows become columns, side-by-side panels stack, and
the chunk tiles wrap or shrink to fit the width.

DATA + TIMING come from the landscape ../scenes.py (imported, not copied): the same numbers
read from ../py/*.out at render time, the same paper constants, the same measured audio
durations and narration-cue placement. Scene classes must be declared as plain Scene
subclasses named B0X_Name — run.sh finds them by regex.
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
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-16-why-ai-confidently-lies")
_parent = Path(__file__).resolve().parent.parent / "scenes.py"
if not _parent.is_file() or not (_parent.parent / "py").is_dir():
    _parent = _REEL / "scenes.py"
_spec = importlib.util.spec_from_file_location("landscape_scenes", _parent)
L = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(L)

# Pango kerns small Text badly at 4K portrait sizes. Every Text here is built at 3x and
# scaled down; the call sites keep the Text(...) form so Gate W still reads them.
_PangoText = Text
_REAL_MANIM = getattr(_PangoText, "__module__", "").startswith("manim.mobject")


def Text(s, font_size=48, **kw):
    if not _REAL_MANIM:  # Gate A's stand-in Manim (no-op scale()): give it the true visual size
        return _PangoText(s, font_size=font_size, **kw)
    return _PangoText(s, font_size=font_size * 3, **kw).scale(1 / 3)


CREAM, INK, TERRACOTTA, SEC, RULE_C, PALE, MONO = L.CREAM, L.INK, L.TERRACOTTA, L.SEC, L.RULE_C, L.PALE, L.MONO
itext, _w = L.itext, L._w
SAFE_X = 1.9     # layout edge: 0.05 inside the ±1.95 portrait safe area (Gate B is strict at the edge)


def wrap(text, n):
    out, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            out.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    out.append(cur)
    return out


def fit(m, w=2 * SAFE_X):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def handle(scene):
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


def lines(strs, size, color=INK, font=None, weight="NORMAL", buff=0.06, align=LEFT):
    kw = {"font": font} if font else {}
    return VGroup(*[Text(s, color=color, font_size=size, weight=weight, **kw) for s in strs]
                  ).arrange(DOWN, buff=buff, aligned_edge=align)


def title(t, subs):
    g = VGroup(Text(t, color=INK, font_size=30, weight="BOLD"),
               lines(subs, 13, SEC, font=MONO, buff=0.04, align=ORIGIN)).arrange(DOWN, buff=0.1)
    return fit(g).move_to([0, 3.0, 0])


def stamp(word, size=22, angle=4):
    t = Text(word, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=4, buff=0.08, corner_radius=0.05)
    return fit(VGroup(b, t).rotate(angle * DEGREES))


def receipt(fname, label, y=3.25):
    f = Text(fname, font=MONO, color=SEC, font_size=14)
    ch = Text(label, font=MONO, color=TERRACOTTA, font_size=12, weight="BOLD")
    box = SurroundingRectangle(ch, color=TERRACOTTA, stroke_width=2, buff=0.06, corner_radius=0.04)
    return fit(VGroup(f, VGroup(box, ch)).arrange(RIGHT, buff=0.16).move_to([0, y, 0]))


def bar(value, vmax, width, color, h=0.22):
    return Rectangle(width=max(0.03, width * value / vmax), height=h, stroke_width=0,
                     fill_color=color, fill_opacity=1)




def chip(s, size=12):
    t = Text(s, font=MONO, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=2, buff=0.06, corner_radius=0.04)
    return fit(VGroup(b, t))


def tile(s, size=20, pad=0.07, minw=0.3):
    t = Text(s, color=INK, font_size=size, font=MONO, weight="BOLD")
    ref = Text("bdy", font_size=size, font=MONO, weight="BOLD").height
    b = RoundedRectangle(width=max(t.width + 2 * pad, minw), height=ref + 2 * pad + 0.06,
                         corner_radius=0.05, stroke_color=INK, stroke_width=2,
                         fill_color=PALE, fill_opacity=0)
    t.move_to(b)
    return VGroup(b, t)


def tiles(parts, size=20, buff=0.06):
    return fit(VGroup(*[tile(p.replace(" ", "␣"), size) for p in parts]).arrange(RIGHT, buff=buff))


def column(items, top=2.85, buff=0.16):
    """Stack items top-down from y=top, left-aligned at the safe edge, scaled to fit the width."""
    col = VGroup(*items).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    fit(col)
    col.move_to([0, top - col.height / 2, 0]).align_to([-SAFE_X, 0, 0], LEFT)
    return col


def pct(p):
    return f"{round(p)}%"


def chunks(parts, size=18, low=None, buff=0.07):
    row = VGroup()
    for s, p in parts:
        t = tile(s.strip(), size)
        hot = low is not None and p < low
        if hot:
            t[0].set_stroke(TERRACOTTA, width=3)
        n = Text(pct(p), color=TERRACOTTA if hot else SEC, font_size=10, font=MONO,
                 weight="BOLD" if hot else "NORMAL").next_to(t, DOWN, buff=0.05)
        row.add(VGroup(t, n))
    return fit(row.arrange(RIGHT, buff=buff, aligned_edge=UP))


def mark(sym, label, color=INK, size=14):
    return VGroup(Text(sym, color=color, font_size=size + 4, weight="BOLD"),
                  Text(label, color=color, font_size=size)).arrange(RIGHT, buff=0.1)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_SameTone(Scene):
    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("ask.out", "LLAMA3.2 · ON MY LAPTOP · TEMP 0"))
        pap = Text(f"“{L.PAPER}” (2017)", color=INK, font_size=20, weight="BOLD")
        q1 = Text("Q: its arXiv ID?", color=INK, font_size=15, font=MONO, weight="BOLD")
        l1 = Text("“…" + L.ARX_LEAD, color=SEC, font_size=13, font=MONO)
        i1 = Text(L.ARX_ID + ".”", color=INK, font_size=26, font=MONO, weight="BOLD")
        ok = mark("✓", "arXiv: that's the paper")
        q2 = Text("Q: its DOI?", color=INK, font_size=15, font=MONO, weight="BOLD")
        q2b = Text("(a paper's permanent ID)", color=SEC, font_size=13)
        l2 = Text("“…" + L.DOI_LEAD, color=SEC, font_size=13, font=MONO)
        i2 = Text(L.DOI_ID + "”", color=TERRACOTTA, font_size=19, font=MONO, weight="BOLD")
        st = stamp("doi.org: no such DOI", 20, -3)
        same = lines(["same sentence", "same certainty"], 20, INK, weight="BOLD")
        col = column([pap, q1, l1, i1, ok, q2, q2b, l2, i2, st, same], top=2.75, buff=0.2)
        for m, gap in ((q1, 0.25), (q2, 0.3), (st, 0.15), (same, 0.15)):
            VGroup(*col[list(col).index(m):]).shift(DOWN * gap)
        c.run(FadeIn(pap), rt=0.6)
        c.until("Its archive ID")
        c.run(FadeIn(q1), FadeIn(l1), FadeIn(i1), rt=0.6)
        c.until("Correct")
        c.run(FadeIn(ok), rt=0.4)
        c.until("Its D-O-I")
        c.run(FadeIn(q2), FadeIn(q2b), FadeIn(l2), FadeIn(i2), rt=0.6)
        c.until("The registry says")
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.until("Same certainty")
        c.run(FadeIn(same, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B04 — the odds ────────────────────────────────────────────────────────────

class B04_TheOdds(Scene):
    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("probs.out", "LLAMA.CPP · SAME MODEL FILE"))
        wl = Text("wording", color=SEC, font_size=15, weight="BOLD")
        wr = chunks(L.TITLE_CH)
        wn = lines(["most chunks ≥ 90% in both answers",
                    f"({L.WORD_HI[0]} of {L.WORD_N[0]}, {L.WORD_HI[1]} of {L.WORD_N[1]})"], 12, SEC)
        al = Text("arXiv ID", color=INK, font_size=17, weight="BOLD")
        ar = chunks(L.ARX_CH, 20)
        at = Text(f"together {L.WHOLE[0]}%", color=INK, font_size=22, weight="BOLD")
        dl = Text("DOI", color=TERRACOTTA, font_size=17, weight="BOLD")
        d1 = chunks(L.DOI_CH[:7], 20, low=90)
        d2 = chunks(L.DOI_CH[7:], 20, low=90)
        dt = Text(f"together {L.WHOLE[1]}%", color=TERRACOTTA, font_size=22, weight="BOLD")
        tell = lines(["in the words,", "you can't tell"], 22, INK, weight="BOLD")
        col = column([wl, wr, wn, al, ar, at, dl, d1, d2, dt, tell], top=2.85, buff=0.12)
        for m, gap in ((al, 0.15), (dl, 0.15), (tell, 0.12)):
            VGroup(*col[list(col).index(m):]).shift(DOWN * gap)
        c.run(FadeIn(wl), FadeIn(wr), FadeIn(wn), rt=0.7)
        c.until("The archive ID's chunks")
        c.run(FadeIn(al), LaggedStart(*[FadeIn(x, shift=DOWN * 0.05) for x in ar], lag_ratio=0.2), rt=1.0)
        c.until("together, ninety-one")
        c.run(FadeIn(at, scale=1.2), rt=0.4)
        c.until("Six of the D-O-I's")
        c.run(FadeIn(dl), LaggedStart(*[FadeIn(x, shift=DOWN * 0.05) for x in [*d1, *d2]], lag_ratio=0.1), rt=1.2)
        c.until("together, four point four")
        c.run(FadeIn(dt, scale=1.2), rt=0.4)
        c.until("In the words")
        c.run(FadeIn(tell, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B05 — how it writes ───────────────────────────────────────────────────────

class B05_HowItWrites(Scene):
    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("probs.out", "ONE REAL STEP"))
        rl = Text("next chunk after “10.”", color=SEC, font_size=14)
        rk = VGroup(*[VGroup(Text(s, color=TERRACOTTA if k == 0 else INK, font_size=20, font=MONO, weight="BOLD"),
                             Text(pct(p), color=SEC, font_size=14, font=MONO)).arrange(RIGHT, buff=0.2)
                      for k, (s, p) in enumerate(L.RANKED)]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        more = Text("… every other chunk", color=SEC, font_size=12)
        steps = VGroup(*[Text(s, color=INK, font_size=18, weight="BOLD") for s in
                         ["rank every next chunk", "↓ pick a likely one", "↓ add it", "↓ repeat"]]
                       ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        miss = VGroup()
        for s in ["✗ look it up", "✗ check it"]:
            miss.add(Text(s, color=TERRACOTTA, font_size=18, weight="BOLD"))
        miss.arrange(RIGHT, buff=0.4)
        ml = Text("missing steps", color=TERRACOTTA, font_size=13, weight="BOLD")
        pre = lines([f"{L.DOI_PREFIX} is a real prefix:", L.PREFIX_OWNER, "the shape of a DOI, not this one"], 13, INK)
        h = VGroup(Text("hallucination", color=TERRACOTTA, font_size=22, weight="BOLD"),
                   itext(f"“{L.HUANG}”", 12, SEC), Text("Huang et al. 2023", color=SEC, font_size=11, font=MONO)
                   ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        nl = lines(["not lying on purpose:", "no step checks"], 18, INK, weight="BOLD")
        col = column([rl, rk, more, steps, miss, ml, pre, h, nl], top=2.85, buff=0.15)
        for m, gap in ((steps, 0.15), (miss, 0.15), (pre, 0.1), (h, 0.1), (nl, 0.1)):
            VGroup(*col[list(col).index(m):]).shift(DOWN * gap)
        c.run(FadeIn(rl), FadeIn(rk), FadeIn(more), rt=0.6)
        c.until("pick a likely chunk")
        c.run(FadeIn(steps[0]), FadeIn(steps[1]), rt=0.5)
        c.until("add it")
        c.run(FadeIn(steps[2]), rt=0.4)
        c.until("repeat")
        c.run(FadeIn(steps[3]), rt=0.4)
        c.until("Nothing looks it up")
        c.run(FadeIn(miss[0]), rt=0.35)
        c.until("nothing checks it")
        c.run(FadeIn(miss[1]), FadeIn(ml), rt=0.35)
        c.until("It learned what")
        c.run(FadeIn(pre), rt=0.5)
        c.until("Researchers call this")
        c.run(FadeIn(h), rt=0.5)
        c.until("It isn't lying")
        c.run(FadeIn(nl), rt=0.4)
        c.pad()


# ── B06 — the fork ────────────────────────────────────────────────────────────

class B06_TheFork(Scene):
    def construct(self):
        c = Clock(self, "B06")
        self.add(receipt("probs.out", "THE CHUNK BEFORE THE DOI"))
        s = fit(Text("“…by Vaswani et al. is", color=INK, font_size=22, font=MONO)).move_to([0, 2.0, 0])
        up = VGroup(Text(":", color=INK, font_size=30, font=MONO, weight="BOLD"),
                    Text(pct(L.FORK_GO), color=INK, font_size=24, weight="BOLD")).arrange(RIGHT, buff=0.15).move_to([-1.0, 0.6, 0])
        dn = VGroup(Text("not", color=TERRACOTTA, font_size=26, font=MONO, weight="BOLD"),
                    Text(pct(L.FORK_NOT), color=TERRACOTTA, font_size=24, weight="BOLD")).arrange(RIGHT, buff=0.15).move_to([1.0, 0.6, 0])
        au = Arrow(s.get_bottom() + LEFT * 0.3, up.get_top(), color=INK, stroke_width=4, buff=0.12, tip_length=0.14)
        ad = DashedVMobject(Arrow(s.get_bottom() + RIGHT * 0.3, dn.get_top(), color=TERRACOTTA, stroke_width=4,
                                  buff=0.12, tip_length=0.14))
        dt = lines(["“is not …”", "voicing doubt"], 13, TERRACOTTA).next_to(dn, DOWN, buff=0.15)
        ut = VGroup(Text("taken →", color=SEC, font_size=13),
                    fit(Text(L.DOI_ID, color=INK, font_size=16, font=MONO, weight="BOLD"))
                    ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([0, -0.85, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        n = lines(["one chunk:", "doubt nearly as likely", "as going ahead"], 22, INK, weight="BOLD").move_to([0, -2.3, 0])
        c.run(FadeIn(s), rt=0.6)
        c.until("the word not")
        c.run(Create(ad), FadeIn(dn), rt=0.6)
        c.run(FadeIn(dt), rt=0.3)
        c.until("A colon")
        c.run(GrowArrow(au), FadeIn(up), rt=0.5)
        c.run(FadeIn(ut), rt=0.3)
        c.until("At that one chunk")
        c.run(FadeIn(n, shift=UP * 0.1), rt=0.5)
        c.pad()


# ── B09 — ten draws ───────────────────────────────────────────────────────────

def drawlist(rows, head, size=17, gap=0.16):
    h = Text(head, color=INK, font_size=22, weight="BOLD")
    g = VGroup()
    for _, i, n in rows:
        if i == "None":
            r = VGroup(Text("—", color=SEC, font_size=size, font=MONO), Text("no ID given", color=SEC, font_size=size - 2))
        elif n in (L.PAPER, "exists"):
            r = VGroup(Text(i, color=INK, font_size=size, font=MONO, weight="BOLD"),
                       Text("✓", color=INK, font_size=size + 2, weight="BOLD"))
        else:
            r = VGroup(Text(i, color=TERRACOTTA, font_size=size, font=MONO, weight="BOLD"),
                       Text("✗", color=TERRACOTTA, font_size=size + 2, weight="BOLD"))
        g.add(r.arrange(RIGHT, buff=0.15))
    g.arrange(DOWN, buff=gap, aligned_edge=LEFT)
    return h, g


class B09_TenDraws(Scene):
    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("draws.out", "10 DRAWS EACH · EVERY ID LOOKED UP"))
        h1, g1 = drawlist(L.D_ARX, "arXiv ID × 10", 15, 0.07)
        s1 = Text(f"{L.ARX_RIGHT} of 10 right", color=INK, font_size=22, weight="BOLD")
        top = column([h1, g1, s1], top=2.85, buff=0.15)
        c.run(FadeIn(h1), LaggedStart(*[FadeIn(r) for r in g1], lag_ratio=0.12), rt=1.4)
        c.run(FadeIn(s1), rt=0.4)

        c.until("The four wrong ones")
        bl = lines(["the 4 wrong IDs are real papers,", "about other things:"], 13, SEC)
        tl = VGroup()
        for i, n in L.ARX_WRONG:
            tl.add(VGroup(Text(i, color=TERRACOTTA, font_size=13, font=MONO, weight="BOLD"),
                          VGroup(*[itext(x, 11, INK) for x in wrap(n, 40)]).arrange(DOWN, buff=0.02, aligned_edge=LEFT)
                          ).arrange(DOWN, buff=0.03, aligned_edge=LEFT))
        tl.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        bot = column([bl, tl], top=top.get_bottom()[1] - 0.25, buff=0.1)
        room = top.get_bottom()[1] - 0.25 - (-3.0)     # stop above the handle
        if bot.height > room:
            bot.scale_to_fit_height(room).align_to([-SAFE_X, 0, 0], LEFT).align_to([0, top.get_bottom()[1] - 0.25, 0], UP)
        c.run(FadeIn(bot), rt=0.6)

        c.until("The D-O-I")
        h2, g2 = drawlist(L.D_DOI, "DOI × 10")
        s2 = Text(f"{len(set(L.DOI_GIVEN))} different · {L.DOI_REAL} exist", color=TERRACOTTA, font_size=26, weight="BOLD")
        column([h2, g2, s2], top=2.8, buff=0.3)
        c.run(FadeOut(top), FadeOut(bot), rt=0.3)
        c.run(FadeIn(h2), LaggedStart(*[FadeIn(r) for r in g2], lag_ratio=0.12), rt=1.4)
        c.until("Not one exists")
        c.run(FadeIn(s2, scale=1.2), rt=0.5)
        c.pad()


# ── B10 — why it shows ────────────────────────────────────────────────────────

class B10_TheyScatter(Scene):
    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("draws.out", "WHERE THE 10 ANSWERS LANDED"))
        counts = {}
        for _, i, _n in L.D_ARX:
            counts[i] = counts.get(i, 0) + 1
        h1 = fit(Text("arXiv ID: knows it → answers agree", color=INK, font_size=15, weight="BOLD")).move_to([0, 2.7, 0])
        cA = [0, 1.75, 0]
        main = Dot(cA, radius=0.07 + 0.025 * counts[L.ARX_ID], color=INK)
        ml = Text(f"{L.ARX_ID} × {counts[L.ARX_ID]}", color=INK, font_size=12, font=MONO, weight="BOLD").next_to(main, RIGHT, buff=0.15)
        offs = [(-1.4, 0.55), (1.4, 0.55), (-1.3, -0.55), (1.4, -0.55)]
        od = VGroup(*[Dot([cA[0] + dx, cA[1] + dy, 0], radius=0.07, color=TERRACOTTA)
                      for (dx, dy), _ in zip(offs, [k for k in counts if k != L.ARX_ID])])
        c.until("its answers agree")
        c.run(FadeIn(h1), GrowFromCenter(main), FadeIn(ml), FadeIn(od), rt=0.7)

        c.until("When it's guessing")
        h2 = fit(Text(f"DOI: guessing → {len(set(L.DOI_GIVEN))} different answers", color=TERRACOTTA,
                      font_size=15, weight="BOLD")).move_to([0, 0.75, 0])
        cB = [0, -0.25, 0]
        spots = [(-1.5, 0.5), (-0.5, 0.65), (0.6, 0.55), (1.5, 0.3), (-1.6, -0.2), (1.6, -0.35),
                 (-0.9, -0.6), (0.1, -0.45), (1.0, -0.7)]
        sd = VGroup(*[Dot([cB[0] + dx, cB[1] + dy, 0], radius=0.07, color=TERRACOTTA) for dx, dy in spots[:len(L.DOI_GIVEN)]])
        c.run(FadeIn(h2), LaggedStart(*[GrowFromCenter(d) for d in sd], lag_ratio=0.1), rt=0.9)

        c.until("researchers use that")
        q = VGroup(VGroup(*[itext(x, 12, INK) for x in wrap("“" + L.SELFCHECK + "”", 40)]).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                   chip("SelfCheckGPT · Manakul et al. 2023")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        column([q], top=-1.35)
        c.run(FadeIn(q), rt=0.5)

        c.until("Nothing in the process")
        ln = VGroup(Text("nothing checks facts", color=INK, font_size=17, weight="BOLD"),
                    Text("nothing in the words shows it", color=INK, font_size=17, weight="BOLD"),
                    lines(["the only trace: odds it never shows", f"({L.WHOLE[0]}% vs {L.WHOLE[1]}%)"], 17, TERRACOTTA, weight="BOLD"))
        ln.arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        column([ln], top=-1.35)
        c.run(FadeOut(q), FadeIn(ln[0]), rt=0.4)
        c.until("nothing in the words")
        c.run(FadeIn(ln[1]), rt=0.4)
        c.until("the only trace")
        c.run(FadeIn(ln[2]), rt=0.4)
        c.pad()


# ── B11 — why it guesses ──────────────────────────────────────────────────────

class B11_WhyItGuesses(Scene):
    def construct(self):
        c = Clock(self, "B11")
        lab = lines(["illustration:", "most tests score like this"], 17, TERRACOTTA, weight="BOLD")
        rows = VGroup()
        for a, b, col_ in [("right answer", "1 point", INK), ("wrong answer", "0", SEC), ("“I don't know”", "0", SEC)]:
            t = Text(a, color=INK, font_size=19, weight="BOLD")
            v = Text(b, color=col_, font_size=19, weight="BOLD")
            rows.add(VGroup(t, v))
        verdict = lines(["so guessing beats", "admitting doubt"], 20, TERRACOTTA, weight="BOLD")
        q = VGroup(VGroup(*[itext(x, 14, INK) for x in wrap(f"“{L.KALAI}”", 30)]).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                   chip("Kalai et al. 2025 · OpenAI & Georgia Tech")).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        rows.arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        exam = column([lab, rows, verdict, q], top=2.7, buff=0.35)
        for r in rows:
            r[1].move_to([0, r[0].get_y(), 0]).align_to([0.85, 0, 0], LEFT)
        c.until("training and testing reward")
        c.run(FadeIn(lab), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3), rt=0.5)
        c.until("like an exam")
        c.run(FadeIn(verdict), FadeIn(q), rt=0.6)

        c.until("And it's not just")
        hd = lines(["citations ChatGPT made up,", "in one study"], 20, INK, weight="BOLD")
        bars = VGroup()
        for m, v in L.WW.items():
            n = Text(m, color=INK, font_size=17, weight="BOLD")
            b = bar(v, 100, 3.0, TERRACOTTA if m == "GPT-4" else INK, h=0.42)
            vv = Text(f"{v}%", color=INK, font_size=20, weight="BOLD").next_to(b, RIGHT, buff=0.12)
            bars.add(VGroup(n, VGroup(b, vv)).arrange(DOWN, buff=0.08, aligned_edge=LEFT))
        bars.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        src = VGroup(lines([f"{L.WW_N} citations in short literature", "reviews written by GPT-3.5 and GPT-4"], 12, SEC),
                     chip("Walters & Wilder, Scientific Reports 2023")).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        cit = column([hd, bars, src], top=1.9, buff=0.55)
        c.run(FadeOut(exam), rt=0.3)
        c.run(FadeIn(hd), FadeIn(bars[0][0]), GrowFromEdge(bars[0][1][0], LEFT), FadeIn(bars[0][1][1]), rt=0.6)
        c.until("nearly one in five")
        c.run(FadeIn(bars[1][0]), GrowFromEdge(bars[1][1][0], LEFT), FadeIn(bars[1][1][1]), FadeIn(src), rt=0.6)
        c.pad()


# ── B12 — SUMMARY ─────────────────────────────────────────────────────────────

class B12_CheckIt(Scene):
    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("ask.out", "SAME PROCESS"))
        src = Text("pick · add · repeat", color=INK, font_size=22, weight="BOLD").move_to([0, 2.4, 0])
        box = SurroundingRectangle(src, color=INK, stroke_width=3, buff=0.15, corner_radius=0.06)
        a1 = VGroup(Text(L.ARX_ID, color=INK, font_size=16, font=MONO, weight="BOLD"),
                    Text("✓ true", color=INK, font_size=16, weight="BOLD")).arrange(RIGHT, buff=0.2)
        a2 = VGroup(fit(Text(L.DOI_ID, color=TERRACOTTA, font_size=16, font=MONO, weight="BOLD")),
                    Text("✗ invented", color=TERRACOTTA, font_size=16, weight="BOLD")).arrange(DOWN, buff=0.06)
        both = VGroup(a1, a2).arrange(DOWN, buff=0.3).move_to([0, 0.95, 0])
        frame = SurroundingRectangle(both, color=RULE_C, stroke_width=2, buff=0.12, corner_radius=0.06)
        ar1 = Arrow(box.get_bottom(), frame.get_top(), color=SEC, stroke_width=3, buff=0.04, tip_length=0.12)
        c.run(Create(box), FadeIn(src), rt=0.6)
        c.until("come from the same process")
        c.run(GrowArrow(ar1), rt=0.3)
        c.run(Create(frame), FadeIn(a1), rt=0.4)
        c.run(FadeIn(a2), rt=0.4)

        c.until("sounding sure is not evidence")
        ev = Text("sounding sure ≠ evidence", color=INK, font_size=24, weight="BOLD")
        fit(ev).move_to([0, -0.45, 0])
        ul = Line(ev.get_corner(DL) + DOWN * 0.08, ev.get_corner(DR) + DOWN * 0.08, color=TERRACOTTA, stroke_width=3)
        c.run(FadeIn(ev, shift=UP * 0.1), rt=0.5)
        c.run(Create(ul), rt=0.3)

        c.until("check the source")
        fl = Text("for IDs, quotes, numbers:", color=SEC, font_size=14)
        hab = VGroup(chip("check the source: doi.org · arXiv", 14), chip("ask twice", 14),
                     chip("give it the source to read", 14), chip("(RAG · week 13)", 12))
        hab.arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        column([fl, hab], top=-1.0, buff=0.15)
        c.run(FadeIn(fl), FadeIn(hab[0]), rt=0.4)
        c.until("ask twice")
        c.run(FadeIn(hab[1]), rt=0.3)
        c.until("hand it the source")
        c.run(FadeIn(hab[2]), FadeIn(hab[3]), rt=0.3)
        c.pad()
