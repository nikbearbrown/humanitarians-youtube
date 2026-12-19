"""short/scenes.py -- native 9:16 Manim beats for the Short (2160x3840) of "Five Papers, One Lesson".

Its own layouts (not a crop of the landscape film). Frame 4.5 x 8 units; content kept
between y = 3.3 and y = -2.5, in a band x = -1.95 ... 1.65. Every number comes from
../code/results.json (code/series_summary.py); beat length and cues come from
short/beat_sheet.json (measured audio once it exists, the word-count estimate before).
Text is built 4x large and scaled down, colour set after construction, lines kept short.
"""
import json
import os
from pathlib import Path

import numpy as np
from manim import *

config.frame_width = 4.5
config.frame_height = 8.0

_CANDIDATES = [Path(__file__).resolve().parent, Path.cwd(),
               Path(os.environ.get("FOLDER_REEL", "/nonexistent")) / "short",
               Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-13-five-papers-one-lesson/short")]
SHORT = next(p for p in _CANDIDATES if (p / "beat_sheet.json").is_file()
             and (p.parent / "code" / "results.json").is_file())
RES = json.loads((SHORT.parent / "code" / "results.json").read_text())
SHEET = json.loads((SHORT / "beat_sheet.json").read_text())
BEATS = {b["beat_id"]: b for b in SHEET["beats"]}
P, SER, LES = RES["papers"], RES["series"], RES["lesson"]
KEYS = ["hedging", "fraud", "backtest", "credit", "execution"]
ASSETS = SHORT / "assets"

BG = "#FAF9F5"
INK = "#2B2A26"
MUTED = "#6F6A5E"
PANEL = "#EEEADF"
DARK = "#2B2A26"
ON_DARK = "#F5F1E8"
SOFT_ON_DARK = "#C9C1B2"
ACCENT = "#A64B2A"
TEAL = "#1F4E5F"
GHOST = "#A39A88"
GHOST_DARK = "#5E544C"
SERIF, SANS, MONO = "EB Garamond", "Inter", "JetBrains Mono"
config.background_color = BG

LEFT_X, RIGHT_X = -1.95, 1.65          # content band, centred near x = -0.15
CX, BAND = (LEFT_X + RIGHT_X) / 2, RIGHT_X - LEFT_X
TOPIC = {"hedging": "Deep hedging", "fraud": "Card fraud", "backtest": "Backtests",
         "credit": "Credit", "execution": "Big orders"}
LABEL = {"hedging": "less in fees", "fraud": "accurate, caught no fraud",
         "backtest": "best rule, on new data", "credit": "top reasons shared",
         "execution": "lower bad-day cost"}
CUE = {"hedging": "A learned hedge", "fraud": "A fraud model", "backtest": "The best backtest",
       "credit": "Two equally good", "execution": "And a learned seller"}
SOURCE = {"hedging": "Buehler et al.", "fraud": "Dal Pozzolo et al.", "backtest": "Bailey et al.",
          "credit": "Regulation B", "execution": "Almgren & Chriss"}


def T(text, size=40, color=INK, font=SANS, weight="NORMAL"):
    """Portrait text: built 4x large and scaled 1/4 (effective size = size * 0.72)."""
    t = Text(text, font=font, font_size=size * 0.72 * 4, weight=weight).scale(1 / 4)
    return t.set_color(color)


def fit_w(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


def at_left(mob, x=LEFT_X):
    return mob.align_to(np.array([x, 0, 0]), LEFT)


def at_right(mob, x=RIGHT_X):
    return mob.align_to(np.array([x, 0, 0]), RIGHT)


def tick(size=0.22, color=TEAL, sw=6):
    return VMobject(stroke_color=color, stroke_width=sw).set_points_as_corners(
        [[-0.5 * size, 0.0, 0], [-0.12 * size, -0.4 * size, 0], [0.55 * size, 0.45 * size, 0]])


def card(w, h, fill=PANEL, r=0.14):
    return RoundedRectangle(width=w, height=h, corner_radius=r, fill_color=fill,
                            fill_opacity=1, stroke_width=0, stroke_opacity=0)


def ghost(w, h, color=GHOST, r=0.14, sw=2.5):
    return RoundedRectangle(width=w, height=h, corner_radius=r, stroke_color=color,
                            stroke_width=sw, fill_opacity=0)


def header(kicker, headline, on_dark=False):
    k = fit_w(T(kicker, 34, SOFT_ON_DARK if on_dark else MUTED, MONO), BAND)
    h = fit_w(T(headline, 62, ON_DARK if on_dark else INK, SERIF), BAND)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    at_left(g).align_to(np.array([0, 3.3, 0]), UP)
    return g


class Clock:
    def __init__(self, scene, bid, bg=BG):
        self.s, self.bid = scene, bid
        b = BEATS[bid]
        self.T = float(b.get("actual_duration_s") or b["estimated_duration_s"])
        self.text = b["narration_text"]
        self.t = 0.0
        scene.camera.background_color = bg

    def cue(self, phrase, offset=0.0):
        i = self.text.find(phrase)
        if i < 0:
            raise KeyError(f"{self.bid}: cue phrase not in narration: {phrase!r}")
        return max(0.0, min(self.T - 0.5, self.T * i / len(self.text) + offset))

    def at(self, t):
        if t - self.t >= 1 / 24:
            self.s.wait(t - self.t)
            self.t = t

    def play(self, *anims, rt=0.8):
        self.s.play(*anims, run_time=rt)
        self.t += rt

    def end(self):
        rem = self.T - self.t
        if rem >= 1 / 24:
            self.s.wait(rem)
        self.t = self.T


class B10_Numbers(Scene):
    def construct(self):
        c = Clock(self, "B10")
        hd = header("ONE NUMBER EACH", f"{SER['n_papers']} replications")
        ys = [1.72, 0.79, -0.14, -1.07, -2.0]
        rows = []
        for k, y in zip(KEYS, ys):
            g = ghost(BAND + 0.08, 0.84).move_to([CX, y, 0])
            f = card(BAND + 0.08, 0.84).move_to([CX, y, 0])
            # line 1: topic (left) + big number (right); line 2: the label across the row
            num = T(P[k]["headline"]["show"], 60, TEAL, SERIF)
            at_right(num.move_to([0, y + 0.13, 0]), RIGHT_X - 0.06)
            top = T(TOPIC[k], 36, INK, SANS, "BOLD")
            fit_w(top, BAND - num.width - 0.25)   # was an assert; Gate A's stub measures text differently
            at_left(top.move_to([0, y + 0.13, 0]), LEFT_X + 0.08)
            lab = T(LABEL[k], 28, MUTED)
            fit_w(lab, BAND - 0.15)   # was an assert (see above)
            at_left(lab.move_to([0, y - 0.25, 0]), LEFT_X + 0.08)
            txt = VGroup(top, lab)
            rows.append((k, g, f, txt, num))
        self.add(*[r[1] for r in rows])
        c.play(FadeIn(hd, shift=0.1 * DOWN), *[FadeIn(r[3][0]) for r in rows], rt=0.8)
        for k, g, f, txt, num in rows:
            c.at(c.cue(CUE[k], -0.15))
            c.play(FadeIn(f), FadeIn(num, scale=0.85), FadeIn(txt[1]), rt=0.5)
            self.bring_to_front(txt, num)
        c.end()


class B20_Lesson(Scene):
    def construct(self):
        c = Clock(self, "B20", bg=DARK)
        hd = header("THE SHARED LESSON", "One lesson", on_dark=True)
        st = VGroup(T("Financial data are", 50, ON_DARK, SERIF), T("noisy and scarce.", 50, ON_DARK, SERIF))
        st.arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        fit_w(st, BAND)
        at_left(st).align_to(np.array([0, 2.05, 0]), UP)
        say = {"hold data out": "Hold data out", "count your trials": "Count your trials",
               "judge by cost and risk": "Judge cost and risk", "explain each decision": "Explain each decision"}
        cue = {"hold data out": "hold data out", "count your trials": "count your trials",
               "judge by cost and risk": "judge by cost", "explain each decision": "and be able"}
        ys = [0.45, -0.35, -1.15, -1.95]
        rows = []
        for hb, y in zip(LES["habits"], ys):
            g = ghost(BAND + 0.08, 0.66, color=GHOST_DARK, sw=2).move_to([CX, y, 0])
            box = Square(0.28, stroke_color=GHOST_DARK, stroke_width=4).move_to([LEFT_X + 0.22, y, 0])
            tk = tick(0.26, ON_DARK, 7).move_to([LEFT_X + 0.24, y + 0.01, 0])
            lab = T(say[hb["habit"]], 36, ON_DARK)
            fit_w(lab, BAND - 0.6)
            at_left(lab.move_to([0, y, 0]), LEFT_X + 0.52)
            rows.append((hb["habit"], g, box, tk, lab))
        self.add(*[r[1] for r in rows], *[r[2] for r in rows])
        c.play(FadeIn(hd, shift=0.1 * DOWN), rt=0.7)
        c.at(c.cue("Financial data", -0.2))
        c.play(FadeIn(st, shift=0.08 * UP), rt=0.6)
        for hb, g, box, tk, lab in rows:
            c.at(c.cue(cue[hb], -0.15))
            c.play(Create(tk), FadeIn(lab, shift=0.06 * RIGHT), rt=0.45)
        c.end()


class B30_Next(Scene):
    def construct(self):
        c = Clock(self, "B30")
        n_read = SER["main_sources_read_directly"]
        hd = header("SOURCES · AND NEXT", f"{n_read} of {SER['n_papers']} read directly")
        g1 = ghost(BAND + 0.08, 2.45).move_to([CX, 0.83, 0])
        f1 = card(BAND + 0.08, 2.45).move_to([CX, 0.83, 0])
        rows = []
        names = [T(SOURCE[k], 32, INK) for k in KEYS]
        shrink = min(1.0, 2.1 / max(n.width for n in names))     # one shared scale for all five
        for i, k in enumerate(KEYS):
            y = 1.73 - i * 0.45
            ok = P[k]["source"]["read"]
            name = names[i].scale(shrink)
            at_left(name.move_to([0, y, 0]), LEFT_X + 0.12)
            st = T("read" if ok else "not read", 32, TEAL if ok else ACCENT, SANS, "BOLD")
            at_right(st.move_to([0, y, 0]), RIGHT_X - 0.05)
            rows.append((ok, name, st))
        g2 = ghost(BAND + 0.08, 1.95).move_to([CX, -1.5, 0])
        f2 = card(BAND + 0.08, 1.95).move_to([CX, -1.5, 0])
        k2 = T("THIS WEEK'S PAPER", 30, MUTED, MONO)
        cite = VGroup(T("DeMiguel, Garlappi", 40, INK, SERIF), T("& Uppal (2009)", 40, INK, SERIF)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.04)
        topic = T("1/N portfolios", 46, TEAL, SERIF)
        body2 = VGroup(k2, cite, topic).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        fit_w(body2, BAND - 0.3)
        at_left(body2.move_to([0, -1.5, 0]), LEFT_X + 0.12)
        self.add(g1, g2)
        c.play(FadeIn(hd, shift=0.1 * DOWN), FadeIn(f1), *[FadeIn(r[1]) for r in rows], rt=0.8)
        c.play(LaggedStart(*[FadeIn(r[2]) for r in rows], lag_ratio=0.15), rt=1.0)
        c.at(c.cue("Regulation B", -0.2))
        c.play(*[Indicate(r[2], color=TEAL, scale_factor=1.15) for r in rows if r[0]], rt=0.8)
        c.at(c.cue("Next up", -0.2))
        c.play(FadeIn(f2), FadeIn(k2), FadeIn(cite), rt=0.6)
        self.bring_to_front(body2)
        c.at(c.cue("on one-over-N", -0.2))
        c.play(FadeIn(topic, shift=0.06 * UP), rt=0.5)
        c.end()


class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("Five Papers,", 60, INK, SERIF), T("One Lesson", 60, INK, SERIF)).arrange(DOWN, buff=0.06)
        fit_w(title, BAND).move_to([CX, 2.75, 0])
        pill_t = T("SUBSCRIBE", 44, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(width=pill_t.width + 0.6, height=0.58, corner_radius=0.29,
                                fill_color=ACCENT, fill_opacity=1, stroke_width=0, stroke_opacity=0)
        pill_t.move_to(pill)
        sub = VGroup(pill, pill_t).move_to([CX, 1.62, 0])
        logo = ImageMobject(str(ASSETS / "hai-logo-1-ink.png")).scale_to_fit_height(0.62).move_to([CX, 0.82, 0])
        handle = fit_w(T("@HumanitariansAI", 42, INK, SANS, "BOLD"), BAND).move_to([CX, 0.17, 0])
        credit = VGroup(*[T(x, 34, INK) for x in ("Boopesh M.", "Humanitarians AI Fellow", "Brutalist team")])
        credit.arrange(DOWN, buff=0.07)
        fit_w(credit, BAND).move_to([CX, -0.66, 0])
        small = VGroup(*[T(x, 32, MUTED) for x in ("Narration: AI voice", "(Kokoro am_onyx)",
                                                     "Data: five earlier", "videos' results files")])
        small.arrange(DOWN, buff=0.06)
        fit_w(small, BAND).move_to([CX, -1.93, 0])
        c.play(FadeIn(title, shift=0.1 * DOWN), FadeIn(logo), FadeIn(handle), rt=0.7)
        c.play(FadeIn(sub, scale=0.9), FadeIn(credit), FadeIn(small), rt=0.7)
        c.at(c.cue("please subscribe", -0.3))
        c.play(sub.animate.scale(1.08), rt=0.35)
        c.play(sub.animate.scale(1 / 1.08), rt=0.35)
        c.end()
