"""
Manim scenes for made-with-ai-label

A calm, balanced explainer on whether a brand should say "made with AI", sourced from the
user-supplied article "Should a Brand Say 'Made With AI'?" -- IAB (Williamson et al., 2026) and
Klaviyo via eMarketer (2026). Every visual is a generated graphic: simple bars, a dot grid, and
generic icons (an ad frame, a megaphone, a label tag, a question mark, an AI helper). No real
brand or company logos (IAB, Klaviyo and eMarketer appear only as plain text) and no photos of
real people. One or two numbers on screen at a time. The survey caveats are shown on screen, and
the author's three ideas are labeled "my opinions, not findings". House Claude palette; reveals are
timed to the narration word clock (mp3/words.json).

B00B_FirstQuestion       -- "Did anyone tell me?"; the title card; research, then my view
B01_WhatIsHappening      -- AI helps make images, video, words in ads; two questions
B02_PerceptionGap        -- IAB: 505 / 104 asked; 82% vs 45%; gap 32 (2024) -> 37 (2026)
B03_AgeMatters           -- Gen Z 39% vs Millennials 20%; inauthentic, disconnected, unethical
B04_DoesALabelBuildTrust -- Klaviyo via eMarketer: 7% more, ~32% less, 61% neutral (100-dot grid)
B05_WhyTheyWantToKnow    -- want disclosure; 73%; practice lags behind
B06_WhereItMatters       -- IAB framework: not blanket labels, disclose where AI could mislead
B07_MyPerspective        -- less about AI, more about feeling tricked; three ideas (opinions)
B08_SourcesNote          -- the required on-screen sources note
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


# --- scenes -----------------------------------------------------------------

class B00B_FirstQuestion(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        # phase 1: "Is the ad good?" is not the first question; "Did anyone tell me?" is
        ad = ad_frame(3.2, 4.0).move_to([-3.6, -0.2, 0])
        q1 = chip("Is the ad good?", w=5.0, h=0.95, border=PALETTE["dim"], color=PALETTE["dim"], fs=28).move_to([2.4, 1.1, 0])
        x1 = cross_mark(1.0).move_to([5.55, 1.1, 0])
        q2 = chip("Did anyone tell me?", w=5.0, h=0.95, border=PALETTE["accent"], color=PALETTE["accent"], fs=28
                  ).move_to([2.4, -1.0, 0])
        tag = label_tag(1.0).move_to([-0.55, -1.0, 0])

        # phase 2: the title card
        t1 = Text("Should a Brand Say", color=PALETTE["ink"], font_size=50, weight="BOLD")
        t2 = Text('"Made With AI"?', color=PALETTE["accent"], font_size=50, weight="BOLD")
        title = VGroup(t1, t2).arrange(DOWN, buff=0.25).move_to([0, 0.8, 0])
        rule = Line(LEFT * 1.1, RIGHT * 1.1, color=PALETTE["accent"], stroke_width=3).move_to([0, -0.4, 0])
        sub = fit(Text("Why honesty may matter more than the label", color=PALETTE["ink"], font_size=28), 11.0
                  ).move_to([0, -1.1, 0])

        # phase 3: research, then my view; balanced
        c1 = chip("what recent research found", w=5.2, h=0.95, border=PALETTE["blue"], color=PALETTE["blue"], fs=26
                  ).move_to([-3.2, 0.4, 0])
        ar = Arrow([-0.3, 0.4, 0], [0.6, 0.4, 0], buff=0, color=PALETTE["dim"], stroke_width=4,
                   max_tip_length_to_length_ratio=0.4)
        c2 = chip("then my own view", w=4.6, h=0.95, border=PALETTE["accent"], color=PALETTE["accent"], fs=26
                  ).move_to([3.4, 0.4, 0])
        c3 = chip("I'll try to stay balanced", w=6.4, h=0.7, border=PALETTE["ink"], color=PALETTE["ink"], fs=22
                  ).move_to([0, -1.5, 0])

        self.play(FadeIn(ad, shift=UP * 0.1), run_time=0.7)
        wait_until(self, 1.3)
        self.play(FadeIn(q1, shift=LEFT * 0.1), run_time=0.5)
        wait_until(self, 2.1)
        self.play(FadeIn(x1), run_time=0.3)
        wait_until(self, 3.0)
        self.play(FadeIn(q2, shift=LEFT * 0.1), FadeIn(tag), run_time=0.6)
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
        self.play(FadeIn(c1, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 13.5)
        self.play(FadeIn(ar), FadeIn(c2, shift=LEFT * 0.1), run_time=0.6)
        wait_until(self, 15.2)
        self.play(FadeIn(c3, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 16.5)


class B01_WhatIsHappening(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("What is happening", color=PALETTE["ink"], font_size=32, weight="BOLD").move_to([-3.9, 3.05, 0])

        bot = robot(1.3).move_to([-5.15, 0.85, 0])
        bot_lab = Text("AI helper", color=PALETTE["accent"], font_size=18, weight="BOLD").next_to(bot, DOWN, buff=0.22)
        arrow = Arrow([-4.45, 0.85, 0], [-3.15, 0.85, 0], buff=0, color=PALETTE["accent"], stroke_width=4,
                      max_tip_length_to_length_ratio=0.25)

        def tile(icon, label, x):
            box = card_bg(2.5, 2.3, stroke_color=PALETTE["blue"])
            ic = icon.copy().scale(1.5).move_to(box.get_center() + UP * 0.35)
            tx = Text(label, font_size=22, color=PALETTE["ink"]).move_to(box.get_center() + DOWN * 0.7)
            return VGroup(box, VGroup(ic, tx)).move_to([x, 0.85, 0])
        t_img = tile(pic_icon(1.0), "images", -1.85)
        t_vid = tile(vid_icon(1.0), "video", 0.95)
        t_cpy = tile(copy_icon(1.0), "words", 3.75)
        cap = Text("in ads", color=PALETTE["dim"], font_size=22).move_to([0.95, 2.45, 0])

        q1 = VGroup(card_bg(5.7, 1.2, stroke_color=PALETTE["accent"]), VGroup(
            q_mark(0.9), fit(Text("How do people\nfeel about it?", font_size=24, color=PALETTE["ink"], line_spacing=1.1), 3.5)
        ).arrange(RIGHT, buff=0.35)).move_to([-3.1, -1.75, 0])
        q1[1].move_to(q1[0].get_center())
        q2 = VGroup(card_bg(5.7, 1.2, stroke_color=PALETTE["accent"]), VGroup(
            label_tag(1.0), fit(Text("Does telling them\nmake a difference?", font_size=24, color=PALETTE["ink"],
                                     line_spacing=1.1), 3.5)
        ).arrange(RIGHT, buff=0.35)).move_to([3.1, -1.75, 0])
        q2[1].move_to(q2[0].get_center())
        note = chip("two industry surveys", w=4.6, h=0.5, border=PALETTE["dim"], color=PALETTE["dim"], fs=18
                    ).move_to([0, -3.0, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.6)
        self.play(FadeIn(bot, shift=RIGHT * 0.1), FadeIn(bot_lab), run_time=0.5)
        wait_until(self, 2.3)
        self.play(Create(arrow), run_time=0.4)
        wait_until(self, 2.9)
        reveal(self, t_img)
        wait_until(self, 3.7)
        reveal(self, t_vid)
        wait_until(self, 4.4)
        reveal(self, t_cpy)
        wait_until(self, 5.1)
        self.play(FadeIn(cap), run_time=0.3)
        wait_until(self, 8.4)
        reveal(self, q1, 0.35, 0.4)
        wait_until(self, 10.4)
        reveal(self, q2, 0.35, 0.4)
        wait_until(self, 12.6)
        self.play(FadeIn(note, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 15.2)


class B02_PerceptionGap(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("A perception gap", color=PALETTE["ink"], font_size=32, weight="BOLD").move_to([-4.3, 3.05, 0])
        src = src_chip("IAB survey (Williamson et al., 2026)", w=5.6, h=0.45).move_to([3.0, 3.05, 0])

        # phase 1: who was asked
        def who_card(big, label, col, x):
            box = card_bg(4.6, 3.0, stroke_color=col)
            p = person(1.2, col)
            b = Text(big, color=col, font_size=56, weight="BOLD")
            l = lines(label, 22, PALETTE["ink"], buff=0.06)
            inner = VGroup(p, b, l).arrange(DOWN, buff=0.18)
            fit_in(inner, 4.2, 2.7)
            inner.move_to(box.get_center())
            return VGroup(box, inner).move_to([x, 0.2, 0])
        w1 = who_card("505", "young consumers\nin the US", PALETTE["blue"], -2.7)
        w2 = who_card("104", "advertising executives\nin the US", PALETTE["accent"], 2.7)

        # phase 2: 82 vs 45
        base = Line([-5.2, -2.3, 0], [5.2, -2.3, 0], color=PALETTE["border"], stroke_width=3)
        k = 0.034
        bar1 = Rectangle(width=1.7, height=82 * k, fill_color=PALETTE["accent"], fill_opacity=1, stroke_width=0)
        bar1.move_to([-2.6, -2.3 + 82 * k / 2, 0])
        bar2 = Rectangle(width=1.7, height=45 * k, fill_color=PALETTE["blue"], fill_opacity=1, stroke_width=0)
        bar2.move_to([2.6, -2.3 + 45 * k / 2, 0])
        v1 = Text("82%", color=PALETTE["accent"], font_size=48, weight="BOLD").next_to(bar1, UP, buff=0.2)
        v2 = Text("45%", color=PALETTE["blue"], font_size=48, weight="BOLD").next_to(bar2, UP, buff=0.2)
        l1 = lines("executives thought young\npeople feel positive", 20, PALETTE["ink"], buff=0.05
                   ).next_to(base, DOWN, buff=0.12).set_x(-2.6)
        l2 = lines("those consumers who\ndid feel positive", 20, PALETTE["ink"], buff=0.05
                   ).next_to(base, DOWN, buff=0.12).set_x(2.6)
        cap2 = Text("feel positive about AI ads", color=PALETTE["dim"], font_size=22).move_to([0, 2.15, 0])

        # phase 3: the gap, 32 then 37
        g_cap = Text("the gap, in percentage points", color=PALETTE["dim"], font_size=24).move_to([0, 1.65, 0])
        ky = 0.12
        y1, y2 = 0.55, -0.95
        lab1 = Text("2024", font_size=30, color=PALETTE["ink"]).move_to([-3.6, y1, 0], aligned_edge=RIGHT)
        lab2 = Text("2026", font_size=30, color=PALETTE["ink"]).move_to([-3.6, y2, 0], aligned_edge=RIGHT)
        gb1 = Rectangle(width=32 * ky, height=0.9, fill_color=PALETTE["blue"], fill_opacity=1, stroke_width=0
                        ).move_to([-3.3, y1, 0], aligned_edge=LEFT)
        gb2 = Rectangle(width=37 * ky, height=0.9, fill_color=PALETTE["accent"], fill_opacity=1, stroke_width=0
                        ).move_to([-3.3, y2, 0], aligned_edge=LEFT)
        gv1 = Text("32", font_size=44, color=PALETTE["blue"], weight="BOLD").next_to(gb1, RIGHT, buff=0.3)
        gv2 = Text("37", font_size=44, color=PALETTE["accent"], weight="BOLD").next_to(gb2, RIGHT, buff=0.3)

        # phase 4: the takeaway
        take = chip("the people who make ads may be more hopeful about AI\nthan the people who see them",
                    w=10.6, h=1.0, border=PALETTE["ink"], color=PALETTE["ink"], fs=24).move_to([0, -2.4, 0])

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


class B03_AgeMatters(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Age matters too", color=PALETTE["ink"], font_size=32, weight="BOLD").move_to([-4.3, 3.05, 0])
        src = src_chip("IAB (Williamson et al., 2026; IAB, 2026)", w=5.6, h=0.45).move_to([3.0, 3.05, 0])
        cap = Text("feel negative about AI ads", color=PALETTE["dim"], font_size=24).move_to([0, 2.1, 0])

        lg, bg_, vg = hbar_row("Gen Z", 39, 0.12, PALETTE["miss"], 0.8)
        lm, bm, vm = hbar_row("Millennials", 20, 0.12, PALETTE["blue"], -0.65)
        twice = chip("nearly twice as likely", w=4.0, h=0.6, border=PALETTE["ink"], color=PALETTE["ink"], fs=20
                     ).move_to([4.15, -0.65, 0])
        ws = ["inauthentic", "disconnected", "unethical"]
        wc = [chip(w, w=2.9, h=0.6, border=PALETTE["miss"], color=PALETTE["miss"], fs=20) for w in ws]
        wl = Text("most Gen Z respondents described brands that use AI as", color=PALETTE["ink"], font_size=22
                  ).move_to([0, -2.0, 0])
        row = VGroup(*wc).arrange(RIGHT, buff=0.3).move_to([0, -2.85, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.9)
        self.play(FadeIn(src), run_time=0.4)
        wait_until(self, 2.4)
        self.play(FadeIn(cap), run_time=0.4)
        wait_until(self, 7.3)
        self.play(FadeIn(lg), GrowFromEdge(bg_, LEFT), run_time=0.8)
        self.play(FadeIn(vg), run_time=0.3)
        wait_until(self, 9.6)
        self.play(FadeIn(lm), GrowFromEdge(bm, LEFT), run_time=0.7)
        self.play(FadeIn(vm), run_time=0.3)
        wait_until(self, 10.6)
        self.play(FadeIn(twice, shift=LEFT * 0.1), run_time=0.5)
        wait_until(self, 11.4)
        self.play(FadeIn(wl, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 14.9)
        self.play(FadeIn(wc[0], shift=UP * 0.1), run_time=0.4)
        wait_until(self, 16.2)
        self.play(FadeIn(wc[1], shift=UP * 0.1), run_time=0.4)
        wait_until(self, 17.4)
        self.play(FadeIn(wc[2], shift=UP * 0.1), run_time=0.4)
        wait_until(self, 18.17)


class B04_DoesALabelBuildTrust(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Does a label build trust?", color=PALETTE["ink"], font_size=30, weight="BOLD").move_to([-3.2, 3.05, 0])
        src = src_chip("Klaviyo survey, reported by eMarketer (2026)", w=5.6, h=0.45).move_to([3.5, 3.05, 0])

        dots = VGroup(*[Circle(radius=0.15, stroke_color=PALETTE["border"], stroke_width=2.5, fill_opacity=0)
                        for _ in range(100)]).arrange_in_grid(10, 10, buff=0.13).move_to([-3.3, -0.3, 0])
        legend = chip("illustration: each dot is about 1 in 100 people", w=5.4, h=0.42, border=PALETTE["dim"],
                      color=PALETTE["dim"], fs=14).move_to([-3.3, -2.95, 0])

        def stat(big, label, col):
            box = card_bg(5.2, 2.0, stroke_color=col)
            t = VGroup(Text(big, color=col, font_size=58, weight="BOLD"), lines(label, 22, PALETTE["ink"], buff=0.06)
                       ).arrange(DOWN, buff=0.12)
            return VGroup(box, fit_in(t, 4.8, 1.8).move_to(box.get_center())).move_to([3.5, 1.0, 0])
        s1 = stat("7%", "trust a brand MORE when it\nclearly uses AI", PALETTE["good"])
        s2 = stat("about 32%", "trust it LESS", PALETTE["miss"])
        s3 = stat("61%", "feel NEUTRAL", PALETTE["dim"])
        mid = chip("most people sit in the middle", w=5.2, h=0.6, border=PALETTE["ink"], color=PALETTE["ink"], fs=22
                   ).move_to([3.5, -0.75, 0])
        opn = chip("open to AI, but not yet firmly trusting it", w=5.6, h=0.6, border=PALETTE["blue"],
                   color=PALETTE["blue"], fs=20).move_to([3.5, -1.65, 0])
        cau = chip("caution: the sample size is not stated", w=5.6, h=0.6, border=PALETTE["miss"], color=PALETTE["miss"],
                   fs=20).move_to([3.5, -2.85, 0])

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
        wait_until(self, 28.3)
        self.play(FadeIn(cau, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 33.1)


class B05_WhyTheyWantToKnow(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Why people still want to know", color=PALETTE["ink"], font_size=28, weight="BOLD"
                     ).move_to([-3.2, 3.05, 0])
        src = src_chip("IAB survey (Williamson et al., 2026)", w=5.2, h=0.45).move_to([3.5, 3.05, 0])

        # phase 1: more than half want disclosure
        bw = 9.0
        track = Rectangle(width=bw, height=0.75, fill_color=PALETTE["card"], fill_opacity=1, stroke_color=PALETTE["border"],
                          stroke_width=2).move_to([0, 1.55, 0])
        fill = Rectangle(width=bw * 0.62, height=0.75, fill_color=PALETTE["accent"], fill_opacity=1, stroke_width=0)
        fill.move_to(track.get_left() + RIGHT * bw * 0.62 / 2)
        half = Line([0, 1.1, 0], [0, 2.0, 0], color=PALETTE["ink"], stroke_width=3)
        half_l = Text("half", font_size=18, color=PALETTE["ink"]).next_to(half, UP, buff=0.05)
        bar_l = lines("more than half of young consumers want disclosure for:", 22, PALETTE["ink"]).move_to([0, 0.55, 0])
        c_a = chip_auto("fully AI-made ads", fs=20, border=PALETTE["accent"], h=0.6, pad=0.6)
        c_b = chip_auto("AI images", fs=20, border=PALETTE["accent"], h=0.6, pad=0.6)
        c_c = chip_auto("AI video", fs=20, border=PALETTE["accent"], h=0.6, pad=0.6)
        crow = VGroup(c_a, c_b, c_c).arrange(RIGHT, buff=0.3).move_to([0, -0.35, 0])

        # phase 1b: consumers want it more than advertisers do
        ck = 0.1
        r1l = Text("consumers want it", font_size=22, color=PALETTE["ink"]).move_to([-2.2, -1.3, 0], aligned_edge=RIGHT)
        r1 = Rectangle(width=6.4, height=0.55, fill_color=PALETTE["blue"], fill_opacity=1, stroke_width=0
                       ).move_to([-1.95, -1.3, 0], aligned_edge=LEFT)
        r2l = Text("advertisers do", font_size=22, color=PALETTE["ink"]).move_to([-2.2, -2.0, 0], aligned_edge=RIGHT)
        r2 = Rectangle(width=4.2, height=0.55, fill_color=PALETTE["dim"], fill_opacity=1, stroke_width=0
                       ).move_to([-1.95, -2.0, 0], aligned_edge=LEFT)
        esp = chip_auto("especially video and copy", fs=20, border=PALETTE["ink"], color=PALETTE["ink"], h=0.6, pad=0.6
                        ).move_to([0, -2.9, 0])
        cmp_g = VGroup(r1l, r1, r2l, r2, esp)

        # phase 2: 73%
        big = Text("73%", color=PALETTE["good"], font_size=120, weight="BOLD").move_to([0, 0.7, 0])
        cap = lines("said knowing an ad was made with AI would raise,\nor not change, their likelihood to buy", 26,
                    PALETTE["ink"], buff=0.1).move_to([0, -0.75, 0])
        cav = chip("the report does not say how many would be more likely", w=8.2, h=0.6, border=PALETTE["dim"],
                   color=PALETTE["dim"], fs=20).move_to([0, -2.1, 0])

        # phase 3: practice lags behind
        pl = lines("but practice lags behind", 28, PALETTE["accent"], weight="BOLD").move_to([0, 2.45, 0])
        p1l = lines("most advertisers disclose at least sometimes", 22, PALETTE["ink"]).move_to([0, 0.75, 0])
        p1 = Rectangle(width=8.4, height=0.6, fill_color=PALETTE["good"], fill_opacity=1, stroke_width=0
                       ).move_to([-4.2, 0.1, 0], aligned_edge=LEFT)
        p2l = lines("but fewer than half do it every time", 22, PALETTE["ink"]).move_to([0, -0.95, 0])
        p2 = Rectangle(width=3.8, height=0.6, fill_color=PALETTE["miss"], fill_opacity=1, stroke_width=0
                       ).move_to([-4.2, -1.6, 0], aligned_edge=LEFT)
        ptrack = Rectangle(width=8.4, height=0.6, fill_opacity=0, stroke_color=PALETTE["border"], stroke_width=2
                           ).move_to([-4.2, -1.6, 0], aligned_edge=LEFT)
        phalf = Line([0, -1.95, 0], [0, -1.25, 0], color=PALETTE["ink"], stroke_width=3)

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.2)
        self.play(FadeIn(src), run_time=0.4)
        self.play(FadeIn(track), FadeIn(half), FadeIn(half_l), run_time=0.5)
        wait_until(self, 2.8)
        self.play(GrowFromEdge(fill, LEFT), run_time=1.0)
        wait_until(self, 4.2)
        self.play(FadeIn(bar_l, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 6.4)
        self.play(FadeIn(c_a, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 9.0)
        self.play(FadeIn(c_b, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 10.3)
        self.play(FadeIn(c_c, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 11.9)
        self.play(FadeIn(r1l), GrowFromEdge(r1, LEFT), run_time=0.7)
        wait_until(self, 12.6)
        self.play(FadeIn(r2l), GrowFromEdge(r2, LEFT), run_time=0.6)
        wait_until(self, 14.0)
        self.play(FadeIn(esp, shift=LEFT * 0.1), run_time=0.4)
        wait_until(self, 16.2)
        self.play(FadeOut(VGroup(track, fill, half, half_l, bar_l, crow, cmp_g)), run_time=0.4)
        wait_until(self, 19.0)
        self.play(FadeIn(big, scale=0.8), run_time=0.6)
        wait_until(self, 20.0)
        self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 24.6)
        self.play(FadeIn(cav, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 27.8)
        self.play(FadeOut(VGroup(big, cap, cav)), run_time=0.4)
        self.play(FadeIn(pl), run_time=0.4)
        wait_until(self, 30.5)
        self.play(FadeIn(p1l), GrowFromEdge(p1, LEFT), run_time=0.8)
        wait_until(self, 33.5)
        self.play(FadeIn(p2l), FadeIn(ptrack), FadeIn(phalf), run_time=0.4)
        self.play(GrowFromEdge(p2, LEFT), run_time=0.7)
        wait_until(self, 36.04)


class B06_WhereItMatters(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = Text("Disclose where it matters", color=PALETTE["ink"], font_size=30, weight="BOLD").move_to([-3.3, 3.05, 0])
        src = src_chip("IAB framework for responsible AI in advertising (Jan 2026)", w=6.4, h=0.45).move_to([3.0, 3.05, 0])

        # left: label everything (not recommended)
        l_box = card_bg(5.7, 2.4, stroke_color=PALETTE["miss"])
        tags = VGroup(*[label_tag(0.5, PALETTE["dim"]) for _ in range(8)]).arrange_in_grid(2, 4, buff=0.3)
        l_head = Text("label everything", font_size=24, color=PALETTE["ink"], weight="BOLD")
        l_inner = VGroup(l_head, tags).arrange(DOWN, buff=0.3).move_to(l_box.get_center())
        l_cross = cross_mark(1.0).move_to(l_box.get_corner(UR) + LEFT * 0.45 + DOWN * 0.4)
        left = VGroup(l_box, VGroup(l_inner, l_cross)).move_to([-3.2, 0.55, 0])
        # right: disclose where it could mislead
        r_box = card_bg(5.7, 2.4, stroke_color=PALETTE["good"])
        r_head = Text("disclose when AI could mislead", font_size=20, color=PALETTE["ink"], weight="BOLD")
        r_tag = label_tag(1.3, PALETTE["good"])
        r_inner = VGroup(r_head, r_tag).arrange(DOWN, buff=0.4).move_to(r_box.get_center() + DOWN * 0.2)
        r_check = check_mark(0.8).move_to(r_box.get_corner(UR) + LEFT * 0.45 + DOWN * 0.4)
        right = VGroup(r_box, VGroup(r_inner, r_check)).move_to([3.2, 0.55, 0])

        def ex_card(icon, label, x, col):
            box = card_bg(5.7, 1.3, stroke_color=col)
            inner = VGroup(icon, fit(lines(label, 20, PALETTE["ink"], buff=0.05), 3.9)).arrange(RIGHT, buff=0.35)
            inner.move_to(box.get_center())
            return VGroup(box, inner).move_to([x, -2.05, 0])
        e1 = ex_card(wave_icon(1.0), "an AI voice of a real person\nsaying things they never said", -3.2, PALETTE["accent"])
        e2 = ex_card(robot(0.8), "a synthetic avatar or chatbot\nthat acts like a human", 3.2, PALETTE["accent"])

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

        title = Text("My view", color=PALETTE["ink"], font_size=32, weight="BOLD").move_to([-5.3, 3.05, 0])
        opin = chip("my opinions, not findings", w=4.6, h=0.5, border=PALETTE["accent"], color=PALETTE["accent"], fs=18
                    ).move_to([4.0, 3.05, 0])

        # phase 1: the central issue
        less = chip("less about AI", w=6.4, h=0.95, border=PALETTE["dim"], color=PALETTE["dim"], fs=30).move_to([0, 1.7, 0])
        more = chip("more about feeling tricked", w=8.4, h=1.15, border=PALETTE["accent"], color=PALETTE["accent"], fs=36
                    ).move_to([0, 0.3, 0])
        a1 = chip("a label alone may\nnot build trust", w=5.5, h=0.95, border=PALETTE["border"], color=PALETTE["ink"],
                  fs=22).move_to([-3.3, -1.6, 0])
        a2 = chip("hiding AI could hurt\nif people find out later", w=5.5, h=0.95, border=PALETTE["miss"],
                  color=PALETTE["miss"], fs=22).move_to([3.3, -1.6, 0])

        # phase 2: three ideas
        def idea(n, icon, label, x):
            box = card_bg(3.9, 3.3, stroke_color=PALETTE["accent"])
            nb = num_badge(n)
            t = lines(label, 22, PALETTE["ink"], buff=0.08)
            inner = VGroup(nb, icon, t).arrange(DOWN, buff=0.28)
            fit_in(inner, 3.5, 3.0)
            inner.move_to(box.get_center())
            return VGroup(box, inner).move_to([x, -0.2, 0])
        i1 = idea(1, label_tag(1.3), "clear, plain wording\nwhere people can see it", -4.3)
        trio = VGroup(pic_icon(0.7), vid_icon(0.7), wave_icon(0.8)).arrange(RIGHT, buff=0.25)
        i2 = idea(2, trio, "extra care with images,\nvideo, and voice", 0.0)
        i3 = idea(3, megaphone(1.1), "make the ad itself useful;\na label can't fix a misleading ad", 4.3)
        data = chip("the data fit this view: most people are neutral", w=8.4, h=0.6, border=PALETTE["ink"],
                    color=PALETTE["ink"], fs=22).move_to([0, -2.75, 0])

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

        head = Text("A note on the numbers", color=PALETTE["ink"], font_size=32, weight="BOLD").move_to([0, 2.65, 0])
        box = card_bg(11.6, 3.0, stroke_color=PALETTE["ink"]).move_to([0, 0.5, 0])
        t1 = Text("Figures come from industry surveys by", font_size=28, color=PALETTE["ink"])
        t2 = Text("IAB (Williamson et al., 2026) and Klaviyo via eMarketer (2026).", font_size=28, color=PALETTE["ink"])
        t3 = Text("They show what some people said, not everyone.", font_size=30, color=PALETTE["accent"], weight="BOLD")
        a = VGroup(t1, t2).arrange(DOWN, buff=0.15)
        inner = VGroup(a, t3).arrange(DOWN, buff=0.4)
        fit(inner, 10.8)
        inner.move_to(box.get_center())
        n1 = chip("IAB: 505 young US consumers\nand 104 ad executives", w=5.9, h=0.8, border=PALETTE["dim"],
                  color=PALETTE["dim"], fs=17).move_to([-3.3, -2.0, 0])
        n2 = chip("Klaviyo: sample size not stated", w=5.4, h=0.8, border=PALETTE["dim"], color=PALETTE["dim"], fs=17
                  ).move_to([3.4, -2.0, 0])
        n3 = chip("different questions, different groups: don't compare the two directly", w=9.4, h=0.55,
                  border=PALETTE["dim"], color=PALETTE["dim"], fs=17).move_to([0, -2.85, 0])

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
