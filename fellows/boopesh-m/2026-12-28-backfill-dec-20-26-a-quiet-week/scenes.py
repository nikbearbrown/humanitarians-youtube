"""scenes.py -- Manim scenes for "A Quiet Week, On the Record" (16:9, Boopesh M., week 11 progress, BACKFILL).
Week covered: Sun 20 - Sat 26 Dec 2026. Built: Mon 28 Dec 2026, New York time (after the week ended).

House look: cream ground, mono kicker over a serif headline top-left, PANEL cards, teal data,
the accent for the one thing that matters, one dark lesson beat (B70), Manim outro (B90).

THE RECEIPT: every number and time is read at render time from code/results.json, written by
code/week_stats.py (origin/main @ 016ac45b + GitHub's saved PR and activity records). Boopesh's
own items (results.json "stated") are labelled as his own account. No fellow other than Boopesh
is named: not his PM, not the makers of the videos he reviewed.

TIMING: a beat's length is its measured narration (actual_duration_s; estimated_duration_s
until audio exists). Cues sit at a phrase's character position in the narration.
"""
import json
from datetime import datetime, timedelta
from pathlib import Path

from manim import *

_REEL = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-28-backfill-dec-20-26-a-quiet-week")
HERE = Path(__file__).resolve().parent
if not (HERE / "code" / "results.json").is_file():      # Gate A/W run an isolated copy
    HERE = _REEL

RES = json.loads((HERE / "code" / "results.json").read_text())
ME, ST = RES["me"], RES["stated"]
P650, P699 = ME["650"], ME["699"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
WEEK0 = datetime(2026, 12, 20)


def T(s, size=30, color=INK, font=SANS, weight="NORMAL"):
    """Text built at 2x and scaled down; colour set after construction."""
    return Text(s, font=font, font_size=size * 2, weight=weight).scale(0.5).set_color(color)


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


def ny(s):
    """'Mon 2026-12-28 17:34 EST' -> datetime (naive, New York wall clock)"""
    return datetime.strptime(s[:20], "%a %Y-%m-%d %H:%M")


def hm(dt):
    return f"{dt.hour % 12 or 12}:{dt.minute:02d} " + ("pm" if dt.hour >= 12 else "am")


def dlabel(dt):
    return dt.strftime("%a ") + str(dt.day) + dt.strftime(" %b")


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
    h = fit(T(title, 54, ON_DARK if dark else INK, SERIF), 12.2)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
    g.to_corner(UL, buff=0.85)
    return g


def card(w, h, color=PANEL, r=0.16):
    return RoundedRectangle(corner_radius=r, width=w, height=h, fill_color=color, fill_opacity=1, stroke_width=0)


def ghost(w, h, color=GHOST, r=0.16, sw=2.5):
    return RoundedRectangle(corner_radius=r, width=w, height=h, stroke_color=color, stroke_width=sw, fill_opacity=0)


def stripe_for(c, color=ACCENT):
    s = Rectangle(width=0.12, height=c.height, fill_color=color, fill_opacity=1, stroke_width=0)
    return s.move_to(c.get_left() + RIGHT * 0.06)


def logo(h):
    return ImageMobject(str(HERE / "assets" / "hai-logo-1-ink.png")).scale_to_fit_height(h)


def prs_by_day():
    """[(datetime, count)] for Sun 20 .. Sat 26 Dec, in date order."""
    out = []
    for k in range(7):
        d = WEEK0 + timedelta(days=k)
        out.append((d, RES["prs_by_day"][d.strftime("%a %m-%d")]))
    assert sum(n for _, n in out) == RES["merged_prs"]
    return out


# ── B20: nothing of mine reached main ─────────────────────────────────────────
class B20_NothingOnMain(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("WEEK 11 · SUN 20 – SAT 26 DEC 2026 · NEW YORK TIME", "Nothing of mine reached main")
        x0, x1 = -5.6, 5.6
        per_day = (x1 - x0) / 7
        base, unit = -0.45, 0.22
        days = prs_by_day()
        bars, nums, ghosts, labs = [], [], [], []
        top = max(n for _, n in days)
        for k, (d, n) in enumerate(days):
            x = x0 + per_day * (k + 0.5)
            h = max(n * unit, 0.04)
            bars.append(Rectangle(width=per_day * 0.55, height=h, fill_color=TEAL, fill_opacity=1, stroke_width=0)
                        .move_to([x, base + h / 2, 0]))
            ghosts.append(Rectangle(width=per_day * 0.55, height=top * unit, stroke_color=GHOST, stroke_width=2,
                                    fill_opacity=0).move_to([x, base + top * unit / 2, 0]))
            nums.append(T(str(n), 30, INK, SANS, "BOLD").move_to([x, base + h + 0.25, 0]))
            labs.append(T(d.strftime("%a ") + str(d.day), 26, MUTED).move_to([x, base - 0.33, 0]))
        axis = Line([x0, base, 0], [x1, base, 0], color=INK, stroke_width=3)
        cap = fit(T(f"pull requests merged into main, whole repository: {RES['merged_prs']} · "
                    f"{RES['main_updates_in_window']} updates to main in all", 26, TEAL, SANS, "BOLD"), 11.2)
        cap.move_to([x0, -1.3, 0], aligned_edge=LEFT)
        lane = card(11.2, 0.85).move_to([0, -2.2, 0])
        lane_g = ghost(11.2, 0.85).move_to(lane)
        me_lab = T("my folder · fellows/boopesh-m", 30, INK, MONO, "BOLD").move_to([x0 + 0.3, -2.2, 0],
                                                                                 aligned_edge=LEFT)
        zero = T(f"{RES['my_folder_changes_in_window']} changes", 34, ACCENT, SANS, "BOLD").move_to(
            [x1 - 0.3, -2.2, 0], aligned_edge=RIGHT)
        src = fit(T(f"GitHub's record of every update to main · my folder checked at "
                    f"{RES['my_folder_snapshots_checked']} snapshots (start + each update)", 24, MUTED), 11.2)
        src.move_to([x0, -3.05, 0], aligned_edge=LEFT)

        self.add(head, axis, *labs, *ghosts, lane_g)
        c.until("main changed")
        c.run(*[FadeOut(g) for g in ghosts],
              LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.15),
              LaggedStart(*[FadeIn(n) for n in nums], lag_ratio=0.15), rt=1.6)
        c.run(FadeIn(cap), rt=0.4)
        c.until("Claude checked my folder")
        ul = Line(lane.get_corner(DL) + DOWN * 0.1, lane.get_corner(DR) + DOWN * 0.1, color=INK, stroke_width=4)
        c.run(FadeOut(lane_g), FadeIn(lane), FadeIn(me_lab), Create(ul), FadeIn(src), rt=0.8)
        c.until("It did not change once")
        c.run(FadeIn(zero, scale=1.2), rt=0.5)
        c.pad()


# ── B30: my week, my own account (reviews and hours) ─────────────────────────
class B30_Reviews(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("MY WEEK · 20–26 DEC · CHRISTMAS WEEK", "Videos reviewed, by my own account")
        rv = ST["reviews"]
        ys = [0.95, -0.25, -1.45]
        cards, ghosts, txt = [], [], []
        for r, y in zip(rv, ys):
            cards.append(card(7.4, 1.0).move_to([-2.5, y, 0]))
            ghosts.append(ghost(7.4, 1.0).move_to([-2.5, y, 0]))
            row = T(f"row {r['row']}", 24, MUTED, MONO, "BOLD").move_to([-6.0, y + 0.25, 0], aligned_edge=LEFT)
            title = fit(T(r["title"], 34, INK, SERIF), 4.6).move_to([-6.0, y - 0.15, 0], aligned_edge=LEFT)
            n = T(f"{r['videos']} videos", 30, TEAL, SANS, "BOLD").move_to([1.0, y + (0.16 if r["verdict"] else 0), 0],
                                                                         aligned_edge=RIGHT)
            g = VGroup(row, title, n)
            if r["verdict"]:
                g.add(T(r["verdict"], 24, ACCENT, SANS, "BOLD").move_to([1.0, y - 0.22, 0], aligned_edge=RIGHT))
            txt.append(g)
        tiles = []
        for (num, l1, l2), y in zip(((ST["review_videos_total"], "videos reviewed", f"rows {ST['review_rows'].replace('-', '–')}"),
                                     (ST["hours"], "hours", "review and video work")), (0.65, -1.15)):
            t = card(4.2, 1.6).move_to([4.0, y, 0])
            tg = ghost(4.2, 1.6).move_to(t)
            nm = T(str(num), 72, INK, SERIF).move_to([2.75, y, 0])
            lb = VGroup(T(l1, 28, INK, SANS, "BOLD"), T(l2, 24, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            fit(lb, 2.5)
            lb.move_to([3.45, y, 0], aligned_edge=LEFT)
            tiles.append((t, tg, nm, lb))
        band = card(12.4, 0.75, PANEL).move_to([0, -2.75, 0])
        band_g = ghost(12.4, 0.75).move_to(band)
        own = VGroup(T("MY OWN ACCOUNT", 26, ACCENT, MONO, "BOLD"),
                     T("logged in the team's video review log, not in this repository", 24, MUTED)).arrange(
            RIGHT, buff=0.35)
        fit(own, 11.8).move_to(band)
        stripe = stripe_for(band)

        self.add(head, *ghosts, *[tg for _, tg, _, _ in tiles], band_g)
        c.until("my own account")
        c.run(FadeOut(band_g), FadeIn(band), GrowFromEdge(stripe, UP), FadeIn(own), rt=0.7)
        c.until("rows fifty-one")
        t, tg, nm, lb = tiles[0]
        c.run(FadeOut(tg), FadeIn(t), FadeIn(nm, shift=UP * 0.15), FadeIn(lb), rt=0.6)
        for k, phrase in enumerate(("videos of STEM", "of From Rules", "of Why AI")):
            c.until(phrase)
            c.run(FadeOut(ghosts[k]), FadeIn(cards[k]), FadeIn(txt[k]), rt=0.6)
        c.until("In all")
        t, tg, nm, lb = tiles[1]
        c.run(FadeOut(tg), FadeIn(t), FadeIn(nm), FadeIn(lb), rt=0.3)
        c.pad()


# ── B40: what did not happen ──────────────────────────────────────────────────
class B40_NotDone(Scene):
    def construct(self):
        c = Clock(self, "B40")
        head = header("WHAT DID NOT HAPPEN · 20–26 DEC", "No meeting, no presentation, no video")
        items = [("No meeting with my new PM", "my own account", 1.05),
                 ("No presentation", "my week 10 slides are still not presented · my own account", -0.05),
                 ("No video made during the week", "both week 11 videos were built after it", -1.15)]
        cards, txt, ghosts, stripes = [], [], [], []
        for a, b, y in items:
            cards.append(card(8.4, 0.95).move_to([-2.0, y, 0]))
            ghosts.append(ghost(8.4, 0.95).move_to([-2.0, y, 0]))
            stripes.append(stripe_for(cards[-1]))
            txt.append(VGroup(T(a, 34, INK, SERIF).move_to([-5.95, y + 0.17, 0], aligned_edge=LEFT),
                              fit(T(b, 24, MUTED), 7.9).move_to([-5.95, y - 0.22, 0], aligned_edge=LEFT)))
        cross = VGroup(*[T("0", 54, ACCENT, SERIF).move_to([3.0, y, 0]) for _, _, y in items])
        cross_l = VGroup(T("meetings", 24, MUTED), T("presentations", 24, MUTED), T("videos made", 24, MUTED))
        for t_, (_, _, y) in zip(cross_l, items):
            t_.move_to([3.45, y, 0], aligned_edge=LEFT)
        built = card(12.4, 1.2, TEAL).move_to([0, -2.6, 0])
        built_g = ghost(12.4, 1.2).move_to(built)
        bt = VGroup(T(f"Built Mon 28 Dec 2026: these two videos (backfill)", 30, ON_DARK, SANS, "BOLD"),
                    T("the build machine was reset; the video toolkit was reinstalled that day", 26, ON_DARK)
                    ).arrange(DOWN, buff=0.12)
        fit(bt, 11.8).move_to(built)

        self.add(head, *ghosts, built_g)
        for k, phrase in enumerate(("I did not meet", "I did not present", "No video was made")):
            c.until(phrase)
            c.run(FadeOut(ghosts[k]), FadeIn(cards[k]), GrowFromEdge(stripes[k], UP), FadeIn(txt[k]),
                  FadeIn(cross[k]), FadeIn(cross_l[k]), rt=0.6)
        c.until("These two videos")
        c.run(FadeOut(built_g), FadeIn(built), FadeIn(bt), rt=0.7)
        c.pad()


# ── B50: two reports, two times ───────────────────────────────────────────────
class B50_TwoReports(Scene):
    def construct(self):
        c = Clock(self, "B50")
        head = header("WHEN EACH REPORT REACHED MAIN · NEW YORK TIME", "Inside the week, and two days after")
        x0, x1 = -6.0, 6.0
        per = (x1 - x0) / 9

        def strip(start, y, label, n_after):
            cells, labs = VGroup(), VGroup()
            for k in range(7 + n_after):
                d = start + timedelta(days=k)
                x = x0 + per * (k + 0.5)
                if k < 7:
                    cells.add(RoundedRectangle(corner_radius=0.08, width=per - 0.08, height=0.72, fill_color=PANEL,
                                               fill_opacity=1, stroke_width=0).move_to([x, y, 0]))
                else:
                    cells.add(RoundedRectangle(corner_radius=0.08, width=per - 0.08, height=0.72,
                                               stroke_color=GHOST, stroke_width=2, fill_opacity=0).move_to([x, y, 0]))
                labs.add(T(d.strftime("%a ") + str(d.day), 24, INK if k < 7 else MUTED).move_to([x, y, 0]))
            lab = T(label, 26, MUTED, MONO, "BOLD").move_to([x0, y + 0.62, 0], aligned_edge=LEFT)
            extra = VGroup()
            if n_after:
                extra.add(T("after the week", 24, MUTED).move_to([x0 + per * (7 + n_after / 2), y + 0.62, 0]))
            return cells, labs, lab, extra

        def ring(start, y, when, color):
            k = (when.date() - start.date()).days
            return RoundedRectangle(corner_radius=0.1, width=per - 0.02, height=0.8, stroke_color=color,
                                    stroke_width=7, fill_opacity=0).move_to([x0 + per * (k + 0.5), y, 0])

        s10, s11 = datetime(2026, 12, 13), WEEK0
        m10, m11 = ny(P650["merged_ny"]), ny(P699["merged_ny"])
        y10, y11 = 1.0, -0.85
        c10, l10, h10, a10 = strip(s10, y10, "WEEK 10 · 13–19 DEC", 0)
        c11, l11, h11, a11 = strip(s11, y11, "WEEK 11 · 20–26 DEC", 2)
        mk10, mk11 = ring(s10, y10, m10, TEAL), ring(s11, y11, m11, ACCENT)
        t10 = T(f"#650 · {dlabel(m10)}, {hm(m10)} · inside its week", 28, TEAL, SANS, "BOLD")
        t10.move_to([mk10.get_right()[0], y10 - 0.68, 0], aligned_edge=RIGHT)
        days_after = P699["calendar_days_after_last_day"]
        t11 = T(f"#699 · {dlabel(m11)}, {hm(m11)} · {days_after} days after the week ended", 28, ACCENT, SANS,
                "BOLD")
        t11.move_to([mk11.get_right()[0], y11 - 0.68, 0], aligned_edge=RIGHT)
        q1 = T(ME["report_20_26_title"].lstrip("# ").replace(" (backfill)", ""), 28, INK, MONO)
        q2 = T("(backfill)", 28, ACCENT, MONO, "BOLD")
        q = VGroup(q1, q2).arrange(RIGHT, buff=0.22)
        box = card(q.width + 0.8, 0.85).move_to([0, -2.4, 0])
        box_g = ghost(q.width + 0.8, 0.85).move_to(box)
        q.move_to(box)
        cap = T("the week 11 report's title line, on main", 24, MUTED).next_to(box, DOWN, buff=0.12)
        g10 = ghost(per * 7, 0.85, r=0.1).move_to([x0 + per * 3.5, y10, 0])
        g11 = ghost(per * 9, 0.85, r=0.1).move_to([0, y11, 0])

        self.add(head, g10, g11, box_g)
        c.until("My week ten report")
        c.run(FadeOut(g10), LaggedStart(*[FadeIn(x) for x in c10], lag_ratio=0.06), FadeIn(l10), FadeIn(h10),
              rt=0.9)
        c.run(Create(mk10), FadeIn(t10), rt=0.6)
        c.until("My week eleven report")
        c.run(FadeOut(g11), LaggedStart(*[FadeIn(x) for x in c11], lag_ratio=0.06), FadeIn(l11), FadeIn(h11),
              FadeIn(a11), rt=0.9)
        c.run(Create(mk11), FadeIn(t11), rt=0.6)
        c.until("labelled backfill")
        c.run(FadeOut(box_g), GrowFromCenter(box), FadeIn(q1), rt=0.5)
        c.run(FadeIn(q2, scale=1.2), FadeIn(cap), rt=0.5)
        c.pad()


# ── B60: the fellows repository that week ─────────────────────────────────────
class B60_Repo(Scene):
    def construct(self):
        c = Clock(self, "B60")
        head = header("THE FELLOWS REPOSITORY · SUN 20 – SAT 26 DEC", "It kept moving through the holiday")
        specs = [(RES["merged_prs"], ["pull requests", "merged into main"], ["all merge commits"]),
                 (RES["new_work_folders"], ["new dated", "work folders"], [f"{RES['fellows_with_work']} fellows"]),
                 (RES["weekly_report_folders"], ["folders named", "week or report"],
                  [f"{RES['weekly_report_fellows']} fellows", "a name check"]),
                 (RES["slides_new"], ["new", "slides.html files"], [f"{RES['slides_new_fellows']} fellows"])]
        assert RES["squash_merges"] == 0
        xs = [-4.6, -1.53, 1.53, 4.6]
        tiles, ghosts, nums, rules_, labs, subs = [], [], [], [], [], []
        for (n, lab, sub), x in zip(specs, xs):
            tiles.append(card(2.9, 3.5).move_to([x, -0.35, 0]))
            ghosts.append(ghost(2.9, 3.5).move_to([x, -0.35, 0]))
            nums.append(T(str(n), 96, INK, SERIF).move_to([x, 0.6, 0]))
            rules_.append(Line([x - 0.95, -0.2, 0], [x + 0.95, -0.2, 0], color=TEAL, stroke_width=5))
            labs.append(fit(VGroup(*[T(s, 28, INK) for s in lab]).arrange(DOWN, buff=0.08), 2.6).move_to(
                [x, -0.8, 0]))
            subs.append([fit(T(s, 26, MUTED), 2.6).move_to([x, -1.45 - 0.38 * j, 0]) for j, s in enumerate(sub)])
        mine = RES["my_prs_merged_in_window"] + RES["my_new_folders_in_window"]
        none = T(f"none of them mine: {len(RES['my_prs_merged_in_window'])} pull requests, "
                 f"{len(RES['my_new_folders_in_window'])} folders from fellows/boopesh-m", 30, ACCENT, SANS, "BOLD")
        assert not mine
        fit(none, 12.0).move_to([-6.0, -2.55, 0], aligned_edge=LEFT)
        none_g = ghost(12.4, 0.6, r=0.1).move_to([0, -2.55, 0])
        foot = fit(T(f"New York time · GitHub's PR and main-activity records + main @ {RES['ref'][:8]}",
                     24, MUTED), 12.0).move_to([-6.0, -3.15, 0], aligned_edge=LEFT)

        self.add(head, *ghosts, none_g, foot)
        cues = ("pull requests", "new dated work folders", "named for a week", "slides dot")
        for k, phrase in enumerate(cues):
            c.until(phrase)
            c.run(FadeOut(ghosts[k]), FadeIn(tiles[k]), FadeIn(nums[k], shift=UP * 0.15), Create(rules_[k]),
                  FadeIn(labs[k]), rt=0.7)
            c.run(*[FadeIn(s) for s in subs[k]], rt=0.3)
        c.until("None of them")
        c.run(FadeOut(none_g), FadeIn(none), rt=0.5)
        c.pad()


# ── B70: the lesson (dark) ────────────────────────────────────────────────────
class B70_Lesson(Scene):
    def construct(self):
        c = Clock(self, "B70", bg=DARK)
        head = header("THE HONEST LESSON", "Record the week inside the week", dark=True)
        rows = [("Recorded during the week", "counts for that week", ON_DARK, 0.85),
                ("Recorded after the week", "labelled backfill", ACCENT, -0.45)]
        cards, gh, txt = [], [], []
        for a, b, col, y in rows:
            cards.append(card(12.0, 1.0, DARK_PANEL).move_to([0, y, 0]))
            gh.append(ghost(12.0, 1.0, GHOST_DARK).move_to([0, y, 0]))
            left = T(a, 34, ON_DARK, SERIF).move_to([-5.7, y, 0], aligned_edge=LEFT)
            arr = Arrow([-0.35, y, 0], [0.55, y, 0], buff=0, color=MUTED_DARK, stroke_width=5,
                        max_tip_length_to_length_ratio=0.3)
            right = T(b, 34, col, SANS, "BOLD").move_to([0.85, y, 0], aligned_edge=LEFT)
            txt.append(VGroup(left, arr, right))
        box = card(12.0, 1.05, ACCENT).move_to([0, -2.35, 0])
        bg_ = ghost(12.0, 1.05, GHOST_DARK).move_to(box)
        rule = fit(T("From now on: my report is up before the Monday standup", 34, ON_DARK, SERIF), 11.4).move_to(box)

        self.add(head, *gh, bg_)
        c.until("The honest lesson")
        c.run(Indicate(head[1], color=ON_DARK, scale_factor=1.03), rt=0.6)
        c.until("In a holiday week")
        c.run(FadeOut(gh[0]), FadeIn(cards[0]), FadeIn(txt[0]), rt=0.6)
        c.run(FadeOut(gh[1]), FadeIn(cards[1]), FadeIn(txt[1]), rt=0.6)
        c.until("So from now on")
        c.run(FadeOut(bg_), FadeIn(box), FadeIn(rule), rt=0.6)
        c.pad()


# ── B80: what is next (from my PM's email of 28 Dec, my own account) ─────────
class B80_Next(Scene):
    def construct(self):
        c = Clock(self, "B80")
        nx = ST["next"]
        first = datetime.strptime(nx["standup_first"], "%Y-%m-%d")
        hh, mm = (int(v) for v in nx["standup_time_eastern"].split(":"))
        when = f"{hh % 12 or 12}{'' if mm == 0 else ':%02d' % mm} {'PM' if hh >= 12 else 'AM'} Eastern"
        head = header("WHAT'S NEXT · MY OWN ACCOUNT OF MY PM'S EMAIL, 28 DEC", "A Monday standup, a report before it")
        su = card(5.1, 2.9, TEAL).move_to([-3.65, 0.05, 0])
        su_g = ghost(5.1, 2.9).move_to(su)
        su_t = VGroup(T("Weekly team standup", 30, ON_DARK, SANS, "BOLD"),
                      T(f"{nx['standup_weekday']}s · {when}", 30, ON_DARK),
                      T(f"from {dlabel(first)} {first.year}", 28, ON_DARK),
                      T("(28 Dec postponed: holiday)", 28, ON_DARK)).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        fit(su_t, 4.7).move_to(su)
        rep = card(6.6, 2.9).move_to([2.8, 0.05, 0])
        rep_g = ghost(6.6, 2.9).move_to(rep)
        rh = VGroup(T("My dated weekly report, live in my folder", 27, INK, SANS, "BOLD"),
                    T(f"before the call · under {nx['report_max_words']} words", 26, MUTED)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.08)
        heads = VGroup(*[VGroup(T(f"{k + 1}", 30, ACCENT, MONO, "BOLD"), T(s_, 30, INK, SANS)).arrange(RIGHT, buff=0.25)
                         for k, s_ in enumerate(nx["report_sections"])]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        body = VGroup(rh, heads).arrange(DOWN, aligned_edge=LEFT, buff=0.28)
        fit(body, 6.3).move_to(rep)
        wk = card(12.4, 1.25).move_to([0, -2.5, 0])
        wk_g = ghost(12.4, 1.25).move_to(wk)
        this = VGroup(T("THIS WEEK · 27 DEC – 2 JAN", 28, ACCENT, MONO, "BOLD"),
                      T(f"intro call with my PM · {nx['this_week_videos']} videos · report · slides", 32, INK)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.12)
        fit(this, 11.8).move_to([-5.9, -2.5, 0], aligned_edge=LEFT)

        self.add(head, su_g, rep_g, wk_g)
        c.until("A weekly team standup")
        ul = Line(su.get_corner(DL) + DOWN * 0.12, su.get_corner(DR) + DOWN * 0.12, color=ACCENT, stroke_width=6)
        c.run(FadeOut(su_g), FadeIn(su), FadeIn(su_t), Create(ul), rt=0.7)
        c.until("Before each call")
        c.run(FadeOut(rep_g), FadeIn(rep), FadeIn(rh), rt=0.6)
        c.run(LaggedStart(*[FadeIn(h_) for h_ in heads], lag_ratio=0.5), rt=1.6)
        c.until("This week there")
        c.run(FadeOut(wk_g), FadeIn(wk), FadeIn(this), rt=0.6)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = T("A Quiet Week, On the Record", 66, INK, SERIF).move_to([0, 2.5, 0])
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
            T("Backfill · week covered 20–26 Dec 2026 · built Mon 28 Dec 2026, New York", 26, MUTED),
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
