"""scenes.py -- Manim scenes for "Spotting a Market Regime" (16:9, Boopesh M.).
Backfill for the week of 29 Nov - 5 Dec 2026, made on 7 Dec 2026.

House look: cream ground, serif headline top-left under a small mono kicker, PANEL cards,
teal data, the accent for the one number that matters, one dark takeaway beat (B70),
Manim outro with SUBSCRIBE pill + HAI mark (B90).

THE RECEIPT: every number and chart here is read at render time from code/results.json,
written by code/regime_hmm.py (numpy, seed-locked, run twice -> identical). Nothing is
typed in by hand except labels.

TIMING: a beat's length is its measured narration (actual_duration_s in beat_sheet.json;
estimated_duration_s until audio exists). Cues sit at a phrase's character position in
that beat's narration_text, scaled to the beat length. Scene classes are plain
`BXX_Name(Scene)` (run.sh greps them).
"""
from manim import *
from pathlib import Path
import json
import numpy as np

_REEL = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/"
             "2026-12-07-backfill-nov-29-dec-5-spotting-a-market-regime")
HERE = Path(__file__).resolve().parent
if not (HERE / "code" / "results.json").is_file():      # Gate A/W run an isolated copy
    HERE = _REEL

RES = json.loads((HERE / "code" / "results.json").read_text())
TRUE, LRN, TEST, EXA, WIN = RES["true"], RES["learned"], RES["test"], RES["example"], RES["window"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
STORM_BG = "#F6EDE6"                                   # light warm tint for stormy stretches
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"


# ── type ──────────────────────────────────────────────────────────────────────
def T(s, size=30, color=INK, font=SANS, weight="NORMAL"):
    """Text built at 4x and scaled down (cleaner glyph outlines, same final size)."""
    return Text(s, font=font, font_size=size * 4, color=color, weight=weight).scale(0.25)


def comma(n):
    return f"{int(round(n)):,}"


def sgn(x, nd=2):
    return ("−" if x < 0 else "+") + f"{abs(x):.{nd}f}"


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


def runs(flags):
    """(start, length) of each run of truthy values."""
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


# ── B20: the synthetic market and its hidden moods ────────────────────────────
class B20_Data(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("THE DATA · SYNTHETIC RETURNS", "A market with hidden moods")
        tag = synthetic_tag()
        rets, truth = WIN["returns"], WIN["truth"]
        x0, x1, base, yh = -5.35, 1.5, -0.35, 1.75
        scale = yh / 4.0                                  # +/-4% fills the chart
        frame = Rectangle(width=x1 - x0, height=2 * yh, stroke_color=GHOST, stroke_width=2)
        frame.move_to([(x0 + x1) / 2, base, 0])
        zero = Line([x0, base, 0], [x1, base, 0], color=GHOST, stroke_width=2)
        ylab = VGroup(*[T(s, 24, MUTED).move_to([x0 - 0.15, base + v * scale, 0], aligned_edge=RIGHT)
                        for s, v in (("+4%", 4), ("0%", 0), ("−4%", -4))])
        xlab = T(f"500 of {comma(RES['params']['days_per_series'])} held-out days · one spike a day",
                 24, MUTED).move_to([(x0 + x1) / 2, base - yh - 0.35, 0])
        sp = spikes(rets, x0, x1, base, scale)
        sh = bands(truth, x0, x1, base - yh + 0.02, base + yh - 0.02, STORM_BG)
        sh.set_z_index(-1)

        rx = 2.15
        cb = card(4.1, 1.25).move_to([rx + 2.05, 0.75, 0])
        c1 = T("Calm", 40, INK, SERIF).move_to([rx + 0.25, 1.05, 0], aligned_edge=LEFT)
        c2 = T(f"moves ~{TRUE['sigma'][0]:.1f}% a day", 26, MUTED).move_to([rx + 0.25, 0.55, 0], aligned_edge=LEFT)
        sb = card(4.1, 1.6).move_to([rx + 2.05, -0.85, 0])
        s1 = T("Stormy", 40, ACCENT, SERIF).move_to([rx + 0.25, -0.4, 0], aligned_edge=LEFT)
        s2 = T(f"moves ~{TRUE['sigma'][1]:.1f}% a day", 26, MUTED).move_to([rx + 0.25, -0.9, 0], aligned_edge=LEFT)
        s3 = T("and drifts down", 26, MUTED).move_to([rx + 0.25, -1.3, 0], aligned_edge=LEFT)
        sw = Square(0.32, fill_color=STORM_BG, fill_opacity=1, stroke_color=GHOST, stroke_width=2)
        sw.move_to([rx + 0.16, -2.2, 0])
        lg = T("shaded: hidden truth", 24, INK).move_to([rx + 0.5, -2.2, 0], aligned_edge=LEFT)

        self.add(head, tag, frame, zero, ylab, cb, sb)
        c.until("synthetic daily")
        c.run(Create(sp), FadeIn(xlab), rt=2.4)
        c.until("Calm days")
        c.run(FadeIn(c1), FadeIn(c2), rt=0.7)
        c.until("twice as much")
        c.run(FadeIn(sh), FadeIn(s1), FadeIn(s2), FadeIn(s3), rt=1.0)
        c.until("I know exactly")
        c.run(FadeIn(sw), FadeIn(lg), rt=0.6)
        c.pad()


# ── B30: the two-state model and the daily update ─────────────────────────────
class B30_Model(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("THE MODEL · TWO HIDDEN STATES", "Calm or stormy, and sticky")
        A = TRUE["A"]
        lx, rxs, cy = -4.55, -1.25, 0.45
        cw, ch = 2.3, 1.3
        cal = card(cw, ch).move_to([lx, cy, 0])
        sto = card(cw, ch).move_to([rxs, cy, 0])
        cal_t = T("Calm", 42, INK, SERIF).move_to([lx, cy + 0.2, 0])
        sto_t = T("Stormy", 42, ACCENT, SERIF).move_to([rxs, cy + 0.2, 0])
        cal_s = T(f"~{TRUE['sigma'][0]:.1f}% a day", 24, MUTED).move_to([lx, cy - 0.33, 0])
        sto_s = T(f"~{TRUE['sigma'][1]:.1f}% a day", 24, MUTED).move_to([rxs, cy - 0.33, 0])
        st1 = T(f"stays {A[0][0]:.0%}", 28, INK, SANS, "BOLD").move_to([lx, cy + 1.05, 0])
        st2 = T(f"stays {A[1][1]:.0%}", 28, INK, SANS, "BOLD").move_to([rxs, cy + 1.05, 0])
        ax0, ax1 = lx + cw / 2 + 0.08, rxs - cw / 2 - 0.08
        a_go = Arrow([ax0, cy + 0.28, 0], [ax1, cy + 0.28, 0], buff=0, color=INK, stroke_width=4,
                     max_tip_length_to_length_ratio=0.25)
        a_back = Arrow([ax1, cy - 0.28, 0], [ax0, cy - 0.28, 0], buff=0, color=INK, stroke_width=4,
                       max_tip_length_to_length_ratio=0.25)
        go_t = T(f"{A[0][1]:.0%}", 26, INK).move_to([(ax0 + ax1) / 2, cy + 0.62, 0])
        back_t = T(f"{A[1][0]:.0%}", 26, INK).move_to([(ax0 + ax1) / 2, cy - 0.62, 0])
        ghosts = VGroup(*[RoundedRectangle(corner_radius=0.16, width=cw, height=ch, stroke_color=GHOST,
                                           stroke_width=2).move_to([x, cy, 0]) for x in (lx, rxs)])

        hid = T("hidden: we never see the state", 26, ACCENT, MONO, "BOLD").move_to([-6.2, -0.75, 0],
                                                                                    aligned_edge=LEFT)
        seen_t = T("seen: one return a day", 26, TEAL, MONO, "BOLD").move_to([-6.2, -1.35, 0], aligned_edge=LEFT)
        ex = EXA["returns"][:30]
        sx0, sx1, sy = -6.1, -0.1, -2.45
        sframe = Rectangle(width=sx1 - sx0 + 0.2, height=1.3, stroke_color=GHOST, stroke_width=2)
        sframe.move_to([(sx0 + sx1) / 2, sy, 0])
        sp = spikes(ex, sx0, sx1, sy, 0.55 / 4.3, TEAL, 5, clip=4.3)

        fx = 0.85
        fbox = card(5.45, 1.55).move_to([fx + 2.725, 0.45, 0])
        formula = SVGMobject(str(HERE / "assets" / "forward-formula-ink.svg")).scale_to_fit_width(5.0)
        formula.move_to(fbox.get_center())
        f0 = T("each day, the belief updates:", 26, MUTED).move_to([fx, 1.55, 0], aligned_edge=LEFT)
        lines = VGroup(
            T("yesterday's belief,", 28, INK),
            T("times the odds of switching,", 28, INK),
            T("times how well today's", 28, INK),
            T("return fits", 28, INK),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([fx + 0.1, -1.7, 0], aligned_edge=LEFT)

        self.add(head, ghosts, sframe, fbox)
        c.until("calm or stormy")
        c.run(FadeIn(cal), FadeIn(sto), FadeIn(cal_t), FadeIn(sto_t), FadeIn(cal_s), FadeIn(sto_s),
              FadeOut(ghosts), rt=0.8)
        c.until("tends to stay")
        c.run(FadeIn(st1), FadeIn(st2), GrowArrow(a_go), GrowArrow(a_back), FadeIn(go_t), FadeIn(back_t), rt=1.0)
        c.until("We never see")
        c.run(FadeIn(hid), rt=0.6)
        c.until("only the return")
        c.run(FadeIn(seen_t), Create(sp), rt=1.2)
        c.until("updates its belief")
        c.run(FadeIn(f0), FadeIn(formula), rt=0.8)
        c.until("yesterday's belief")
        c.run(FadeIn(lines[0]), rt=0.4)
        c.until("times the odds")
        c.run(FadeIn(lines[1]), rt=0.4)
        c.until("times how well")
        c.run(FadeIn(lines[2]), FadeIn(lines[3]), rt=0.5)
        c.pad()


# ── B40: what Baum-Welch learned, next to the truth ───────────────────────────
class B40_Learned(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header(f"WHAT IT LEARNED · {RES['em']['iterations']} ROUNDS OF BAUM-WELCH",
                      "Close on volatility, loose on drift")
        tag = synthetic_tag()
        G, Tr, Ln = RES["init"], TRUE, LRN
        cols = {"guess": 0.35, "true": 2.55, "learned": 4.85}
        rows = [
            ("Calm: typical daily move", f"{G['sigma'][0]:.2f}%", f"{Tr['sigma'][0]:.2f}%", f"{Ln['sigma'][0]:.2f}%", TEAL),
            ("Stormy: typical daily move", f"{G['sigma'][1]:.2f}%", f"{Tr['sigma'][1]:.2f}%", f"{Ln['sigma'][1]:.2f}%", TEAL),
            ("Storm lasts another day", f"{G['A'][1][1]:.0%}", f"{Tr['A'][1][1]:.0%}", f"{Ln['stay_stormy']:.0%}", TEAL),
            ("Stormy drift per day", f"{sgn(G['mu'][1])}%", f"{sgn(Tr['mu'][1])}%", f"{sgn(Ln['mu'][1])}%", ACCENT),
        ]
        ys = [0.55, -0.35, -1.25, -2.15]
        hy = 1.35
        hdrs = VGroup(T("start guess", 26, MUTED), T("true", 26, MUTED), T("learned", 26, INK, SANS, "BOLD"))
        for h, k in zip(hdrs, ("guess", "true", "learned")):
            h.move_to([cols[k], hy, 0])
        lanes = VGroup(*[card(12.4, 0.72).move_to([0.0, y, 0]) for y in ys])
        labs, guess, true_, lrn = VGroup(), VGroup(), VGroup(), VGroup()
        for (lab, g, t, l, col), y in zip(rows, ys):
            labs.add(T(lab, 32, INK, SERIF).move_to([-5.95, y, 0], aligned_edge=LEFT))
            guess.add(T(g, 30, MUTED).move_to([cols["guess"], y, 0]))
            true_.add(T(t, 30, INK).move_to([cols["true"], y, 0]))
            lrn.add(T(l, 32, col, SANS, "BOLD").move_to([cols["learned"], y, 0]))
        note = T("learned on one 10-year training series, then frozen",
                 24, MUTED).move_to([-5.95, -2.95, 0], aligned_edge=LEFT)
        ghosts = VGroup(*[RoundedRectangle(corner_radius=0.16, width=12.4, height=0.72, stroke_color=GHOST,
                                           stroke_width=2).move_to([0.0, y, 0]) for y in ys])
        miss = Rectangle(width=12.6, height=0.9, stroke_color=ACCENT, stroke_width=5).move_to([0.0, ys[3], 0])

        self.add(head, tag, ghosts)
        c.run(FadeOut(ghosts), LaggedStart(*[GrowFromEdge(l, LEFT) for l in lanes], lag_ratio=0.2),
              FadeIn(labs), rt=1.0)
        c.until("vague guess")
        c.run(FadeIn(hdrs[0]), FadeIn(guess), rt=0.8)
        c.run(FadeIn(note), rt=0.4)
        c.until("It found calm")
        c.run(FadeIn(hdrs[1]), FadeIn(hdrs[2]), FadeIn(lrn[0]), FadeIn(lrn[1]), rt=0.8)
        c.until("the truth was")
        c.run(FadeIn(true_[0]), FadeIn(true_[1]), rt=0.6)
        c.until("lasts another day")
        c.run(FadeIn(lrn[2]), FadeIn(true_[2]), rt=0.6)
        c.until("The drift was harder")
        c.run(FadeIn(lrn[3]), FadeIn(true_[3]), Create(miss), rt=0.8)
        c.until("Volatility")
        c.run(Indicate(VGroup(lrn[0], lrn[1]), color=TEAL, scale_factor=1.08), rt=0.8)
        c.pad()


# ── B50: three strips and the accuracy bars ───────────────────────────────────
class B50_Accuracy(Scene):
    def construct(self):
        c = Clock(self, "B50")
        head = header(f"THE TEST · {comma(RES['params']['days_per_series'])} NEW DAYS",
                      "How many days it labels right")
        tag = synthetic_tag()
        x0, x1, sh = -6.2, 6.2, 0.36
        truth = WIN["truth"]
        hind = [p > RES["params"]["threshold"] for p in WIN["p_hindsight"]]
        real = [p > RES["params"]["threshold"] for p in WIN["p_realtime"]]
        specs = [("true regime (hidden)", truth, ACCENT, 1.05),
                 ("model, with hindsight (uses later days)", hind, TEAL, 0.2),
                 ("model, in real time (past days only)", real, TEAL, -0.65)]
        strips = []
        for lab, flags, col, y in specs:
            lane = Rectangle(width=x1 - x0, height=sh, fill_color=PANEL, fill_opacity=1, stroke_width=0)
            lane.move_to([0, y, 0])
            b = bands(flags, x0, x1, y - sh / 2, y + sh / 2, col)
            t = T(lab, 26, INK).move_to([x0, y + 0.4, 0], aligned_edge=LEFT)
            strips.append((lane, b, t))
        span = T("500 held-out days · stormy days in colour", 24, MUTED).move_to([x1, 1.45, 0], aligned_edge=RIGHT)

        bx0, bx1 = -2.4, 4.4
        rows = [("Hindsight", TEST["acc_hindsight"], TEAL, -1.55),
                ("Real time", TEST["acc_realtime"], ACCENT, -2.25),
                ("Always calm", TEST["acc_always_calm"], GHOST, -2.95)]
        bars = []
        for lab, v, col, y in rows:
            lane = Rectangle(width=bx1 - bx0, height=0.48, fill_color=PANEL, fill_opacity=1, stroke_width=0)
            lane.move_to([(bx0 + bx1) / 2, y, 0])
            b = Rectangle(width=(bx1 - bx0) * v, height=0.48, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([bx0 + b.width / 2, y, 0])
            t = T(lab, 34, INK, SERIF).move_to([-6.2, y, 0], aligned_edge=LEFT)
            val = T(f"{v:.0%}", 32, col if col != GHOST else MUTED, SANS, "BOLD").move_to([bx1 + 0.25, y, 0],
                                                                                        aligned_edge=LEFT)
            bars.append((lane, b, t, val))
        unit = T("share of days labelled right", 24, MUTED).move_to([bx0, -1.05, 0], aligned_edge=LEFT)

        self.add(head, tag)
        for lane, b, t in strips:
            self.add(lane)
        for lane, b, t, val in bars:
            self.add(lane)
        self.add(*[s[2] for s in strips], *[r[2] for r in bars])
        c.until("never saw")
        c.run(FadeIn(strips[0][1]), FadeIn(span), rt=0.9)
        c.until("With hindsight")
        c.run(FadeIn(strips[1][1]), GrowFromEdge(bars[0][1], LEFT), FadeIn(bars[0][3]), FadeIn(unit), rt=1.0)
        c.until("In real time")
        c.run(FadeIn(strips[2][1]), GrowFromEdge(bars[1][1], LEFT), FadeIn(bars[1][3]), rt=1.0)
        c.until("every day calm")
        c.run(GrowFromEdge(bars[2][1], LEFT), FadeIn(bars[2][3]), rt=0.9)
        c.pad()


# ── B60: one storm, and how late the belief crosses 50% ───────────────────────
class B60_Delay(Scene):
    def construct(self):
        c = Clock(self, "B60")
        head = header("THE DELAY · ONE STORM, DAY BY DAY", "It notices a couple of days late")
        tag = synthetic_tag()
        pr, ph, truth = EXA["p_realtime"], EXA["p_hindsight"], EXA["truth"]
        lead = EXA["start"] - EXA["w0"]                     # days shown before the storm
        n = len(pr)
        x0, x1, y0, y1 = -5.25, 1.3, -2.3, 1.2

        def X(i):
            return x0 + (x1 - x0) * i / (n - 1)

        def Y(p):
            return y0 + (y1 - y0) * p

        frame = Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=GHOST, stroke_width=2)
        frame.move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
        half = DashedLine([x0, Y(0.5), 0], [x1, Y(0.5), 0], color=MUTED, stroke_width=2.5, dash_length=0.12)
        ylab = VGroup(*[T(s, 24, MUTED).move_to([x0 - 0.15, Y(v), 0], aligned_edge=RIGHT)
                        for s, v in (("100%", 1.0), ("50%", 0.5), ("0%", 0.0))])
        ycap = T("belief that it's stormy", 24, MUTED).move_to([-6.2, y1 + 0.38, 0], aligned_edge=LEFT)
        ticks = VGroup(*[T(("day " if k == 0 else "") + (f"{k:+d}" if k else "0"), 24, MUTED)
                         .move_to([X(lead + k), y0 - 0.3, 0]) for k in (-10, 0, 10, 20)])
        sr = runs(truth)
        st, ln = next((s, l) for s, l in sr if s == lead)
        dx = (x1 - x0) / (n - 1)
        band = Rectangle(width=dx * ln, height=y1 - y0 - 0.04, fill_color=STORM_BG, fill_opacity=1,
                         stroke_width=0).move_to([X(st) - dx / 2 + dx * ln / 2, (y0 + y1) / 2, 0])
        band.set_z_index(-1)
        strip = Rectangle(width=dx * ln, height=0.1, fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(
            [X(st) - dx / 2 + dx * ln / 2, y0 + 0.07, 0])

        k_cross = lead + EXA["lag"]
        rt_a = VMobject(stroke_color=ACCENT, stroke_width=6).set_points_as_corners(
            [[X(i), Y(p), 0] for i, p in enumerate(pr[:k_cross + 1])])
        rt_b = VMobject(stroke_color=ACCENT, stroke_width=6).set_points_as_corners(
            [[X(i), Y(p), 0] for i, p in enumerate(pr) if i >= k_cross])
        hs = VMobject(stroke_color=TEAL, stroke_width=4).set_points_as_corners(
            [[X(i), Y(p), 0] for i, p in enumerate(ph)])
        dot = Dot([X(k_cross), Y(pr[k_cross]), 0], radius=0.11, color=ACCENT)

        rx = 1.95
        l1 = VGroup(Line(ORIGIN, RIGHT * 0.5, color=ACCENT, stroke_width=6),
                    T("real time", 26, INK)).arrange(RIGHT, buff=0.18)
        l2 = VGroup(Line(ORIGIN, RIGHT * 0.5, color=TEAL, stroke_width=4),
                    T("hindsight", 26, INK)).arrange(RIGHT, buff=0.18)
        l3 = VGroup(Rectangle(width=0.5, height=0.32, fill_color=STORM_BG, fill_opacity=1, stroke_width=0),
                    T(f"true storm, {ln} days", 26, INK)).arrange(RIGHT, buff=0.18)
        l3[0].add(Rectangle(width=0.5, height=0.08, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                  .move_to(l3[0].get_bottom() + UP * 0.04))
        l1.move_to([rx, 1.2, 0], aligned_edge=LEFT)
        l2.move_to([rx, 0.75, 0], aligned_edge=LEFT)
        l3.move_to([rx, 0.3, 0], aligned_edge=LEFT)
        cr1 = T(f"crosses 50% on day {EXA['lag']}", 26, ACCENT, SANS, "BOLD").move_to([rx, -0.25, 0], aligned_edge=LEFT)
        p_ex = pr[lead:lead + ln]
        sure = next(i for i in range(len(p_ex)) if all(v > 0.5 for v in p_ex[i:]))
        cr2 = T(f"sure from day {sure}", 26, INK).move_to([rx, -0.7, 0], aligned_edge=LEFT)
        sbox = card(4.3, 1.75).move_to([rx + 2.15, -2.05, 0])
        s1 = T(f"all {TEST['caught']} storms it caught:", 24, MUTED).move_to([rx + 0.22, -1.45, 0], aligned_edge=LEFT)
        s2 = T(f"median delay {TEST['lag_on_median']:.0f} days", 28, INK, SANS, "BOLD").move_to(
            [rx + 0.22, -1.95, 0], aligned_edge=LEFT)
        s3 = T(f"worst {TEST['lag_on_max']} days", 28, INK).move_to([rx + 0.22, -2.45, 0], aligned_edge=LEFT)

        self.add(head, tag, frame, half, ylab, ycap, ticks, sbox)
        c.run(FadeIn(l1), FadeIn(l2), rt=0.5)
        c.until("Here's one storm")
        c.run(FadeIn(band), GrowFromEdge(strip, LEFT), FadeIn(l3), rt=0.8)
        c.until("crosses")
        c.run(Create(rt_a), rt=1.4)
        c.run(FadeIn(dot, scale=1.4), FadeIn(cr1), rt=0.5)
        c.until("wobbles")
        c.run(Create(rt_b), rt=2.4)
        c.run(FadeIn(cr2), Create(hs), rt=1.2)
        c.until("Across the")
        c.run(FadeIn(s1), FadeIn(s2), FadeIn(s3), rt=0.7)
        c.pad()


# ── B70: dark takeaway + the honest limitation ────────────────────────────────
class B70_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B70", bg=DARK)
        head = header("TAKEAWAY", "It confirms. It doesn't predict.", dark=True)
        missed = {(m["start"], m["days"]) for m in TEST["missed_list"]}
        short = [(s["start"], s["days"]) for s in TEST["storm_list"] if s["days"] <= RES["params"]["short_storm_days"]]
        lbox = card(6.6, 3.9, DARK_PANEL).move_to([-2.9, -0.75, 0])
        lghost = RoundedRectangle(corner_radius=0.16, width=6.6, height=3.9, stroke_color=GHOST_DARK,
                                  stroke_width=2).move_to(lbox.get_center())
        l1 = T("The honest limitation", 40, ON_DARK, SERIF).move_to([-5.9, 0.75, 0], aligned_edge=LEFT)
        l2 = T("it needs a few days of evidence", 28, MUTED_DARK).move_to([-5.9, 0.2, 0], aligned_edge=LEFT)
        tiles = VGroup()
        for k, (st, ln) in enumerate(short):
            sq = Square(0.55)
            if (st, ln) in missed:
                sq.set_stroke(MUTED_DARK, 3).set_fill(DARK_PANEL, 0)
            else:
                sq.set_stroke(width=0).set_fill(ON_DARK, 1)
            tiles.add(sq)
        tiles.arrange(RIGHT, buff=0.18).move_to([-5.9, -0.6, 0], aligned_edge=LEFT)
        t1 = T(f"{len(short)} storms of {RES['params']['short_storm_days']} days or less", 28, ON_DARK).move_to(
            [-5.9, -1.45, 0], aligned_edge=LEFT)
        t2 = T(f"{TEST['short_missed']} missed in real time (hollow)", 28, ON_DARK, SANS, "BOLD").move_to(
            [-5.9, -1.95, 0], aligned_edge=LEFT)

        rbox = card(4.8, 2.3, DARK_PANEL).move_to([3.8, 0.05, 0])
        rghost = RoundedRectangle(corner_radius=0.16, width=4.8, height=2.3, stroke_color=GHOST_DARK,
                                  stroke_width=2).move_to(rbox.get_center())
        r1 = T("Remember", 36, ON_DARK, SERIF).move_to([1.7, 0.75, 0], aligned_edge=LEFT)
        r2 = T("· a synthetic market", 26, ON_DARK).move_to([1.7, 0.15, 0], aligned_edge=LEFT)
        r3 = T("· two regimes, by design", 26, ON_DARK).move_to([1.7, -0.4, 0], aligned_edge=LEFT)
        ref = T("Read more: Hamilton (1989), Econometrica 57(2)", 26, MUTED_DARK).move_to(
            [-6.2, -3.05, 0], aligned_edge=LEFT)

        self.add(head, lghost, rghost)
        c.until("honest limitation")
        c.run(FadeIn(lbox), FadeOut(lghost), FadeIn(l1), FadeIn(l2), rt=0.7)
        c.until(f"{['zero','one','two','three','four','five','six','seven','eight','nine'][len(short)].capitalize()} storms")
        c.run(LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in tiles], lag_ratio=0.15), FadeIn(t1), rt=1.2)
        c.until("it missed")
        c.run(FadeIn(t2), rt=0.6)
        c.until("exactly")
        c.run(FadeIn(rbox), FadeOut(rghost), FadeIn(r1), FadeIn(r2), FadeIn(r3), rt=0.7)
        c.until("The idea goes back")
        c.run(FadeIn(ref), rt=0.6)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = T("Spotting a Market Regime", 66, INK, SERIF).move_to([0, 2.45, 0])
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
            T("Data: synthetic returns (code/regime_hmm.py)", 26, MUTED),
            T("Backfill for 29 Nov – 5 Dec 2026, made 7 Dec 2026", 26, MUTED),
        ).arrange(DOWN, buff=0.16).move_to([0, -2.4, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.2), FadeIn(handle), rt=0.7)
        c.run(FadeIn(cr), rt=0.5)
        c.until("Subscribe")
        c.run(FadeIn(pill_g, scale=1.15), rt=0.5)
        c.run(pill_g.animate.scale(0.94), rt=0.2)
        c.run(pill_g.animate.scale(1 / 0.94), rt=0.2)
        c.pad()
