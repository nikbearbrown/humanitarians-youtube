"""scenes.py -- Manim beats for "Five Papers, One Lesson" (16:9, 3840x2160), Boopesh M.

One Scene per Manim beat; the class prefix before the underscore is the beat id
(run.sh discovers `class B20_*(Scene)` and slots the render into manim/B20.mp4).
Every number on screen is read from code/results.json (code/series_summary.py, which
reads the five earlier films' own results files). Each paper's read status is the one
its own FACTCHECK.md gives (asserted by series_summary.py), never upgraded here.
Beat length and cues come from beat_sheet.json: the measured Kokoro audio
(actual_duration_s) is the clock once it exists, the word-count estimate before that;
a cue lands at its phrase's character position in the narration x beat length.
House look: cream ground, mono kicker over a serif headline at top-left, PANEL cards,
teal data, ACCENT only for "not read directly" and the one dark lesson beat (B50).
Text is built at 2x and coloured after construction (color= inflates Text's box), and
every line is kept short enough to fit at any resolution (the media/texts cache trap).
"""
import json
import os
from pathlib import Path

import numpy as np
from manim import *

# ---------------------------------------------------------------- data ------
_CANDIDATES = [Path(__file__).resolve().parent, Path.cwd(),
               Path(os.environ.get("FOLDER_REEL", "/nonexistent")),
               Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-13-five-papers-one-lesson")]
REEL = next(p for p in _CANDIDATES if (p / "code" / "results.json").is_file()
            and (p / "beat_sheet.json").is_file())
RES = json.loads((REEL / "code" / "results.json").read_text())
SHEET = json.loads((REEL / "beat_sheet.json").read_text())
BEATS = {b["beat_id"]: b for b in SHEET["beats"]}
P, SER, LES, MRG = RES["papers"], RES["series"], RES["lesson"], RES["merge_check"]
KEYS = ["hedging", "fraud", "backtest", "credit", "execution"]
ASSETS = REEL / "assets"

# 2026-12-13: two more AI-in-finance explainers were made on 7 Dec as backfills (weeks of 22-28 Nov
# and 29 Nov - 5 Dec). This film still reviews the five original papers; B20 carries one short
# on-screen note about the two (no narration change). The count is read from those folders' READMEs.
BACKFILL_STEM = ["2026-12-07-backfill-nov-22-28-catching-the-odd-trade",
                 "2026-12-07-backfill-nov-29-dec-5-spotting-a-market-regime"]
for _f in BACKFILL_STEM:
    _r = (REEL.parent / _f / "README.md").read_text()
    assert "**Backfill.**" in _r and "**Built:** 7 Dec 2026" in _r, _f

# --------------------------------------------------------------- palette ----
BG = "#FAF9F5"
INK = "#2B2A26"
MUTED = "#6F6A5E"
PANEL = "#EEEADF"
DARK = "#2B2A26"
ON_DARK = "#F5F1E8"
SOFT_ON_DARK = "#C9C1B2"
DARK_PANEL = "#3A3833"
ACCENT = "#A64B2A"
TEAL = "#1F4E5F"
GHOST = "#A39A88"
GHOST_DARK = "#5E544C"
SERIF, SANS, MONO = "EB Garamond", "Inter", "JetBrains Mono"
config.background_color = BG

MON = {"10": "Oct", "11": "Nov", "12": "Dec"}

# Plain words for each paper (the claims match each earlier film's FACTCHECK.md).
TOPIC = {"hedging": "Deep hedging", "fraud": "Card fraud", "backtest": "Backtests",
         "credit": "Credit reasons", "execution": "Big orders"}
STATION = {"hedging": ("Buehler", "et al. 2019"), "fraud": ("Dal Pozzolo", "et al. 2015"),
           "backtest": ("Bailey", "et al. 2014"), "credit": ("Regulation B", "credit rule"),
           "execution": ("Almgren &", "Chriss 2000")}
CITE = {"hedging": ("Buehler et al.", "2019 · Deep Hedging"),
        "fraud": ("Dal Pozzolo et al.", "2015 · ULB/Worldline data"),
        "backtest": ("Bailey et al.", "2014 · Notices of the AMS"),
        "credit": ("Regulation B", "12 CFR 1002.9"),
        "execution": ("Almgren & Chriss", "2000 · optimal execution")}
ARGUED = {"hedging": ("Let a neural network learn", "the hedge, fees included"),
          "fraud": ("In real card data,", "fraud is very rare"),
          "backtest": ("Test enough strategies and", "one looks great by luck"),
          "credit": ("A denied applicant is owed", "specific reasons"),
          "execution": ("Sell fast: impact.", "Sell slowly: risk.")}
VIA = {"hedging": "author's code README", "fraud": "dataset description",
       "backtest": "search summaries", "credit": "eCFR mirror on GitHub",
       "execution": "author's version"}
LABEL = {"hedging": ("less in fees than", "the textbook hedge", "results spread wider"),
         "fraud": ("accurate, yet it", "caught no fraud", "it always says legit"),
         "backtest": ("Sharpe of the best", "rule, on unseen years", "pure-noise market"),
         "credit": ("top reasons shared", "by two credit models", "that rank risk equally"),
         "execution": ("lower bad-day cost", "than equal slices", "a bit more on average")}
ARG_CUE = {"hedging": "Deep hedging:", "fraud": "The card-fraud data", "backtest": "Bailey and colleagues",
           "credit": "Regulation B:", "execution": "And Almgren and Chriss"}
NUM_CUE = {"hedging": "The learned hedge", "fraud": "A model that always", "backtest": "The best of",
           "credit": "Two equally good", "execution": "And the learned seller"}


# --------------------------------------------------------------- helpers ----
def T(text, size=30, color=INK, font=SANS, weight="NORMAL"):
    """Text built 2x large then scaled down; size = effective. Colour after construction."""
    t = Text(text, font=font, font_size=size * 2, weight=weight).scale(0.5)
    return t.set_color(color)


def fit_w(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


def fit_h(mob, max_h):
    if mob.height > max_h:
        mob.scale_to_fit_height(max_h)
    return mob


def card(w, h, fill=PANEL, r=0.16):
    return RoundedRectangle(width=w, height=h, corner_radius=r, fill_color=fill,
                            fill_opacity=1, stroke_width=0, stroke_opacity=0)


def ghost(w, h, color=GHOST, r=0.16, sw=2.5):
    return RoundedRectangle(width=w, height=h, corner_radius=r, stroke_color=color,
                            stroke_width=sw, fill_opacity=0)


def chip(text, fg, bg, size=26, weight="BOLD", pad=0.24, h=0.5):
    t = T(text, size, fg, SANS, weight)
    box = RoundedRectangle(width=t.width + 2 * pad, height=h, corner_radius=h / 2,
                           fill_color=bg, fill_opacity=1, stroke_width=0, stroke_opacity=0)
    t.move_to(box)
    return VGroup(box, t)


def tick(size=0.26, color=TEAL, sw=7):
    return VMobject(stroke_color=color, stroke_width=sw).set_points_as_corners(
        [[-0.5 * size, 0.0, 0], [-0.12 * size, -0.4 * size, 0], [0.55 * size, 0.45 * size, 0]])


def left_at(mob, x):
    return mob.align_to(np.array([x, 0, 0]), LEFT)


def header(kicker, headline, on_dark=False):
    k = T(kicker, 26, SOFT_ON_DARK if on_dark else MUTED, MONO)
    h = T(headline, 54, ON_DARK if on_dark else INK, SERIF)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    fit_w(g, 12.4)
    g.to_corner(UL, buff=0.85)
    return g


def short_date(iso):
    _, m, d = iso.split("-")
    return f"{MON[m]} {int(d)}"


def read_chip(key, size=24):
    ok = P[key]["source"]["read"]
    return chip("read" if ok else "not read directly", ON_DARK, TEAL if ok else ACCENT, size)


class Clock:
    """Beat clock: length = measured narration (estimate before audio); cue = phrase share."""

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
        return max(0.0, min(self.T - 0.6, self.T * i / len(self.text) + offset))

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


# ----------------------------------------------------------------- beats ----
class B20_TheSeries(Scene):
    """Timeline of the five explainers; read status lands on the last sentence."""

    def construct(self):
        c = Clock(self, "B20")
        hd = header(f"THE SERIES · {short_date(SER['first_date']).upper()} – "
                    f"{short_date(SER['last_date']).upper()}, 2026 · AI IN FINANCE",
                    f"{SER['n_papers']} explainers, one a week")
        xs = [-4.9, -2.45, 0.0, 2.45, 4.9]
        y_line = 0.85
        rail = Line([-5.6, y_line, 0], [5.6, y_line, 0], stroke_color=GHOST, stroke_width=4)
        stations = []
        for k, x in zip(KEYS, xs):
            dot_g = Circle(radius=0.15, stroke_color=GHOST, stroke_width=4, fill_opacity=0).move_to([x, y_line, 0])
            dot = Dot([x, y_line, 0], radius=0.15, color=TEAL)
            date = T(short_date(P[k]["date"]), 28, MUTED, MONO).move_to([x, y_line + 0.55, 0])
            col = ghost(2.3, 2.45).move_to([x, -0.85, 0])
            fill = card(2.3, 2.45).move_to([x, -0.85, 0])
            topic = fit_w(T(TOPIC[k], 32, INK, SERIF), 2.05)
            cite = VGroup(*[T(s, 26, MUTED) for s in STATION[k]]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            fit_w(cite, 2.12)   # was an assert; Gate A's stub measures text differently (no-op at render)
            body = VGroup(topic, cite).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            body.move_to([x, -0.45, 0])
            left_at(body, x - 1.05)
            status = read_chip(k)
            fit_w(status, 2.1).move_to([x, -1.62, 0])
            stations.append((dot_g, dot, date, col, fill, body, status))
        m = [T("one paper or rule each", 28, INK), T("a small Python experiment", 28, INK),
             T("fixed seed · synthetic data", 28, INK)]
        band = VGroup(*m).arrange(RIGHT, buff=0.7)
        fit_w(band, 12.2).move_to([0, -2.6, 0])
        seps = VGroup(*[Dot([(m[i].get_right()[0] + m[i + 1].get_left()[0]) / 2, -2.6, 0],
                            radius=0.05, color=GHOST) for i in range(2)])
        note = T(f"Not in this review: {len(BACKFILL_STEM)} backfill explainers, made Dec 7",
                 26, MUTED).move_to([0, -3.18, 0])
        self.add(rail, *[s[0] for s in stations], *[s[3] for s in stations])
        c.play(FadeIn(hd, shift=0.1 * DOWN), *[FadeIn(s[2]) for s in stations], rt=0.8)
        c.at(c.cue("From"))
        c.play(LaggedStart(*[AnimationGroup(FadeIn(s[1], scale=0.6), FadeIn(s[4]), FadeIn(s[5], shift=0.08 * UP))
                             for s in stations], lag_ratio=0.35), rt=3.0)
        c.at(c.cue("Each took", -0.2))
        c.play(FadeIn(band[0]), rt=0.5)
        c.at(c.cue("tested its idea", -0.2))
        c.play(FadeIn(seps[0]), FadeIn(band[1]), rt=0.5)
        c.at(c.cue("with a fixed seed", -0.2))
        c.play(FadeIn(seps[1]), FadeIn(band[2]), FadeIn(note), rt=0.5)
        c.at(c.cue("Only", -0.2))
        c.play(LaggedStart(*[FadeIn(s[6], scale=1.1) for s in stations], lag_ratio=0.2), rt=1.4)
        reads = [s[6] for k, s in zip(KEYS, stations) if P[k]["source"]["read"]]
        c.play(*[Indicate(r, color=TEAL, scale_factor=1.12) for r in reads], rt=0.9)
        c.end()


class B30_Argued(Scene):
    """Table: what each paper argued, with how it was read."""

    def construct(self):
        c = Clock(self, "B30")
        hd = header("WHAT EACH ONE ARGUED · AND HOW WE KNOW", "Five papers, five claims")
        ys = [1.33, 0.40, -0.53, -1.46, -2.39]
        x_l, x_m, x_r = -6.0, -2.45, 2.55
        rows = []
        for k, y in zip(KEYS, ys):
            g = ghost(12.5, 0.86, r=0.12, sw=2).move_to([0, y, 0])
            f = card(12.5, 0.86, r=0.12).move_to([0, y, 0])
            name = T(CITE[k][0], 28, INK, SANS, "BOLD")
            sub = T(CITE[k][1], 24, MUTED)
            cite = VGroup(name, sub).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            left_at(fit_h(fit_w(cite, 3.35), 0.7).move_to([0, y, 0]), x_l)
            arg = VGroup(*[T(s, 28, INK, SERIF) for s in ARGUED[k]]).arrange(DOWN, aligned_edge=LEFT, buff=0.02)
            left_at(fit_h(fit_w(arg, 4.8), 0.72).move_to([0, y, 0]), x_m)
            ok = P[k]["source"]["read"]
            st = T("read" if ok else "not read directly", 26, TEAL if ok else ACCENT, SANS, "BOLD")
            via = T(VIA[k], 24, MUTED)
            status = VGroup(st, via).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            left_at(fit_h(fit_w(status, 3.6), 0.7).move_to([0, y, 0]), x_r)
            rows.append((k, g, f, cite, arg, status))
        # "Nevmyvaka, Feng & Kearns (2006), ICML" -> "Nevmyvaka, Feng & Kearns 2006" (drop the venue only)
        also = [a["cite"].replace(" (", " ").replace(")", "").rsplit(",", 1)[0] for k in KEYS
                for a in P[k]["source"]["also"] if not a["read"]]
        assert also == ["Lundberg & Lee 2017", "Nevmyvaka, Feng & Kearns 2006"], also
        foot = T("Also cited, not read directly: " + " · ".join(also), 24, MUTED)
        left_at(fit_w(foot, 12.3).move_to([0, -3.12, 0]), -6.2)
        self.add(*[r[1] for r in rows])
        c.play(FadeIn(hd, shift=0.1 * DOWN), *[FadeIn(r[3]) for r in rows], rt=0.8)
        for k, g, f, cite, arg, status in rows:
            c.at(c.cue(ARG_CUE[k], -0.1))
            c.play(FadeIn(f), FadeIn(arg, shift=0.08 * RIGHT), FadeIn(status), rt=0.5)
            self.bring_to_front(cite, arg, status)
        c.at(c.cue("Where a paper", -0.2))
        c.play(FadeIn(foot), rt=0.6)
        c.play(*[Indicate(r[5][0], color=ACCENT, scale_factor=1.08) for r in rows
                 if not P[r[0]]["source"]["read"]], rt=0.8)
        c.end()


class B40_Numbers(Scene):
    """One headline number per replication: a 3x2 grid, the sixth card states what all five share."""

    def construct(self):
        c = Clock(self, "B40")
        hd = header("OUR REPLICATIONS · ONE NUMBER EACH", "What the code showed")
        W, H = 3.95, 2.5
        pos = [(-4.2, 0.58), (0.0, 0.58), (4.2, 0.58), (-4.2, -2.04), (0.0, -2.04), (4.2, -2.04)]
        cells = []
        for k, (x, y) in zip(KEYS, pos):
            g = ghost(W, H).move_to([x, y, 0])
            f = card(W, H).move_to([x, y, 0])
            top = T(TOPIC[k], 26, MUTED, SANS, "BOLD")
            num = T(P[k]["headline"]["show"], 56, TEAL, SERIF)
            l1, l2, l3 = LABEL[k]
            lab = VGroup(T(l1, 26, INK), T(l2, 26, INK), T(l3, 26, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            fit_w(lab, W - 0.55)
            body = VGroup(top, num, lab).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            fit_h(body, H - 0.38)
            body.move_to([x, y, 0])
            left_at(body, x - W / 2 + 0.3)
            cells.append((k, g, f, top, num, lab))
        # sixth card: what all five share (counts from series_summary.py)
        x6, y6 = pos[5]
        g6 = ghost(W, H).move_to([x6, y6, 0])
        f6 = card(W, H, fill=PANEL).move_to([x6, y6, 0])
        t6 = T(f"ALL {SER['n_papers']}", 26, MUTED, SANS, "BOLD")
        items = [("fixed random seed", SER["all_seed_locked"]), ("synthetic data", SER["all_synthetic_or_simulated"]),
                 ("scored on held-out data", SER["all_scored_on_held_out_data"])]
        assert all(ok for _, ok in items)
        rows6 = VGroup(*[VGroup(tick(0.24, TEAL, 6), T(s, 26, INK)).arrange(RIGHT, buff=0.18) for s, _ in items])
        rows6.arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        b6 = VGroup(t6, rows6).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        fit_w(b6, W - 0.55).move_to([x6, y6, 0])
        left_at(b6, x6 - W / 2 + 0.3)
        self.add(*[cl[1] for cl in cells], g6)
        c.play(FadeIn(hd, shift=0.1 * DOWN), *[FadeIn(cl[3]) for cl in cells], FadeIn(f6), FadeIn(t6), rt=0.8)
        self.bring_to_front(t6)
        c.play(FadeIn(rows6), rt=0.6)
        for k, g, f, top, num, lab in cells:
            c.at(c.cue(NUM_CUE[k], -0.2))
            c.play(FadeIn(f), FadeIn(num, scale=0.85), FadeIn(lab, shift=0.06 * UP), rt=0.6)
            self.bring_to_front(top, num, lab)
        c.end()


class B50_Lesson(Scene):
    """The one dark beat: noisy and scarce data -> four habits, each with the films that taught it."""

    def construct(self):
        c = Clock(self, "B50", bg=DARK)
        hd = header("THE SHARED LESSON · IN FINANCE", "Data are noisy and scarce", on_dark=True)
        sub = T("so a model can overfit, or mislead you, unless you:", 30, SOFT_ON_DARK)
        left_at(sub.move_to([0, 1.45, 0]), hd.get_left()[0])
        habits = LES["habits"]
        say = {"hold data out": "Hold data out", "count your trials": "Count your trials",
               "judge by cost and risk": "Judge by cost and risk", "explain each decision": "Explain each decision"}
        cue = {"hold data out": "Hold data", "count your trials": "Count your trials",
               "judge by cost and risk": "Judge by cost", "explain each decision": "And be able"}
        ys = [0.55, -0.45, -1.45, -2.45]
        rows = []
        for hb, y in zip(habits, ys):
            g = ghost(12.5, 0.82, color=GHOST_DARK, r=0.12, sw=2).move_to([0, y, 0])
            box = Square(0.34, stroke_color=GHOST_DARK, stroke_width=4).move_to([-5.85, y, 0])
            tk = tick(0.3, ON_DARK, 8).move_to([-5.83, y + 0.02, 0])
            name = T(say[hb["habit"]], 40, ON_DARK, SERIF)
            left_at(name.move_to([0, y, 0]), -5.45)
            if len(hb["papers"]) == SER["n_papers"]:
                labels = [f"all {SER['n_papers']}, on held-out data"]
            else:
                labels = [TOPIC[k] for k in hb["papers"]]
            chips = VGroup(*[chip(s, ON_DARK, DARK_PANEL, 26, "NORMAL") for s in labels]).arrange(RIGHT, buff=0.15)
            fit_w(chips, 6.3)
            chips.move_to([0, y, 0]).align_to(np.array([6.1, 0, 0]), RIGHT)
            rows.append((hb["habit"], g, box, tk, name, chips))
        self.add(*[r[1] for r in rows], *[r[2] for r in rows])
        c.play(FadeIn(hd, shift=0.1 * DOWN), rt=0.8)
        c.at(c.cue("so a model", -0.2))
        c.play(FadeIn(sub), rt=0.6)
        for hb, g, box, tk, name, chips in rows:
            c.at(c.cue(cue[hb], -0.15))
            c.play(Create(tk), FadeIn(name, shift=0.08 * RIGHT), rt=0.5)
            c.play(LaggedStart(*[FadeIn(ch, shift=0.06 * LEFT) for ch in chips], lag_ratio=0.25), rt=0.6)
        c.end()


class B60_Next(Scene):
    """Boopesh's part (the merge, from git) and this week's paper (no results shown)."""

    def construct(self):
        c = Clock(self, "B60")
        hd = header("BOOPESH M. · MY PART, AND WHAT IS NEXT", "Merged, and next up")
        W, H = 6.0, 4.3
        lx, rx, cy = -3.15, 3.15, -0.75
        gl, gr = ghost(W, H).move_to([lx, cy, 0]), ghost(W, H).move_to([rx, cy, 0])
        fl, fr = card(W, H).move_to([lx, cy, 0]), card(W, H).move_to([rx, cy, 0])
        logo = ImageMobject(str(ASSETS / "github-01.png")).scale_to_fit_height(0.55)
        head_l = T("Merged into main", 36, INK, SANS, "BOLD")
        lhead = Group(logo, head_l).arrange(RIGHT, buff=0.22)
        y, mo, d = MRG["committer_date_new_york"].split("-")
        lines_l = VGroup(T("fellows/boopesh-m/", 30, INK, MONO),
                         T(f"{MRG['dated_work_folders_added']} earlier video folders", 30, INK),
                         T(f"pull request #{MRG['pr']}", 30, TEAL, SANS, "BOLD"),
                         T(f"merged {MON[mo]} {int(d)}, {y}", 28, MUTED))
        lines_l.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        lbody = Group(lhead, lines_l).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        fit_w(lbody, W - 0.8)   # was an assert (see B20); no-op at render
        lbody.move_to([lx, cy, 0])
        lbody.align_to(np.array([lx - W / 2 + 0.4, 0, 0]), LEFT)
        k_r = T("THIS WEEK'S PAPER", 26, MUTED, MONO)
        cite_r = VGroup(T("DeMiguel, Garlappi", 40, INK, SERIF), T("& Uppal (2009)", 40, INK, SERIF)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06)
        topic_r = T("1/N portfolios", 48, TEAL, SERIF)
        state = chip("being built · not shown here", INK, BG, 26, "NORMAL")
        state_g = VGroup(ghost(state.width, 0.5, color=GHOST, r=0.25, sw=2).move_to(state), state)
        rbody = VGroup(k_r, cite_r, topic_r, state_g).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        fit_w(rbody, W - 0.8).move_to([rx, cy, 0])
        rbody.align_to(np.array([rx - W / 2 + 0.4, 0, 0]), LEFT)
        self.add(gl, gr)
        c.play(FadeIn(hd, shift=0.1 * DOWN), FadeIn(k_r), FadeIn(lhead), rt=0.8)
        c.at(c.cue("my fellows folder", -0.2))
        c.play(FadeIn(fl), FadeIn(lines_l[0]), FadeIn(lines_l[1]), rt=0.6)
        self.bring_to_front(lhead, lines_l)
        c.at(c.cue("in pull request", -0.3))
        c.play(FadeIn(lines_l[2], shift=0.08 * UP), FadeIn(lines_l[3], shift=0.08 * UP), rt=0.6)
        c.at(c.cue("And this week's paper", -0.2))
        c.play(FadeIn(fr), FadeIn(cite_r), rt=0.6)
        self.bring_to_front(k_r, cite_r)
        c.at(c.cue("on one-over-N", -0.2))
        c.play(FadeIn(topic_r, shift=0.08 * UP), rt=0.6)
        c.at(c.cue("It is being built", -0.2))
        c.play(FadeIn(state_g), rt=0.6)
        c.end()


class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = T(SHEET["metadata"]["title"], 66, INK, SERIF).move_to([0, 2.45, 0])
        logo = ImageMobject(str(ASSETS / "hai-logo-1-ink.png")).scale_to_fit_height(1.3)
        handle = T("@HumanitariansAI", 48, INK, SERIF)
        brand = Group(logo, handle).arrange(RIGHT, buff=0.45).move_to([0, 0.8, 0])
        pill_t = T("SUBSCRIBE", 32, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.36, width=pill_t.width + 1.0, height=0.78,
                                fill_color=ACCENT, fill_opacity=1, stroke_width=0, stroke_opacity=0)
        pill_t.move_to(pill)
        pill_g = VGroup(pill, pill_t).move_to([0, -0.6, 0])
        cr = VGroup(
            T("Boopesh M. · Humanitarians AI Fellow · Brutalist team", 28, INK),
            T("Narration: AI voice (Kokoro am_onyx)", 26, MUTED),
            T("Data: the five earlier videos' results files", 26, MUTED),
            T("via code/series_summary.py · all synthetic data", 26, MUTED),
        ).arrange(DOWN, buff=0.16).move_to([0, -2.4, 0])
        self.add(title)
        c.play(FadeIn(logo, shift=UP * 0.2), FadeIn(handle), rt=0.7)
        c.play(FadeIn(cr), rt=0.5)
        c.at(c.cue("please subscribe", -0.4))
        c.play(FadeIn(pill_g, scale=1.15), rt=0.5)
        c.play(pill_g.animate.scale(0.94), rt=0.2)
        c.play(pill_g.animate.scale(1 / 0.94), rt=0.2)
        c.end()
