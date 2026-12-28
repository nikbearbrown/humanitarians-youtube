"""short/scenes.py -- native 9:16 Manim scenes for "Can AI Forecast Volatility?" (Short).
Week covered 13-19 Dec 2026; built 18-19 Dec 2026.

Its own layout, never a crop of the 16:9: frame 4.5 x 8 units, content between y = 3.3 and
y = -2.5, centred near x = -0.1. Same house look and the same receipts: every number is
read at render time from ../code/results.json (numpy simulation, seed-locked, run twice ->
identical). Timing from this folder's beat_sheet.json (measured narration once audio exists).
"""
from manim import *
from pathlib import Path
import json
import numpy as np

config.frame_width = 4.5
config.frame_height = 8.0

_SHORT = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-19-can-ai-forecast-volatility/short")
HERE = Path(__file__).resolve().parent
if not (HERE / "beat_sheet.json").is_file() or not (HERE.parent / "code" / "results.json").is_file():
    HERE = _SHORT                                         # Gate A/W run an isolated copy

RES = json.loads((HERE.parent / "code" / "results.json").read_text())
MAIN = RES["main"]
SC, DIR, EX = MAIN["scores"], MAIN["direction"], MAIN["example"]
M10 = RES["markets_train10"]["summary"]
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


# ── B20: direction is a coin flip; storms bunch together ──────────────────────
class B20_Direction(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("DIRECTION", "A coin flip")
        tg = tag().move_to([LX, 2.05, 0], aligned_edge=LEFT)
        w = RX - LX
        l1 = T("learned model:", 30, MUTED).move_to([LX, 1.45, 0], aligned_edge=LEFT)
        big = T(f"{DIR['learned_logistic'] * 100:.1f}% right", 52, ACCENT, SANS, "BOLD").move_to([LX, 0.9, 0],
                                                                                              aligned_edge=LEFT)
        by = 0.3
        lane = Rectangle(width=w, height=0.4, fill_color=PANEL, fill_opacity=1, stroke_width=0).move_to([CX, by, 0])
        bar = Rectangle(width=w * DIR["learned_logistic"], height=0.4, fill_color=ACCENT, fill_opacity=1,
                        stroke_width=0).move_to([LX + w * DIR["learned_logistic"] / 2, by, 0])
        mid = DashedLine([LX + w / 2, by - 0.28, 0], [LX + w / 2, by + 0.28, 0], color=INK, stroke_width=3,
                         dash_length=0.07)
        cf = T("coin flip: 50%", 30, INK).move_to([LX + w / 2, by - 0.55, 0])

        a, b = 40, 190                                   # 150 of the 250 example test days, around the storm
        rets, sig = EX["returns"][a:b], EX["true_sigma"][a:b]
        base, yh = -1.7, 0.75
        scale = yh / 4.0
        frame = Rectangle(width=w, height=2 * yh, stroke_color=GHOST, stroke_width=2).move_to([CX, base, 0])
        zero = Line([LX, base, 0], [RX, base, 0], color=TEAL, stroke_width=3)
        sp = spikes(rets, LX, RX, base, scale, TEAL, 1.8)
        dx = w / len(rets)
        xs = [LX + dx * (i + 0.5) for i in range(len(rets))]
        up = polyline(xs, [base + 2 * s * scale for s in sig], ACCENT, 4)
        dn = polyline(xs, [base - 2 * s * scale for s in sig], ACCENT, 4)
        cap = T("size: big moves bunch", 32, INK, SERIF).move_to([LX, -0.68, 0], aligned_edge=LEFT)

        self.add(head, tg, lane, mid, cf, frame, zero, l1)
        c.until("called tomorrow's")
        c.run(GrowFromEdge(bar, LEFT), FadeIn(big), rt=1.0)
        c.until("big moves bunch")
        c.run(Create(sp), FadeIn(cap), rt=1.6)
        c.run(Create(up), Create(dn), rt=0.8)
        c.pad()


# ── B30: the score ────────────────────────────────────────────────────────────
class B30_Score(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("THE SCORE", "Error cut")
        tg = tag().move_to([LX, 2.05, 0], aligned_edge=LEFT)
        sub = T("vs the long-run average", 30, MUTED).move_to([LX, 1.5, 0], aligned_edge=LEFT)
        w = RX - LX
        rows = [("20-day average", SC["rolling"]["rmse_sigma_cut_vs_longrun"], MUTED, 0.45),
                ("GARCH", SC["garch"]["rmse_sigma_cut_vs_longrun"], TEAL, -0.85),
                ("Learned ridge", SC["ridge"]["rmse_sigma_cut_vs_longrun"], ACCENT, -2.15)]
        items = []
        for lab, v, col, y in rows:
            t = T(lab, 40, INK, SERIF).move_to([LX, y + 0.52, 0], aligned_edge=LEFT)
            lane = Rectangle(width=w, height=0.55, fill_color=PANEL, fill_opacity=1, stroke_width=0).move_to([CX, y, 0])
            b = Rectangle(width=w * v, height=0.55, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([LX + b.width / 2, y, 0])
            val = T(pc(v), 36, ON_DARK, SANS, "BOLD").move_to([LX + w * v - 0.12, y, 0], aligned_edge=RIGHT)
            items.append((t, lane, b, val))
        ghosts = VGroup(*[Rectangle(width=w, height=0.55, stroke_color=GHOST, stroke_width=2).move_to([CX, y, 0])
                          for *_, y in rows])
        self.add(head, tg, sub, ghosts, *[it[0] for it in items])
        for it, phrase in zip(items, ("twenty-day average", "GARCH by", "learned ridge")):
            c.until(phrase)
            c.run(FadeIn(it[1]), GrowFromEdge(it[2], LEFT), FadeIn(it[3]), rt=0.8)
        c.pad()


# ── B40: 200 more markets ─────────────────────────────────────────────────────
class B40_Markets(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header(f"{M10['markets']} MORE MARKETS", "Learned vs GARCH")
        tg = tag().move_to([LX, 2.05, 0], aligned_edge=LEFT)
        g = VGroup(*[Square(0.13).set_fill(BG, 0).set_stroke(ACCENT, 2) for _ in range(M10["markets"])])
        g.arrange_in_grid(rows=10, cols=20, buff=0.05).move_to([CX, 0.45, 0])
        gg = VGroup(*[Square(0.13).set_fill(BG, 0).set_stroke(GHOST, 2) for _ in range(M10["markets"])])
        gg.arrange_in_grid(rows=10, cols=20, buff=0.05).move_to([CX, 0.45, 0])
        cap = T("one square per market", 28, MUTED).move_to([LX, -0.7, 0], aligned_edge=LEFT)
        box = card(RX - LX, 1.45).move_to([CX, -1.8, 0])
        gbox = ghost(RX - LX, 1.45).move_to(box.get_center())
        n = T(f"{M10['ridge_beats_garch']} of {M10['markets']}", 64, ACCENT, SANS, "BOLD").move_to([LX + 0.2, -1.5, 0],
                                                                                              aligned_edge=LEFT)
        n2 = T("times it beat GARCH", 36, INK, SERIF).move_to([LX + 0.2, -2.15, 0], aligned_edge=LEFT)
        rule = Line([LX + 0.2, -1.88, 0], [RX - 0.2, -1.88, 0], color=ACCENT, stroke_width=4)
        self.add(head, tg, gg, gbox)
        c.until("two hundred more")
        c.run(FadeOut(gg), FadeIn(g), FadeIn(cap), rt=0.8)
        c.until("Zero out of")
        c.run(GrowFromEdge(box, LEFT), FadeOut(gbox), FadeIn(n, scale=1.2), FadeIn(n2), Create(rule), rt=0.7)
        c.pad()


# ── B50: dark takeaway ────────────────────────────────────────────────────────
class B50_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B50", bg=DARK)
        head = header("TAKEAWAY", "Size, yes.", dark=True)
        b1 = card(RX - LX, 1.7, DARK_PANEL).move_to([CX, 1.2, 0])
        g1 = ghost(RX - LX, 1.7, GHOST_DARK).move_to(b1.get_center())
        a1 = T("Size: forecastable", 40, ON_DARK, SERIF).move_to([LX + 0.2, 1.5, 0], aligned_edge=LEFT)
        a2 = T("Direction: coin flip", 40, ON_DARK, SERIF).move_to([LX + 0.2, 0.9, 0], aligned_edge=LEFT)
        b2 = card(RX - LX, 2.3, DARK_PANEL).move_to([CX, -1.15, 0])
        g2 = ghost(RX - LX, 2.3, GHOST_DARK).move_to(b2.get_center())
        d1 = T("Synthetic market", 42, ON_DARK, SERIF).move_to([LX + 0.2, -0.4, 0], aligned_edge=LEFT)
        d2 = T("built by GARCH,", 32, MUTED_DARK).move_to([LX + 0.2, -0.95, 0], aligned_edge=LEFT)
        d3 = T("so GARCH had", 32, MUTED_DARK).move_to([LX + 0.2, -1.4, 0], aligned_edge=LEFT)
        d4 = T("home advantage", 32, MUTED_DARK).move_to([LX + 0.2, -1.85, 0], aligned_edge=LEFT)
        self.add(head, g1, g2)
        c.until("size is")
        c.run(FadeIn(b1), FadeIn(a1), FadeIn(a2), rt=0.7)
        c.until("synthetic market")
        c.run(FadeIn(b2), FadeIn(d1), FadeIn(d2), FadeIn(d3), FadeIn(d4), rt=0.7)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("Can AI Forecast", 56, INK, SERIF), T("Volatility?", 56, INK, SERIF)).arrange(
            DOWN, buff=0.08).move_to([CX, 2.8, 0])
        logo = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(0.8)
        handle = T("@HumanitariansAI", 40, INK, SERIF)
        brand = Group(logo, handle).arrange(DOWN, buff=0.14).move_to([CX, 1.3, 0])
        pt = T("SUBSCRIBE", 40, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.28, width=pt.width + 0.7, height=0.6, fill_color=ACCENT,
                                fill_opacity=1, stroke_width=0)
        pg = VGroup(pill, pt).move_to([CX, 0.2, 0])
        pt.move_to(pill.get_center())
        cr = VGroup(T("Boopesh M.", 30, INK), T("Humanitarians AI Fellow", 26, MUTED), T("Brutalist team", 26, MUTED),
                    T("Narration: AI voice", 26, MUTED), T("(Kokoro am_onyx)", 26, MUTED),
                    T("Data: synthetic market", 26, MUTED), T("Ideas: Engle (1982),", 26, MUTED),
                    T("Bollerslev (1986)", 26, MUTED)).arrange(DOWN, buff=0.06).move_to([CX, -1.65, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.15), FadeIn(handle), FadeIn(cr), rt=0.6)
        c.until("Subscribe")
        c.run(FadeIn(pg, scale=1.12), rt=0.4)
        c.pad()
