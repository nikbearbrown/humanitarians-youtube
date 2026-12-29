"""short/scenes.py -- native 9:16 Manim scenes for "A Quiet Week, On the Record" (Short, Boopesh M., week 11,
BACKFILL). Week covered: Sun 20 - Sat 26 Dec 2026. Built after the week ended (dates in README.md /
BUILD-LOG.md); at Boopesh's request no build date and no week 11 merge date appear on screen.

Its own layout, never a crop of the 16:9: frame 4.5 x 8 units, content between y = 3.3 and
y = -2.5. Every number and time is read at render time from ../code/results.json
(code/week_stats.py, run twice -> identical). No fellow other than Boopesh is named; his PM is
not named. B20 is Boopesh's own account.
"""
from manim import *
from pathlib import Path
from datetime import datetime, timedelta
import json

config.frame_width = 4.5
config.frame_height = 8.0

_SHORT = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/2026-12-28-backfill-dec-20-26-a-quiet-week/short")
HERE = Path(__file__).resolve().parent
if not (HERE / "beat_sheet.json").is_file() or not (HERE.parent / "code" / "results.json").is_file():
    HERE = _SHORT                                         # Gate A/W run an isolated copy

RES = json.loads((HERE.parent / "code" / "results.json").read_text())
ST = RES["stated"]
P699 = RES["me"]["699"]
BEATS = {b["beat_id"]: b for b in json.loads((HERE / "beat_sheet.json").read_text())["beats"]}

BG = "#FAF9F5"; INK = "#2B2A26"; MUTED = "#6F6A5E"; PANEL = "#EEEADF"
DARK = "#2B2A26"; ON_DARK = "#F5F1E8"; ACCENT = "#A64B2A"; TEAL = "#1F4E5F"
GHOST = "#A39A88"; GHOST_DARK = "#5E544C"; DARK_PANEL = "#3A3833"; MUTED_DARK = "#C9C1B1"
SERIF = "EB Garamond"; SANS = "Inter"; MONO = "JetBrains Mono"
LX, RX = -1.9, 1.7
CX = (LX + RX) / 2
WEEK0 = datetime(2026, 12, 20)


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
    k = fit(T(kicker, 30, MUTED_DARK if dark else MUTED, MONO, "BOLD"), RX - LX)
    h = fit(T(title, 44, ON_DARK if dark else INK, SERIF), RX - LX)
    g = VGroup(k, h).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    g.move_to([LX, 3.3, 0], aligned_edge=UL)
    return g


def card(w, h, color=PANEL):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, fill_color=color,
                            fill_opacity=1, stroke_width=0)


def ghost(w, h, color=GHOST, sw=2):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=sw)


# ── B10: nothing of mine on main ──────────────────────────────────────────────
class B10_NothingOnMain(Scene):
    def construct(self):
        c = Clock(self, "B10")
        head = header("WEEK 11 · 20–26 DEC", "Nothing on main")
        ys = [2.15 - 0.37 * k for k in range(7)]
        unit = (RX - LX - 1.6) / max(RES["prs_by_day"].values())
        rows, bars, nums, ghosts = VGroup(), [], [], []
        for k, y in enumerate(ys):
            d = WEEK0 + timedelta(days=k)
            n = RES["prs_by_day"][d.strftime("%a %m-%d")]
            rows.add(T(d.strftime("%a ") + str(d.day), 28, INK).move_to([LX, y, 0], aligned_edge=LEFT))
            w = max(n * unit, 0.03)
            bars.append(Rectangle(width=w, height=0.24, fill_color=TEAL, fill_opacity=1, stroke_width=0)
                        .move_to([LX + 1.2, y, 0], aligned_edge=LEFT))
            ghosts.append(Rectangle(width=RX - LX - 1.2, height=0.24, stroke_color=GHOST, stroke_width=1.5,
                                    fill_opacity=0).move_to([LX + 1.2, y, 0], aligned_edge=LEFT))
            nums.append(T(str(n), 28, INK, SANS, "BOLD").next_to(bars[-1], RIGHT, buff=0.08))
        cap = VGroup(T(f"{RES['merged_prs']} pull requests merged", 28, TEAL, SANS, "BOLD"),
                     T(f"{RES['main_updates_in_window']} updates to main in all", 28, MUTED)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.06).move_to([LX, -0.65, 0], aligned_edge=LEFT)
        zero = card(RX - LX, 0.55).move_to([CX, -1.35, 0])
        zg = ghost(RX - LX, 0.55).move_to(zero)
        zt = VGroup(T("my folder:", 32, INK, SANS, "BOLD"),
                    T(f"{RES['my_folder_changes_in_window']} changes", 32, ACCENT, SANS, "BOLD")).arrange(
            RIGHT, buff=0.15).move_to(zero)
        assert not P699["inside_its_week"]          # the date itself is not shown (re-render, Boopesh's request)
        rep = VGroup(T("week 11 report on main (#699)", 28, MUTED),
                     T("after the week ended", 32, INK, SANS, "BOLD"),
                     T("(backfill)", 34, ACCENT, MONO, "BOLD")).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        fit(rep, RX - LX).move_to([LX, -2.25, 0], aligned_edge=LEFT)
        rg = ghost(RX - LX + 0.2, 1.15).move_to([CX, -2.25, 0])

        self.add(head, rows, *ghosts, zg, rg)
        c.until("main changed")
        c.run(*[FadeOut(g) for g in ghosts], LaggedStart(*[GrowFromEdge(b, LEFT) for b in bars], lag_ratio=0.12),
              LaggedStart(*[FadeIn(n) for n in nums], lag_ratio=0.12), rt=1.2)
        c.run(FadeIn(cap), rt=0.4)
        c.until("nothing from my folder")
        c.run(FadeOut(zg), FadeIn(zero), FadeIn(zt), rt=0.5)
        c.until("My week")
        c.run(FadeOut(rg), FadeIn(rep[0]), FadeIn(rep[1]), rt=0.5)
        c.until("labelled backfill")
        c.run(FadeIn(rep[2], scale=1.2), rt=0.4)
        c.pad()


# ── B20: my week, my own account ──────────────────────────────────────────────
class B20_MyWeek(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("MY WEEK · CHRISTMAS", "My own account")
        tiles = []
        for (num, l1, l2), y in zip(((ST["review_videos_total"], "videos reviewed",
                                      f"rows {ST['review_rows'].replace('-', '–')}"),
                                     (ST["hours"], "hours", "review and video work")), (1.55, 0.2)):
            t = card(RX - LX, 1.15).move_to([CX, y, 0])
            tg = ghost(RX - LX, 1.15).move_to(t)
            nm = T(str(num), 80, INK, SERIF).move_to([LX + 0.45, y, 0])
            lb = VGroup(T(l1, 32, INK, SANS, "BOLD"), T(l2, 31, MUTED)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            fit(lb, 2.62).move_to([LX + 0.92, y, 0], aligned_edge=LEFT)
            tiles.append((t, tg, nm, lb))
        nd = card(RX - LX, 1.05).move_to([CX, -1.15, 0])
        ndg = ghost(RX - LX, 1.05).move_to(nd)
        stripe = Rectangle(width=0.1, height=1.05, fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(
            nd.get_left() + RIGHT * 0.05)
        ndt = VGroup(T("No PM meeting", 36, INK, SERIF), T("no presentation", 36, INK, SERIF)).arrange(
            DOWN, aligned_edge=LEFT, buff=0.04).move_to([LX + 0.25, -1.15, 0], aligned_edge=LEFT)
        tag = fit(T("MY OWN ACCOUNT", 34, ACCENT, MONO, "BOLD"), RX - LX).move_to([LX, -2.05, 0], aligned_edge=LEFT)
        src = T("no file in a repository", 28, MUTED).move_to([LX, -2.45, 0], aligned_edge=LEFT)

        self.add(head, *[tg for _, tg, _, _ in tiles], ndg, tag, src)
        c.until("I reviewed")
        t, tg, nm, lb = tiles[0]
        c.run(FadeOut(tg), FadeIn(t), FadeIn(nm), FadeIn(lb), rt=0.6)
        c.until("hours in all")
        t, tg, nm, lb = tiles[1]
        c.run(FadeOut(tg), FadeIn(t), FadeIn(nm), FadeIn(lb), rt=0.6)
        c.until("I did not meet")
        c.run(FadeOut(ndg), FadeIn(nd), GrowFromEdge(stripe, UP), FadeIn(ndt), rt=0.6)
        c.pad()


# ── B30: the lesson (dark) ────────────────────────────────────────────────────
class B30_Lesson(Scene):
    def construct(self):
        c = Clock(self, "B30", bg=DARK)
        head = header("THE LESSON", "Record it in the week", dark=True)
        nx = ST["next"]
        first = datetime.strptime(nx["standup_first"], "%Y-%m-%d")
        hh = int(nx["standup_time_eastern"].split(":")[0])
        r1 = card(RX - LX, 1.15, DARK_PANEL).move_to([CX, 1.6, 0])
        r1g = ghost(RX - LX, 1.15, GHOST_DARK).move_to(r1)
        r1t = VGroup(T("recorded after the week", 32, ON_DARK), T("= labelled backfill", 34, ACCENT, SANS, "BOLD")
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        fit(r1t, RX - LX - 0.3).move_to([LX + 0.15, 1.6, 0], aligned_edge=LEFT)
        su = card(RX - LX, 2.0, DARK_PANEL).move_to([CX, -0.4, 0])
        sus = Rectangle(width=0.1, height=2.0, fill_color=ACCENT, fill_opacity=1, stroke_width=0).move_to(
            su.get_left() + RIGHT * 0.05)
        sug = ghost(RX - LX, 2.0, GHOST_DARK).move_to(su)
        sut = VGroup(T("From now on", 30, ON_DARK, MONO, "BOLD"),
                     T("my report is up", 38, ON_DARK, SERIF), T("before the standup", 38, ON_DARK, SERIF),
                     T(f"{nx['standup_weekday']}s · {hh % 12 or 12} {'PM' if hh >= 12 else 'AM'} Eastern", 30,
                       ON_DARK, SANS, "BOLD")).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        fit(sut, RX - LX - 0.3).move_to(su)
        st = T(f"first: {first.strftime('%a')} {first.day} {first.strftime('%b')} {first.year}", 34, ON_DARK, SANS,
               "BOLD").move_to([LX, -1.85, 0], aligned_edge=LEFT)
        ul = Line(st.get_corner(DL) + DOWN * 0.1, st.get_corner(DR) + DOWN * 0.1, color=ACCENT, stroke_width=5)
        self.add(head, r1g, sug)
        c.until("The lesson")
        c.run(FadeOut(r1g), FadeIn(r1), FadeIn(r1t), rt=0.6)
        c.until("From now on")
        c.run(FadeOut(sug), FadeIn(su), GrowFromEdge(sus, UP), FadeIn(sut), rt=0.6)
        c.until("starting January")
        c.run(FadeIn(st), Create(ul), rt=0.5)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("A Quiet Week,", 56, INK, SERIF), T("On the Record", 56, INK, SERIF)).arrange(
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
                    T("Backfill: 20–26 Dec 2026", 28, MUTED)
                    ).arrange(DOWN, buff=0.08).move_to([CX, -1.35, 0])
        self.add(title)
        # the pill fades in with the logo, not at the cue: a mid-fade pill read as low-contrast text to GATE T
        c.run(FadeIn(lg, shift=UP * 0.15), FadeIn(handle), FadeIn(cr), rt=0.6)
        c.run(FadeIn(pg, scale=1.12), rt=0.4)
        c.until("subscribe")
        c.run(pg.animate.scale(1.08), rt=0.15)
        c.run(pg.animate.scale(1 / 1.08), rt=0.15)
        c.pad()
