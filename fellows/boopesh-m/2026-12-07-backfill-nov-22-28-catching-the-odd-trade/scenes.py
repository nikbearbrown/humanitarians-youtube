"""scenes.py -- Manim scenes for "Catching the Odd Trade" (16:9, Boopesh M.).
Backfill for the week of 22-28 Nov 2026, made on 7 Dec 2026.

House look: cream ground, mono kicker over a serif headline top-left, PANEL cards, teal data,
the accent for planted trades and the number that matters, one dark takeaway beat (B70),
Manim outro with SUBSCRIBE pill + HAI mark (B90).

THE RECEIPT: every dot, count and number is read at render time from code/results.json,
written by code/isolation_forest.py (numpy + scikit-learn, seed-locked, run twice ->
identical). The trades are SYNTHETIC.

TIMING: a beat's length is its measured narration (actual_duration_s in beat_sheet.json;
estimated_duration_s until audio exists). A cue sits at a phrase's character position in
the narration, scaled to the beat length. Scene classes are plain `BXX_Name(Scene)`.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

_REEL = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/"
             "2026-12-07-backfill-nov-22-28-catching-the-odd-trade")
HERE = Path(__file__).resolve().parent
if not (HERE / "code" / "results.json").is_file():      # Gate A/W run an isolated copy
    HERE = _REEL

RES = json.loads((HERE / "code" / "results.json").read_text())
PAR, GRP, TOP, DEMO = RES["params"], RES["groups"], RES["top_k"], RES["demo"]
PTS = RES["points"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
PLANTED = ("off_price", "huge_off", "tiny_off", "quiet")
LOUD = ("off_price", "huge_off", "tiny_off")


# ── type ──────────────────────────────────────────────────────────────────────
def T(s, size=30, color=INK, font=SANS, weight="NORMAL"):
    """Text built at 2x and scaled down; colour set after construction (passing color=
    inflates the bounding box the layout audit reads; 4x silently wraps long lines)."""
    return Text(s, font=font, font_size=size * 2, weight=weight).scale(0.5).set_color(color)


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


def comma(n):
    return f"{int(round(n)):,}"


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

    def until(self, phrase, lead=0.0):
        at = cue(self.bid, phrase) - lead
        if at > self.t + 0.04:
            self.s.wait(at - self.t)
            self.t = at

    def pad(self):
        # a scene that runs past its narration would push every later beat out of sync
        assert self.t <= self.DUR - 0.1, f"{self.bid}: animations end at {self.t:.2f}s > beat {self.DUR:.2f}s"
        self.s.wait(max(0.1, self.DUR - self.t))


# ── shared pieces ─────────────────────────────────────────────────────────────
def header(kicker, title, dark=False):
    k = T(kicker, 26, MUTED_DARK if dark else MUTED, MONO, "BOLD")
    h = T(title, 54, ON_DARK if dark else INK, SERIF)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    g.to_corner(UL, buff=0.85)
    return g


def tag(text="SYNTHETIC TRADES"):
    t = T(text, 24, ACCENT, MONO, "BOLD")
    box = RoundedRectangle(corner_radius=0.1, width=t.width + 0.4, height=t.height + 0.3,
                           fill_color=PANEL, fill_opacity=1, stroke_width=0)
    t.move_to(box.get_center())
    g = VGroup(box, t)
    g.to_corner(UR, buff=0.85)
    return g


def card(w, h, color=PANEL, r=0.16):
    return RoundedRectangle(corner_radius=r, width=w, height=h, fill_color=color,
                            fill_opacity=1, stroke_width=0)


def ghost(w, h, color=GHOST, r=0.16, sw=2.5):
    return RoundedRectangle(corner_radius=r, width=w, height=h, stroke_color=color,
                            stroke_width=sw, fill_opacity=0)


def logo(height):
    return ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(height)


def scatter_map(x0, x1, y0, y1, lx=(2.0, 7.0), ly=(-2.0, 2.0)):
    def P(size_log10, gap):
        return np.array([x0 + (size_log10 - lx[0]) / (lx[1] - lx[0]) * (x1 - x0),
                         y0 + (gap - ly[0]) / (ly[1] - ly[0]) * (y1 - y0), 0.0])
    return P


# ── B20: 2,000 synthetic trades ───────────────────────────────────────────────
class B20_Trades(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("THE DATA · 2,000 SYNTHETIC TRADES", "Size and price gap")
        tg = tag()
        x0, x1, y0, y1 = -5.1, 2.2, -2.35, 1.05
        P = scatter_map(x0, x1, y0, y1)
        frame = Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=GHOST, stroke_width=2)
        frame.move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
        xt = VGroup(*[T(s, 26, MUTED).move_to(P(v, -2.0) + DOWN * 0.32)
                      for v, s in ((2, "$100"), (3, "$1k"), (4, "$10k"), (5, "$100k"), (6, "$1M"), (7, "$10M"))])
        yt = VGroup(*[T(s, 26, MUTED).move_to(P(2.0, v) + LEFT * 0.55)
                      for v, s in ((-1, "-1%"), (0, "0%"), (1, "+1%"))])
        zero = DashedLine(P(2.0, 0), P(7.0, 0), color=GHOST, stroke_width=2, dash_length=0.1)
        xl = T("trade size (log scale)", 28, INK).move_to([(x0 + x1) / 2, y0 - 0.74, 0])
        yl = T("price gap vs the market", 28, INK).move_to([x0 - 0.95, y1 + 0.36, 0], aligned_edge=LEFT)

        dots_all, block_pts, planted_dots = VGroup(), [], VGroup()
        for p in PTS:
            xy = P(p["size_log10"], p["gap_pct"])
            dots_all.add(Dot(xy, radius=0.028, color=TEAL, fill_opacity=0.5))
            if p["group"] == "block":
                block_pts.append(xy)
            if p["group"] in PLANTED:
                planted_dots.add(Dot(xy, radius=0.07, color=ACCENT))
        bp = np.array(block_pts)
        ring = Ellipse(width=np.ptp(bp[:, 0]) + 0.5, height=np.ptp(bp[:, 1]) + 0.4, color=INK,
                       stroke_width=3).move_to(bp.mean(axis=0))
        ring_l = T("block trades", 26, INK, SANS, "BOLD").next_to(ring, DOWN, buff=0.12)

        rx = 2.85
        lg_t = T("2,000 trades", 40, INK, SERIF).move_to([rx, 0.85, 0], aligned_edge=LEFT)
        rows = [(Dot(radius=0.07, color=TEAL), f"{comma(GRP['everyday']['n'])} everyday", INK),
                (Circle(radius=0.08, color=INK, stroke_width=3), f"{GRP['block']['n']} block trades", INK),
                (Dot(radius=0.08, color=ACCENT), f"{PAR['n_planted']} planted odd", ACCENT)]
        lg = []
        for i, (mk, s, col) in enumerate(rows):
            r = VGroup(mk, T(s, 26, col, SANS, "BOLD" if col == ACCENT else "NORMAL")).arrange(RIGHT, buff=0.2)
            fit(r, 6.15 - rx).move_to([rx, 0.15 - 0.55 * i, 0], aligned_edge=LEFT)
            lg.append(r)
        sub1 = fit(T("block trades: rare,", 26, MUTED), 6.15 - rx).move_to([rx, -1.55, 0], aligned_edge=LEFT)
        sub1b = fit(T("but legitimate", 26, MUTED), 6.15 - rx).move_to([rx, -1.9, 0], aligned_edge=LEFT)
        sub2 = fit(T("the model never", 26, MUTED), 6.15 - rx).move_to([rx, -2.4, 0], aligned_edge=LEFT)
        sub2b = fit(T("sees the labels", 26, MUTED), 6.15 - rx).move_to([rx, -2.75, 0], aligned_edge=LEFT)

        self.add(head, tg, frame, xt, yt, zero, xl)
        c.until("two thousand synthetic trades")
        c.run(FadeIn(dots_all, lag_ratio=0.0), FadeIn(lg_t), FadeIn(lg[0]), rt=1.2)
        c.until("a price gap")
        c.run(FadeIn(yl, shift=DOWN * 0.1), Indicate(yt, color=INK, scale_factor=1.05), rt=0.8)
        c.until("block trades")
        c.run(Create(ring), FadeIn(ring_l), FadeIn(lg[1]), FadeIn(sub1), FadeIn(sub1b), rt=0.9)
        c.until("I planted")
        c.run(FadeIn(planted_dots, scale=1.4), FadeIn(lg[2]), rt=0.9)
        c.run(FadeIn(sub2), FadeIn(sub2b), rt=0.5)
        c.pad()


# ── B30: one random tree, cut until alone ─────────────────────────────────────
class B30_OneTree(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("ONE RANDOM TREE · 256 OF THE TRADES", "Cut at random until it stands alone")
        tg = tag()
        b = DEMO["sample_bounds"]            # [xmin, ymin, xmax, ymax] of the 256-trade sample
        lo = np.array([b[0], b[1]]); hi = np.array([b[2], b[3]])
        pad_ = np.array([0.07, 0.12]) * (hi - lo)               # keep the edge trades off the frame line
        vlo, vhi = lo - pad_, hi + pad_
        rng = np.random.default_rng(7)
        sample_xy = [(p["size_log10"], p["gap_pct"]) for p in PTS]

        def panel(cx, which, title, col):
            w, h = 5.6, 3.5
            px0, py0 = cx - w / 2, -2.2
            fr = Rectangle(width=w, height=h, stroke_color=GHOST, stroke_width=2).move_to([cx, py0 + h / 2, 0])

            def M(x, y):
                return np.array([px0 + (x - vlo[0]) / (vhi[0] - vlo[0]) * w,
                                 py0 + (y - vlo[1]) / (vhi[1] - vlo[1]) * h, 0.0])
            dots = VGroup()
            for x, y in sample_xy:
                if lo[0] <= x <= hi[0] and lo[1] <= y <= hi[1] and rng.random() < 0.16:
                    dots.add(Dot(M(x, y), radius=0.03, color=TEAL, fill_opacity=0.45))
            tgt = DEMO[which]["trade"]
            star = VGroup(Dot(M(*tgt), radius=0.09, color=col),
                          Circle(radius=0.17, color=col, stroke_width=3).move_to(M(*tgt)))
            lines, boxes = [], []
            box_lo, box_hi = lo.copy(), hi.copy()
            for cut in DEMO[which]["cuts"]:
                q, at = cut["feature"], cut["at"]
                if q == 0:
                    ln = Line(M(at, box_lo[1]), M(at, box_hi[1]), color=INK, stroke_width=3)
                else:
                    ln = Line(M(box_lo[0], at), M(box_hi[0], at), color=INK, stroke_width=3)
                bx = cut["box"]
                box_lo, box_hi = np.array([bx[0], bx[2]]), np.array([bx[1], bx[3]])
                a, z = M(*box_lo), M(*box_hi)
                rect = Rectangle(width=max(z[0] - a[0], 0.02), height=max(z[1] - a[1], 0.02),
                                 stroke_color=ACCENT, stroke_width=4).move_to((a + z) / 2)
                lines.append(ln); boxes.append(rect)
            ttl = T(title, 30, INK, SANS, "BOLD").move_to([px0, py0 + h + 0.36, 0], aligned_edge=LEFT)
            return fr, dots, star, lines, boxes, ttl, (px0 + w, py0)

        L = panel(-3.15, "odd", "a planted off-price trade", ACCENT)
        R = panel(3.15, "normal", "a trade from the middle", INK)

        def counter(n, corner):
            t = T(f"{n} cuts", 40, ACCENT if n < 10 else INK, SANS, "BOLD")
            t.move_to([corner[0], corner[1] - 0.45, 0], aligned_edge=RIGHT)
            return t

        self.add(head, tg, L[0], R[0], L[5], R[5])
        c.run(FadeIn(L[1]), FadeIn(R[1]), FadeIn(L[2]), FadeIn(R[2]), rt=0.8)
        c.until("Now cut at random")
        c.run(Create(L[3][0]), rt=1.0)
        c.until("Keep the side")
        cnt = counter(1, L[6])
        c.run(FadeIn(L[4][0]), FadeIn(cnt), rt=0.5)
        c.until("cut again")
        for i in range(1, len(L[3])):
            c.run(Create(L[3][i]), ReplacementTransform(L[4][i - 1], L[4][i]), rt=0.35)
            cnt.become(counter(i + 1, L[6]))      # swap the number instantly (no glyph morph)
        c.until("until it stands alone")
        cnt2 = counter(1, R[6])
        c.run(Create(R[3][0]), FadeIn(R[4][0]), FadeIn(cnt2), rt=0.3)
        for i in range(1, len(R[3])):
            c.run(Create(R[3][i]), ReplacementTransform(R[4][i - 1], R[4][i]), rt=0.16)
            cnt2.become(counter(i + 1, R[6]))
        c.until("In this random")
        c.run(Indicate(cnt, color=ACCENT, scale_factor=1.15), rt=0.8)
        c.until("A trade from the middle")
        c.run(Indicate(cnt2, color=INK, scale_factor=1.15), rt=0.8)
        c.pad()


# ── B40: the forest's average path length ─────────────────────────────────────
class B40_Forest(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header(f"THE FOREST · {PAR['n_trees']} TREES × {PAR['psi']} TRADES", "Average the cuts: path length")
        tg = tag()
        trees = VGroup(*[Triangle(fill_color=TEAL, fill_opacity=1, stroke_width=0).scale(0.07)
                         for _ in range(PAR["n_trees"])]).arrange_in_grid(4, 25, buff=0.06)
        trees.move_to([6.0 - trees.width / 2 - 0.15, 1.45, 0])
        tghost = Rectangle(width=trees.width + 0.3, height=trees.height + 0.3, stroke_color=GHOST,
                           stroke_width=2).move_to(trees)
        tlab = T(f"{PAR['n_trees']} random trees", 26, MUTED).next_to(tghost, LEFT, buff=0.25)

        ax0, ax1, ay = -2.3, 6.1, -1.75
        lo_, hi_ = 2.0, 16.0

        def X(v):
            return ax0 + (v - lo_) / (hi_ - lo_) * (ax1 - ax0)

        axis = Line([ax0, ay, 0], [ax1, ay, 0], color=INK, stroke_width=3)
        ticks = VGroup(*[Line([X(v), ay, 0], [X(v), ay - 0.12, 0], color=INK, stroke_width=3) for v in range(2, 17, 2)])
        tl = VGroup(*[T(str(v), 26, MUTED).move_to([X(v), ay - 0.36, 0]) for v in range(2, 17, 2)])
        al = T("path length (cuts)", 28, INK).move_to([-6.25, ay - 0.2, 0], aligned_edge=LEFT)
        lanes = [("everyday", ("everyday",), 0.42, TEAL, 0.028, 0.5),
                 ("block trades", ("block",), -0.3, INK, 0.05, 1.0),
                 ("planted, off cloud", LOUD, -1.02, ACCENT, 0.065, 1.0)]
        rng = np.random.default_rng(3)
        lane_objs = []
        for label, groups, y, col, r, op in lanes:
            vals = [p["path"] for p in PTS if p["group"] in groups]
            m = float(np.mean(vals))
            hot = col == ACCENT
            lab = VGroup(T(label, 30, ACCENT if hot else INK, SANS, "BOLD" if hot else "NORMAL"),
                         T(f"{m:.1f}", 32, ACCENT if hot else INK, SANS, "BOLD")).arrange(RIGHT, buff=0.25)
            fit(lab, ax0 - 0.3 + 6.25).move_to([-6.25, y, 0], aligned_edge=LEFT)
            guide = Line([ax0, y, 0], [ax1, y, 0], color=GHOST, stroke_width=1.5)
            ds = VGroup(*[Dot([X(v), y + rng.uniform(-0.2, 0.2), 0], radius=r, color=col, fill_opacity=op)
                          for v in vals])
            mk = Line([X(m), y - 0.3, 0], [X(m), y + 0.3, 0], color=ACCENT if hot else INK, stroke_width=7)
            lane_objs.append((lab, guide, ds, mk))
        fbox = card(5.55, 1.0).move_to([-3.475, -2.95, 0])
        formula = SVGMobject(str(HERE / "assets" / "score-formula-ink.svg")).scale_to_fit_width(5.25)
        formula.move_to(fbox.get_center())
        fcap1 = T("score near 1 = few cuts = odd", 28, INK).move_to([-0.4, -2.78, 0], aligned_edge=LEFT)
        fcap2 = T(f"c(n): average path, n = {PAR['psi']}", 26, MUTED).move_to([-0.4, -3.18, 0], aligned_edge=LEFT)

        self.add(head, tg, tghost, axis, ticks, tl, al, *[o[1] for o in lane_objs], fbox)
        c.run(*[FadeIn(o[0][0]) for o in lane_objs], rt=0.6)
        c.until("build a forest")
        c.run(LaggedStart(*[FadeIn(t, scale=0.5) for t in trees], lag_ratio=0.02), FadeIn(tlab), rt=1.4)
        c.until("Average the cuts")
        c.run(FadeIn(lane_objs[0][2]), FadeIn(lane_objs[1][2]), rt=1.0)
        c.until("sit off the")
        c.run(FadeIn(lane_objs[2][2], scale=1.3), rt=0.8)
        c.run(Create(lane_objs[2][3]), FadeIn(lane_objs[2][0][1]), Create(lane_objs[1][3]),
              FadeIn(lane_objs[1][0][1]), rt=0.6)
        c.until("Everyday trades")
        c.run(Create(lane_objs[0][3]), FadeIn(lane_objs[0][0][1]), rt=0.6)
        c.run(FadeIn(formula), FadeIn(fcap1), FadeIn(fcap2), rt=0.8)
        c.pad()


# ── B50: catch rate against false alarms ──────────────────────────────────────
class B50_Catch(Scene):
    def construct(self):
        c = Clock(self, "B50")
        head = header("FLAG THE SHORTEST PATHS", "Caught, and false alarms")
        tg = tag()
        ranked = sorted(PTS, key=lambda p: p["rank"])
        size, gap = 0.36, 0.07
        sx0 = -2.0

        def square(p):
            g = p["group"]
            if g in PLANTED:
                return Square(size, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
            if g == "block":
                return Square(size, fill_color=GHOST, fill_opacity=1, stroke_width=0)
            return Square(size, stroke_color=INK, stroke_width=3, fill_opacity=0)

        def row(k, y_top):
            sq = VGroup()
            for i, p in enumerate(ranked[:k]):
                r, col = divmod(i, 20)
                sq.add(square(p).move_to([sx0 + col * (size + gap), y_top - r * (size + gap), 0]))
            return sq

        def ghosts(k, y_top):
            return VGroup(*[Square(size, stroke_color=GHOST, stroke_width=1.5).move_to(
                [sx0 + (i % 20) * (size + gap), y_top - (i // 20) * (size + gap), 0]) for i in range(k)])

        t20, t40 = TOP["20"], TOP["40"]
        y1, y2 = 1.0, -0.75
        r1, r2 = row(20, y1), row(40, y2)
        g1, g2 = ghosts(20, y1), ghosts(40, y2)
        l1 = T("Flag 20", 46, INK, SERIF).move_to([-6.25, y1 + 0.05, 0], aligned_edge=LEFT)
        l2 = T("Flag 40", 46, INK, SERIF).move_to([-6.25, y2 + 0.05, 0], aligned_edge=LEFT)
        n1 = T(f"{t20['caught']} caught · {t20['false_alarms']} false alarms", 28, INK).move_to(
            [sx0 - 0.2, y1 - 0.62, 0], aligned_edge=LEFT)
        n2a = T(f"{t40['caught_loud']} of {PAR['n_loud']} off-cloud trades caught", 28, ACCENT, SANS, "BOLD")
        n2a.move_to([sx0 - 0.2, y2 - 1.05, 0], aligned_edge=LEFT)
        n2b = T(f"{t40['false_alarms']} false alarms, {t40['false_alarms_block']} of them block trades", 28, INK)
        n2b.move_to([sx0 - 0.2, y2 - 1.5, 0], aligned_edge=LEFT)
        leg = VGroup(
            VGroup(Square(0.26, fill_color=ACCENT, fill_opacity=1, stroke_width=0), T("planted trade", 26, INK)).arrange(RIGHT, buff=0.15),
            VGroup(Square(0.26, fill_color=GHOST, fill_opacity=1, stroke_width=0), T("block trade", 26, INK)).arrange(RIGHT, buff=0.15),
            VGroup(Square(0.26, stroke_color=INK, stroke_width=3), T("everyday trade", 26, INK)).arrange(RIGHT, buff=0.15),
        ).arrange(RIGHT, buff=0.5).move_to([0, -3.1, 0])
        leg.align_to(np.array([-6.25, 0, 0]), LEFT)
        self.add(head, tg, g1, g2, l1, l2, leg)
        c.until("Flag twenty")
        c.run(LaggedStart(*[FadeIn(s, scale=0.6) for s in r1], lag_ratio=0.06), rt=1.3)
        c.run(FadeIn(n1), rt=0.5)
        c.until("Flag forty")
        c.run(LaggedStart(*[FadeIn(s, scale=0.6) for s in r2], lag_ratio=0.04), rt=1.6)
        c.run(FadeIn(n2a), rt=0.5)
        c.until("But now")
        c.run(FadeIn(n2b), rt=0.6)
        c.until("honest block")
        blocks = [s for s, p in zip(r2, ranked[:40]) if p["group"] == "block"]
        c.run(*[Indicate(s, color=GHOST, scale_factor=1.25) for s in blocks], rt=0.9)
        c.pad()


# ── B60: the limit -- odd trades that look ordinary ───────────────────────────
class B60_Limit(Scene):
    def construct(self):
        c = Clock(self, "B60")
        head = header("THE HONEST LIMIT", "What the forest cannot see")
        tg = tag()
        x0, x1, y0, y1 = -6.1, -0.7, -2.15, 1.3
        P = scatter_map(x0, x1, y0, y1, lx=(2.0, 7.0), ly=(-2.0, 2.0))
        frame = Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=GHOST, stroke_width=2)
        frame.move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
        dots = VGroup(*[Dot(P(p["size_log10"], p["gap_pct"]), radius=0.025, color=TEAL, fill_opacity=0.45)
                        for p in PTS if p["group"] != "quiet"])
        quiet = [p for p in PTS if p["group"] == "quiet"]
        qmarks = VGroup(*[VGroup(Circle(radius=0.13, color=ACCENT, stroke_width=4).move_to(P(p["size_log10"], p["gap_pct"])),
                                 Dot(P(p["size_log10"], p["gap_pct"]), radius=0.06, color=ACCENT)) for p in quiet])
        cap = T("the forest sees size and price gap only", 26, MUTED).move_to([x0, y0 - 0.36, 0], aligned_edge=LEFT)

        bx0, bx1, by = 0.3, 6.1, -0.35
        n = PAR["n_trades"]

        def BX(r):
            return bx0 + (r - 1) / (n - 1) * (bx1 - bx0)

        track = Rectangle(width=bx1 - bx0, height=0.42, fill_color=PANEL, fill_opacity=1, stroke_width=0)
        track.move_to([(bx0 + bx1) / 2, by, 0])
        tghost = Rectangle(width=bx1 - bx0, height=0.42, stroke_color=GHOST, stroke_width=2).move_to(track)
        flag = Rectangle(width=BX(40) - bx0, height=0.42, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
        flag.move_to([bx0 + flag.width / 2, by, 0])
        flag_l = T("flagged 40", 26, ACCENT, SANS, "BOLD").move_to([bx0, by + 0.55, 0], aligned_edge=LEFT)
        r1 = T("rank 1 = most odd", 26, MUTED).move_to([bx0, by - 0.55, 0], aligned_edge=LEFT)
        rN = T(f"{comma(n)}", 26, MUTED).move_to([bx1, by - 0.55, 0], aligned_edge=RIGHT)
        ranks = RES["quiet_ranks"]
        qticks, qlabs = VGroup(), VGroup()
        for i, r in enumerate(ranks):
            qticks.add(Line([BX(r), by - 0.3, 0], [BX(r), by + 0.3, 0], color=ACCENT, stroke_width=6))
            up = i % 2 == 0
            qlabs.add(T(comma(r), 26, ACCENT, SANS, "BOLD").move_to([BX(r), by + (1.15 if up else 0.62), 0]))
        rtitle = T("where the 4 quiet ones rank", 30, INK, SANS, "BOLD").move_to([bx0, 1.25, 0], aligned_edge=LEFT)
        bottom = T("It only isolates what looks different in the columns it is given.", 30, INK)
        fit(bottom, 12.4).move_to([0, -3.1, 0]).align_to(np.array([-6.25, 0, 0]), LEFT)

        self.add(head, tg, frame, dots, cap, track, tghost, r1, rN, rtitle)
        c.run(FadeIn(flag), FadeIn(flag_l), rt=0.6)
        c.until("look ordinary")
        c.run(FadeIn(qmarks, scale=1.5), rt=0.9)
        c.until("None of them")
        c.run(LaggedStart(*[Create(t) for t in qticks], lag_ratio=0.2), FadeIn(qlabs), rt=1.2)
        c.until("The forest can only")
        c.run(FadeIn(bottom, shift=UP * 0.1), rt=0.8)
        c.pad()


# ── B70: dark takeaway ────────────────────────────────────────────────────────
class B70_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B70", bg=DARK)
        head = header("TAKEAWAY", "Different is not the same as wrong", dark=True)
        cx, cy = -3.4, -0.55
        c1 = Circle(radius=1.35, color=ON_DARK, stroke_width=5).move_to([cx - 0.9, cy, 0])
        c2 = Circle(radius=1.35, color=ACCENT, stroke_width=5).move_to([cx + 0.9, cy, 0])
        l1 = T("different", 30, ON_DARK, SERIF).move_to([cx - 1.3, cy, 0])
        l2 = T("wrong", 30, ON_DARK, SERIF).move_to([cx + 1.3, cy, 0])
        rx, mw = 0.55, 5.65
        lines = [("finds what looks different,", ON_DARK, 1.15), ("fast, without labels", ON_DARK, 0.7),
                 ("flags rare, honest trades", MUTED_DARK, 0.0), ("misses odd trades", MUTED_DARK, -0.45),
                 ("that look ordinary", MUTED_DARK, -0.9)]
        txt = [fit(T(s_, 32, col), mw).move_to([rx, y, 0], aligned_edge=LEFT) for s_, col, y in lines]
        txt.append(fit(T("a person still checks the list", 32, ON_DARK, SANS, "BOLD"), mw).move_to(
            [rx, -1.65, 0], aligned_edge=LEFT))
        ref = T("Read more: Liu, Ting & Zhou, Isolation Forest, IEEE ICDM 2008", 26, MUTED_DARK)
        fit(ref, 12.4).move_to([-6.25, -2.95, 0], aligned_edge=LEFT)
        gh = Rectangle(width=mw + 0.2, height=3.3, stroke_color=GHOST_DARK, stroke_width=2).move_to(
            [rx + mw / 2, -0.25, 0])
        self.add(head, gh)
        c.run(Create(c1), Create(c2), FadeIn(l1), FadeIn(l2), rt=0.9)
        c.until("finds trades")
        c.run(FadeIn(txt[0]), FadeIn(txt[1]), rt=0.7)
        c.until("different isn't")
        c.run(c1.animate.shift(LEFT * 0.35), l1.animate.shift(LEFT * 0.35),
              c2.animate.shift(RIGHT * 0.35), l2.animate.shift(RIGHT * 0.35), rt=1.0)
        c.until("It flags rare")
        c.run(FadeIn(txt[2]), rt=0.6)
        c.until("and it misses")
        c.run(FadeIn(txt[3]), FadeIn(txt[4]), rt=0.6)
        c.until("A person")
        c.run(FadeIn(txt[5], shift=UP * 0.1), FadeOut(gh), rt=0.6)
        c.until("The method comes from")
        c.run(FadeIn(ref), rt=0.6)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = T("Catching the Odd Trade", 66, INK, SERIF).move_to([0, 2.5, 0])
        lg = logo(1.3)
        handle = T("@HumanitariansAI", 48, INK, SERIF)
        Group(lg, handle).arrange(RIGHT, buff=0.45).move_to([0, 0.95, 0])
        pill_t = T("SUBSCRIBE", 32, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.36, width=pill_t.width + 1.0, height=0.78,
                                fill_color=ACCENT, fill_opacity=1, stroke_width=0)
        pill_g = VGroup(pill, pill_t).move_to([0, -0.4, 0])
        pill_t.move_to(pill.get_center())
        cr = VGroup(
            T("Boopesh M. · Humanitarians AI Fellow · Brutalist team", 28, INK),
            T("Narration: AI voice (Kokoro am_onyx)", 26, MUTED),
            T("Data: 2,000 synthetic trades (code/isolation_forest.py)", 26, MUTED),
            T("Backfill for 22–28 Nov 2026, made on 7 Dec 2026", 26, MUTED),
        ).arrange(DOWN, buff=0.16).move_to([0, -2.3, 0])
        self.add(title)
        c.run(FadeIn(lg, shift=UP * 0.2), FadeIn(handle), rt=0.7)
        c.run(FadeIn(cr), rt=0.5)
        c.until("Subscribe")
        c.run(FadeIn(pill_g, scale=1.15), rt=0.5)
        c.run(pill_g.animate.scale(0.94), rt=0.2)
        c.run(pill_g.animate.scale(1 / 0.94), rt=0.2)
        c.pad()
