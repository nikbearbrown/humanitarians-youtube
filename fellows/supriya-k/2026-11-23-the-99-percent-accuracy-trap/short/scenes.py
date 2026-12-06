"""scenes.py — portrait (9:16) Manim scenes for the-99-percent-accuracy-trap/short.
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
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-23-the-99-percent-accuracy-trap")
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


B, CUTS, BEST = L.BASE, L.CUTS, L.BEST


def pbox(label, value, color=INK, w=1.65, h=1.0):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.06, stroke_color=color, stroke_width=3, fill_opacity=0)
    v = Text(f"{value:,}", color=color, font_size=28, weight="BOLD")
    l = Text(label, color=color, font_size=13)
    VGroup(v, l).arrange(DOWN, buff=0.06).move_to(r)
    return VGroup(r, v, l)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_NeverSaysFraud(Scene):
    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("data.out", "ULB / WORLDLINE · REAL CARD DATA · 2013"))
        h1 = Text(f"{L.N_ALL:,} transactions", color=INK, font_size=24, weight="BOLD")
        h2 = Text(f"{L.N_FRAUD} fraud", color=TERRACOTTA, font_size=24, weight="BOLD")
        cols, rows = 30, 20
        n = cols * rows
        n_fraud = max(1, round(n * L.N_FRAUD / L.N_ALL))
        grid = VGroup(*[Square(0.095, stroke_color=SEC, stroke_width=1, fill_opacity=0) for _ in range(n)])
        grid.arrange_in_grid(rows=rows, cols=cols, buff=0.03)
        for sq in grid[-n_fraud:]:
            sq.set_fill(TERRACOTTA, opacity=1).set_stroke(TERRACOTTA, width=1)
        key = lines([f"each square ≈ {L.N_ALL // n:,} transactions", f"fraud ≈ {n_fraud} square (about {L.SHARE[:4]}%)"], 12, SEC)
        m = Text("a model that never says fraud:", color=INK, font_size=17)
        acc = Text(f"{B['acc']}% accurate", color=INK, font_size=30, weight="BOLD")
        st = stamp(f"caught {B['TP']} of {B['of']}", 22, -3)
        col = column([h1, h2, grid, key, m, acc, st], top=2.95, buff=0.14)
        VGroup(*col[list(col).index(m):]).shift(DOWN * 0.1)
        c.run(FadeIn(h1), rt=0.5)
        c.until("four hundred ninety-two")
        c.run(FadeIn(h2), FadeIn(grid, lag_ratio=0.002), rt=1.0)
        c.run(FadeIn(key), rt=0.3)
        c.until("A model that never says fraud")
        c.run(FadeIn(m), rt=0.4)
        c.until("ninety-nine point eight three")
        c.run(FadeIn(acc, scale=1.2), rt=0.5)
        ul = Line(acc.get_corner(DL) + DOWN * 0.06, acc.get_corner(DR) + DOWN * 0.06, color=INK, stroke_width=3)
        c.run(Create(ul), rt=0.3)
        c.until("It catches none")
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        c.pad()


# ── B04 — four boxes ──────────────────────────────────────────────────────────

class B04_FourBoxes(Scene):
    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("baseline.out", f"TEST: {L.N_TEST:,} · {L.N_TEST_FRAUD} FRAUD"))
        lab = Text("the four boxes: a “confusion matrix”", color=SEC, font_size=13).move_to([0, 2.6, 0])
        X1, X2, Y1, Y2 = -0.75, 1.02, 0.95, -0.2
        tl = pbox("legit, passed", B["TN"]).move_to([X1, Y1, 0])
        tr = pbox("false alarms", B["FP"]).move_to([X2, Y1, 0])
        bl = pbox("fraud, missed", B["FN"], TERRACOTTA).move_to([X1, Y2, 0])
        br = pbox("fraud, caught", B["TP"]).move_to([X2, Y2, 0])
        h1 = lines(["model said:", "legit"], 12, SEC, weight="BOLD", align=ORIGIN).next_to(tl, UP, buff=0.1)
        h2 = lines(["model said:", "fraud"], 12, SEC, weight="BOLD", align=ORIGIN).next_to(tr, UP, buff=0.1)
        r1 = Text("really legit", color=SEC, font_size=12, weight="BOLD").rotate(PI / 2).next_to(tl, LEFT, buff=0.08)
        r2 = Text("really fraud", color=TERRACOTTA, font_size=12, weight="BOLD").rotate(PI / 2).next_to(bl, LEFT, buff=0.08)
        st = stamp("every one let through", 20, -3).move_to([0, -1.55, 0])
        c.run(FadeIn(lab), FadeIn(h1), FadeIn(h2), FadeIn(r1), FadeIn(r2), rt=0.6)
        c.until("Over eighty-five thousand")
        c.run(Create(tl[0]), FadeIn(tl[1:]), rt=0.5)
        c.until("Zero false alarms")
        c.run(Create(tr[0]), FadeIn(tr[1:]), rt=0.4)
        c.until("Zero frauds caught")
        c.run(Create(br[0]), FadeIn(br[1:]), rt=0.4)
        c.until("And a hundred forty-eight")
        c.run(Create(bl[0]), FadeIn(bl[1:]), rt=0.5)
        c.run(FadeIn(st, scale=1.3), rt=0.5)
        sub = lines([f"{B['FN']} real frauds,", "every one let through"], 20, TERRACOTTA, weight="BOLD", align=ORIGIN).move_to([0, -2.5, 0])
        c.run(FadeIn(sub), rt=0.4)
        c.pad()


# ── B05 — why accuracy hides it ───────────────────────────────────────────────

class B05_WhyItHides(Scene):
    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("baseline.out", "THE DO-NOTHING MODEL"))
        f1 = lines(["accuracy =", "right answers ÷ all answers"], 20, INK, weight="BOLD")
        f2 = lines([f"({B['TN']:,} + {B['TP']}) ÷ {L.N_TEST:,}", f"= {B['acc']}%"], 18, INK, font=MONO, weight="BOLD")
        legit = bar(B["TN"], L.N_TEST, 3.8, INK, h=0.4)
        ll = lines([f"the score: {B['TN']:,} legit passed,", f"out of {L.N_TEST:,}: almost all of it"], 13, INK)
        fr = lines([f"all {B['FN']} frauds, missed:", f"just {B['FN'] / L.N_TEST:.2%} of the answers"], 16, TERRACOTTA, weight="BOLD")
        q = VGroup(VGroup(*[itext(x, 12, INK) for x in wrap("“…a model that predicts negative 100% of the time " + L.GOOGLE + ".”", 40)]
                          ).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                   chip("Google, Machine Learning Crash Course")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        col = column([f1, f2, legit, ll, fr, q], top=2.8, buff=0.3)
        c.run(FadeIn(f1), rt=0.6)
        c.until("divided by all answers")
        c.run(FadeIn(f2), rt=0.5)
        c.until("Ninety-nine point eight percent")
        c.run(GrowFromEdge(legit, LEFT), FadeIn(ll), rt=0.6)
        c.until("so getting those right")
        c.run(FadeIn(fr), rt=0.4)
        ul = Line(fr.get_corner(DL) + DOWN * 0.05, fr.get_corner(DR) + DOWN * 0.05, color=TERRACOTTA, stroke_width=2)
        c.run(Create(ul), rt=0.3)
        c.until("Accuracy never asks")
        c.run(FadeIn(q), rt=0.5)
        c.pad()


# ── B06 — the two questions ───────────────────────────────────────────────────

class B06_TwoQuestions(Scene):
    def construct(self):
        c = Clock(self, "B06")
        self.add(receipt("baseline.out", "TWO QUESTIONS"))

        def card(name, q, f, res):
            return VGroup(Text(name, color=INK, font_size=28, weight="BOLD"),
                          lines(wrap(q, 26), 17, INK),
                          lines(f, 15, INK, font=MONO, weight="BOLD"),
                          Text(res, color=TERRACOTTA, font_size=22, weight="BOLD")).arrange(DOWN, buff=0.12, aligned_edge=LEFT)

        rec = card("Recall", "of the real frauds, how many did it catch?",
                   ["caught ÷ real fraud", f"= {B['TP']} ÷ {B['of']}"], f"= {B['rec']:.0f}%")
        pre = card("Precision", "of its alarms, how many were real fraud?",
                   ["real fraud ÷ alarms", f"= {B['TP']} ÷ {B['TP'] + B['FP']}"], "= undefined (no alarms)")
        column([rec, pre], top=2.75, buff=0.7)
        c.until("Recall")
        c.run(FadeIn(rec[0]), FadeIn(rec[1]), rt=0.5)
        c.until("Zero of a hundred")
        c.run(FadeIn(rec[2]), FadeIn(rec[3]), rt=0.4)
        c.until("Precision")
        c.run(FadeIn(pre[0]), FadeIn(pre[1]), rt=0.5)
        c.until("It raised none")
        c.run(FadeIn(pre[2]), FadeIn(pre[3]), rt=0.4)
        c.pad()


# ── B09 — four cutoffs ────────────────────────────────────────────────────────

class B09_FourCutoffs(Scene):
    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("model.out", "LOGISTIC REGRESSION · SAME TEST SET"))
        cards = []
        for r in CUTS:
            head = VGroup(Text(f"cutoff {r['cut'] * 100:g}%", color=INK, font_size=17, weight="BOLD"),
                          Text(f"accuracy {r['acc']:.2f}%", color=INK, font_size=15, font=MONO, weight="BOLD")
                          ).arrange(RIGHT, buff=0.3)
            b1 = bar(r["TP"], L.N_TEST_FRAUD, 2.3, INK, h=0.2)
            n1 = Text(f"caught {r['TP']}", color=INK, font_size=13, weight="BOLD").next_to(b1, RIGHT, buff=0.1)
            b2 = bar(r["FP"], CUTS[-1]["FP"], 2.3, TERRACOTTA, h=0.2)
            n2 = Text(f"{r['FP']} false alarms", color=TERRACOTTA, font_size=13, weight="BOLD").next_to(b2, RIGHT, buff=0.1)
            cards.append(VGroup(head, VGroup(b1, n1), VGroup(b2, n2)).arrange(DOWN, buff=0.08, aligned_edge=LEFT))
        frz = lines([f"accuracy: {min(r['acc'] for r in CUTS):.2f}–{max(r['acc'] for r in CUTS):.2f}%,",
                     "barely moves"], 16, INK, weight="BOLD")
        column([*cards, frz], top=2.8, buff=0.32)
        c.run(*[FadeIn(k[0][0]) for k in cards], rt=0.6)
        c.until("Accuracy barely moves")
        c.run(*[FadeIn(k[0][1]) for k in cards], FadeIn(frz), rt=0.6)
        c.until("But frauds caught climb")
        c.run(*[GrowFromEdge(k[1][0], LEFT) for k in cards], *[FadeIn(k[1][1]) for k in cards], rt=0.8)
        c.until("and false alarms")
        c.run(*[GrowFromEdge(k[2][0], LEFT) for k in cards], *[FadeIn(k[2][1]) for k in cards], rt=0.8)
        c.pad()


# ── B10 — the twist ───────────────────────────────────────────────────────────

class B10_TheTwist(Scene):
    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("model.out + baseline.out", "THE SAME TEST SET"))

        def card(title, r, color):
            g = VGroup(Text(title, color=INK, font_size=17, weight="BOLD"),
                       Text(f"accuracy {r['acc']:.2f}%", color=INK, font_size=19, font=MONO, weight="BOLD"),
                       Text(f"caught {r['TP']} of {r['of']}", color=color, font_size=24, weight="BOLD")
                       ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            return VGroup(SurroundingRectangle(g, color=color, stroke_width=3, buff=0.18, corner_radius=0.06), g)

        a = card("never says fraud", B, TERRACOTTA)
        b = card(f"real model, cutoff {BEST['cut'] * 100:g}%", BEST, INK)
        cmp_ = Text(f"{B['acc']:.2f}%  >  {BEST['acc']:.2f}%", color=INK, font_size=22, font=MONO, weight="BOLD")
        st = stamp("accuracy ranks the useless one higher", 15, -3)
        q = VGroup(itext(f"“{L.ULB} of the dataset”", 12, INK), chip("ULB Fraud Detection Handbook"))
        q.arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        column([a, b, cmp_, st, q], top=2.8, buff=0.35)
        c.run(Create(a[0]), FadeIn(a[1]), rt=0.6)
        c.until("The setting that catches")
        c.run(Create(b[0]), FadeIn(b[1]), rt=0.6)
        c.until("scores lower accuracy")
        c.run(FadeIn(cmp_), rt=0.5)
        c.until("By accuracy, the useless")
        c.run(FadeIn(st, scale=1.2), FadeIn(q), rt=0.6)
        c.pad()


# ── B11 — the trade-off ───────────────────────────────────────────────────────

class B11_TradeOff(Scene):
    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("model.out", "THE SAME FOUR CUTOFFS"))
        X0, W, Y0, H = -1.45, 3.2, 0.2, 2.2
        xs = [X0 + W * k / 3 for k in range(4)]
        axis = VGroup(Line([X0, Y0, 0], [X0 + W, Y0, 0], color=SEC, stroke_width=2),
                      Line([X0, Y0, 0], [X0, Y0 + H, 0], color=SEC, stroke_width=2))
        ticks = VGroup(*[Text(f"{r['cut'] * 100:g}%", color=SEC, font_size=11).move_to([x, Y0 - 0.18, 0]) for r, x in zip(CUTS, xs)])
        xl = Text("cutoff (lower = flags more)", color=SEC, font_size=11).move_to([X0 + W / 2, Y0 - 0.42, 0])
        yl = VGroup(Text("100%", color=SEC, font_size=10).next_to([X0, Y0 + H, 0], LEFT, buff=0.08),
                    Text("0%", color=SEC, font_size=10).next_to([X0, Y0, 0], LEFT, buff=0.08))

        def series(key, color):
            pts = [[x, Y0 + H * r[key] / 100, 0] for r, x in zip(CUTS, xs)]
            return (VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(pts),
                    VGroup(*[Dot(p, radius=0.05, color=color) for p in pts]))

        rl, rd = series("rec", INK)
        pl, pd = series("prec", TERRACOTTA)
        rlab = Text(f"recall: {CUTS[0]['rec']:.0f}% → {CUTS[-1]['rec']:.0f}%", color=INK, font_size=17, weight="BOLD")
        plab = Text(f"precision: {CUTS[0]['prec']:.0f}% → {CUTS[-1]['prec']:.0f}%", color=TERRACOTTA, font_size=17, weight="BOLD")
        VGroup(rlab, plab).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([0, -0.85, 0]).align_to([-SAFE_X, 0, 0], LEFT)
        costs = lines(["missed fraud", "⇄ blocked honest customer"], 18, INK, weight="BOLD")
        costs[0].set_color(TERRACOTTA)
        src = VGroup(VGroup(*[itext(x, 12, INK) for x in wrap(f"“{L.INVERSE}”", 36)]).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                     chip("Google, ML Crash Course")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        g = VGroup(costs, src).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        column([g], top=-1.55)
        c.run(Create(axis), FadeIn(ticks), FadeIn(xl), FadeIn(yl), rt=0.6)
        c.until("Catching more fraud")
        c.run(Create(rl), FadeIn(rd), FadeIn(rlab), rt=0.7)
        c.until("and precision falls")
        c.run(Create(pl), FadeIn(pd), FadeIn(plab), rt=0.7)
        c.until("Which cutoff is right")
        c.run(FadeIn(g), rt=0.6)
        c.pad()


# ── B12 — SUMMARY ─────────────────────────────────────────────────────────────

class B12_TwoQuestionsAgain(Scene):
    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("baseline.out + model.out", "FOR RARE EVENTS"))
        q1 = VGroup(lines(["How many of the real", "cases did it catch?"], 24, INK, weight="BOLD"),
                    Text("recall = caught ÷ real cases", color=SEC, font_size=14, font=MONO)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        q2 = VGroup(lines(["How many of its", "alarms were real?"], 24, INK, weight="BOLD"),
                    Text("precision = real ÷ alarms", color=SEC, font_size=14, font=MONO)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        acc = VGroup(lines(["Accuracy", "answers neither."], 28, TERRACOTTA, weight="BOLD"),
                     lines([f"never says fraud: {B['acc']}% accurate,", f"caught {B['TP']} of {B['of']}"], 14, SEC)
                     ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        column([q1, q2, acc], top=2.7, buff=0.6)
        c.until("how many of the real cases")
        c.run(FadeIn(q1), rt=0.5)
        c.until("and how many of its alarms")
        c.run(FadeIn(q2), rt=0.5)
        c.until("Accuracy answers neither")
        c.run(FadeIn(acc, shift=UP * 0.1), rt=0.5)
        c.pad()
