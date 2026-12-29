"""short/scenes.py -- native 9:16 Manim scenes for "Can AI Find a Market's Hidden Drivers?" (Short).
BACKFILL: week covered 20-26 Dec 2026 (week 11); built 28 Dec 2026, New York time.

Its own layout, never a crop of the 16:9: frame 4.5 x 8 units, content between y = 3.3 and
y = -2.6, centred near x = -0.1. Same house look and the same receipts: every number is
read at render time from ../code/results.json (numpy simulation, seed-locked, run twice ->
identical). Timing from this folder's beat_sheet.json (measured narration once audio exists).
"""
from manim import *
from pathlib import Path
import json
import numpy as np

config.frame_width = 4.5
config.frame_height = 8.0

_SHORT = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-28-backfill-dec-20-26-hidden-drivers/short")
HERE = Path(__file__).resolve().parent
if not (HERE / "beat_sheet.json").is_file() or not (HERE.parent / "code" / "results.json").is_file():
    HERE = _SHORT                                         # Gate A/W run an isolated copy

RES = json.loads((HERE.parent / "code" / "results.json").read_text())
PAR, MAIN = RES["params"], RES["main"]
PIC, HED = MAIN["picture"], MAIN["hedge"]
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


def pc(x):
    return f"{int(x * 100 + 0.5)}%"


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
    h = T(title, 44, ON_DARK if dark else INK, SERIF)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    g.move_to([LX, 3.3, 0], aligned_edge=UL)
    return g


def card(w, h, color=PANEL):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, fill_color=color,
                            fill_opacity=1, stroke_width=0)


def ghost(w, h, color=GHOST):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=2)


def tag():
    t = T("SYNTHETIC MARKET", 28, ACCENT, MONO, "BOLD")
    box = card(t.width + 0.3, t.height + 0.2)
    t.move_to(box.get_center())
    return VGroup(box, t)


def polyline(xs, ys, color, width, opacity=1.0):
    return VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners(
        [np.array([x, y, 0.0]) for x, y in zip(xs, ys)])


# ── B20: the synthetic market, three hidden drivers ───────────────────────────
class B20_Data(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("THE DATA", "Three hidden drivers")
        tg = tag().move_to([LX, 2.05, 0], aligned_edge=LEFT)
        cum = np.array(PIC["cum_every5"])
        nst, npt = cum.shape
        y0, y1 = -0.25, 1.55
        vmin, vmax = -160.0, 240.0

        def X(i):
            return LX + (RX - LX) * i / (npt - 1)

        def Y(v):
            return y0 + (y1 - y0) * (v - vmin) / (vmax - vmin)

        frame = Rectangle(width=RX - LX, height=y1 - y0, stroke_color=GHOST, stroke_width=2).move_to(
            [CX, (y0 + y1) / 2, 0])
        xs = [X(i) for i in range(npt)]
        paths = VGroup(*[polyline(xs, [Y(v) for v in cum[s]], TEAL if s < nst // 2 else ACCENT, 1.4, 1.0)
                         for s in range(nst)])
        cap = T("50 stocks, 10 years", 30, MUTED).move_to([LX, -0.55, 0], aligned_edge=LEFT)
        chips = VGroup()
        for k, name in enumerate(("the whole market", "a sector", "interest rates")):
            t = T(name, 34, INK, SANS, "BOLD").move_to([LX + 0.15, -1.05 - 0.42 * k, 0], aligned_edge=LEFT)
            chips.add(t)
        hid = T("hidden", 30, ACCENT, MONO, "BOLD").move_to([RX, -1.47, 0], aligned_edge=RIGHT)
        box = card(RX - LX, 0.75).move_to([CX, -2.5, 0])
        gbox = ghost(RX - LX, 0.75).move_to(box.get_center())
        bt = T("PCA sees only the returns", 34, INK, SERIF).move_to(box.get_center())

        self.add(head, tg, frame, gbox)
        c.until("fifty stocks")
        c.run(Create(paths), FadeIn(cap), rt=1.4)
        c.run(LaggedStart(*[FadeIn(ch) for ch in chips], lag_ratio=0.3), FadeIn(hid), rt=0.9)
        c.until("PCA, an")
        c.run(FadeIn(box), FadeOut(gbox), FadeIn(bt), rt=0.6)
        c.pad()


# ── B30: the match ────────────────────────────────────────────────────────────
class B30_Match(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("THE MATCH", "Found without labels")
        tg = tag().move_to([LX, 2.05, 0], aligned_edge=LEFT)
        sub = T("correlation, test years", 30, MUTED).move_to([LX, 1.5, 0], aligned_edge=LEFT)
        w = RX - LX
        C = MAIN["corr"]
        rows = [("1 · the market", C[0][0], TEAL, 0.45),
                ("2 · the sector", C[1][1], TEAL, -0.85),
                ("3 · interest rates", C[2][2], ACCENT, -2.15)]
        items = []
        for lab, v, col, y in rows:
            t = T(lab, 40, INK, SERIF).move_to([LX, y + 0.52, 0], aligned_edge=LEFT)
            lane = Rectangle(width=w, height=0.55, fill_color=PANEL, fill_opacity=1, stroke_width=0).move_to([CX, y, 0])
            b = Rectangle(width=w * v, height=0.55, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([LX + b.width / 2, y, 0])
            val = T(f"{v:.2f}", 36, ON_DARK, SANS, "BOLD").move_to([LX + w * v - 0.12, y, 0], aligned_edge=RIGHT)
            items.append((t, lane, b, val))
        ghosts = VGroup(*[Rectangle(width=w, height=0.55, stroke_color=GHOST, stroke_width=2).move_to([CX, y, 0])
                          for *_, y in rows])
        self.add(head, tg, sub, ghosts, *[it[0] for it in items])
        for it, phrase in zip(items, ("first component", "the second", "the weakest")):
            c.until(phrase)
            c.run(FadeIn(it[1]), GrowFromEdge(it[2], LEFT), FadeIn(it[3]), rt=0.8)
        c.pad()


# ── B40: the hedge ────────────────────────────────────────────────────────────
class B40_Hedge(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header("A HEDGE", "Ten stocks, one sector")
        tg = tag().move_to([LX, 2.05, 0], aligned_edge=LEFT)
        sub = T("daily risk, test years", 30, MUTED).move_to([LX, 1.5, 0], aligned_edge=LEFT)
        w = RX - LX
        vmax = 1.2
        D = HED["risk_drop"]
        rows = [("Unhedged", HED["none"], None, INK, 0.45, "As a hedge"),
                ("3 components", HED["pca3"], D["pca3"], TEAL, -0.85, "the three components"),
                ("Market only", HED["market_only"], D["market_only"], MUTED, -2.15, "market alone")]
        lw = 2.25                                         # lane width; the value sits to its right
        items = []
        for lab, v, d, col, y, ph in rows:
            t = T(lab, 40, INK, SERIF).move_to([LX, y + 0.52, 0], aligned_edge=LEFT)
            lane = Rectangle(width=lw, height=0.55, fill_color=PANEL, fill_opacity=1, stroke_width=0).move_to(
                [LX + lw / 2, y, 0])
            b = Rectangle(width=lw * v / vmax, height=0.55, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([LX + b.width / 2, y, 0])
            val = VGroup(T(f"{v:.2f}%", 34, INK, SANS, "BOLD").move_to([LX + lw + 0.15, y, 0], aligned_edge=LEFT))
            if d is not None:
                val.add(T(f"−{pc(d)}", 36, ACCENT if col == TEAL else MUTED, SANS, "BOLD").move_to(
                    [RX, y + 0.52, 0], aligned_edge=RIGHT))
            items.append((t, lane, b, val, ph))
        ghosts = VGroup(*[Rectangle(width=lw, height=0.55, stroke_color=GHOST, stroke_width=2).move_to(
            [LX + lw / 2, r[4], 0]) for r in rows])
        self.add(head, tg, sub, ghosts, *[it[0] for it in items])
        for it in items:
            c.until(it[4])
            c.run(FadeIn(it[1]), GrowFromEdge(it[2], LEFT), FadeIn(it[3]), rt=0.8)
        c.pad()


# ── B50: dark takeaway ────────────────────────────────────────────────────────
class B50_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B50", bg=DARK)
        head = header("TAKEAWAY", "Strong ones, found.", dark=True)
        b1 = card(RX - LX, 1.7, DARK_PANEL).move_to([CX, 1.2, 0])
        g1 = ghost(RX - LX, 1.7, GHOST_DARK).move_to(b1.get_center())
        a1 = T("Strong drivers: found", 40, ON_DARK, SERIF).move_to([LX + 0.2, 1.5, 0], aligned_edge=LEFT)
        a2 = T("Weak ones: muddled", 40, ON_DARK, SERIF).move_to([LX + 0.2, 0.9, 0], aligned_edge=LEFT)
        b2 = card(RX - LX, 2.3, DARK_PANEL).move_to([CX, -1.15, 0])
        g2 = ghost(RX - LX, 2.3, GHOST_DARK).move_to(b2.get_center())
        d1 = T("Synthetic market", 42, ON_DARK, SERIF).move_to([LX + 0.2, -0.4, 0], aligned_edge=LEFT)
        d2 = T("I built it, so I", 32, MUTED_DARK).move_to([LX + 0.2, -0.95, 0], aligned_edge=LEFT)
        d3 = T("know the truth;", 32, MUTED_DARK).move_to([LX + 0.2, -1.4, 0], aligned_edge=LEFT)
        d4 = T("real data won't say", 32, MUTED_DARK).move_to([LX + 0.2, -1.85, 0], aligned_edge=LEFT)
        rule = Line([LX + 0.2, 0.55, 0], [RX - 0.2, 0.55, 0], color=ACCENT, stroke_width=4)
        self.add(head, g1, g2)
        c.until("strong drivers")
        c.run(FadeIn(b1), FadeOut(g1), FadeIn(a1), rt=0.6)
        c.until("Weak ones")
        c.run(FadeIn(a2), Create(rule), rt=0.6)
        c.until("this market is synthetic")
        c.run(FadeIn(b2), FadeOut(g2), FadeIn(d1), FadeIn(d2), FadeIn(d3), FadeIn(d4), rt=0.7)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("Can AI Find", 52, INK, SERIF), T("a Market's", 52, INK, SERIF),
                       T("Hidden Drivers?", 52, INK, SERIF)).arrange(DOWN, buff=0.06).move_to([CX, 2.74, 0])
        logo = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(0.7)
        handle = T("@HumanitariansAI", 40, INK, SERIF)
        Group(logo, handle).arrange(DOWN, buff=0.12).move_to([CX, 1.2, 0])
        pt = T("SUBSCRIBE", 40, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.28, width=pt.width + 0.7, height=0.6, fill_color=ACCENT,
                                fill_opacity=1, stroke_width=0)
        pg = VGroup(pill, pt).move_to([CX, 0.17, 0])
        pt.move_to(pill.get_center())
        cr = VGroup(T("Boopesh M.", 30, INK), T("Humanitarians AI Fellow", 26, MUTED), T("Brutalist team", 26, MUTED),
                    T("Narration: AI voice", 26, MUTED), T("(Kokoro am_onyx)", 26, MUTED),
                    T("Data: synthetic market", 26, MUTED), T("Ideas: Connor & Korajczyk,", 26, MUTED),
                    T("Avellaneda & Lee", 26, MUTED),
                    T("Backfill: 20–26 Dec 2026", 26, MUTED)).arrange(DOWN, buff=0.06).move_to([CX, -1.8, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.15), FadeIn(handle), FadeIn(cr), rt=0.6)
        c.until("Subscribe")
        c.run(FadeIn(pg, scale=1.12), rt=0.4)
        c.pad()
