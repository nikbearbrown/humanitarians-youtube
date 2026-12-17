"""Manim scenes for "Dropout, Training With Missing Pieces" (claude-liam-dropout).

Timing: every reveal is placed on a spoken word from mp3/words.json (align.py).
Numbers and curves: every on-screen value comes from demo/evidence.json (demo/dropout_demo.py).
Each scene ends exactly at its beat's measured audio duration.
Each scene class subclasses Scene directly, one per beat (run.sh finds them by regex).
Geometry is computed with numpy (Plot.p), never read back from mobjects, so the GATE A stub runs it.
Terracotta (SPARK) is used only on shapes (boxes, curves, fills), never on text or arrow tips.
"""
from manim import *
import json
import math
import os
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
# GATE A pre-flights an isolated copy of this file; fall back to the reel folder.
REEL = Path(os.environ.get("ART_REEL", r"C:/Users/anant/stem-films/youtube/claude-liam-dropout"))


def _load(rel):
    for base in (HERE, REEL):
        if (base / rel).exists():
            return json.loads((base / rel).read_text(encoding="utf-8"))
    raise FileNotFoundError(rel)


SHEET = _load("beat_sheet.json")
WORDS = _load("mp3/words.json")
EV = _load("demo/evidence.json")
FPS = WORDS.get("fps", 24)
DUR = {b["beat_id"]: float(b.get("actual_duration_s") or 0) for b in SHEET["beats"]}

# Claude palette (CLAUDE-BRAND.md) — one terracotta moment per beat.
PAGE, INK, SOFT, GHOST, SPARK = "#FAF9F5", "#3D3929", "#73705F", "#A9A491", "#D97757"
SERIF, MONO = "EB Garamond", "PT Mono"
config.background_color = PAGE

# Register the house fonts for this process: Pango does not always see per-user Windows fonts
# (2026-12-06: it had stopped seeing them, and Text fell back to a wide sans). Harmless if already visible.
try:
    import manimpango as _mp
    _FD = Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts"
    for _f in ("EBGaramond-Regular.ttf", "EBGaramond-Medium.ttf", "EBGaramond-Italic.ttf", "PTMono-Regular.ttf"):
        if (_FD / _f).exists():
            _mp.register_font(str(_FD / _f))
except Exception:
    pass


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def cue(bid, phrase, nth=0):
    """Seconds (beat-local) at which `phrase` starts being spoken."""
    words = WORDS["beats"][bid]
    toks = [_norm(w["text"]) for w in words]
    want = [_norm(p) for p in phrase.split()]
    hits = [i for i in range(len(toks) - len(want) + 1) if toks[i:i + len(want)] == want]
    if len(hits) <= nth:
        raise KeyError(f"{bid}: cue {phrase!r} not in narration")
    return words[hits[nth]]["startFrame"] / FPS


class Clock:
    """Narration clock in whole frames (Manim renders ceil(run_time*fps) frames per play/wait)."""

    def __init__(self, scene, bid):
        self.s, self.bid, self.t = scene, bid, 0.0
        scene.camera.background_color = PAGE

    def at(self, t):
        frames = int(np.floor((t - self.t) * FPS + 1e-6))
        if frames >= 1:
            self.s.wait(frames / FPS)
            self.t += frames / FPS
        elif t - self.t < -0.05:
            print(f"[clock] {self.bid}: running {self.t - t:.2f}s late at t={t:.2f}")

    def play(self, *anims, rt=1.0):
        frames = max(1, int(np.ceil(rt * FPS - 1e-6)))
        self.s.play(*anims, run_time=frames / FPS)
        self.t += frames / FPS

    def go(self, phrase, *anims, rt=1.0, nth=0, lead=0.15):
        self.at(max(0.0, cue(self.bid, phrase, nth) - lead))
        self.play(*anims, rt=rt)

    def end(self):
        self.at(DUR[self.bid])


def label(s, size=36, color=INK, font=SERIF):
    return Text(s, font=font, font_size=size, color=color)


def num(s, size=36, color=INK):
    return Text(s, font=MONO, font_size=size, color=color)


def tex(s, size=48, color=INK):
    return MathTex(s, font_size=size, color=color)


def fmt(x, nd=3):
    if x == 0:
        return "0"
    return f"{x:.{nd}f}".rstrip("0").rstrip(".")


def V(v):
    """Any point-like to a float vector (the GATE A geometry stub returns placeholders)."""
    try:
        p = np.array(v, dtype=float)
        return p if p.shape == (3,) else np.zeros(3)
    except (TypeError, ValueError):
        return np.zeros(3)


def box(part, pad=0.4, min_w=0.6, min_h=1.0, color=SPARK, width=6):
    """Rounded spotlight box with a minimum height (never an underline)."""
    w = max(float(getattr(part, "width", 0.5)) + pad, min_w)
    h = max(float(getattr(part, "height", 0.5)) + pad, min_h)
    return RoundedRectangle(width=w, height=h, corner_radius=0.12, color=color,
                            stroke_width=width).move_to(V(part.get_center()).tolist())


def rect_box(x0, y0, x1, y1, color=SPARK, width=6):
    return RoundedRectangle(width=x1 - x0, height=y1 - y0, corner_radius=0.12, color=color,
                            stroke_width=width).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])


class Plot:
    """A data rectangle mapped onto a screen rectangle, in pure numpy (stub-safe)."""

    def __init__(self, x0, x1, y0, y1, xr, yr):
        self.x0, self.x1, self.y0, self.y1, self.xr, self.yr = x0, x1, y0, y1, xr, yr

    def p(self, x, y):
        sx = self.x0 + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.x1 - self.x0)
        sy = self.y0 + (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.y1 - self.y0)
        return np.array([sx, sy, 0.0])

    def P(self, x, y):
        return self.p(x, y).tolist()

    def axes(self, color=INK, width=4):
        return VGroup(Line(self.P(self.xr[0], self.yr[0]), self.P(self.xr[1], self.yr[0]), color=color,
                           stroke_width=width),
                      Line(self.P(self.xr[0], self.yr[0]), self.P(self.xr[0], self.yr[1]), color=color,
                           stroke_width=width))

    def curve(self, xs, ys, color=INK, width=6, opacity=1.0):
        """Polyline through (xs, ys), clipped to the y range: exits are cut at the frame edge."""
        lo, hi = self.yr
        segs, cur = [], []
        for i in range(len(xs)):
            x, y = float(xs[i]), float(ys[i])
            inside = lo <= y <= hi
            if i > 0:
                xp, yp = float(xs[i - 1]), float(ys[i - 1])
                was = lo <= yp <= hi
                if was != inside:
                    edge = hi if (y > hi or yp > hi) else lo
                    xe = xp + (edge - yp) / (y - yp) * (x - xp)
                    cur.append(self.p(xe, edge))
                    if was:
                        segs.append(cur)
                        cur = []
            if inside:
                cur.append(self.p(x, y))
        if cur:
            segs.append(cur)
        g = VGroup()
        for s in segs:
            if len(s) >= 2:
                g.add(VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
                      .set_points_as_corners(s))
        return g


def ticks_x(pl, vals, y, size=32):
    return VGroup(*[num(s, size, SOFT).move_to([V(pl.p(v, pl.yr[0]))[0], y, 0]) for s, v in vals])


def ticks_y(pl, vals, x, size=32):
    return VGroup(*[num(s, size, SOFT).move_to([x, V(pl.p(pl.xr[0], v))[1], 0]) for s, v in vals])


DS = EV["data_show"]
GRID = np.array(DS["grid"])
TRUTH = np.array(DS["truth"])
TRAIN = list(zip(DS["x"], DS["y"]))
SH = EV["main"]["show"]
YR = (-1.8, 1.8)


def dashed(plot, xs, ys, color=SOFT, width=4, n=44):
    return DashedVMobject(plot.curve(xs, ys, color=color, width=width)[0], num_dashes=n)


def data_dots(pl, r=0.08):
    return VGroup(*[Dot(pl.P(x, y), radius=r, color=INK) for x, y in TRAIN])


class Net:
    """A drawn network: 1 input, two hidden columns of `n` neurons, 1 output (standing in for 100 each)."""

    def __init__(self, xs, y0, y1, n=8, r=0.17):
        self.xs, self.n, self.r = xs, n, r
        ys = np.linspace(y1, y0, n)
        mid = (y0 + y1) / 2
        self.pos = [[np.array([xs[0], mid, 0.0])],
                    [np.array([xs[1], y, 0.0]) for y in ys],
                    [np.array([xs[2], y, 0.0]) for y in ys],
                    [np.array([xs[3], mid, 0.0])]]

    def build(self, m1=None, m2=None, edge_w=1.6):
        m1 = m1 if m1 is not None else [1] * self.n
        m2 = m2 if m2 is not None else [1] * self.n
        alive = [[1], list(m1), list(m2), [1]]
        edges, nodes = VGroup(), VGroup()
        for L in range(3):
            for i, a in enumerate(self.pos[L]):
                for j, b in enumerate(self.pos[L + 1]):
                    on = alive[L][i] and alive[L + 1][j]
                    edges.add(Line(a.tolist(), b.tolist(), color=GHOST, stroke_width=edge_w,
                                   stroke_opacity=0.9 if on else 0.0))
        for L in range(4):
            for i, p in enumerate(self.pos[L]):
                if alive[L][i]:
                    nodes.add(Circle(radius=self.r, color=INK, stroke_width=3, fill_color=INK, fill_opacity=1).move_to(p.tolist()))
                else:
                    nodes.add(Circle(radius=self.r, color=GHOST, stroke_width=3, fill_color=PAGE, fill_opacity=1).move_to(p.tolist()))
        return VGroup(edges, nodes)

    def node(self, L, i):
        return self.pos[L][i]


# --------------------------------------------------------------------------- B02
class B02_TooBig(Scene):
    def construct(self):
        c = Clock(self, "B02")
        net = Net((-5.75, -4.6, -3.45, -2.3), -2.0, 2.3, n=8, r=0.15)
        g = net.build(edge_w=1.4)
        n_l = VGroup(label("1 → 100 → 100 → 1", 34), label("10,401 weights", 34, SOFT)).arrange(DOWN, buff=0.12
                                                                                              ).move_to([-4.05, -2.75, 0])
        pl = Plot(-1.3, 5.9, -1.75, 2.75, (-1.05, 1.05), YR)
        ax = pl.axes()
        truth = dashed(pl, GRID, TRUTH)
        dots = data_dots(pl, r=0.085)
        fit = pl.curve(GRID, SH["no_dropout"]["curve_fit"], color=INK, width=6)
        tr = VGroup(label("training error", 36, SOFT), num(fmt(SH["no_dropout"]["train_mse"], 4), 40)
                    ).arrange(RIGHT, buff=0.4).move_to([2.3, -2.35, 0])
        te = VGroup(label("test error · 1,000 fresh points", 36, SOFT), num(fmt(SH["no_dropout"]["test_mse"], 2), 40)
                    ).arrange(RIGHT, buff=0.4).move_to([2.3, -3.0, 0])
        head = label("20 noisy points", 36, SOFT).move_to([2.3, 3.05, 0])

        c.at(0.2)
        c.play(Create(ax), FadeIn(head), rt=0.6)
        c.go("Twenty noisy", Create(truth), LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.05), rt=1.2)
        c.go("a network far", FadeIn(g[0]), LaggedStart(*[FadeIn(n, scale=0.6) for n in g[1]], lag_ratio=0.03), rt=1.2)
        c.go("ten thousand weights", FadeIn(n_l, shift=UP * 0.2), rt=0.6)
        c.go("Trained to the end", Create(fit), rt=1.6)
        c.go("zero point zero zero six", FadeIn(tr, shift=UP * 0.2), rt=0.6)
        c.go("zero point five eight", FadeIn(te, shift=UP * 0.2), rt=0.6)
        c.play(Create(box(te[1], pad=0.3, min_h=0.75)), rt=0.6)
        c.end()


# --------------------------------------------------------------------------- B03
class B03_CoinFlips(Scene):
    def construct(self):
        c = Clock(self, "B03")
        masks = EV["masks_display"]
        net = Net((-5.2, -1.75, 1.75, 5.2), -2.35, 2.25, n=8, r=0.2)
        full = net.build()
        h1 = label("hidden layer 1", 34, SOFT).move_to([-1.75, 2.9, 0])
        h2 = label("hidden layer 2", 34, SOFT).move_to([1.75, 2.9, 0])
        step_l = [label(f"step {k + 1}", 40).move_to([-4.6, 2.9, 0]) for k in range(len(masks))]
        coin = label("each neuron: on with probability 1 − p = 0.5", 36).move_to([0, -3.05, 0])
        states = [net.build(masks[k], masks[(k + 3) % len(masks)]) for k in range(len(masks))]
        # a neuron in layer 2 that is on while a layer-1 neuron it was always next to is off, in the last mask
        m1, m2 = masks[-1], masks[(len(masks) - 1 + 3) % len(masks)]
        j = next((j for j in range(8) if m2[j] and not m1[j]), next(j for j in range(8) if m2[j]))
        ring = Circle(radius=0.36, color=SPARK, stroke_width=7).move_to(net.node(2, j).tolist())
        partner = label("no fixed partner", 36).move_to([V(net.node(2, j))[0] + 2.0, V(net.node(2, j))[1], 0])

        c.at(0.2)
        c.play(FadeIn(full), FadeIn(h1), FadeIn(h2), rt=0.8)
        cur = full
        c.go("At every step", ReplacementTransform(cur, states[0]), FadeIn(step_l[0]), rt=0.7)
        cur = states[0]
        c.go("probability one half", FadeIn(coin, shift=UP * 0.2), rt=0.6)
        c.go("On the next step", ReplacementTransform(cur, states[1]), ReplacementTransform(step_l[0], step_l[1]), rt=0.6)
        cur = states[1]
        for k, phrase in ((2, "fresh coin flips"), (3, "never trains"), (4, "fixed machine"), (5, "Each step is")):
            c.go(phrase, ReplacementTransform(cur, states[k]), ReplacementTransform(step_l[k - 1], step_l[k]), rt=0.5)
            cur = states[k]
        c.go("particular partner", Create(ring), FadeIn(partner, shift=LEFT * 0.2), rt=0.7)
        c.end()


# --------------------------------------------------------------------------- B04
class B04_Bookkeeping(Scene):
    def construct(self):
        c = Clock(self, "B04")
        SC = EV["scaling"]
        eq = MathTex(r"\text{out}", "=", "m", r"\cdot", "h", "/", "(1-p)", color=INK, font_size=100).move_to([0, 2.55, 0])
        m_p, sc_p = eq[2], eq[6]
        t_m = label("m: 1 if the neuron is kept, 0 if dropped", 38).move_to([0, 1.45, 0])
        t_s = label("divide by 1 − p: scale up what survives", 38).move_to([0, 1.45, 0])
        w1 = label("h = 0.8,  p = 0.5", 42).move_to([-3.25, 0.15, 0])
        w2 = VGroup(label("kept:", 40, SOFT), label(f"0.8 / 0.5 = {fmt(SC['kept_value'], 1)}", 42)).arrange(RIGHT, buff=0.3
                                                                                                   ).move_to([-3.25, -0.6, 0])
        w3 = VGroup(label("dropped:", 40, SOFT), label("0", 42)).arrange(RIGHT, buff=0.3).move_to([-3.25, -1.35, 0])
        w4 = label("average: 0.8, unchanged", 40).move_to([-3.25, -2.1, 0])

        rm = SC["running_mean"]
        pl = Plot(0.6, 5.8, -1.95, 0.35, (0, 5.4), (0, 1.7))
        ax = pl.axes()
        xt = ticks_x(pl, (("1", 0), ("100", 2), ("10,000", 4)), -2.25)
        xl = label("draws (log scale)", 32, SOFT).move_to([3.2, -2.65, 0])
        yt = ticks_y(pl, (("0", 0), ("0.8", 0.8), ("1.6", 1.6)), 0.15)
        tgt = DashedLine(pl.P(0, 0.8), pl.P(5.4, 0.8), color=SOFT, stroke_width=4, dash_length=0.15)
        run = pl.curve([math.log10(n) for n, _ in rm], [v for _, v in rm], color=INK, width=5)
        rl = label("running mean of its output", 32, SOFT).move_to([3.2, 0.75, 0])
        fin = num(fmt(SC["mean_of_200k_draws"], 4), 42).move_to([4.65, -0.55, 0])
        test = label("test time: every neuron on · no mask · no division", 38).move_to([0, -3.1, 0])

        c.at(0.2)
        c.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(rl), FadeIn(xl), rt=0.6)
        c.go("Each neuron's", Write(eq), rt=1.0)
        spot = box(m_p, color=INK)
        c.go("multiplied by a mask", Create(spot), FadeIn(t_m, shift=UP * 0.2), rt=0.6)
        c.go("divided by", Transform(spot, box(sc_p, color=INK)), FadeOut(t_m), FadeIn(t_s, shift=UP * 0.2), rt=0.6)
        c.go("Why divide", Create(tgt), rt=0.6)
        c.go("With h", FadeIn(w1, shift=UP * 0.2), rt=0.6)
        c.go("either one point six", FadeIn(w2, shift=UP * 0.2), FadeIn(w3, shift=UP * 0.2), rt=0.7)
        c.go("Over two hundred thousand", FadeOut(spot), Create(run), rt=1.2)
        c.go("the mean is", FadeIn(fin, shift=UP * 0.2), FadeIn(w4, shift=UP * 0.2), rt=0.6)
        c.go("At test time", FadeOut(xl), FadeIn(test, shift=UP * 0.2), Create(box(fin, pad=0.3, min_h=0.75)), rt=0.7)
        c.end()


# --------------------------------------------------------------------------- B05
def seed_strip(y0, y1):
    """10 datasets: test error on a log scale, a pair per dataset."""
    return Plot(-5.4, 5.4, y0, y1, (-0.5, 9.5), (math.log10(0.04), math.log10(40)))


class B05_WithDropout(Scene):
    def construct(self):
        c = Clock(self, "B05")
        M = EV["main"]
        no_sw = next(r for r in EV["sweep"] if r["p"] == 0.0)["per_seed_test"]
        do_sw = next(r for r in EV["sweep"] if r["p"] == M["p"])["per_seed_test"]
        pls = [Plot(-6.0, -0.4, -0.3, 2.45, (-1.05, 1.05), YR), Plot(0.4, 6.0, -0.3, 2.45, (-1.05, 1.05), YR)]
        heads = [label("no dropout", 40).move_to([-3.2, 2.9, 0]), label("dropout 0.5", 40).move_to([3.2, 2.9, 0])]
        frames = VGroup(*[Rectangle(width=5.6, height=2.75, color=GHOST, stroke_width=3).move_to([x, 1.075, 0])
                          for x in (-3.2, 3.2)])
        truths = VGroup(*[dashed(p, GRID, TRUTH, color=GHOST, width=3, n=34) for p in pls])
        dots = [data_dots(p, r=0.08) for p in pls]
        f_no = pls[0].curve(GRID, SH["no_dropout"]["curve_fit"], color=INK, width=5)
        f_do = pls[1].curve(GRID, SH["dropout"]["curve_fit"], color=INK, width=5)
        cnt = [label(f"train {fmt(SH['no_dropout']['train_mse'], 4)} · test {fmt(SH['no_dropout']['test_mse'], 2)}", 36
                     ).move_to([-3.2, -0.75, 0]),
               label(f"train {fmt(SH['dropout']['train_mse'], 4)} · test {fmt(SH['dropout']['test_mse'], 3)}", 36
                     ).move_to([3.2, -0.75, 0])]

        sp = seed_strip(-2.6, -1.75)
        cap = VGroup(label("10 datasets · test error, log scale ·", 32, SOFT),
                     Circle(radius=0.09, color=INK, stroke_width=3), label("no dropout", 32, SOFT),
                     Dot([0, 0, 0], radius=0.09, color=INK), label("dropout", 32, SOFT)).arrange(RIGHT, buff=0.18
                                                                                                 ).move_to([0, -1.3, 0])
        base = Line(sp.P(-0.5, math.log10(0.04)), sp.P(9.5, math.log10(0.04)), color=GHOST, stroke_width=3)
        pairs = VGroup()
        for s in range(10):
            a, b = math.log10(no_sw[s]), math.log10(do_sw[s])
            win = do_sw[s] < no_sw[s]
            pairs.add(VGroup(Line(sp.P(s, a), sp.P(s, b), color=SPARK if win else SOFT, stroke_width=6 if win else 4),
                             Circle(radius=0.09, color=INK, stroke_width=3, fill_color=PAGE, fill_opacity=1).move_to(sp.P(s, a)),
                             Dot(sp.P(s, b), radius=0.09, color=INK)))
        med = label(f"median {fmt(M['no_dropout']['median_test_mse'])} → {fmt(M['dropout']['median_test_mse'])} · "
                    f"dropout won {M['seeds_where_dropout_wins']} of {M['n_seeds']}", 38).move_to([0, -3.05, 0])

        c.at(0.2)
        c.play(Create(frames), FadeIn(truths), *[FadeIn(d) for d in dots], *[FadeIn(h) for h in heads], Create(f_no),
               Create(base), FadeIn(cap), rt=1.0)
        c.go("now trained", Create(f_do), rt=1.4)
        c.go("Training error rises", FadeIn(cnt[0], shift=UP * 0.2), FadeIn(cnt[1], shift=UP * 0.2), rt=0.7)
        c.go("Across ten", LaggedStart(*[FadeIn(p) for p in pairs], lag_ratio=0.12), rt=1.3)
        c.go("the median", FadeIn(med, shift=UP * 0.2), rt=0.7)
        c.end()


# --------------------------------------------------------------------------- B06
class B06_ManyNetworks(Scene):
    def construct(self):
        c = Clock(self, "B06")
        EN = EV["ensemble"]
        pl = Plot(-6.0, 1.15, -2.75, 2.6, (-1.05, 1.05), YR)
        fr = Rectangle(width=7.15, height=5.35, color=GHOST, stroke_width=3).move_to([-2.425, -0.075, 0])
        dots = data_dots(pl, r=0.09).set_z_index(3)   # above every curve, so no curve slices a dot
        thin = VGroup(*[pl.curve(GRID, ex, color=GHOST, width=3) for ex in EN["examples"]])
        avg = pl.curve(GRID, EN["avg"], color=INK, width=9)
        full = pl.curve(GRID, EN["full"], color=SPARK, width=4)
        big = MathTex(r"2^{200} \approx 10^{%d}" % round(EN["subnetworks_log10"]), color=INK, font_size=84
                      ).move_to([3.85, 2.75, 0])
        big_l = VGroup(label("thinned networks,", 34, SOFT), label("one set of weights", 34, SOFT)).arrange(DOWN, buff=0.1
                                                                                                           ).move_to([3.85, 1.6, 0])
        leg = VGroup(VGroup(Line([0, 0, 0], [0.6, 0, 0], color=GHOST, stroke_width=4), label("5 thinned networks", 32)).arrange(RIGHT, buff=0.2),
                     VGroup(Line([0, 0, 0], [0.6, 0, 0], color=INK, stroke_width=9), label(f"average of {EN['k']:,}", 32)).arrange(RIGHT, buff=0.2),
                     VGroup(Line([0, 0, 0], [0.6, 0, 0], color=SPARK, stroke_width=5), label("full network", 32)).arrange(RIGHT, buff=0.2)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([-0.95, -1.8, 0])
        gap, spread = EN["mean_abs_gap_full_vs_avg"], EN["mean_abs_spread_single_thinned"]
        L = 3.4 / spread
        x0 = 1.75
        b1 = Rectangle(width=gap * L, height=0.42, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([x0 + gap * L / 2, -0.55, 0])
        b2 = Rectangle(width=spread * L, height=0.42, stroke_width=0, fill_color=SOFT, fill_opacity=1).move_to([x0 + spread * L / 2, -1.9, 0])
        l1 = label(f"full network  {fmt(gap)}", 32).move_to([x0, -0.1, 0], aligned_edge=LEFT)
        l2 = label(f"one thinned net  {fmt(spread, 2)}", 32).move_to([x0, -1.45, 0], aligned_edge=LEFT)
        gap_h = label("gap from the average", 34, SOFT).move_to([x0, 0.45, 0], aligned_edge=LEFT)

        c.at(0.2)
        c.play(Create(fr), FadeIn(dots), FadeIn(big), rt=0.8)
        c.go("all sharing", FadeIn(big_l), rt=0.6)
        c.go("Dropout trains a crowd", LaggedStart(*[Create(t) for t in thin], lag_ratio=0.2), FadeIn(leg[0]), rt=1.4)
        c.go("average a thousand", Create(avg), FadeIn(leg[1]), rt=1.0)
        c.go("the full one lands", Create(full), FadeIn(leg[2]), rt=1.0)
        c.go("zero point zero three three", GrowFromEdge(b1, LEFT), FadeIn(l1), FadeIn(gap_h), rt=0.6)
        c.go("about a quarter", GrowFromEdge(b2, LEFT), FadeIn(l2), rt=0.6)
        c.end()


# --------------------------------------------------------------------------- B07
class B07_HowMuch(Scene):
    def construct(self):
        c = Clock(self, "B07")
        sw = EV["sweep"]
        M = EV["main"]
        floor = EV["setup"]["noise_floor_mse"]
        pl = Plot(-4.85, 2.7, -2.35, 2.55, (-0.05, 0.95), (0, 0.16))
        ax = pl.axes()
        ps = [r["p"] for r in sw]
        xt = ticks_x(pl, tuple((fmt(p, 1), p) for p in ps), -2.68)
        xl = label("dropout rate p", 34, SOFT).move_to([-1.25, -3.1, 0])
        yt = ticks_y(pl, (("0", 0), ("0.05", 0.05), ("0.10", 0.10), ("0.15", 0.15)), -5.5)
        yl = label("median error", 34, SOFT).move_to([-3.6, 2.95, 0])
        fl = DashedLine(pl.P(-0.05, floor), pl.P(0.95, floor), color=SOFT, stroke_width=4, dash_length=0.15)
        fl_l = label(f"noise floor {fmt(floor, 2)}", 32, SOFT).move_to([V(pl.p(0.45, floor))[0], V(pl.p(0, floor))[1] - 0.32, 0])
        trv = [r["median_train_mse"] for r in sw]
        tev = [r["median_test_mse"] for r in sw]
        tr_line = pl.curve(ps, trv, color=SOFT, width=5)
        tr_dots = VGroup(*[Square(side_length=0.17, stroke_width=0, fill_color=SOFT, fill_opacity=1).move_to(pl.P(p, v))
                           for p, v in zip(ps, trv)])
        te_line = pl.curve(ps[:-1], tev[:-1], color=INK, width=6)
        te_jump = pl.curve(ps[-2:], tev[-2:], color=INK, width=6)
        te_dots = VGroup(*[Dot(pl.P(p, v), radius=0.1, color=INK) for p, v in zip(ps, tev)])
        leg = VGroup(VGroup(Dot([0, 0, 0], radius=0.1, color=INK), label("test error", 36)).arrange(RIGHT, buff=0.25),
                     VGroup(Square(side_length=0.17, stroke_width=0, fill_color=SOFT, fill_opacity=1), label("training error", 36, SOFT)
                            ).arrange(RIGHT, buff=0.25)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([4.35, 2.1, 0])
        flat = label("0.1 to 0.7: about 0.07", 34).move_to([V(pl.p(0.4, 0))[0], V(pl.p(0, 0.093))[1], 0])
        n_l = M["n_seeds"] - M["seeds_where_dropout_wins"]
        lost = VGroup(label(f"dropout lost on", 34), label(f"{n_l} of {M['n_seeds']} datasets", 34)).arrange(DOWN, buff=0.12
                                                                                                       ).move_to([4.35, -1.6, 0])
        under = VGroup(label("p = 0.9: underfits", 34), label(f"test {fmt(tev[-1])}", 34)).arrange(DOWN, buff=0.12).move_to([4.35, 0.3, 0])

        c.at(0.2)
        c.play(Create(ax), FadeIn(xt), FadeIn(xl), FadeIn(yt), FadeIn(yl), Create(fl), FadeIn(fl_l), FadeIn(leg), rt=0.8)
        c.go("Training error goes up", LaggedStart(*[FadeIn(d, scale=0.5) for d in tr_dots], lag_ratio=0.12), Create(tr_line), rt=1.2)
        c.go("The amount", LaggedStart(*[FadeIn(te_dots[i], scale=0.5) for i in range(len(ps) - 1)], lag_ratio=0.15),
             Create(te_line), rt=1.2)
        c.go("from zero point one", FadeIn(flat, shift=UP * 0.2), rt=0.6)
        c.go("At zero point nine", FadeIn(te_dots[-1], scale=0.5), Create(te_jump), FadeIn(under, shift=LEFT * 0.2), rt=0.8)
        c.go("worse than no dropout", Create(box(te_dots[-1], pad=0.3, min_w=0.6, min_h=0.6)), rt=0.6)
        c.go("And on three", FadeIn(lost, shift=UP * 0.2), rt=0.6)
        c.end()
