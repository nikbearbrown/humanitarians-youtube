"""scenes.py -- Manim scenes for "Can AI Find a Market's Hidden Drivers?" (16:9, Boopesh M.).
BACKFILL: week covered 20-26 Dec 2026 (week 11); built 28 Dec 2026, New York time.

House look (as the week 10 STEM reel): cream ground, serif headline top-left under a small mono
kicker, PANEL cards, teal data, the accent for the one number that matters, one dark takeaway
beat (B70), Manim outro with SUBSCRIBE pill + HAI mark (B90).

THE RECEIPT: every number and chart here is read at render time from code/results.json,
written by code/hidden_drivers.py (numpy simulation, seed-locked, run twice -> identical).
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

_REEL = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-28-backfill-dec-20-26-hidden-drivers")
HERE = Path(__file__).resolve().parent
if not (HERE / "code" / "results.json").is_file():      # Gate A/W run an isolated copy
    HERE = _REEL

RES = json.loads((HERE / "code" / "results.json").read_text())
PAR, MAIN = RES["params"], RES["main"]
PIC, HED = MAIN["picture"], MAIN["hedge"]
NZ = RES["main_noise_x2"]
S1 = RES["markets_noise1"]["summary"]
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


def polyline(xs, ys, color, width, opacity=1.0):
    return VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners(
        [np.array([x, y, 0.0]) for x, y in zip(xs, ys)])


# ── B20: the synthetic market ─────────────────────────────────────────────────
class B20_Data(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("THE DATA · A MARKET I BUILT", "Fifty stocks, three hidden drivers")
        tag = synthetic_tag()
        cum = np.array(PIC["cum_every5"])                     # stock x time (every 5th day)
        nst, npt = cum.shape
        x0, x1, y0, y1 = -5.0, 0.3, -2.0, 1.35
        vmin, vmax = -160.0, 240.0

        def X(i):
            return x0 + (x1 - x0) * i / (npt - 1)

        def Y(v):
            return y0 + (y1 - y0) * (v - vmin) / (vmax - vmin)

        frame = Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=GHOST, stroke_width=2).move_to(
            [(x0 + x1) / 2, (y0 + y1) / 2, 0])
        zero = DashedLine([x0, Y(0), 0], [x1, Y(0), 0], color=GHOST, stroke_width=2, dash_length=0.08)
        ylab = VGroup(*[T(s, 24, MUTED).move_to([x0 - 0.12, Y(v), 0], aligned_edge=RIGHT)
                        for s, v in (("+200%", 200), ("0%", 0), ("−100%", -100))])
        cap = T("one line per stock, running total", 24, MUTED).move_to(
            [x0, y0 - 0.32, 0], aligned_edge=LEFT)
        xs = [X(i) for i in range(npt)]
        paths = VGroup(*[polyline(xs, [Y(v) for v in cum[s]], TEAL if s < nst // 2 else ACCENT, 1.6, 0.75)
                         for s in range(nst)])

        rx0, cw = 0.95, 5.2
        fc = card(cw, 1.9).move_to([rx0 + cw / 2, 0.6, 0])
        fg = ghost(cw, 1.9).move_to(fc.get_center())
        f = SVGMobject(str(HERE / "assets" / "drivers-formula-ink.svg")).scale_to_fit_width(cw - 0.5)
        f.move_to([rx0 + cw / 2, 1.08, 0])
        f2 = T("exposures × drivers,", 24, MUTED).move_to([rx0 + 0.3, 0.45, 0], aligned_edge=LEFT)
        f3 = T("+ the stock's own noise", 24, MUTED).move_to([rx0 + 0.3, 0.05, 0], aligned_edge=LEFT)
        chips = VGroup()
        for k, name in enumerate(("f1 · the whole market", "f2 · a sector", "f3 · interest rates")):
            t = T(name, 26, INK, SANS, "BOLD")
            t.move_to([rx0 + 0.3, -0.75 - 0.45 * k, 0], aligned_edge=LEFT)
            chips.add(t)
        truth = T("known to me, not to PCA", 24, ACCENT, SANS, "BOLD").move_to(
            [rx0 + 0.3, -2.2, 0], aligned_edge=LEFT)

        ty0, ty1, tyy = -5.0, 6.1, -2.95
        half = (ty0 + ty1) / 2
        tr = Rectangle(width=half - ty0, height=0.5, fill_color=PANEL, fill_opacity=1, stroke_width=0)
        tr.move_to([(ty0 + half) / 2, tyy, 0])
        te = Rectangle(width=ty1 - half, height=0.5, fill_color=TEAL, fill_opacity=1, stroke_width=0)
        te.move_to([(half + ty1) / 2, tyy, 0])
        trt = T(f"learn: {PAR['learn_years']} years", 26, INK, SANS, "BOLD").move_to(tr.get_center())
        tet = T(f"test: {PAR['test_years']} years", 26, ON_DARK, SANS, "BOLD").move_to(te.get_center())
        tghost = Rectangle(width=ty1 - ty0, height=0.5, stroke_color=GHOST, stroke_width=2).move_to(
            [(ty0 + ty1) / 2, tyy, 0])

        self.add(head, tag, frame, zero, ylab, fg, tghost)
        c.until("fifty stocks")
        c.run(Create(paths), FadeIn(cap), rt=2.4)
        c.until("three hidden drivers")
        c.run(FadeIn(fc), FadeOut(fg), FadeIn(f), FadeIn(f2), FadeIn(f3), rt=0.8)
        c.run(LaggedStart(*[FadeIn(ch) for ch in chips], lag_ratio=0.3), rt=0.9)
        c.until("I know the truth")
        c.run(FadeIn(truth), rt=0.5)
        c.until("Five years are")
        c.run(GrowFromEdge(tr, LEFT), FadeIn(trt), rt=0.6)
        c.run(GrowFromEdge(te, LEFT), FadeIn(tet), rt=0.6)
        c.pad()


# ── B30: PCA, and how much the top components explain ─────────────────────────
class B30_PCA(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("PCA · RETURNS ONLY, NO LABELS", "Three directions, then noise")
        tag = synthetic_tag()
        sh = MAIN["share_learn"][:PAR["kmax"]]
        K = len(sh)
        x0, x1, y0, y1 = -5.2, 0.7, -2.3, 1.0
        vmax = 0.33

        def Y(v):
            return y0 + (y1 - y0) * v / vmax

        slot = (x1 - x0) / K
        frame = Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=GHOST, stroke_width=2).move_to(
            [(x0 + x1) / 2, (y0 + y1) / 2, 0])
        ylab = VGroup(*[T(s, 24, MUTED).move_to([x0 - 0.12, Y(v), 0], aligned_edge=RIGHT)
                        for s, v in (("0%", 0.0), ("10%", 0.1), ("20%", 0.2))])
        grid = VGroup(*[DashedLine([x0, Y(v), 0], [x1, Y(v), 0], color=GHOST, stroke_width=1.5, dash_length=0.08)
                        for v in (0.1, 0.2)])
        bars, bars_hi, vals = VGroup(), VGroup(), VGroup()
        for k, v in enumerate(sh):
            xc = x0 + slot * (k + 0.5)
            b = Rectangle(width=slot * 0.62, height=max(Y(v) - y0, 0.02), fill_color=GHOST, fill_opacity=1,
                          stroke_width=0).move_to([xc, (Y(v) + y0) / 2, 0])
            bars.add(b)
            if k < 3:
                bh = b.copy().set_fill(TEAL, 1)
                bars_hi.add(bh)
                vals.add(T(pc(v), 24, TEAL, SANS, "BOLD").next_to(b, UP, buff=0.1))
        xl = VGroup(*[T(str(k + 1), 24, MUTED).move_to([x0 + slot * (k + 0.5), y0 - 0.25, 0]) for k in range(K)])
        cap = T("component (learning years)", 24, MUTED).move_to([(x0 + x1) / 2, y0 - 0.62, 0])
        ylab2 = T("share of movement explained", 24, MUTED).move_to([x0, y1 + 0.32, 0], aligned_edge=LEFT)
        tail_y = Y(max(sh[3:])) + 0.35
        brk = Line([x0 + slot * 3.15, tail_y, 0], [x1 - slot * 0.15, tail_y, 0], color=INK, stroke_width=3)
        brk_t = T("small and flat: noise", 24, INK, SANS, "BOLD").next_to(brk, UP, buff=0.1)

        rx0, rx1 = 1.55, 6.0
        rc = card(rx1 - rx0, 3.5).move_to([(rx0 + rx1) / 2, -0.6, 0])
        rg = ghost(rx1 - rx0, 3.5).move_to(rc.get_center())
        r1 = T("Top three explain", 32, INK, SERIF).move_to([rx0 + 0.3, 0.75, 0], aligned_edge=LEFT)
        big = T(pc(MAIN["top3_share_learn"]), 72, TEAL, SANS, "BOLD").move_to([rx0 + 0.3, 0.05, 0], aligned_edge=LEFT)
        r2 = T("of the daily movement", 24, MUTED).move_to([rx0 + 0.3, -0.58, 0], aligned_edge=LEFT)
        bw = rx1 - rx0 - 0.6
        by = -1.25
        lane = Rectangle(width=bw, height=0.4, fill_color=BG, fill_opacity=1, stroke_width=0).move_to(
            [rx0 + 0.3 + bw / 2, by, 0])
        bar = Rectangle(width=bw * MAIN["top3_share_learn"], height=0.4, fill_color=TEAL, fill_opacity=1,
                        stroke_width=0).move_to([rx0 + 0.3 + bw * MAIN["top3_share_learn"] / 2, by, 0])
        tx = rx0 + 0.3 + bw * MAIN["true_share"]
        mark = Line([tx, by - 0.38, 0], [tx, by + 0.38, 0], color=ACCENT, stroke_width=6)
        mt = T(f"true share: {pc(MAIN['true_share'])}", 26, ACCENT, SANS, "BOLD").move_to(
            [rx0 + 0.3, by - 0.7, 0], aligned_edge=LEFT)
        nolab = T("no labels given", 24, ACCENT, MONO, "BOLD")
        nob = card(nolab.width + 0.4, nolab.height + 0.28).move_to([rx0, 1.6, 0], aligned_edge=LEFT)
        nolab.move_to(nob.get_center())

        self.add(head, tag, frame, grid, ylab, ylab2, xl, cap, rg)
        c.until("nobody tells it")
        c.run(FadeIn(nob), FadeIn(nolab), rt=0.5)
        c.until("It finds the directions")
        c.run(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), rt=1.4)
        c.until("Its top three")
        c.run(*[FadeIn(b) for b in bars_hi], FadeIn(vals), FadeIn(rc), FadeOut(rg), FadeIn(r1), FadeIn(big),
              FadeIn(r2), FadeIn(lane), GrowFromEdge(bar, LEFT), rt=1.0)
        c.until("The true share")
        c.run(Create(mark), FadeIn(mt), rt=0.6)
        c.until("soaks up noise")
        c.run(Create(brk), FadeIn(brk_t), rt=0.6)
        c.pad()


# ── B40: does each component match a true driver? ─────────────────────────────
class B40_Match(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header("THE MATCH · TEST YEARS", "Found without labels")
        tag = synthetic_tag()
        C = MAIN["corr"]
        names = ("the whole market", "a sector", "interest rates")
        ys = [1.0, -0.65, -2.3]
        bx0, bx1 = -2.8, 3.4
        n = PAR["stocks"]
        slot = (bx1 - bx0) / n
        rows = []
        for k in range(3):
            y = ys[k]
            tl = np.array(PIC["true_loadings"][k])
            ll = np.array(PIC["learned_loadings"][k])
            ll = ll * float(ll @ tl) / float(ll @ ll)            # learned loadings on the true scale
            sc = 0.6 / float(np.max(np.abs(np.concatenate([tl, ll]))))
            base = Line([bx0, y, 0], [bx1, y, 0], color=GHOST, stroke_width=2)
            tb = VGroup(*[Rectangle(width=slot * 0.8, height=max(abs(v) * sc, 0.01), stroke_color=GHOST,
                                    stroke_width=1.5).move_to([bx0 + slot * (i + 0.5), y + v * sc / 2, 0])
                          for i, v in enumerate(tl)])
            lb = VGroup(*[Rectangle(width=slot * 0.45, height=max(abs(v) * sc, 0.01), fill_color=TEAL,
                                    fill_opacity=1, stroke_width=0).move_to([bx0 + slot * (i + 0.5), y + v * sc / 2, 0])
                          for i, v in enumerate(ll)])
            lab1 = T(f"Component {k + 1}", 32, INK, SERIF).move_to([-6.2, y + 0.2, 0], aligned_edge=LEFT)
            lab2 = T(f"vs {names[k]}", 24, MUTED).move_to([-6.2, y - 0.25, 0], aligned_edge=LEFT)
            col = ACCENT if k == 2 else TEAL
            num = T(f"{C[k][k]:.2f}", 56, col, SANS, "BOLD").move_to([4.05, y, 0], aligned_edge=LEFT)
            rows.append((base, tb, lb, lab1, lab2, num))
        colh = T("correlation", 24, MUTED).move_to([4.05, 1.85, 0], aligned_edge=LEFT)
        leg = VGroup(Rectangle(width=0.3, height=0.24, stroke_color=GHOST, stroke_width=2),
                     T("true exposure", 24, INK),
                     Rectangle(width=0.3, height=0.24, fill_color=TEAL, fill_opacity=1, stroke_width=0),
                     T("learned by PCA", 24, INK)).arrange(RIGHT, buff=0.15)
        leg[2].shift(RIGHT * 0.3); leg[3].shift(RIGHT * 0.3)
        leg.move_to([bx0, 1.85, 0], aligned_edge=LEFT)
        g1 = T("stocks 1–25", 24, MUTED).move_to([bx0 + slot * 12.5, ys[1] - 0.9, 0])
        g2 = T("stocks 26–50", 24, MUTED).move_to([bx0 + slot * 37.5, ys[1] - 0.9, 0])
        split = DashedLine([bx0 + slot * 25, ys[1] - 0.95, 0], [bx0 + slot * 25, ys[1] + 0.65, 0], color=INK,
                           stroke_width=3, dash_length=0.08)

        self.add(head, tag, colh, leg, *[r[0] for r in rows], *[r[1] for r in rows], *[r[3] for r in rows],
                 *[r[4] for r in rows])
        for k, phrase in enumerate(("Component one", "Component two", "Component three")):
            c.until(phrase)
            c.run(LaggedStart(*[GrowFromEdge(b, DOWN if b.get_center()[1] >= ys[k] else UP) for b in rows[k][2]],
                              lag_ratio=0.02), rt=1.0)
            c.run(FadeIn(rows[k][5], scale=1.15), rt=0.4)
            if k == 1:
                c.until("split the stocks")
                c.run(Create(split), FadeIn(g1), FadeIn(g2), rt=0.6)
        c.pad()


# ── B50: a practical use: hedging a one-sector portfolio ──────────────────────
class B50_Hedge(Scene):
    def construct(self):
        c = Clock(self, "B50")
        head = header("A PRACTICAL USE · TEST YEARS", "Hedging a one-sector portfolio")
        tag = synthetic_tag()
        D = HED["risk_drop"]
        rows = [("Unhedged", "10 stocks, one sector", HED["none"], None, INK, 1.0),
                ("Market only", "short the index", HED["market_only"], D["market_only"], MUTED, -0.25),
                ("Three components", "learned by PCA", HED["pca3"], D["pca3"], TEAL, -1.5),
                ("True drivers", "needs the truth", HED["true_exposure"], D["true_exposure"], GHOST, -2.75)]
        bx0, bx1 = -1.9, 2.5
        vmax = 1.2
        unit = T("daily risk, % a day (standard deviation)", 24, MUTED).move_to([bx0, 1.6, 0], aligned_edge=LEFT)
        items = []
        for lab, sub, v, d, col, y in rows:
            t1 = T(lab, 32, INK, SERIF).move_to([-6.2, y + 0.2, 0], aligned_edge=LEFT)
            t2 = T(sub, 24, MUTED).move_to([-6.2, y - 0.25, 0], aligned_edge=LEFT)
            lane = Rectangle(width=bx1 - bx0, height=0.6, fill_color=PANEL, fill_opacity=1, stroke_width=0).move_to(
                [(bx0 + bx1) / 2, y, 0])
            w = (bx1 - bx0) * v / vmax
            b = Rectangle(width=w, height=0.6, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([bx0 + w / 2, y, 0])
            val = T(f"{v:.2f}%", 30, INK, SANS, "BOLD").move_to([bx1 + 0.2, y, 0], aligned_edge=LEFT)
            dd = None
            if d is not None:
                dd = T(f"−{pc(d)}", 30, ACCENT if lab == "Three components" else MUTED, SANS, "BOLD").move_to(
                    [bx1 + 1.85, y, 0], aligned_edge=LEFT)
            items.append((t1, t2, lane, b, val, dd))

        self.add(head, tag, unit, *[it[2] for it in items], *[it[0] for it in items], *[it[1] for it in items])
        for k, phrase in enumerate(("a portfolio of ten", "hedging with the market", "Hedging with the three",
                                    "about the same")):
            c.until(phrase)
            anims = [GrowFromEdge(items[k][3], LEFT), FadeIn(items[k][4])]
            if items[k][5] is not None:
                anims.append(FadeIn(items[k][5], scale=1.15))
            c.run(*anims, rt=0.8)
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
        head = header(f"{S1['markets']} MORE SYNTHETIC MARKETS", "Every time")
        tag = synthetic_tag()
        n1 = min(S1["best_driver_is_own"])
        n2 = S1["pca3_beats_market_only"]
        lx, rx, gy = -3.05, 3.05, -0.35
        g_bg = [grid200(0, TEAL, x, gy) for x in (lx, rx)]
        g1 = grid200(n1, TEAL, lx, gy)
        g2 = grid200(n2, TEAL, rx, gy)
        h1 = T("each component matched its driver", 28, INK, SERIF).move_to([lx, 1.3, 0])
        h2 = T("components beat the market hedge", 28, INK, SERIF).move_to([rx, 1.3, 0])
        t1 = T(f"{n1} of {S1['markets']}", 40, TEAL, SANS, "BOLD").move_to([lx, -2.05, 0])
        t2 = T(f"{n2} of {S1['markets']}", 40, TEAL, SANS, "BOLD").move_to([rx, -2.05, 0])
        dm = S1["drop_mean"]
        chip_t = T(f"average risk cut: {pc(dm['pca3'])} with components, {pc(dm['market_only'])} with the market",
                   26, INK)
        chip = card(chip_t.width + 0.6, chip_t.height + 0.4).move_to([0, -2.95, 0])
        chip_t.move_to(chip.get_center())
        chip_g = ghost(chip_t.width + 0.6, chip_t.height + 0.4).move_to(chip.get_center())

        self.add(head, tag, chip_g)
        c.until("two hundred more")
        c.run(FadeIn(g_bg[0]), FadeIn(g_bg[1]), FadeIn(h1), FadeIn(h2), rt=0.8)
        c.until("Each component matched")
        self.remove(g_bg[0])
        self.add(g1)
        c.run(LaggedStart(*[FadeIn(s) for s in g1[:n1]], lag_ratio=0.01), FadeIn(t1), rt=1.4)
        c.until("the component hedge")
        self.remove(g_bg[1])
        self.add(g2)
        c.run(LaggedStart(*[FadeIn(s) for s in g2[:n2]], lag_ratio=0.01), FadeIn(t2), rt=1.4)
        c.until("percent less risk")
        c.run(FadeIn(chip), FadeOut(chip_g), FadeIn(chip_t), rt=0.6)
        c.pad()


# ── B70: dark takeaway + the honest limits ────────────────────────────────────
class B70_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B70", bg=DARK)
        head = header("TAKEAWAY", "Strong drivers, yes. Weak ones blur.", dark=True)
        lbox = card(6.6, 3.9, DARK_PANEL).move_to([-2.95, -0.75, 0])
        lghost = ghost(6.6, 3.9, GHOST_DARK).move_to(lbox.get_center())
        X0 = -5.95
        l1 = T("The honest limits", 40, ON_DARK, SERIF).move_to([X0, 0.75, 0], aligned_edge=LEFT)
        l2 = T(f"· twice the noise: rates match {NZ['corr_diag'][2]:.2f}", 26, ON_DARK).move_to(
            [X0, 0.1, 0], aligned_edge=LEFT)
        st = MAIN["stability"]
        l3 = T("· learned again on the test years:", 26, ON_DARK).move_to([X0, -0.45, 0], aligned_edge=LEFT)
        l4 = T(f"  {st[0]:.2f} · {st[1]:.2f} · {st[2]:.2f} alike, then {st[3]:.2f}", 26, MUTED_DARK).move_to(
            [X0 + 0.3, -0.9, 0], aligned_edge=LEFT)
        l5 = T("· PCA can't name what it finds", 26, ON_DARK).move_to([X0, -1.45, 0], aligned_edge=LEFT)
        l6 = T("· synthetic market: truth known", 26, ON_DARK).move_to([X0, -2.0, 0], aligned_edge=LEFT)

        rbox = card(5.5, 3.9, DARK_PANEL).move_to([3.45, -0.75, 0])
        rghost = ghost(5.5, 3.9, GHOST_DARK).move_to(rbox.get_center())
        R0 = 1.0
        r1 = T("Read more", 40, ON_DARK, SERIF).move_to([R0, 0.75, 0], aligned_edge=LEFT)
        refs = VGroup(T("Connor & Korajczyk (1986)", 26, ON_DARK),
                      T("J. Financial Economics", 24, MUTED_DARK),
                      T("Avellaneda & Lee (2010)", 26, ON_DARK),
                      T("Quantitative Finance", 24, MUTED_DARK))
        for i, r in enumerate(refs):
            r.move_to([R0, 0.1 - 0.5 * i - (0.15 if i >= 2 else 0), 0], aligned_edge=LEFT)
        rule = Line([X0, 1.6, 0], [X0 + 5.0, 1.6, 0], color=ACCENT, stroke_width=6)

        self.add(head, lghost, rghost)
        c.until("The strong ones")
        c.run(Create(rule), rt=0.6)
        c.until("The limits")
        c.run(FadeIn(lbox), FadeOut(lghost), FadeIn(l1), FadeIn(l2), rt=0.7)
        c.until("Components after")
        c.run(FadeIn(l3), FadeIn(l4), rt=0.6)
        c.until("can't name")
        c.run(FadeIn(l5), FadeIn(l6), rt=0.6)
        c.until("The ideas come")
        c.run(FadeIn(rbox), FadeOut(rghost), FadeIn(r1), LaggedStart(*[FadeIn(r) for r in refs], lag_ratio=0.2),
              rt=0.9)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("Can AI Find a Market's", 60, INK, SERIF), T("Hidden Drivers?", 60, INK, SERIF)).arrange(
            DOWN, buff=0.12).move_to([0, 2.5, 0])
        logo = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(1.2)
        handle = T("@HumanitariansAI", 48, INK, SERIF)
        Group(logo, handle).arrange(RIGHT, buff=0.45).move_to([0, 0.75, 0])
        pill_t = T("SUBSCRIBE", 32, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.36, width=pill_t.width + 1.0, height=0.78,
                                fill_color=ACCENT, fill_opacity=1, stroke_width=0)
        pill_g = VGroup(pill, pill_t).move_to([0, -0.5, 0])
        pill_t.move_to(pill.get_center())
        cr = VGroup(
            T("Boopesh M. · Humanitarians AI Fellow · Brutalist team", 28, INK),
            T("Narration: AI voice (Kokoro am_onyx)", 26, MUTED),
            T("Data: synthetic market (code/hidden_drivers.py)", 26, MUTED),
            T("Ideas: Connor & Korajczyk (1986), Avellaneda & Lee (2010)", 26, MUTED),
            T("Backfill for 20–26 Dec 2026, made 28 Dec 2026", 26, MUTED),
        ).arrange(DOWN, buff=0.1).move_to([0, -2.17, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.2), FadeIn(handle), rt=0.7)
        c.run(FadeIn(cr), rt=0.5)
        c.until("Subscribe")
        c.run(FadeIn(pill_g, scale=1.15), rt=0.5)
        c.run(pill_g.animate.scale(0.94), rt=0.2)
        c.run(pill_g.animate.scale(1 / 0.94), rt=0.2)
        c.pad()
