"""short/scenes.py -- native 9:16 Manim scenes for "On Main, On Time" (Short, Boopesh M., week 10).
Week covered: 13-19 Dec 2026. Built: 18-19 Dec 2026 (counts so far, as of Fri 18 Dec, 9:23 pm New York).
Corrected render 28 Dec 2026: B30's second card reads "Slides ready / not presented yet" (it wrongly
said "Presented / my work").

Its own layout, never a crop of the 16:9: frame 4.5 x 8 units, content between y = 3.3 and
y = -2.5. Every number and time is read at render time from ../code/results.json
(code/week_stats.py, run twice -> identical). No fellow other than Boopesh is named; his new PM
is not named. B30 is Boopesh's own account.
"""
from manim import *
from pathlib import Path
from datetime import datetime
import json

config.frame_width = 4.5
config.frame_height = 8.0

_SHORT = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-19-on-main-on-time/short")
HERE = Path(__file__).resolve().parent
if not (HERE / "beat_sheet.json").is_file() or not (HERE.parent / "code" / "results.json").is_file():
    HERE = _SHORT                                         # Gate A/W run an isolated copy

RES = json.loads((HERE.parent / "code" / "results.json").read_text())
P605, P650 = RES["me"]["605"], RES["me"]["650"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
LX, RX = -1.9, 1.7
CX = (LX + RX) / 2


def T(s, size=40, color=INK, font=SANS, weight="NORMAL"):
    return Text(s, font=font, font_size=size * 0.72 * 4, weight=weight).scale(1 / 4).set_color(color)


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


def ny(s):
    return datetime.strptime(s[:20], "%a %Y-%m-%d %H:%M")


def hm(dt):
    return f"{dt.hour % 12 or 12}:{dt.minute:02d} " + ("pm" if dt.hour >= 12 else "am")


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
    h = fit(T(title, 44, ON_DARK if dark else INK, SERIF), RX - LX)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    g.move_to([LX, 3.3, 0], aligned_edge=UL)
    return g


def card(w, h, color=PANEL):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, fill_color=color,
                            fill_opacity=1, stroke_width=0)


def ghost(w, h, color=GHOST, sw=2):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=sw)


# ── B10: week 9's report, off main ────────────────────────────────────────────
class B10_OffMain(Scene):
    def construct(self):
        c = Clock(self, "B10")
        head = header("WEEK 9 REPORT", "Not on main yet")
        m = ny(P605["merged_ny"])
        pr_lab = T("pull request #605", 36, TEAL, SANS, "BOLD").move_to([LX, 1.95, 0], aligned_edge=LEFT)
        bar = RoundedRectangle(corner_radius=0.1, width=RX - LX, height=0.6, fill_color=TEAL, fill_opacity=1,
                               stroke_width=0).move_to([CX, 1.35, 0])
        bar_g = ghost(RX - LX, 0.6).move_to(bar)
        bar_t = T(f"open · {P605['days_open']:.1f} days", 34, ON_DARK, SANS, "BOLD").move_to(bar)
        main = Line([LX, -0.15, 0], [RX, -0.15, 0], color=INK, stroke_width=7)
        main_lab = T("main", 38, INK, SANS, "BOLD").move_to([LX, 0.25, 0], aligned_edge=LEFT)
        chk = VGroup(T("the weekly check", 32, INK), T("reads main", 32, INK)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06).move_to([LX, -0.8, 0], aligned_edge=LEFT)
        arrow = Arrow([RX - 0.35, 1.03, 0], [RX - 0.35, -0.07, 0], buff=0, color=ACCENT, stroke_width=7,
                      max_tip_length_to_length_ratio=0.25)
        dot = Dot([RX - 0.35, -0.15, 0], radius=0.09, color=ACCENT)
        mg = VGroup(T(f"merged {m.strftime('%a')} {m.day} Dec", 36, ACCENT, SANS, "BOLD"),
                    T(f"{hm(m)} New York", 32, ACCENT)).arrange(DOWN, aligned_edge=LEFT, buff=0.06).move_to(
            [LX, -1.65, 0], aligned_edge=LEFT)
        bf = VGroup(T("report marked", 32, MUTED), T("(backfill)", 34, ACCENT, MONO, "BOLD")).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).move_to([LX, -2.55, 0], aligned_edge=LEFT)
        box = ghost(RX - LX + 0.2, 1.9).move_to([CX, -2.15, 0])

        self.add(head, main, main_lab, bar_g, box)
        c.until("open pull request")
        c.run(FadeIn(pr_lab), FadeOut(bar_g), GrowFromEdge(bar, LEFT), rt=0.8)
        c.run(FadeIn(bar_t), rt=0.3)
        c.until("weekly check")
        c.run(FadeIn(chk), rt=0.5)
        c.until("It merged")
        c.run(GrowArrow(arrow), rt=0.5)
        c.run(FadeIn(dot), FadeOut(box), FadeIn(mg), rt=0.5)
        c.until("marked backfill")
        c.run(FadeIn(bf), rt=0.4)
        c.pad()


# ── B20: on time (dark) ───────────────────────────────────────────────────────
class B20_OnTime(Scene):
    def construct(self):
        c = Clock(self, "B20", bg=DARK)
        head = header("THE LESSON", "Counts once on main", dark=True)
        m = ny(P650["merged_ny"])
        ys = [1.95 - 0.5 * k for k in range(7)]
        lanes = VGroup(*[RoundedRectangle(corner_radius=0.08, width=RX - LX, height=0.4, fill_color=DARK_PANEL,
                                          fill_opacity=1, stroke_width=0).move_to([CX, y, 0]) for y in ys])
        lg = VGroup(*[ghost(RX - LX, 0.4, GHOST_DARK).move_to([CX, y, 0]) for y in ys])
        dl = VGroup(*[T(datetime(2026, 12, 13 + k).strftime("%a ") + str(13 + k), 30, ON_DARK).move_to(
            [LX + 0.12, y, 0], aligned_edge=LEFT) for k, y in enumerate(ys)])
        k = (m - datetime(2026, 12, 13)).days
        mark = RoundedRectangle(corner_radius=0.08, width=RX - LX, height=0.4, stroke_color=ACCENT, stroke_width=6,
                                fill_opacity=0).move_to([CX, ys[k], 0])
        mt = T(f"#650 · {hm(m)}", 30, ON_DARK, SANS, "BOLD").move_to([RX - 0.12, ys[k], 0], aligned_edge=RIGHT)
        cap = T("this week's report on main", 30, MUTED_DARK).move_to([LX, -1.65, 0], aligned_edge=LEFT)
        so = fit(T(f"{RES['merged_prs']} merged PRs so far", 40, ON_DARK, SANS, "BOLD"), RX - LX).move_to(
            [LX, -2.3, 0], aligned_edge=LEFT)
        sg = ghost(RX - LX + 0.2, 0.7, GHOST_DARK).move_to([CX, -2.3, 0])

        self.add(head, lg, sg)
        c.until("a report counts")
        c.run(FadeOut(lg), LaggedStart(*[FadeIn(l) for l in lanes], lag_ratio=0.08), FadeIn(dl), rt=1.0)
        c.until("This week's report")
        c.run(Create(mark), FadeIn(mt), rt=0.6)
        c.run(FadeIn(cap), rt=0.4)
        c.until("So far")
        c.run(FadeOut(sg), FadeIn(so), rt=0.5)
        c.pad()


# ── B30: my own week ──────────────────────────────────────────────────────────
class B30_MyWeek(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("MY WEEK", "My own account")
        items = [("Reviews", "videos and code", 1.85), ("Slides ready", "not presented yet", 0.85),
                 ("No meeting", "with my new PM", -0.15)]
        cards, ghosts, txt = [], [], []
        for a, b, y in items:
            cards.append(card(RX - LX, 0.85).move_to([CX, y, 0]))
            ghosts.append(ghost(RX - LX, 0.85).move_to([CX, y, 0]))
            txt.append(VGroup(T(a, 40, INK, SERIF).move_to([LX + 0.15, y + 0.16, 0], aligned_edge=LEFT),
                              T(b, 28, MUTED).move_to([LX + 0.15, y - 0.22, 0], aligned_edge=LEFT)))
        tag = T("MY OWN ACCOUNT", 34, ACCENT, MONO, "BOLD").move_to([LX, -1.2, 0], aligned_edge=LEFT)
        fit(tag, RX - LX)
        src = VGroup(T("no file in a repository;", 28, MUTED), T("listed in my weekly", 28, MUTED),
                     T("report for 13–19 Dec", 28, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06).move_to(
            [LX, -2.0, 0], aligned_edge=LEFT)
        self.add(head, *ghosts, tag, src)
        c.until("reviews")
        c.run(FadeOut(ghosts[0]), FadeIn(cards[0]), FadeIn(txt[0]), rt=0.6)
        c.until("My week ten slides")
        c.run(FadeOut(ghosts[1]), FadeIn(cards[1]), FadeIn(txt[1]), rt=0.6)
        c.until("I did not meet")
        ul = Line([LX, -1.48, 0], [RX, -1.48, 0], color=ACCENT, stroke_width=4)
        c.run(ghosts[2].animate.set_stroke(INK, 3), FadeIn(txt[2]), Create(ul), rt=0.6)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("On Main,", 56, INK, SERIF), T("On Time", 56, INK, SERIF)).arrange(
            DOWN, buff=0.08).move_to([CX, 2.8, 0])
        lg = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(0.72)
        handle = T("@HumanitariansAI", 40, INK, SERIF)
        Group(lg, handle).arrange(DOWN, buff=0.14).move_to([CX, 1.35, 0])
        pt = T("SUBSCRIBE", 40, TEAL, SANS, "BOLD")
        # outlined pill, teal type on cream: a filled pill's counters (the gaps inside E) read as tiny
        # dark "text runs" to GATE T §8.1 at 3840 px
        pill = RoundedRectangle(corner_radius=0.28, width=pt.width + 0.7, height=0.6, stroke_color=TEAL,
                                stroke_width=6, fill_color=BG, fill_opacity=1)
        pg = VGroup(pill, pt).move_to([CX, 0.3, 0])
        pt.move_to(pill.get_center())
        cr = VGroup(fit(T("Boopesh M., Brutalist team", 30, INK), 3.4), T("Humanitarians AI Fellow", 28, MUTED),
                    T("AI voice: Kokoro am_onyx", 28, MUTED), T("Data: git and GitHub PRs", 28, MUTED),
                    T("Week: 13–19 Dec 2026", 28, MUTED), T("counts as of Fri 18 Dec", 28, MUTED)
                    ).arrange(DOWN, buff=0.08).move_to([CX, -1.35, 0])
        self.add(title)
        # the pill fades in with the logo, not at the cue: a mid-fade pill read as low-contrast text to GATE T
        c.run(FadeIn(lg, shift=UP * 0.15), FadeIn(handle), FadeIn(cr), rt=0.6)
        c.run(FadeIn(pg, scale=1.12), rt=0.4)
        c.until("subscribe")
        c.run(pg.animate.scale(1.08), rt=0.25)
        c.run(pg.animate.scale(1 / 1.08), rt=0.25)
        c.pad()
