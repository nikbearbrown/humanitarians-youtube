"""scenes.py — portrait (9:16) Manim scenes for why-more-data-doesnt-always-mean-a-better-model/short.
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
_REEL = Path("/Users/supriyakushwaha/Documents/ai1-cli/brutalist.art/projects/2026-11-30-why-more-data-doesnt-always-mean-a-better-model")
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


MED, ONE, SIZES, L_, T_, T3 = L.MED, L.ONE, L.SIZES, L.L_, L.T_, L.T3
SAME_ORDER = [s for b, s in L.TRAIN_PTS if b == L.SAME_BMI]


class PPlot(L.Plot):
    def axes(self, size=11):
        g = VGroup(Line([self.x0, self.y0, 0], [self.x1, self.y0, 0], color=SEC, stroke_width=1.5),
                   Line([self.x0, self.y0, 0], [self.x0, self.y1, 0], color=SEC, stroke_width=1.5))
        for b in (20, 30, 40):
            g.add(Text(str(b), color=SEC, font_size=size).move_to(self.p(b, 0)).shift(DOWN * 0.14))
        for s in (100, 200, 300):
            g.add(Text(str(s), color=SEC, font_size=size).next_to(self.p(18, s), LEFT, buff=0.06))
        g.add(Text("BMI", color=SEC, font_size=size, weight="BOLD").next_to(self.p(42.2, 0), DOWN, buff=0.22).align_to(
            Point(self.p(42.2, 0)), RIGHT))
        g.add(Text("progression score", color=SEC, font_size=size, weight="BOLD").next_to(self.p(18, 350), UP, buff=0.06).align_to(
            Point(self.p(18, 0)), LEFT))
        return g


def pcard(title, a, b, color):
    t = Text(title, color=color, font_size=18, weight="BOLD")
    r1 = VGroup(Text("learned from", color=SEC, font_size=13), Text(f"{a:.1f}", color=INK, font_size=20, weight="BOLD")).arrange(RIGHT, buff=0.15)
    r2 = VGroup(Text("new patients", color=SEC, font_size=13), Text(f"{b:.1f}", color=color, font_size=20, weight="BOLD")).arrange(RIGHT, buff=0.15)
    return VGroup(t, r1, r2).arrange(DOWN, buff=0.06, aligned_edge=LEFT)


# ── B01 — PROBLEM ─────────────────────────────────────────────────────────────

class B01_PerfectThenWrong(Scene):
    def construct(self):
        c = Clock(self, "B01")
        self.add(receipt("data.out", "DIABETES DATA · EFRON ET AL. 2004"))
        head = lines([f"{L.N_PAT} real patients", f"{L.N_MEAS} measurements each",
                      f"score {L.Y_LO:.0f}–{L.Y_HI:.0f} a year later"], 20, INK, weight="BOLD")
        tr, te = ONE[(30, T_)]

        def big(label, value, color):
            g = VGroup(Text(label, color=SEC, font_size=14), Text("average miss", color=SEC, font_size=13),
                       Text(f"{value:.1f}", color=color, font_size=60, weight="BOLD")).arrange(DOWN, buff=0.08)
            return VGroup(SurroundingRectangle(g, color=color, stroke_width=3, buff=0.18, corner_radius=0.06), g)

        a = big("on the 30 patients it learned from", tr, INK)
        b = big(f"on {L.N_TE} patients it hasn't seen", te, TERRACOTTA)
        note = lines(["one model (a tree with no limit),", "all ten measurements"], 12, SEC)
        column([head, a, b, note], top=2.8, buff=0.35)
        c.run(FadeIn(head), rt=0.6)
        c.until("predicts their scores perfectly")
        c.run(Create(a[0]), FadeIn(a[1]), rt=0.6)
        c.until("On patients it hasn't seen")
        c.run(Create(b[0]), FadeIn(b[1]), FadeIn(note), rt=0.6)
        c.pad()


# ── B04 — the picture ─────────────────────────────────────────────────────────

class B04_ThePicture(Scene):
    def construct(self):
        c = Clock(self, "B04")
        self.add(receipt("fit_bmi.out", "REAL FITS · BMI ONLY · 30 TO LEARN FROM"))
        P = PPlot(-1.5, 1.85, -0.35, 2.55)
        ax = P.axes()
        tr = P.dots(L.TRAIN_PTS, 0.045, INK)
        te = P.dots(L.TEST_PTS, 0.018, SEC)
        line = P.curve(L.LINE["curve"], INK, 3.5)
        stair = P.curve(L.TREE["curve"], TERRACOTTA, 2.5)
        l = pcard("straight line", L.LINE["tr"], L.LINE["te"], INK)
        t = pcard("tree, no limit", L.TREE["tr"], L.TREE["te"], TERRACOTTA)
        cards = VGroup(l, t).arrange(RIGHT, buff=0.45, aligned_edge=UP)
        key = Text(f"● the {L.N_TR} it learned from   · the {L.N_TE} held back", color=SEC, font_size=11)
        column([cards, key], top=-1.0, buff=0.3)
        c.run(Create(ax[:2]), FadeIn(ax[2:]), FadeIn(tr), rt=0.8)
        c.until("The line follows the trend")
        c.run(Create(line), rt=0.7)
        c.until("the unlimited tree is a staircase")
        c.run(Create(stair), rt=1.0)
        c.until("On its own thirty patients")
        c.run(FadeIn(l[0]), FadeIn(l[1]), FadeIn(t[0]), FadeIn(t[1]), rt=0.6)
        c.until("On four hundred twelve new patients")
        c.run(FadeIn(te, lag_ratio=0.002), rt=0.8)
        c.run(FadeIn(l[2]), FadeIn(t[2]), FadeIn(key), rt=0.5)
        c.pad()


# ── B05 — noise ───────────────────────────────────────────────────────────────

class B05_Noise(Scene):
    def construct(self):
        c = Clock(self, "B05")
        self.add(receipt("fit_bmi.out", "THREE REAL PATIENTS"))
        P = PPlot(-1.5, 1.85, -0.35, 2.55)
        ax = P.axes()
        tr = P.dots(L.TRAIN_PTS, 0.045, INK)
        stair = P.curve(L.TREE["curve"], TERRACOTTA, 2)
        c.run(Create(ax[:2]), FadeIn(ax[2:]), FadeIn(tr), FadeIn(stair), rt=0.8)
        rings = VGroup(*[Circle(radius=0.11, color=TERRACOTTA, stroke_width=3).move_to(P.p(L.SAME_BMI, s)) for s in SAME_ORDER])
        labs = VGroup(*[Text(f"{s:.0f}", color=TERRACOTTA, font_size=15, weight="BOLD").next_to(r, RIGHT, buff=0.05)
                        for s, r in zip(SAME_ORDER, rings)])
        same = Text(f"same BMI ({L.SAME_BMI:.1f}): " + " · ".join(f"{s:.0f}" for s in SAME_ORDER), color=INK, font_size=18, weight="BOLD")
        n1 = Text("BMI can't explain that: noise", color=TERRACOTTA, font_size=18, weight="BOLD")
        n2 = lines(["a flexible model learns the noise", "as a rule; new patients don't follow it"], 13, INK)
        q = VGroup(Text("That's overfitting.", color=INK, font_size=22, weight="BOLD"),
                   VGroup(*[itext(x, 12, INK) for x in wrap("“…" + L.ISLR + "”", 40)]).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                   chip("ISLR (James et al.), p. 32")).arrange(DOWN, buff=0.07, aligned_edge=LEFT)
        column([same, n1, n2, q], top=-0.85, buff=0.18)
        c.until("exactly the same BMI")
        c.run(Create(rings), rt=0.5)
        c.until("scores of two hundred")
        c.run(FadeIn(labs), FadeIn(same), rt=0.5)
        c.until("BMI can't explain that")
        c.run(FadeIn(n1), rt=0.4)
        c.until("A flexible enough model")
        c.run(FadeIn(n2), rt=0.5)
        c.until("That's overfitting")
        c.run(FadeIn(q), rt=0.5)
        c.pad()


# ── B06 — the honest test ─────────────────────────────────────────────────────

class B06_HonestTest(Scene):
    def construct(self):
        c = Clock(self, "B06")
        self.add(receipt("fit_bmi.out", "TWO PILES OF PATIENTS"))

        def pile(n, cols, color, title, sub):
            dots = VGroup(*[Dot(radius=0.03, color=color) for _ in range(n)]).arrange_in_grid(cols=cols, buff=0.045)
            frame = SurroundingRectangle(dots, color=color, stroke_width=2.5, buff=0.12, corner_radius=0.05)
            t = VGroup(Text(title, color=color, font_size=17, weight="BOLD"), Text(sub, color=color, font_size=12)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            return VGroup(t, VGroup(frame, dots)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)

        a = pile(L.N_TR, 10, INK, f"the {L.N_TR} it learned from", "scoring here measures memory")
        b = pile(L.N_TE, 30, TERRACOTTA, f"the {L.N_TE} it never saw", "scoring here measures skill")
        q = VGroup(VGroup(*[itext(x, 12, INK) for x in wrap("“…" + L.SKL_CV + ".”", 40)]).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                   chip("scikit-learn User Guide, 3.1")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        column([a, b, q], top=2.75, buff=0.4)
        c.run(Create(a[1][0]), FadeIn(a[0]), FadeIn(a[1][1]), rt=0.6)
        c.until("the only honest test")
        c.run(Create(b[1][0]), FadeIn(b[0]), FadeIn(b[1][1]), rt=0.6)
        c.until("A score on its own")
        c.run(FadeIn(q), rt=0.5)
        c.pad()


# ── B09 — more data ───────────────────────────────────────────────────────────

class B09_MoreData(Scene):
    def construct(self):
        c = Clock(self, "B09")
        self.add(receipt("more_data.out", "ALL TEN MEASUREMENTS · MIDDLE OF 50 SPLITS"))
        hdr = lines(["average miss on new patients,", "by patients to learn from"], 14, SEC, weight="BOLD")
        groups = []
        for n in SIZES:
            lab = Text(f"{n} patients", color=INK, font_size=20, weight="BOLD")
            tz = Text(f"tree on its own patients: {MED[(n, T_)][0]:.1f}", color=SEC, font_size=12)
            tb = bar(MED[(n, T_)][1], 70, 2.8, TERRACOTTA, h=0.22)
            tn = Text(f"{MED[(n, T_)][1]:.1f} tree", color=TERRACOTTA, font_size=14, weight="BOLD").next_to(tb, RIGHT, buff=0.08)
            lb = bar(MED[(n, L_)][1], 70, 2.8, INK, h=0.22)
            ln = Text(f"{MED[(n, L_)][1]:.1f} line", color=INK, font_size=14, weight="BOLD").next_to(lb, RIGHT, buff=0.08)
            groups.append(VGroup(lab, tz, VGroup(tb, tn), VGroup(lb, ln)).arrange(DOWN, buff=0.08, aligned_edge=LEFT))
        column([hdr, *groups], top=2.8, buff=0.42)
        c.run(FadeIn(hdr), *[FadeIn(g[0]) for g in groups], rt=0.6)
        c.until("perfect on its own patients")
        c.run(*[FadeIn(g[1]) for g in groups], rt=0.5)
        c.until("On new patients")
        c.run(*[GrowFromEdge(g[2][0], LEFT) for g in groups], *[FadeIn(g[2][1]) for g in groups], rt=0.8)
        c.until("The straight line")
        c.run(*[GrowFromEdge(g[3][0], LEFT) for g in groups], *[FadeIn(g[3][1]) for g in groups], rt=0.8)
        c.pad()


# ── B10 — the catch ───────────────────────────────────────────────────────────

class B10_TheCatch(Scene):
    def construct(self):
        c = Clock(self, "B10")
        self.add(receipt("more_data.out", "MIDDLE OF 50 SPLITS"))
        a, b, l30 = MED[(30, T_)][1], MED[(300, T_)][1], MED[(30, L_)][1]
        s1 = VGroup(lines(["tree, no limit:", "30 → 300 patients"], 20, INK, weight="BOLD"),
                    Text(f"{a:.1f} → {b:.1f}", color=TERRACOTTA, font_size=40, font=MONO, weight="BOLD"),
                    lines(["ten times the data:", f"{a - b:.1f} points better"], 16, INK)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        s2 = VGroup(Text(f"tree with 300: {b:.1f}", color=TERRACOTTA, font_size=22, weight="BOLD"),
                    Text(f"line with 30: {l30:.1f}", color=INK, font_size=22, weight="BOLD")).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        st = stamp("still worse", 22, -4)
        column([s1, s2, st], top=2.6, buff=0.6)
        c.until("Ten times the data")
        c.run(FadeIn(s1), rt=0.6)
        c.until("and it still missed")
        c.run(FadeIn(s2), rt=0.5)
        c.run(FadeIn(st, scale=1.2), rt=0.4)
        c.pad()


# ── B11 — why, and the fix ────────────────────────────────────────────────────

class B11_TheFix(Scene):
    def construct(self):
        c = Clock(self, "B11")
        self.add(receipt("more_data.out", "OWN PATIENTS VS NEW PATIENTS"))

        def gap(name, n, color):
            trv, tev = MED[(n, name)]
            t = Text(f"{name}, {n} patients", color=color, font_size=14, weight="BOLD")
            b1 = bar(max(trv, 0.4), 70, 2.6, SEC, h=0.16)
            n1 = Text(f"own {trv:.1f}", color=SEC, font_size=12).next_to(b1, RIGHT, buff=0.06)
            b2 = bar(tev, 70, 2.6, color, h=0.16)
            n2 = Text(f"new {tev:.1f}", color=color, font_size=12, weight="BOLD").next_to(b2, RIGHT, buff=0.06)
            return VGroup(t, VGroup(b1, n1), VGroup(b2, n2)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)

        lg = VGroup(gap(L_, 30, INK), gap(L_, 300, INK)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        tg = VGroup(gap(T_, 30, TERRACOTTA), gap(T_, 300, TERRACOTTA)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        f = VGroup(lines(["the fix: limit it to 3 levels", " → ".join(f"{MED[(n, T3)][1]:.1f}" for n in SIZES)], 18, INK, weight="BOLD"),
                   VGroup(*[itext(x, 12, INK) for x in wrap("“…" + L.SKL_TREE + "”", 40)]).arrange(DOWN, buff=0.03, aligned_edge=LEFT),
                   chip("scikit-learn User Guide, 1.10")).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        column([lg, tg, f], top=2.8, buff=0.4)
        c.until("The line can't memorize")
        c.run(FadeIn(lg), rt=0.7)
        c.until("The unlimited tree memorizes")
        c.run(FadeIn(tg), rt=0.7)
        c.until("The fix is to limit it")
        c.run(FadeIn(f), rt=0.6)
        c.pad()


# ── B12 — SUMMARY ─────────────────────────────────────────────────────────────

class B12_JudgeOnNew(Scene):
    def construct(self):
        c = Clock(self, "B12")
        self.add(receipt("more_data.out", "WHAT TO TAKE AWAY"))
        l1 = lines(["Judge a model on", "data it hasn't seen."], 26, INK, weight="BOLD")
        l2 = lines(["More data helps a model", "that has to find the pattern."], 20, INK)
        l3 = lines(["A model that can memorize", "everything mostly", "memorizes more."], 22, TERRACOTTA, weight="BOLD")
        ev = lines([f"line {MED[(30, L_)][1]:.1f} → {MED[(300, L_)][1]:.1f}",
                    f"unlimited tree {MED[(30, T_)][1]:.1f} → {MED[(300, T_)][1]:.1f}", "(30 → 300 patients)"], 13, SEC)
        column([l1, l2, l3, ev], top=2.6, buff=0.45)
        ul = Line(l1.get_corner(DL) + DOWN * 0.07, l1.get_corner(DR) + DOWN * 0.07, color=INK, stroke_width=2)
        c.until("So judge a model")
        c.run(FadeIn(l1), rt=0.5)
        c.until("More data helps")
        c.run(FadeIn(l2), rt=0.5)
        c.until("A model that can memorize")
        c.run(FadeIn(l3), FadeIn(ev), rt=0.5)
        c.run(Create(ul), rt=0.3)
        c.pad()
