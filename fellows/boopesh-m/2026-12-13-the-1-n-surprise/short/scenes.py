"""short/scenes.py -- native 9:16 Manim scenes for "The 1/N Surprise" (Short).

Its own layout, never a crop of the 16:9: frame 4.5 x 8 units, content between y = 3.3 and
y = -2.5, x between -1.9 and 1.7. Same house look and the same receipts: every number is
read at render time from ../code/results.json (numpy, seed-locked, run twice -> identical).
SYNTHETIC market. Timing from this folder's beat_sheet.json (measured narration once audio exists).
"""
from manim import *
from pathlib import Path
import json
import math

config.frame_width = 4.5
config.frame_height = 8.0

_SHORT = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-13-the-1-n-surprise/short")
HERE = Path(__file__).resolve().parent
if not (HERE / "beat_sheet.json").is_file() or not (HERE.parent / "code" / "results.json").is_file():
    HERE = _SHORT                                         # Gate A/W run an isolated copy

RES = json.loads((HERE.parent / "code" / "results.json").read_text())
MAIN = RES["scenarios"]["main"]
WIN = {w["months"]: w for w in MAIN["windows"]}
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
LX, RX = -1.9, 1.7                                       # content band, x
CX = (LX + RX) / 2


def T(s, size=40, color=INK, font=SANS, weight="NORMAL"):
    """Create large, then scale down (portrait type stays crisp at 2160 x 3840)."""
    return Text(s, font=font, font_size=size * 0.72 * 4, color=color, weight=weight).scale(1 / 4)


def fit(m, w=RX - LX):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def pct(v):
    return f"{v * 100:.0f}%"


def sr2(v):
    return f"{v:.2f}".replace("-", "−")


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


def header(kicker, title, dark=False):
    k = T(kicker, 30, MUTED_DARK if dark else MUTED, MONO, "BOLD")
    lines = title if isinstance(title, (list, tuple)) else [title]
    hs = [fit(T(t, 44, ON_DARK if dark else INK, SERIF)) for t in lines]
    g = VGroup(k, *hs).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    g.move_to([LX, 3.3, 0], aligned_edge=UL)
    return g


def card(w, h, color=PANEL):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, fill_color=color,
                            fill_opacity=1, stroke_width=0)


def bar(x_center, base_y, width, height, color=TEAL):
    hh = height if abs(height) > 0.01 else 0.01
    r = Rectangle(width=width, height=abs(hh), fill_color=color, fill_opacity=1, stroke_width=0)
    r.move_to([x_center, base_y + hh / 2, 0])
    return r


def hbar(x0, x1, y, h, color):
    r = Rectangle(width=max(0.02, x1 - x0), height=h, fill_color=color, fill_opacity=1, stroke_width=0)
    r.move_to([(x0 + x1) / 2, y, 0])
    return r


# ── B20: true means vs five-year estimates ────────────────────────────────────
class B20_Noise(Scene):
    def construct(self):
        c = Clock(self, "B20")
        mu = MAIN["mu_annual"]
        est = MAIN["example_60"]["est_mu_annual"]
        err = MAIN["mu_error_60"]
        head = header("SYNTHETIC MARKET", "Five years of data")
        chip_t = fit(T(f"typical error: {err['mean_abs_error_annual'] * 100:.0f} pts a year", 32, ACCENT,
                       SANS, "BOLD"), RX - LX - 0.3)
        chip = VGroup(card(RX - LX, chip_t.height + 0.3), chip_t).move_to([CX, 1.95, 0])
        chip_t.move_to(chip[0].get_center())
        chip_ghost = Rectangle(width=RX - LX, height=chip_t.height + 0.3, stroke_color=GHOST,
                               stroke_width=2).move_to(chip.get_center())

        x0, x1, base, top = LX + 0.6, RX, -1.25, 1.5
        ymax = max(0.35, math.ceil(max(est) / 0.05) * 0.05)
        slot = (x1 - x0) / 10

        def Y(v):
            return base + v / ymax * (top - base)

        axis = Line([x0, base, 0], [x1, base, 0], color=INK, stroke_width=3)
        gv = [v / 100 for v in range(10, int(ymax * 100) + 1, 10)]
        grid = VGroup(*[DashedLine([x0, Y(v), 0], [x1, Y(v), 0], color=GHOST, stroke_width=2,
                                   dash_length=0.08) for v in gv])
        ylabs = VGroup(*[T(pct(v), 26, MUTED).move_to([x0 - 0.08, Y(v), 0], aligned_edge=RIGHT) for v in gv])
        nums = VGroup(*[T(str(k + 1), 24, MUTED).move_to([x0 + slot * (k + 0.5), base - 0.2, 0])
                        for k in range(10)])
        bars = VGroup(*[bar(x0 + slot * (k + 0.5), base, slot * 0.6, Y(v) - base) for k, v in enumerate(mu)])
        ghosts = VGroup(*[Rectangle(width=slot * 0.6, height=max(0.01, Y(v) - base), stroke_color=GHOST,
                                    stroke_width=2).move_to([x0 + slot * (k + 0.5), (base + Y(v)) / 2, 0])
                          for k, v in enumerate(mu)])
        dots = VGroup(*[Dot([x0 + slot * (k + 0.5), Y(v), 0], radius=0.075, color=ACCENT)
                        for k, v in enumerate(est)])
        lg1 = VGroup(Square(0.18, fill_color=TEAL, fill_opacity=1, stroke_width=0),
                     T("true average return", 30, INK)).arrange(RIGHT, buff=0.12)
        lg2 = VGroup(Dot(radius=0.075, color=ACCENT), T("5-year estimate", 30, INK)).arrange(RIGHT, buff=0.12)
        lg1.move_to([LX, -1.85, 0], aligned_edge=LEFT)
        lg2.move_to([LX, -2.25, 0], aligned_edge=LEFT)

        self.add(head, chip_ghost, axis, grid, ylabs, nums, ghosts)
        c.until("ten assets")
        c.run(FadeOut(ghosts), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1),
              FadeIn(lg1), rt=1.2)
        c.until("five years")
        c.run(LaggedStart(*[FadeIn(d, shift=DOWN * 0.3) for d in dots], lag_ratio=0.08), FadeIn(lg2), rt=1.2)
        c.until("off by")
        c.run(FadeOut(chip_ghost), FadeIn(chip, shift=UP * 0.1), rt=0.6)
        c.pad()


# ── B30: the score ────────────────────────────────────────────────────────────
class B30_Score(Scene):
    def construct(self):
        c = Clock(self, "B30")
        s_opt, s_ew, s_mv = MAIN["sharpe_opt"], MAIN["sharpe_ew"], WIN[60]["mean"]
        head = header("THE SCORE", "Sharpe ratio, per year")
        fbox = card(RX - LX, 1.45).move_to([CX, 1.6, 0])
        flab = T("Sharpe ratio =", 36, INK, SERIF).move_to([CX, 1.98, 0])
        frac = SVGMobject(str(HERE / "assets" / "sharpe-fraction-ink.svg")).scale_to_fit_height(0.68)
        frac.move_to([CX, 1.33, 0])

        def X(s):
            return LX + s / 0.8 * (RX - LX)

        rows = [("Knows the truth", s_opt, TEAL, 0.2), ("Equal split", s_ew, MUTED, -0.85),
                ("Optimiser, 5 years", s_mv, ACCENT, -1.9)]
        items = []
        for name, s, col, y in rows:
            lab = T(name, 38, ACCENT if col == ACCENT else INK, SERIF).move_to([LX, y + 0.42, 0], aligned_edge=LEFT)
            lane = hbar(LX, RX, y, 0.42, PANEL)
            b = hbar(LX, X(s), y, 0.42, col)
            v = T(sr2(s), 32, ON_DARK, SANS, "BOLD").move_to([X(s) - 0.08, y, 0], aligned_edge=RIGHT)
            items.append((lab, lane, b, v))
        avg = T("average of 1,000 histories", 28, MUTED).move_to([LX, -2.4, 0], aligned_edge=LEFT)

        self.add(head, fbox, *[it[0] for it in items], *[it[1] for it in items])
        c.until("Sharpe ratio")
        c.run(FadeIn(flab), FadeIn(frac), GrowFromEdge(items[0][2], LEFT), rt=0.8)
        c.run(FadeIn(items[0][3]), rt=0.3)
        c.until("equal weights")
        c.run(GrowFromEdge(items[1][2], LEFT), rt=0.6)
        c.run(FadeIn(items[1][3]), rt=0.3)
        c.until("the optimiser")
        c.run(GrowFromEdge(items[2][2], LEFT), FadeIn(avg), rt=0.6)
        c.run(FadeIn(items[2][3]), rt=0.3)
        c.pad()


# ── B40: years to win 9 in 10 ─────────────────────────────────────────────────
class B40_MoreData(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header("MORE DATA", "Years to win 9 in 10")
        x0, x1, y0, y1 = LX + 0.7, RX, -0.5, 1.65
        l0, l1 = math.log10(5), math.log10(500)

        def P(years, share):
            return [x0 + (math.log10(years) - l0) / (l1 - l0) * (x1 - x0), y0 + share * (y1 - y0), 0]

        ttl = T("histories where it wins", 30, INK).move_to([LX, 2.12, 0], aligned_edge=LEFT)
        axes = VGroup(Line([x0, y0, 0], [x1, y0, 0], color=INK, stroke_width=3),
                      Line([x0, y0, 0], [x0, y1 + 0.05, 0], color=INK, stroke_width=3))
        nine = DashedLine(P(5, 0.9), P(500, 0.9), color=ACCENT, stroke_width=3, dash_length=0.08)
        ylabs = VGroup(*[T(t, 26, MUTED).move_to([x0 - 0.08, P(5, s)[1], 0], aligned_edge=RIGHT)
                         for t, s in (("0%", 0), ("90%", 0.9))])
        xlabs = VGroup(*[T(str(v), 26, MUTED).move_to([P(v, 0)[0], y0 - 0.22, 0]) for v in (5, 50, 500)])
        xttl = T("years of data", 28, MUTED).move_to([(x0 + x1) / 2, y0 - 0.58, 0])
        pts = [P(w["years"], w["beat_ew"]) for w in MAIN["windows"]]
        curve = VMobject(stroke_color=TEAL, stroke_width=6).set_points_as_corners(pts)
        ghost = VMobject(stroke_color=GHOST, stroke_width=2).set_points_as_corners(pts)
        cm = MAIN["crossover"]["nine_in_ten_months"]
        w = WIN[cm]
        dot = Dot(P(w["years"], w["beat_ew"]), radius=0.09, color=ACCENT)
        lab = T(f"{cm // 12} years", 44, ACCENT, SANS, "BOLD").next_to(dot, DR, buff=0.12)
        paper = VGroup(T("Same pattern in real data:", 30, INK),
                       T("DeMiguel, Garlappi", 30, MUTED),
                       T("and Uppal, 2009", 30, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        paper.move_to([LX, -1.85, 0], aligned_edge=LEFT)
        pghost = Rectangle(width=RX - LX, height=paper.height + 0.25, stroke_color=GHOST, stroke_width=2)
        pghost.move_to([CX, paper.get_center()[1], 0])

        self.add(head, ttl, axes, nine, ylabs, xlabs, xttl, ghost, pghost)
        c.until("twenty years")
        c.run(Create(curve), rt=1.4)
        c.run(FadeIn(dot, scale=1.4), FadeIn(lab), rt=0.5)
        c.until("DeMiguel")
        c.run(FadeOut(pghost), FadeIn(paper, shift=UP * 0.1), rt=0.6)
        c.pad()


# ── B50: dark takeaway ────────────────────────────────────────────────────────
class B50_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B50", bg=DARK)
        head = header("TAKEAWAY", ["Estimation error", "eats the edge"], dark=True)
        s_opt, s_mv = MAIN["sharpe_opt"], WIN[60]["mean"]

        def X(s):
            return LX + s / 0.8 * (RX - LX)

        by = 0.95
        full = hbar(X(0), X(s_opt), by, 0.5, ON_DARK)
        eaten = hbar(X(s_mv), X(s_opt), by, 0.5, DARK_PANEL)
        eo = Rectangle(width=X(s_opt) - X(s_mv), height=0.5, stroke_color=GHOST_DARK,
                       stroke_width=3).move_to(eaten.get_center())
        l_opt = T(f"best mix {sr2(s_opt)}", 30, ON_DARK, SANS, "BOLD").move_to([X(s_opt), by + 0.48, 0],
                                                                             aligned_edge=RIGHT)
        l_mv = T(f"optimiser {sr2(s_mv)}", 30, ON_DARK, SANS, "BOLD").move_to([LX, by - 0.5, 0], aligned_edge=LEFT)
        l_eat = fit(T("eaten by error", 28, MUTED_DARK), X(s_opt) - X(s_mv) - 0.1).move_to(eaten.get_center())

        cy = -1.3
        cg = Rectangle(width=RX - LX, height=2.0, stroke_color=GHOST_DARK, stroke_width=2).move_to([CX, cy, 0])
        cb = card(RX - LX, 2.0, DARK_PANEL).move_to([CX, cy, 0])
        k = VGroup(T("Synthetic market only", 38, ON_DARK, SERIF),
                   T("normal, stable returns", 30, ON_DARK),
                   T("kinder than real ones", 30, ON_DARK)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        fit(k, RX - LX - 0.4)
        k.move_to([LX + 0.2, cy, 0], aligned_edge=LEFT)

        self.add(head, full, l_opt, cg)
        c.until("Estimation error")
        c.run(FadeIn(eaten), Create(eo), rt=1.0)
        c.run(FadeIn(l_mv), FadeIn(l_eat), rt=0.5)
        c.until("synthetic market")
        c.run(FadeIn(cb), FadeOut(cg), FadeIn(k), rt=0.7)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = fit(T("The 1/N Surprise", 56, INK, SERIF)).move_to([CX, 2.8, 0])
        logo = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(0.85)
        handle = T("@HumanitariansAI", 40, INK, SERIF)
        Group(logo, handle).arrange(DOWN, buff=0.16).move_to([CX, 1.3, 0])
        pt = T("SUBSCRIBE", 40, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.28, width=pt.width + 0.7, height=0.6, fill_color=ACCENT,
                                fill_opacity=1, stroke_width=0)
        pg = VGroup(pill, pt).move_to([CX, 0.1, 0])
        pt.move_to(pill.get_center())
        cr = VGroup(T("Boopesh M.", 32, INK), T("Humanitarians AI Fellow", 28, MUTED), T("Brutalist team", 28, MUTED),
                    T("Narration: AI voice", 28, MUTED), T("(Kokoro am_onyx)", 28, MUTED),
                    T("Data: synthetic market", 28, MUTED),
                    T("Paper: DeMiguel et al. 2009", 28, MUTED)).arrange(DOWN, buff=0.06).move_to([CX, -1.45, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.15), FadeIn(handle), FadeIn(cr), rt=0.6)
        c.until("Subscribe")
        c.run(FadeIn(pg, scale=1.12), rt=0.4)
        c.pad()
