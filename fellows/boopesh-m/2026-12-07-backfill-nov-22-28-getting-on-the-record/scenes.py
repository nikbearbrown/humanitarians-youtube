"""scenes.py -- Manim scenes for "Getting on the Record" (16:9, Boopesh M.).
Backfill for the week of 22-28 Nov 2026, made on 7 Dec 2026.

House look: cream ground, mono kicker over a serif headline top-left, PANEL cards, teal data,
the accent for the number that matters, one dark takeaway beat (B70), Manim outro (B90).

THE RECEIPT: every number is read at render time from code/results.json, written by
code/week_stats.py from the humanitarians-youtube git history (main @ 48909251) and the saved
pull request record code/pr446.json. Items with no file in a repository are labelled as
Boopesh's own account. No fellow other than Boopesh is named.

TIMING: a beat's length is its measured narration (actual_duration_s; estimated_duration_s
until audio exists). Cues sit at a phrase's character position in the narration.
"""
import json
from datetime import date
from pathlib import Path

import numpy as np
from manim import *

_REEL = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/"
             "2026-12-07-backfill-nov-22-28-getting-on-the-record")
HERE = Path(__file__).resolve().parent
if not (HERE / "code" / "results.json").is_file():      # Gate A/W run an isolated copy
    HERE = _REEL

RES = json.loads((HERE / "code" / "results.json").read_text())
SUM, TW, ME, PW = RES["summary"], RES["this_week"], RES["my_week"], RES["week_before_recount"]
WO = RES["without_my_folders"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
DAYS = [("Sun", 22), ("Mon", 23), ("Tue", 24), ("Wed", 25), ("Thu", 26), ("Fri", 27), ("Sat", 28)]
# which of the ten weekly folders are the STEM / AI-in-finance films (weekly-hours/README.md)
STEM = ("deep-hedging", "fraud-accuracy-trap", "backtest-mirage", "why-did-the-ai-say-no", "ai-sells-a-big-order")


def T(s, size=30, color=INK, font=SANS, weight="NORMAL"):
    """Text built at 2x and scaled down; colour set after construction (see the 2026-11-22 notes)."""
    return Text(s, font=font, font_size=size * 2, weight=weight).scale(0.5).set_color(color)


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


def chip(text, fill=TEAL, color=ON_DARK, size=26):
    t = T(text, size, color, SANS, "BOLD")
    r = RoundedRectangle(corner_radius=0.2, width=t.width + 0.4, height=t.height + 0.26, fill_color=fill,
                         fill_opacity=1, stroke_width=0)
    t.move_to(r)
    return VGroup(r, t)


def day_strip(y=1.45):
    """Sun 22 ... Sat 28 chips; returns (group, {day_number: (fill, label)})."""
    w, gap = 1.62, 0.18
    x0 = -6.25 + w / 2
    g, parts = VGroup(), {}
    for i, (dname, dn) in enumerate(DAYS):
        x = x0 + i * (w + gap)
        gh = ghost(w, 0.62, r=0.12, sw=2).move_to([x, y, 0])
        fill = card(w, 0.62, TEAL, r=0.12).move_to([x, y, 0]).set_opacity(0)
        lab = T(f"{dname} {dn}", 28, INK).move_to([x, y, 0])
        g.add(gh, fill, lab)
        parts[dn] = (fill, lab)
    return g, parts


def light(parts, dn):
    fill, lab = parts[dn]
    return [fill.animate.set_opacity(1), lab.animate.set_color(ON_DARK)]


def logo(height):
    return ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(height)


# ── B20: Monday 23 Nov, build day ─────────────────────────────────────────────
class B20_Monday(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("MONDAY 23 NOV · BUILD DAY", "Two videos, after a wiped machine")
        strip, parts = day_strip()
        lx, lw = -6.25, 3.9
        lcard = card(lw, 3.55).move_to([lx + lw / 2, -0.95, 0])
        lg = ghost(lw, 3.55).move_to(lcard)
        l1 = T("first", 28, MUTED).move_to([lx + 0.3, 0.45, 0], aligned_edge=LEFT)
        l2 = T("build machine", 34, ACCENT, SANS, "BOLD").move_to([lx + 0.3, -0.1, 0], aligned_edge=LEFT)
        l3 = T("wiped", 34, ACCENT, SANS, "BOLD").move_to([lx + 0.3, -0.58, 0], aligned_edge=LEFT)
        l4 = T("toolkit", 34, INK).move_to([lx + 0.3, -1.3, 0], aligned_edge=LEFT)
        l5 = T("reinstalled", 34, INK).move_to([lx + 0.3, -1.78, 0], aligned_edge=LEFT)
        films = [("How an AI Sells a Big Order", "STEM · AI in finance"),
                 ("What a Finished Folder Looks Like", "progress update")]
        fx, fw = -2.05, 8.3
        fcards = []
        for i, (title, kind) in enumerate(films):
            y = 0.0 - i * 1.85
            f = card(fw, 1.6).move_to([fx + fw / 2, y, 0])
            g = ghost(fw, 1.6).move_to(f)
            t = fit(T(title, 40, INK, SERIF), fw - 0.6).move_to([fx + 0.3, y + 0.32, 0], aligned_edge=LEFT)
            k = T(kind, 26, MUTED).move_to([fx + 0.3, y - 0.3, 0], aligned_edge=LEFT)
            chips = VGroup(chip("16:9 4K"), chip("9:16 Short")).arrange(RIGHT, buff=0.2)
            chips.move_to([fx + fw - 0.3, y - 0.3, 0], aligned_edge=RIGHT)
            fcards.append((g, VGroup(f, t, k, chips)))
        src = T("Source: each folder's BUILD-LOG.md says “built 2026-11-23”", 26, MUTED)
        fit(src, 12.4).move_to([-6.25, -3.05, 0], aligned_edge=LEFT)
        self.add(head, strip, lg, fcards[0][0], fcards[1][0])
        c.until("Monday the twenty-third")
        c.run(*light(parts, 23), rt=0.6)
        c.until("had been wiped")
        c.run(FadeIn(lcard), FadeIn(l1), FadeIn(l2), FadeIn(l3), rt=0.7)
        c.until("reinstalled")
        c.run(FadeIn(l4), FadeIn(l5), rt=0.6)
        c.until("How an AI Sells")
        c.run(FadeIn(fcards[0][1], shift=UP * 0.1), rt=0.6)
        c.until("What a Finished")
        c.run(FadeIn(fcards[1][1], shift=UP * 0.1), rt=0.6)
        c.until("Each is a 4K")
        c.run(FadeIn(src), rt=0.6)
        c.pad()


# ── B30: Tuesday 24 Nov, the pull request ─────────────────────────────────────
class B30_Tuesday(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header(f"TUESDAY 24 NOV · PULL REQUEST #{ME['pr']}", "My folder went on the record")
        strip, parts = day_strip()
        bx0, bx1, by = -6.25, 6.25, 0.25

        def BX(hhmm):
            h, m = map(int, hhmm.split(":"))
            return bx0 + (h + m / 60) / 24 * (bx1 - bx0)

        track = Rectangle(width=bx1 - bx0, height=0.34, fill_color=PANEL, fill_opacity=1, stroke_width=0)
        track.move_to([(bx0 + bx1) / 2, by, 0])
        tg = Rectangle(width=bx1 - bx0, height=0.34, stroke_color=GHOST, stroke_width=2).move_to(track)
        hrs = VGroup(*[T(f"{h:02d}:00", 26, MUTED).move_to([BX(f"{h}:00"), by - 0.42, 0]) for h in (12, 18)])
        utc = T("Tue 24 Nov, UTC", 26, MUTED).move_to([bx0, by - 0.42, 0], aligned_edge=LEFT)
        o, m = ME["opened_utc"][-5:], ME["merged_utc"][-5:]
        span = Rectangle(width=BX(m) - BX(o), height=0.34, fill_color=TEAL, fill_opacity=1, stroke_width=0)
        span.move_to([(BX(o) + BX(m)) / 2, by, 0])
        ot = Line([BX(o), by - 0.3, 0], [BX(o), by + 0.3, 0], color=ACCENT, stroke_width=7)
        mt = Line([BX(m), by - 0.3, 0], [BX(m), by + 0.3, 0], color=ACCENT, stroke_width=7)
        ol = T(f"opened {o}", 30, ACCENT, SANS, "BOLD").move_to([BX(o), by + 0.52, 0])
        ml = T(f"merged {m}", 30, ACCENT, SANS, "BOLD").move_to([BX(m), by + 0.52, 0])

        folders = sorted(f.split("/")[-1] for f in ME["weekly_folders_on_main"])
        dates = sorted({f[:10] for f in folders})
        gx0, gw = -3.9, 1.9
        row_y = {"stem": -1.35, "prog": -2.0}
        rl1 = T("STEM / AI", 28, INK).move_to([-6.25, row_y["stem"], 0], aligned_edge=LEFT)
        rl2 = T("progress", 28, INK).move_to([-6.25, row_y["prog"], 0], aligned_edge=LEFT)
        cols = VGroup()
        chips_, ghosts_ = VGroup(), VGroup()
        for j, d in enumerate(dates):
            x = gx0 + gw / 2 + j * (gw + 0.08)
            dd = date.fromisoformat(d)
            cols.add(T(dd.strftime("%b ") + str(dd.day), 26, MUTED).move_to([x, -0.82, 0]))
            for f in folders:
                if f.startswith(d):
                    y = row_y["stem"] if any(s in f for s in STEM) else row_y["prog"]
                    ghosts_.add(ghost(gw, 0.5, r=0.1, sw=2).move_to([x, y, 0]))
                    chips_.add(RoundedRectangle(corner_radius=0.1, width=gw, height=0.5, fill_color=TEAL,
                                                fill_opacity=1, stroke_width=0).move_to([x, y, 0]))
        facts = T(f"{len(folders)} weekly folders · {ME['pr_commits']} commits · {ME['changed_files']} files",
                  28, INK).move_to([-6.25, -2.85, 0], aligned_edge=LEFT)
        self.add(head, strip, track, tg, hrs, utc, rl1, rl2, ghosts_, cols)
        c.until("Tuesday the twenty-fourth")
        c.run(*light(parts, 24), rt=0.6)
        c.until("opened at")
        c.run(Create(ot), FadeIn(ol), rt=0.6)
        c.until("was merged")
        c.run(GrowFromEdge(span, LEFT), rt=1.0)
        c.run(Create(mt), FadeIn(ml), rt=0.5)
        c.until("It carried")
        c.run(LaggedStart(*[FadeIn(ch, scale=0.8) for ch in chips_], lag_ratio=0.12), rt=1.3)
        c.run(FadeIn(facts), rt=0.5)
        c.pad()


# ── B40: renewal report, and what rests on my own account ─────────────────────
class B40_Renewal(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header("24–25 NOV · RENEWAL REPORT", "On the record, and on my word")
        lx, lw, cy, ch = -6.25, 5.9, -0.55, 3.9
        lcard = card(lw, ch).move_to([lx + lw / 2, cy, 0])
        lgh = ghost(lw, ch).move_to(lcard)
        top = cy + ch / 2
        t1 = T("Renewal report", 44, INK, SERIF).move_to([lx + 0.35, top - 0.5, 0], aligned_edge=LEFT)
        ren = [f for f in ME["renewal_files"] if "renewal-request" in f and f.endswith(".md") and f != "README.md"][0]
        t2 = T("renewal-requests/", 26, MUTED, MONO).move_to([lx + 0.35, top - 1.1, 0], aligned_edge=LEFT)
        t3 = fit(T(ren, 26, MUTED, MONO), lw - 0.7).move_to([lx + 0.35, top - 1.45, 0], aligned_edge=LEFT)
        t4 = fit(T("hours table: 20 h each week", 28, INK), lw - 0.7).move_to([lx + 0.35, top - 2.15, 0], aligned_edge=LEFT)
        t5 = T("(my own figures)", 26, MUTED).move_to([lx + 0.35, top - 2.55, 0], aligned_edge=LEFT)
        t6 = chip(f"in pull request #{ME['pr']}").move_to([lx + 0.35, top - 3.3, 0], aligned_edge=LEFT)

        rx, rw = 0.35, 5.9
        dash = DashedVMobject(RoundedRectangle(corner_radius=0.16, width=rw, height=ch, stroke_color=ACCENT,
                                               stroke_width=4), num_dashes=60).move_to([rx + rw / 2, cy, 0])
        rgh = ghost(rw, ch).move_to(dash)
        r1 = T("My own account", 44, ACCENT, SERIF).move_to([rx + 0.35, top - 0.5, 0], aligned_edge=LEFT)
        r2 = T("no file in the repository", 26, MUTED).move_to([rx + 0.35, top - 1.05, 0], aligned_edge=LEFT)
        r3 = T("video and code reviews", 30, INK, SANS, "BOLD").move_to([rx + 0.35, top - 1.75, 0], aligned_edge=LEFT)
        r4 = T("Raman Effect and AI+1", 30, INK).move_to([rx + 0.35, top - 2.2, 0], aligned_edge=LEFT)
        # 13 Dec: corrected at Boopesh's request: no PM meeting that week (the earlier lines said he presented)
        r5 = T("No meeting with my PM", 30, INK, SANS, "BOLD").move_to([rx + 0.35, top - 2.9, 0], aligned_edge=LEFT)
        r6 = T("this week · nothing presented", 27, INK).move_to([rx + 0.35, top - 3.35, 0], aligned_edge=LEFT)
        self.add(head, lgh, rgh)
        c.until("I wrote my renewal")
        c.run(FadeIn(lcard), FadeIn(t1), FadeIn(t2), FadeIn(t3), rt=0.7)
        c.until("an hours table")
        c.run(FadeIn(t4), FadeIn(t5), FadeIn(t6), rt=0.6)
        c.until("My video and code")
        c.run(Create(dash), FadeOut(rgh), FadeIn(r1), FadeIn(r2), rt=0.8)
        c.run(FadeIn(r3), FadeIn(r4), rt=0.6)
        c.until("no meeting with my")
        c.run(FadeIn(r5), FadeIn(r6), rt=0.6)
        c.pad()


# ── B50: the whole repository that week ───────────────────────────────────────
class B50_Repo(Scene):
    def construct(self):
        c = Clock(self, "B50")
        head = header("FELLOWS REPO · SUN 22 – SAT 28 NOV · NEW YORK TIME", "The whole repository that week")
        stats = [(SUM["merged_prs"], "merged PRs", f"{SUM['squash_merges']} squash merges", TEAL),
                 (SUM["new_work_folders"], "new work folders", f"from {SUM['fellows']} fellows", TEAL),
                 (SUM["frictional_logs"], "with a frictional log", f"of {SUM['new_work_folders']} folders", ACCENT)]
        xs = [-4.2, 0.0, 4.2]
        ghosts_, fills = [], []
        for (n, lab, sub, col), x in zip(stats, xs):
            g = ghost(3.95, 3.1).move_to([x, 0.05, 0])
            f = card(3.95, 3.1).move_to([x, 0.05, 0])
            num = T(str(n), 120, col, SERIF).move_to([x, 0.55, 0])
            lb = fit(T(lab, 30, INK), 3.6).move_to([x, -0.6, 0])
            sb = fit(T(sub, 26, MUTED), 3.6).move_to([x, -1.05, 0])
            ghosts_.append(g)
            fills.append(VGroup(f, num, lb, sb))
        m1 = T("PR = a “Merge pull request #N” on main, or a squash merge “(#N)”", 26, MUTED)
        m2 = T("work folder = a new dated fellows/ folder, week start vs week end", 26, MUTED)
        meth = VGroup(m1, m2).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        fit(meth, 12.45).move_to([0, -2.6, 0]).align_to(np.array([-6.25, 0, 0]), LEFT)
        self.add(head, *ghosts_)
        c.run(FadeIn(meth), rt=0.6)
        for i, phrase in enumerate(["pull requests merged", "new dated work folders", "sixty-eight"]):
            c.until(phrase)
            c.run(FadeIn(fills[i], shift=UP * 0.1), rt=0.6)
        c.pad()


# ── B60: the date in the folder name ──────────────────────────────────────────
class B60_Dates(Scene):
    def construct(self):
        c = Clock(self, "B60")
        head = header("THE DATE IN EACH NEW FOLDER'S NAME", "Work often arrives late")
        rows = sorted(TW["folders"], key=lambda r: (r["name_date"], r["folder"]))
        size, gap, ncol = 0.44, 0.09, 11
        gx0, gy0 = -6.25 + size / 2, 1.05
        sq, gh, mine = VGroup(), VGroup(), VGroup()
        for i, r in enumerate(rows):
            x = gx0 + (i % ncol) * (size + gap)
            y = gy0 - (i // ncol) * (size + gap)
            gh.add(Square(size, stroke_color=GHOST, stroke_width=1.5).move_to([x, y, 0]))
            col = ACCENT if r["name_date_vs_week"] == "before" else TEAL
            sq.add(Square(size, fill_color=col, fill_opacity=1, stroke_width=0).move_to([x, y, 0]))
            if r["fellow"] == "boopesh-m" and r["name_date_vs_week"] == "before":
                mine.add(Square(size + 0.1, stroke_color=INK, stroke_width=5).move_to([x, y, 0]))
        before = [s for s, r in zip(sq, rows) if r["name_date_vs_week"] == "before"]
        inside = [s for s, r in zip(sq, rows) if r["name_date_vs_week"] != "before"]
        nb, nf = SUM["name_dated_before_week"], SUM["new_work_folders"]
        rx = 0.75
        big = T(f"{nb} of {nf}", 88, ACCENT, SERIF).move_to([rx, 0.75, 0], aligned_edge=LEFT)
        bl = T("dated before the week", 32, INK).move_to([rx, -0.05, 0], aligned_edge=LEFT)
        il = VGroup(Square(0.3, fill_color=TEAL, fill_opacity=1, stroke_width=0),
                    T(f"{SUM['name_dated_inside_week']} dated inside the week", 28, INK)).arrange(RIGHT, buff=0.18)
        il.move_to([rx, -0.7, 0], aligned_edge=LEFT)
        ml = VGroup(Square(0.34, stroke_color=INK, stroke_width=5),
                    T(f"{ME['new_work_folders_this_week_by_name_date']['before']} of the {nb} are mine", 28, INK,
                      SANS, "BOLD")).arrange(RIGHT, buff=0.18)
        ml.move_to([rx, -1.3, 0], aligned_edge=LEFT)
        f1 = T(f"without my folders: {WO['name_date_vs_week']['before']} of {WO['new_work_folders']}", 26, MUTED)
        f2 = T(f"the week before: {PW['name_date_vs_week']['before']} of {PW['new_work_folders']}", 26, MUTED)
        foot = VGroup(f1, f2).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        fit(foot, 6.15 - rx).move_to([rx, -2.25, 0], aligned_edge=LEFT)
        self.add(head, gh)
        c.until("the date in each")
        c.run(LaggedStart(*[FadeIn(s) for s in inside], lag_ratio=0.02), FadeIn(il), rt=1.0)
        c.until("carry a date from before")
        c.run(LaggedStart(*[FadeIn(s) for s in before], lag_ratio=0.01), FadeIn(big), FadeIn(bl), rt=1.2)
        c.until("Eight of those")
        c.run(Create(mine), FadeIn(ml), FadeIn(foot), rt=0.8)
        c.pad()


# ── B70: dark takeaway ────────────────────────────────────────────────────────
class B70_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B70", bg=DARK)
        head = header("TAKEAWAY", "Put it on the record", dark=True)
        mx, my = -3.6, -0.35
        mcard = RoundedRectangle(corner_radius=0.16, width=4.6, height=2.9, stroke_color=MUTED_DARK,
                                 stroke_width=4, fill_color=DARK_PANEL, fill_opacity=1).move_to([mx, my, 0])
        m1 = T("a video on", 34, ON_DARK, SERIF).move_to([mx, my + 0.4, 0])
        m2 = T("one machine", 34, ON_DARK, SERIF).move_to([mx, my - 0.15, 0])
        m3 = T("easy to lose", 28, MUTED_DARK).move_to([mx, my - 0.85, 0])
        machine = VGroup(mcard, m1, m2, m3)
        rx, rw = 0.6, 5.6
        recs = VGroup()
        for i, s in enumerate(["a dated folder", "a pull request", "a log"]):
            y = 0.75 - i * 1.0
            r = card(rw, 0.8, DARK_PANEL).move_to([rx + rw / 2, y, 0])
            t = T(s, 34, ON_DARK, SANS, "BOLD").move_to([rx + 0.35, y, 0], aligned_edge=LEFT)
            recs.add(VGroup(r, t))
        rgh = ghost(rw, 2.8, GHOST_DARK).move_to([rx + rw / 2, -0.25, 0])
        b1 = T("This video is a backfill for 22–28 Nov 2026, made on 7 Dec 2026.", 30, MUTED_DARK)
        fit(b1, 12.4).move_to([-6.25, -2.75, 0], aligned_edge=LEFT)
        self.add(head, rgh)
        c.run(FadeIn(machine), rt=0.7)
        c.until("easy to lose")
        c.run(machine.animate.set_opacity(0.35), rt=1.0)
        c.until("A dated folder")
        c.run(FadeOut(rgh), LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in recs], lag_ratio=0.3), rt=1.2)
        c.until("this video itself")
        c.run(FadeIn(b1), rt=0.7)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = T("Getting on the Record", 66, INK, SERIF).move_to([0, 2.5, 0])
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
            T(f"Data: humanitarians-youtube @ {RES['ref'][:8]}, code/week_stats.py", 26, MUTED),
            T("Backfill for 22–28 Nov 2026, made on 7 Dec 2026", 26, MUTED),
        ).arrange(DOWN, buff=0.16).move_to([0, -2.3, 0])
        fit(cr, 12.4)
        self.add(title)
        c.run(FadeIn(lg, shift=UP * 0.2), FadeIn(handle), rt=0.7)
        c.run(FadeIn(cr), rt=0.5)
        c.until("please subscribe")
        c.run(FadeIn(pill_g, scale=1.15), rt=0.5)
        c.run(pill_g.animate.scale(0.94), rt=0.2)
        c.run(pill_g.animate.scale(1 / 0.94), rt=0.2)
        c.pad()
