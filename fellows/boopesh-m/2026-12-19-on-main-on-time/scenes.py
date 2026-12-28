"""scenes.py -- Manim scenes for "On Main, On Time" (16:9, Boopesh M., week 10 progress).
Week covered: 13-19 Dec 2026. Built: 18-19 Dec 2026 (repository counts are "so far", as of
Fri 18 Dec 2026, 9:23 pm New York time). Corrected render 28 Dec 2026: B60's second card reads
"Slides ready / not presented yet" (it wrongly said "Presented my work / this week").

House look: cream ground, mono kicker over a serif headline top-left, PANEL cards, teal data,
the accent for the one thing that matters, one dark lesson beat (B40), Manim outro (B90).

THE RECEIPT: every number and time is read at render time from code/results.json, written by
code/week_stats.py (main @ ef1e7c91 + GitHub's saved PR and activity records). Items with no
file in a repository are labelled as Boopesh's own account. No fellow other than Boopesh is
named, and his new PM is not named.

TIMING: a beat's length is its measured narration (actual_duration_s; estimated_duration_s
until audio exists). Cues sit at a phrase's character position in the narration.
"""
import json
from datetime import datetime
from pathlib import Path

from manim import *

_REEL = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-19-on-main-on-time")
HERE = Path(__file__).resolve().parent
if not (HERE / "code" / "results.json").is_file():      # Gate A/W run an isolated copy
    HERE = _REEL

RES = json.loads((HERE / "code" / "results.json").read_text())
ME = RES["me"]
P605, P650 = ME["605"], ME["650"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"


def T(s, size=30, color=INK, font=SANS, weight="NORMAL"):
    """Text built at 2x and scaled down; colour set after construction."""
    return Text(s, font=font, font_size=size * 2, weight=weight).scale(0.5).set_color(color)


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


def ny(s):
    """'Thu 2026-12-17 15:47 EST' -> datetime (naive, New York wall clock)"""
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
        assert self.t <= self.DUR - 0.1, f"{self.bid}: animations end at {self.t:.2f}s > beat {self.DUR:.2f}s"
        self.s.wait(max(0.1, self.DUR - self.t))


def header(kicker, title, dark=False):
    k = T(kicker, 26, MUTED_DARK if dark else MUTED, MONO, "BOLD")
    h = T(title, 54, ON_DARK if dark else INK, SERIF)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    g.to_corner(UL, buff=0.85)
    return g


def card(w, h, color=PANEL, r=0.16):
    return RoundedRectangle(corner_radius=r, width=w, height=h, fill_color=color, fill_opacity=1, stroke_width=0)


def ghost(w, h, color=GHOST, r=0.16, sw=2.5):
    return RoundedRectangle(corner_radius=r, width=w, height=h, stroke_color=color, stroke_width=sw, fill_opacity=0)


def logo(h):
    return ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(h)


# ── B20: week 9's report, written but off main ────────────────────────────────
class B20_OffMain(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("WEEK 9 REPORT · PULL REQUEST #605", "Written, but not on main")
        d0 = datetime(2026, 12, 12)
        x0, x1 = -5.6, 5.6
        per_day = (x1 - x0) / 7

        def X(dt):
            return x0 + per_day * (dt - d0).total_seconds() / 86400

        o, m = ny(P605["opened_ny"]), ny(P605["merged_ny"])
        y_pr, y_main = 0.75, -1.05
        days = VGroup(*[T(datetime(2026, 12, 12 + k).strftime("%a ") + str(12 + k), 24, MUTED)
                        .move_to([x0 + per_day * (k + 0.5), -2.2, 0]) for k in range(7)])
        seps = VGroup(*[Line([x0 + per_day * k, y_main - 0.12, 0], [x0 + per_day * k, y_main + 0.12, 0],
                             color=INK, stroke_width=3) for k in range(8)])
        main = Line([x0, y_main, 0], [x1, y_main, 0], color=INK, stroke_width=7)
        main_lab = T("main", 30, INK, SANS, "BOLD").move_to([x0, y_main + 0.42, 0], aligned_edge=LEFT)
        check = T("· the weekly check reads main", 28, INK).next_to(main_lab, RIGHT, buff=0.25)
        pr_lab = T("pull request #605", 30, TEAL, SANS, "BOLD").move_to([X(o), y_pr + 0.62, 0], aligned_edge=LEFT)
        bar = RoundedRectangle(corner_radius=0.12, width=X(m) - X(o), height=0.6, fill_color=TEAL, fill_opacity=1,
                               stroke_width=0).move_to([(X(o) + X(m)) / 2, y_pr, 0])
        bar_g = ghost(X(m) - X(o), 0.6, r=0.12).move_to(bar)
        bar_t = T(f"open · {P605['days_open']:.1f} days", 28, ON_DARK, SANS, "BOLD").move_to(bar)
        arrow = Arrow([X(m), y_pr - 0.32, 0], [X(m), y_main + 0.08, 0], buff=0, color=ACCENT, stroke_width=8,
                      max_tip_length_to_length_ratio=0.25)
        dot = Dot([X(m), y_main, 0], radius=0.14, color=ACCENT)
        merged = T(f"merged {m.strftime('%a')} {m.day} Dec, {hm(m)} New York", 28, ACCENT, SANS, "BOLD")
        merged.move_to([6.0, y_main - 0.55, 0], aligned_edge=RIGHT)
        src = fit(T(f"GitHub record of PR #605 (code/pr605.json) · merge commit {P605['merge_commit'][:8]} is on main",
                    24, MUTED), 11.8).move_to([x0, -3.0, 0], aligned_edge=LEFT)

        self.add(head, seps, days, main, main_lab, bar_g, src)
        c.until("open pull request")
        c.run(FadeIn(pr_lab), FadeOut(bar_g), GrowFromEdge(bar, LEFT), rt=1.0)
        c.run(FadeIn(bar_t), rt=0.4)
        c.until("weekly check reads main")
        c.run(FadeIn(check), Indicate(main, color=INK, scale_factor=1.0), rt=0.7)
        c.until("Thursday, December seventeenth")
        c.run(GrowArrow(arrow), rt=0.6)
        c.run(FadeIn(dot, scale=1.4), FadeIn(merged), rt=0.6)
        c.pad()


# ── B30: what that one merge carried ──────────────────────────────────────────
class B30_Carried(Scene):
    def construct(self):
        c = Clock(self, "B30")
        m = ny(P605["merged_ny"])
        head = header(f"PULL REQUEST #605 · MERGED {m.day} DEC", "One merge, a whole week")
        big = T(f"{P605['commits']} commits · {P605['changed_files']} files", 46, INK, SERIF).move_to(
            [-5.9, 1.25, 0], aligned_edge=LEFT)
        items = [("Report", "6–12 Dec"), ("Slides", "week 9"), ("Two videos", "week 9"),
                 ("Corrections", "earlier weeks")]
        xs = [-4.5, -1.5, 1.5, 4.5]
        cards, ghosts, txt = [], [], []
        for (a, b), x in zip(items, xs):
            cards.append(card(2.8, 1.65).move_to([x, -0.25, 0]))
            ghosts.append(ghost(2.8, 1.65).move_to([x, -0.25, 0]))
            txt.append(VGroup(T(a, 36, INK, SERIF), T(b, 26, MUTED)).arrange(DOWN, buff=0.14).move_to(
                [x, -0.25, 0]))
        q1 = T("# Weekly report — 6–12 Dec 2026", 30, INK, MONO)
        q2 = T("(backfill)", 30, ACCENT, MONO, "BOLD")
        q = VGroup(q1, q2).arrange(RIGHT, buff=0.22)
        box = card(q.width + 0.8, 0.95).move_to([0, -2.15, 0])
        box_g = ghost(q.width + 0.8, 0.95).move_to(box)
        q.move_to(box)
        cap = T("the report's title line, on main", 24, MUTED).next_to(box, DOWN, buff=0.2)

        self.add(head, *ghosts, box_g)
        c.until("thirteen commits")
        ul = Line(big.get_corner(DL) + DOWN * 0.12, big.get_corner(DR) + DOWN * 0.12, color=TEAL, stroke_width=5)
        c.run(FadeIn(big, shift=UP * 0.15), Create(ul), rt=0.6)
        c.until("the report for")
        c.run(*[FadeOut(g) for g in ghosts], LaggedStart(*[GrowFromCenter(k) for k in cards], lag_ratio=0.45),
              LaggedStart(*[FadeIn(t) for t in txt], lag_ratio=0.45), rt=2.4)
        c.until("marked backfill")
        c.run(FadeOut(box_g), GrowFromCenter(box), FadeIn(q1), rt=0.5)
        c.run(FadeIn(q2, scale=1.2), FadeIn(cap), rt=0.5)
        c.pad()


# ── B40: the lesson (dark) ────────────────────────────────────────────────────
class B40_Lesson(Scene):
    def construct(self):
        c = Clock(self, "B40", bg=DARK)
        head = header("THE LESSON", "A report counts once it is on main", dark=True)
        x0, x1, y = -5.6, 5.6, 0.45
        per_day = (x1 - x0) / 7
        cells = VGroup(*[RoundedRectangle(corner_radius=0.1, width=per_day - 0.1, height=1.0, fill_color=DARK_PANEL,
                                          fill_opacity=1, stroke_width=0).move_to([x0 + per_day * (k + 0.5), y, 0])
                         for k in range(7)])
        cg = VGroup(*[ghost(per_day - 0.1, 1.0, GHOST_DARK, r=0.1).move_to(cl) for cl in cells])
        labs = VGroup(*[T(datetime(2026, 12, 13 + k).strftime("%a ") + str(13 + k), 26, ON_DARK)
                        .move_to([x0 + per_day * (k + 0.5), y, 0]) for k in range(7)])
        wk = T("week 10 · 13–19 Dec 2026", 26, MUTED_DARK).move_to([x0, y + 0.85, 0], aligned_edge=LEFT)
        m = ny(P650["merged_ny"])
        xm = x0 + per_day * ((m - datetime(2026, 12, 13)).total_seconds() / 86400)
        mark = Line([xm, y - 0.75, 0], [xm, y + 0.75, 0], color=ACCENT, stroke_width=9)
        ml = T(f"#650 merged into main · {m.strftime('%a')} {m.day} Dec, {hm(m)}", 30, ON_DARK, SANS, "BOLD")
        ml.move_to([6.0, y - 1.15, 0], aligned_edge=RIGHT)
        ml2 = T("this week's report, inside the week", 26, MUTED_DARK).move_to([6.0, y - 1.65, 0], aligned_edge=RIGHT)
        box = card(12.0, 1.0, DARK_PANEL).move_to([0, -2.6, 0])
        bg_ = ghost(12.0, 1.0, GHOST_DARK).move_to(box)
        rule = T("From this week: posted and merged inside the week", 34, ON_DARK, SERIF).move_to(box)

        self.add(head, cg, bg_)
        c.until("A report counts only")
        c.run(Indicate(head[1], color=ON_DARK, scale_factor=1.03), rt=0.6)
        c.until("From this week")
        c.run(FadeOut(cg), LaggedStart(*[FadeIn(cl) for cl in cells], lag_ratio=0.1), FadeIn(labs), FadeIn(wk),
              rt=1.0)
        c.run(FadeOut(bg_), FadeIn(box), FadeIn(rule), rt=0.6)
        c.until("This week's report")
        c.run(Create(mark), rt=0.5)
        c.run(FadeIn(ml), FadeIn(ml2), rt=0.6)
        c.pad()


# ── B50: the fellows repository, so far this week ─────────────────────────────
class B50_Repo(Scene):
    def construct(self):
        c = Clock(self, "B50")
        head = header("THE FELLOWS REPOSITORY · SO FAR THIS WEEK", "Sun 13 Dec to Fri 18 Dec, 9:23 pm")
        specs = [(RES["merged_prs"], ["pull requests", "merged into main"], [f"{RES['squash_merges']} squash merges"]),
                 (RES["new_work_folders"], ["new dated", "work folders"],
                  [f"{RES['fellows_with_work']} fellows", f"{len(RES['my_new_work_folders'])} are mine"]),
                 (RES["weekly_report_folders"], ["folders named", "week or report"],
                  [f"{RES['weekly_report_fellows']} fellows", "a name check"]),
                 (RES["slides_new"], ["new", "slides.html files"], [f"{RES['slides_new_fellows']} fellows"])]
        xs = [-4.6, -1.53, 1.53, 4.6]
        tiles, ghosts, nums, rules_, labs, subs = [], [], [], [], [], []
        for (n, lab, sub), x in zip(specs, xs):
            tiles.append(card(2.9, 3.9).move_to([x, -0.6, 0]))
            ghosts.append(ghost(2.9, 3.9).move_to([x, -0.6, 0]))
            nums.append(T(str(n), 96, INK, SERIF).move_to([x, 0.5, 0]))
            rules_.append(Line([x - 0.95, -0.35, 0], [x + 0.95, -0.35, 0], color=TEAL, stroke_width=5))
            labs.append(fit(VGroup(*[T(s, 28, INK) for s in lab]).arrange(DOWN, buff=0.08), 2.6).move_to(
                [x, -0.95, 0]))
            subs.append([T(s, 26, ACCENT if "mine" in s else MUTED, SANS, "BOLD" if "mine" in s else "NORMAL")
                         .move_to([x, -1.65 - 0.4 * j, 0]) for j, s in enumerate(sub)])
            for s in subs[-1]:
                fit(s, 2.6)
        foot = fit(T(f"as of {RES['as_of_label']} · GitHub's PR record + main @ {RES['ref'][:8]}",
                     24, MUTED), 12.0).move_to([-6.0, -3.05, 0], aligned_edge=LEFT)

        self.add(head, *ghosts, foot)
        cues = ("pull requests", "new dated work folders", "named for a week", "slides dot")
        for k, phrase in enumerate(cues):
            c.until(phrase)
            c.run(FadeOut(ghosts[k]), FadeIn(tiles[k]), FadeIn(nums[k], shift=UP * 0.15), Create(rules_[k]),
                  FadeIn(labs[k]), rt=0.7)
            if k == 1:
                c.run(FadeIn(subs[k][0]), rt=0.3)
                c.until("are mine")
                c.run(FadeIn(subs[k][1]), rt=0.4)
            else:
                c.run(*[FadeIn(s) for s in subs[k]], rt=0.4)
        c.pad()


# ── B60: my week, my own account ──────────────────────────────────────────────
class B60_MyWeek(Scene):
    def construct(self):
        c = Clock(self, "B60")
        head = header("MY WEEK · 13–19 DEC", "What I did, by my own account")
        items = [("Video and code reviews", "Raman Effect and AI+1", 1.05),
                 ("Slides ready", "not presented yet", -0.05),
                 ("No meeting with my new PM", "this week", -1.15)]
        cards, txt, ghosts = [], [], []
        for a, b, y in items:
            cards.append(card(7.6, 0.95).move_to([-2.4, y, 0]))
            ghosts.append(ghost(7.6, 0.95).move_to([-2.4, y, 0]))
            txt.append(VGroup(T(a, 34, INK, SERIF).move_to([-5.95, y + 0.17, 0], aligned_edge=LEFT),
                              T(b, 24, MUTED).move_to([-5.95, y - 0.22, 0], aligned_edge=LEFT)))
        brk = Rectangle(width=0.1, height=3.15, fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(
            [1.65, -0.05, 0])
        own = VGroup(T("MY OWN", 30, ACCENT, MONO, "BOLD"), T("ACCOUNT", 30, ACCENT, MONO, "BOLD")).arrange(
            DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.0, 0.45, 0], aligned_edge=LEFT)
        src = VGroup(T("no file in a repository;", 24, MUTED), T("listed in my weekly", 24, MUTED),
                     T("report for 13–19 Dec", 24, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06).move_to(
            [2.0, -0.65, 0], aligned_edge=LEFT)
        stem = card(12.2, 1.2, TEAL).move_to([0, -2.6, 0])
        stem_g = ghost(12.2, 1.2).move_to(stem)
        stem_t = VGroup(T("This week's STEM video: “Can AI Forecast Volatility?”", 30, ON_DARK, SANS, "BOLD"),
                        T("being built alongside this one", 26, ON_DARK)).arrange(DOWN, buff=0.12)
        fit(stem_t, 11.6).move_to(stem)

        self.add(head, *ghosts, stem_g)
        c.until("my own account")
        c.run(GrowFromEdge(brk, UP), FadeIn(own), FadeIn(src), rt=0.8)
        for k, phrase in enumerate(("I kept reviewing", "My week ten slides", "I did not meet")):
            c.until(phrase)
            if k == 2:      # not done: a card with an accent stripe (an INK outline fused with its text for GATE T)
                stripe = Rectangle(width=0.12, height=0.95, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                stripe.move_to(cards[k].get_left() + RIGHT * 0.06)
                c.run(FadeOut(ghosts[k]), FadeIn(cards[k]), GrowFromEdge(stripe, UP), FadeIn(txt[k]), rt=0.6)
            else:
                c.run(FadeOut(ghosts[k]), FadeIn(cards[k]), FadeIn(txt[k]), rt=0.6)
        c.until("STEM video")
        c.run(FadeOut(stem_g), FadeIn(stem), FadeIn(stem_t), rt=0.7)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = T("On Main, On Time", 66, INK, SERIF).move_to([0, 2.5, 0])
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
            T(f"Data: humanitarians-youtube main @ {RES['ref'][:8]} + GitHub PR records (code/week_stats.py)", 26,
              MUTED),
            T("Week covered: 13–19 Dec 2026 · counts as of Fri 18 Dec, 9:23 pm New York", 26, MUTED),
        ).arrange(DOWN, buff=0.16).move_to([0, -2.3, 0])
        fit(cr, 12.4)
        self.add(title)
        # the pill fades in with the logo, not at the cue (a mid-fade pill can read as low contrast to GATE T)
        c.run(FadeIn(lg, shift=UP * 0.2), FadeIn(handle), rt=0.7)
        c.run(FadeIn(cr), FadeIn(pill_g, scale=1.1), rt=0.5)
        c.until("please subscribe")
        c.run(pill_g.animate.scale(1.08), rt=0.25)
        c.run(pill_g.animate.scale(1 / 1.08), rt=0.25)
        c.pad()
