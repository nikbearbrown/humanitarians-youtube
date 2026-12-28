"""
Manim scenes for ai-writes-first-draft (9:16)

A calm, balanced explainer on where a human editor still earns their keep when AI writes the first
draft, sourced from the user-supplied article "AI Writes the First Draft. Someone Still Has to Sign It."
(Meta via MediaPost, Google Asset Studio, Marketplace Pulse, New Engen, Linnworks, Omniconvert,
eCommerce Fastlane, Crealytics and an Optimizely/Savanta survey -- see FACTCHECK.md). Every visual is a
generated graphic: a robot, a draft page, a pen, a magnifying glass, a checklist, a signature line and
simple bars. No real company logos (Meta, Google, Optimizely and the rest appear only as plain text) and
no photos of real people. One or two numbers on screen at a time. Source caveats stay on screen and the
four review ideas are labeled "my own ideas, not findings". House Claude palette; reveals are timed to
the narration word clock (mp3/words.json).

B00B_WhoSigns          -- AI writes the first draft; who signs it? the title card; sources, then my view
B01_ContentAtScale     -- Meta 9M+ (its own number), Google Ads assets from a brief, 83.4% of sellers
B02_WhatBrandsHandOver -- reviews, resizing, headline variations; a fast assistant for the boring part
B03_WhereCopySlips     -- fluent but wrong (Linnworks, Omniconvert); sameness; one filler sentence
B04_HiddenCostOfSpeed  -- 76% edit/fact-check 3+ hours a week; 4% save time at every stage; writing -> checking
B05_AdsAndVisuals      -- human-led list; resize vs make up a person; a 10-question checklist; responsibility
B06_ReviewIdeas        -- first draft -> voice -> facts -> named person -> final (my ideas, not findings)
B07_SourcesNote        -- the required on-screen sources note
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

def clip_icon(s=1.0, color=None):
    """A generic checklist clipboard."""
    c = color or PALETTE["accent"]
    board = RoundedRectangle(corner_radius=0.12, width=1.2, height=1.5, fill_color=PALETTE["card"], fill_opacity=1,
                             stroke_color=c, stroke_width=5)
    clip = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.22, fill_color=c, fill_opacity=1,
                            stroke_width=0).move_to(board.get_top())
    rows = VGroup()
    for i in range(3):
        bx = Square(side_length=0.2, color=PALETTE["dim"], stroke_width=3).move_to([-0.3, 0.38 - 0.4 * i, 0])
        ln = Line([-0.1, 0.38 - 0.4 * i, 0], [0.38, 0.38 - 0.4 * i, 0], color=PALETTE["dim"], stroke_width=4)
        rows.add(bx, ln)
    return VGroup(board, clip, rows).scale(s)




# --- extra icons -----------------------------------------------------------

def page_icon(w=1.6, h=2.0, color=None, n=5):
    """A generic draft page: a sheet with text lines (no logo, no real text)."""
    c = color or PALETTE["blue"]
    sheet = RoundedRectangle(corner_radius=0.1, width=w, height=h, fill_color=PALETTE["card"], fill_opacity=1,
                             stroke_color=c, stroke_width=4)
    lns = VGroup(*[Line([-w * 0.36, h * 0.3 - (h * 0.6 / max(n - 1, 1)) * i, 0],
                        [w * 0.36 - (0.28 * w if i % 2 else 0.0), h * 0.3 - (h * 0.6 / max(n - 1, 1)) * i, 0],
                        color=PALETTE["dim"], stroke_width=4) for i in range(n)])
    return VGroup(sheet, lns)


def pen_icon(s=1.0, color=None):
    c = color or PALETTE["accent"]
    body = Polygon([-0.14, 0.62, 0], [0.14, 0.62, 0], [0.14, -0.3, 0], [0, -0.62, 0], [-0.14, -0.3, 0],
                   fill_color=PALETTE["card"], fill_opacity=1, color=c, stroke_width=4)
    band = Line([-0.14, 0.38, 0], [0.14, 0.38, 0], color=c, stroke_width=4)
    tip = Polygon([-0.05, -0.46, 0], [0.05, -0.46, 0], [0, -0.62, 0], fill_color=c, fill_opacity=1, stroke_width=0)
    return VGroup(body, band, tip).rotate(PI / 5).scale(s)


def magnifier_icon(s=1.0, color=None):
    c = color or PALETTE["accent"]
    ring = Circle(radius=0.36, color=c, stroke_width=6, fill_color=PALETTE["card"], fill_opacity=1)
    handle = Line([0.26, -0.26, 0], [0.62, -0.62, 0], color=c, stroke_width=8)
    return VGroup(handle, ring).scale(s).shift(LEFT * 0.1 * s + UP * 0.1 * s)


def sig_line(w=2.4, color=None):
    """A signature line: an x, a line, and a pen flourish."""
    c = color or PALETTE["ink"]
    ln = Line([-w / 2, -0.2, 0], [w / 2, -0.2, 0], color=c, stroke_width=4)
    x = Text("x", font_size=26, color=PALETTE["dim"]).move_to([-w / 2 + 0.2, 0.0, 0])
    sc = VMobject(color=PALETTE["accent"], stroke_width=4)
    sc.set_points_smoothly([np.array([-w * 0.2, -0.05, 0]), np.array([-w * 0.1, 0.25, 0]), np.array([0.0, -0.1, 0]),
                            np.array([w * 0.1, 0.28, 0]), np.array([w * 0.22, -0.05, 0]), np.array([w * 0.32, 0.12, 0])])
    return VGroup(ln, x, sc)


def flow_node(label, w=1.95, h=1.1, col=None, fs=18, fill=None):
    c = col or PALETTE["ink"]
    box = card_bg(w, h, stroke_color=c, fill=fill)
    t = fit(lines(label, fs, PALETTE["ink"], buff=0.06), w - 0.25)
    return VGroup(box, t.move_to(box.get_center()))


def arrow_h(x0, x1, y, col=None):
    return Arrow([x0, y, 0], [x1, y, 0], buff=0, color=col or PALETTE["dim"], stroke_width=4,
                 max_tip_length_to_length_ratio=0.45)


def head_l(txt, x):
    return Text(txt, color=PALETTE["ink"], font_size=32, weight="BOLD").move_to([x, 3.05, 0])


def flag_row(label, sub=None, w=6.2, col=None, h=0.95):
    c = col or PALETTE["miss"]
    box = card_bg(w, h, stroke_color=c)
    x = cross_mark(0.8, c)
    items = [Text(label, font_size=22, color=PALETTE["ink"], weight="BOLD")]
    if sub:
        items.append(Text(sub, font_size=16, color=PALETTE["dim"]))
    t = VGroup(*items).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    fit(t, w - 1.5)
    x.move_to(box.get_left() + RIGHT * 0.55)
    t.move_to(box.get_left() + RIGHT * 1.0 + RIGHT * t.width / 2)
    return VGroup(box, VGroup(x, t))


# --- scenes (portrait) ------------------------------------------------------

def head_p(txt, fs=21):
    t = Text(txt, color=PALETTE["ink"], font_size=fs, weight="BOLD")
    return fit(t, W).move_to([0, 3.1, 0])


def arrow_v(y0, y1, x=0.0, col=None):
    return Arrow([x, y0, 0], [x, y1, 0], buff=0, color=col or PALETTE["dim"], stroke_width=3,
                 max_tip_length_to_length_ratio=0.5)


def flag_p(label, sub=None, h=0.8, col=None):
    c = col or PALETTE["miss"]
    box = card_bg(W, h, stroke_color=c)
    x = cross_mark(0.6, c).move_to(box.get_left() + RIGHT * 0.4)
    items = [Text(label, font_size=15, color=PALETTE["ink"], weight="BOLD")]
    if sub:
        items.append(Text(sub, font_size=11, color=PALETTE["dim"]))
    t = VGroup(*items).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    fit(t, W - 1.0)
    t.move_to(box.get_left() + RIGHT * 0.8 + RIGHT * t.width / 2)
    return VGroup(box, VGroup(x, t))


class B00B_WhoSigns(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        bot = robot(0.9).move_to([-0.35, 2.0, 0])
        bot_lab = Text("AI", color=PALETTE["accent"], font_size=18, weight="BOLD").next_to(bot, RIGHT, buff=0.35)
        a1 = arrow_v(1.15, 0.8, -0.35, PALETTE["accent"])
        pg = page_icon(1.3, 1.5).move_to([-0.35, -0.05, 0])
        pg_lab = Text("first draft", color=PALETTE["blue"], font_size=16, weight="BOLD").next_to(pg, RIGHT, buff=0.3)
        a2 = arrow_v(-0.95, -1.3, -0.35)
        sg_box = card_bg(W, 1.5, stroke_color=PALETTE["ink"]).move_to([0, -2.2, 0])
        sg = sig_line(2.2).move_to(sg_box.get_center() + DOWN * 0.15)
        qm = q_mark(0.7).move_to(sg_box.get_center() + UP * 0.38 + RIGHT * 1.1)
        sg_lab = Text("who signs it?", color=PALETTE["accent"], font_size=16, weight="BOLD").move_to([0, -3.1, 0])

        t1 = lines("AI Writes the\nFirst Draft.", 30, PALETTE["ink"], buff=0.1, weight="BOLD")
        t2 = lines("Someone Still Has\nto Sign It.", 30, PALETTE["accent"], buff=0.1, weight="BOLD")
        title = VGroup(t1, t2).arrange(DOWN, buff=0.35).move_to([0, 0.6, 0])
        rule = Line(LEFT * 0.7, RIGHT * 0.7, color=PALETTE["accent"], stroke_width=3).move_to([0, -1.1, 0])
        sub = lines("Where a human editor\nstill earns their keep", 17, PALETTE["ink"]).move_to([0, -1.9, 0])

        c1 = chip("what the sources say", w=W, h=0.9, border=PALETTE["blue"], color=PALETTE["blue"], fs=18).move_to([0, 1.3, 0])
        ar = arrow_v(0.8, 0.3, 0.0)
        c2 = chip("then my own view", w=W, h=0.9, border=PALETTE["accent"], color=PALETTE["accent"], fs=18).move_to([0, -0.35, 0])
        c3 = chip("I'll try to stay balanced", w=W, h=0.7, border=PALETTE["ink"], color=PALETTE["ink"], fs=15).move_to([0, -1.8, 0])

        self.play(FadeIn(bot, shift=DOWN * 0.1), FadeIn(bot_lab), run_time=0.6)
        wait_until(self, 1.9)
        self.play(Create(a1), FadeIn(pg, shift=DOWN * 0.1), FadeIn(pg_lab), run_time=0.6)
        wait_until(self, 3.8)
        self.play(Create(a2), FadeIn(sg_box), FadeIn(sg), run_time=0.5)
        self.play(FadeIn(qm), FadeIn(sg_lab), run_time=0.4)
        wait_until(self, 4.9)
        self.play(FadeOut(VGroup(bot, bot_lab, a1, pg, pg_lab, a2, sg_box, sg, qm, sg_lab)), run_time=0.4)
        wait_until(self, 6.2)
        self.play(FadeIn(t1, shift=UP * 0.12), run_time=0.6)
        wait_until(self, 8.7)
        self.play(FadeIn(t2, shift=UP * 0.12), run_time=0.6)
        wait_until(self, 9.6)
        self.play(FadeIn(rule), FadeIn(sub, shift=UP * 0.1), run_time=0.6)
        wait_until(self, 10.8)
        self.play(FadeOut(VGroup(title, rule, sub)), run_time=0.4)
        wait_until(self, 11.4)
        self.play(FadeIn(c1, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 14.9)
        self.play(FadeIn(ar), FadeIn(c2, shift=UP * 0.1), run_time=0.6)
        wait_until(self, 16.5)
        self.play(FadeIn(c3, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 18.15)


class B03_WhereCopySlips(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_p("Where product copy slips")
        draft = page_icon(1.3, 1.5, PALETTE["blue"], n=5).move_to([0, 1.85, 0])
        fl = chip("reads fluently,\neven when wrong", w=W, h=0.7, border=PALETTE["blue"], color=PALETTE["blue"], fs=14
                  ).move_to([0, 0.6, 0])
        lw = chip("Linnworks (software company)", w=W, h=0.4, border=PALETTE["border"], color=PALETTE["dim"], fs=11
                  ).move_to([0, -0.2, 0])
        r1 = flag_p("invented details", "e.g. 'dishwasher safe' when it isn't", h=0.85).move_to([0, -1.0, 0])
        r2 = flag_p("outdated specs", None, h=0.6).move_to([0, -1.85, 0])
        r3 = flag_p("wrong sizes", None, h=0.6).move_to([0, -2.6, 0])
        om = chip("Omniconvert (conversion company)", w=W, h=0.4, border=PALETTE["border"], color=PALETTE["dim"],
                  fs=11).move_to([0, 2.2, 0])
        o1 = flag_p("made-up material claims", None, h=0.75).move_to([0, 1.3, 0])
        o2 = flag_p("unsupported labels", "like 'dermatologist tested'", h=0.85).move_to([0, 0.2, 0])
        typ = chip("typical patterns,\nnot documented incidents", w=W, h=0.85, border=PALETTE["dim"], color=PALETTE["ink"],
                   fs=14).move_to([0, -1.2, 0])

        def store(x):
            box = card_bg(1.15, 1.0, stroke_color=PALETTE["border"])
            bars = VGroup(*[Line([-0.4, 0, 0], [0.4 - 0.12 * i, 0, 0], color=PALETTE["accent"], stroke_width=5)
                            for i in range(3)]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            return VGroup(box, bars.move_to(box.get_center())).move_to([x, 1.9, 0])
        stores = VGroup(store(-1.25), store(0.0), store(1.25))
        same = chip("same tools, same openers,\nsame filler", w=W, h=0.85, border=PALETTE["accent"],
                    color=PALETTE["accent"], fs=15).move_to([0, 0.6, 0])
        fil = VGroup(card_bg(W, 1.7, stroke_color=PALETTE["ink"]), lines(
            "This product features\nadvanced technology\nfor optimal performance.", 17, PALETTE["ink"], buff=0.1)
        ).move_to([0, -0.5, 0])
        fil[1].move_to(fil[0].get_center())
        lw2 = chip("example from Linnworks", w=2.6, h=0.4, border=PALETTE["border"], color=PALETTE["dim"], fs=11
                   ).move_to([0, 0.7, 0])
        acc = chip("accurate", w=1.7, h=0.55, border=PALETTE["good"], color=PALETTE["good"], fs=15).move_to([-0.95, -2.0, 0])
        nth = chip("says nothing", w=1.7, h=0.55, border=PALETTE["miss"], color=PALETTE["miss"], fs=15).move_to([0.95, -2.0, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.7)
        self.play(FadeIn(draft, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.6)
        self.play(FadeIn(fl, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 4.7)
        self.play(FadeIn(lw), run_time=0.3)
        wait_until(self, 8.2)
        reveal(self, r1)
        wait_until(self, 14.4)
        reveal(self, r2)
        wait_until(self, 16.5)
        reveal(self, r3)
        wait_until(self, 17.9)
        self.play(FadeOut(VGroup(lw, r1, r2, r3, draft, fl)), run_time=0.4)
        wait_until(self, 18.3)
        self.play(FadeIn(om), run_time=0.3)
        wait_until(self, 20.0)
        reveal(self, o1)
        wait_until(self, 21.8)
        reveal(self, o2)
        wait_until(self, 25.0)
        self.play(FadeIn(typ, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 29.0)
        self.play(FadeOut(VGroup(om, o1, o2, typ)), run_time=0.4)
        wait_until(self, 31.6)
        self.play(FadeIn(stores[0], shift=DOWN * 0.1), run_time=0.4)
        self.play(FadeIn(stores[1], shift=DOWN * 0.1), run_time=0.4)
        self.play(FadeIn(stores[2], shift=DOWN * 0.1), run_time=0.4)
        wait_until(self, 34.3)
        self.play(FadeIn(same, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 36.2)
        self.play(FadeOut(VGroup(stores, same)), run_time=0.3)
        wait_until(self, 36.5)
        self.play(FadeIn(lw2), run_time=0.3)
        reveal(self, fil)
        wait_until(self, 38.4)
        self.play(FadeIn(acc, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 39.8)
        self.play(FadeIn(nth, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 40.55)


class B04_HiddenCostOfSpeed(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_p("The hidden cost of speed", 20)
        src = chip("Optimizely survey: 2,003\nmarketing leaders, 7 countries", w=W, h=0.6, border=PALETTE["border"],
                   color=PALETTE["dim"], fs=11).move_to([0, 2.5, 0])
        cav = chip("commissioned by Optimizely", w=W, h=0.45, border=PALETTE["dim"], color=PALETTE["dim"], fs=12
                   ).move_to([0, -3.0, 0])

        def stat(big, label, frac, col, y):
            box = card_bg(W, 2.1, stroke_color=col)
            b = Text(big, color=col, font_size=44, weight="BOLD")
            l = lines(label, 13, PALETTE["ink"], buff=0.06)
            track = Rectangle(width=2.9, height=0.2, fill_color=PALETTE["border"], fill_opacity=1, stroke_width=0)
            fillb = Rectangle(width=max(2.9 * frac, 0.05), height=0.2, fill_color=col, fill_opacity=1, stroke_width=0)
            fillb.align_to(track, LEFT)
            g = VGroup(b, l, VGroup(track, fillb)).arrange(DOWN, buff=0.14).move_to(box.get_center())
            return VGroup(box, g).move_to([0, y, 0])
        s76 = stat("76%", "spend at least three hours a week\nediting or fact-checking AI output", 0.76,
                   PALETTE["accent"], 1.1)
        s4 = stat("4%", "say AI saves them time\nat every stage", 0.04, PALETTE["good"], -1.35)

        tp = VGroup(pen_icon(0.9), Text("writing", font_size=17, color=PALETTE["ink"], weight="BOLD")).arrange(DOWN, buff=0.25)
        t_w = VGroup(card_bg(2.6, 1.6, stroke_color=PALETTE["dim"]), tp)
        tp.move_to(t_w[0].get_center())
        t_w.move_to([0, 1.7, 0])
        tm = VGroup(magnifier_icon(0.9), Text("checking", font_size=17, color=PALETTE["accent"], weight="BOLD")
                    ).arrange(DOWN, buff=0.25)
        t_c = VGroup(card_bg(2.6, 1.6, stroke_color=PALETTE["accent"]), tm)
        tm.move_to(t_c[0].get_center())
        t_c.move_to([0, -0.7, 0])
        ar = arrow_v(0.8, 0.1, 0.0, PALETTE["accent"])
        ex = chip("biggest source of extra work:\nchecking for made-up details", w=W, h=0.75, border=PALETTE["accent"],
                  color=PALETTE["ink"], fs=12).move_to([0, -2.2, 0])
        mv = chip("the work moves from\nwriting to checking", w=W, h=0.7, border=PALETTE["ink"], color=PALETTE["ink"],
                  fs=14).move_to([0, -3.0, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.5)
        self.play(FadeIn(src, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 4.6)
        self.play(FadeIn(cav, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 8.7)
        reveal(self, s76)
        wait_until(self, 14.2)
        reveal(self, s4)
        wait_until(self, 18.1)
        self.play(FadeOut(VGroup(s76, s4, src, cav)), run_time=0.4)
        wait_until(self, 18.8)
        reveal(self, t_w)
        wait_until(self, 21.0)
        self.play(Create(ar), run_time=0.4)
        reveal(self, t_c)
        wait_until(self, 22.5)
        self.play(FadeIn(ex, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 26.4)
        self.play(FadeIn(mv, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 28.46)


class B06_ReviewIdeas(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_p("A simple way to review", 20)
        tag = chip("my own ideas, not findings", w=W, h=0.45, border=PALETTE["accent"], color=PALETTE["accent"], fs=13
                   ).move_to([0, 2.6, 0])
        ys = [1.95, 1.3, 0.65, 0.0, -0.65]
        labs = [("AI first draft", PALETTE["blue"]), ("voice sign-off", PALETTE["accent"]),
                ("facts sign-off", PALETTE["accent"]), ("named person approves", PALETTE["ink"]),
                ("final version", PALETTE["good"])]
        nodes = [flow_node(l, w=2.5, h=0.5, col=c, fs=13).move_to([0.2, y, 0]) for (l, c), y in zip(labs, ys)]
        ars = [arrow_v(ys[i] - 0.25, ys[i + 1] + 0.25, 0.2) for i in range(4)]
        b1 = num_badge(1, s=0.55).move_to([-1.6, 0.975, 0])
        b4 = num_badge(4, s=0.55).move_to([-1.6, 0.0, 0])

        def idea(n, head, subs, col):
            box = card_bg(W, 2.0, stroke_color=col)
            bd = num_badge(n, s=0.55)
            tx = VGroup(*[Text(t, font_size=(15 if i == 0 else 12), color=(PALETTE["ink"] if i == 0 else PALETTE["dim"]),
                               weight=("BOLD" if i == 0 else "NORMAL")) for i, t in enumerate([head] + subs)]
                        ).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            fit(tx, W - 1.0)
            g = VGroup(bd, tx).arrange(RIGHT, buff=0.22, aligned_edge=UP).move_to(box.get_center())
            return VGroup(box, g).move_to([0, -2.15, 0])
        c2 = idea(2, "most attention on\nhigh-stakes items".replace("\n", " "), ["health or safety claims", "anything showing a person"],
                  PALETTE["accent"])
        c3 = idea(3, "facts the AI must never invent", ["materials", "certifications", "delivery times"], PALETTE["miss"])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 0.5)
        self.play(FadeIn(tag, shift=DOWN * 0.1), run_time=0.4)
        wait_until(self, 2.4)
        self.play(FadeIn(nodes[0], shift=DOWN * 0.1), run_time=0.4)
        wait_until(self, 4.6)
        self.play(FadeIn(b1), run_time=0.3)
        wait_until(self, 6.3)
        self.play(Create(ars[0]), FadeIn(nodes[1], shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 7.6)
        self.play(Create(ars[1]), FadeIn(nodes[2], shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 9.0)
        reveal(self, c2)
        wait_until(self, 15.4)
        self.play(FadeOut(c2), run_time=0.3)
        reveal(self, c3)
        wait_until(self, 23.3)
        self.play(FadeIn(b4), run_time=0.3)
        wait_until(self, 24.1)
        self.play(Create(ars[2]), FadeIn(nodes[3], shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 25.4)
        self.play(Create(ars[3]), FadeIn(nodes[4], shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 26.65)


class B07_SourcesNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_p("One more thing: the sources", 19)
        note = VGroup(card_bg(W, 4.0, stroke_color=PALETTE["ink"]), VGroup(
            lines("Figures come from company\nand industry sources, including\nOptimizely, Meta, and\nMarketplace Pulse.", 15,
                  PALETTE["ink"], buff=0.1),
            lines("Several sell AI or\nmarketing tools.", 15, PALETTE["ink"], buff=0.1),
            lines("The Meta figure is\nMeta's own.", 15, PALETTE["accent"], buff=0.1, weight="BOLD"),
        )).move_to([0, 0.7, 0])
        note[1].arrange(DOWN, buff=0.3).move_to(note[0].get_center())
        c_o = chip("Optimizely", w=1.15, h=0.45, border=PALETTE["dim"], color=PALETTE["dim"], fs=9.5).move_to([-1.25, -1.9, 0])
        c_m = chip("Meta", w=1.15, h=0.45, border=PALETTE["dim"], color=PALETTE["dim"], fs=9.5).move_to([0, -1.9, 0])
        c_p = chip("Marketplace Pulse", w=1.15, h=0.45, border=PALETTE["dim"], color=PALETTE["dim"], fs=9.5).move_to([1.25, -1.9, 0])
        sells = chip("several sell AI or\nmarketing tools", w=W, h=0.7, border=PALETTE["accent"], color=PALETTE["accent"],
                     fs=13).move_to([0, -2.8, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.6)
        reveal(self, note)
        wait_until(self, 5.3)
        self.play(FadeIn(c_o, shift=UP * 0.1), run_time=0.3)
        wait_until(self, 7.0)
        self.play(FadeIn(c_m, shift=UP * 0.1), run_time=0.3)
        wait_until(self, 7.6)
        self.play(FadeIn(c_p, shift=UP * 0.1), run_time=0.3)
        wait_until(self, 10.9)
        self.play(FadeIn(sells, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 14.34)
