"""scenes.py -- Manim scenes for "The 1/N Surprise" (16:9, Boopesh M.).

House look: cream ground, serif headline top-left under a small mono kicker, PANEL cards,
teal data, the accent for the one number that matters, one dark takeaway beat (B70),
Manim outro with SUBSCRIBE pill + HAI mark (B90).

THE RECEIPT: every number and chart here is read at render time from code/results.json,
written by code/one_over_n.py (numpy, seed-locked, run twice -> identical). SYNTHETIC
market: 10 assets, true average excess returns 1%..10% a year, 20% risk each, correlation 0.5.
The B60 paper numbers (14 models, 7 datasets, ~3,000 months for 25 assets) come from
DeMiguel, Garlappi & Uppal (RFS 2009), read; its Proposition 1 is re-run in the code.

TIMING: a beat's length is its measured narration (actual_duration_s in beat_sheet.json;
estimated_duration_s until audio exists). Cues sit at a phrase's character position in
that beat's narration_text, scaled to the beat length, so regenerated audio re-times the
scenes without hand edits. Scene classes are plain `BXX_Name(Scene)` (run.sh greps them).
"""
from manim import *
from pathlib import Path
import json
import math

_REEL = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-13-the-1-n-surprise")
HERE = Path(__file__).resolve().parent
if not (HERE / "code" / "results.json").is_file():      # Gate A/W run an isolated copy
    HERE = _REEL

RES = json.loads((HERE / "code" / "results.json").read_text())
PAR = RES["params"]
MAIN = RES["scenarios"]["main"]
SMALL = RES["scenarios"]["smaller_edge"]
WIN = {w["months"]: w for w in MAIN["windows"]}
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"


# ── type ──────────────────────────────────────────────────────────────────────
def T(s, size=30, color=INK, font=SANS, weight="NORMAL"):
    """Text built at 4x and scaled down (cleaner glyph outlines, same final size)."""
    return Text(s, font=font, font_size=size * 4, color=color, weight=weight).scale(0.25)


def fit(m, w):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def pct(v):
    return f"{v * 100:.0f}%".replace("-", "−")


def sr2(v):
    return f"{v:.2f}".replace("-", "−")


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


def bar(x_center, base_y, width, height, color=TEAL):
    """A vertical bar from base_y; negative height grows downward."""
    hh = height if abs(height) > 0.01 else 0.01
    r = Rectangle(width=width, height=abs(hh), fill_color=color, fill_opacity=1, stroke_width=0)
    r.move_to([x_center, base_y + hh / 2, 0])
    return r


def outline(x_center, base_y, width, height, color=GHOST, sw=2.5):
    hh = height if abs(height) > 0.01 else 0.01
    r = Rectangle(width=width, height=abs(hh), stroke_color=color, stroke_width=sw, fill_opacity=0)
    r.move_to([x_center, base_y + hh / 2, 0])
    return r


def hbar(x0, x1, y, h, color):
    r = Rectangle(width=max(0.02, x1 - x0), height=h, fill_color=color, fill_opacity=1, stroke_width=0)
    r.move_to([(x0 + x1) / 2, y, 0])
    return r


def strip(x0, x1, y0, weights, scale, color=TEAL):
    """Ten mini weight bars between x0 and x1 around the zero line y0 (scale = units per 100%)."""
    slot = (x1 - x0) / len(weights)
    return VGroup(*[bar(x0 + slot * (k + 0.5), y0, slot * 0.6, w * scale, color)
                    for k, w in enumerate(weights)])


def formula(height):
    f = SVGMobject(str(HERE / "assets" / "sharpe-fraction-ink.svg")).scale_to_fit_height(height)
    lab = T("Sharpe ratio =", 40, INK, SERIF)
    return VGroup(lab, f).arrange(RIGHT, buff=0.25)


# ── B20: the synthetic market and the three investors ─────────────────────────
class B20_Setup(Scene):
    def construct(self):
        c = Clock(self, "B20")
        mu = MAIN["mu_annual"]
        head = header("THE SETUP · SYNTHETIC MARKET", "Ten assets, three investors")
        tag = synthetic_tag()

        x0, x1, base, top = -5.2, -0.8, -2.1, 0.95
        ymax = 0.11
        slot = (x1 - x0) / 10

        def Y(v):
            return base + v / ymax * (top - base)

        axis = Line([x0, base, 0], [x1, base, 0], color=INK, stroke_width=3)
        grid = VGroup(*[DashedLine([x0, Y(v), 0], [x1, Y(v), 0], color=GHOST, stroke_width=2,
                                   dash_length=0.1) for v in (0.05, 0.10)])
        ylabs = VGroup(*[T(pct(v), 26, MUTED).move_to([x0 - 0.12, Y(v), 0], aligned_edge=RIGHT)
                         for v in (0.05, 0.10)])
        nums = VGroup(*[T(str(k + 1), 26, MUTED).move_to([x0 + slot * (k + 0.5), base - 0.28, 0])
                        for k in range(10)])
        ttl = T("true average return, per year", 28, INK).move_to([-5.95, top + 0.55, 0], aligned_edge=LEFT)
        cap = T(f"assets 1 to 10 · risk {PAR['vol_annual']:.0%} a year each", 26, MUTED).move_to(
            [-5.95, base - 0.72, 0], aligned_edge=LEFT)
        cap2 = T(f"correlation {PAR['rho']} between every pair", 26, MUTED).move_to(
            [-5.95, base - 1.12, 0], aligned_edge=LEFT)
        bars = VGroup(*[bar(x0 + slot * (k + 0.5), base, slot * 0.62, Y(v) - base) for k, v in enumerate(mu)])
        ghosts = VGroup(*[outline(x0 + slot * (k + 0.5), base, slot * 0.62, Y(v) - base)
                          for k, v in enumerate(mu)])

        # right: three investor cards, each with a mini weight strip (same scale: 0.5 units = 100%)
        cx0, cx1 = 0.4, 6.25
        sx0, sx1 = 4.15, 6.0
        cw = cx1 - cx0
        ys = (1.2, -0.38, -1.96)
        boxes = VGroup(*[card(cw, 1.38).move_to([(cx0 + cx1) / 2, y, 0]) for y in ys])
        sc = 0.5

        def texts(title, sub, y, col=INK):
            a = T(title, 38, col, SERIF).move_to([cx0 + 0.3, y + 0.25, 0], aligned_edge=LEFT)
            b = T(sub, 26, MUTED).move_to([cx0 + 0.3, y - 0.3, 0], aligned_edge=LEFT)
            return VGroup(a, b)

        t1 = texts("Equal split", "10% in every asset", ys[0])
        s1 = strip(sx0, sx1, ys[0], [0.1] * 10, sc)
        z1 = Line([sx0, ys[0], 0], [sx1, ys[0], 0], color=GHOST, stroke_width=2)
        t2 = texts("Knows the truth", "holds the best mix", ys[1])
        s2 = strip(sx0, sx1, ys[1], MAIN["true_weights"], sc)
        z2 = Line([sx0, ys[1], 0], [sx1, ys[1], 0], color=GHOST, stroke_width=2)
        t3 = texts("The optimiser", "estimates from 5 years", ys[2], ACCENT)
        q = T("?", 64, ACCENT, SERIF).move_to([(sx0 + sx1) / 2, ys[2], 0])

        self.add(head, tag, axis, grid, ylabs, nums, ttl, cap, cap2, ghosts, boxes, z1, z2)
        c.until("ten assets")
        c.run(FadeOut(ghosts), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.12), rt=1.6)
        c.until("One investor splits")
        c.run(FadeIn(t1), LaggedStart(*[GrowFromEdge(b, DOWN) for b in s1], lag_ratio=0.06), rt=0.8)
        c.until("One knows")
        c.run(FadeIn(t2), LaggedStart(*[FadeIn(b) for b in s2], lag_ratio=0.08), rt=0.9)
        c.until("The optimiser")
        c.run(FadeIn(t3), FadeIn(q, scale=1.2), rt=0.7)
        c.run(Indicate(t3[0], color=ACCENT, scale_factor=1.05), rt=0.7)
        c.pad()


# ── B30: what five years of data shows (the median history) ───────────────────
class B30_Estimates(Scene):
    def construct(self):
        c = Clock(self, "B30")
        mu = MAIN["mu_annual"]
        ex = MAIN["example_60"]
        est = ex["est_mu_annual"]
        err = MAIN["mu_error_60"]
        head = header("FIVE YEARS OF DATA · ONE TYPICAL HISTORY", "The estimates are mostly noise")
        tag = synthetic_tag()

        # left: true means (bars) vs 60-month estimates (dots)
        x0, x1, base, top = -5.2, -0.9, -2.2, 1.0
        ymax = max(0.35, math.ceil(max(est) / 0.05) * 0.05)
        ymin = min(0.0, math.floor(min(est) / 0.05) * 0.05)
        slot = (x1 - x0) / 10

        def Y(v):
            return base + (v - ymin) / (ymax - ymin) * (top - base)

        zero = Y(0.0)
        axis = Line([x0, zero, 0], [x1, zero, 0], color=INK, stroke_width=3)
        gv = [v / 100 for v in range(10, int(ymax * 100) + 1, 10)]
        grid = VGroup(*[DashedLine([x0, Y(v), 0], [x1, Y(v), 0], color=GHOST, stroke_width=2,
                                   dash_length=0.1) for v in gv])
        ylabs = VGroup(*[T(pct(v), 26, MUTED).move_to([x0 - 0.12, Y(v), 0], aligned_edge=RIGHT) for v in gv])
        nums = VGroup(*[T(str(k + 1), 26, MUTED).move_to([x0 + slot * (k + 0.5), base - 0.28, 0])
                        for k in range(10)])
        ttl = T("average return, per year", 28, INK).move_to([-5.95, top + 0.5, 0], aligned_edge=LEFT)
        bars = VGroup(*[bar(x0 + slot * (k + 0.5), zero, slot * 0.6, Y(v) - zero) for k, v in enumerate(mu)])
        dots = VGroup(*[Dot([x0 + slot * (k + 0.5), Y(v), 0], radius=0.11, color=ACCENT)
                        for k, v in enumerate(est)])
        lg1 = VGroup(Square(0.24, fill_color=TEAL, fill_opacity=1, stroke_width=0),
                     T("true", 26, INK)).arrange(RIGHT, buff=0.15)
        lg2 = VGroup(Dot(radius=0.11, color=ACCENT), T("5-year estimate", 26, INK)).arrange(RIGHT, buff=0.15)
        lg = VGroup(lg1, lg2).arrange(RIGHT, buff=0.45).move_to([-5.95, base - 0.75, 0], aligned_edge=LEFT)
        ring = Circle(radius=0.24, color=ACCENT, stroke_width=6).move_to(dots[0].get_center())

        # right, phase 1: the error card
        rx0, rx1 = 0.55, 6.25
        ebox = card(rx1 - rx0, 3.55).move_to([(rx0 + rx1) / 2, -0.55, 0])
        e1 = T(f"{err['mean_abs_error_annual'] * 100:.0f} pts", 64, ACCENT, SERIF).move_to(
            [rx0 + 0.35, 0.72, 0], aligned_edge=LEFT)
        e1s = T("typical error of each estimate", 26, MUTED).move_to([rx0 + 0.35, 0.17, 0], aligned_edge=LEFT)
        e2 = T(f"{err['gap_between_neighbours_annual'] * 100:.0f} pt", 64, INK, SERIF).move_to(
            [rx0 + 0.35, -0.5, 0], aligned_edge=LEFT)
        e2s = T("true gap between neighbours", 26, MUTED).move_to([rx0 + 0.35, -1.05, 0], aligned_edge=LEFT)
        e3 = VGroup(T(f"asset 1: true {pct(mu[0])}", 28, ACCENT, SANS, "BOLD"),
                    T(f"estimated at {pct(est[0])}", 28, ACCENT, SANS, "BOLD")).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12).move_to([rx0 + 0.35, -1.78, 0], aligned_edge=LEFT)
        phase1 = VGroup(e1, e1s, e2, e2s, e3)

        # right, phase 2: that history's weights vs the true best mix (outlines)
        wx0, wx1 = 1.45, 6.0
        wslot = (wx1 - wx0) / 10
        wtop, wbase = 1.0, -2.2
        wz = (wtop + wbase) / 2
        wsc = (wtop - wbase) / 2                     # units per 100%
        w_ttl = T("its weights, % of the money", 28, INK).move_to([rx0, top + 0.5, 0], aligned_edge=LEFT)
        w_axis = Line([wx0, wz, 0], [wx1, wz, 0], color=INK, stroke_width=3)
        w_grid = VGroup(*[DashedLine([wx0, wz + s * wsc, 0], [wx1, wz + s * wsc, 0], color=GHOST,
                                     stroke_width=2, dash_length=0.1) for s in (-1, 1)])
        w_lab = VGroup(*[T(t, 26, MUTED).move_to([wx0 - 0.12, wz + s * wsc, 0], aligned_edge=RIGHT)
                         for t, s in (("+100%", 1), ("0", 0), ("−100%", -1))])
        w_nums = VGroup(*[T(str(k + 1), 26, MUTED).move_to([wx0 + wslot * (k + 0.5), wbase - 0.28, 0])
                          for k in range(10)])
        w_true = VGroup(*[outline(wx0 + wslot * (k + 0.5), wz, wslot * 0.62, w * wsc)
                          for k, w in enumerate(MAIN["true_weights"])])
        w_est = VGroup(*[bar(wx0 + wslot * (k + 0.5), wz, wslot * 0.62, w * wsc,
                             ACCENT if k == 0 else TEAL) for k, w in enumerate(ex["weights"])])
        w_lg = VGroup(VGroup(Square(0.24, fill_color=TEAL, fill_opacity=1, stroke_width=0),
                             T("optimiser", 26, INK)).arrange(RIGHT, buff=0.15),
                      VGroup(Square(0.24, stroke_color=GHOST, stroke_width=2.5, fill_opacity=0),
                             T("true best mix", 26, INK)).arrange(RIGHT, buff=0.15)
                      ).arrange(RIGHT, buff=0.4).move_to([rx0, base - 0.75, 0], aligned_edge=LEFT)
        w1 = ex["weights"][0]
        w_call = T(f"+{w1 * 100:.0f}%", 28, ACCENT, SANS, "BOLD").move_to(
            [wx0 + wslot * 0.5 + 0.05, wz + w1 * wsc + 0.25, 0], aligned_edge=LEFT)

        self.add(head, tag, axis, grid, ylabs, nums, ttl, bars, lg1, ebox)
        c.until("dots are the estimates")
        c.run(LaggedStart(*[FadeIn(d, shift=DOWN * 0.4) for d in dots], lag_ratio=0.08), FadeIn(lg2), rt=1.4)
        c.until("off by")
        c.run(FadeIn(e1), FadeIn(e1s), rt=0.6)
        c.until("neighbouring")
        c.run(FadeIn(e2), FadeIn(e2s), rt=0.6)
        c.until("The worst asset")
        c.run(Create(ring), FadeIn(e3), rt=0.7)
        c.until("trusts these numbers")
        c.run(FadeOut(phase1), FadeOut(ebox), rt=0.5)
        c.run(FadeIn(w_ttl), FadeIn(w_axis), FadeIn(w_grid), FadeIn(w_lab), FadeIn(w_nums), FadeIn(w_true),
              FadeIn(w_lg), rt=0.6)
        c.until("buys the worst asset")
        c.run(LaggedStart(*[GrowFromEdge(b, DOWN if ex["weights"][k] >= 0 else UP)
                            for k, b in enumerate(w_est)], lag_ratio=0.08), rt=1.4)
        c.run(FadeIn(w_call), rt=0.4)
        c.pad()


# ── B40: the score on new months ──────────────────────────────────────────────
class B40_Score(Scene):
    def construct(self):
        c = Clock(self, "B40")
        s_opt, s_ew, s_mv = MAIN["sharpe_opt"], MAIN["sharpe_ew"], WIN[60]["mean"]
        hist = MAIN["hist_60"]
        head = header("THE SCORE · NEW MONTHS, SAME MARKET", "Sharpe ratio, per year")
        tag = synthetic_tag()
        fbox = card(5.3, 1.0).move_to([3.6, 1.8, 0])
        form = formula(0.62).move_to(fbox.get_center())
        fit(form, 4.9)

        lo, hi = -0.4, 0.8
        x0, x1 = -2.2, 5.8

        def X(s):
            return x0 + (s - lo) / (hi - lo) * (x1 - x0)

        rows = [("Knows the truth", s_opt, TEAL, 0.8), ("Equal split", s_ew, MUTED, 0.0),
                ("Optimiser, 5 years", s_mv, ACCENT, -0.8)]
        lanes, labels, bars, vals = VGroup(), VGroup(), [], []
        for name, s, col, y in rows:
            lanes.add(Rectangle(width=X(hi) - X(0), height=0.5, fill_color=PANEL, fill_opacity=1,
                                stroke_width=0).move_to([(X(0) + X(hi)) / 2, y, 0]))
            labels.add(T(name, 36, ACCENT if col == ACCENT else INK, SERIF).move_to([-6.25, y, 0],
                                                                                aligned_edge=LEFT))
            b = hbar(X(0), X(s), y, 0.5, col)
            v = T(sr2(s), 30, ON_DARK, SANS, "BOLD").move_to([X(s) - 0.12, y, 0], aligned_edge=RIGHT)
            bars.append(b)
            vals.append(v)
        avg = T("average of 1,000 histories", 26, MUTED).move_to([-6.25, -1.25, 0], aligned_edge=LEFT)

        hb, hmax = -2.7, 1.2
        top_count = max(hist["counts"])
        hbars = VGroup()
        for k, cnt in enumerate(hist["counts"]):
            a, b_ = hist["edges"][k], hist["edges"][k + 1]
            if b_ <= lo or a >= hi:
                assert cnt == 0
                continue
            hbars.add(bar((X(a) + X(b_)) / 2, hb, (X(b_) - X(a)) * 0.82, cnt / top_count * hmax, TEAL))
        axis = Line([X(lo), hb, 0], [X(hi), hb, 0], color=INK, stroke_width=3)
        ticks = VGroup(*[Line([X(v), hb, 0], [X(v), hb - 0.1, 0], color=INK, stroke_width=3)
                         for v in (-0.4, 0, 0.4, 0.8)])
        tls = VGroup(*[T(sr2(v) if v else "0", 26, MUTED).move_to([X(v), hb - 0.32, 0])
                       for v in (-0.4, 0, 0.4, 0.8)])
        zero = DashedLine([X(0), hb, 0], [X(0), 1.05, 0], color=GHOST, stroke_width=2, dash_length=0.08)
        ewline = DashedLine([X(s_ew), hb, 0], [X(s_ew), -0.25, 0], color=INK, stroke_width=3, dash_length=0.1)
        hcap = T("one score per history", 26, MUTED).move_to([-6.25, -1.85, 0], aligned_edge=LEFT)
        beat = T(f"{WIN[60]['beat_ew'] * 100:.1f}% beat", 36, ACCENT, SANS, "BOLD").move_to(
            [-6.25, -2.35, 0], aligned_edge=LEFT)
        beat2 = T("the equal split", 26, MUTED).move_to([-6.25, -2.8, 0], aligned_edge=LEFT)

        self.add(head, tag, fbox, lanes, labels, axis, ticks, tls, zero)
        c.until("Sharpe ratio")
        c.run(FadeIn(form), rt=0.7)
        c.until("Knowing the")
        c.run(GrowFromEdge(bars[0], LEFT), rt=0.9)
        c.run(FadeIn(vals[0]), rt=0.3)
        c.until("Equal split")
        c.run(GrowFromEdge(bars[1], LEFT), rt=0.8)
        c.run(FadeIn(vals[1]), Create(ewline), rt=0.5)
        c.until("The optimiser")
        c.run(GrowFromEdge(bars[2], LEFT), FadeIn(avg), rt=0.8)
        c.run(FadeIn(vals[2]), FadeIn(hcap), LaggedStart(*[GrowFromEdge(b, DOWN) for b in hbars],
                                                         lag_ratio=0.04), rt=1.4)
        c.until("less than half")
        c.run(FadeIn(beat, shift=UP * 0.1), FadeIn(beat2), rt=0.6)
        c.pad()


# ── B50: how many years until it wins 9 times in 10 ───────────────────────────
class B50_MoreData(Scene):
    def construct(self):
        c = Clock(self, "B50")
        head = header("MORE DATA · 1,000 HISTORIES PER WINDOW", "How long until it wins?")
        tag = synthetic_tag()
        x0, x1, y0, y1 = -4.6, 5.9, -2.2, 1.05
        l0, l1 = math.log10(5), math.log10(500)

        def P(years, share):
            return [x0 + (math.log10(years) - l0) / (l1 - l0) * (x1 - x0), y0 + share * (y1 - y0), 0]

        axes = VGroup(Line([x0, y0, 0], [x1, y0, 0], color=INK, stroke_width=3),
                      Line([x0, y0, 0], [x0, y1 + 0.05, 0], color=INK, stroke_width=3))
        grid = VGroup(*[DashedLine(P(5, s), P(500, s), color=GHOST, stroke_width=2, dash_length=0.1)
                        for s in (0.5, 1.0)])
        nine = DashedLine(P(5, 0.9), P(500, 0.9), color=ACCENT, stroke_width=3, dash_length=0.12)
        nine_l = T("9 in 10", 26, ACCENT, SANS, "BOLD").move_to([x0 + 0.15, P(5, 0.9)[1] - 0.24, 0],
                                                              aligned_edge=LEFT)
        ylabs = VGroup(*[T(t, 26, MUTED).move_to([x0 - 0.12, P(5, s)[1], 0], aligned_edge=RIGHT)
                         for t, s in (("0%", 0), ("50%", 0.5), ("100%", 1.0))])
        xt = (5, 10, 20, 50, 100, 200, 500)
        xlabs = VGroup(*[T(str(v), 26, MUTED).move_to([P(v, 0)[0], y0 - 0.3, 0]) for v in xt])
        xttl = T("years of data (log scale)", 26, MUTED).move_to([(x0 + x1) / 2, y0 - 0.72, 0])
        yttl = T("histories where it beats the equal split", 28, INK).move_to([-5.95, y1 + 0.45, 0],
                                                                            aligned_edge=LEFT)

        def curve(sc, color, width):
            pts = [P(w["years"], w["beat_ew"]) for w in sc["windows"]]
            return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)

        main = curve(MAIN, TEAL, 7)
        small = curve(SMALL, MUTED, 6)
        cm = MAIN["crossover"]["nine_in_ten_months"]
        cs = SMALL["crossover"]["nine_in_ten_months"]
        wm = {w["months"]: w for w in MAIN["windows"]}[cm]
        ws = {w["months"]: w for w in SMALL["windows"]}[cs]
        dm = Dot(P(wm["years"], wm["beat_ew"]), radius=0.13, color=ACCENT)
        ds = Dot(P(ws["years"], ws["beat_ew"]), radius=0.13, color=INK)
        lm = T(f"{cm // 12} years", 34, ACCENT, SANS, "BOLD").next_to(dm, DR, buff=0.15)
        ls = T(f"{cs // 12} years", 34, INK, SANS, "BOLD").next_to(ds, DR, buff=0.15)
        leg1 = VGroup(Line(ORIGIN, RIGHT * 0.6, color=TEAL, stroke_width=7),
                      T(f"best mix {MAIN['edge_ratio']:.0f}× the equal split", 26, INK)).arrange(RIGHT, buff=0.2)
        leg2 = VGroup(Line(ORIGIN, RIGHT * 0.6, color=MUTED, stroke_width=6),
                      T("differences halved", 26, INK)).arrange(RIGHT, buff=0.2)
        leg1.move_to([1.0, -1.25, 0], aligned_edge=LEFT)
        leg2.move_to([1.0, -1.75, 0], aligned_edge=LEFT)
        ghost_main = curve(MAIN, GHOST, 2)

        self.add(head, tag, axes, grid, nine, nine_l, ylabs, xlabs, xttl, yttl, ghost_main)
        c.until("More data helps")
        c.run(Create(main), FadeIn(leg1[0]), rt=2.2)
        c.until("twenty years")
        c.run(FadeIn(dm, scale=1.4), FadeIn(lm), rt=0.6)
        c.until("twice as good")
        c.run(FadeIn(leg1[1]), rt=0.6)
        c.until("Halve the differences")
        c.run(Create(small), FadeIn(leg2), rt=2.0)
        c.until("more than a hundred")
        c.run(FadeIn(ds, scale=1.4), FadeIn(ls), rt=0.6)
        c.pad()


# ── B60: the paper ────────────────────────────────────────────────────────────
class B60_Paper(Scene):
    def construct(self):
        c = Clock(self, "B60")
        head = header("REAL DATA · DEMIGUEL, GARLAPPI & UPPAL, 2009", "None beat 1/N consistently")
        p1 = RES["prop1_check"]["E"]["computed"]["25"]

        # left: 14 models x 7 datasets
        gx0, gtop, cs = -6.0, 1.05, 0.255
        cells = VGroup(*[Square(cs - 0.05, fill_color=TEAL, fill_opacity=0.85, stroke_width=0)
                         .move_to([gx0 + cs * (j + 0.5), gtop - cs * (i + 0.5), 0])
                         for i in range(14) for j in range(7)])
        cghost = VGroup(*[Square(cs - 0.05, stroke_color=GHOST, stroke_width=1.5, fill_opacity=0)
                          .move_to(s.get_center()) for s in cells])
        g1 = T("14 models", 28, INK, SANS, "BOLD").move_to([gx0, gtop + 0.65, 0], aligned_edge=LEFT)
        g2 = T("× 7 datasets", 26, MUTED).move_to([gx0, gtop + 0.3, 0], aligned_edge=LEFT)

        # right: verdict, then months needed
        rx = -3.05
        v1 = T("None was consistently better than 1/N", 40, INK, SERIF).move_to([rx, 1.2, 0], aligned_edge=LEFT)
        v2 = T("on Sharpe ratio, certainty-equivalent return or turnover", 24, MUTED).move_to(
            [rx, 0.75, 0], aligned_edge=LEFT)
        fit(v1, 6.25 - rx)
        fit(v2, 6.25 - rx)
        mx0, mx1 = rx, 6.15

        def M(m):
            return mx0 + m / 3000 * (mx1 - mx0)

        l1 = T("data such models typically use: 60 or 120 months", 26, MUTED).move_to(
            [rx, -0.05, 0], aligned_edge=LEFT)
        lane1 = hbar(mx0, mx1, -0.55, 0.5, PANEL)
        b1 = hbar(mx0, M(120), -0.55, 0.5, TEAL)
        b1l = T("120", 28, INK, SANS, "BOLD").move_to([M(120) + 0.15, -0.55, 0], aligned_edge=LEFT)
        l2 = T("needed for 25 assets (US-stock calibration)", 26, MUTED).move_to(
            [rx, -1.25, 0], aligned_edge=LEFT)
        lane2 = hbar(mx0, mx1, -1.75, 0.5, PANEL)
        b2 = hbar(mx0, M(3000), -1.75, 0.5, ACCENT)
        b2l = T("about 3,000 months", 28, ON_DARK, SANS, "BOLD").move_to([M(3000) - 0.2, -1.75, 0],
                                                                       aligned_edge=RIGHT)
        yrs = T(f"= {3000 // 12} years", 40, ACCENT, SERIF).move_to([M(3000), -2.4, 0], aligned_edge=RIGHT)
        src = fit(T(f"RFS 22(5), 2009 · re-run in code: {p1:,} months", 26, MUTED), 6.2 - rx).move_to(
            [rx, -3.0, 0], aligned_edge=LEFT)

        self.add(head, cghost, g1, g2, lane1, lane2, l1, l2)
        c.until("fourteen optimising models")
        c.run(LaggedStart(*[FadeIn(s) for s in cells], lag_ratio=0.01), rt=1.8)
        c.until("None was")
        c.run(FadeIn(v1), FadeIn(v2), rt=0.7)
        c.until("Calibrated")
        c.run(GrowFromEdge(b1, LEFT), FadeIn(b1l), rt=0.6)
        c.until("three thousand months")
        c.run(GrowFromEdge(b2, LEFT), rt=1.4)
        c.run(FadeIn(b2l), FadeIn(src), rt=0.5)
        c.until("two hundred and fifty years")
        c.run(FadeIn(yrs, shift=UP * 0.1), rt=0.6)
        c.pad()


# ── B70: dark takeaway ────────────────────────────────────────────────────────
class B70_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B70", bg=DARK)
        head = header("TAKEAWAY", "Estimation error eats the edge", dark=True)
        s_opt, s_ew, s_mv = MAIN["sharpe_opt"], MAIN["sharpe_ew"], WIN[60]["mean"]
        x0, x1 = -6.0, 6.0

        def X(s):
            return x0 + s / 0.8 * (x1 - x0)

        by = 0.45
        ttl = T("Sharpe ratio per year", 26, MUTED_DARK).move_to([x0, 1.65, 0], aligned_edge=LEFT)
        full = hbar(X(0), X(s_opt), by, 0.62, ON_DARK)
        eaten = hbar(X(s_mv), X(s_opt), by, 0.62, DARK_PANEL)
        eaten_o = Rectangle(width=X(s_opt) - X(s_mv), height=0.62, stroke_color=GHOST_DARK,
                            stroke_width=3).move_to(eaten.get_center())
        lab_eat = T("eaten by estimation error", 28, MUTED_DARK).move_to(eaten.get_center())
        ew = DashedLine([X(s_ew), by - 0.5, 0], [X(s_ew), by + 0.5, 0], color=MUTED_DARK, stroke_width=3,
                        dash_length=0.08)
        lab_opt = T(f"best mix {sr2(s_opt)}", 28, ON_DARK, SANS, "BOLD").move_to([X(s_opt), by + 0.62, 0],
                                                                               aligned_edge=RIGHT)
        lab_mv = T(f"optimiser {sr2(s_mv)}", 28, ON_DARK, SANS, "BOLD").move_to([X(s_mv), by + 0.62, 0],
                                                                             aligned_edge=RIGHT)
        lab_ew = T(f"equal split {sr2(s_ew)}", 26, MUTED_DARK).move_to([X(s_ew), by - 0.75, 0])

        cy = -1.45
        cg = Rectangle(width=x1 - x0, height=1.3, stroke_color=GHOST_DARK, stroke_width=2).move_to([0, cy, 0])
        cb = card(x1 - x0, 1.3, DARK_PANEL).move_to([0, cy, 0])
        k1 = T("This was a synthetic market:", 34, ON_DARK, SERIF).move_to([x0 + 0.35, cy + 0.27, 0],
                                                                           aligned_edge=LEFT)
        k2 = T("normal returns · the same means every month · kinder to the optimiser", 26, ON_DARK).move_to(
            [x0 + 0.35, cy - 0.3, 0], aligned_edge=LEFT)
        fit(k2, x1 - x0 - 0.7)
        rule = T("Before you trust a model, check it beats 1/N out of sample.", 36, ON_DARK, SERIF).move_to(
            [x0, -2.75, 0], aligned_edge=LEFT)
        fit(rule, x1 - x0)

        self.add(head, ttl, full, ew, lab_ew, lab_opt, cg)
        c.until("Estimation error eats")
        c.run(FadeIn(eaten), Create(eaten_o), rt=1.4)
        c.run(FadeIn(lab_mv), FadeIn(lab_eat), rt=0.6)
        c.until("synthetic")
        c.run(FadeIn(cb), FadeOut(cg), FadeIn(k1), rt=0.6)
        c.run(FadeIn(k2, shift=RIGHT * 0.15), rt=0.8)
        c.until("The lesson")
        c.run(FadeIn(rule, shift=UP * 0.1), rt=0.8)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = T("The 1/N Surprise", 66, INK, SERIF).move_to([0, 2.5, 0])
        logo = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(1.4)
        handle = T("@HumanitariansAI", 48, INK, SERIF)
        Group(logo, handle).arrange(RIGHT, buff=0.45).move_to([0, 1.0, 0])
        pill_t = T("SUBSCRIBE", 32, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.36, width=pill_t.width + 1.0, height=0.78,
                                fill_color=ACCENT, fill_opacity=1, stroke_width=0)
        pill_g = VGroup(pill, pill_t).move_to([0, -0.4, 0])
        pill_t.move_to(pill.get_center())
        cr = VGroup(
            T("Boopesh M. · Humanitarians AI Fellow · Brutalist team", 28, INK),
            T("Narration: AI voice (Kokoro am_onyx)", 26, MUTED),
            T("Data: synthetic market (code/one_over_n.py)", 26, MUTED),
            T("Paper: DeMiguel, Garlappi & Uppal, RFS 2009", 26, MUTED),
        ).arrange(DOWN, buff=0.16).move_to([0, -2.25, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.2), FadeIn(handle), rt=0.7)
        c.run(FadeIn(cr), rt=0.5)
        c.until("Subscribe")
        c.run(FadeIn(pill_g, scale=1.15), rt=0.5)
        c.run(pill_g.animate.scale(0.94), rt=0.2)
        c.run(pill_g.animate.scale(1 / 0.94), rt=0.2)
        c.pad()
