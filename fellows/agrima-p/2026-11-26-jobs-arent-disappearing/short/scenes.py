"""
Portrait (9:16) Manim scenes for jobs-arent-disappearing-short

Ports of the eight graphic beats kept in the Short (B00B, B02, B03, B04, B06, B08, B09, B10).
B00 (cold open), B01 (opening illustration), B05 (expert skills) and B07 (skill erosion) are
dropped to fit the 3:00 Shorts cap (see short/FACTCHECK.md). Stacked, stage-replacing layouts
for a 4.5 x 8.0 frame; same palette, copy and audio timing as the 16:9 scenes. All visuals are
generated with NO brand logos: the World Economic Forum, KPMG, IBM and McCombs appear only as
plain text, and all people are generic, abstract figures. The WEF figures stay labeled
employers' expectations, the KPMG study stays a field study of early-career professionals,
and the "what should someone do" ideas stay labeled the author's own.
"""

from manim import *
import numpy as np

config.frame_width = 4.5
config.frame_height = 8.0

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

W = 3.7     # content width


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


def lines(txt, fs, color, max_w=None, buff=0.07, weight=None):
    kw = {"weight": weight} if weight else {}
    g = VGroup(*[Text(t, color=color, font_size=fs, **kw) for t in txt.split("\n")]).arrange(DOWN, buff=buff)
    return fit(g, max_w) if max_w else g


def left_lines(txt, fs, color, buff=0.05):
    return VGroup(*[Text(t, color=color, font_size=fs) for t in txt.split("\n")]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def reveal(scene, card, t1=0.35, t2=0.4):
    """Box grows first, then its contents fade in."""
    box, inner = card[0], card[1]
    w = box.width
    box.stretch(0.01, 0)
    scene.play(box.animate.stretch_to_fit_width(w), run_time=t1)
    scene.play(FadeIn(inner), run_time=t2)


def wait_until(scene, t):
    d = t - scene.renderer.time
    if d > 0.02:
        scene.wait(d)


def chip(label, w=2.6, h=0.42, border=None, color=None, fs=13):
    box = card_bg(w, h, stroke_color=border or PALETTE["border"])
    txt = fit(lines(label, fs, color or PALETTE["ink"], buff=0.05), w - 0.24)
    return VGroup(box, txt.move_to(box.get_center()))


def src_chip(label, w=W, h=0.6, fs=9.5):
    return chip(label, w=w, h=h, border=PALETTE["dim"], color=PALETTE["dim"], fs=fs)


def person(h=1.0, color=None):
    c = color or PALETTE["ink"]
    head = Circle(radius=0.26 * h, color=c, fill_color=c, fill_opacity=1, stroke_width=0)
    body = RoundedRectangle(corner_radius=0.18 * h, width=0.7 * h, height=0.8 * h,
                            fill_color=c, fill_opacity=1, stroke_width=0)
    return VGroup(head, body).arrange(DOWN, buff=0.05)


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


def check_mark(s=1.0, color=None, sw=6):
    c = color or PALETTE["good"]
    m = VMobject(color=c, stroke_width=sw)
    m.set_points_as_corners([np.array([-0.3, 0.0, 0]), np.array([-0.1, -0.22, 0]), np.array([0.32, 0.3, 0])])
    return m.scale(s)


def chat_bubble(label, w=3.0, h=0.42, fs=11, color=None):
    c = color or PALETTE["accent"]
    box = card_bg(w, h, stroke_color=c)
    t = fit(lines(label, fs, PALETTE["ink"], buff=0.05), w - 0.2)
    return VGroup(box, t.move_to(box.get_center()))


def num_card(big, label, col, y, h=1.15, bfs=30, lfs=13, w=W):
    box = card_bg(w, h, stroke_color=col)
    t = VGroup(Text(big, color=col, font_size=bfs, weight="BOLD"), lines(label, lfs, PALETTE["ink"], buff=0.05)
               ).arrange(DOWN, buff=0.1)
    fit_in(t, w - 0.3, h - 0.2)
    return VGroup(box, t.move_to(box.get_center())).move_to([0, y, 0])


# --- scenes -----------------------------------------------------------------

class B00B_AgrimaIntro(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        name = Text("Hi, I'm Agrima.", color=PALETTE["ink"], font_size=30)
        summary = fit(Text("Today: jobs aren't\ndisappearing.\nThey're changing.", color=PALETTE["ink"], font_size=20,
                           line_spacing=1.25, should_center=True), W)
        rule = Line(LEFT * 0.7, RIGHT * 0.7, color=PALETTE["accent"], stroke_width=3)
        VGroup(name, rule, summary).arrange(DOWN, buff=0.4).move_to(ORIGIN)

        self.play(FadeIn(name, shift=UP * 0.15), run_time=0.7)
        grow_in(self, rule, 1.4, run_time=0.4)
        wait_until(self, 1.9)
        self.play(FadeIn(summary, shift=UP * 0.1), run_time=0.7)
        wait_until(self, 4.19)


class B02_ChangeNotLoss(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Change, not just loss", color=PALETTE["ink"], font_size=24, weight="BOLD").move_to([0, 3.1, 0])
        src = src_chip("World Economic Forum, Future of Jobs Report 2025\n1,000+ companies · 22 industries · 55 economies",
                       h=0.62).move_to([0, 2.45, 0])

        c1 = num_card("+170 million", "new roles by 2030", PALETTE["good"], 1.3, h=1.15, bfs=32)
        c2 = num_card("-92 million", "roles displaced", PALETTE["miss"], 0.0, h=1.15, bfs=32)
        c3 = num_card("= 78 million", "net gain", PALETTE["accent"], -1.3, h=1.15, bfs=32)
        stage1 = VGroup(src, c1, c2, c3)

        c4 = num_card("nearly 40%", "of job skills are\nexpected to change", PALETTE["blue"], 1.85, h=1.5, bfs=34)

        def role_card(head, items, col, y, h):
            box = card_bg(W, h, stroke_color=col)
            hd = Text(head, color=col, font_size=15, weight="BOLD")
            its = VGroup(*[Text(t, color=PALETTE["ink"], font_size=14) for t in items]).arrange(DOWN, buff=0.08)
            inner = VGroup(hd, its).arrange(DOWN, buff=0.15)
            fit_in(inner, W - 0.3, h - 0.2)
            return VGroup(box, inner.move_to(box.get_center())).move_to([0, y, 0])
        dec = role_card("declining roles", ["cashiers", "administrative assistants", "graphic designers"], PALETTE["miss"],
                        0.1, 1.7)
        gro = role_card("growing roles", ["care · education", "frontline · technology"], PALETTE["good"], -1.7, 1.5)
        stage2 = VGroup(c4, dec, gro)

        sk_head = Text("fastest-growing skills", color=PALETTE["accent"], font_size=17, weight="BOLD").move_to([0, 1.9, 0])
        sk = [chip(t, w=3.0, h=0.5, border=PALETTE["accent"], fs=14) for t in
              ("AI and data", "analytical thinking", "resilience", "leadership", "collaboration")]
        sk_col = VGroup(*sk).arrange(DOWN, buff=0.14).move_to([0, 0.0, 0])
        caveat = chip("these are employers' expectations,\nnot certainties", w=W, h=0.85, border=PALETTE["ink"],
                      color=PALETTE["ink"], fs=14).move_to([0, -2.55, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.5)
        self.play(FadeIn(src), run_time=0.5)
        wait_until(self, 4.2)
        reveal(self, c1)
        wait_until(self, 8.0)
        reveal(self, c2)
        wait_until(self, 10.6)
        reveal(self, c3)
        wait_until(self, 13.3)
        self.play(FadeOut(stage1), run_time=0.3)
        wait_until(self, 13.6)
        reveal(self, c4)
        wait_until(self, 15.7)
        reveal(self, dec)
        wait_until(self, 17.2)
        reveal(self, gro)
        wait_until(self, 18.8)
        self.play(FadeOut(stage2), run_time=0.3)
        self.play(FadeIn(sk_head), run_time=0.3)
        wait_until(self, 20.5)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in sk], lag_ratio=0.6), run_time=2.4)
        wait_until(self, 24.5)
        self.play(FadeIn(caveat, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 27.44)


class B03_ThreeGroups(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = chip("2026 field study\nKPMG · McCombs School of Business, UT Austin", w=W, h=0.75,
                    border=PALETTE["dim"], color=PALETTE["dim"], fs=11).move_to([0, 3.0, 0])
        sub = lines("523 early-career professionals\nusing AI agents\n(bars show each group's share)", 12,
                    PALETTE["ink"]).move_to([0, 2.1, 0])

        base_y = -1.05
        maxh = 2.0
        bw = 1.0

        def col(label, v, c, x, outcome):
            h = maxh * v / 50.1
            b = Rectangle(width=bw, height=h, fill_color=c, fill_opacity=1, stroke_width=0)
            b.move_to([x, base_y + h / 2, 0])
            pct = Text("%.1f%%" % v, color=c, font_size=18, weight="BOLD").next_to(b, UP, buff=0.08)
            lab = lines(label, 12, PALETTE["ink"], weight="BOLD").move_to([x, base_y - 0.5, 0])
            out = chip(outcome, w=1.15, h=0.8, border=c, color=c, fs=10.5).move_to([x, base_y - 1.4, 0])
            return VGroup(b, pct, lab), out
        g1, o1 = col("AI\nAmplifiers", 50.1, PALETTE["good"], -1.25, "better than\nthe AI alone")
        g2, o2 = col("AI\nDelegators", 25.8, PALETTE["blue"], 0.0, "matched\nthe AI alone")
        g3, o3 = col("AI\nApprentices", 24.1, PALETTE["accent"], 1.25, "worse than\nthe AI alone")
        axis = Line([-1.85, base_y, 0], [1.85, base_y, 0], color=PALETTE["ink"], stroke_width=3)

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

        top = chip("on paper, the groups looked\nnearly identical: ability didn't\nexplain the gap", w=W, h=0.95,
                   border=PALETTE["ink"], color=PALETTE["ink"], fs=13).move_to([0, 2.9, 0])

        def head_card(head, colr, y, h):
            box = card_bg(W, h, stroke_color=colr)
            hd = Text(head, color=colr, font_size=17, weight="BOLD").move_to([0, y + h / 2 - 0.3, 0])
            return VGroup(box.move_to([0, y, 0]), hd)

        def item(txt, colr, y, w=3.3, h=0.7, fs=13):
            return chip(txt, w=w, h=h, border=colr, color=PALETTE["ink"], fs=fs).move_to([0, y, 0])

        c1 = head_card("AI Amplifiers", PALETTE["good"], -0.4, 4.4)
        a1 = item("directed the process", PALETTE["good"], 0.85)
        a2 = item("framed the problem\nto steer the AI", PALETTE["good"], 0.0)
        a3 = item("used professional\nframeworks", PALETTE["good"], -0.85)
        a4 = item("refined results over\nseveral rounds", PALETTE["good"], -1.7)
        c2 = head_card("AI Delegators", PALETTE["blue"], 1.05, 1.6)
        d1 = item("accepted the output\nwith little scrutiny", PALETTE["blue"], 0.8, h=0.75)
        c3 = head_card("AI Apprentices", PALETTE["accent"], -1.2, 2.6)
        p1 = item("critiqued the output,\nbut rarely improved it", PALETTE["accent"], -0.85, h=0.8)
        p2 = item("the authors call this the\nlargest pool of untapped\npotential", PALETTE["accent"], -1.85, h=1.0, fs=12)
        learn = chip("guiding AI well is a skill\npeople can learn", w=W, h=0.8, border=PALETTE["good"],
                     color=PALETTE["good"], fs=16).move_to([0, -3.0, 0])
        amp_stage = VGroup(c1, a1, a2, a3, a4)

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
        wait_until(self, 14.2)
        self.play(FadeOut(amp_stage), run_time=0.3)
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


class B06_SeeItDifferently(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Workers and employers", color=PALETTE["ink"], font_size=22, weight="BOLD").move_to([0, 3.15, 0])
        src = src_chip("IBM Institute for Business Value and Oxford Economics, 2026\n1,500 executives · 8,800 employees"
                       ).move_to([0, 2.55, 0])
        cap = lines("supervising, validating, or\noverriding AI outputs is a priority", 13, PALETTE["ink"], max_w=W
                    ).move_to([0, 1.8, 0])

        base_y = -1.3
        maxh = 2.2

        def bar(label, v, col, x):
            h = maxh * v / 71.0
            b = Rectangle(width=1.4, height=h, fill_color=col, fill_opacity=1, stroke_width=0)
            b.move_to([x, base_y + h / 2, 0])
            pct = Text("%d%%" % v, color=col, font_size=26, weight="BOLD").next_to(b, UP, buff=0.08)
            lab = Text(label, color=PALETTE["ink"], font_size=14).next_to(b, DOWN, buff=0.12)
            return VGroup(b, pct, lab)
        b1 = bar("of executives", 71, PALETTE["blue"], -1.0)
        b2 = bar("of employees", 38, PALETTE["accent"], 1.0)
        axis = Line([-1.9, base_y, 0], [1.9, base_y, 0], color=PALETTE["ink"], stroke_width=3)
        stage1 = VGroup(cap, axis, b1, b2)

        c52 = num_card("52%", "of employees say their tasks\nchanged in the past year\nbecause of AI", PALETTE["accent"], 0.9,
                       h=1.9, bfs=36, lfs=13)
        c26 = num_card("26%", "of organizations clearly define\nwhich work is human-led,\nAI-assisted, or AI-executed",
                       PALETTE["blue"], -1.2, h=1.9, bfs=36, lfs=13)
        fast = chip("workplaces are changing faster\nthan their job descriptions", w=W, h=0.85, border=PALETTE["accent"],
                    color=PALETTE["accent"], fs=14).move_to([0, -2.85, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.6)
        self.play(FadeIn(src), run_time=0.5)
        wait_until(self, 5.5)
        self.play(FadeIn(cap), Create(axis), run_time=0.5)
        self.play(FadeIn(b1, shift=UP * 0.2), run_time=0.7)
        wait_until(self, 10.0)
        self.play(FadeIn(b2, shift=UP * 0.2), run_time=0.7)
        wait_until(self, 13.8)
        self.play(FadeOut(stage1), run_time=0.3)
        wait_until(self, 14.1)
        reveal(self, c52)
        wait_until(self, 17.4)
        reveal(self, c26)
        wait_until(self, 24.7)
        self.play(FadeIn(fast, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 27.67)


class B08_FourIdeas(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = lines("So what should\nsomeone do?", 22, PALETTE["ink"], weight="BOLD").move_to([0, 3.0, 0])
        mine = chip("my own ideas, not research findings", w=W, h=0.42, border=PALETTE["accent"], color=PALETTE["accent"],
                    fs=11.5).move_to([0, 2.15, 0])

        def row(n, txt, sub, y):
            box = card_bg(W, 1.1, stroke_color=PALETTE["border"])
            badge = Circle(radius=0.22, color=PALETTE["good"], stroke_width=3, fill_color=PALETTE["card"], fill_opacity=1)
            num = Text(str(n), color=PALETTE["good"], font_size=18, weight="BOLD")
            body = VGroup(lines(txt, 13, PALETTE["ink"]))
            if sub:
                body.add(lines(sub, 9.5, PALETTE["dim"], buff=0.04))
            body.arrange(DOWN, buff=0.07)
            fit_in(body, 2.3, 0.95)
            badge.move_to([-W / 2 + 0.38, 0, 0])
            num.move_to(badge.get_center())
            body.move_to([-0.12, 0, 0])
            return VGroup(box, VGroup(badge, num, body)).move_to([0, y, 0])
        r1 = row(1, "Read AI output like a\ncolleague's first draft,\nwith questions in mind", "", 1.15)
        r2 = row(2, "Ask yourself why you\naccepted, edited, or\nrejected a result", "that's how judgment grows", 0.0)
        r3 = row(3, "Know your field's\nframeworks well", "the strongest KPMG performers\nanchored the AI's work in them",
                 -1.15)
        r4 = row(4, "Keep practicing human\nstrengths: communication,\nethics, creativity", "", -2.3)
        cks = [check_mark(0.45, PALETTE["good"], 5).move_to([1.5, y, 0]) for y in (1.15, 0.0, -1.15, -2.3)]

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

        gone = Text("work is disappearing", color=PALETTE["dim"], font_size=17)
        cross = Cross(Square(side_length=0.2), stroke_color=PALETTE["miss"], stroke_width=4)
        gone_g = VGroup(cross, gone).arrange(RIGHT, buff=0.15).move_to([0, 3.15, 0])
        shape = lines("the shape of work\nis changing", 21, PALETTE["ink"], weight="BOLD").move_to([0, 2.4, 0])

        desk = Rectangle(width=3.8, height=0.2, fill_color=PALETTE["wood"], fill_opacity=1, stroke_width=0).move_to([0, -0.35, 0])
        who = person(1.25, PALETTE["ink"]).move_to([-1.25, 0.43, 0])
        bot = robot(1.05).move_to([1.15, 0.5, 0])
        bubble = chat_bubble("start with the numbers", w=2.4, h=0.4, fs=10.5, color=PALETTE["ink"]).move_to([-0.55, 1.5, 0])
        sheet = card_bg(0.6, 0.42, stroke_color=PALETTE["dim"]).move_to([0.0, 0.0, 0])
        ck = check_mark(0.5, PALETTE["good"], 6).move_to([0.0, 0.55, 0])

        def step(n, txt, colr, y):
            box = card_bg(W, 0.8, stroke_color=colr)
            nn = Text(str(n), color=colr, font_size=22, weight="BOLD").move_to([-W / 2 + 0.38, 0, 0])
            t = Text(txt, color=PALETTE["ink"], font_size=17)
            fit(t, 2.7)
            t.move_to([-W / 2 + 0.8 + t.width / 2, 0, 0])
            return VGroup(box, VGroup(nn, t)).move_to([0, y, 0])
        st1 = step(1, "give clear direction", PALETTE["accent"], -1.15)
        st2 = step(2, "check the results", PALETTE["good"], -2.05)
        st3 = step(3, "know when to step in", PALETTE["blue"], -2.95)
        steps = VGroup(st1, st2, st3)
        involved = chip("the top performers\nstayed involved", w=W, h=0.9, border=PALETTE["good"], color=PALETTE["good"],
                        fs=16).move_to([0, -1.5, 0])
        anyone = chip("almost anyone can\npractice that", w=W, h=0.9, border=PALETTE["accent"], color=PALETTE["accent"],
                      fs=16).move_to([0, -2.7, 0])

        self.play(FadeIn(desk), FadeIn(who), FadeIn(bot), run_time=0.6)
        self.play(FadeIn(gone_g, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.2)
        self.play(FadeIn(sheet, shift=UP * 0.1), run_time=0.4)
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
        wait_until(self, 17.3)
        self.play(FadeOut(steps), run_time=0.3)
        self.play(FadeIn(involved, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 19.2)
        self.play(FadeIn(anyone, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 20.93)


class B10_SourcesCard(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("A note on sources", color=PALETTE["ink"], font_size=22, weight="BOLD").move_to([0, 3.2, 0])
        NL = chr(10)
        refs = ["World Economic Forum (2025)" + NL + "Future of Jobs Report 2025",
                "Agarwal et al. (2026), McCombs" + NL + "School of Business, UT Austin",
                "Whiting & Lacina (2025)," + NL + "World Economic Forum",
                "Ramel (2026), Campus Technology"]
        rt = Text("References", color=PALETTE["accent"], font_size=14, weight="BOLD")
        rl = VGroup(*[left_lines(r, 10.5, PALETTE["ink"], buff=0.04) for r in refs]).arrange(
            DOWN, buff=0.14, aligned_edge=LEFT)
        r_in = VGroup(rt, rl).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        r_box = card_bg(W, 2.55)
        left = VGroup(r_box, fit_in(r_in, W - 0.4, 2.3).move_to(r_box.get_center())).move_to([0, 1.55, 0])

        def note(txt, col, y, h=0.7):
            return chip(txt, w=W, h=h, border=col, color=col, fs=11.5).move_to([0, y, 0])
        n1 = note("The KPMG study covers early-career\nprofessionals at one firm", PALETTE["miss"], -0.2)
        n2 = note("The IBM report was\ncommissioned by IBM", PALETTE["miss"], -1.0)
        n3 = note("The World Economic Forum figures are\nemployer projections, not guarantees", PALETTE["blue"], -1.8)
        n4 = note("The \"what should someone do\" ideas\nare the author's own suggestions", PALETTE["accent"], -2.6)

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        reveal(self, left, t1=0.4, t2=0.4)
        wait_until(self, 1.8)
        self.play(FadeIn(n1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 6.4)
        self.play(FadeIn(n2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 9.0)
        self.play(FadeIn(n3, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 14.4)
        self.play(FadeIn(n4, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 16.35)
