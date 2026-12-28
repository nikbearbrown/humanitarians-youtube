"""
Manim scenes for ai-writes-first-draft (16:9)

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


# --- scenes -----------------------------------------------------------------

class B00B_WhoSigns(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        # phase 1: AI writes the first draft; who signs it?
        bot = robot(1.4).move_to([-5.0, 0.3, 0])
        bot_lab = Text("AI", color=PALETTE["accent"], font_size=22, weight="BOLD").next_to(bot, DOWN, buff=0.25)
        a1 = arrow_h(-4.0, -2.9, 0.3, PALETTE["accent"])
        pg = page_icon(1.9, 2.4).move_to([-1.6, 0.3, 0])
        pg_lab = Text("first draft", color=PALETTE["blue"], font_size=22, weight="BOLD").next_to(pg, DOWN, buff=0.25)
        a2 = arrow_h(-0.4, 0.7, 0.3, PALETTE["dim"])
        sg_box = card_bg(4.4, 2.4, stroke_color=PALETTE["ink"]).move_to([3.1, 0.3, 0])
        sg = sig_line(3.0).move_to(sg_box.get_center() + DOWN * 0.1)
        qm = q_mark(1.1).move_to(sg_box.get_top() + DOWN * 0.1)
        qm.move_to(sg_box.get_center() + UP * 0.65 + RIGHT * 1.4)
        sg_lab = Text("who signs it?", color=PALETTE["accent"], font_size=24, weight="BOLD").next_to(sg_box, DOWN, buff=0.25)

        # phase 2: the title card
        t1 = Text("AI Writes the First Draft.", color=PALETTE["ink"], font_size=46, weight="BOLD")
        t2 = Text("Someone Still Has to Sign It.", color=PALETTE["accent"], font_size=46, weight="BOLD")
        title = VGroup(t1, t2).arrange(DOWN, buff=0.3).move_to([0, 0.8, 0])
        rule = Line(LEFT * 1.1, RIGHT * 1.1, color=PALETTE["accent"], stroke_width=3).move_to([0, -0.45, 0])
        sub = fit(Text("Where a human editor still earns their keep", color=PALETTE["ink"], font_size=28), 11.0
                  ).move_to([0, -1.15, 0])

        # phase 3: sources first, then my view; balanced
        c1 = chip("what the sources say", w=5.2, h=0.95, border=PALETTE["blue"], color=PALETTE["blue"], fs=26
                  ).move_to([-3.2, 0.4, 0])
        ar = Arrow([-0.3, 0.4, 0], [0.6, 0.4, 0], buff=0, color=PALETTE["dim"], stroke_width=4,
                   max_tip_length_to_length_ratio=0.4)
        c2 = chip("then my own view", w=4.6, h=0.95, border=PALETTE["accent"], color=PALETTE["accent"], fs=26
                  ).move_to([3.4, 0.4, 0])
        c3 = chip("I'll try to stay balanced", w=6.4, h=0.7, border=PALETTE["ink"], color=PALETTE["ink"], fs=22
                  ).move_to([0, -1.5, 0])

        self.play(FadeIn(bot, shift=RIGHT * 0.1), FadeIn(bot_lab), run_time=0.6)
        wait_until(self, 1.9)
        self.play(Create(a1), FadeIn(pg, shift=RIGHT * 0.1), FadeIn(pg_lab), run_time=0.6)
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
        self.play(FadeIn(c1, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 14.9)
        self.play(FadeIn(ar), FadeIn(c2, shift=LEFT * 0.1), run_time=0.6)
        wait_until(self, 16.5)
        self.play(FadeIn(c3, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 18.15)


class B01_ContentAtScale(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_l("Content at scale", -3.9)

        meta = VGroup(card_bg(3.9, 2.9, stroke_color=PALETTE["accent"]), VGroup(
            Text("9M+", color=PALETTE["accent"], font_size=64, weight="BOLD"),
            lines("small businesses use at least\none Meta AI creative tool", 18, PALETTE["ink"])
        )).move_to([-4.3, 0.6, 0])
        meta[1].arrange(DOWN, buff=0.2).move_to(meta[0].get_center())
        own = chip("Meta's own number", w=3.9, h=0.55, border=PALETTE["dim"], color=PALETTE["dim"], fs=18
                   ).move_to([-4.3, -1.5, 0])
        src1 = chip("Meta, via MediaPost (2026)", w=3.9, h=0.45, border=PALETTE["border"], color=PALETTE["dim"], fs=14
                    ).move_to([-4.3, -2.2, 0])

        g_box = card_bg(3.9, 2.9, stroke_color=PALETTE["blue"]).move_to([0, 0.6, 0])
        brief = page_icon(0.85, 1.1, PALETTE["blue"], n=3).move_to(g_box.get_center() + LEFT * 1.2 + UP * 0.35)
        arw = arrow_h(-0.55, 0.0, 0.95, PALETTE["dim"])
        ast = VGroup(*[pic_icon(0.42), vid_icon(0.42), copy_icon(0.42)]).arrange(DOWN, buff=0.12).move_to(
            g_box.get_center() + RIGHT * 1.05 + UP * 0.35)
        g_lab = lines("Google Ads: a tool builds\nad assets from a brief", 18, PALETTE["ink"]).move_to(
            g_box.get_center() + DOWN * 0.95)
        gtile = VGroup(g_box, VGroup(brief, arw, ast, g_lab))
        src2 = chip("Google Ads blog (2026)", w=3.9, h=0.45, border=PALETTE["border"], color=PALETTE["dim"], fs=14
                    ).move_to([0, -2.2, 0])

        mp = VGroup(card_bg(3.9, 2.9, stroke_color=PALETTE["good"]), VGroup(
            Text("83.4%", color=PALETTE["good"], font_size=64, weight="BOLD"),
            lines("of marketplace sellers use AI,\nmostly for listings and images", 18, PALETTE["ink"])
        )).move_to([4.3, 0.6, 0])
        mp[1].arrange(DOWN, buff=0.2).move_to(mp[0].get_center())
        src3 = chip("Marketplace Pulse survey (2026)", w=3.9, h=0.45, border=PALETTE["border"], color=PALETTE["dim"],
                    fs=14).move_to([4.3, -2.2, 0])
        norm = chip("making content at scale is now normal", w=7.6, h=0.7, border=PALETTE["ink"], color=PALETTE["ink"],
                    fs=22).move_to([0, -3.0, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.5)
        self.play(FadeIn(norm, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 5.0)
        reveal(self, meta)
        self.play(FadeIn(src1), run_time=0.3)
        wait_until(self, 10.8)
        self.play(FadeIn(own, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 12.7)
        reveal(self, gtile)
        self.play(FadeIn(src2), run_time=0.3)
        wait_until(self, 18.9)
        reveal(self, mp)
        self.play(FadeIn(src3), run_time=0.3)
        wait_until(self, 24.06)


class B02_WhatBrandsHandOver(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_l("What brands hand over", -3.6)
        bot = robot(1.3).move_to([-5.15, 0.85, 0])
        bot_lab = Text("AI helper", color=PALETTE["accent"], font_size=18, weight="BOLD").next_to(bot, DOWN, buff=0.22)
        arrow = Arrow([-4.45, 0.85, 0], [-3.15, 0.85, 0], buff=0, color=PALETTE["accent"], stroke_width=4,
                      max_tip_length_to_length_ratio=0.25)

        def rev_icon():
            b = RoundedRectangle(corner_radius=0.1, width=1.2, height=0.85, fill_color=PALETTE["card"], fill_opacity=1,
                                 stroke_color=PALETTE["blue"], stroke_width=4)
            stars = VGroup(*[Star(n=5, outer_radius=0.12, inner_radius=0.05, fill_color=PALETTE["accent"],
                                  fill_opacity=1, stroke_width=0) for _ in range(3)]).arrange(RIGHT, buff=0.1)
            ln = Line([-0.4, 0, 0], [0.4, 0, 0], color=PALETTE["dim"], stroke_width=4)
            stars.move_to(b.get_center() + UP * 0.2)
            ln.move_to(b.get_center() + DOWN * 0.2)
            return VGroup(b, stars, ln)

        def resize_icon():
            p = pic_icon(1.0).scale(0.9)
            a1 = Arrow([0.6, 0.5, 0], [0.95, 0.85, 0], buff=0, color=PALETTE["accent"], stroke_width=4,
                       max_tip_length_to_length_ratio=0.5)
            a2 = Arrow([-0.6, -0.5, 0], [-0.95, -0.85, 0], buff=0, color=PALETTE["accent"], stroke_width=4,
                       max_tip_length_to_length_ratio=0.5)
            return VGroup(p, a1, a2)

        def head_icon():
            return VGroup(*[Line([-0.5, 0.0 - 0.2 * i, 0], [0.5 - 0.15 * i, 0.0 - 0.2 * i, 0], color=PALETTE["blue"],
                                 stroke_width=5) for i in range(3)]).move_to([0, 0, 0])

        def tile(icon, label, x):
            box = card_bg(2.5, 2.3, stroke_color=PALETTE["blue"])
            ic = icon.move_to(box.get_center() + UP * 0.35)
            tx = lines(label, 20, PALETTE["ink"], buff=0.06).move_to(box.get_center() + DOWN * 0.7)
            return VGroup(box, VGroup(ic, tx)).move_to([x, 0.85, 0])
        t1 = tile(rev_icon().scale(1.2), "summarize\ncustomer reviews", -1.85)
        t2 = tile(resize_icon().scale(1.0), "resize\nimages", 0.95)
        t3 = tile(head_icon().scale(1.2), "write headline\nvariations", 3.75)

        s1 = chip("specs + style guide", w=3.9, h=0.7, border=PALETTE["blue"], color=PALETTE["blue"], fs=22
                  ).move_to([-3.1, -1.6, 0])
        ar = arrow_h(-1.05, -0.1, -1.6, PALETTE["dim"])
        s2 = chip("copy for a whole catalog", w=4.6, h=0.7, border=PALETTE["accent"], color=PALETTE["accent"], fs=22
                  ).move_to([2.3, -1.6, 0])
        fin = chip("a fast assistant for the boring part", w=7.6, h=0.7, border=PALETTE["ink"], color=PALETTE["ink"],
                   fs=22).move_to([0, -2.8, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.4)
        self.play(FadeIn(bot, shift=RIGHT * 0.1), FadeIn(bot_lab), run_time=0.5)
        wait_until(self, 2.5)
        self.play(Create(arrow), run_time=0.4)
        wait_until(self, 3.9)
        reveal(self, t1)
        wait_until(self, 6.1)
        reveal(self, t2)
        wait_until(self, 7.8)
        reveal(self, t3)
        wait_until(self, 10.0)
        self.play(FadeIn(s1, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 12.9)
        self.play(Create(ar), FadeIn(s2, shift=LEFT * 0.1), run_time=0.6)
        wait_until(self, 17.9)
        self.play(FadeIn(fin, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 20.78)


class B03_WhereCopySlips(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_l("Where product copy slips", -3.3)

        # phase A1: fluent, but wrong -- Linnworks
        draft = page_icon(2.6, 3.0, PALETTE["blue"], n=6).move_to([-4.6, 0.2, 0])
        fl = chip("reads fluently, even when wrong", w=4.8, h=0.55, border=PALETTE["blue"], color=PALETTE["blue"], fs=17
                  ).move_to([-4.6, -1.9, 0])
        lw = chip("Linnworks (software company)", w=4.4, h=0.45, border=PALETTE["border"], color=PALETTE["dim"], fs=14
                  ).move_to([1.3, 2.2, 0])
        r1 = flag_row("invented details", "e.g. 'dishwasher safe' when it isn't", w=6.4).move_to([1.3, 1.1, 0])
        r2 = flag_row("outdated specs", None, w=6.4).move_to([1.3, -0.1, 0])
        r3 = flag_row("wrong sizes", None, w=6.4).move_to([1.3, -1.3, 0])
        # phase A2: Omniconvert
        om = chip("Omniconvert (conversion company)", w=4.4, h=0.45, border=PALETTE["border"], color=PALETTE["dim"],
                  fs=14).move_to([1.3, 2.2, 0])
        o1 = flag_row("made-up material claims", None, w=6.4).move_to([1.3, 1.1, 0])
        o2 = flag_row("unsupported labels", "like 'dermatologist tested'", w=6.4).move_to([1.3, -0.1, 0])
        typ = chip("typical patterns, not documented incidents", w=6.4, h=0.7, border=PALETTE["dim"],
                   color=PALETTE["ink"], fs=20).move_to([1.3, -1.5, 0])

        # phase B: sameness
        def store(x):
            box = card_bg(3.0, 1.5, stroke_color=PALETTE["border"])
            bars = VGroup(*[Line([-1.0, 0.0, 0], [1.0 - 0.3 * i, 0.0, 0], color=PALETTE["accent"], stroke_width=6)
                            for i in range(3)]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            return VGroup(box, bars.move_to(box.get_center())).move_to([x, 1.45, 0])
        stores = VGroup(store(-4.0), store(0.0), store(4.0))
        same = chip("same tools, same openers, same filler", w=7.4, h=0.7, border=PALETTE["accent"],
                    color=PALETTE["accent"], fs=22).move_to([0, -0.15, 0])
        fil = VGroup(card_bg(10.4, 1.7, stroke_color=PALETTE["ink"]), lines(
            "This product features advanced technology\nfor optimal performance.", 30, PALETTE["ink"], buff=0.15)
        ).move_to([0, -0.6, 0])
        fil[1].move_to(fil[0].get_center())
        lw2 = chip("example from Linnworks", w=3.8, h=0.45, border=PALETTE["border"], color=PALETTE["dim"], fs=14
                   ).move_to([0, 0.6, 0])
        acc = chip("accurate", w=3.0, h=0.65, border=PALETTE["good"], color=PALETTE["good"], fs=22).move_to([-2.4, -2.4, 0])
        nth = chip("says nothing", w=3.0, h=0.65, border=PALETTE["miss"], color=PALETTE["miss"], fs=22).move_to([2.4, -2.4, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.7)
        self.play(FadeIn(draft, shift=RIGHT * 0.1), run_time=0.5)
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

        title = head_l("The hidden cost of speed", -3.4)
        src = chip("Optimizely survey: 2,003 marketing leaders, 7 countries", w=8.2, h=0.5, border=PALETTE["border"],
                   color=PALETTE["dim"], fs=16).move_to([0, 2.15, 0])
        cav = chip("commissioned by Optimizely", w=4.6, h=0.55, border=PALETTE["dim"], color=PALETTE["dim"], fs=18
                   ).move_to([0, -2.0, 0])

        def stat(big, label, frac, col, x):
            box = card_bg(5.6, 3.0, stroke_color=col)
            b = Text(big, color=col, font_size=64, weight="BOLD")
            l = lines(label, 18, PALETTE["ink"])
            track = Rectangle(width=4.4, height=0.28, fill_color=PALETTE["border"], fill_opacity=1, stroke_width=0)
            fillb = Rectangle(width=max(4.4 * frac, 0.06), height=0.28, fill_color=col, fill_opacity=1, stroke_width=0)
            fillb.align_to(track, LEFT)
            g = VGroup(b, l, VGroup(track, fillb)).arrange(DOWN, buff=0.22).move_to(box.get_center())
            return VGroup(box, g).move_to([x, 0.15, 0])
        s76 = stat("76%", "spend at least three hours a week editing\nor fact-checking AI output", 0.76,
                   PALETTE["accent"], -3.1)
        s4 = stat("4%", "say AI saves them time\nat every stage", 0.04, PALETTE["good"], 3.1)

        tp = VGroup(pen_icon(1.3), Text("writing", font_size=24, color=PALETTE["ink"], weight="BOLD")).arrange(DOWN, buff=0.4)
        t_w = VGroup(card_bg(3.4, 2.6, stroke_color=PALETTE["dim"]), tp)
        tp.move_to(t_w[0].get_center())
        t_w.move_to([-3.6, 0.2, 0])
        tm = VGroup(magnifier_icon(1.3), Text("checking", font_size=24, color=PALETTE["accent"], weight="BOLD")
                    ).arrange(DOWN, buff=0.4)
        t_c = VGroup(card_bg(3.4, 2.6, stroke_color=PALETTE["accent"]), tm)
        tm.move_to(t_c[0].get_center())
        t_c.move_to([3.6, 0.2, 0])
        ar = arrow_h(-1.7, 1.7, 0.2, PALETTE["accent"])
        ex = chip("biggest source of extra work:\nchecking for made-up details", w=5.4, h=0.95, border=PALETTE["accent"],
                  color=PALETTE["ink"], fs=19).move_to([0, -1.8, 0])
        mv = chip("the work moves from writing to checking", w=7.8, h=0.7, border=PALETTE["ink"], color=PALETTE["ink"],
                  fs=22).move_to([0, -2.95, 0])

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


class B05_AdsAndVisuals(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_l("Ads and visuals", -4.1)
        lab = chip("New Engen guide: keep a person in charge of", w=5.8, h=0.55, border=PALETTE["border"],
                   color=PALETTE["dim"], fs=16).move_to([-3.4, 2.3, 0])
        h1 = chip("the main idea", w=5.2, h=0.7, border=PALETTE["accent"], color=PALETTE["ink"], fs=22).move_to([-3.4, 1.45, 0])
        h2 = chip("the brand voice", w=5.2, h=0.7, border=PALETTE["accent"], color=PALETTE["ink"], fs=22).move_to([-3.4, 0.6, 0])
        h3 = chip("the claims", w=5.2, h=0.7, border=PALETTE["accent"], color=PALETTE["ink"], fs=22).move_to([-3.4, -0.25, 0])
        h4 = chip("anything with a person in it", w=5.2, h=0.7, border=PALETTE["accent"], color=PALETTE["ink"], fs=22
                  ).move_to([-3.4, -1.1, 0])

        def risk(label, sub, col, mark, y):
            box = card_bg(5.6, 1.35, stroke_color=col)
            t = VGroup(Text(label, font_size=20, color=PALETTE["ink"], weight="BOLD"),
                       Text(sub, font_size=17, color=col)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            fit(t, 3.9)
            t.move_to(box.get_left() + RIGHT * 0.4 + RIGHT * t.width / 2)
            mark.move_to(box.get_right() + LEFT * 0.7)
            return VGroup(box, VGroup(t, mark)).move_to([3.5, y, 0])
        lo = risk("resize an approved image", "lower risk", PALETTE["good"], check_mark(1.0), 1.3)
        hi = risk("make up a customer or\nspokesperson from scratch", "more risk", PALETTE["miss"],
                  cross_mark(0.9), -0.4)
        # phase B: the checklist
        cl = clip_icon(1.8).move_to([-5.3, 0.4, 0])
        hdr = chip("a 10-question checklist before anything goes live", w=8.6, h=0.7, border=PALETTE["ink"],
                   color=PALETTE["ink"], fs=22).move_to([1.2, 2.15, 0])

        def q(text, y):
            box = card_bg(8.6, 0.8, stroke_color=PALETTE["border"])
            t = Text(text, font_size=22, color=PALETTE["ink"])
            fit(t, 6.8)
            t.move_to(box.get_left() + RIGHT * 0.5 + RIGHT * t.width / 2)
            ck = check_mark(0.9).move_to(box.get_right() + LEFT * 0.6)
            return VGroup(box, VGroup(t, ck)).move_to([1.2, y, 0])
        q1 = q("Is the product shown accurately?", 1.2)
        q2 = q("Can the claims be backed up?", 0.25)
        q3 = q("Has a qualified person reviewed it?", -0.7)
        more = chip("+ 7 more questions", w=3.6, h=0.55, border=PALETTE["dim"], color=PALETTE["dim"], fs=18
                    ).move_to([1.2, -1.5, 0])
        sg = sig_line(2.4).move_to([-5.1, -2.65, 0])
        resp = chip("the advertiser stays responsible for what is published", w=9.0, h=0.75, border=PALETTE["accent"],
                    color=PALETTE["accent"], fs=22).move_to([1.2, -2.65, 0])

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 4.8)
        self.play(FadeIn(lab, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 8.5)
        self.play(FadeIn(h1, shift=RIGHT * 0.1), run_time=0.4)
        wait_until(self, 9.8)
        self.play(FadeIn(h2, shift=RIGHT * 0.1), run_time=0.4)
        wait_until(self, 11.0)
        self.play(FadeIn(h3, shift=RIGHT * 0.1), run_time=0.4)
        wait_until(self, 11.9)
        self.play(FadeIn(h4, shift=RIGHT * 0.1), run_time=0.4)
        wait_until(self, 14.3)
        reveal(self, lo)
        wait_until(self, 17.2)
        reveal(self, hi)
        wait_until(self, 21.4)
        self.play(FadeOut(VGroup(lab, h1, h2, h3, h4, lo, hi)), run_time=0.4)
        wait_until(self, 22.2)
        self.play(FadeIn(cl, shift=RIGHT * 0.1), run_time=0.4)
        self.play(FadeIn(hdr, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 26.0)
        reveal(self, q1)
        wait_until(self, 28.2)
        reveal(self, q2)
        wait_until(self, 30.3)
        reveal(self, q3)
        wait_until(self, 31.9)
        self.play(FadeIn(more, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 33.8)
        self.play(FadeIn(sg), FadeIn(resp, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 37.33)


class B06_ReviewIdeas(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_l("A simple way to review", -3.5)
        tag = chip("my own ideas, not findings", w=4.2, h=0.6, border=PALETTE["accent"], color=PALETTE["accent"], fs=20
                   ).move_to([3.6, 3.05, 0])
        xs = [-4.7, -2.35, 0.0, 2.35, 4.7]
        n1 = flow_node("AI first\ndraft", col=PALETTE["blue"]).move_to([xs[0], 0.7, 0])
        n2 = flow_node("voice\nsign-off", col=PALETTE["accent"]).move_to([xs[1], 0.7, 0])
        n3 = flow_node("facts\nsign-off", col=PALETTE["accent"]).move_to([xs[2], 0.7, 0])
        n4 = flow_node("named person\napproves", col=PALETTE["ink"]).move_to([xs[3], 0.7, 0])
        n5 = flow_node("final\nversion", col=PALETTE["good"]).move_to([xs[4], 0.7, 0])
        ars = [arrow_h(xs[i] + 1.0, xs[i + 1] - 1.0, 0.7) for i in range(4)]
        b1 = num_badge(1, s=0.8).move_to([-1.18, 1.85, 0])
        b4 = num_badge(4, s=0.8).move_to([2.35, 1.85, 0])

        c2 = VGroup(card_bg(5.8, 2.2, stroke_color=PALETTE["accent"]), VGroup(
            Text("most attention on high-stakes items", font_size=22, color=PALETTE["ink"], weight="BOLD"),
            Text("health or safety claims", font_size=19, color=PALETTE["dim"]),
            Text("anything showing a person", font_size=19, color=PALETTE["dim"]))).move_to([-3.2, -1.7, 0])
        c2[1].arrange(DOWN, buff=0.18).move_to(c2[0].get_center() + DOWN * 0.25)
        fit(c2[1], 5.3)
        bb2 = num_badge(2, s=0.7).move_to(c2[0].get_corner(UL) + RIGHT * 0.4 + DOWN * 0.4)
        c3 = VGroup(card_bg(5.8, 2.2, stroke_color=PALETTE["miss"]), VGroup(
            Text("facts the AI must never invent", font_size=22, color=PALETTE["ink"], weight="BOLD"),
            Text("materials · certifications · delivery times", font_size=18, color=PALETTE["dim"]))).move_to([3.2, -1.7, 0])
        c3[1].arrange(DOWN, buff=0.2).move_to(c3[0].get_center() + DOWN * 0.25)
        fit(c3[1], 5.3)
        bb3 = num_badge(3, s=0.7).move_to(c3[0].get_corner(UL) + RIGHT * 0.4 + DOWN * 0.4)

        self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 0.5)
        self.play(FadeIn(tag, shift=DOWN * 0.1), run_time=0.4)
        wait_until(self, 2.4)
        self.play(FadeIn(n1, shift=RIGHT * 0.1), run_time=0.4)
        wait_until(self, 4.6)
        self.play(FadeIn(b1), run_time=0.3)
        wait_until(self, 6.3)
        self.play(Create(ars[0]), FadeIn(n2, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 7.6)
        self.play(Create(ars[1]), FadeIn(n3, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 9.0)
        reveal(self, c2)
        self.play(FadeIn(bb2), run_time=0.2)
        wait_until(self, 15.6)
        reveal(self, c3)
        self.play(FadeIn(bb3), run_time=0.2)
        wait_until(self, 23.3)
        self.play(FadeIn(b4), run_time=0.3)
        wait_until(self, 24.1)
        self.play(Create(ars[2]), FadeIn(n4, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 25.4)
        self.play(Create(ars[3]), FadeIn(n5, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 26.65)


class B07_SourcesNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        title = head_l("One more thing: the sources", -3.0)
        note = VGroup(card_bg(11.4, 3.6, stroke_color=PALETTE["ink"]), VGroup(
            lines("Figures come from company and industry sources,\nincluding Optimizely, Meta, and Marketplace Pulse.",
                  26, PALETTE["ink"], buff=0.15),
            Text("Several sell AI or marketing tools.", font_size=26, color=PALETTE["ink"]),
            Text("The Meta figure is Meta's own.", font_size=26, color=PALETTE["accent"], weight="BOLD"),
        )).move_to([0, 0.5, 0])
        note[1].arrange(DOWN, buff=0.35).move_to(note[0].get_center())
        c_o = src_chip("Optimizely", w=3.0, h=0.5).move_to([-3.6, -2.0, 0])
        c_m = src_chip("Meta", w=3.0, h=0.5).move_to([0, -2.0, 0])
        c_p = src_chip("Marketplace Pulse", w=3.0, h=0.5).move_to([3.6, -2.0, 0])
        sells = chip("several sell AI or marketing tools", w=6.4, h=0.55, border=PALETTE["accent"],
                     color=PALETTE["accent"], fs=18).move_to([0, -2.9, 0])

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
