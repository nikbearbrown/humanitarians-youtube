"""short/scenes.py -- native 9:16 Manim scenes for "The Week Slides Became Required" (Short).
Backfill for the week of 29 Nov - 5 Dec 2026, made on 7 Dec 2026.

Its own layout, never a crop of the 16:9: frame 4.5 x 8 units, content between y = 3.3 and
y = -2.5. Every repository number is read at render time from ../code/results.json
(code/week_stats.py, run twice -> identical). No fellow is named on screen. B30 is
Boopesh's own account, from ../../2026-12-05-weekly-report-backfill/README.md.
"""
from manim import *
from pathlib import Path
from datetime import date
import json
import numpy as np

config.frame_width = 4.5
config.frame_height = 8.0

_SHORT = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/"
              "2026-12-07-backfill-nov-29-dec-5-slides-became-required/short")
HERE = Path(__file__).resolve().parent
if not (HERE / "beat_sheet.json").is_file() or not (HERE.parent / "code" / "results.json").is_file():
    HERE = _SHORT                                         # Gate A/W run an isolated copy

R = json.loads((HERE.parent / "code" / "results.json").read_text())
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
LX, RX = -1.9, 1.7
CX = (LX + RX) / 2
RULE = date(2026, 12, 1)


def T(s, size=40, color=INK, font=SANS, weight="NORMAL"):
    return Text(s, font=font, font_size=size * 0.72 * 4, color=color, weight=weight).scale(1 / 4)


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


def ghost(w, h, color=GHOST, sw=2):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=sw)


# ── B10: slides.html day by day ───────────────────────────────────────────────
class B10_Slides(Scene):
    def construct(self):
        c = Clock(self, "B10")
        head = header("FROM 1 DECEMBER", "All on Friday")
        rule = T("rule: save each deck as", 30, MUTED).move_to([LX, 2.05, 0], aligned_edge=LEFT)
        rule2 = T("slides.html", 34, ACCENT, MONO, "BOLD").move_to([LX, 1.6, 0], aligned_edge=LEFT)
        days = [date(2026, 11, 29 + k) if k < 2 else date(2026, 12, k - 1) for k in range(7)]
        per = {d: 0 for d in days}
        for s in R["slides_list"]:
            per[date.fromisoformat(s["arrived"].split()[1])] += 1
        ys = [0.95 - 0.5 * k for k in range(7)]
        lanes = VGroup(*[Rectangle(width=RX - LX, height=0.4, fill_color=PANEL, fill_opacity=1, stroke_width=0)
                         .move_to([CX, y, 0]) for y in ys])
        dl = VGroup(*[T(d.strftime("%a ") + str(d.day), 30, MUTED if d < RULE else INK).move_to(
            [LX + 0.1, y, 0], aligned_edge=LEFT) for d, y in zip(days, ys)])
        tiles, zeros = VGroup(), VGroup()
        for d, y in zip(days, ys):
            if per[d] == 0:
                zeros.add(T("0", 30, MUTED, SANS, "BOLD").move_to([-0.45, y, 0]))
            for k in range(per[d]):
                tiles.add(Rectangle(width=0.17, height=0.3, fill_color=TEAL, fill_opacity=1, stroke_width=0)
                          .move_to([-0.45 + k * 0.22, y, 0]))
        tot = T(f"{R['slides_after_rule']} files · {R['slides_after_rule_fellows']} fellows", 38, INK, SANS,
                "BOLD").move_to([LX, -2.6, 0], aligned_edge=LEFT)

        self.add(head, lanes, dl)
        c.until("From December first")
        c.run(FadeIn(rule), FadeIn(rule2), rt=0.6)
        c.until("arrived")
        c.run(FadeIn(zeros), LaggedStart(*[GrowFromEdge(t, DOWN) for t in tiles], lag_ratio=0.12), rt=1.4)
        c.run(FadeIn(tot), rt=0.4)
        c.pad()


# ── B20: the same week, mostly catch-up ───────────────────────────────────────
class B20_Week(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("THE SAME WEEK", "Mostly catch-up")
        n1 = T(f"{R['merged_prs']} merged PRs", 52, INK, SERIF).move_to([LX, 1.85, 0], aligned_edge=LEFT)
        n2 = T(f"{R['new_work_folders']} work folders", 52, INK, SERIF).move_to([LX, 1.05, 0], aligned_edge=LEFT)
        inw, early = R["work_by_date"]["in week"], R["work_by_date"]["before week"]
        w = RX - LX
        lane = ghost(w, 0.6).move_to([CX, 0.0, 0])
        a = Rectangle(width=w * inw / (inw + early), height=0.6, fill_color=TEAL, fill_opacity=1, stroke_width=0)
        a.move_to([LX + a.width / 2, 0.0, 0])
        b = Rectangle(width=w * early / (inw + early), height=0.6, fill_color=MUTED, fill_opacity=1, stroke_width=0)
        b.move_to([RX - b.width / 2, 0.0, 0])
        l1 = T(f"{inw} dated in the week", 36, INK, SANS, "BOLD").move_to([LX, -0.75, 0], aligned_edge=LEFT)
        l2 = T(f"{early} dated earlier", 36, INK, SANS, "BOLD").move_to([LX, -1.3, 0], aligned_edge=LEFT)
        l3 = T("reached main after", 30, MUTED).move_to([LX, -1.9, 0], aligned_edge=LEFT)
        l4 = T("the dates they carry", 30, MUTED).move_to([LX, -2.3, 0], aligned_edge=LEFT)
        box = ghost(RX - LX + 0.2, 1.55).move_to([CX, -1.83, 0])

        self.add(head, lane, box)
        c.until("pull requests")
        c.run(FadeIn(n1), rt=0.5)
        c.until("dated work folders")
        c.run(FadeIn(n2), GrowFromEdge(a, LEFT), FadeIn(l1), rt=0.8)
        c.until("But")
        c.run(GrowFromEdge(b, RIGHT), FadeIn(l2), FadeIn(l3), FadeIn(l4), rt=0.8)
        c.pad()


# ── B30: my own week ──────────────────────────────────────────────────────────
class B30_MyWeek(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("MY WEEK", "My own account")
        items = [("Reviews", "Raman Effect, AI+1", 1.75), ("Research", "AI-in-finance papers", 0.75),
                 ("No PM meeting", "nothing presented", -0.25)]
        cards, ghosts, txt = [], [], []
        for a, b, y in items:
            cards.append(card(RX - LX, 0.85).move_to([CX, y, 0]))
            ghosts.append(ghost(RX - LX, 0.85).move_to([CX, y, 0]))
            txt.append(VGroup(T(a, 40, INK, SERIF).move_to([LX + 0.15, y + 0.16, 0], aligned_edge=LEFT),
                              T(b, 28, MUTED).move_to([LX + 0.15, y - 0.22, 0], aligned_edge=LEFT)))
        n1 = ghost(RX - LX, 0.6, INK, 3).move_to([CX, -1.35, 0])
        n2 = ghost(RX - LX, 0.6, INK, 3).move_to([CX, -2.15, 0])
        t1 = T("no video finished", 34, INK, SANS, "BOLD").move_to(n1.get_center())
        t2 = T("no deck saved", 34, INK, SANS, "BOLD").move_to(n2.get_center())
        n1g = ghost(RX - LX, 0.6).move_to(n1.get_center())
        n2g = ghost(RX - LX, 0.6).move_to(n2.get_center())
        self.add(head, *ghosts, n1g, n2g)
        c.until("reviews")
        c.run(*[FadeOut(g) for g in ghosts[:2]], *[FadeIn(k) for k in cards[:2]], *[FadeIn(t) for t in txt[:2]], rt=0.9)
        c.until("No meeting")
        c.run(ghosts[2].animate.set_stroke(INK, 3), FadeIn(txt[2]), rt=0.6)
        c.until("No video finished")
        c.run(Create(n1), FadeIn(t1), rt=0.5)
        c.until("no deck saved")
        c.run(Create(n2), FadeIn(t2), rt=0.5)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("The Week Slides", 52, INK, SERIF), T("Became Required", 52, INK, SERIF)).arrange(
            DOWN, buff=0.08).move_to([CX, 2.8, 0])
        logo = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(0.8)
        handle = T("@HumanitariansAI", 40, INK, SERIF)
        Group(logo, handle).arrange(DOWN, buff=0.14).move_to([CX, 1.3, 0])
        pt = T("SUBSCRIBE", 40, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.28, width=pt.width + 0.7, height=0.6, fill_color=ACCENT,
                                fill_opacity=1, stroke_width=0)
        pg = VGroup(pill, pt).move_to([CX, 0.2, 0])
        pt.move_to(pill.get_center())
        cr = VGroup(T("Boopesh M.", 30, INK), T("Humanitarians AI Fellow", 26, MUTED), T("Brutalist team", 26, MUTED),
                    T("Narration: AI voice", 26, MUTED), T("(Kokoro am_onyx)", 26, MUTED),
                    T("Data: fellows git history", 26, MUTED), T("Backfill: 29 Nov – 5 Dec 2026", 26, MUTED),
                    T("made 7 Dec 2026", 26, MUTED)).arrange(DOWN, buff=0.06).move_to([CX, -1.65, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.15), FadeIn(handle), FadeIn(cr), rt=0.6)
        c.until("subscribe")
        c.run(FadeIn(pg, scale=1.12), rt=0.4)
        c.pad()
