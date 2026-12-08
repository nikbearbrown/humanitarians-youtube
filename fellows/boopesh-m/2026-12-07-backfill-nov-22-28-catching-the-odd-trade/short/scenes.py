"""short/scenes.py -- native 9:16 Manim scenes for "Catching the Odd Trade" (Short).
Backfill for the week of 22-28 Nov 2026, made on 7 Dec 2026.

Its own layout, never a crop of the 16:9: frame 4.5 x 8 units, content between y = 3.3 and
y = -2.5, x between -1.9 and 1.7. Same house look and the same receipts: every number is
read at render time from ../code/results.json (numpy + scikit-learn, seed-locked, run twice
-> identical). The trades are SYNTHETIC. Timing from this folder's beat_sheet.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

config.frame_width = 4.5
config.frame_height = 8.0

_SHORT = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/"
              "2026-12-07-backfill-nov-22-28-catching-the-odd-trade/short")
HERE = Path(__file__).resolve().parent
if not (HERE / "beat_sheet.json").is_file() or not (HERE.parent / "code" / "results.json").is_file():
    HERE = _SHORT                                         # Gate A/W run an isolated copy

RES = json.loads((HERE.parent / "code" / "results.json").read_text())
PAR, TOP, DEMO, PTS = RES["params"], RES["top_k"], RES["demo"], RES["points"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
LX, RX = -1.9, 1.7
CX = (LX + RX) / 2
PLANTED = ("off_price", "huge_off", "tiny_off", "quiet")


def T(s, size=40, color=INK, font=SANS, weight="NORMAL"):
    """Create large, then scale down (portrait type stays crisp at 2160 x 3840); colour after."""
    return Text(s, font=font, font_size=size * 0.72 * 4, weight=weight).scale(1 / 4).set_color(color)


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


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
        assert self.t <= self.DUR - 0.1, f"{self.bid}: animations end at {self.t:.2f}s > beat {self.DUR:.2f}s"
        self.s.wait(max(0.1, self.DUR - self.t))


def header(kicker, title, dark=False):
    k = T(kicker, 30, MUTED_DARK if dark else MUTED, MONO, "BOLD")
    h = T(title, 46, ON_DARK if dark else INK, SERIF)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    g.move_to([LX, 3.3, 0], aligned_edge=UL)
    return g


def card(w, h, color=PANEL):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, fill_color=color,
                            fill_opacity=1, stroke_width=0)


def tag(text="SYNTHETIC TRADES"):
    t = T(text, 28, ACCENT, MONO, "BOLD")
    box = card(t.width + 0.3, t.height + 0.2)
    t.move_to(box.get_center())
    return VGroup(box, t)


# ── B20: random cuts, one tree ────────────────────────────────────────────────
class B20_Cuts(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("2,000 TRADES", "Cut until it's alone")
        tg = tag().move_to([LX, 2.12, 0], aligned_edge=LEFT)
        b = DEMO["sample_bounds"]
        lo = np.array([b[0], b[1]]); hi = np.array([b[2], b[3]])
        pad_ = np.array([0.07, 0.14]) * (hi - lo)          # keep the edge trades off the frame line
        vlo, vhi = lo - pad_, hi + pad_
        rng = np.random.default_rng(7)

        def panel(top, which, label, col):
            w, h = RX - LX, 1.55
            px0, py0 = LX, top - 0.42 - h
            fr = Rectangle(width=w, height=h, stroke_color=GHOST, stroke_width=2).move_to([CX, py0 + h / 2, 0])

            def M(x, y):
                return np.array([px0 + (x - vlo[0]) / (vhi[0] - vlo[0]) * w, py0 + (y - vlo[1]) / (vhi[1] - vlo[1]) * h, 0.0])
            dots = VGroup()
            for p in PTS:
                x, y = p["size_log10"], p["gap_pct"]
                if lo[0] <= x <= hi[0] and lo[1] <= y <= hi[1] and rng.random() < 0.16:
                    dots.add(Dot(M(x, y), radius=0.02, color=TEAL, fill_opacity=0.45))
            tgt = DEMO[which]["trade"]
            star = VGroup(Dot(M(*tgt), radius=0.06, color=col),
                          Circle(radius=0.11, color=col, stroke_width=3).move_to(M(*tgt)))
            lines, boxes = [], []
            blo, bhi = lo.copy(), hi.copy()
            for cut in DEMO[which]["cuts"]:
                q, at = cut["feature"], cut["at"]
                ln = (Line(M(at, blo[1]), M(at, bhi[1]), color=INK, stroke_width=2.5) if q == 0
                      else Line(M(blo[0], at), M(bhi[0], at), color=INK, stroke_width=2.5))
                bx = cut["box"]
                blo, bhi = np.array([bx[0], bx[2]]), np.array([bx[1], bx[3]])
                a, z = M(*blo), M(*bhi)
                boxes.append(Rectangle(width=max(z[0] - a[0], 0.015), height=max(z[1] - a[1], 0.015),
                                       stroke_color=ACCENT, stroke_width=3).move_to((a + z) / 2))
                lines.append(ln)
            lab = T(label, 36, INK, SERIF).move_to([LX, top - 0.18, 0], aligned_edge=LEFT)
            return fr, dots, star, lines, boxes, lab, top - 0.18

        A = panel(1.62, "odd", "planted trade", ACCENT)
        B = panel(-0.6, "normal", "everyday trade", INK)

        def counter(n, y):
            return T(f"{n} cuts", 36, ACCENT if n < 10 else INK, SANS, "BOLD").move_to([RX, y, 0], aligned_edge=RIGHT)

        self.add(head, tg, A[0], B[0], A[5], B[5])
        c.until("synthetic trades")
        c.run(FadeIn(A[1]), FadeIn(B[1]), FadeIn(A[2]), FadeIn(B[2]), rt=0.7)
        c.until("Then I cut")
        cnt = counter(1, A[6])
        c.run(Create(A[3][0]), FadeIn(A[4][0]), FadeIn(cnt), rt=0.6)
        for i in range(1, len(A[3])):
            c.run(Create(A[3][i]), ReplacementTransform(A[4][i - 1], A[4][i]), rt=0.35)
            cnt.become(counter(i + 1, A[6]))
        c.until("A trade from the middle")
        cnt2 = counter(1, B[6])
        c.run(Create(B[3][0]), FadeIn(B[4][0]), FadeIn(cnt2), rt=0.25)
        for i in range(1, len(B[3])):
            c.run(Create(B[3][i]), ReplacementTransform(B[4][i - 1], B[4][i]), rt=0.1)
            cnt2.become(counter(i + 1, B[6]))
        c.pad()


# ── B30: what it catches ──────────────────────────────────────────────────────
class B30_Flag(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("100 RANDOM TREES", "Flag the shortest")
        ranked = sorted(PTS, key=lambda p: p["rank"])
        size, gap = 0.28, 0.06

        def sq(p):
            g = p["group"]
            if g in PLANTED:
                return Square(size, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
            if g == "block":
                return Square(size, fill_color=GHOST, fill_opacity=1, stroke_width=0)
            return Square(size, stroke_color=INK, stroke_width=2.5, fill_opacity=0)

        def grid(k, y_top):
            items = VGroup(*[sq(p).move_to([LX + size / 2 + (i % 10) * (size + gap), y_top - (i // 10) * (size + gap), 0])
                             for i, p in enumerate(ranked[:k])])
            gh = VGroup(*[Square(size, stroke_color=GHOST, stroke_width=1.2).move_to(
                [LX + size / 2 + (i % 10) * (size + gap), y_top - (i // 10) * (size + gap), 0]) for i in range(k)])
            return items, gh

        leg1 = VGroup(
            VGroup(Square(0.22, fill_color=ACCENT, fill_opacity=1, stroke_width=0), T("planted", 28, INK)).arrange(RIGHT, buff=0.1),
            VGroup(Square(0.22, fill_color=GHOST, fill_opacity=1, stroke_width=0), T("block trade", 28, INK)).arrange(RIGHT, buff=0.1),
        ).arrange(RIGHT, buff=0.3).move_to([LX, 2.25, 0], aligned_edge=LEFT)
        leg2 = VGroup(Square(0.22, stroke_color=INK, stroke_width=2.5), T("everyday trade", 28, INK)).arrange(
            RIGHT, buff=0.1).move_to([LX, 1.93, 0], aligned_edge=LEFT)
        leg = VGroup(leg1, leg2)
        t20, t40 = TOP["20"], TOP["40"]
        l1 = T("Flag 20", 40, INK, SERIF).move_to([LX, 1.5, 0], aligned_edge=LEFT)
        g1, gh1 = grid(20, 1.06)
        n1 = T(f"{t20['caught']} planted · {t20['false_alarms']} false", 30, INK).move_to([LX, 0.32, 0], aligned_edge=LEFT)
        l2 = T("Flag 40", 40, INK, SERIF).move_to([LX, -0.12, 0], aligned_edge=LEFT)
        g2, gh2 = grid(40, -0.56)
        n2 = T(f"all {t40['caught_loud']} off-cloud caught", 30, ACCENT, SANS, "BOLD").move_to([LX, -2.0, 0], aligned_edge=LEFT)
        n3 = T(f"{t40['false_alarms']} false alarms", 30, INK).move_to([LX, -2.38, 0], aligned_edge=LEFT)
        self.add(head, leg, l1, l2, gh1, gh2)
        c.until("Flag the twenty")
        c.run(LaggedStart(*[FadeIn(s, scale=0.6) for s in g1], lag_ratio=0.06), rt=1.1)
        c.run(FadeIn(n1), rt=0.4)
        c.until("Flag forty")
        c.run(LaggedStart(*[FadeIn(s, scale=0.6) for s in g2], lag_ratio=0.04), rt=1.4)
        c.run(FadeIn(n2), FadeIn(n3), rt=0.5)
        c.pad()


# ── B40: dark takeaway ────────────────────────────────────────────────────────
class B40_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B40", bg=DARK)
        head = header("TAKEAWAY", "Different isn't wrong", dark=True)
        cy = 1.25
        c1 = Circle(radius=0.8, color=ON_DARK, stroke_width=4).move_to([CX - 0.55, cy, 0])
        c2 = Circle(radius=0.8, color=ACCENT, stroke_width=4).move_to([CX + 0.55, cy, 0])
        l1 = T("different", 30, ON_DARK, SANS).move_to([CX - 0.84, cy, 0])
        l2 = T("wrong", 30, ON_DARK, SANS).move_to([CX + 0.84, cy, 0])
        blk = TOP["40"]["false_alarms_block"]
        rows = [(f"{blk} false alarms", ON_DARK, -0.15), ("are honest blocks", MUTED_DARK, -0.55),
                (f"{PAR['n_quiet']} quiet ones", ON_DARK, -1.1), ("rank far down", MUTED_DARK, -1.5),
                ("a person still", ON_DARK, -2.05), ("checks the list", ON_DARK, -2.45)]
        txt = [T(s, 34, col, SANS, "BOLD" if i >= 4 else "NORMAL").move_to([LX + 0.18, y, 0], aligned_edge=LEFT)
               for i, (s, col, y) in enumerate(rows)]
        gh = Rectangle(width=RX - LX, height=2.85, stroke_color=GHOST_DARK, stroke_width=2).move_to([CX, -1.3, 0])
        self.add(head, gh)
        c.run(Create(c1), Create(c2), FadeIn(l1), FadeIn(l2), rt=0.7)
        c.until("honest block")
        c.run(FadeIn(txt[0]), FadeIn(txt[1]), rt=0.6)
        c.until("look ordinary")
        c.run(FadeIn(txt[2]), FadeIn(txt[3]), rt=0.6)
        c.until("Different isn't")
        c.run(c1.animate.shift(LEFT * 0.25), l1.animate.shift(LEFT * 0.25),
              c2.animate.shift(RIGHT * 0.25), l2.animate.shift(RIGHT * 0.25), rt=0.8)
        c.until("a person")
        c.run(FadeIn(txt[4]), FadeIn(txt[5]), FadeOut(gh), rt=0.6)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("Catching the", 56, INK, SERIF), T("Odd Trade", 56, INK, SERIF)).arrange(
            DOWN, buff=0.08).move_to([CX, 2.8, 0])
        lg = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(0.72)
        handle = T("@HumanitariansAI", 40, INK, SERIF)
        Group(lg, handle).arrange(DOWN, buff=0.14).move_to([CX, 1.35, 0])
        pt = T("SUBSCRIBE", 40, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.28, width=pt.width + 0.7, height=0.6, fill_color=TEAL,
                                fill_opacity=1, stroke_width=0)   # teal: cream-on-accent glyph edges read as #D97757 to GATE T
        pg = VGroup(pill, pt).move_to([CX, 0.3, 0])
        pt.move_to(pill.get_center())
        cr = VGroup(fit(T("Boopesh M., Brutalist team", 30, INK), 3.4), T("Humanitarians AI Fellow", 28, MUTED),
                    T("AI voice: Kokoro am_onyx", 28, MUTED), T("Data: synthetic trades", 28, MUTED),
                    T("Backfill for 22–28 Nov,", 28, MUTED), T("made on 7 Dec 2026", 28, MUTED)
                    ).arrange(DOWN, buff=0.08).move_to([CX, -1.35, 0])
        self.add(title)
        c.run(FadeIn(lg, shift=UP * 0.15), FadeIn(handle), FadeIn(cr), rt=0.6)
        c.until("Subscribe")
        c.run(FadeIn(pg, scale=1.12), rt=0.4)
        c.pad()
