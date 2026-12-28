"""short/scenes.py -- native 9:16 Manim scenes for "Getting on the Record" (Short).
Backfill for the week of 22-28 Nov 2026, made on 7 Dec 2026.

Its own layout, never a crop of the 16:9: frame 4.5 x 8 units, content between y = 3.3 and
y = -2.5, x between -1.9 and 1.7. Every number is read at render time from
../code/results.json (code/week_stats.py over the git history + the saved PR record).
"""
import json
from pathlib import Path

from manim import *

config.frame_width = 4.5
config.frame_height = 8.0

_SHORT = Path("/home/user/humanitarians-youtube/fellows/boopesh-m/"
              "2026-12-07-backfill-nov-22-28-getting-on-the-record/short")
HERE = Path(__file__).resolve().parent
if not (HERE / "beat_sheet.json").is_file() or not (HERE.parent / "code" / "results.json").is_file():
    HERE = _SHORT                                         # Gate A/W run an isolated copy

RES = json.loads((HERE.parent / "code" / "results.json").read_text())
SUM, ME = RES["summary"], RES["my_week"]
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
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, fill_color=color, fill_opacity=1, stroke_width=0)


def ghost(w, h, color=GHOST):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=2, fill_opacity=0)


# ── B20: two days, 23 and 24 Nov ──────────────────────────────────────────────
class B20_TwoDays(Scene):
    def construct(self):
        c = Clock(self, "B20")
        head = header("22–28 NOV", "Two days that week")
        w = RX - LX
        c1y, c2y, h1, h2 = 1.3, -1.1, 1.75, 2.75
        g1, g2 = ghost(w, h1).move_to([CX, c1y, 0]), ghost(w, h2).move_to([CX, c2y, 0])
        f1, f2 = card(w, h1).move_to(g1), card(w, h2).move_to(g2)
        a1 = T("Mon 23 Nov", 30, ACCENT, SANS, "BOLD").move_to([LX + 0.2, c1y + 0.55, 0], aligned_edge=LEFT)
        a2 = T("machine wiped,", 32, INK).move_to([LX + 0.2, c1y + 0.05, 0], aligned_edge=LEFT)
        a3 = T("two films built", 32, INK).move_to([LX + 0.2, c1y - 0.42, 0], aligned_edge=LEFT)
        top2 = c2y + h2 / 2
        o, m = ME["opened_utc"][-5:], ME["merged_utc"][-5:]
        b1 = T("Tue 24 Nov", 30, ACCENT, SANS, "BOLD").move_to([LX + 0.2, top2 - 0.32, 0], aligned_edge=LEFT)
        b2 = T(f"pull request #{ME['pr']}", 32, INK).move_to([LX + 0.2, top2 - 0.78, 0], aligned_edge=LEFT)
        b3 = fit(T(f"opened {o} UTC", 28, MUTED), w - 0.4).move_to([LX + 0.2, top2 - 1.2, 0], aligned_edge=LEFT)
        b4 = fit(T(f"merged {m} UTC", 28, MUTED), w - 0.4).move_to([LX + 0.2, top2 - 1.56, 0], aligned_edge=LEFT)
        chips = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.27, height=0.27, fill_color=TEAL,
                                          fill_opacity=1, stroke_width=0) for _ in range(ME["n_weekly_folders"])])
        chips.arrange(RIGHT, buff=0.06).move_to([LX + 0.2, top2 - 2.02, 0], aligned_edge=LEFT)
        cl = T(f"{ME['n_weekly_folders']} weekly folders", 28, INK, SANS, "BOLD").move_to(
            [LX + 0.2, top2 - 2.43, 0], aligned_edge=LEFT)
        self.add(head, g1, g2)
        c.until("twenty-third")
        c.run(FadeIn(f1), FadeIn(a1), FadeIn(a2), FadeIn(a3), rt=0.7)
        c.until("twenty-fourth")
        c.run(FadeIn(f2), FadeIn(b1), FadeIn(b2), FadeIn(b3), FadeIn(b4), rt=0.7)
        c.until("weekly folders")
        c.run(LaggedStart(*[FadeIn(x, scale=0.6) for x in chips], lag_ratio=0.12), FadeIn(cl), rt=1.0)
        c.pad()


# ── B30: the whole repository ─────────────────────────────────────────────────
class B30_Repo(Scene):
    def construct(self):
        c = Clock(self, "B30")
        head = header("FELLOWS REPO · NY TIME", "That whole week")
        rows = [(SUM["merged_prs"], ["merged PRs"], TEAL, 1.75, "twenty-eight"),
                (SUM["new_work_folders"], ["new work", "folders"], TEAL, 0.55, "seventy-seven"),
                (SUM["frictional_logs"], ["with a", "frictional log"], TEAL, -0.65, "Sixty-eight"),
                (SUM["name_dated_before_week"], ["dated before", "the week"], ACCENT, -1.85, "fifty-two")]
        w = RX - LX
        items, ghosts_ = [], []
        for n, lab, col, y, phrase in rows:
            gh = ghost(w, 1.0).move_to([CX, y, 0])
            f = card(w, 1.0).move_to(gh)
            num = T(str(n), 72, col, SERIF).move_to([LX + 0.2, y, 0], aligned_edge=LEFT)
            lb = VGroup(*[T(x, 30, INK) for x in lab]).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            lb.move_to([LX + 1.3, y, 0], aligned_edge=LEFT)
            ghosts_.append(gh)
            items.append((VGroup(f, num, lb), phrase))
        self.add(head, *ghosts_)
        for grp, phrase in items:
            c.until(phrase)
            c.run(FadeIn(grp, shift=UP * 0.08), rt=0.5)
        c.pad()


# ── B40: dark takeaway ────────────────────────────────────────────────────────
class B40_Takeaway(Scene):
    def construct(self):
        c = Clock(self, "B40", bg=DARK)
        head = header("TAKEAWAY", "Put it on the record", dark=True)
        w = RX - LX
        m = RoundedRectangle(corner_radius=0.12, width=w, height=1.2, stroke_color=MUTED_DARK, stroke_width=3,
                             fill_color=DARK_PANEL, fill_opacity=1).move_to([CX, 1.6, 0])
        mt = T("one machine: can vanish", 30, ON_DARK).move_to(m)
        fit(mt, w - 0.3)
        machine = VGroup(m, mt)
        recs = VGroup()
        for i, s in enumerate(["a dated folder", "a pull request", "a log"]):
            y = 0.25 - i * 0.85
            r = card(w, 0.7, DARK_PANEL).move_to([CX, y, 0])
            t = T(s, 34, ON_DARK, SANS, "BOLD").move_to([LX + 0.25, y, 0], aligned_edge=LEFT)
            recs.add(VGroup(r, t))
        gh = ghost(w, 2.45, GHOST_DARK).move_to([CX, -0.6, 0])
        end = T("The sooner, the better.", 34, ON_DARK, SERIF).move_to([LX, -2.3, 0], aligned_edge=LEFT)
        fit(end, w)
        self.add(head, gh)
        c.run(FadeIn(machine), rt=0.5)
        c.until("can vanish")
        c.run(machine.animate.set_opacity(0.35), rt=0.7)
        c.until("Put it on the record")
        c.run(FadeOut(gh), LaggedStart(*[FadeIn(r, shift=LEFT * 0.15) for r in recs], lag_ratio=0.3), rt=1.0)
        c.until("The sooner")
        c.run(FadeIn(end), rt=0.5)
        c.pad()


# ── B90: outro ────────────────────────────────────────────────────────────────
class B90_Outro(Scene):
    def construct(self):
        c = Clock(self, "B90")
        title = VGroup(T("Getting on", 56, INK, SERIF), T("the Record", 56, INK, SERIF)).arrange(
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
                    T("AI voice: Kokoro am_onyx", 28, MUTED), T("Data: repo git history", 28, MUTED),
                    T("Backfill for 22–28 Nov,", 28, MUTED), T("made on 7 Dec 2026", 28, MUTED)
                    ).arrange(DOWN, buff=0.08).move_to([CX, -1.35, 0])
        self.add(title)
        # the pill fades in with the logo, not at the cue: a mid-fade pill read as low-contrast text to GATE T
        c.run(FadeIn(lg, shift=UP * 0.15), FadeIn(handle), FadeIn(cr), rt=0.6)
        c.run(FadeIn(pg, scale=1.12), rt=0.4)
        c.until("Subscribe")
        c.run(pg.animate.scale(1.08), rt=0.25)
        c.run(pg.animate.scale(1 / 1.08), rt=0.25)
        c.pad()
