"""scenes.py — portrait (9:16) Manim scenes for why-two-ai-chats-never-give-the-same-answer-twice/short.
Full-length short (no beats cut): all 7 Manim beats re-laid-out for portrait. The frame is
narrow in x (frame_width=4.5, safe ±1.95) and unchanged in y (frame_height=8.0, safe ±3.4),
so every layout is restacked vertically: side-by-side panels stack, long lines wrap.

DATA + TIMING come from the landscape ../scenes.py (imported, not copied): the same sentences, odds
and tallies read from ../py/*.out at render time (with its asserts), the same
quotes, the same measured audio durations and narration-cue placement. Scene classes must be
declared as plain Scene subclasses named B0X_Name — run.sh finds them by regex.
"""
from manim import *
from pathlib import Path
import importlib.util
import numpy as np

# `manim -r 2160,3840` does NOT reset the coordinate frame to portrait — without
# these two lines every scene below renders in the 16:9 default space.
config.frame_width = 4.5
config.frame_height = 8.0

# Import the landscape module for data/timing. run.sh's Gate A/W pre-flights run an
# ISOLATED COPY of this file in a temp dir, so fall back to the reel's real location.
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-12-28-why-two-ai-chats-never-give-the-same-answer-twice")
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


def IText(s, font_size=48, **kw):
    return Text(s, font_size=font_size, slant="ITALIC", **kw)


CREAM, INK, TERRACOTTA, SEC, RULE_C, MONO = L.CREAM, L.INK, L.TERRACOTTA, L.SEC, L.RULE_C, L.MONO
PALE_TXT = L.PALE_TXT
SAFE_X = 1.9     # layout edge: 0.05 inside the ±1.95 portrait safe area (Gate B is strict at the edge)
usd = L.usd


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
    if _REAL_MANIM and m.width > w:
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


def lines(strs, size, color=INK, font=None, weight="NORMAL", buff=0.06, align=LEFT, **kw):
    if font:
        kw["font"] = font
    return VGroup(*[Text(s, color=color, font_size=size, weight=weight, **kw) for s in strs]
                  ).arrange(DOWN, buff=buff, aligned_edge=align)


def mono(s, size, color=INK, weight="NORMAL"):
    return Text(s, color=color, font_size=size, font=MONO, weight=weight)


def receipt(fname, label, y=3.05):
    f = Text(fname, font=MONO, color=SEC, font_size=13)
    ch = Text(label, font=MONO, color=TERRACOTTA, font_size=11, weight="BOLD")
    box = SurroundingRectangle(ch, color=TERRACOTTA, stroke_width=2, buff=0.06, corner_radius=0.04)
    return fit(VGroup(f, VGroup(box, ch)).arrange(DOWN, buff=0.08).move_to([0, y, 0]))


def chip(s, size=11):
    t = Text(s, font=MONO, color=TERRACOTTA, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=TERRACOTTA, stroke_width=2, buff=0.05, corner_radius=0.04)
    return fit(VGroup(b, t))


def quote(q, src, n=30, size=14):
    """A verbatim source line (wrapped) with its source chip underneath."""
    return VGroup(VGroup(*[IText(s, size, color=INK) for s in wrap(q, n)]).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                  chip(src, size - 3)).arrange(DOWN, buff=0.07, aligned_edge=LEFT)


def stamp(word, size=22, angle=4, color=TERRACOTTA):
    t = Text(word, color=color, font_size=size, weight="BOLD")
    b = SurroundingRectangle(t, color=color, stroke_width=4, buff=0.08, corner_radius=0.05)
    return fit(VGroup(b, t).rotate(angle * DEGREES))


def card(m, color=RULE_C, pad=0.14):
    fr = RoundedRectangle(width=m.width + 2 * pad, height=m.height + 2 * pad, corner_radius=0.07,
                          stroke_color=color, stroke_width=2.5).move_to(m)
    return VGroup(fr, m)


def place(m, y, x=None):
    """Centre m at height y; left-align to the safe edge unless x is given."""
    fit(m)
    m.move_to([0, y, 0])
    if x is None:
        m.align_to([-SAFE_X, 0, 0], LEFT)
    else:
        m.move_to([x, y, 0])
    return m


def mark(ok, size=22):
    return Text("✓" if ok else "✗", color=INK if ok else TERRACOTTA, font_size=size, weight="BOLD")


def badge(n, word, color=INK, size=40):
    return VGroup(Text(f"{n} of 10", color=color, font_size=size, weight="BOLD"),
                  Text(word, color=SEC, font_size=16, weight="BOLD")).arrange(RIGHT, buff=0.16)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

def window(title, reply, y, n=26):
    head = Text(title, color=SEC, font_size=14, weight="BOLD")
    q = card(Text(L.QUESTION, color=INK, font_size=16, weight="BOLD"), RULE_C, 0.08)
    body = lines(wrap(reply, n), 17, INK, buff=0.05)
    g = VGroup(head, q, body).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    q.align_to(g, RIGHT)
    fr = RoundedRectangle(width=2 * SAFE_X, height=g.height + 0.4, corner_radius=0.1, stroke_color=RULE_C,
                          stroke_width=2.5).move_to(g)
    g.shift(RIGHT * (fr.get_left()[0] + 0.15 - g.get_left()[0]))
    return VGroup(fr, g).move_to([0, y, 0]), q, body


class B01_Problem(Scene):
    def construct(self):
        c = Clock(self, "B01")
        a, qa, ba = window("chat 1", L.words(L.OCEAN[L.IS_RUNS[0]], 16), 1.95)
        b, qb, bb = window("chat 2", L.words(L.OCEAN[L.COMMA_RUNS[0]], 16), -0.75)
        c.run(FadeIn(a[0]), FadeIn(a[1][0]), FadeIn(qa), rt=0.5)
        c.run(AddTextLetterByLetter(ba[0]), *[FadeIn(l) for l in ba[1:]], rt=1.2)
        c.until("then ask again")
        c.run(FadeIn(b[0]), FadeIn(b[1][0]), FadeIn(qb), rt=0.5)
        c.run(AddTextLetterByLetter(bb[0]), *[FadeIn(l) for l in bb[1:]], rt=1.2)
        neq = Text("≠", color=TERRACOTTA, font_size=60, weight="BOLD").move_to([0, (a.get_bottom()[1] + b.get_top()[1]) / 2, 0])
        c.until("A different answer")
        c.run(FadeIn(neq, scale=1.4), rt=0.4)
        s1 = stamp("broken?", 20, -5, SEC).move_to([-1.15, -2.45, 0])
        s2 = stamp("making things up?", 20, 4, SEC).move_to([0.75, -2.95, 0])
        c.until("Is it broken")
        c.run(FadeIn(s1, scale=1.1), rt=0.3)
        c.until("Making things up")
        c.run(FadeIn(s2, scale=1.1), rt=0.3)
        nei = stamp("neither", 22, 3, INK).move_to([-0.6, -2.55, 0])
        c.until("Neither")
        c.run(s1.animate.set_opacity(0.25), s2.animate.set_opacity(0.25), rt=0.3)
        c.run(FadeOut(s1), FadeOut(s2), FadeIn(nei, scale=1.1), rt=0.3)
        d = L.die(0.75, 5).move_to([1.3, -2.55, 0])
        c.until("It's rolling dice")
        self.add(d)
        c.run(Rotate(d, angle=2 * TAU), rt=0.8)
        lab = stamp("on purpose", 24, -4).move_to([-0.6, -2.55, 0])
        c.until("on purpose")
        c.run(FadeOut(nei), FadeIn(lab, scale=1.1), rt=0.4)
        c.pad()


# ── B04 — OUTPUT, cycle 1 ─────────────────────────────────────────────────────

def run_rows(answers, nwords, comma=()):
    rows = VGroup()
    for i, a in enumerate(answers):
        if comma is None:
            parts = [Text(L.words(a, nwords), color=INK, font_size=15)]
        else:
            head = "The ocean," if i in comma else "The ocean is"
            parts = [Text(head, color=TERRACOTTA if i in comma else INK, font_size=15, weight="BOLD"),
                     Text(L.words(a[len(head):].strip(), nwords), color=INK, font_size=15)]
        rows.add(VGroup(mono(f"run {i + 1:2}", 13, SEC, "BOLD"), *parts).arrange(RIGHT, buff=0.1))
    return rows.arrange(DOWN, buff=0.16, aligned_edge=LEFT)


class B04_TenSentences(Scene):
    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("py/ocean_default.out", "DEFAULT SETTINGS · 10 RUNS"))
        rows = place(run_rows(L.OCEAN, 4, L.COMMA_RUNS), 0.35)
        c.run(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in rows], lag_ratio=0.12), rt=2.0)
        b = place(badge(L.OCEAN_N, "different", TERRACOTTA, 40), 2.35, x=0)
        c.run(FadeIn(b, scale=1.1), rt=0.4)
        c.until("Most start")
        hl = [SurroundingRectangle(rows[i][1], color=INK, stroke_width=2, buff=0.03) for i in L.IS_RUNS]
        t_is = place(Text(f"{len(L.IS_RUNS)} × “The ocean is”", color=INK, font_size=22, weight="BOLD"), -1.75, x=0)
        c.run(*[Create(h) for h in hl], FadeIn(t_is), rt=0.5)
        c.until("A few start")
        hc = [SurroundingRectangle(rows[i][1], color=TERRACOTTA, stroke_width=2, buff=0.03) for i in L.COMMA_RUNS]
        t_c = place(Text(f"{len(L.COMMA_RUNS)} × “The ocean,”", color=TERRACOTTA, font_size=22, weight="BOLD"), -2.2, x=0)
        c.run(*[Create(h) for h in hc], FadeIn(t_c), rt=0.5)
        why = place(Text("why?", color=INK, font_size=40, weight="BOLD"), -2.85, x=0)
        c.until("Why")
        c.run(FadeIn(why, scale=1.2), rt=0.3)
        c.pad()


# ── B07 — the real fork ───────────────────────────────────────────────────────

def hbars(rows, y0, x0=-0.25, maxw=1.7, h=0.34, gap=0.2, colors=None, size=18):
    g = VGroup()
    for k, (tok, p) in enumerate(rows):
        y = y0 - k * (h + gap)
        col = (colors or [INK, TERRACOTTA, SEC])[k]
        lab = mono(L.shown(tok), size, col, "BOLD").move_to([x0 - 0.15, y, 0])
        lab.align_to([x0 - 0.15, 0, 0], RIGHT)
        bar = Rectangle(width=max(0.02, maxw * p / 100), height=h, fill_color=col, fill_opacity=0.9,
                        stroke_width=0).move_to([x0, y, 0]).align_to([x0, 0, 0], LEFT)
        pct = Text(f"{p:.1f}%", color=col, font_size=size - 4, weight="BOLD").next_to(bar, RIGHT, buff=0.1)
        g.add(VGroup(lab, bar, pct))
    return g


class B07_TheFork(Scene):
    def construct(self):
        c = Clock(self, "B07")
        self.add(receipt("py/peek_ocean.out", "THE MODEL'S REAL ODDS"))

        def word(t, sub, col=INK):
            return VGroup(Text(t, color=col, font_size=34, weight="BOLD"), Text(sub, color=col if col != INK else SEC,
                          font_size=13, weight="BOLD")).arrange(DOWN, buff=0.06)

        w1, w2 = word(L.W1[0].strip(), f"{L.W1[1]:.1f}%"), word(L.W2[0].strip(), f"{L.W2[1]:.1f}%")
        blank = word("___", "word 3", TERRACOTTA)
        sent = place(VGroup(w1, w2, blank).arrange(RIGHT, buff=0.25, aligned_edge=DOWN), 2.2, x=0)
        c.run(FadeIn(w1), rt=0.3)
        c.run(FadeIn(w2), rt=0.3)
        c.run(FadeIn(blank), rt=0.3)
        g = hbars(L.FORK, 1.15)
        for row in g:
            row[1].save_state(); row[1].stretch_to_fit_width(0.02).align_to([-0.25, 0, 0], LEFT)
        c.until("Here's the third word")
        c.run(*[FadeIn(r[0]) for r in g], rt=0.3)
        c.run(*[Restore(r[1]) for r in g], *[FadeIn(r[2]) for r in g], rt=1.0)
        flip = stamp("nearly a coin flip", 22, -4).move_to([0, -0.5, 0])
        c.until("Nearly a coin flip")
        c.run(FadeIn(flip, scale=1.1), rt=0.4)
        idea0 = Text("no finished answer stored:", color=SEC, font_size=16, weight="BOLD")
        idea1 = lines(["odds at every word →", "one picked at random,", "weighted by the odds"], 20, INK, weight="BOLD", buff=0.05)
        idea = place(VGroup(idea0, idea1).arrange(DOWN, buff=0.1, aligned_edge=LEFT), -1.75)
        c.until("A model doesn't look up")
        c.run(FadeOut(flip), FadeIn(idea0), rt=0.4)
        c.until("At every word")
        c.run(FadeIn(idea1), rt=0.5)
        ys = [r[1].get_center()[1] for r in g]
        ptr = Triangle(color=INK, fill_opacity=1).scale(0.09).rotate(PI / 2).move_to([max(r[2].get_right()[0] for r in g) + 0.22, ys[0], 0])
        c.until("one is picked at random")
        c.run(FadeIn(ptr), rt=0.2)
        for y in [ys[1], ys[0], ys[2], ys[1], ys[0]]:
            c.run(ptr.animate.move_to([ptr.get_center()[0], y, 0]), rt=0.22)
        c.run(Indicate(g[0], color=INK, scale_factor=1.05), rt=0.5)
        wp = place(chip("strictly: word pieces (“tokens”)", 12), -2.85)
        c.until("Strictly, word pieces")
        c.run(FadeIn(wp), rt=0.4)
        c.until("One different pick here")
        c.run(FadeOut(idea), FadeOut(ptr), FadeOut(wp), FadeOut(g), rt=0.4)
        road_is = place(VGroup(lines(["“The ocean is", "a vast and …”"], 22, INK, weight="BOLD", buff=0.04),
                               Text(f"{len(L.IS_RUNS)} of my 10 runs", color=SEC, font_size=15, weight="BOLD")
                               ).arrange(DOWN, buff=0.08, aligned_edge=LEFT), 0.45)
        road_c = place(VGroup(lines(["“The ocean, covering", "over 70% of …”"], 22, TERRACOTTA, weight="BOLD", buff=0.04),
                              Text(f"{len(L.COMMA_RUNS)} of my 10 runs", color=SEC, font_size=15, weight="BOLD")
                              ).arrange(DOWN, buff=0.08, aligned_edge=LEFT), -1.45)
        origin = blank.get_bottom() + DOWN * 0.1
        a1 = Arrow(origin, road_is[0].get_right() + RIGHT * 0.05, color=INK, stroke_width=5, buff=0.1)
        a2 = Arrow(origin + RIGHT * 0.15, road_c[0].get_corner(UR) + RIGHT * 0.1, color=TERRACOTTA, stroke_width=5, buff=0.1)
        c.run(GrowArrow(a1), GrowArrow(a2), rt=0.6)
        c.until("seven runs went")
        c.run(FadeIn(road_is, shift=DOWN * 0.1), rt=0.4)
        c.until("three went comma")
        c.run(FadeIn(road_c, shift=DOWN * 0.1), rt=0.4)
        c.pad()


# ── B08 — TEMPERATURE ─────────────────────────────────────────────────────────

def vbars(no, yes, base=-0.75, maxh=1.55, x_no=-0.9, x_yes=0.9, w=0.95):
    bn = Rectangle(width=w, height=max(0.02, maxh * no / 100), fill_color=INK, fill_opacity=0.9, stroke_width=0)
    by = Rectangle(width=w, height=max(0.02, maxh * yes / 100), fill_color=TERRACOTTA, fill_opacity=0.9, stroke_width=0)
    bn.move_to([x_no, base, 0], aligned_edge=DOWN); by.move_to([x_yes, base, 0], aligned_edge=DOWN)
    pn = Text(f"{no:.1f}%", color=INK, font_size=26, weight="BOLD").next_to(bn, UP, buff=0.08)
    py = Text(f"{yes:.1f}%", color=TERRACOTTA, font_size=26, weight="BOLD").next_to(by, UP, buff=0.08)
    return VGroup(bn, by, pn, py)


class B08_Temperature(Scene):
    def construct(self):
        c = Clock(self, "B08")
        self.add(receipt("py/reshape.out", "COMPUTED FROM THE REAL ODDS"))
        title = place(Text("temperature", color=INK, font_size=44, weight="BOLD"), 2.45)
        c.run(FadeIn(title), rt=0.5)
        q = place(lines(wrap(f"“{L.HOT_Q}”", 30), 16, INK, weight="BOLD", buff=0.04), 1.85)
        c.until("A yes-or-no question")
        c.run(FadeIn(q), rt=0.5)
        axis = Line([-1.7, -0.75, 0], [1.7, -0.75, 0], color=SEC, stroke_width=3)
        ln = mono("“No”", 18, INK, "BOLD").move_to([-0.9, -0.97, 0])
        ly = mono("“Yes”", 18, TERRACOTTA, "BOLD").move_to([0.9, -0.97, 0])
        note = Text("first word of the answer", color=SEC, font_size=13, weight="BOLD").move_to([0, -1.22, 0])
        bars = vbars(L.RAW[0][1], L.RAW[1][1])
        dx0, dx1, dy = -1.6, 1.6, -1.75
        X = lambda T: dx0 + (T / 2.0) * (dx1 - dx0)
        scale_ = Line([dx0, dy, 0], [dx1, dy, 0], color=SEC, stroke_width=3)
        ticks = VGroup(*[VGroup(Line([X(T), dy - 0.06, 0], [X(T), dy + 0.06, 0], color=SEC, stroke_width=2),
                                mono(f"{T:g}", 13, SEC).move_to([X(T), dy - 0.2, 0])) for T in (0, 0.5, 1, 1.5, 2)])
        needle = Triangle(color=TERRACOTTA, fill_opacity=1).scale(0.1).rotate(PI).move_to([X(1.0), dy + 0.17, 0])
        read = Text("1.0 = the model's raw odds", color=INK, font_size=20, weight="BOLD").move_to([0, -2.4, 0])
        foot = place(VGroup(Text("bars computed from the model's real odds", color=SEC, font_size=13, weight="BOLD"),
                            Text("the app also trims very unlikely words (top-k 40, top-p 0.9)", color=SEC, font_size=12)
                            ).arrange(DOWN, buff=0.05, aligned_edge=LEFT), -2.85)
        c.until("The real odds for")
        c.run(Create(axis), FadeIn(ln), FadeIn(ly), FadeIn(note), rt=0.4)
        c.run(GrowFromEdge(bars[0], DOWN), FadeIn(bars[2]), rt=0.6)
        c.until("Yes, seventeen")
        c.run(GrowFromEdge(bars[1], DOWN), FadeIn(bars[3]), rt=0.5)
        c.run(Create(scale_), FadeIn(ticks), FadeIn(needle), FadeIn(read), FadeIn(foot[0]), rt=0.5)

        def go(T, text, rt=0.7, vals=None):
            no, yes = vals if vals else (L.RESHAPE[T][0][1], next(p for t, p in L.RESHAPE[T] if t == "Yes"))
            r = Text(text, color=INK, font_size=20, weight="BOLD").move_to(read)
            c.run(Transform(bars, vbars(no, yes)), needle.animate.move_to([X(T), dy + 0.17, 0]), Transform(read, r), rt=rt)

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
        tag = stamp("default", 16, -4).next_to(needle, RIGHT, buff=0.1)
        c.run(FadeIn(tag, scale=1.1), FadeIn(foot[1]), rt=0.4)
        c.pad()


# ── B11 — temperature 0 ───────────────────────────────────────────────────────

class B11_SameEveryTime(Scene):
    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("py/ocean_t0.out", "TEMPERATURE 0 · 10 RUNS"))
        rows = place(run_rows(L.OCEAN_T0, 7, comma=None), 0.35)
        c.run(LaggedStart(*[FadeIn(r, shift=DOWN * 0.1) for r in rows], lag_ratio=0.1), rt=1.6)
        b = place(badge(L.OCEAN_T0_N, "distinct", INK, 40), 2.35, x=0)
        c.run(FadeIn(b, scale=1.1), rt=0.4)
        a0 = Text("ran it again →", color=SEC, font_size=18, weight="BOLD")
        a1 = Text("identical ✓", color=INK, font_size=28, weight="BOLD")
        again = place(VGroup(a0, a1).arrange(RIGHT, buff=0.15), -1.85, x=0)
        c.until("I ran it again")
        c.run(FadeIn(a0), rt=0.3)
        c.until("identical, down to")
        c.run(FadeIn(a1, scale=1.1), rt=0.4)
        nodice = stamp("no dice roll", 22, -4).move_to([0, -2.65, 0])
        c.until("No dice roll")
        c.run(FadeIn(nodice, scale=1.1), rt=0.4)
        c.pad()


# ── B12 — which questions wobble ──────────────────────────────────────────────

class B12_WhichWobble(Scene):
    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("py/canberra_*.out · py/count.out", "DEFAULT SETTINGS"))
        lq = place(Text("“What is the capital of Australia?”", color=INK, font_size=16, weight="BOLD"), 2.5)
        c.until("The capital of Australia")
        c.run(FadeIn(lq), rt=0.4)
        cg = hbars(L.CANBERRA[:2], 2.0, x0=-0.35, maxw=1.5, h=0.24, gap=0.12, colors=[INK, SEC], size=16)
        c.until("Canberra, at a")
        c.run(FadeIn(cg), rt=0.6)
        lres = place(VGroup(Text("10 runs → 1 answer", color=INK, font_size=20, weight="BOLD"),
                            Text(L.CAN[0], color=INK, font_size=14)).arrange(DOWN, buff=0.05, aligned_edge=LEFT), 1.05)
        c.until("ten identical answers")
        c.run(FadeIn(lres), rt=0.5)
        div = Line([-SAFE_X, 0.62, 0], [SAFE_X, 0.62, 0], color=RULE_C, stroke_width=2.5)
        rq = place(Text("“Is a hot dog a sandwich?”", color=INK, font_size=16, weight="BOLD"), 0.35)
        c.until("The hot dog")
        c.run(Create(div), FadeIn(rq), rt=0.4)
        cols = 30
        dots = VGroup()
        for k in range(L.N_COUNT):
            r, q = divmod(k, cols)
            dots.add(Dot([-1.81 + q * 0.125, 0.0 - r * 0.125, 0], radius=0.045,
                         color=TERRACOTTA if k >= L.COUNT_DEF["No"] else INK))
        c.until("In three hundred runs")
        c.run(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.004), rt=1.6)
        t1 = VGroup(Text(f"{L.COUNT_DEF['No']} “No”", color=INK, font_size=22, weight="BOLD"),
                    Text(f"{L.COUNT_DEF['Yes']} “Yes”", color=TERRACOTTA, font_size=22, weight="BOLD")).arrange(RIGHT, buff=0.25)
        t2 = Text(f"{100 * L.COUNT_DEF['Yes'] / L.N_COUNT:.1f}% “Yes” (computed from the odds: {L.RESHAPE[0.8][1][1]:.1f}%)",
                  color=SEC, font_size=12)
        tally = place(VGroup(t1, t2).arrange(DOWN, buff=0.06, aligned_edge=LEFT), -1.5)
        c.until("it said yes")
        c.run(FadeIn(tally), rt=0.5)
        m0 = lines(["the dice only matter", "where the model is unsure"], 20, INK, weight="BOLD", buff=0.04)
        m1 = lines(["→ and then the answer", "itself can flip"], 20, TERRACOTTA, weight="BOLD", buff=0.04)
        msg = place(VGroup(m0, m1).arrange(DOWN, buff=0.08, aligned_edge=LEFT), -2.55)
        c.until("The dice only matter")
        c.run(FadeIn(m0), rt=0.5)
        c.until("and then the answer")
        c.run(FadeIn(m1), rt=0.4)
        cav = place(VGroup(lines(["caveat: hosted chatbots can vary", "even at temperature 0", "(server-side, not the dice)"],
                                 16, INK, weight="BOLD", buff=0.04),
                           chip("Thinking Machines Lab, 2025", 11)).arrange(DOWN, buff=0.08, aligned_edge=LEFT), -2.55)
        c.until("One caveat")
        c.run(FadeOut(msg), FadeIn(cav), rt=0.5)
        c.pad()


# ── B13 — SUMMARY ─────────────────────────────────────────────────────────────

class B13_Summary(Scene):
    def construct(self):
        c = Clock(self, "B13")

        def box(t, sub, y, color=INK):
            g = VGroup(Text(t, color=color, font_size=30, weight="BOLD"), Text(sub, color=SEC, font_size=16, weight="BOLD")
                       ).arrange(DOWN, buff=0.08)
            fr = RoundedRectangle(width=3.2, height=1.0, corner_radius=0.1, stroke_color=color, stroke_width=3).move_to(g)
            return VGroup(fr, g).move_to([0, y, 0])

        b1 = box("odds", "at every word", 2.55)
        b2 = box("a dice roll", "weighted by the odds", 1.15)
        b3 = box("temperature", "how loaded the dice are", -0.25, TERRACOTTA)
        a1 = Arrow(b1.get_bottom(), b2.get_top(), color=SEC, stroke_width=4, buff=0.05)
        a2 = Arrow(b2.get_bottom(), b3.get_top(), color=SEC, stroke_width=4, buff=0.05)
        c.until("at every word")
        c.run(FadeIn(b1), rt=0.5)
        c.until("An answer is")
        c.run(GrowArrow(a1), FadeIn(b2), rt=0.8)
        c.until("and temperature sets")
        c.run(GrowArrow(a2), FadeIn(b3), rt=0.6)
        g1 = place(lines(["different answers", "≠ a glitch"], 26, PALE_TXT, weight="BOLD", buff=0.04, align=ORIGIN), -1.35, x=0)
        g2 = place(lines(["= where the model", "was unsure"], 32, TERRACOTTA, weight="BOLD", buff=0.04, align=ORIGIN), -2.45, x=0)
        c.until("Different answers aren't")
        c.run(FadeIn(g1), rt=0.5)
        c.until("They show where")
        c.run(FadeIn(g2, shift=UP * 0.1), rt=0.5)
        c.pad()
