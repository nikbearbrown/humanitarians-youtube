"""
Manim scenes for jobs-arent-disappearing

A warm, fair explainer on how work is changing as AI agents write more first drafts,
sourced from the user-supplied article "Jobs Aren't Disappearing, They're Changing."
No footage exists (per the user's materials note) -- every visual below is a generated
Manim graphic with NO real brand or company logos: the World Economic Forum, KPMG, IBM
and McCombs appear only as plain text, and all people are generic, abstract figures.
Every statistic carries its source; the WEF figures are labeled employers' expectations,
the expert skills are labeled opinions, the KPMG study is labeled a field study of
early-career professionals, the opening scene is labeled an illustration, and the
"what should someone do" ideas are labeled the author's own. Built in the house Claude
palette. Reveals are timed to the narration (pause points measured from each beat's mp3).

B00B_AgrimaIntro        -- presenter card: "Hi, I'm Agrima." + lead-in
B01_FirstDraft          -- illustration: a desk, a finished-looking report with a "?"
B02_ChangeNotLoss       -- WEF: 170M new - 92M displaced = 78M net; ~40% of skills; roles; skills
B03_ThreeGroups         -- KPMG x McCombs: Amplifiers 50.1 / Delegators 25.8 / Apprentices 24.1
B04_HowAmplifiersWorked -- what set the groups apart; a skill people can learn
B05_ExpertSkills        -- three expert skills: check, trust-with-limits, keep training
B06_SeeItDifferently    -- IBM x Oxford Economics: 71% vs 38%; 52%; 26%
B07_SkillErosion        -- a pencil that fades, then gets stronger; 3 in 4
B08_FourIdeas           -- the author's four ideas, a checklist that builds
B09_GuidingTheHelper    -- a person guiding an AI helper; direct, check, step in
B10_SourcesCard         -- references + the source-type and illustration notes
"""

from manim import *
import numpy as np

PALETTE = {
    "bg":     "#FAF9F5",
    "ink":    "#3D3929",
    "accent": "#D97757",
    "good":   "#4A7C59",
    "miss":   "#C0392B",
    "card":   "#FFFFFF",
    "border": "#E8E4DA",
    "dim":    "#8B8878",
    "warm":   "#FBEFE3",
    "wood":   "#C9A27E",
    "blue":   "#5B7FA6",
}


def card_bg(width, height, stroke_color=None, fill=None):
    return RoundedRectangle(
        corner_radius=0.12, width=width, height=height,
        fill_color=fill or PALETTE["card"], fill_opacity=1,
        stroke_color=stroke_color or PALETTE["border"], stroke_width=1.5,
    )


def grow_in(scene, mob, target_width, run_time=0.5, **kwargs):
    mob.stretch(0.01, 0)
    scene.play(mob.animate.stretch_to_fit_width(target_width), run_time=run_time, **kwargs)


def fit(mob, max_w):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob


def fit_in(mob, max_w, max_h):
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    if mob.height > max_h:
        mob.scale_to_fit_height(max_h)
    return mob


def left_lines(txt, fs, color, buff=0.08):
    return VGroup(*[Text(t, color=color, font_size=fs) for t in txt.split("\n")]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def lines(txt, fs, color, max_w=None, buff=0.1, weight=None):
    kw = {"weight": weight} if weight else {}
    g = VGroup(*[Text(t, color=color, font_size=fs, **kw) for t in txt.split("\n")]).arrange(DOWN, buff=buff)
    return fit(g, max_w) if max_w else g


def reveal(scene, card, t1=0.35, t2=0.4):
    """Box grows first, then its contents fade in (no content hanging past a growing box)."""
    box, inner = card[0], card[1]
    w = box.width
    box.stretch(0.01, 0)
    scene.play(box.animate.stretch_to_fit_width(w), run_time=t1)
    scene.play(FadeIn(inner), run_time=t2)


def wait_until(scene, t):
    d = t - scene.renderer.time
    if d > 0.02:
        scene.wait(d)


def chip(label, w=2.6, h=0.55, border=None, color=None, fs=16):
    box = card_bg(w, h, stroke_color=border or PALETTE["border"])
    txt = fit(lines(label, fs, color or PALETTE["ink"], buff=0.06), w - 0.3)
    return VGroup(box, txt.move_to(box.get_center()))


def chip_auto(label, fs=14, border=None, color=None, pad=0.5, h=0.5):
    t = Text(label, font_size=fs, color=color or PALETTE["ink"])
    box = card_bg(t.width + pad, h, stroke_color=border or PALETTE["border"])
    return VGroup(box, t.move_to(box.get_center()))


def src_chip(label, w=3.4, border=None, color=None, h=0.4):
    return chip(label, w=w, h=h, border=border or PALETTE["dim"], color=color or PALETTE["dim"], fs=13)


def person(h=1.0, color=None):
    c = color or PALETTE["ink"]
    head = Circle(radius=0.26 * h, color=c, fill_color=c, fill_opacity=1, stroke_width=0)
    body = RoundedRectangle(corner_radius=0.18 * h, width=0.7 * h, height=0.8 * h,
                            fill_color=c, fill_opacity=1, stroke_width=0)
    return VGroup(head, body).arrange(DOWN, buff=0.05)


def chat_icon(s=1.0, color=None):
    c = color or PALETTE["accent"]
    box = RoundedRectangle(corner_radius=0.14, width=0.95, height=0.7, fill_color=PALETTE["card"], fill_opacity=1,
                           stroke_color=c, stroke_width=3)
    dots = VGroup(*[Dot(radius=0.05, color=c) for _ in range(3)]).arrange(RIGHT, buff=0.12).move_to(box.get_center())
    tail = Polygon([-0.1, 0, 0], [0.1, 0, 0], [0, -0.16, 0], color=c, fill_color=PALETTE["card"], fill_opacity=1,
                   stroke_width=3).next_to(box, DOWN, buff=-0.02).shift(LEFT * 0.2)
    return VGroup(tail, box, dots).scale(s)


def chat_bubble(label, w=3.0, h=0.7, fs=15, color=None, fill=None):
    c = color or PALETTE["accent"]
    box = card_bg(w, h, stroke_color=c, fill=fill)
    t = fit(lines(label, fs, PALETTE["card"] if fill == c else PALETTE["ink"], buff=0.05), w - 0.3)
    return VGroup(box, t.move_to(box.get_center()))


def stat_card(big, label, w=2.6, h=1.5, col=None, bfs=44, lfs=15):
    c = col or PALETTE["accent"]
    b = card_bg(w, h, stroke_color=c)
    t = VGroup(Text(big, color=c, font_size=bfs, weight="BOLD"), lines(label, lfs, PALETTE["ink"], buff=0.05)
               ).arrange(DOWN, buff=0.12)
    return VGroup(b, fit_in(t, w - 0.3, h - 0.25).move_to(b.get_center()))


def check_mark(s=1.0, color=None, sw=6):
    c = color or PALETTE["good"]
    m = VMobject(color=c, stroke_width=sw)
    m.set_points_as_corners([np.array([-0.3, 0.0, 0]), np.array([-0.1, -0.22, 0]), np.array([0.32, 0.3, 0])])
    return m.scale(s)


def dial_icon(s=1.0, color=None):
    c = color or PALETTE["accent"]
    arc = Arc(radius=0.6, start_angle=PI, angle=-PI, color=c, stroke_width=6)
    base = Line([-0.6, 0, 0], [0.6, 0, 0], color=c, stroke_width=6)
    needle = Line([0, 0, 0], [0.38, 0.38, 0], color=PALETTE["ink"], stroke_width=5)
    hub = Dot(radius=0.07, color=PALETTE["ink"])
    ticks = VGroup(*[Line(0.5 * np.array([np.cos(a), np.sin(a), 0]), 0.6 * np.array([np.cos(a), np.sin(a), 0]),
                          color=c, stroke_width=3) for a in (PI * 0.25, PI * 0.5, PI * 0.75)])
    return VGroup(arc, base, ticks, needle, hub).scale(s)


def book_icon(s=1.0, color=None):
    c = color or PALETTE["blue"]
    l = Polygon([-0.62, -0.35, 0], [-0.04, -0.28, 0], [-0.04, 0.4, 0], [-0.62, 0.34, 0], color=c, fill_color=PALETTE["card"],
                fill_opacity=1, stroke_width=4)
    r = Polygon([0.62, -0.35, 0], [0.04, -0.28, 0], [0.04, 0.4, 0], [0.62, 0.34, 0], color=c, fill_color=PALETTE["card"],
                fill_opacity=1, stroke_width=4)
    ln = VGroup(*[Line([-0.5, 0.18 - 0.14 * i, 0], [-0.16, 0.2 - 0.14 * i, 0], color=c, stroke_width=2) for i in range(3)])
    rn = VGroup(*[Line([0.16, 0.2 - 0.14 * i, 0], [0.5, 0.18 - 0.14 * i, 0], color=c, stroke_width=2) for i in range(3)])
    return VGroup(l, r, ln, rn).scale(s)


def pencil(length=5.0, color=None):
    c = color or PALETTE["wood"]
    h = 0.55 * length / 5.0
    body = Rectangle(width=length * 0.7, height=h, fill_color="#F2C14E", fill_opacity=1, stroke_color=PALETTE["ink"],
                     stroke_width=3)
    eras = Rectangle(width=length * 0.1, height=h, fill_color=PALETTE["accent"], fill_opacity=1,
                     stroke_color=PALETTE["ink"], stroke_width=3).next_to(body, LEFT, buff=0)
    cone = Polygon([0, h / 2, 0], [0, -h / 2, 0], [length * 0.2, 0, 0], fill_color="#F3DDB8", fill_opacity=1,
                   stroke_color=PALETTE["ink"], stroke_width=3).next_to(body, RIGHT, buff=0)
    tip = Polygon([0, 0.09 * h * 2, 0], [0, -0.09 * h * 2, 0], [length * 0.05, 0, 0], fill_color=PALETTE["ink"],
                  fill_opacity=1, stroke_width=0).move_to(cone.get_right() + LEFT * length * 0.02)
    band = Rectangle(width=length * 0.025, height=h, fill_color=PALETTE["dim"], fill_opacity=1, stroke_width=0).next_to(
        eras, RIGHT, buff=0)
    return VGroup(eras, band, body, cone, tip)


def robot(s=1.0, color=None):
    c = color or PALETTE["accent"]
    head = RoundedRectangle(corner_radius=0.16, width=0.95, height=0.7, fill_color=PALETTE["card"], fill_opacity=1,
                            stroke_color=c, stroke_width=4)
    eye1 = Dot(radius=0.07, color=PALETTE["ink"]).move_to(head.get_center() + LEFT * 0.2)
    eye2 = Dot(radius=0.07, color=PALETTE["ink"]).move_to(head.get_center() + RIGHT * 0.2)
    ant = Line(head.get_top(), head.get_top() + UP * 0.25, color=c, stroke_width=4)
    ball = Dot(radius=0.07, color=c).move_to(head.get_top() + UP * 0.28)
    body = RoundedRectangle(corner_radius=0.14, width=0.8, height=0.65, fill_color=c, fill_opacity=1,
                            stroke_width=0).next_to(head, DOWN, buff=0.08)
    return VGroup(ant, ball, head, eye1, eye2, body).scale(s)


# --- scenes -----------------------------------------------------------------

class B00B_AgrimaIntro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        name = Text("Hi, I'm Agrima.", color=PALETTE["ink"], font_size=40)
        summary = fit(Text(
            "Today: jobs aren't disappearing.\nThey're changing.",
            color=PALETTE["ink"], font_size=26, line_spacing=1.3, should_center=True), 8.6)
        rule = Line(LEFT * 0.9, RIGHT * 0.9, color=PALETTE["accent"], stroke_width=3)
        VGroup(name, rule, summary).arrange(DOWN, buff=0.4).move_to(ORIGIN)

        self.play(FadeIn(name, shift=UP * 0.15), run_time=0.7)
        grow_in(self, rule, 1.8, run_time=0.4)
        wait_until(self, 1.9)
        self.play(FadeIn(summary, shift=UP * 0.1), run_time=0.7)
        wait_until(self, 4.19)


class B01_FirstDraft(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        note = chip("illustration", w=2.6, h=0.45, border=PALETTE["ink"], color=PALETTE["ink"], fs=15)
        note.move_to([0, 3.1, 0])

        desk = Rectangle(width=11.0, height=0.3, fill_color=PALETTE["wood"], fill_opacity=1, stroke_width=0)
        desk.move_to([0.4, -2.0, 0])
        screen = card_bg(5.2, 3.3, stroke_color=PALETTE["ink"]).move_to([1.6, 0.4, 0])
        stand = Rectangle(width=0.5, height=0.35, fill_color=PALETTE["dim"], fill_opacity=1, stroke_width=0).move_to(
            [1.6, -1.42, 0])
        base = Rectangle(width=1.6, height=0.12, fill_color=PALETTE["dim"], fill_opacity=1, stroke_width=0).move_to(
            [1.6, -1.68, 0])
        who = person(1.7, PALETTE["ink"]).move_to([-3.4, -0.8, 0])

        # the finished-looking report on the screen
        rep_t = Line([-0.55, 1.65, 0], [2.0, 1.65, 0], color=PALETTE["ink"], stroke_width=8)
        rep_l = VGroup(*[Line([-0.55, 1.2 - 0.3 * i, 0], [-0.55 + 3.4 - 0.5 * (i % 3), 1.2 - 0.3 * i, 0],
                              color=PALETTE["dim"], stroke_width=4, stroke_opacity=0.7) for i in range(4)])
        bars = VGroup(*[Rectangle(width=0.42, height=hh, fill_color=col, fill_opacity=1, stroke_width=0)
                        for hh, col in ((0.5, PALETTE["blue"]), (0.85, PALETTE["good"]), (0.65, PALETTE["accent"]))]
                      ).arrange(RIGHT, buff=0.18, aligned_edge=DOWN).move_to([0.2, -0.55, 0])
        rep_n = VGroup(*[Line([1.2, -0.2 - 0.3 * i, 0], [3.7 - 0.4 * i, -0.2 - 0.3 * i, 0], color=PALETTE["dim"],
                              stroke_width=4, stroke_opacity=0.7) for i in range(3)])
        report = VGroup(rep_t, rep_l, bars, rep_n)

        agent = chat_icon(1.0).move_to([-3.4, 1.95, 0])
        ag_lab = Text("AI agent", color=PALETTE["accent"], font_size=18, weight="BOLD").next_to(agent, DOWN, buff=0.22)
        arrow = Arrow([-2.7, 1.9, 0], [-1.15, 1.5, 0], buff=0, color=PALETTE["accent"], stroke_width=4,
                      max_tip_length_to_length_ratio=0.15)
        fin = Text("finished", color=PALETTE["good"], font_size=18, weight="BOLD").move_to([3.4, 1.7, 0])
        qm = Text("?", color=PALETTE["accent"], font_size=120, weight="BOLD").move_to([3.55, 0.6, 0])

        v1 = chip("directing", w=2.7, h=0.6, border=PALETTE["accent"], color=PALETTE["accent"], fs=22).move_to([-3.4, -3.0, 0])
        v2 = chip("checking", w=2.7, h=0.6, border=PALETTE["accent"], color=PALETTE["accent"], fs=22).move_to([0.3, -3.0, 0])
        v3 = chip("improving", w=2.7, h=0.6, border=PALETTE["accent"], color=PALETTE["accent"], fs=22).move_to([4.0, -3.0, 0])

        self.play(FadeIn(note), FadeIn(desk), run_time=0.5)
        self.play(FadeIn(screen), FadeIn(stand), FadeIn(base), FadeIn(who), run_time=0.7)
        wait_until(self, 4.5)
        self.play(FadeIn(agent, shift=RIGHT * 0.1), FadeIn(ag_lab), run_time=0.5)
        self.play(Create(arrow), run_time=0.4)
        self.play(FadeIn(report, shift=UP * 0.1), run_time=0.8)
        wait_until(self, 6.7)
        self.play(FadeIn(fin), run_time=0.4)
        wait_until(self, 8.6)
        self.play(FadeIn(qm, scale=0.6), run_time=0.6)
        wait_until(self, 13.2)
        self.play(FadeIn(v1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 14.5)
        self.play(FadeIn(v2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 15.4)
        self.play(FadeIn(v3, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 18.44)


class B02_ChangeNotLoss(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Change, not just loss", color=PALETTE["ink"], font_size=32, weight="BOLD").move_to([-3.4, 3.15, 0])
        src = src_chip("World Economic Forum, Future of Jobs Report 2025\n1,000+ companies · 22 industries · 55 economies",
                       w=6.2, h=0.62).move_to([3.0, 3.1, 0])

        c1 = stat_card("170 million", "new roles by 2030", w=3.5, h=1.5, col=PALETTE["good"], bfs=40).move_to([-4.2, 1.65, 0])
        c2 = stat_card("92 million", "roles displaced", w=3.5, h=1.5, col=PALETTE["miss"], bfs=40).move_to([0.0, 1.65, 0])
        c3 = stat_card("78 million", "net gain", w=3.5, h=1.5, col=PALETTE["accent"], bfs=40).move_to([4.2, 1.65, 0])
        minus = Text("-", color=PALETTE["dim"], font_size=48, weight="BOLD").move_to([-2.1, 1.65, 0])
        equals = Text("=", color=PALETTE["dim"], font_size=48, weight="BOLD").move_to([2.1, 1.65, 0])

        c4 = stat_card("nearly 40%", "of job skills are\nexpected to change", w=3.6, h=2.0, col=PALETTE["blue"], bfs=38
                       ).move_to([-4.2, -0.95, 0])

        def role_card(head, items, col, x, w):
            box = card_bg(w, 2.0, stroke_color=col)
            hd = Text(head, color=col, font_size=20, weight="BOLD")
            its = VGroup(*[Text(t, color=PALETTE["ink"], font_size=18) for t in items]).arrange(DOWN, buff=0.1,
                                                                                               aligned_edge=LEFT)
            inner = VGroup(hd, its).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            fit_in(inner, w - 0.4, 1.8)
            inner.move_to(box.get_center())
            return VGroup(box, inner).move_to([x, -0.95, 0])
        dec = role_card("declining roles", ["cashiers", "administrative assistants", "graphic designers"], PALETTE["miss"],
                        0.0, 3.6)
        gro = role_card("growing roles", ["care", "education", "frontline", "technology"], PALETTE["good"], 3.9, 3.6)

        sk_box = card_bg(12.4, 0.75, stroke_color=PALETTE["border"]).move_to([0, -2.85, 0])
        sk_lab = Text("fastest-growing skills:", color=PALETTE["accent"], font_size=17, weight="BOLD")
        sk_chips = [chip_auto(t, fs=14, border=PALETTE["accent"], h=0.45, pad=0.4) for t in
                    ("AI and data", "analytical thinking", "resilience", "leadership", "collaboration")]
        sk_row = VGroup(sk_lab, *sk_chips).arrange(RIGHT, buff=0.12)
        fit(sk_row, 12.0)
        sk_row.move_to(sk_box.get_center())
        caveat = chip("these are employers' expectations, not certainties", w=7.6, h=0.5, border=PALETTE["ink"],
                      color=PALETTE["ink"], fs=17).move_to([0, 0.52, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.5)
        self.play(FadeIn(src), run_time=0.5)
        wait_until(self, 4.2)
        reveal(self, c1)
        wait_until(self, 8.0)
        self.play(FadeIn(minus), run_time=0.2)
        reveal(self, c2)
        wait_until(self, 10.6)
        self.play(FadeIn(equals), run_time=0.2)
        reveal(self, c3)
        wait_until(self, 13.6)
        reveal(self, c4)
        wait_until(self, 15.7)
        reveal(self, dec)
        wait_until(self, 17.2)
        reveal(self, gro)
        wait_until(self, 19.0)
        self.play(FadeIn(sk_box), FadeIn(sk_lab), run_time=0.4)
        wait_until(self, 20.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in sk_chips], lag_ratio=0.6), run_time=2.4)
        wait_until(self, 24.5)
        self.play(FadeIn(caveat, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 27.44)


class B03_ThreeGroups(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = chip("2026 field study · KPMG and the McCombs School of Business, UT Austin", w=9.6, h=0.5,
                    border=PALETTE["dim"], color=PALETTE["dim"], fs=17).move_to([0, 3.15, 0])
        sub = Text("523 early-career professionals using AI agents · bars show each group's share", color=PALETTE["ink"],
                   font_size=19).move_to([0, 2.5, 0])
        fit(sub, 12.0)

        base_y = -1.75
        maxh = 3.0

        def bar(label, v, col, x):
            h = maxh * v / 50.1
            b = Rectangle(width=2.0, height=h, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([x, base_y + h / 2, 0])
            pct = Text("%.1f%%" % v, color=col, font_size=38, weight="BOLD").next_to(b, UP, buff=0.12)
            lab = Text(label, color=PALETTE["ink"], font_size=24, weight="BOLD").next_to(b, DOWN, buff=0.18)
            return VGroup(b, pct, lab)
        g1 = bar("AI Amplifiers", 50.1, PALETTE["good"], -4.2)
        g2 = bar("AI Delegators", 25.8, PALETTE["blue"], 0.0)
        g3 = bar("AI Apprentices", 24.1, PALETTE["accent"], 4.2)
        axis = Line([-6.2, base_y, 0], [6.2, base_y, 0], color=PALETTE["ink"], stroke_width=3)
        o1 = chip("better than the AI alone", w=3.8, h=0.55, border=PALETTE["good"], color=PALETTE["good"], fs=18).move_to(
            [-4.2, -2.95, 0])
        o2 = chip("matched the AI alone", w=3.8, h=0.55, border=PALETTE["blue"], color=PALETTE["blue"], fs=18).move_to(
            [0.0, -2.95, 0])
        o3 = chip("worse than the AI alone", w=3.8, h=0.55, border=PALETTE["accent"], color=PALETTE["accent"], fs=18
                  ).move_to([4.2, -2.95, 0])

        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 5.3)
        self.play(FadeIn(sub, shift=DOWN * 0.1), Create(axis), run_time=0.6)
        wait_until(self, 10.2)
        self.play(FadeIn(g1, shift=UP * 0.2), run_time=0.7)
        wait_until(self, 13.2)
        self.play(FadeIn(o1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 15.4)
        self.play(FadeIn(g2, shift=UP * 0.2), run_time=0.6)
        wait_until(self, 17.0)
        self.play(FadeIn(o2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 18.7)
        self.play(FadeIn(g3, shift=UP * 0.2), run_time=0.6)
        wait_until(self, 20.1)
        self.play(FadeIn(o3, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 21.66)


class B04_HowAmplifiersWorked(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        top = chip("on paper, the groups looked nearly identical: ability didn't explain the gap", w=10.6, h=0.55,
                   border=PALETTE["ink"], color=PALETTE["ink"], fs=19).move_to([0, 3.15, 0])

        def col(head, colr, x):
            box = card_bg(4.0, 4.5, stroke_color=colr)
            hd = Text(head, color=colr, font_size=24, weight="BOLD").move_to([x, 1.65, 0])
            box.move_to([x, -0.2, 0])
            return VGroup(box, hd)
        c1 = col("AI Amplifiers", PALETTE["good"], -4.4)
        c2 = col("AI Delegators", PALETTE["blue"], 0.0)
        c3 = col("AI Apprentices", PALETTE["accent"], 4.4)

        def item(txt, colr, x, y, w=3.6, h=0.62, fs=16):
            return chip(txt, w=w, h=h, border=colr, color=PALETTE["ink"], fs=fs).move_to([x, y, 0])
        a1 = item("directed the process", PALETTE["good"], -4.4, 0.85)
        a2 = item("framed the problem\nto steer the AI", PALETTE["good"], -4.4, -0.0, h=0.8)
        a3 = item("used professional\nframeworks", PALETTE["good"], -4.4, -0.95, h=0.8)
        a4 = item("refined results over\nseveral rounds", PALETTE["good"], -4.4, -1.9, h=0.8)
        d1 = item("accepted the output with\nlittle scrutiny", PALETTE["blue"], 0.0, 0.6, h=1.0, fs=18)
        p1 = item("critiqued the output,\nbut rarely improved it", PALETTE["accent"], 4.4, 0.6, h=1.0, fs=18)
        p2 = item("the authors call this the\nlargest pool of\nuntapped potential", PALETTE["accent"], 4.4, -1.0, h=1.3, fs=18)
        learn = chip("guiding AI well is a skill people can learn", w=9.6, h=0.65, border=PALETTE["good"],
                     color=PALETTE["good"], fs=24).move_to([0, -3.0, 0])

        self.play(FadeIn(top, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 4.8)
        reveal(self, c1)
        wait_until(self, 7.6)
        self.play(FadeIn(a1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 8.9)
        self.play(FadeIn(a2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 10.3)
        self.play(FadeIn(a3, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 12.0)
        self.play(FadeIn(a4, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 14.6)
        reveal(self, c2)
        self.play(FadeIn(d1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 17.6)
        reveal(self, c3)
        self.play(FadeIn(p1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 20.8)
        self.play(FadeIn(p2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 24.3)
        self.play(FadeIn(learn, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 27.18)


class B05_ExpertSkills(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("What experts say the skills are", color=PALETTE["ink"], font_size=30, weight="BOLD").move_to(
            [-3.0, 3.15, 0])
        src = src_chip("World Economic Forum piece · industry leaders' views · 2025", w=5.4, h=0.45).move_to([3.3, 3.15, 0])

        def skill(icon, head, sub, colr, x):
            box = card_bg(3.9, 3.5, stroke_color=colr)
            ic = icon.move_to([0, 0.75, 0])
            hd = lines(head, 22, PALETTE["ink"], buff=0.06, weight="BOLD").move_to([0, -0.5, 0])
            sb = lines(sub, 16, PALETTE["dim"], buff=0.05).move_to([0, -1.25, 0])
            grp = VGroup(ic, hd, sb)
            fit_in(grp, 3.5, 3.2)
            grp.move_to(box.get_center())
            return VGroup(box, grp).move_to([x, 0.5, 0])
        s1 = skill(VGroup(check_mark(1.6, PALETTE["good"], 9)), "check answers\nand sources",
                   "AI can produce\nfalse information", PALETTE["good"], -4.3)
        s2 = skill(dial_icon(1.4, PALETTE["accent"]), "know how far\nto trust it",
                   "set limits on what\nit decides alone", PALETTE["accent"], 0.0)
        s3 = skill(book_icon(1.4, PALETTE["blue"]), "keep training",
                   "an agent is only as good\nas its training", PALETTE["blue"], 4.3)
        human = chip("also: empathy · ethics · curiosity", w=7.4, h=0.6, border=PALETTE["accent"], color=PALETTE["accent"],
                     fs=22).move_to([0, -1.9, 0])
        caveat = chip("expert opinions: ideas to think about, not proven rules", w=9.2, h=0.6, border=PALETTE["ink"],
                      color=PALETTE["ink"], fs=20).move_to([0, -2.85, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 0.6)
        self.play(FadeIn(src), run_time=0.4)
        wait_until(self, 5.8)
        reveal(self, s1)
        wait_until(self, 10.4)
        reveal(self, s2)
        wait_until(self, 14.0)
        reveal(self, s3)
        wait_until(self, 15.8)
        self.play(FadeIn(human, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 19.2)
        self.play(FadeIn(caveat, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 22.43)


class B06_SeeItDifferently(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Workers and employers", color=PALETTE["ink"], font_size=30, weight="BOLD").move_to([-3.7, 3.15, 0])
        src = src_chip("IBM Institute for Business Value and Oxford Economics, 2026\n1,500 executives · 8,800 employees",
                       w=6.4, h=0.62).move_to([2.9, 3.1, 0])
        cap = lines("supervising, validating, or overriding\nAI outputs is a priority", 19, PALETTE["ink"],
                    max_w=6.0).move_to([-3.2, 2.45, 0])

        base_y = -1.3
        maxh = 2.2

        def bar(label, v, col, x):
            h = maxh * v / 71.0
            b = Rectangle(width=1.8, height=h, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([x, base_y + h / 2, 0])
            pct = Text("%d%%" % v, color=col, font_size=40, weight="BOLD").next_to(b, UP, buff=0.1)
            lab = Text(label, color=PALETTE["ink"], font_size=22).next_to(b, DOWN, buff=0.15)
            return VGroup(b, pct, lab)
        b1 = bar("of executives", 71, PALETTE["blue"], -4.6)
        b2 = bar("of employees", 38, PALETTE["accent"], -1.7)
        axis = Line([-6.1, base_y, 0], [-0.3, base_y, 0], color=PALETTE["ink"], stroke_width=3)

        c52 = stat_card("52%", "of employees say their tasks changed\nin the past year because of AI", w=5.6, h=1.7,
                        col=PALETTE["accent"], bfs=44, lfs=17).move_to([3.5, 0.95, 0])
        c26 = stat_card("26%", "of organizations clearly define which work is\nhuman-led, AI-assisted, or AI-executed",
                        w=5.6, h=1.7, col=PALETTE["blue"], bfs=44, lfs=17).move_to([3.5, -1.0, 0])
        fast = chip("workplaces are changing faster than their job descriptions", w=9.8, h=0.6, border=PALETTE["accent"],
                    color=PALETTE["accent"], fs=21).move_to([0, -3.0, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.6)
        self.play(FadeIn(src), run_time=0.5)
        wait_until(self, 5.5)
        self.play(FadeIn(cap), Create(axis), run_time=0.5)
        self.play(FadeIn(b1, shift=UP * 0.2), run_time=0.7)
        wait_until(self, 10.0)
        self.play(FadeIn(b2, shift=UP * 0.2), run_time=0.7)
        wait_until(self, 14.1)
        reveal(self, c52)
        wait_until(self, 17.4)
        reveal(self, c26)
        wait_until(self, 24.7)
        self.play(FadeIn(fast, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 27.67)


class B07_SkillErosion(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("What happens to the skills we stop using?", color=PALETTE["ink"], font_size=30, weight="BOLD")
        fit(title, 12.4)
        title.move_to([0, 3.15, 0])

        pen = pencil(5.2).rotate(PI * 0.08).move_to([-2.6, 0.85, 0])
        s1 = chip("first drafts, written by hand", w=5.0, h=0.55, border=PALETTE["good"], color=PALETTE["good"], fs=19
                  ).move_to([-2.6, -0.95, 0])
        s2 = chip("an AI writes every first draft", w=5.0, h=0.55, border=PALETTE["accent"], color=PALETTE["accent"],
                  fs=19).move_to([-2.6, -0.95, 0])
        s3 = chip("practice keeps the muscle strong", w=5.0, h=0.55, border=PALETTE["good"], color=PALETTE["good"],
                  fs=19).move_to([-2.6, -0.95, 0])

        c34 = stat_card("3 in 4", "of employees worried about skill erosion say\nAI has already worn down at least\nsome of their skills",
                        w=5.2, h=2.5, col=PALETTE["accent"], bfs=54, lfs=17).move_to([3.7, 1.3, 0])
        src = src_chip("IBM Institute for Business Value and Oxford Economics, 2026", w=5.2, h=0.45).move_to([3.7, -0.4, 0])

        drive = chip("stay in the driver's seat", w=6.4, h=0.7, border=PALETTE["ink"], color=PALETTE["ink"], fs=26
                     ).move_to([0, -2.0, 0])
        k1 = chip("keep questioning the output", w=3.9, h=0.6, border=PALETTE["good"], color=PALETTE["ink"], fs=17
                  ).move_to([-4.2, -3.0, 0])
        k2 = chip("use your own judgment", w=3.9, h=0.6, border=PALETTE["good"], color=PALETTE["ink"], fs=17
                  ).move_to([0.0, -3.0, 0])
        k3 = chip("keep practicing", w=3.9, h=0.6, border=PALETTE["good"], color=PALETTE["ink"], fs=17
                  ).move_to([4.2, -3.0, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        self.play(FadeIn(pen, shift=UP * 0.2), FadeIn(s1), run_time=0.7)
        wait_until(self, 5.3)
        self.play(FadeIn(c34, shift=LEFT * 0.1), FadeIn(src), run_time=0.6)
        wait_until(self, 9.8)
        self.play(FadeOut(s1), FadeIn(s2), pen.animate.set_opacity(0.22), run_time=2.6)
        wait_until(self, 13.7)
        self.play(FadeIn(drive, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 15.6)
        self.play(FadeOut(s2), FadeIn(s3), pen.animate.set_opacity(1.0), FadeIn(k1, shift=UP * 0.1), run_time=0.8)
        wait_until(self, 17.0)
        self.play(FadeIn(k2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 18.2)
        self.play(FadeIn(k3, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 19.33)


class B08_FourIdeas(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("So what should someone do?", color=PALETTE["ink"], font_size=28, weight="BOLD").move_to([-3.3, 3.15, 0])
        mine = chip("my own ideas, not research findings", w=5.2, h=0.5, border=PALETTE["accent"], color=PALETTE["accent"],
                    fs=18).move_to([3.5, 3.15, 0])

        def row(n, txt, sub, y):
            box = card_bg(12.0, 1.2, stroke_color=PALETTE["border"])
            badge = Circle(radius=0.34, color=PALETTE["good"], stroke_width=4, fill_color=PALETTE["card"], fill_opacity=1)
            num = Text(str(n), color=PALETTE["good"], font_size=26, weight="BOLD").move_to(badge.get_center())
            t = Text(txt, color=PALETTE["ink"], font_size=26)
            body = VGroup(t)
            if sub:
                body.add(Text(sub, color=PALETTE["dim"], font_size=16))
            body.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            fit(body, 9.2)
            badge.move_to(box.get_left() + RIGHT * 0.7)
            num.move_to(badge.get_center())
            body.move_to([box.get_left()[0] + 1.35 + body.width / 2, 0, 0])
            body.align_to(box, UP).shift(DOWN * 0.0)
            body.set_y(0)
            grp = VGroup(box, VGroup(badge, num, body))
            return grp.move_to([0, y, 0])
        r1 = row(1, "Read AI output like a colleague's first draft, with questions in mind", "", 1.8)
        r2 = row(2, "Ask yourself why you accepted, edited, or rejected a result", "that's how judgment grows", 0.45)
        r3 = row(3, "Know your field's frameworks well", "the strongest performers in the KPMG study anchored the AI's work in them",
                 -0.9)
        r4 = row(4, "Keep practicing human strengths: communication, ethics, creativity", "", -2.25)
        cks = []
        for r, y in ((r1, 1.8), (r2, 0.45), (r3, -0.9), (r4, -2.25)):
            cks.append(check_mark(0.8, PALETTE["good"], 7).move_to([5.45, y, 0]))

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.6)
        self.play(FadeIn(mine), run_time=0.4)
        wait_until(self, 4.7)
        reveal(self, r1)
        self.play(Create(cks[0]), run_time=0.4)
        wait_until(self, 9.3)
        reveal(self, r2)
        self.play(Create(cks[1]), run_time=0.4)
        wait_until(self, 14.9)
        reveal(self, r3)
        self.play(Create(cks[2]), run_time=0.4)
        wait_until(self, 16.7)
        reveal(self, r4)
        self.play(Create(cks[3]), run_time=0.4)
        wait_until(self, 20.0)


class B09_GuidingTheHelper(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        gone = Text("work is disappearing", color=PALETTE["dim"], font_size=26)
        cross = Cross(Square(side_length=0.3), stroke_color=PALETTE["miss"], stroke_width=4)
        gone_g = VGroup(cross, gone).arrange(RIGHT, buff=0.25).move_to([-3.2, 3.15, 0])
        shape = Text("the shape of work is changing", color=PALETTE["ink"], font_size=30, weight="BOLD").move_to([-2.5, 2.4, 0])

        desk = Rectangle(width=7.4, height=0.3, fill_color=PALETTE["wood"], fill_opacity=1, stroke_width=0).move_to(
            [-2.6, -2.0, 0])
        who = person(2.1, PALETTE["ink"]).move_to([-5.0, -0.4, 0])
        bot = robot(1.9).move_to([-0.9, -0.25, 0])
        bubble = chat_bubble("start with the numbers", w=3.2, h=0.6, fs=15, color=PALETTE["ink"]).move_to([-4.0, 1.4, 0])
        sheet = card_bg(1.4, 0.95, stroke_color=PALETTE["dim"]).move_to([-2.5, -1.35, 0])
        sheet_l = VGroup(*[Line([-0.5, 0.25 - 0.2 * i, 0], [0.5 - 0.2 * (i % 2), 0.25 - 0.2 * i, 0], color=PALETTE["dim"],
                                stroke_width=3, stroke_opacity=0.7) for i in range(3)]).move_to(sheet.get_center())
        draft = VGroup(sheet, sheet_l)
        ck = check_mark(1.0, PALETTE["good"], 8).move_to([-2.5, 0.35, 0])

        def step(n, txt, colr, y):
            box = card_bg(4.6, 1.05, stroke_color=colr)
            nn = Text(str(n), color=colr, font_size=30, weight="BOLD").move_to(box.get_left() + RIGHT * 0.5)
            t = Text(txt, color=PALETTE["ink"], font_size=22)
            fit(t, 3.4)
            t.move_to([box.get_left()[0] + 1.0 + t.width / 2, 0, 0])
            return VGroup(box, VGroup(nn, t)).move_to([3.9, y, 0])
        st1 = step(1, "give clear direction", PALETTE["accent"], 1.45)
        st2 = step(2, "check the results", PALETTE["good"], 0.15)
        st3 = step(3, "know when to step in", PALETTE["blue"], -1.15)
        involved = chip("the top performers stayed involved", w=6.2, h=0.6, border=PALETTE["good"], color=PALETTE["good"],
                        fs=20).move_to([-3.2, -2.95, 0])
        anyone = chip("almost anyone can practice that", w=5.6, h=0.6, border=PALETTE["accent"], color=PALETTE["accent"],
                      fs=20).move_to([3.4, -2.95, 0])

        self.play(FadeIn(desk), FadeIn(who), FadeIn(bot), run_time=0.6)
        self.play(FadeIn(gone_g, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.2)
        self.play(FadeIn(draft, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 2.8)
        self.play(FadeIn(shape, shift=DOWN * 0.1), run_time=0.6)
        wait_until(self, 4.4)
        self.play(FadeIn(bubble, shift=RIGHT * 0.1), run_time=0.4)
        wait_until(self, 7.9)
        reveal(self, st1)
        wait_until(self, 9.1)
        reveal(self, st2)
        self.play(Create(ck), run_time=0.4)
        wait_until(self, 10.3)
        reveal(self, st3)
        wait_until(self, 17.5)
        self.play(FadeIn(involved, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 19.2)
        self.play(FadeIn(anyone, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 20.93)


class B10_SourcesCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("A note on sources", color=PALETTE["ink"], font_size=30, weight="BOLD").move_to([0, 3.05, 0])
        NL = chr(10)
        refs = ["World Economic Forum (2025)" + NL + "Future of Jobs Report 2025 (press release)",
                "Agarwal et al. (2026), McCombs School of Business," + NL + "UT Austin. Shaping early-career success" + NL + "in the age of AI",
                "Whiting & Lacina (2025), World Economic Forum." + NL + "Leaders will soon be managing AI agents",
                "Ramel (2026), Campus Technology." + NL + "Report: AI may be eroding the very skills" + NL + "employers need most"]
        rt = Text("References", color=PALETTE["accent"], font_size=22, weight="BOLD")
        rl = VGroup(*[left_lines(r, 16, PALETTE["ink"], buff=0.05) for r in refs]).arrange(
            DOWN, buff=0.3, aligned_edge=LEFT)
        r_in = VGroup(rt, rl).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        r_box = card_bg(6.0, 4.7)
        left = VGroup(r_box, fit_in(r_in, 5.6, 4.9).move_to(r_box.get_center())).move_to([-3.4, -0.2, 0])

        def note(txt, col, h=0.78):
            return chip(txt, w=5.9, h=h, border=col, color=col, fs=15)
        n1 = note("The KPMG study covers early-career\nprofessionals at one firm", PALETTE["miss"])
        n2 = note("The IBM report was commissioned by IBM", PALETTE["miss"], 0.55)
        n3 = note("The World Economic Forum figures are\nemployer projections, not guarantees", PALETTE["blue"])
        n4 = note("The \"what should someone do\" ideas\nare the author's own suggestions", PALETTE["accent"])
        n5 = note("The opening scene is an illustration", PALETTE["dim"], 0.55)
        notes = VGroup(n1, n2, n3, n4, n5).arrange(DOWN, buff=0.2).move_to([3.3, -0.2, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        reveal(self, left, t1=0.4, t2=0.4)
        wait_until(self, 1.8)
        self.play(FadeIn(n1, shift=LEFT * 0.1), run_time=0.4)
        wait_until(self, 6.4)
        self.play(FadeIn(n2, shift=LEFT * 0.1), run_time=0.4)
        wait_until(self, 9.0)
        self.play(FadeIn(n3, shift=LEFT * 0.1), run_time=0.4)
        wait_until(self, 14.4)
        self.play(FadeIn(n4, shift=LEFT * 0.1), run_time=0.4)
        wait_until(self, 15.4)
        self.play(FadeIn(n5, shift=LEFT * 0.1), run_time=0.4)
        wait_until(self, 16.35)
