"""scenes.py -- Manim scenes for "Can AI Forecast Volatility?" (16:9, Boopesh M.).
Week covered 13-19 Dec 2026; built 18-19 Dec 2026.

House look: cream ground, serif headline top-left under a small mono kicker, PANEL cards,
teal data, the accent for the one number that matters, one dark takeaway beat (B70),
Manim outro with SUBSCRIBE pill + HAI mark (B90).

THE RECEIPT: every number and chart here is read at render time from code/results.json,
written by code/volatility.py (numpy simulation, seed-locked, run twice -> identical).
Nothing is typed in by hand except labels.

TIMING: a beat's length is its measured narration (actual_duration_s in beat_sheet.json;
estimated_duration_s until audio exists). Cues sit at a phrase's character position in
that beat's narration_text, scaled to the beat length. Scene classes are plain
`BXX_Name(Scene)` (run.sh greps them).
"""
from manim import *
from pathlib import Path
import json
import numpy as np

_REEL = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-19-can-ai-forecast-volatility")
HERE = Path(__file__).resolve().parent
if not (HERE / "code" / "results.json").is_file():      # Gate A/W run an isolated copy
    HERE = _REEL

RES = json.loads((HERE / "code" / "results.json").read_text())
PAR, MAIN = RES["params"], RES["main"]
SC, DIR, EX = MAIN["scores"], MAIN["direction"], MAIN["example"]
M10 = RES["markets_train10"]["summary"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"


# ── type ──────────────────────────────────────────────────────────────────────
def T(s, size=30, color=INK, font=SANS, weight="NORMAL"):
    """Text built at 4x and scaled down (cleaner glyph outlines, same final size)."""
    return Text(s, font=font, font_size=size * 4, color=color, weight=weight).scale(0.25)


def pc(x):
    return f"{int(x * 100 + 0.5)}%"


# ── timing ────────────────────────────────────────────────────────────────────
def dur(bid):
    b = BEATS[bid]
    return float(b.get("actual_duration_s") or b["estimated_duration_s"])


def cue(bid, phrase):
    text = BEATS[bid]["narration_text"]
    i = text.find(phrase)
    if i < 0:
        raise ValueError(f"{bid}: cue phrase not in narration: {phrase!r}")
    return dur(bid) * i / len(text)


class Clock:
    """`c = Clock(self, "B20")`; `c.until(phrase)` waits for a cue; `c.pad()` holds to the end."""

    def __init__(self, scene, bid, bg=BG):
        self.s, self.bid, self.t = scene, bid, 0.0
        self.DUR = dur(bid)
        scene.camera.background_color = bg

    def run(self, *anims, rt=0.8):
        self.s.play(*anims, run_time=rt)
        self.t += rt

    def until(self, phrase):
        at = cue(self.bid, phrase)
        if at > self.t + 0.04:
            self.s.wait(at - self.t)
            self.t = at

    def pad(self):
        self.s.wait(max(0.1, self.DUR - self.t))


# ── shared pieces ─────────────────────────────────────────────────────────────
def header(kicker, title, dark=False):
    k = T(kicker, 24, MUTED_DARK if dark else MUTED, MONO, "BOLD")
    h = T(title, 54, ON_DARK if dark else INK, SERIF)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    g.to_corner(UL, buff=0.85)
    return g


def synthetic_tag():
    t = T("SYNTHETIC MARKET", 22, ACCENT, MONO, "BOLD")
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.4, height=t.height + 0.28,
                           fill_color=PANEL, fill_opacity=1, stroke_width=0)
    t.move_to(box.get_center())
    g = VGroup(box, t)
    g.to_corner(UR, buff=0.85)
    return g


def card(w, h, color=PANEL):
    return RoundedRectangle(corner_radius=0.16, width=w, height=h, fill_color=color,
                            fill_opacity=1, stroke_width=0)


def ghost(w, h, color=GHOST):
    return RoundedRectangle(corner_radius=0.16, width=w, height=h, stroke_color=color, stroke_width=2)


def spikes(returns, x0, x1, y0, scale, color=TEAL, width=2.0, clip=4.0):
    m = VMobject(stroke_color=color, stroke_width=width)
    dx = (x1 - x0) / len(returns)
    for i, r in enumerate(returns):
        x = x0 + dx * (i + 0.5)
        r = max(-clip, min(clip, r))
        m.start_new_path(np.array([x, y0, 0.0]))
        m.add_line_to(np.array([x, y0 + r * scale, 0.0]))
    return m


def polyline(xs, ys, color, width):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [np.array([x, y, 0.0]) for x, y in zip(xs, ys)])


# ── B20: the synthetic GARCH market, with its true volatility ─────────────────
class B20_Data(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("THE DATA · A MARKET I BUILT", "Twenty years, true volatility known")
        tag = synthetic_tag()
        rets, sig = EX["returns"], EX["true_sigma"]
        n = len(rets)
        x0, x1, base, yh = -5.35, 1.35, -0.05, 1.65
        scale = yh / 4.0
        frame = Rectangle(width=x1 - x0, height=2 * yh, stroke_color=GHOST, stroke_width=2)
        frame.move_to([(x0 + x1) / 2, base, 0])
        zero = Line([x0, base, 0], [x1, base, 0], color=TEAL, stroke_width=2)
        ylab = VGroup(*[T(s, 24, MUTED).move_to([x0 - 0.15, base + v * scale, 0], aligned_edge=RIGHT)
                        for s, v in (("+4%", 4), ("0%", 0), ("−4%", -4))])
        xlab = T(f"{n} test days · one spike a day", 24, MUTED).move_to([(x0 + x1) / 2, base - yh - 0.32, 0])
        sp = spikes(rets, x0, x1, base, scale, TEAL, 2.2)
        dx = (x1 - x0) / n
        xs = [x0 + dx * (i + 0.5) for i in range(n)]
        up = polyline(xs, [base + 2 * s * scale for s in sig], ACCENT, 5)
        dn = polyline(xs, [base - 2 * s * scale for s in sig], ACCENT, 5)

        rx = 1.95
        c1 = card(4.0, 1.25).move_to([rx + 2.0, 1.0, 0])
        c1a = T("GARCH(1,1) market", 32, INK, SERIF).move_to([rx + 0.25, 1.25, 0], aligned_edge=LEFT)
        c1b = T(f"~{PAR['longrun_vol']:.0f}% a day, long run", 26, MUTED).move_to([rx + 0.25, 0.78, 0], aligned_edge=LEFT)
        c2 = card(4.0, 1.25).move_to([rx + 2.0, -0.45, 0])
        c2a = T("True volatility", 32, ACCENT, SERIF).move_to([rx + 0.25, -0.2, 0], aligned_edge=LEFT)
        c2b = T("known every day", 26, MUTED).move_to([rx + 0.25, -0.67, 0], aligned_edge=LEFT)
        lg = VGroup(Line(ORIGIN, RIGHT * 0.5, color=ACCENT, stroke_width=5),
                    T("±2 × true volatility", 24, INK)).arrange(RIGHT, buff=0.15)
        lg.move_to([rx + 0.05, -1.45, 0], aligned_edge=LEFT)

        ty0, ty1, tyy = -5.35, 5.95, -2.75
        half = (ty0 + ty1) / 2
        tr = Rectangle(width=half - ty0, height=0.5, fill_color=PANEL, fill_opacity=1, stroke_width=0)
        tr.move_to([(ty0 + half) / 2, tyy, 0])
        te = Rectangle(width=ty1 - half, height=0.5, fill_color=TEAL, fill_opacity=1, stroke_width=0)
        te.move_to([(half + ty1) / 2, tyy, 0])
        trt = T(f"train: {PAR['train_years']} years", 26, INK, SANS, "BOLD").move_to(tr.get_center())
        tet = T(f"test: {PAR['test_years']} years", 26, ON_DARK, SANS, "BOLD").move_to(te.get_center())
        tghost = Rectangle(width=ty1 - ty0, height=0.5, stroke_color=GHOST, stroke_width=2).move_to([(ty0 + ty1) / 2, tyy, 0])

        self.add(head, tag, frame, zero, ylab, ghost(4.0, 1.25).move_to(c1.get_center()),
                 ghost(4.0, 1.25).move_to(c2.get_center()), tghost)
        c.run(FadeIn(c1), FadeIn(c1a), FadeIn(c1b), rt=0.6)
        c.until("twenty years")
        c.run(Create(sp), FadeIn(xlab), rt=2.4)
        c.until("I know the")
        c.run(Create(up), Create(dn), FadeIn(c2), FadeIn(c2a), FadeIn(c2b), FadeIn(lg), rt=1.4)
        c.until("Ten years train")
        c.run(GrowFromEdge(tr, LEFT), FadeIn(trt), rt=0.6)
        c.run(GrowFromEdge(te, LEFT), FadeIn(tet), rt=0.6)
        c.pad()


# ── B30: direction is a coin flip; size carries over ──────────────────────────
class B30_DirectionSize(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("DIRECTION VS SIZE · TEST YEARS", "Which way? A coin flip.")
        tag = synthetic_tag()
        # left: the direction hit rate
        lx0, lx1 = -6.2, -1.6
        lc = card(lx1 - lx0, 4.6).move_to([(lx0 + lx1) / 2, -0.55, 0])
        l1 = T("Calling up or down", 32, INK, SERIF).move_to([lx0 + 0.3, 1.3, 0], aligned_edge=LEFT)
        l2 = T("learned model, test days", 24, MUTED).move_to([lx0 + 0.3, 0.85, 0], aligned_edge=LEFT)
        big = T(f"{DIR['learned_logistic'] * 100:.1f}%", 72, ACCENT, SANS, "BOLD").move_to(
            [lx0 + 0.3, 0.0, 0], aligned_edge=LEFT)
        l3 = T("right", 28, INK).next_to(big, RIGHT, buff=0.2, aligned_edge=DOWN)
        bw = lx1 - lx0 - 0.6
        bx0, by = lx0 + 0.3, -1.05
        lane = Rectangle(width=bw, height=0.42, fill_color=BG, fill_opacity=1, stroke_width=0).move_to([bx0 + bw / 2, by, 0])
        lo, hi = DIR["coin_flip_95_band"]
        band = Rectangle(width=bw * (hi - lo), height=0.62, fill_color=GHOST, fill_opacity=0.35,
                         stroke_width=0).move_to([bx0 + bw * (lo + hi) / 2, by, 0])
        bar = Rectangle(width=bw * DIR["learned_logistic"], height=0.42, fill_color=ACCENT, fill_opacity=1,
                        stroke_width=0).move_to([bx0 + bw * DIR["learned_logistic"] / 2, by, 0])
        mid = DashedLine([bx0 + bw * 0.5, by - 0.45, 0], [bx0 + bw * 0.5, by + 0.45, 0], color=INK,
                         stroke_width=3, dash_length=0.08)
        k0 = T("0%", 24, MUTED).move_to([bx0, by - 0.6, 0], aligned_edge=LEFT)
        k1 = T("100%", 24, MUTED).move_to([bx0 + bw, by - 0.6, 0], aligned_edge=RIGHT)
        k5 = T("coin flip", 24, INK).move_to([bx0 + bw * 0.5, by - 0.6, 0])
        l4 = T(f"coin-flip range: {lo * 100:.0f}–{hi * 100:.0f}%", 24, MUTED).move_to([lx0 + 0.3, -2.3, 0],
                                                                                     aligned_edge=LEFT)
        # right: correlations with the next days
        ax0, ax1, ay0, ay1 = -0.4, 6.0, -2.45, 0.75
        vmin, vmax = -0.05, 0.20

        def Y(v):
            return ay0 + (ay1 - ay0) * (v - vmin) / (vmax - vmin)

        r1 = T("Does today carry over?", 32, INK, SERIF).move_to([ax0 - 0.75, 1.75, 0], aligned_edge=LEFT)
        axis0 = Line([ax0, Y(0), 0], [ax1, Y(0), 0], color=INK, stroke_width=2)
        grid = VGroup(*[DashedLine([ax0, Y(v), 0], [ax1, Y(v), 0], color=GHOST, stroke_width=1.5, dash_length=0.08)
                        for v in (0.1, 0.2)])
        ylab = VGroup(*[T(f"{v:.1f}", 24, MUTED).move_to([ax0 - 0.12, Y(v), 0], aligned_edge=RIGHT)
                        for v in (0.0, 0.1, 0.2)])
        K = len(MAIN["acf_size"])
        slot = (ax1 - ax0) / K
        bars_r, bars_s = VGroup(), VGroup()
        for j in range(K):
            xr = ax0 + slot * (j + 0.3)
            xs_ = ax0 + slot * (j + 0.7)
            vr, vs = MAIN["acf_returns"][j], MAIN["acf_size"][j]
            br = Rectangle(width=slot * 0.36, height=max(abs(Y(vr) - Y(0)), 0.02), fill_color=MUTED,
                           fill_opacity=1, stroke_width=0)
            br.move_to([xr, (Y(vr) + Y(0)) / 2, 0])
            bs = Rectangle(width=slot * 0.36, height=Y(vs) - Y(0), fill_color=TEAL, fill_opacity=1, stroke_width=0)
            bs.move_to([xs_, (Y(vs) + Y(0)) / 2, 0])
            bars_r.add(br)
            bars_s.add(bs)
        xl = T(f"correlation with 1 to {K} days later", 24, MUTED).move_to([(ax0 + ax1) / 2, ay0 - 0.35, 0])
        lr = VGroup(Square(0.26, fill_color=MUTED, fill_opacity=1, stroke_width=0),
                    T("up or down", 24, INK)).arrange(RIGHT, buff=0.15)
        ls = VGroup(Square(0.26, fill_color=TEAL, fill_opacity=1, stroke_width=0),
                    T("size of the move", 24, INK)).arrange(RIGHT, buff=0.15)
        lr.move_to([ax0, 1.2, 0], aligned_edge=LEFT)
        ls.move_to([ax0 + 2.7, 1.2, 0], aligned_edge=LEFT)
        cap = T("correlation", 24, MUTED).move_to([ax0 - 0.75, 1.2, 0], aligned_edge=LEFT)
        frame_r = Rectangle(width=ax1 - ax0, height=ay1 - ay0, stroke_color=GHOST, stroke_width=2).move_to(
            [(ax0 + ax1) / 2, (ay0 + ay1) / 2, 0])

        self.add(head, tag, lc, l1, l2, lane, mid, k0, k1, k5, frame_r, axis0, grid, ylab, r1, xl)
        c.until("almost nothing")
        c.run(FadeIn(bars_r), FadeIn(lr), rt=1.0)
        c.until("A learned model")
        c.run(FadeIn(band), GrowFromEdge(bar, LEFT), FadeIn(big), FadeIn(l3), rt=1.2)
        c.until("coin flip")
        c.run(FadeIn(l4), rt=0.5)
        c.until("the size of")
        c.run(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars_s], lag_ratio=0.05), FadeIn(ls), rt=1.6)
        c.pad()


# ── B40: three forecasts, and how each weighs the past ────────────────────────
class B40_Forecasts(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header("THREE FORECASTS OF TOMORROW", "Same past, different weights")
        cw, ch, cy = 3.95, 1.3, 1.2
        xs = [-4.15, 0.0, 4.15]
        cards = [card(cw, ch).move_to([x, cy, 0]) for x in xs]
        ghosts = [ghost(cw, ch).move_to([x, cy, 0]) for x in xs]
        t1 = VGroup(T("1 · 20-day average", 32, INK, SERIF), T("same weight each day", 24, MUTED)).arrange(
            DOWN, buff=0.15).move_to(cards[0].get_center())
        f = SVGMobject(str(HERE / "assets" / "garch-formula-ink.svg")).scale_to_fit_width(5.0).move_to([0, -0.02, 0])
        t2 = VGroup(T("2 · GARCH (fitted)", 32, TEAL, SERIF), T("by maximum likelihood", 24, MUTED)).arrange(
            DOWN, buff=0.15).move_to(cards[1].get_center())
        t3 = VGroup(T("3 · learned ridge", 32, ACCENT, SERIF), T("learns 20 weights", 24, MUTED)).arrange(
            DOWN, buff=0.15).move_to(cards[2].get_center())
        f2 = T("tomorrow = floor + share of today's move² + share of today's variance", 24, MUTED).move_to(
            [0, -0.6, 0])

        # weights chart
        K = 60
        ax0, ax1, ay0, ay1 = -5.6, 6.0, -2.85, -0.95
        wmax = 0.10

        def X(k):
            return ax0 + (ax1 - ax0) * (k - 0.5) / K

        def Y(w):
            return ay0 + (ay1 - ay0) * w / wmax

        frame = Rectangle(width=ax1 - ax0, height=ay1 - ay0, stroke_color=GHOST, stroke_width=2).move_to(
            [(ax0 + ax1) / 2, (ay0 + ay1) / 2, 0])
        ylab = VGroup(*[T(s, 24, MUTED).move_to([ax0 - 0.12, Y(v), 0], aligned_edge=RIGHT)
                        for s, v in (("0", 0.0), ("0.1", 0.1))])
        cap = T("weight on the move k days back", 24, MUTED).move_to([ax0 + 0.15, ay1 - 0.25, 0], aligned_edge=LEFT)
        xl = VGroup(*[T(f"{k}", 24, MUTED).move_to([X(k), ay0 - 0.25, 0]) for k in (1, 20, 40, 60)])
        roll = polyline([X(0.5), X(20.5)], [Y(1 / PAR["rolling_days"])] * 2, MUTED, 6)
        gw = MAIN["garch_implied_weights"][:K]
        garch = polyline([X(k + 1) for k in range(K)], [Y(w) for w in gw], TEAL, 6)
        rw = MAIN["fit"]["ridge_weights"]
        ridge = VGroup(*[Rectangle(width=(ax1 - ax0) / K * 0.6, height=max(Y(w) - ay0, 0.02), fill_color=ACCENT,
                                   fill_opacity=1, stroke_width=0).move_to([X(k + 1), (Y(w) + ay0) / 2, 0])
                         for k, w in enumerate(rw)])
        def leg(sw, text, col, y):
            g = VGroup(sw, T(text, 24, col, SANS, "BOLD")).arrange(RIGHT, buff=0.15)
            return g.move_to([X(34), y, 0], aligned_edge=LEFT)

        lab_r = leg(Line(ORIGIN, RIGHT * 0.45, color=MUTED, stroke_width=6), "20-day: flat", INK, ay1 - 0.35)
        lab_g = leg(Line(ORIGIN, RIGHT * 0.45, color=TEAL, stroke_width=6), "GARCH: fades slowly", TEAL, ay1 - 0.8)
        lab_l = leg(Rectangle(width=0.45, height=0.26, fill_color=ACCENT, fill_opacity=1, stroke_width=0),
                    "ridge: small, learned", ACCENT, ay1 - 1.25)

        self.add(head, *ghosts, frame, ylab, cap, xl)
        c.until("One: the average")
        c.run(FadeIn(cards[0]), FadeIn(t1), Create(roll), rt=0.8)
        c.run(FadeIn(lab_r), rt=0.4)
        c.until("Two: GARCH")
        c.run(FadeIn(cards[1]), FadeIn(t2), rt=0.8)
        c.until("Tomorrow's variance")
        c.run(FadeIn(f), FadeIn(f2), rt=0.6)
        c.until("plus a share of today's variance")
        c.run(Create(garch), FadeIn(lab_g), rt=1.2)
        c.until("Three: a small")
        c.run(FadeIn(cards[2]), FadeIn(t3), rt=0.8)
        c.until("picks its own")
        c.run(LaggedStart(*[GrowFromEdge(b, DOWN) for b in ridge], lag_ratio=0.06), FadeIn(lab_l), rt=1.4)
        c.pad()


# ── B50: one storm, and the scores ─────────────────────────────────────────────
class B50_Score(Scene):
    def construct(self):
        c = Clock(self, "B50")
        head = header("THE SCORE · AGAINST THE TRUE VOLATILITY", "GARCH tracks it; ridge lags")
        tag = synthetic_tag()
        n = len(EX["true_sigma"])
        x0, x1, y0, y1 = -5.55, 0.6, -2.55, 1.15
        vmax = 2.2

        def X(i):
            return x0 + (x1 - x0) * i / (n - 1)

        def Y(v):
            return y0 + (y1 - y0) * v / vmax

        frame = Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=GHOST, stroke_width=2).move_to(
            [(x0 + x1) / 2, (y0 + y1) / 2, 0])
        ylab = VGroup(*[T(f"{v}%", 24, MUTED).move_to([x0 - 0.12, Y(v), 0], aligned_edge=RIGHT) for v in (0, 1, 2)])
        cap = T("daily volatility, 250 test days", 24, MUTED).move_to([x0, y0 - 0.32, 0], aligned_edge=LEFT)
        xs = [X(i) for i in range(n)]
        truth = polyline(xs, [Y(v) for v in EX["true_sigma"]], INK, 7)
        roll = polyline(xs, [Y(v) for v in EX["rolling"]], GHOST, 4)
        ridge = polyline(xs, [Y(v) for v in EX["ridge"]], ACCENT, 5)
        garch = polyline(xs, [Y(v) for v in EX["garch"]], TEAL, 3)
        pk = EX["peak_day"] - EX["start_test_day"]
        storm = T("storm", 24, INK, SANS, "BOLD").move_to([X(pk), Y(EX["true_sigma"][pk]) + 0.3, 0])
        lt = VGroup(Line(ORIGIN, RIGHT * 0.45, color=INK, stroke_width=7), T("true", 24, INK)).arrange(RIGHT, buff=0.12)
        lt.move_to([x0 + 0.2, y1 - 0.3, 0], aligned_edge=LEFT)

        bx0, bx1 = 1.45, 5.15
        rows = [("20-day average", SC["rolling"]["rmse_sigma_cut_vs_longrun"], GHOST, 0.45),
                ("GARCH", SC["garch"]["rmse_sigma_cut_vs_longrun"], TEAL, -0.85),
                ("Learned ridge", SC["ridge"]["rmse_sigma_cut_vs_longrun"], ACCENT, -2.15)]
        unit = T("error cut vs long-run average", 24, MUTED).move_to([bx0, 1.65, 0], aligned_edge=LEFT)
        items = []
        for lab, v, col, y in rows:
            t = T(lab, 32, INK, SERIF).move_to([bx0, y + 0.5, 0], aligned_edge=LEFT)
            lane = Rectangle(width=bx1 - bx0, height=0.5, fill_color=PANEL, fill_opacity=1, stroke_width=0).move_to(
                [(bx0 + bx1) / 2, y, 0])
            b = Rectangle(width=(bx1 - bx0) * v, height=0.5, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([bx0 + b.width / 2, y, 0])
            val = T(pc(v), 30, MUTED if col == GHOST else col, SANS, "BOLD").move_to([bx1 + 0.15, y, 0],
                                                                                aligned_edge=LEFT)
            items.append((t, lane, b, val))

        self.add(head, tag, frame, ylab, cap, unit, *[it[1] for it in items], *[it[0] for it in items])
        c.until("Scored against")
        c.run(Create(truth), FadeIn(lt), rt=1.4)
        c.until("twenty-day average cuts")
        c.run(Create(roll), GrowFromEdge(items[0][2], LEFT), FadeIn(items[0][3]), rt=1.0)
        c.until("GARCH cuts")
        c.run(Create(garch), GrowFromEdge(items[1][2], LEFT), FadeIn(items[1][3]), rt=1.0)
        c.until("The learned model")
        c.run(Create(ridge), GrowFromEdge(items[2][2], LEFT), FadeIn(items[2][3]), rt=1.0)
        c.until("In storms")
        c.run(FadeIn(storm, shift=DOWN * 0.1), Indicate(ridge, color=ACCENT, scale_factor=1.0), rt=0.8)
        c.pad()


# ── B60: 200 more markets ─────────────────────────────────────────────────────
def grid200(filled, color, x, y, empty_stroke=GHOST):
    g = VGroup()
    for k in range(200):
        sq = Square(0.2)
        if k < filled:
            sq.set_fill(color, 1).set_stroke(width=0)
        else:
            sq.set_fill(BG, 0).set_stroke(empty_stroke, 2)
        g.add(sq)
    g.arrange_in_grid(rows=10, cols=20, buff=0.07)
    g.move_to([x, y, 0])
    return g


class B60_Markets(Scene):
    def construct(self):
        c = Clock(self, "B60")
        head = header(f"{M10['markets']} MORE SYNTHETIC MARKETS", "Never once better than GARCH")
        tag = synthetic_tag()
        nr, ng = M10["ridge_beats_rolling"], M10["ridge_beats_garch"]
        lx, rx, gy = -3.05, 3.05, -0.35
        g_bg = [grid200(0, TEAL, x, gy) for x in (lx, rx)]
        g1 = grid200(nr, TEAL, lx, gy)
        g2 = grid200(ng, ACCENT, rx, gy, empty_stroke=ACCENT)
        h1 = T("learned beats 20-day average", 28, INK, SERIF).move_to([lx, 1.3, 0])
        h2 = T("learned beats GARCH", 28, INK, SERIF).move_to([rx, 1.3, 0])
        n1 = T(f"{nr} of {M10['markets']}", 40, TEAL, SANS, "BOLD").move_to([lx, -2.05, 0])
        n2 = T(f"{ng} of {M10['markets']}", 40, ACCENT, SANS, "BOLD").move_to([rx, -2.05, 0])
        chip_t = T("built by GARCH, so GARCH has home advantage", 26, INK)
        chip = card(chip_t.width + 0.6, chip_t.height + 0.4).move_to([0, -2.95, 0])
        chip_t.move_to(chip.get_center())
        chip_g = ghost(chip_t.width + 0.6, chip_t.height + 0.4).move_to(chip.get_center())

        self.add(head, tag, chip_g)
        c.until("two hundred more")
        c.run(FadeIn(g_bg[0]), FadeIn(g_bg[1]), FadeIn(h1), FadeIn(h2), rt=0.8)
        c.until("beat the twenty-day")
        self.remove(g_bg[0])
        self.add(g1)
        c.run(LaggedStart(*[FadeIn(s) for s in g1[:nr]], lag_ratio=0.01), FadeIn(n1), rt=1.4)
        c.until("never beat GARCH")
        self.remove(g_bg[1])
        self.add(g2)
        c.run(FadeIn(n2, scale=1.2), Indicate(g2, color=ACCENT, scale_factor=1.03), rt=0.9)
        c.until("home advantage")
        c.run(FadeIn(chip), FadeOut(chip_g), FadeIn(chip_t), rt=0.6)
        c.pad()


# ── B70: dark takeaway + the honest limits ────────────────────────────────────
class B70_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B70", bg=DARK)
        head = header("TAKEAWAY", "Size, yes. Direction, no.", dark=True)
        lbox = card(6.4, 3.6, DARK_PANEL).move_to([-3.0, -0.65, 0])
        lghost = ghost(6.4, 3.6, GHOST_DARK).move_to(lbox.get_center())
        l1 = T("The honest limits", 40, ON_DARK, SERIF).move_to([-5.9, 0.7, 0], aligned_edge=LEFT)
        l2 = T("· synthetic, built by GARCH", 26, ON_DARK).move_to([-5.9, 0.05, 0], aligned_edge=LEFT)
        l3 = T("· real data never shows", 26, ON_DARK).move_to([-5.9, -0.5, 0], aligned_edge=LEFT)
        l4 = T("  the true volatility", 26, ON_DARK).move_to([-5.9, -0.95, 0], aligned_edge=LEFT)

        rbox = card(5.0, 3.6, DARK_PANEL).move_to([3.5, -0.65, 0])
        rghost = ghost(5.0, 3.6, GHOST_DARK).move_to(rbox.get_center())
        r1 = T("Scored on actual", 32, ON_DARK, SERIF).move_to([1.3, 0.7, 0], aligned_edge=LEFT)
        r2 = T("squared returns, cut by:", 32, ON_DARK, SERIF).move_to([1.3, 0.2, 0], aligned_edge=LEFT)
        rows = VGroup()
        for k, (lab, key) in enumerate((("20-day average", "rolling"), ("GARCH", "garch"), ("learned ridge", "ridge"))):
            v = SC[key]["mse_var_cut_vs_longrun"]
            row = VGroup(T(lab, 26, MUTED_DARK), T(f"{v * 100:.1f}%", 26, ON_DARK, SANS, "BOLD"))
            row[0].move_to([1.3, -0.4 - 0.5 * k, 0], aligned_edge=LEFT)
            row[1].move_to([5.7, -0.4 - 0.5 * k, 0], aligned_edge=RIGHT)
            rows.add(row)
        ref1 = T("Read more: Engle (1982), Econometrica (ARCH)", 26, MUTED_DARK).move_to([-6.2, -2.8, 0],
                                                                                       aligned_edge=LEFT)
        ref2 = T("Bollerslev (1986), Journal of Econometrics (GARCH)", 26, MUTED_DARK).move_to([-6.2, -3.2, 0],
                                                                                             aligned_edge=LEFT)
        rule = Line([-6.2, 1.55, 0], [-1.2, 1.55, 0], color=ACCENT, stroke_width=6)

        self.add(head, lghost, rghost)
        c.until("Partly")
        c.run(Create(rule), rt=0.6)
        c.until("The honest limits")
        c.run(FadeIn(lbox), FadeOut(lghost), FadeIn(l1), FadeIn(l2), rt=0.7)
        c.until("in real data")
        c.run(FadeIn(l3), FadeIn(l4), rt=0.6)
        c.until("Scored against actual")
        c.run(FadeIn(rbox), FadeOut(rghost), FadeIn(r1), FadeIn(r2),
              LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.25), rt=1.2)
        c.until("The ideas come")
        c.run(FadeIn(ref1), FadeIn(ref2), rt=0.6)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = T("Can AI Forecast Volatility?", 66, INK, SERIF).move_to([0, 2.45, 0])
        logo = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(1.45)
        handle = T("@HumanitariansAI", 48, INK, SERIF)
        brand = Group(logo, handle).arrange(RIGHT, buff=0.45).move_to([0, 0.75, 0])
        pill_t = T("SUBSCRIBE", 32, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.36, width=pill_t.width + 1.0, height=0.78,
                                fill_color=ACCENT, fill_opacity=1, stroke_width=0)
        pill_g = VGroup(pill, pill_t).move_to([0, -0.75, 0])
        pill_t.move_to(pill.get_center())
        cr = VGroup(
            T("Boopesh M. · Humanitarians AI Fellow · Brutalist team", 28, INK),
            T("Narration: AI voice (Kokoro am_onyx)", 26, MUTED),
            T("Data: synthetic GARCH market (code/volatility.py)", 26, MUTED),
            T("Ideas: Engle (1982), Bollerslev (1986)", 26, MUTED),
        ).arrange(DOWN, buff=0.16).move_to([0, -2.4, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.2), FadeIn(handle), rt=0.7)
        c.run(FadeIn(cr), rt=0.5)
        c.until("Subscribe")
        c.run(FadeIn(pill_g, scale=1.15), rt=0.5)
        c.run(pill_g.animate.scale(0.94), rt=0.2)
        c.run(pill_g.animate.scale(1 / 0.94), rt=0.2)
        c.pad()
