"""Manim scenes for "Cross-Entropy Loss, How a Model Gets Graded" (claude-liam-cross-entropy).

Timing: every reveal is placed on a spoken word from mp3/words.json (align.py).
Numbers and curves: every on-screen value comes from demo/evidence.json (demo/ce_demo.py).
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
REEL = Path(os.environ.get("ART_REEL", r"C:/Users/anant/stem-films/youtube/claude-liam-cross-entropy"))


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


CURVE_P = np.array(EV["curve"]["p"])
CURVE_L = np.array(EV["curve"]["loss"])


def ticks_x(pl, vals, y, size=32):
    return VGroup(*[num(s, size, SOFT).move_to([V(pl.p(v, pl.yr[0]))[0], y, 0]) for s, v in vals])


def ticks_y(pl, vals, x, size=32):
    return VGroup(*[num(s, size, SOFT).move_to([x, V(pl.p(pl.xr[0], v))[1], 0]) for s, v in vals])


# --------------------------------------------------------------------------- B02
class B02_OneQuestion(Scene):
    def construct(self):
        c = Clock(self, "B02")
        Q = EV["question"]
        words, probs = Q["words"], Q["probs"]
        xs = (-3.7, 0.0, 3.7)
        base_y, full_h, bw = -2.15, 4.4, 2.5           # probability 1.0 would be 4.4 units tall
        prompt = VGroup(label("The cat sat on the", 64),
                        Line([0, 0, 0], [1.6, 0, 0], color=INK, stroke_width=5)).arrange(RIGHT, buff=0.3,
                                                                                         aligned_edge=DOWN)
        prompt.move_to([0, 2.75, 0])
        baseline = Line([-5.6, base_y, 0], [5.6, base_y, 0], color=INK, stroke_width=4)
        wlabs = VGroup(*[label(w, 52).move_to([x, base_y - 0.55, 0]) for w, x in zip(words, xs)])
        ghosts = VGroup(*[Rectangle(width=bw, height=full_h, color=GHOST, stroke_width=2.5)
                          .move_to([x, base_y + full_h / 2, 0]) for x in xs])
        bars = [Rectangle(width=bw, height=full_h * p, stroke_width=0, fill_color=INK, fill_opacity=1.0)
                .move_to([x, base_y + full_h * p / 2, 0]) for p, x in zip(probs, xs)]
        plabs = [num(fmt(p, 1), 44).move_to([x, base_y + full_h * p + 0.42, 0]) for p, x in zip(probs, xs)]
        mat_top = base_y + full_h * probs[0]
        right = label("right answer", 40).move_to([xs[0], mat_top + 1.05, 0])
        ign = label("how the rest splits: ignored", 38, SOFT).move_to([1.85, 0.95, 0])
        cost = VGroup(label("p = 0.7", 44), label("→", 44), label("a cost", 44)).arrange(RIGHT, buff=0.3)
        cost.move_to([2.2, 1.55, 0])

        c.at(0.2)
        c.play(FadeIn(prompt), Create(baseline), FadeIn(ghosts), FadeIn(wlabs), rt=0.9)
        for w, k in (("mat", 0), ("Sofa", 1), ("Moon", 2)):
            c.go(w, GrowFromEdge(bars[k], DOWN), FadeIn(plabs[k], shift=UP * 0.2), rt=0.7)
        c.go("right answer", FadeOut(ghosts), FadeIn(right, shift=DOWN * 0.2), rt=0.6)
        c.go("ignores", bars[1].animate.set_fill(opacity=0.45), bars[2].animate.set_fill(opacity=0.45),
             plabs[1].animate.set_opacity(0.5), plabs[2].animate.set_opacity(0.5), wlabs[1].animate.set_opacity(0.5),
             wlabs[2].animate.set_opacity(0.5), FadeIn(ign, shift=UP * 0.2), rt=0.8)
        spot = rect_box(xs[0] - bw / 2 - 0.45, base_y - 1.05, xs[0] + bw / 2 + 0.45, mat_top + 1.5)
        c.go("one bar only", Create(spot), rt=0.8)
        c.go("turns it into", FadeOut(ign), FadeIn(cost, shift=LEFT * 0.2), rt=0.7)
        c.end()


# --------------------------------------------------------------------------- B03
class B03_TheCost(Scene):
    def construct(self):
        c = Clock(self, "B03")
        Q = EV["question"]
        eq = MathTex("L", "=", r"-\ln", "p", color=INK, font_size=120).move_to([-0.2, 2.5, 0])
        lnp, pp = eq[2], eq[3]
        t_ln = label("minus the natural log", 40).move_to([0, 1.35, 0])
        t_p = label("p = probability on the right answer", 40).move_to([0, 1.35, 0])

        pl = Plot(-5.3, 2.4, -2.75, 0.5, (0, 1), (0, 4.5))
        ax = pl.axes()
        xt = ticks_x(pl, (("0", 0), ("0.5", 0.5), ("1", 1)), -3.05)
        yt = ticks_y(pl, (("0", 0), ("2", 2), ("4", 4)), -5.75)
        xl = label("p", 40, SOFT).move_to([2.8, -2.75, 0])
        yl = label("loss", 36, SOFT).move_to([-5.6, 0.8, 0])
        cv = pl.curve(CURVE_P, CURVE_L, color=INK, width=6)
        d1 = Dot(pl.P(1, 0), radius=0.11, color=INK)
        d1l = label("certain: 0", 36).move_to([1.45, -2.1, 0])
        up = Arrow(pl.P(0.06, 2.6), pl.P(0.06, 4.5) + np.array([0, 0.2, 0]), buff=0, color=INK, stroke_width=6,
                   max_tip_length_to_length_ratio=0.3)
        upl = label("no limit as p → 0", 36).move_to([-2.45, 0.05, 0])
        d7 = Dot(pl.P(0.7, Q["loss"]), radius=0.12, color=INK)
        g7 = DashedLine(pl.P(0.7, 0), pl.P(0.7, Q["loss"]), color=SOFT, stroke_width=3, dash_length=0.12)
        wk = VGroup(MathTex(r"-\ln 0.7 =", color=INK, font_size=62),
                    MathTex(fmt(Q["loss"]), color=INK, font_size=62)).arrange(RIGHT, buff=0.45).move_to([3.9, -0.9, 0])
        wk_l = label("for mat", 38, SOFT).move_to([3.9, 0.0, 0])

        c.at(0.1)
        c.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), rt=0.5)
        c.go("Loss equals", Write(eq), rt=1.0)
        spot = box(lnp, color=INK)
        c.go("natural log", Create(spot), FadeIn(t_ln, shift=UP * 0.2), rt=0.6)
        c.go("where p", Transform(spot, box(pp, color=INK)), FadeOut(t_ln), FadeIn(t_p, shift=UP * 0.2), rt=0.6)
        c.go("Read it", Create(cv), rt=1.2)
        c.go("costs nothing", FadeIn(d1, scale=0.5), FadeIn(d1l), rt=0.6)
        c.go("without limit", GrowArrow(up), FadeIn(upl), rt=0.7)
        c.go("For mat", FadeOut(spot), Create(g7), FadeIn(d7, scale=0.5), FadeIn(wk_l), FadeIn(wk, shift=UP * 0.2), rt=0.8)
        c.go("the loss is", Create(box(wk[1], pad=0.3, min_h=0.9)), rt=0.6)
        c.end()


# --------------------------------------------------------------------------- B04
class B04_ThreeAnswers(Scene):
    def construct(self):
        c = Clock(self, "B04")
        T3 = EV["three"]
        pl = Plot(-5.3, 1.3, -2.3, 2.75, (0, 1), (0, 5))
        ax = pl.axes()
        xt = ticks_x(pl, (("0", 0), ("0.5", 0.5), ("1", 1)), -2.62)
        yt = ticks_y(pl, (("0", 0), ("1", 1), ("2", 2), ("3", 3), ("4", 4), ("5", 5)), -5.75)
        xl = label("probability on the right answer", 36, SOFT).move_to([-2.0, -3.1, 0])
        yl = label("loss", 36, SOFT).move_to([-4.65, 3.05, 0])
        cv = pl.curve(CURVE_P, CURVE_L, color=INK, width=6)

        names = ["confident and right", "guessing among three", "confident and wrong"]
        ps = ["p = 0.9", "p = 1/3", "p = 0.01"]
        ys = (2.1, 0.15, -1.8)
        heads, vals = [], []
        for n, ptxt, t, y in zip(names, ps, T3, ys):
            heads.append(label(n, 36, SOFT).move_to([4.15, y + 0.45, 0]))
            vals.append(VGroup(label(ptxt, 42), num(fmt(t["loss"]), 44)).arrange(RIGHT, buff=0.55)
                        .move_to([4.15, y - 0.2, 0]))
        dots, drops = [], []
        for t in T3:
            pt = pl.P(t["p"], t["loss"])
            dots.append(Dot(pt, radius=0.13, color=INK))
            drops.append(DashedLine(pl.P(t["p"], 0), pt, color=SOFT, stroke_width=3, dash_length=0.12))
        ratio = label(f"{fmt(T3[2]['loss'])} ÷ {fmt(T3[0]['loss'])} ≈ {round(EV['ratio_wrong_vs_right'])}",
                      40).move_to([4.15, -3.0, 0])

        c.at(0.2)
        c.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), *[FadeIn(h) for h in heads], rt=0.6)
        c.play(Create(cv), rt=1.0)
        c.go("zero point nine", FadeIn(dots[0], scale=0.5), Create(drops[0]), FadeIn(vals[0], shift=LEFT * 0.2), rt=0.7)
        c.go("a third", FadeIn(dots[1], scale=0.5), Create(drops[1]), FadeIn(vals[1], shift=LEFT * 0.2), rt=0.7)
        c.go("zero point zero one", FadeIn(dots[2], scale=0.5), Create(drops[2]), FadeIn(vals[2], shift=LEFT * 0.2), rt=0.7)
        c.go("forty-four", FadeIn(ratio, shift=UP * 0.2), Create(box(vals[2], pad=0.35, min_h=0.85)),
             Indicate(dots[2], color=INK, scale_factor=1.4), rt=0.8)
        c.end()


# --------------------------------------------------------------------------- B05
class B05_WhyTheLog(Scene):
    def construct(self):
        c = Clock(self, "B05")
        PU = EV["push"]
        sq = np.array(EV["squared_curve"]["sq"])
        pl = Plot(-5.5, -1.0, -2.3, 2.55, (0, 1), (0, 5))
        ax = pl.axes()
        xt = ticks_x(pl, (("0", 0), ("1", 1)), -2.62)
        yt = ticks_y(pl, (("0", 0), ("2", 2), ("4", 4)), -5.9)
        xl = label("probability on the right answer", 32, SOFT).move_to([-3.25, -3.05, 0])
        ce = pl.curve(CURVE_P, CURVE_L, color=INK, width=6)
        sqc = pl.curve(CURVE_P, sq, color=SOFT, width=6)
        ceil = DashedLine(pl.P(0, 2), pl.P(1, 2), color=SOFT, stroke_width=4, dash_length=0.15)
        ceil_l = label("squared error ≤ 2", 34, SOFT).move_to([-2.5, V(pl.p(0, 2))[1] + 0.35, 0])
        leg = VGroup(label("cross-entropy", 36), label("squared error", 36, SOFT)).arrange(DOWN, buff=0.2,
                                                                                         aligned_edge=LEFT)
        leg.move_to([-2.55, 1.95, 0])
        noc = label("no ceiling", 38).move_to([-4.0, 3.0, 0])

        cx = 3.25
        head = label("a confidently wrong model", 36, SOFT).move_to([cx, 2.85, 0])
        split = label("mat 0.01 · sofa 0.98 · moon 0.01", 34).move_to([cx, 2.25, 0])
        sub = label("slope on the right word's score", 34, SOFT).move_to([cx, 1.5, 0])
        x0, L = 0.65, 4.6                                  # bar origin and length of slope 1.0
        g_ce, g_sq = -PU["grad_ce"][0], -PU["grad_sq"][0]
        y_ce, y_sq = 0.55, -1.0
        tr_ce = Rectangle(width=L, height=0.55, color=GHOST, stroke_width=2.5).move_to([x0 + L / 2, y_ce, 0])
        tr_sq = Rectangle(width=L, height=0.55, color=GHOST, stroke_width=2.5).move_to([x0 + L / 2, y_sq, 0])
        b_ce = Rectangle(width=L * g_ce, height=0.55, stroke_width=0, fill_color=INK, fill_opacity=1
                         ).move_to([x0 + L * g_ce / 2, y_ce, 0])
        w_sq = max(L * g_sq, 0.18)
        b_sq = Rectangle(width=w_sq, height=0.55, stroke_width=0, fill_color=SOFT, fill_opacity=1
                         ).move_to([x0 + w_sq / 2, y_sq, 0])
        n_ce = label("cross-entropy", 36).move_to([x0, y_ce - 0.62, 0], aligned_edge=LEFT)
        n_sq = label("squared error", 36, SOFT).move_to([x0, y_sq - 0.62, 0], aligned_edge=LEFT)
        v_ce = num(fmt(g_ce, 2), 40).move_to([x0 + L, y_ce - 0.62, 0], aligned_edge=RIGHT)
        v_sq = num(fmt(g_sq, 3), 40).move_to([x0 + L, y_sq - 0.62, 0], aligned_edge=RIGHT)
        ratio = label(f"× {PU['ratio']:.1f}", 44).move_to([cx, -2.35, 0])
        pmy = MathTex(r"\text{slope} = p - y", color=INK, font_size=46).move_to([cx, -3.0, 0])

        c.at(0.2)
        c.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(tr_ce), FadeIn(tr_sq), FadeIn(n_ce),
               FadeIn(n_sq), rt=0.6)
        c.play(Create(ce), Create(sqc), FadeIn(leg), rt=1.2)
        c.go("never go above", Create(ceil), FadeIn(ceil_l), rt=0.7)
        c.go("no ceiling", FadeIn(noc, shift=DOWN * 0.2), Indicate(ce, color=INK, scale_factor=1.03), rt=0.7)
        c.go("confidently wrong", FadeIn(head), FadeIn(split, shift=UP * 0.2), FadeIn(sub), rt=0.7)
        c.go("Through softmax", GrowFromEdge(b_ce, LEFT), FadeIn(v_ce), FadeIn(pmy), rt=0.9)
        c.go("Squared error's", GrowFromEdge(b_sq, LEFT), FadeIn(v_sq), rt=0.7)
        c.go("more than twenty-five", FadeIn(ratio, shift=LEFT * 0.2),
             Create(rect_box(x0 - 0.25, y_ce - 1.05, x0 + L + 0.25, y_ce + 0.5)), rt=0.8)
        c.end()


# --------------------------------------------------------------------------- B06 / B07 shared scatter
TR = EV["train"]
PTS = np.array(TR["points"])
LAB = np.array(TR["labels"])


def marker(cls, at, r=0.075):
    if cls == 0:
        return Dot(at, radius=r, color=INK)
    if cls == 1:
        return Circle(radius=r, color=INK, stroke_width=3).move_to(at)
    return Square(side_length=2 * r, color=SOFT, stroke_width=0, fill_color=SOFT, fill_opacity=1).move_to(at)


def scatter_plot(x0, x1, y0, y1):
    lo, hi = PTS.min(0) - 0.3, PTS.max(0) + 0.3
    return Plot(x0, x1, y0, y1, (lo[0], hi[0]), (lo[1], hi[1]))


# --------------------------------------------------------------------------- B06
class B06_TrainingRun(Scene):
    def construct(self):
        c = Clock(self, "B06")
        sp = scatter_plot(-6.0, -1.5, -2.6, 2.4)
        frame = Rectangle(width=4.5, height=5.0, color=GHOST, stroke_width=3).move_to([-3.75, -0.1, 0])
        pts = VGroup(*[marker(int(k), sp.P(x, y)) for (x, y), k in zip(PTS, LAB)])
        cap = label("150 points · 3 classes", 36, SOFT).move_to([-3.75, 2.85, 0])

        steps = np.arange(len(TR["loss"]))
        loss, acc = np.array(TR["loss"]), np.array(TR["acc"])
        lp = Plot(-0.4, 5.7, 0.25, 2.6, (0, TR["steps"]), (0, 1.2))
        ap = Plot(-0.4, 5.7, -2.3, -0.55, (0, TR["steps"]), (0.3, 0.9))
        lax, aax = lp.axes(), ap.axes()
        l_t = label("loss", 36, SOFT).move_to([0.2, 2.95, 0])
        a_t = label("accuracy", 36, SOFT).move_to([0.45, -0.22, 0])
        st = ticks_x(ap, (("0", 0), ("100", 100), ("200", 200), ("300", 300)), -2.62)
        st_l = label("step", 34, SOFT).move_to([2.65, -3.05, 0])
        ln3 = DashedLine(lp.P(0, TR["ln3"]), lp.P(TR["steps"], TR["ln3"]), color=SOFT, stroke_width=4, dash_length=0.15)
        ln3_l = label(f"ln 3 = {fmt(TR['ln3'])} · guessing", 34, SOFT).move_to([3.3, V(lp.p(0, TR['ln3']))[1] + 0.32, 0])
        lc = lp.curve(steps, loss, color=INK, width=6)
        ac = ap.curve(steps, acc, color=INK, width=6)
        pl_s = TR["plateau_step"]
        mark = VGroup(DashedLine(ap.P(pl_s, 0.3), ap.P(pl_s, 0.9), color=SOFT, stroke_width=3, dash_length=0.12),
                      DashedLine(lp.P(pl_s, 0), lp.P(pl_s, 1.2), color=SOFT, stroke_width=3, dash_length=0.12))
        mark_l = label(f"step {pl_s}", 34).move_to([V(lp.p(pl_s, 0))[0] + 0.9, -1.7, 0])
        acc_l = label(f"accuracy flat at {round(TR['final_acc'] * 100)}%", 36).move_to([3.5, -1.2, 0])
        tail = lp.curve(steps[pl_s:], loss[pl_s:], color=SPARK, width=10)
        tail_l = label(f"{fmt(TR['loss_at_plateau'], 2)} → {fmt(TR['final_loss'], 2)}", 38).move_to([3.5, 1.6, 0])

        c.at(0.2)
        c.play(Create(frame), FadeIn(cap), Create(lax), Create(aax), FadeIn(l_t), FadeIn(a_t), FadeIn(st),
               FadeIn(st_l), rt=0.7)
        c.go("hundred and fifty", LaggedStart(*[FadeIn(p, scale=0.5) for p in pts], lag_ratio=0.01), rt=1.2)
        c.go("natural log of three", Create(ln3), FadeIn(ln3_l), rt=0.8)
        c.go("Gradient descent", Create(lc), rt=1.8)
        c.go("By step", Create(ac), rt=1.0)
        c.go("settles", Create(mark), FadeIn(mark_l), FadeIn(acc_l), rt=0.7)
        c.go("keeps falling", Create(tail), FadeIn(tail_l, shift=UP * 0.2), rt=0.9)
        c.end()


# --------------------------------------------------------------------------- B07
class B07_OneWrongLabel(Scene):
    def construct(self):
        c = Clock(self, "B07")
        ML = EV["mislabel"]
        sp = scatter_plot(-6.0, -3.0, 0.15, 3.0)
        frame = Rectangle(width=3.0, height=2.85, color=GHOST, stroke_width=3).move_to([-4.5, 1.575, 0])
        i = ML["index"]
        pts = VGroup(*[marker(int(k), sp.P(x, y), r=0.085) for j, ((x, y), k) in enumerate(zip(PTS, LAB)) if j != i])
        at = sp.P(*PTS[i])
        me = marker(ML["true_label"], at, r=0.1)
        me_new = marker(ML["new_label"], at, r=0.1)
        sel = Square(side_length=0.55, color=INK, stroke_width=5).move_to(at)
        flip_l = label("label flipped", 36).move_to([-4.2, -0.35, 0])
        odds = label(f"p ≈ 1 in {round(1 / ML['p_new_label'], -3):,.0f}", 36).move_to([-4.2, -1.0, 0])
        lossl = label(f"loss = −ln p = {fmt(ML['loss_point'], 1)}", 36).move_to([-4.2, -1.65, 0])

        base = -2.85
        scale = 4.85 / ML["loss_point"]
        bx = -1.15
        track = Rectangle(width=1.1, height=4.85, color=GHOST, stroke_width=2.5).move_to([bx, base + 4.85 / 2, 0])
        tall = Rectangle(width=1.1, height=ML["loss_point"] * scale, stroke_width=0, fill_color=INK, fill_opacity=1
                         ).move_to([bx, base + ML["loss_point"] * scale / 2, 0])
        tall_l = VGroup(label("one point", 36), num(fmt(ML["loss_point"], 1), 38)).arrange(DOWN, buff=0.12
                                                                                         ).move_to([bx, 2.75, 0])
        n_typ = round(ML["as_many_typical_points"])
        cols, cell, gap = 13, 0.25, 0.06
        stp = cell + gap
        gx0 = 0.2
        sq = VGroup()
        for k in range(n_typ):
            r, cc = divmod(k, cols)
            sq.add(Square(side_length=cell, stroke_width=0, fill_color=GHOST, fill_opacity=0.85)
                   .move_to([gx0 + cc * stp, base + cell / 2 + r * stp, 0]))
        sq_l = VGroup(label(f"{n_typ} typical points", 36), label(f"at {fmt(ML['median_point_loss'], 3)} each", 36, SOFT)
                      ).arrange(DOWN, buff=0.1).move_to([gx0 + (cols - 1) * stp / 2, 2.2, 0])
        share = ML["share_of_total_after"]
        ring_c = np.array([5.25, -0.45, 0])
        ring_bg = Annulus(inner_radius=0.55, outer_radius=0.85, color=GHOST, fill_opacity=0.6, stroke_width=0
                          ).move_to(ring_c)
        ring = AnnularSector(inner_radius=0.55, outer_radius=0.85, angle=-2 * math.pi * share, start_angle=math.pi / 2,
                             color=SPARK, fill_opacity=1, stroke_width=0).move_arc_center_to(ring_c)
        ring_l = VGroup(label(f"{round(share * 100)}% of the", 36), label("total loss", 36)).arrange(DOWN, buff=0.1
                                                                                                   ).move_to([5.25, -1.95, 0])

        c.at(0.2)
        c.play(Create(frame), FadeIn(pts), FadeIn(me), FadeIn(track), FadeIn(ring_bg), rt=0.7)
        c.go("surest about", Create(sel), rt=0.6)
        c.go("flip its label", ReplacementTransform(me, me_new), FadeIn(flip_l), rt=0.7)
        c.go("seventy-six thousand", FadeIn(odds, shift=UP * 0.2), rt=0.6)
        c.go("eleven point two", GrowFromEdge(tall, DOWN), FadeIn(tall_l), FadeIn(lossl), rt=0.8)
        c.go("hundred and eighty", LaggedStart(*[FadeIn(s) for s in sq], lag_ratio=0.01), FadeIn(sq_l), rt=1.4)
        c.go("eighteen percent", Create(ring), FadeIn(ring_l), rt=0.8)
        c.end()
