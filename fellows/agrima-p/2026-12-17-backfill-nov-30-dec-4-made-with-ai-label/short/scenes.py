"""
Portrait (9:16) Manim scenes for made-with-ai-label-short

Ports of the six graphic beats kept in the Short (B00B, B02, B04, B06, B07, B08). B01 (what is
happening), B03 (age) and B05 (why people still want to know) are dropped, with the B00 cold open
kept, to fit the 3:00 Shorts cap (see short/FACTCHECK.md). Stacked, stage-replacing layouts for a
4.5 x 8.0 frame; same palette, copy and audio timing as the 16:9 scenes. All visuals are generated
with NO brand logos: the IAB, Klaviyo and eMarketer appear only as plain text, and there are no
photos of real people. The survey caveats stay on screen and the author's three ideas stay
labeled "my opinions, not findings".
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


# --- extra icons -----------------------------------------------------------

def ad_frame(w=3.2, h=4.0):
    """A generic ad: picture area (sun + hill), two text lines, a button. No brand, no logo."""
    box = card_bg(w, h, stroke_color=PALETTE["ink"])
    iw, ih = w - 0.5, h * 0.46
    img = RoundedRectangle(corner_radius=0.08, width=iw, height=ih, fill_color=PALETTE["warm"], fill_opacity=1,
                           stroke_color=PALETTE["border"], stroke_width=1.5)
    sun = Circle(radius=0.2, fill_color=PALETTE["accent"], fill_opacity=1, stroke_width=0)
    hill = Polygon([-iw / 2 + 0.03, -ih / 2 + 0.03, 0], [-0.25, 0.12, 0], [iw / 2 - 0.6, -ih / 2 + 0.03, 0],
                   fill_color=PALETTE["good"], fill_opacity=0.55, stroke_width=0)
    img_g = VGroup(img, hill, sun)
    sun.move_to(img.get_center() + np.array([iw / 2 - 0.55, ih / 2 - 0.5, 0]))
    hill.move_to(img.get_bottom() + np.array([-0.3, 0.03 + hill.height / 2, 0]))
    l1 = Line(LEFT * (iw / 2), LEFT * (iw / 2) + RIGHT * (iw * 0.85), color=PALETTE["ink"], stroke_width=6)
    l2 = Line(LEFT * (iw / 2), LEFT * (iw / 2) + RIGHT * (iw * 0.55), color=PALETTE["dim"], stroke_width=4)
    btn = RoundedRectangle(corner_radius=0.1, width=1.1, height=0.32, fill_color=PALETTE["accent"], fill_opacity=1,
                           stroke_width=0)
    img_g.move_to(box.get_top() + DOWN * (0.25 + ih / 2))
    l1.move_to(box.get_center() + DOWN * (h * 0.5 - 0.25 - ih - 0.5), aligned_edge=LEFT)
    l1.align_to(img, LEFT)
    l2.next_to(l1, DOWN, buff=0.22, aligned_edge=LEFT)
    btn.next_to(l2, DOWN, buff=0.3).align_to(img, LEFT)
    return VGroup(box, img_g, l1, l2, btn)


def label_tag(s=1.0, color=None, txt="AI"):
    c = color or PALETTE["accent"]
    body = Polygon([-0.5, 0.3, 0], [0.28, 0.3, 0], [0.62, 0, 0], [0.28, -0.3, 0], [-0.5, -0.3, 0], color=c,
                   fill_color=PALETTE["card"], fill_opacity=1, stroke_width=4)
    hole = Dot(radius=0.055, color=c).move_to([0.3, 0, 0])
    t = Text(txt, font_size=22, color=c, weight="BOLD").move_to([-0.12, 0, 0])
    return VGroup(body, hole, t).scale(s)


def q_mark(s=1.0, color=None):
    c = color or PALETTE["accent"]
    ring = Circle(radius=0.38, color=c, stroke_width=4, fill_color=PALETTE["card"], fill_opacity=1)
    t = Text("?", font_size=40, color=c, weight="BOLD").move_to(ring.get_center())
    return VGroup(ring, t).scale(s)


def megaphone(s=1.0, color=None):
    c = color or PALETTE["accent"]
    cone = Polygon([-0.55, 0.18, 0], [0.35, 0.55, 0], [0.35, -0.55, 0], [-0.55, -0.18, 0], color=c,
                   fill_color=PALETTE["card"], fill_opacity=1, stroke_width=4)
    grip = Rectangle(width=0.2, height=0.46, color=c, fill_color=c, fill_opacity=1, stroke_width=0).move_to([-0.66, 0, 0])
    handle = Line([-0.3, -0.22, 0], [-0.18, -0.62, 0], color=c, stroke_width=5)
    w1 = Arc(radius=0.35, start_angle=-PI / 4, angle=PI / 2, color=c, stroke_width=3).move_to([0.62, 0, 0])
    w2 = Arc(radius=0.55, start_angle=-PI / 4, angle=PI / 2, color=c, stroke_width=3).move_to([0.76, 0, 0])
    return VGroup(grip, cone, handle, w1, w2).scale(s)


def pic_icon(s=1.0, color=None):
    c = color or PALETTE["blue"]
    fr = RoundedRectangle(corner_radius=0.08, width=1.1, height=0.8, color=c, fill_color=PALETTE["card"],
                          fill_opacity=1, stroke_width=4)
    sun = Dot(radius=0.09, color=PALETTE["accent"]).move_to([0.28, 0.2, 0])
    hill = Polygon([-0.5, -0.34, 0], [-0.15, 0.1, 0], [0.5, -0.34, 0], fill_color=PALETTE["good"], fill_opacity=0.6,
                   stroke_width=0)
    return VGroup(fr, hill, sun).scale(s)


def vid_icon(s=1.0, color=None):
    c = color or PALETTE["blue"]
    fr = RoundedRectangle(corner_radius=0.08, width=1.1, height=0.8, color=c, fill_color=PALETTE["card"],
                          fill_opacity=1, stroke_width=4)
    tri = Polygon([-0.14, 0.22, 0], [-0.14, -0.22, 0], [0.24, 0, 0], fill_color=c, fill_opacity=1, stroke_width=0)
    return VGroup(fr, tri).scale(s)


def copy_icon(s=1.0, color=None):
    c = color or PALETTE["blue"]
    fr = RoundedRectangle(corner_radius=0.08, width=1.1, height=0.8, color=c, fill_color=PALETTE["card"],
                          fill_opacity=1, stroke_width=4)
    ln = VGroup(*[Line([-0.4, 0.2 - 0.2 * i, 0], [0.4 - 0.22 * i, 0.2 - 0.2 * i, 0], color=c, stroke_width=4)
                  for i in range(3)])
    return VGroup(fr, ln).scale(s)


def wave_icon(s=1.0, color=None):
    c = color or PALETTE["accent"]
    hs = (0.2, 0.5, 0.8, 0.4, 0.65, 0.3, 0.15)
    bars = VGroup(*[RoundedRectangle(corner_radius=0.04, width=0.1, height=h, fill_color=c, fill_opacity=1,
                                     stroke_width=0) for h in hs]).arrange(RIGHT, buff=0.08)
    return bars.scale(s)


def cross_mark(s=1.0, color=None):
    return Cross(Square(side_length=0.36 * s), stroke_color=color or PALETTE["miss"], stroke_width=5)


def num_badge(n, col=None, s=1.0):
    c = col or PALETTE["accent"]
    ring = Circle(radius=0.28, color=c, stroke_width=4, fill_color=c, fill_opacity=1)
    t = Text(str(n), font_size=26, color=PALETTE["card"], weight="BOLD").move_to(ring.get_center())
    return VGroup(ring, t).scale(s)


def hbar_row(label, value, scale, col, y, label_x=-3.3, start_x=-3.0, lfs=24, vfs=34):
    """A labelled horizontal bar. Returns (label, bar, value_text) positioned; bar grows from the left."""
    lab = Text(label, font_size=lfs, color=PALETTE["ink"]).move_to([label_x, y, 0], aligned_edge=RIGHT)
    bar = Rectangle(width=value * scale, height=0.8, fill_color=col, fill_opacity=1, stroke_width=0)
    bar.move_to([start_x, y, 0], aligned_edge=LEFT)
    val = Text("%d%%" % value, font_size=vfs, color=col, weight="BOLD").next_to(bar, RIGHT, buff=0.3)
    return lab, bar, val


# --- scenes (portrait) ------------------------------------------------------

class B00B_FirstQuestion(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        ad = ad_frame(2.1, 2.6).move_to([0, 1.55, 0])
        q1 = chip("Is the ad good?", w=3.0, h=0.62, border=PALETTE["dim"], color=PALETTE["dim"], fs=18).move_to([-0.25, -0.5, 0])
        x1 = cross_mark(0.8).move_to([1.6, -0.5, 0])
        q2 = chip("Did anyone tell me?", w=3.4, h=0.62, border=PALETTE["accent"], color=PALETTE["accent"], fs=18
                  ).move_to([0, -1.4, 0])
        tag = label_tag(0.8).move_to([0, -2.4, 0])

        t1 = Text("Should a Brand Say", color=PALETTE["ink"], font_size=26, weight="BOLD")
        t2 = Text('"Made With AI"?', color=PALETTE["accent"], font_size=26, weight="BOLD")
        title = VGroup(t1, t2).arrange(DOWN, buff=0.2).move_to([0, 0.7, 0])
        rule = Line(LEFT * 0.8, RIGHT * 0.8, color=PALETTE["accent"], stroke_width=3).move_to([0, -0.2, 0])
        sub = lines("Why honesty may matter\nmore than the label", 17, PALETTE["ink"], buff=0.1).move_to([0, -0.95, 0])

        c1 = chip("what recent\nresearch found", w=3.2, h=0.95, border=PALETTE["blue"], color=PALETTE["blue"], fs=18
                  ).move_to([0, 1.3, 0])
        ar = Arrow([0, 0.65, 0], [0, -0.05, 0], buff=0, color=PALETTE["dim"], stroke_width=4,
                   max_tip_length_to_length_ratio=0.4)
        c2 = chip("then my own view", w=3.2, h=0.8, border=PALETTE["accent"], color=PALETTE["accent"], fs=18
                  ).move_to([0, -0.7, 0])
        c3 = chip("I'll try to stay balanced", w=3.4, h=0.6, border=PALETTE["ink"], color=PALETTE["ink"], fs=15
                  ).move_to([0, -2.1, 0])

        self.play(FadeIn(ad, shift=UP * 0.1), run_time=0.7)
        wait_until(self, 1.3)
        self.play(FadeIn(q1, shift=LEFT * 0.1), run_time=0.5)
        wait_until(self, 2.1)
        self.play(FadeIn(x1), run_time=0.3)
        wait_until(self, 3.0)
        self.play(FadeIn(q2, shift=UP * 0.1), FadeIn(tag), run_time=0.6)
        wait_until(self, 4.5)
        self.play(FadeOut(VGroup(ad, q1, x1, q2, tag)), run_time=0.4)
        wait_until(self, 5.9)
        self.play(FadeIn(title, shift=UP * 0.15), run_time=0.7)
        wait_until(self, 8.8)
        self.play(FadeIn(rule), run_time=0.3)
        wait_until(self, 9.0)
        self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
        wait_until(self, 11.2)
        self.play(FadeOut(VGroup(title, rule, sub)), run_time=0.4)
        wait_until(self, 11.9)
        self.play(FadeIn(c1, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 13.5)
        self.play(FadeIn(ar), FadeIn(c2, shift=UP * 0.1), run_time=0.6)
        wait_until(self, 15.2)
        self.play(FadeIn(c3, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 16.5)


class B02_PerceptionGap(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("A perception gap", color=PALETTE["ink"], font_size=24, weight="BOLD").move_to([0, 3.1, 0])
        src = src_chip("IAB survey (Williamson et al., 2026)", w=W, h=0.4, fs=10).move_to([0, 2.55, 0])

        def who_card(big, label, col, y):
            box = card_bg(W, 1.7, stroke_color=col)
            p = person(0.9, col)
            b = Text(big, color=col, font_size=40, weight="BOLD")
            l = lines(label, 14, PALETTE["ink"], buff=0.05)
            txt = VGroup(b, l).arrange(DOWN, buff=0.1)
            inner = VGroup(p, txt).arrange(RIGHT, buff=0.4)
            fit_in(inner, W - 0.3, 1.5)
            return VGroup(box, inner.move_to(box.get_center())).move_to([0, y, 0])
        w1 = who_card("505", "young consumers\nin the US", PALETTE["blue"], 0.9)
        w2 = who_card("104", "advertising executives\nin the US", PALETTE["accent"], -1.1)

        base = Line([-1.8, -1.9, 0], [1.8, -1.9, 0], color=PALETTE["border"], stroke_width=3)
        k = 0.027
        bar1 = Rectangle(width=1.2, height=82 * k, fill_color=PALETTE["accent"], fill_opacity=1, stroke_width=0)
        bar1.move_to([-1.0, -1.9 + 82 * k / 2, 0])
        bar2 = Rectangle(width=1.2, height=45 * k, fill_color=PALETTE["blue"], fill_opacity=1, stroke_width=0)
        bar2.move_to([1.0, -1.9 + 45 * k / 2, 0])
        v1 = Text("82%", color=PALETTE["accent"], font_size=34, weight="BOLD").next_to(bar1, UP, buff=0.15)
        v2 = Text("45%", color=PALETTE["blue"], font_size=34, weight="BOLD").next_to(bar2, UP, buff=0.15)
        l1 = lines("executives\nthought young\npeople feel\npositive", 12, PALETTE["ink"], buff=0.05
                   ).next_to(base, DOWN, buff=0.12).set_x(-1.0)
        l2 = lines("those\nconsumers\nwho did", 12, PALETTE["ink"], buff=0.05).next_to(base, DOWN, buff=0.12).set_x(1.0)
        cap2 = Text("feel positive about AI ads", color=PALETTE["dim"], font_size=15).move_to([0, 1.9, 0])

        g_cap = Text("the gap, in percentage points", color=PALETTE["dim"], font_size=15).move_to([0, 1.45, 0])
        ky = 0.07
        y1, y2 = 0.35, -1.05
        lab1 = Text("2024", font_size=22, color=PALETTE["ink"]).move_to([-1.7, y1 + 0.55, 0], aligned_edge=LEFT)
        lab2 = Text("2026", font_size=22, color=PALETTE["ink"]).move_to([-1.7, y2 + 0.55, 0], aligned_edge=LEFT)
        gb1 = Rectangle(width=32 * ky, height=0.6, fill_color=PALETTE["blue"], fill_opacity=1, stroke_width=0
                        ).move_to([-1.7, y1, 0], aligned_edge=LEFT)
        gb2 = Rectangle(width=37 * ky, height=0.6, fill_color=PALETTE["accent"], fill_opacity=1, stroke_width=0
                        ).move_to([-1.7, y2, 0], aligned_edge=LEFT)
        gv1 = Text("32", font_size=32, color=PALETTE["blue"], weight="BOLD").next_to(gb1, RIGHT, buff=0.2)
        gv2 = Text("37", font_size=32, color=PALETTE["accent"], weight="BOLD").next_to(gb2, RIGHT, buff=0.2)

        take = chip("the people who make ads\nmay be more hopeful about AI\nthan the people who see them",
                    w=W, h=1.1, border=PALETTE["ink"], color=PALETTE["ink"], fs=15).move_to([0, -2.5, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.9)
        self.play(FadeIn(src), run_time=0.5)
        wait_until(self, 7.1)
        reveal(self, w1)
        wait_until(self, 9.7)
        reveal(self, w2)
        wait_until(self, 13.0)
        self.play(FadeOut(VGroup(w1, w2)), run_time=0.4)
        self.play(FadeIn(base), FadeIn(cap2), run_time=0.3)
        wait_until(self, 13.7)
        self.play(GrowFromEdge(bar1, DOWN), run_time=0.8)
        self.play(FadeIn(v1), FadeIn(l1), run_time=0.4)
        wait_until(self, 19.6)
        self.play(GrowFromEdge(bar2, DOWN), run_time=0.8)
        self.play(FadeIn(v2), FadeIn(l2), run_time=0.4)
        wait_until(self, 22.3)
        self.play(FadeOut(VGroup(base, bar1, bar2, v1, v2, l1, l2, cap2)), run_time=0.4)
        self.play(FadeIn(g_cap), run_time=0.3)
        wait_until(self, 23.4)
        self.play(FadeIn(lab1), run_time=0.3)
        self.play(GrowFromEdge(gb1, LEFT), run_time=0.8)
        wait_until(self, 25.0)
        self.play(FadeIn(gv1), run_time=0.3)
        wait_until(self, 26.6)
        self.play(FadeIn(lab2), run_time=0.3)
        self.play(GrowFromEdge(gb2, LEFT), run_time=0.8)
        wait_until(self, 28.8)
        self.play(FadeIn(gv2), run_time=0.3)
        wait_until(self, 29.9)
        self.play(FadeIn(take, shift=UP * 0.1), run_time=0.6)
        wait_until(self, 34.2)


class B04_DoesALabelBuildTrust(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Does a label build trust?", color=PALETTE["ink"], font_size=19, weight="BOLD").move_to([0, 3.1, 0])
        src = src_chip("Klaviyo survey, reported by eMarketer (2026)", w=W, h=0.4, fs=10).move_to([0, 2.55, 0])

        dots = VGroup(*[Circle(radius=0.09, stroke_color=PALETTE["border"], stroke_width=2, fill_opacity=0)
                        for _ in range(100)]).arrange_in_grid(10, 10, buff=0.07).move_to([0, 1.0, 0])
        legend = chip("illustration: each dot is about 1 in 100 people", w=W, h=0.36, border=PALETTE["dim"],
                      color=PALETTE["dim"], fs=10).move_to([0, -0.4, 0])

        def stat(big, label, col, y=-1.4):
            box = card_bg(W, 1.3, stroke_color=col)
            t = VGroup(Text(big, color=col, font_size=40, weight="BOLD"), lines(label, 14, PALETTE["ink"], buff=0.05)
                       ).arrange(DOWN, buff=0.08)
            return VGroup(box, fit_in(t, W - 0.3, 1.1).move_to(box.get_center())).move_to([0, y, 0])
        s1 = stat("7%", "trust a brand MORE when it\nclearly uses AI", PALETTE["good"])
        s2 = stat("about 32%", "trust it LESS", PALETTE["miss"])
        s3 = stat("61%", "feel NEUTRAL", PALETTE["dim"])
        mid = chip("most people sit in the middle", w=W, h=0.5, border=PALETTE["ink"], color=PALETTE["ink"], fs=14
                   ).move_to([0, -2.5, 0])
        opn = chip("open to AI, but not yet firmly trusting it", w=W, h=0.5, border=PALETTE["blue"], color=PALETTE["blue"],
                   fs=12).move_to([0, -3.05, 0])
        cau = chip("caution: the sample size\nis not stated", w=W, h=0.95, border=PALETTE["miss"], color=PALETTE["miss"],
                   fs=14).move_to([0, -1.4, 0])

        def paint(idxs, col, t=0.9):
            self.play(*[dots[i].animate.set_fill(col, 1).set_stroke(col) for i in idxs], run_time=t)

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        self.play(FadeIn(dots), FadeIn(legend), run_time=0.8)
        wait_until(self, 6.0)
        self.play(FadeIn(src), run_time=0.4)
        wait_until(self, 9.3)
        reveal(self, s1)
        paint(range(0, 7), PALETTE["good"], 0.7)
        wait_until(self, 14.2)
        self.play(FadeOut(s1), run_time=0.3)
        reveal(self, s2)
        paint(range(7, 39), PALETTE["miss"], 1.0)
        wait_until(self, 18.6)
        self.play(FadeOut(s2), run_time=0.3)
        reveal(self, s3)
        paint(range(39, 100), PALETTE["dim"], 1.2)
        wait_until(self, 22.0)
        self.play(FadeIn(mid, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 23.9)
        self.play(FadeIn(opn, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 28.2)
        self.play(FadeOut(s3), run_time=0.3)
        self.play(FadeIn(cau, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 33.1)


class B06_WhereItMatters(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Disclose where it matters", color=PALETTE["ink"], font_size=19, weight="BOLD").move_to([0, 3.1, 0])
        src = src_chip("IAB framework for responsible\nAI in advertising (Jan 2026)", w=W, h=0.55, fs=10).move_to([0, 2.5, 0])

        l_box = card_bg(W, 1.3, stroke_color=PALETTE["miss"])
        tags = VGroup(*[label_tag(0.38, PALETTE["dim"]) for _ in range(8)]).arrange_in_grid(2, 4, buff=0.22)
        l_head = Text("label everything", font_size=15, color=PALETTE["ink"], weight="BOLD")
        l_inner = VGroup(l_head, tags).arrange(DOWN, buff=0.15).move_to(l_box.get_center())
        l_cross = cross_mark(0.7).move_to(l_box.get_corner(UR) + LEFT * 0.35 + DOWN * 0.35)
        left = VGroup(l_box, VGroup(l_inner, l_cross)).move_to([0, 1.3, 0])
        r_box = card_bg(W, 1.3, stroke_color=PALETTE["good"])
        r_head = Text("disclose when AI could mislead", font_size=13, color=PALETTE["ink"], weight="BOLD")
        r_tag = label_tag(0.8, PALETTE["good"])
        r_inner = VGroup(r_head, r_tag).arrange(DOWN, buff=0.18).move_to(r_box.get_center())
        r_check = check_mark(0.5).move_to(r_box.get_corner(DR) + LEFT * 0.4 + UP * 0.4)
        right = VGroup(r_box, VGroup(r_inner, r_check)).move_to([0, -0.2, 0])

        def ex_card(icon, label, y):
            box = card_bg(W, 0.9, stroke_color=PALETTE["accent"])
            inner = VGroup(icon, fit(lines(label, 12, PALETTE["ink"], buff=0.05), 2.3)).arrange(RIGHT, buff=0.25)
            fit_in(inner, W - 0.3, 0.75)
            return VGroup(box, inner.move_to(box.get_center())).move_to([0, y, 0])
        e1 = ex_card(wave_icon(0.7), "an AI voice of a real person\nsaying things they never said", -1.65)
        e2 = ex_card(robot(0.6), "a synthetic avatar or chatbot\nthat acts like a human", -2.75)

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.9)
        self.play(FadeIn(src), run_time=0.4)
        wait_until(self, 6.5)
        reveal(self, left)
        wait_until(self, 9.2)
        reveal(self, right)
        wait_until(self, 12.8)
        reveal(self, e1, 0.35, 0.4)
        wait_until(self, 17.9)
        reveal(self, e2, 0.35, 0.4)
        wait_until(self, 21.6)


class B07_MyPerspective(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("My view", color=PALETTE["ink"], font_size=24, weight="BOLD").move_to([0, 3.1, 0])
        opin = chip("my opinions, not findings", w=3.0, h=0.4, border=PALETTE["accent"], color=PALETTE["accent"], fs=12
                    ).move_to([0, 2.55, 0])

        less = chip("less about AI", w=3.0, h=0.7, border=PALETTE["dim"], color=PALETTE["dim"], fs=20).move_to([0, 1.5, 0])
        more = chip("more about\nfeeling tricked", w=W, h=1.2, border=PALETTE["accent"], color=PALETTE["accent"], fs=24
                    ).move_to([0, 0.3, 0])
        a1 = chip("a label alone may\nnot build trust", w=W, h=0.8, border=PALETTE["border"], color=PALETTE["ink"], fs=15
                  ).move_to([0, -1.3, 0])
        a2 = chip("hiding AI could hurt\nif people find out later", w=W, h=0.8, border=PALETTE["miss"],
                  color=PALETTE["miss"], fs=15).move_to([0, -2.35, 0])

        def idea(n, icon, label, y):
            box = card_bg(W, 1.45, stroke_color=PALETTE["accent"])
            nb = num_badge(n, s=0.8)
            t = left_lines(label, 12, PALETTE["ink"])
            inner = VGroup(nb, icon, t).arrange(RIGHT, buff=0.22)
            fit_in(inner, W - 0.3, 1.2)
            return VGroup(box, inner.move_to(box.get_center())).move_to([0, y, 0])
        i1 = idea(1, label_tag(0.8), "clear, plain wording\nwhere people can see it", 1.4)
        trio = VGroup(pic_icon(0.45), vid_icon(0.45), wave_icon(0.5)).arrange(RIGHT, buff=0.12)
        i2 = idea(2, trio, "extra care with images,\nvideo, and voice", -0.2)
        i3 = idea(3, megaphone(0.7), "make the ad itself useful;\na label can't fix a\nmisleading ad", -1.8)
        data = chip("the data fit this view:\nmost people are neutral", w=W, h=0.6, border=PALETTE["ink"],
                    color=PALETTE["ink"], fs=13).move_to([0, -3.0, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.4)
        self.play(FadeIn(less, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 4.1)
        self.play(FadeIn(more, shift=UP * 0.1), run_time=0.6)
        wait_until(self, 6.2)
        self.play(FadeIn(a1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 8.6)
        self.play(FadeIn(a2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 12.2)
        self.play(FadeOut(VGroup(less, more, a1, a2)), run_time=0.4)
        wait_until(self, 14.4)
        self.play(FadeIn(opin), run_time=0.4)
        wait_until(self, 16.8)
        reveal(self, i1)
        wait_until(self, 20.7)
        reveal(self, i2)
        wait_until(self, 24.9)
        reveal(self, i3)
        wait_until(self, 29.9)
        self.play(FadeIn(data, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 32.98)


class B08_SourcesNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = Text("A note on the numbers", color=PALETTE["ink"], font_size=22, weight="BOLD").move_to([0, 3.0, 0])
        box = card_bg(W, 3.2, stroke_color=PALETTE["ink"]).move_to([0, 1.0, 0])
        a = lines("Figures come from\nindustry surveys by\nIAB (Williamson et al., 2026)\nand Klaviyo via eMarketer (2026).",
                  15, PALETTE["ink"], buff=0.1)
        t3 = lines("They show what some people\nsaid, not everyone.", 16, PALETTE["accent"], buff=0.1, weight="BOLD")
        inner = VGroup(a, t3).arrange(DOWN, buff=0.3)
        fit_in(inner, W - 0.3, 2.9)
        inner.move_to(box.get_center())
        n1 = chip("IAB: 505 young US consumers\nand 104 ad executives", w=W, h=0.65, border=PALETTE["dim"],
                  color=PALETTE["dim"], fs=11).move_to([0, -1.1, 0])
        n2 = chip("Klaviyo: sample size not stated", w=W, h=0.45, border=PALETTE["dim"], color=PALETTE["dim"], fs=11
                  ).move_to([0, -1.85, 0])
        n3 = chip("different questions, different groups:\ndon't compare the two directly", w=W, h=0.65,
                  border=PALETTE["dim"], color=PALETTE["dim"], fs=11).move_to([0, -2.6, 0])

        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.3)
        self.play(FadeIn(box), run_time=0.4)
        self.play(FadeIn(a, shift=UP * 0.1), run_time=0.6)
        wait_until(self, 3.8)
        self.play(FadeIn(n1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 5.2)
        self.play(FadeIn(n2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 7.1)
        self.play(FadeIn(t3, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 9.4)
        self.play(FadeIn(n3, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 11.7)
