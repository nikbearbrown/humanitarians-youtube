"""
Manim scenes for weekly-recap-first-draft (16:9)

A first-person weekly CLI-explainer. The OUTPUT beats visualize the REAL output of weekly_recap_v1.py /
weekly_recap_v2.py. Every visual is a generated graphic: section header cards, generic icons (a document, video
frames, speech bubbles, checklists, a book), a five-dot progress line. No Substack, Discord or Brutalist logos
(they appear as plain text only), no photos of real people; Nina and Yatra appear only as names in text.
Reveals are timed to the narration word clock.

B03_PartArticle   -- part 1: the article title on a document-style card
B04_PartVideos    -- part 2: four video-frame icons appear one by one (wide and tall shapes)
B05_PartMeetings  -- part 3: weekly meeting with Nina and the team; speech bubble, "CatBot: future projects"
B06_PartSupport   -- part 4: Giving Tuesday post (Yatra); Madison social strategy review (checklist)
B07_PartLyrical   -- part 5: Lyrical Literacy checklist (Started / Got Discord access / Learning the project)
B10_StatusWeek    -- the five parts with status chips + the count (4 of 5 done, 1 started)
B11_Closing       -- the five parts as tiles; thank you for watching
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

# --- extra icons -----------------------------------------------------------

def num_badge(n, col=None, s=1.0):
    c = col or PALETTE["accent"]
    ring = Circle(radius=0.28, color=c, stroke_width=4, fill_color=c, fill_opacity=1)
    t = Text(str(n), font_size=26, color=PALETTE["card"], weight="BOLD").move_to(ring.get_center())
    return VGroup(ring, t).scale(s)


def doc_icon(s=1.0, color=None):
    """A generic document: a page with a folded corner and text lines (no logo)."""
    c = color or PALETTE["accent"]
    page = Polygon([-0.55, -0.72, 0], [0.55, -0.72, 0], [0.55, 0.42, 0], [0.25, 0.72, 0], [-0.55, 0.72, 0], color=c,
                   fill_color=PALETTE["card"], fill_opacity=1, stroke_width=5)
    fold = Polygon([0.25, 0.72, 0], [0.25, 0.42, 0], [0.55, 0.42, 0], color=c, fill_color=PALETTE["warm"], fill_opacity=1,
                   stroke_width=4)
    ln = VGroup(*[Line([-0.33, 0.2 - 0.26 * i, 0], [0.33 - 0.14 * (i % 2), 0.2 - 0.26 * i, 0], color=PALETTE["dim"],
                       stroke_width=4) for i in range(4)])
    return VGroup(page, fold, ln).scale(s)


def play_icon(s=1.0, color=None):
    c = color or PALETTE["accent"]
    ring = Circle(radius=0.7, color=c, stroke_width=6, fill_color=PALETTE["card"], fill_opacity=1)
    tri = Polygon([-0.2, 0.34, 0], [-0.2, -0.34, 0], [0.38, 0, 0], fill_color=c, fill_opacity=1, stroke_width=0)
    return VGroup(ring, tri).scale(s)


def bubble_icon(s=1.0, color=None):
    c = color or PALETTE["accent"]
    box = RoundedRectangle(corner_radius=0.2, width=1.5, height=1.0, fill_color=PALETTE["card"], fill_opacity=1,
                           stroke_color=c, stroke_width=5)
    tail = Polygon([-0.3, 0, 0], [0.0, 0, 0], [-0.4, -0.38, 0], color=c, fill_color=PALETTE["card"], fill_opacity=1,
                   stroke_width=5).next_to(box, DOWN, buff=-0.04).shift(LEFT * 0.35)
    dots = VGroup(*[Dot(radius=0.07, color=c) for _ in range(3)]).arrange(RIGHT, buff=0.2).move_to(box.get_center())
    return VGroup(tail, box, dots).scale(s)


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


def folder_icon(s=1.0, color=None):
    c = color or PALETTE["blue"]
    back = RoundedRectangle(corner_radius=0.08, width=1.5, height=1.0, fill_color=PALETTE["card"], fill_opacity=1,
                            stroke_color=c, stroke_width=5)
    tab = RoundedRectangle(corner_radius=0.06, width=0.6, height=0.22, fill_color=c, fill_opacity=1,
                           stroke_width=0).move_to(back.get_corner(UL) + RIGHT * 0.4 + UP * 0.05)
    return VGroup(tab, back).scale(s)


def progress_line(done, active=None, x0=1.8, gap=1.05, y=3.05, r=0.22):
    """Five dots joined by a line: the five parts. done = parts completed; active = the current part (1-5)."""
    xs = [x0 + gap * i for i in range(5)]
    segs = VGroup(*[Line([xs[i] + r, y, 0], [xs[i + 1] - r, y, 0], color=PALETTE["border"], stroke_width=4)
                    for i in range(4)])
    dots = VGroup()
    for i, x in enumerate(xs):
        n = i + 1
        if n <= done:
            d = Circle(radius=r, color=PALETTE["good"], stroke_width=4, fill_color=PALETTE["good"], fill_opacity=1)
            d.move_to([x, y, 0])
            mk = check_mark(0.3, PALETTE["card"], sw=4).move_to([x, y, 0])
            dots.add(VGroup(d, mk))
        elif n == active:
            d = Circle(radius=r, color=PALETTE["accent"], stroke_width=4, fill_color=PALETTE["accent"], fill_opacity=1)
            d.move_to([x, y, 0])
            t = Text(str(n), font_size=18, color=PALETTE["card"], weight="BOLD").move_to([x, y, 0])
            dots.add(VGroup(d, t))
        else:
            d = Circle(radius=r, color=PALETTE["border"], stroke_width=4, fill_color=PALETTE["card"], fill_opacity=1)
            d.move_to([x, y, 0])
            t = Text(str(n), font_size=18, color=PALETTE["dim"]).move_to([x, y, 0])
            dots.add(VGroup(d, t))
    return VGroup(segs, dots)


def section_header(n, name):
    b = num_badge(n)
    t = Text(name, font_size=34, color=PALETTE["ink"], weight="BOLD")
    return VGroup(b, t).arrange(RIGHT, buff=0.3).move_to([-6.0, 3.05, 0], aligned_edge=LEFT)


def done_chip(txt, col=None):
    c = col or PALETTE["good"]
    return chip(txt, w=4.0, h=0.55, border=c, color=c, fs=18)


# --- scenes -----------------------------------------------------------------

class B03_PartArticle(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = section_header(1, "Article")
        prog0 = progress_line(0, 1)
        prog1 = progress_line(1, None)
        doc = doc_icon(2.2).move_to([-4.6, 0.6, 0])
        box = card_bg(8.4, 2.5, stroke_color=PALETTE["ink"]).move_to([1.4, 0.9, 0])
        kick = Text("Article  ·  Substack", font_size=18, color=PALETTE["dim"]).move_to(box.get_top() + DOWN * 0.45)
        ttl = lines("AI Writes the First Draft.\nSomeone Still Has to Sign It.", 36, PALETTE["ink"], buff=0.15,
                    weight="BOLD")
        fit(ttl, 7.6)
        ttl.move_to(box.get_center() + DOWN * 0.25)
        c1 = chip("where a human editor still matters", w=6.6, h=0.7, border=PALETTE["blue"],
                  color=PALETTE["blue"], fs=22).move_to([1.4, -1.2, 0])
        c2 = chip("product copy and ads", w=5.0, h=0.7, border=PALETTE["accent"],
                  color=PALETTE["accent"], fs=22).move_to([1.4, -2.1, 0])
        done = done_chip("part 1 of 5: done").move_to([1.4, -3.0, 0])

        self.play(FadeIn(prog0), run_time=0.4)
        wait_until(self, 2.0)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 4.0)
        self.play(FadeIn(doc, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 5.7)
        self.play(FadeIn(box), FadeIn(kick), run_time=0.5)
        wait_until(self, 7.5)
        self.play(FadeIn(ttl, shift=UP * 0.1), run_time=0.7)
        wait_until(self, 12.5)
        self.play(FadeIn(c1, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 15.5)
        self.play(FadeIn(c2, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 18.4)
        self.play(FadeIn(done, shift=UP * 0.1), FadeIn(prog1), FadeOut(prog0), run_time=0.5)
        wait_until(self, 20.37)


class B04_PartVideos(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = section_header(2, "Videos")
        prog0 = progress_line(1, 2)
        prog1 = progress_line(2, None)

        def frame(kind, col, n, x):
            if kind == "wide":
                r = RoundedRectangle(corner_radius=0.12, width=2.6, height=1.46, fill_color=PALETTE["card"],
                                     fill_opacity=1, stroke_color=col, stroke_width=5)
                tri = Polygon([-0.17, 0.26, 0], [-0.17, -0.26, 0], [0.28, 0, 0], fill_color=col, fill_opacity=1,
                              stroke_width=0)
                yb = -1.07
            else:
                r = RoundedRectangle(corner_radius=0.12, width=1.2, height=2.13, fill_color=PALETTE["card"],
                                     fill_opacity=1, stroke_color=col, stroke_width=5)
                tri = Polygon([-0.14, 0.22, 0, ], [-0.14, -0.22, 0], [0.24, 0, 0], fill_color=col, fill_opacity=1,
                              stroke_width=0)
                yb = -1.07
            r.move_to([0, 0, 0])
            tri.move_to(r.get_center())
            bd = num_badge(n, col, 0.8).move_to([0, yb - 0.5, 0])
            return VGroup(r, tri, bd).shift(RIGHT * x + UP * 0.6)
        f1 = frame("wide", PALETTE["accent"], 1, -3.85)
        f2 = frame("tall", PALETTE["blue"], 2, -1.05)
        f3 = frame("wide", PALETTE["accent"], 3, 1.75)
        f4 = frame("tall", PALETTE["blue"], 4, 4.55)
        cap = chip("four videos made in Brutalist", w=6.4, h=0.7, border=PALETTE["ink"], color=PALETTE["ink"],
                   fs=24).move_to([0.35, -2.25, 0])
        done = done_chip("part 2 of 5: done").move_to([0.35, -3.05, 0])

        self.play(FadeIn(prog0), run_time=0.3)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 3.0)
        self.play(FadeIn(f1, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 4.4)
        self.play(FadeIn(f2, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 5.8)
        self.play(FadeIn(f3, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 7.2)
        self.play(FadeIn(f4, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 8.4)
        self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 11.0)
        self.play(FadeOut(cap), run_time=0.3)
        self.play(FadeIn(done, shift=UP * 0.1), FadeIn(prog1), FadeOut(prog0), run_time=0.5)
        wait_until(self, 12.71)


class B05_PartMeetings(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = section_header(3, "Meetings")
        prog0 = progress_line(2, 3)
        prog1 = progress_line(3, None)
        lab = chip("weekly meeting: Nina and the team", w=7.2, h=0.65, border=PALETTE["ink"], color=PALETTE["ink"],
                   fs=22).move_to([0, 1.9, 0])
        cols = [PALETTE["ink"], PALETTE["accent"], PALETTE["blue"], PALETTE["good"]]
        ppl = VGroup(*[person(1.3, c) for c in cols]).arrange(RIGHT, buff=1.4).move_to([0, -0.5, 0])
        b1 = bubble_icon(0.9, PALETTE["accent"]).move_to([ppl[0].get_center()[0] + 0.5, 1.0, 0])
        b2 = bubble_icon(0.9, PALETTE["blue"]).move_to([ppl[2].get_center()[0] + 0.5, 1.0, 0])
        big = bubble_icon(1.4, PALETTE["accent"]).move_to([0, 0.15, 0])
        cat = chip("CatBot: future projects", w=6.6, h=0.8, border=PALETTE["accent"], color=PALETTE["accent"],
                   fs=30).move_to([0, -1.65, 0])
        done = done_chip("part 3 of 5: done").move_to([0, -3.05, 0])

        self.play(FadeIn(prog0), run_time=0.3)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.0)
        self.play(FadeIn(lab, shift=DOWN * 0.1), run_time=0.4)
        self.play(FadeIn(ppl), run_time=0.6)
        wait_until(self, 3.3)
        self.play(FadeIn(b1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 4.4)
        self.play(FadeIn(b2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 6.3)
        self.play(FadeOut(ppl), FadeOut(b1), FadeOut(b2), run_time=0.4)
        self.play(FadeIn(big, scale=0.8), run_time=0.5)
        wait_until(self, 7.4)
        self.play(FadeIn(cat, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 11.0)
        self.play(FadeIn(done, shift=UP * 0.1), FadeIn(prog1), FadeOut(prog0), run_time=0.5)
        wait_until(self, 14.15)


class B06_PartSupport(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = section_header(4, "Team support")
        prog0 = progress_line(3, 4)
        prog1 = progress_line(4, None)
        clip = clip_icon(2.0).move_to([-4.8, 0.3, 0])

        def row(title, sub, y):
            box = card_bg(8.0, 1.3, stroke_color=PALETTE["accent"])
            t = VGroup(Text(title, font_size=28, color=PALETTE["ink"], weight="BOLD"),
                       Text(sub, font_size=22, color=PALETTE["accent"])).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            fit(t, 6.2)
            t.move_to(box.get_left() + RIGHT * 0.5 + RIGHT * t.width / 2)
            ck = check_mark(1.0).move_to(box.get_right() + LEFT * 0.7)
            return VGroup(box, VGroup(t, ck)).move_to([1.4, y, 0])
        r1 = row("Giving Tuesday post", "helped Yatra", 1.0)
        r2 = row("Madison social strategy", "reviewed", -0.6)
        done = done_chip("part 4 of 5: done").move_to([1.4, -2.3, 0])

        self.play(FadeIn(prog0), run_time=0.3)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.2)
        self.play(FadeIn(clip, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 3.1)
        reveal(self, r1)
        wait_until(self, 5.7)
        reveal(self, r2)
        wait_until(self, 9.8)
        self.play(FadeIn(done, shift=UP * 0.1), FadeIn(prog1), FadeOut(prog0), run_time=0.5)
        wait_until(self, 13.45)


class B07_PartLyrical(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = section_header(5, "Lyrical Literacy")
        prog0 = progress_line(4, 5)
        clip = clip_icon(2.0).move_to([-4.8, 0.2, 0])

        def row(title, done_flag, y):
            box = card_bg(8.0, 1.05, stroke_color=PALETTE["good"] if done_flag else PALETTE["accent"])
            t = Text(title, font_size=30, color=PALETTE["ink"], weight="BOLD")
            fit(t, 5.6)
            t.move_to(box.get_left() + RIGHT * 0.5 + RIGHT * t.width / 2)
            if done_flag:
                mk = check_mark(1.0).move_to(box.get_right() + LEFT * 0.7)
            else:
                mk = chip("ongoing", w=1.7, h=0.5, border=PALETTE["accent"], color=PALETTE["accent"], fs=18
                          ).move_to(box.get_right() + LEFT * 1.1)
            return VGroup(box, VGroup(t, mk)).move_to([1.4, y, 0])
        r1 = row("Started", True, 1.3)
        r2 = row("Got Discord access", True, 0.1)
        r3 = row("Learning the project", False, -1.1)
        done = done_chip("part 5 of 5: started", PALETTE["accent"]).move_to([1.4, -2.5, 0])

        self.play(FadeIn(prog0), run_time=0.3)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.4)
        self.play(FadeIn(clip, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 3.7)
        reveal(self, r1)
        wait_until(self, 5.6)
        reveal(self, r2)
        wait_until(self, 7.8)
        reveal(self, r3)
        wait_until(self, 11.0)
        self.play(FadeIn(done, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 15.68)


class B10_StatusWeek(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = Text("Run it again", font_size=34, color=PALETTE["ink"], weight="BOLD").move_to([-4.6, 3.05, 0])
        data = [("PUBLISHED", "1. Article", "AI Writes the First Draft. Someone Still Has to Sign It.",
                 PALETTE["good"]),
                ("MADE", "2. Videos", "Four videos made in Brutalist", PALETTE["blue"]),
                ("ATTENDED", "3. Meetings", "Meeting with Nina and the team; CatBot, future projects",
                 PALETTE["accent"]),
                ("SUPPORTED", "4. Team support", "Giving Tuesday post (Yatra); Madison social strategy review",
                 PALETTE["ink"]),
                ("STARTED", "5. Lyrical Literacy", "Discord access; learning the project", PALETTE["dim"])]

        def row(st, part, item, col, y):
            box = card_bg(9.0, 0.92, stroke_color=col)
            sc = chip(st, w=2.0, h=0.46, border=col, color=col, fs=15)
            sc.move_to(box.get_left() + RIGHT * 1.25)
            tx = VGroup(Text(part, font_size=21, color=PALETTE["ink"], weight="BOLD"),
                        Text(item, font_size=17, color=PALETTE["dim"])).arrange(DOWN, buff=0.07, aligned_edge=LEFT)
            fit(tx, 6.2)
            tx.move_to(box.get_left() + RIGHT * 2.4 + RIGHT * tx.width / 2)
            return VGroup(box, VGroup(sc, tx)).move_to([-1.6, y, 0])
        rows = [row(*d, y) for d, y in zip(data, [1.85, 0.8, -0.25, -1.3, -2.35])]
        cnt = VGroup(card_bg(3.0, 3.3, stroke_color=PALETTE["good"]), VGroup(
            Text("4 of 5", color=PALETTE["good"], font_size=56, weight="BOLD"),
            lines("parts done", 26, PALETTE["ink"]),
            chip("1 started", w=2.0, h=0.5, border=PALETTE["accent"], color=PALETTE["accent"], fs=18))
        ).move_to([4.7, -0.25, 0])
        cnt[1].arrange(DOWN, buff=0.2).move_to(cnt[0].get_center())

        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.7)
        reveal(self, cnt)
        wait_until(self, 4.8)
        reveal(self, rows[0])
        wait_until(self, 5.6)
        reveal(self, rows[1])
        wait_until(self, 6.5)
        reveal(self, rows[2])
        wait_until(self, 7.4)
        reveal(self, rows[3])
        wait_until(self, 9.4)
        reveal(self, rows[4])
        wait_until(self, 16.06)


class B11_Closing(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        def tile(icon, label, x):
            box = card_bg(2.2, 1.9, stroke_color=PALETTE["border"])
            ic = icon.copy().scale(0.75)
            tx = Text(label, font_size=19, color=PALETTE["ink"])
            fit(tx, 1.9)
            inner = VGroup(ic, tx).arrange(DOWN, buff=0.15)
            return VGroup(box, inner.move_to(box.get_center())).move_to([x, 1.2, 0])
        xs = [-5.0, -2.5, 0.0, 2.5, 5.0]
        ts = [tile(doc_icon(1.0), "article", xs[0]), tile(play_icon(1.0), "videos", xs[1]),
              tile(bubble_icon(1.0), "meetings", xs[2]), tile(clip_icon(1.0), "team support", xs[3]),
              tile(book_icon(1.0, PALETTE["accent"]), "Lyrical Literacy", xs[4])]
        thx = chip("thank you for watching", w=5.6, h=0.8, border=PALETTE["good"], color=PALETTE["good"], fs=26
                   ).move_to([0, -1.2, 0])

        for i, t in enumerate(ts):
            wait_until(self, 0.2 + 0.35 * i)
            self.play(FadeIn(t, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 2.2)
        self.play(FadeIn(thx, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 5.03)
