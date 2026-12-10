"""scenes.py -- Manim scenes for "The Week Slides Became Required" (16:9, Boopesh M.).
Backfill for the week of 29 Nov - 5 Dec 2026, made on 7 Dec 2026.

House look: cream ground, serif headline top-left under a small mono kicker, PANEL cards,
teal data, the accent for the one number that matters, one dark takeaway beat (B70),
Manim outro with SUBSCRIBE pill + HAI mark (B90). No fellow is named on screen.

THE RECEIPT: every repository number is read at render time from code/results.json
(code/week_stats.py over humanitarians-youtube main @ 48909251, run twice -> identical).
Boopesh's own week (B60) is his own account, from
../2026-12-05-weekly-report-backfill/README.md.

TIMING: cues sit at a phrase's character position in the beat's narration, scaled to the
measured beat length (actual_duration_s; estimated_duration_s until audio exists).
"""
from manim import *
from pathlib import Path
from datetime import date
import json
import numpy as np

_REEL = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/"
             "2026-12-07-backfill-nov-29-dec-5-slides-became-required")
HERE = Path(__file__).resolve().parent
if not (HERE / "code" / "results.json").is_file():      # Gate A/W run an isolated copy
    HERE = _REEL

R = json.loads((HERE / "code" / "results.json").read_text())
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
WEEK0, WEEK1, RULE = date(2026, 11, 29), date(2026, 12, 5), date(2026, 12, 1)


def T(s, size=30, color=INK, font=SANS, weight="NORMAL", t2c=None):
    """Text built at 4x and scaled down (cleaner glyph outlines, same final size)."""
    return Text(s, font=font, font_size=size * 4, color=color, weight=weight, t2c=t2c or {}).scale(0.25)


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
    k = T(kicker, 24, MUTED_DARK if dark else MUTED, MONO, "BOLD")
    h = T(title, 54, ON_DARK if dark else INK, SERIF)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    g.to_corner(UL, buff=0.85)
    return g


def card(w, h, color=PANEL):
    return RoundedRectangle(corner_radius=0.16, width=w, height=h, fill_color=color,
                            fill_opacity=1, stroke_width=0)


def ghost(w, h, color=GHOST):
    return RoundedRectangle(corner_radius=0.16, width=w, height=h, stroke_color=color, stroke_width=2)


# ── B10: the rule and its timeline ────────────────────────────────────────────
class B10_Rule(Scene):
    def construct(self):
        c = Clock(self, "B10")
        head = header("THE RULE · FELLOWS README", "Decks go into the repository")
        d0, d1 = date(2026, 11, 18), date(2026, 12, 7)
        lx0, lx1, ly = -5.8, 5.8, 0.95

        def X(d):
            return lx0 + (lx1 - lx0) * (d - d0).days / (d1 - d0).days

        line = Line([lx0, ly, 0], [lx1, ly, 0], color=INK, stroke_width=4)
        lghost = Line([lx0, ly, 0], [lx1, ly, 0], color=GHOST, stroke_width=2)
        band = Rectangle(width=X(date(2026, 12, 6)) - X(WEEK0), height=0.6, fill_color=PANEL, fill_opacity=1,
                         stroke_width=0).move_to([(X(WEEK0) + X(date(2026, 12, 6))) / 2, ly, 0])
        band.set_z_index(-1)
        t20 = Line([X(date(2026, 11, 20)), ly - 0.18, 0], [X(date(2026, 11, 20)), ly + 0.18, 0], color=INK,
                   stroke_width=5)
        l20 = T("20 Nov: rule added", 28, INK, SANS, "BOLD").move_to([X(date(2026, 11, 20)) - 0.6, ly + 0.55, 0],
                                                                    aligned_edge=LEFT)
        t01 = Line([X(RULE), ly - 0.18, 0], [X(RULE), ly + 0.18, 0], color=ACCENT, stroke_width=6)
        l01 = T("1 Dec: rule starts", 28, ACCENT, SANS, "BOLD").move_to([X(RULE), ly - 0.55, 0])
        lwk = T("the week: 29 Nov – 5 Dec", 26, TEAL, SANS, "BOLD").move_to(
            [(X(WEEK0) + X(date(2026, 12, 6))) / 2, ly + 0.55, 0])

        box = card(12.4, 2.25).move_to([0, -1.75, 0])
        q = VGroup(
            T("“Starting December 1, 2026, upload each weekly presentation", 30, INK, SERIF),
            T("deck to your fellows folder, in its own dated folder like", 30, INK, SERIF),
            T("every other piece of work. Name the file slides.html”", 30, INK, SERIF,
              t2c={"slides.html": ACCENT}),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([-5.85, -1.75, 0], aligned_edge=LEFT)
        rc = R["rule_commit"]
        src = T(f"fellows/README.md · added 20 Nov 2026 in commit {rc['sha'][:8]}", 24, MUTED).move_to(
            [-6.2, -3.1, 0], aligned_edge=LEFT)

        self.add(head, lghost, box)
        c.until("November twentieth")
        c.run(Create(line), rt=0.8)
        c.run(Create(t20), FadeIn(l20), rt=0.6)
        c.until("Starting December first")
        c.run(Create(t01), FadeIn(l01), FadeIn(q[0]), rt=0.8)
        c.run(FadeIn(q[1]), rt=0.5)
        c.until("slides")
        c.run(FadeIn(q[2]), FadeIn(src), rt=0.7)
        c.until("first week")
        c.run(FadeIn(band), FadeIn(lwk), rt=0.8)
        c.pad()


# ── B20: the week in three numbers ────────────────────────────────────────────
class B20_Week(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("THE WEEK · 29 NOV – 5 DEC 2026", "What reached main")
        specs = [(R["merged_prs"], ["pull requests", "merged"], f"{R['squash_merges']} as squash merges"),
                 (R["new_work_folders"], ["new dated", "work folders"], f"{R['new_folders']} new folders in all"),
                 (R["fellows_with_work"], ["fellows", "behind them"], "counted by folder")]
        xs = [-4.15, 0.0, 4.15]
        tiles, ghosts, nums, rules_, labs, subs = [], [], [], [], [], []
        for (n, lab, sub), x in zip(specs, xs):
            tiles.append(card(3.9, 3.75).move_to([x, -0.45, 0]))
            ghosts.append(ghost(3.9, 3.75).move_to([x, -0.45, 0]))
            nums.append(T(str(n), 110, INK, SERIF).move_to([x, 0.55, 0]))
            rules_.append(Line([x - 1.2, -0.35, 0], [x + 1.2, -0.35, 0], color=TEAL, stroke_width=5))
            labs.append(VGroup(*[T(s, 30, INK) for s in lab]).arrange(DOWN, buff=0.08).move_to([x, -1.05, 0]))
            subs.append(T(sub, 24, MUTED).move_to([x, -1.9, 0]))
        foot = T(f"29 Nov – 5 Dec 2026, New York time · main @ {R['ref'][:8]}", 24, MUTED).move_to(
            [-6.2, -2.95, 0], aligned_edge=LEFT)

        self.add(head, *ghosts, foot)
        for k, phrase in enumerate(("pull requests", "new dated work folders", "landed")):
            c.until(phrase)
            c.run(FadeOut(ghosts[k]), FadeIn(tiles[k]), FadeIn(nums[k], shift=UP * 0.15), Create(rules_[k]),
                  FadeIn(labs[k]), rt=0.8)
            if k == 0:
                c.until("squash")
                c.run(FadeIn(subs[0]), rt=0.5)
            else:
                c.run(FadeIn(subs[k]), rt=0.4)
        c.pad()


# ── B30: most new folders carry earlier dates ─────────────────────────────────
class B30_CatchUp(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("THE DATES IN THEIR NAMES", "Mostly catch-up")
        cats = [("Sep", 0), ("Oct", 0), ("Nov 1–28", 0), ("the week", 0)]
        counts = [0, 0, 0, 0]
        for w in R["work_folders"]:
            d = date.fromisoformat(w["date"])
            if WEEK0 <= d <= WEEK1:
                counts[3] += 1
            elif d.month == 9:
                counts[0] += 1
            elif d.month == 10:
                counts[1] += 1
            elif d.month == 11:
                counts[2] += 1
        assert sum(counts) == R["new_work_folders"] and counts[3] == R["work_by_date"]["in week"]
        xs = [-5.15, -3.4, -1.65, 0.1]
        base, top = -2.15, 1.05
        hmax = max(counts)
        bars, vals, ghosts = VGroup(), VGroup(), VGroup()
        for (lab, _), n, x in zip(cats, counts, xs):
            h = (top - base) * n / hmax
            col = TEAL if lab == "the week" else MUTED
            b = Rectangle(width=1.2, height=h, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([x, base + h / 2, 0])
            bars.add(b)
            vals.add(T(str(n), 32, col if col == TEAL else INK, SANS, "BOLD").move_to([x, base + h + 0.3, 0]))
            g = Rectangle(width=1.2, height=top - base, stroke_color=GHOST, stroke_width=2)
            g.move_to([x, (base + top) / 2, 0])
            ghosts.add(g)
        axis = Line([-5.9, base, 0], [0.85, base, 0], color=INK, stroke_width=3)
        names = VGroup(*[T(lab, 24, TEAL if lab == "the week" else MUTED, SANS,
                           "BOLD" if lab == "the week" else "NORMAL").move_to([x, base - 0.32, 0])
                         for (lab, _), x in zip(cats, xs)])
        cap = T("new work folders, by the date in their name", 24, MUTED).move_to([-5.9, base - 0.8, 0],
                                                                                 aligned_edge=LEFT)
        rx = 1.15
        r1 = T(f"{R['work_by_date']['in week']} dated inside the week", 28, TEAL, SANS, "BOLD").move_to(
            [rx, 1.0, 0], aligned_edge=LEFT)
        r2 = T(f"{R['work_by_date']['before week']} dated earlier", 28, INK, SANS, "BOLD").move_to(
            [rx, 0.45, 0], aligned_edge=LEFT)
        r3 = VGroup(T("they reached main after", 26, MUTED), T("the dates they carry", 26, MUTED)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.1).move_to([rx, -0.3, 0], aligned_edge=LEFT)
        bbox = card(4.75, 1.35).move_to([rx + 2.375, -1.75, 0])
        bgh = ghost(4.75, 1.35).move_to(bbox.get_center())
        b1 = T("This video: a backfill,", 28, ACCENT, SANS, "BOLD").move_to([rx + 0.25, -1.5, 0], aligned_edge=LEFT)
        b2 = T("made on 7 Dec 2026", 28, INK).move_to([rx + 0.25, -2.0, 0], aligned_edge=LEFT)

        self.add(head, ghosts, axis, names, cap, bgh)
        c.until("dates in their names")
        c.run(FadeOut(ghosts), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.2), rt=1.4)
        c.run(FadeIn(vals), rt=0.4)
        c.until("inside the week")
        c.run(FadeIn(r1), Indicate(bars[3], color=TEAL, scale_factor=1.05), rt=0.7)
        c.until("carry earlier dates")
        c.run(FadeIn(r2), rt=0.5)
        c.until("they reached main")
        c.run(FadeIn(r3), rt=0.5)
        c.until("backfill")
        c.run(FadeOut(bgh), FadeIn(bbox), FadeIn(b1), FadeIn(b2), rt=0.7)
        c.pad()


# ── B40: folders named for a week or a report ─────────────────────────────────
class B40_WeeklyReports(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header("WEEKLY REPORTS · BY FOLDER NAME", "A rough count")
        n = R["weekly_report_folders"]
        per = (n + 1) // 2
        s, gap = 0.5, 0.12
        tiles, ghosts = VGroup(), VGroup()
        for k in range(n):
            row, col = divmod(k, per)
            x = -6.0 + s / 2 + col * (s + gap)
            y = 0.15 - row * (s + gap)
            tiles.add(Square(s, fill_color=TEAL, fill_opacity=1, stroke_width=0).move_to([x, y, 0]))
            ghosts.add(Square(s, stroke_color=GHOST, stroke_width=2).move_to([x, y, 0]))
        big = T(f"{n} new folders, from {R['weekly_report_fellows']} fellows", 48, INK, SERIF).move_to(
            [-6.0, 1.15, 0], aligned_edge=LEFT)
        rule = T("rule: a word in the name starts with “week” or “report”", 26, MUTED).move_to(
            [-6.0, -1.3, 0], aligned_edge=LEFT)
        rule2 = T("(hours logs left out; dated or not)", 26, MUTED).move_to([-6.0, -1.75, 0], aligned_edge=LEFT)
        tt = T("a name check, not a reading", 28, ACCENT, MONO, "BOLD")
        tb = card(tt.width + 0.5, tt.height + 0.36)
        tt.move_to(tb.get_center())
        VGroup(tb, tt).move_to([-6.0, -2.65, 0], aligned_edge=LEFT)

        self.add(head, ghosts, rule, rule2)
        c.until("new folders")
        c.run(FadeIn(big), FadeOut(ghosts), LaggedStart(*[GrowFromCenter(t) for t in tiles], lag_ratio=0.04),
              rt=1.6)
        c.until("name check")
        c.run(FadeIn(tb), FadeIn(tt), rt=0.6)
        c.pad()


# ── B50: slides.html, day by day ──────────────────────────────────────────────
class B50_Slides(Scene):
    def construct(self):
        c = Clock(self, "B50")
        head = header("SLIDES.HTML ON MAIN · DAY BY DAY", "All ten came on Friday")
        days = [date(2026, 11, 29 + k) if k < 2 else date(2026, 12, k - 1) for k in range(7)]
        per_day = {d: 0 for d in days}
        for s in R["slides_list"]:
            per_day[date.fromisoformat(s["arrived"].split()[1])] += 1
        assert sum(per_day.values()) == R["slides_after_rule"]
        xs = [-5.75 + 1.15 * k for k in range(7)]
        base, top = -2.15, 1.25
        lanes = VGroup(*[Rectangle(width=0.9, height=top - base, fill_color=PANEL, fill_opacity=1, stroke_width=0)
                         .move_to([x, (base + top) / 2, 0]) for x in xs])
        dlab = VGroup(*[VGroup(T(d.strftime("%a"), 24, MUTED), T(str(d.day), 24, MUTED)).arrange(DOWN, buff=0.06)
                        .move_to([x, base - 0.45, 0]) for d, x in zip(days, xs)])
        xr = (xs[1] + xs[2]) / 2
        rline = DashedLine([xr, base, 0], [xr, top + 0.05, 0], color=ACCENT, stroke_width=3, dash_length=0.12)
        rlab = T("rule starts", 26, ACCENT, SANS, "BOLD").move_to([xr, top + 0.4, 0])
        zeros_pre = VGroup(*[T("0", 30, MUTED, SANS, "BOLD").move_to([x, base + 0.35, 0])
                             for d, x in zip(days, xs) if d < RULE])
        zeros_post = VGroup(*[T("0", 30, MUTED, SANS, "BOLD").move_to([x, base + 0.35, 0])
                              for d, x in zip(days, xs) if d >= RULE and per_day[d] == 0])
        tiles = VGroup()
        for d, x in zip(days, xs):
            for k in range(per_day[d]):
                tiles.add(Rectangle(width=0.7, height=0.27, fill_color=TEAL, fill_opacity=1, stroke_width=0)
                          .move_to([x, base + 0.17 + k * 0.33, 0]))
        fri = max(per_day, key=per_day.get)
        fx = xs[days.index(fri)]
        flab = T(str(per_day[fri]), 32, TEAL, SANS, "BOLD").move_to([fx, base + per_day[fri] * 0.33 + 0.3, 0])

        rx = 2.05
        r1 = T(f"{R['slides_after_rule']} slides.html files", 30, INK, SANS, "BOLD").move_to([rx, 1.0, 0],
                                                                                          aligned_edge=LEFT)
        r2 = T(f"from {R['slides_after_rule_fellows']} fellows", 30, INK).move_to([rx, 0.5, 0], aligned_edge=LEFT)
        r3 = T(f"({R['fellows_with_work']} fellows added work)", 24, MUTED).move_to([rx, 0.05, 0],
                                                                                   aligned_edge=LEFT)
        hol = Square(0.4, stroke_color=INK, stroke_width=3).move_to([rx + 0.2, -0.75, 0])
        h1 = VGroup(T("+1 deck under", 24, INK), T("another name:", 24, INK), T("not counted", 24, INK)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06).move_to([rx + 0.6, -0.9, 0], aligned_edge=LEFT)
        m1 = T(f"+{R['slides_after_week_to_ref']} more by Mon 7 Dec", 24, TEAL, SANS, "BOLD").move_to(
            [rx, -2.05, 0], aligned_edge=LEFT)
        m2 = T("(after the week)", 24, MUTED).move_to([rx, -2.5, 0], aligned_edge=LEFT)

        rframe = ghost(4.35, 4.3).move_to([rx - 0.15 + 2.175, -0.7, 0])
        self.add(head, lanes, dlab, rline, rlab, rframe)
        c.until("none arrived")
        c.run(FadeIn(zeros_pre), rt=0.6)
        c.until("reached main")
        c.run(LaggedStart(*[FadeIn(t, shift=DOWN * 0.4) for t in tiles], lag_ratio=0.12), FadeIn(zeros_post),
              rt=1.6)
        c.run(FadeIn(flab), FadeIn(r1), FadeIn(r2), FadeIn(r3), rt=0.6)
        c.until("another name")
        c.run(Create(hol), FadeIn(h1), rt=0.7)
        c.until("By Monday")
        c.run(FadeIn(m1), FadeIn(m2), rt=0.6)
        c.pad()


# ── B60: my own week, as I reported it ────────────────────────────────────────
class B60_MyWeek(Scene):
    def construct(self):
        c = Clock(self, "B60")
        head = header("MY WEEK · AS I REPORTED IT", "Two things done, three not")
        items = [("Reviews: videos and code", "Raman Effect and AI+1", 1.05),
                 ("Research and planning", "my AI-in-finance papers, and the next one", -0.05),
                 ("No meeting with my PM this week", "nothing presented", -1.15)]
        cards, txt, ghosts = [], [], []
        for a, b, y in items:
            cards.append(card(7.6, 0.95).move_to([-2.4, y, 0]))
            ghosts.append(ghost(7.6, 0.95).move_to([-2.4, y, 0]))
            txt.append(VGroup(T(a, 34, INK, SERIF).move_to([-5.95, y + 0.17, 0], aligned_edge=LEFT),
                              T(b, 24, MUTED).move_to([-5.95, y - 0.22, 0], aligned_edge=LEFT)))
        brk = Rectangle(width=0.1, height=3.15, fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(
            [1.65, -0.05, 0])
        own = VGroup(T("MY OWN", 30, ACCENT, MONO, "BOLD"), T("ACCOUNT", 30, ACCENT, MONO, "BOLD")).arrange(
            DOWN, aligned_edge=LEFT, buff=0.1).move_to([2.0, 0.35, 0], aligned_edge=LEFT)
        src = VGroup(T("source: my weekly report", 24, MUTED), T("for 29 Nov – 5 Dec,", 24, MUTED),
                     T("written 7 Dec", 24, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06).move_to(
            [2.0, -0.75, 0], aligned_edge=LEFT)
        n1 = ghost(5.9, 0.85, INK).move_to([-3.25, -2.45, 0])
        n2 = ghost(5.9, 0.85, INK).move_to([3.15, -2.45, 0])
        t1 = T("no video finished", 30, INK, SANS, "BOLD").move_to(n1.get_center())
        t2 = T("no slide deck saved", 30, INK, SANS, "BOLD").move_to(n2.get_center())
        n1g = ghost(5.9, 0.85).move_to(n1.get_center())
        n2g = ghost(5.9, 0.85).move_to(n2.get_center())

        self.add(head, *ghosts, n1g, n2g)
        for k, phrase in enumerate(("I reviewed", "I read back", "no meeting")):
            c.until(phrase)
            if k == 2:      # not done: an outlined card, no fill
                c.run(ghosts[k].animate.set_stroke(INK, 3), FadeIn(txt[k]), rt=0.6)
            else:
                c.run(FadeIn(cards[k]), FadeIn(txt[k]), rt=0.6)
        c.until("my own account")
        c.run(GrowFromEdge(brk, UP), FadeIn(own), FadeIn(src), rt=0.8)
        c.until("I finished no video")
        c.run(Create(n1), FadeIn(t1), rt=0.6)
        c.until("saved no slide deck")
        c.run(Create(n2), FadeIn(t2), rt=0.6)
        c.pad()


# ── B70: dark takeaway ────────────────────────────────────────────────────────
class B70_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B70", bg=DARK)
        head = header("TAKEAWAY", "A rule shows up when the file does", dark=True)
        n = R["slides_after_rule"]
        tiles = VGroup(*[Square(0.62, fill_color=ON_DARK, fill_opacity=1, stroke_width=0) for _ in range(n)])
        mine = Square(0.62, stroke_color=MUTED_DARK, stroke_width=4)
        row = VGroup(*tiles, mine).arrange(RIGHT, buff=0.2).move_to([-6.0, 0.85, 0], aligned_edge=LEFT)
        l1 = T(f"the first week's {n} decks", 30, ON_DARK).move_to([-6.0, 0.0, 0], aligned_edge=LEFT)
        l2 = T("the hollow one is mine: none that week", 30, MUTED_DARK).move_to([-6.0, -0.5, 0], aligned_edge=LEFT)
        box = card(12.4, 1.65, DARK_PANEL).move_to([0, -2.05, 0])
        bgh = ghost(12.4, 1.65, GHOST_DARK).move_to(box.get_center())
        q1 = VGroup(T("“… to log each week in the week itself;", 30, ON_DARK, SERIF),
                    T("from the week of 6 Dec I do.”", 30, ON_DARK, SERIF)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08).move_to([-5.85, -1.75, 0], aligned_edge=LEFT)
        q2 = T("my weekly report, 29 Nov – 5 Dec (backfill, written 7 Dec)", 24, MUTED_DARK).move_to(
            [-5.85, -2.5, 0], aligned_edge=LEFT)

        self.add(head, bgh)
        c.until("only when the file does")
        c.run(LaggedStart(*[GrowFromCenter(t) for t in tiles], lag_ratio=0.08), rt=1.2)
        c.until("decks did")
        c.run(FadeIn(l1), rt=0.4)
        c.until("mine didn't")
        c.run(Create(mine), FadeIn(l2), rt=0.6)
        c.until("As my report says")
        c.run(FadeOut(bgh), FadeIn(box), FadeIn(q1), FadeIn(q2), rt=0.7)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = T("The Week Slides Became Required", 54, INK, SERIF).move_to([0, 2.45, 0])
        logo = ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(1.45)
        handle = T("@HumanitariansAI", 48, INK, SERIF)
        Group(logo, handle).arrange(RIGHT, buff=0.45).move_to([0, 0.75, 0])
        pill_t = T("SUBSCRIBE", 32, ON_DARK, SANS, "BOLD")
        pill = RoundedRectangle(corner_radius=0.36, width=pill_t.width + 1.0, height=0.78,
                                fill_color=ACCENT, fill_opacity=1, stroke_width=0)
        pill_g = VGroup(pill, pill_t).move_to([0, -0.75, 0])
        pill_t.move_to(pill.get_center())
        cr = VGroup(
            T("Boopesh M. · Humanitarians AI Fellow · Brutalist team", 28, INK),
            T("Narration: AI voice (Kokoro am_onyx)", 26, MUTED),
            T("Data: humanitarians-youtube git history (code/week_stats.py)", 26, MUTED),
            T("Backfill for 29 Nov – 5 Dec 2026, made 7 Dec 2026", 26, MUTED),
        ).arrange(DOWN, buff=0.16).move_to([0, -2.4, 0])
        self.add(title)
        c.run(FadeIn(logo, shift=UP * 0.2), FadeIn(handle), rt=0.7)
        c.run(FadeIn(cr), rt=0.5)
        c.until("subscribe")
        c.run(FadeIn(pill_g, scale=1.15), rt=0.5)
        c.run(pill_g.animate.scale(0.94), rt=0.2)
        c.run(pill_g.animate.scale(1 / 0.94), rt=0.2)
        c.pad()
