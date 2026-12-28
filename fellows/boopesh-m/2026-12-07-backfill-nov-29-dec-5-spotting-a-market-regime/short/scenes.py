"""short/scenes.py -- native 9:16 Manim scenes for "Spotting a Market Regime" (Short).
Backfill for the week of 29 Nov - 5 Dec 2026, made on 7 Dec 2026.

Its own layout, never a crop of the 16:9: frame 4.5 x 8 units, content between y = 3.3 and
y = -2.5, centred near x = -0.1. Same house look and the same receipts: every number is
read at render time from ../code/results.json (numpy, seed-locked, run twice -> identical).
Timing from this folder's beat_sheet.json (measured narration once audio exists).
"""
from manim import *
from pathlib import Path
import json
import numpy as np

config.frame_width = 4.5
config.frame_height = 8.0

_SHORT = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/"
              "2026-12-07-backfill-nov-29-dec-5-spotting-a-market-regime/short")
HERE = Path(__file__).resolve().parent
if not (HERE / "beat_sheet.json").is_file() or not (HERE.parent / "code" / "results.json").is_file():
    HERE = _SHORT                                         # Gate A/W run an isolated copy

RES = json.loads((HERE.parent / "code" / "results.json").read_text())
TRUE, TEST, EXA, WIN = RES["true"], RES["test"], RES["example"], RES["window"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
STORM_BG = "#F6EDE6"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
LX, RX = -1.9, 1.7                                       # content band, x
CX = (LX + RX) / 2


def T(s, size=40, color=INK, font=SANS, weight="NORMAL"):
    """Create large, then scale down (portrait type stays crisp at 2160 x 3840)."""
    return Text(s, font=font, font_size=size * 0.72 * 4, color=color, weight=weight).scale(1 / 4)


def comma(n):
    return f"{int(round(n)):,}"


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


def tag():
    t = T("SYNTHETIC MARKET", 28, ACCENT, MONO, "BOLD")
    box = card(t.width + 0.3, t.height + 0.2)
    t.move_to(box.get_center())
    return VGroup(box, t)


def runs(flags):
    out, i, n = [], 0, len(flags)
    while i < n:
        if flags[i]:
            k = i
            while k < n and flags[k]:
                k += 1
            out.append((i, k - i))
            i = k
        else:
            i += 1
    return out


def spikes(returns, x0, x1, y0, scale, color=TEAL, width=2.0, clip=4.0):
    m = VMobject(stroke_color=color, stroke_width=width)
    dx = (x1 - x0) / len(returns)
    for i, r in enumerate(returns):
        x = x0 + dx * (i + 0.5)
        r = max(-clip, min(clip, r))
        m.start_new_path(np.array([x, y0, 0.0]))
        m.add_line_to(np.array([x, y0 + r * scale, 0.0]))
    return m


def bands(flags, x0, x1, ylo, yhi, color):
    dx = (x1 - x0) / len(flags)
    g = VGroup()
    for st, ln in runs(flags):
        r = Rectangle(width=dx * ln, height=yhi - ylo, fill_color=color, fill_opacity=1, stroke_width=0)
        r.move_to([x0 + dx * (st + ln / 2), (ylo + yhi) / 2, 0])
        g.add(r)
    return g


# ── B20: the synthetic market ─────────────────────────────────────────────────
class B20_Setup(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("THE SETUP", "Calm or stormy")
        tg = tag().move_to([LX, 2.05, 0], aligned_edge=LEFT)
        a, b = 80, 280                                     # 200 of the 500 window days
        rets, truth = WIN["returns"][a:b], WIN["truth"][a:b]
        base, yh = 0.35, 1.05
        scale = yh / 4.0
        frame = Rectangle(width=RX - LX, height=2 * yh, stroke_color=GHOST, stroke_width=2).move_to([CX, base, 0])
        zero = Line([LX, base, 0], [RX, base, 0], color=TEAL, stroke_width=3)    # joins the spikes into one shape (GATE T)
        sp = spikes(rets, LX, RX, base, scale, TEAL, 1.6)
        sh = bands(truth, LX, RX, base - yh + 0.02, base + yh - 0.02, STORM_BG)
        sh.set_z_index(-1)
        cap = T("one spike per day", 30, MUTED).move_to([LX, -0.95, 0], aligned_edge=LEFT)
        c1 = T(f"calm: {TRUE['sigma'][0]:.1f}% a day", 36, INK).move_to([LX, -1.5, 0], aligned_edge=LEFT)
        c2 = T(f"stormy: {TRUE['sigma'][1]:.1f}% a day", 36, ACCENT, SANS, "BOLD").move_to(
            [LX, -2.0, 0], aligned_edge=LEFT)
        c3 = T("shaded: hidden truth", 30, MUTED).move_to([LX, -2.5, 0], aligned_edge=LEFT)

        self.add(head, tg, frame, zero)
        c.until("synthetic market")
        c.run(Create(sp), FadeIn(cap), rt=1.8)
        c.until("stormy days")
        c.run(FadeIn(sh), FadeIn(c1), FadeIn(c2), rt=0.8)
        c.until("only sees the returns")
        c.run(FadeIn(c3), Indicate(sp, color=TEAL, scale_factor=1.02), rt=0.8)
        c.pad()


# ── B30: accuracy ─────────────────────────────────────────────────────────────
class B30_Accuracy(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header(f"{comma(RES['params']['days_per_series'])} NEW DAYS", "Days labelled right")
        tg = tag().move_to([LX, 2.05, 0], aligned_edge=LEFT)
        w = RX - LX
        rows = [("Real time", TEST["acc_realtime"], ACCENT, 1.0),
                ("Hindsight", TEST["acc_hindsight"], TEAL, -0.45),
                ("Always calm", TEST["acc_always_calm"], MUTED, -1.9)]
        items = []
        for lab, v, col, y in rows:
            t = T(lab, 40, INK, SERIF).move_to([LX, y + 0.5, 0], aligned_edge=LEFT)
            lane = Rectangle(width=w, height=0.55, fill_color=PANEL, fill_opacity=1, stroke_width=0).move_to([CX, y, 0])
            b = Rectangle(width=w * v, height=0.55, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([LX + b.width / 2, y, 0])
            val = T(f"{v:.0%}", 36, ON_DARK, SANS, "BOLD").move_to([LX + w * v - 0.12, y, 0], aligned_edge=RIGHT)
            items.append((t, lane, b, val))
        ghosts = VGroup(*[Rectangle(width=w, height=0.55, stroke_color=GHOST, stroke_width=2).move_to([CX, y, 0])
                          for *_, y in rows])

        self.add(head, tg, ghosts, *[it[0] for it in items])
        for it, phrase in zip(items, ("in real time", "with hindsight", "every day calm")):
            c.until(phrase)
            c.run(FadeIn(it[1]), GrowFromEdge(it[2], LEFT), FadeIn(it[3]), rt=0.8)
        c.pad()


# ── B40: the delay, and the short storms it missed ────────────────────────────
class B40_Delay(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header("THE DELAY", f"Noticed {TEST['lag_on_median']:.0f} days late")
        pr, truth = EXA["p_realtime"], EXA["truth"]
        lead = EXA["start"] - EXA["w0"]
        n = len(pr)
        y0, y1 = 0.2, 1.95

        def X(i):
            return LX + (RX - LX) * i / (n - 1)

        def Y(p):
            return y0 + (y1 - y0) * p

        frame = Rectangle(width=RX - LX, height=y1 - y0, stroke_color=GHOST, stroke_width=2).move_to(
            [CX, (y0 + y1) / 2, 0])
        half = DashedLine([LX, Y(0.5), 0], [RX, Y(0.5), 0], color=MUTED, stroke_width=2, dash_length=0.1)
        st, ln = next((s, l) for s, l in runs(truth) if s == lead)
        dx = (RX - LX) / (n - 1)
        band = Rectangle(width=dx * ln, height=y1 - y0 - 0.03, fill_color=STORM_BG, fill_opacity=1,
                         stroke_width=0).move_to([X(st) - dx / 2 + dx * ln / 2, (y0 + y1) / 2, 0])
        band.set_z_index(-1)
        strip = Rectangle(width=dx * ln, height=0.07, fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(
            [X(st) - dx / 2 + dx * ln / 2, y0 + 0.05, 0])
        line = VMobject(stroke_color=ACCENT, stroke_width=5).set_points_as_corners(
            [[X(i), Y(p), 0] for i, p in enumerate(pr)])
        cap = T("shaded: true storm", 30, MUTED).move_to([LX, -0.2, 0], aligned_edge=LEFT)
        cap2 = T("dashed: 50% belief", 30, MUTED).move_to([LX, -0.62, 0], aligned_edge=LEFT)
        med = T(f"median delay: {TEST['lag_on_median']:.0f} days", 36, ACCENT, SANS, "BOLD").move_to(
            [LX, -1.15, 0], aligned_edge=LEFT)
        missed = {(m["start"], m["days"]) for m in TEST["missed_list"]}
        short = [(s["start"], s["days"]) for s in TEST["storm_list"] if s["days"] <= RES["params"]["short_storm_days"]]
        tiles = VGroup()
        for s in short:
            sq = Square(0.34)
            if s in missed:
                sq.set_stroke(INK, 3).set_fill(BG, 0)
            else:
                sq.set_stroke(width=0).set_fill(TEAL, 1)
            tiles.add(sq)
        tiles.arrange(RIGHT, buff=0.12).move_to([LX, -1.7, 0], aligned_edge=LEFT)
        tghost = VGroup(*[Square(0.34, stroke_color=GHOST, stroke_width=2).move_to(t.get_center()) for t in tiles])
        t1 = T(f"storms of {RES['params']['short_storm_days']} days or less:", 30, INK).move_to(
            [LX, -2.2, 0], aligned_edge=LEFT)
        t2 = T(f"{TEST['short_missed']} of {len(short)} missed (hollow)", 34, INK, SANS, "BOLD").move_to(
            [LX, -2.6, 0], aligned_edge=LEFT)

        self.add(head, frame, half, band, strip, cap, cap2, tghost)
        c.until("days late")
        c.run(Create(line), rt=1.6)
        c.run(FadeIn(med), rt=0.4)
        c.until("It missed")
        c.run(FadeOut(tghost), LaggedStart(*[FadeIn(t) for t in tiles], lag_ratio=0.12), FadeIn(t1), FadeIn(t2),
              rt=1.0)
        c.pad()


# ── B50: dark takeaway ────────────────────────────────────────────────────────
class B50_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B50", bg=DARK)
        head = header("TAKEAWAY", "Not a forecast", dark=True)
        b1 = card(RX - LX, 1.7, DARK_PANEL).move_to([CX, 0.95, 0])
        g1 = RoundedRectangle(corner_radius=0.12, width=RX - LX, height=1.7, stroke_color=GHOST_DARK,
                              stroke_width=2).move_to(b1.get_center())
        a1 = T("It needs a few", 42, ON_DARK, SERIF).move_to([LX + 0.2, 1.25, 0], aligned_edge=LEFT)
        a2 = T("days of evidence", 42, ON_DARK, SERIF).move_to([LX + 0.2, 0.7, 0], aligned_edge=LEFT)
        b2 = card(RX - LX, 2.3, DARK_PANEL).move_to([CX, -1.35, 0])
        g2 = RoundedRectangle(corner_radius=0.12, width=RX - LX, height=2.3, stroke_color=GHOST_DARK,
                              stroke_width=2).move_to(b2.get_center())
        d1 = T("Synthetic market", 42, ON_DARK, SERIF).move_to([LX + 0.2, -0.6, 0], aligned_edge=LEFT)
        d2 = T("not a real one", 32, MUTED_DARK).move_to([LX + 0.2, -1.15, 0], aligned_edge=LEFT)
        d3 = T("two regimes,", 32, MUTED_DARK).move_to([LX + 0.2, -1.6, 0], aligned_edge=LEFT)
        d4 = T("by design", 32, MUTED_DARK).move_to([LX + 0.2, -2.0, 0], aligned_edge=LEFT)
        self.add(head, g1, g2)
        c.until("confirms")
        c.run(FadeIn(b1), FadeIn(a1), FadeIn(a2), rt=0.7)
        c.until("synthetic market")
        c.run(FadeIn(b2), FadeIn(d1), FadeIn(d2), FadeIn(d3), FadeIn(d4), rt=0.7)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("Spotting a", 56, INK, SERIF), T("Market Regime", 56, INK, SERIF)).arrange(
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
                    T("Data: synthetic returns", 26, MUTED), T("Backfill: 29 Nov – 5 Dec 2026", 26, MUTED),
                    T("made 7 Dec 2026", 26, MUTED)).arrange(DOWN, buff=0.06).move_to([CX, -1.65, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.15), FadeIn(handle), FadeIn(cr), rt=0.6)
        c.until("Subscribe")
        c.run(FadeIn(pg, scale=1.12), rt=0.4)
        c.pad()
