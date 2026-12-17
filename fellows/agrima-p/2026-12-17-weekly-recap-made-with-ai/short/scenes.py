"""
Manim scenes for weekly-recap-made-with-ai (9:16)

A first-person weekly CLI-explainer. The OUTPUT beats visualize the REAL output of weekly_recap_v1.py /
weekly_recap_v2.py. Every visual is a generated graphic: section header cards, generic icons (a document, a
play button, speech bubbles, a checklist, a folder), a four-dot progress line, and two screen shapes (one
wide, one tall). No Substack or GitHub logos (they appear as plain text only), no photos of real people;
Nina and Yatra appear only as names in text. Reveals are timed to the narration word clock.

B03_PartArticle  -- part 1: the article title card + what it looks at
B04_PartVideos   -- part 2: videos made in Brutalist; a wide screen (16:9) and a tall screen (9:16)
B05_PartMeeting  -- part 3: weekly meeting with Nina and the team (speech bubbles)
B06_PartSupport  -- part 4: Giving Tuesday post (Yatra); Madison social strategy review (checklist)
B09_StatusWeek   -- the four parts with status chips + the count
B10_Closing      -- evidence links in the weekly report on GitHub; next week; thank you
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


# --- scenes (portrait) ------------------------------------------------------

def progress_p(done, active=None, y=2.55, r=0.17, gap=0.75):
    xs = [(-1.5 * gap) + gap * i for i in range(4)]
    segs = VGroup(*[Line([xs[i] + r, y, 0], [xs[i + 1] - r, y, 0], color=PALETTE["border"], stroke_width=3)
                    for i in range(3)])
    dots = VGroup()
    for i, x in enumerate(xs):
        n = i + 1
        if n <= done:
            d = Circle(radius=r, color=PALETTE["good"], stroke_width=3, fill_color=PALETTE["good"], fill_opacity=1)
            d.move_to([x, y, 0])
            dots.add(VGroup(d, check_mark(0.24, PALETTE["card"], sw=3).move_to([x, y, 0])))
        elif n == active:
            d = Circle(radius=r, color=PALETTE["accent"], stroke_width=3, fill_color=PALETTE["accent"], fill_opacity=1)
            d.move_to([x, y, 0])
            dots.add(VGroup(d, Text(str(n), font_size=14, color=PALETTE["card"], weight="BOLD").move_to([x, y, 0])))
        else:
            d = Circle(radius=r, color=PALETTE["border"], stroke_width=3, fill_color=PALETTE["card"], fill_opacity=1)
            d.move_to([x, y, 0])
            dots.add(VGroup(d, Text(str(n), font_size=14, color=PALETTE["dim"]).move_to([x, y, 0])))
    return VGroup(segs, dots)


def head_p(n, name):
    b = num_badge(n, s=0.8)
    t = Text(name, font_size=26, color=PALETTE["ink"], weight="BOLD")
    return VGroup(b, t).arrange(RIGHT, buff=0.25).move_to([0, 3.15, 0])


class B03_PartArticle(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = head_p(1, "Article")
        prog0 = progress_p(0, 1)
        prog1 = progress_p(1, None)
        doc = doc_icon(0.9).move_to([0, 1.5, 0])
        box = card_bg(W, 1.9, stroke_color=PALETTE["ink"]).move_to([0, -0.4, 0])
        kick = Text("Article  ·  Substack", font_size=12, color=PALETTE["dim"]).move_to(box.get_top() + DOWN * 0.3)
        ttl = lines("Should a Brand Say\nMade With AI?", 22, PALETTE["ink"], buff=0.1, weight="BOLD")
        ttl.move_to(box.get_center() + DOWN * 0.15)
        c1 = chip("how consumers respond\nto AI in advertising", w=W, h=0.75, border=PALETTE["blue"],
                  color=PALETTE["blue"], fs=15).move_to([0, -1.95, 0])
        c2 = chip("does disclosing AI use\nbuild trust?", w=W, h=0.75, border=PALETTE["accent"],
                  color=PALETTE["accent"], fs=15).move_to([0, -2.85, 0])
        done = chip("part 1 of 4: done", w=2.6, h=0.42, border=PALETTE["good"], color=PALETTE["good"], fs=12
                    ).move_to([0, -3.1, 0])

        self.play(FadeIn(prog0), run_time=0.4)
        wait_until(self, 1.9)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 3.0)
        self.play(FadeIn(doc, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 4.0)
        self.play(FadeIn(box), FadeIn(kick), run_time=0.5)
        wait_until(self, 7.3)
        self.play(FadeIn(ttl, shift=UP * 0.1), run_time=0.7)
        wait_until(self, 9.9)
        self.play(FadeIn(c1, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 13.8)
        self.play(FadeIn(c2, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 17.4)
        self.play(FadeOut(VGroup(c1, c2)), run_time=0.3)
        self.play(FadeIn(done, shift=UP * 0.1), FadeIn(prog1), FadeOut(prog0), run_time=0.5)
        wait_until(self, 19.04)


class B04_PartVideos(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = head_p(2, "Videos")
        prog0 = progress_p(1, 2)
        prog1 = progress_p(2, None)
        c0 = chip("made in Brutalist", w=W, h=0.5, border=PALETTE["ink"], color=PALETTE["ink"], fs=15).move_to([0, 1.8, 0])
        c1 = chip("an explainer video for the article", w=W, h=0.5, border=PALETTE["blue"], color=PALETTE["blue"],
                  fs=13).move_to([0, 1.15, 0])
        c2 = chip("this weekly recap video", w=W, h=0.5, border=PALETTE["accent"], color=PALETTE["accent"],
                  fs=13).move_to([0, 0.5, 0])
        wide = RoundedRectangle(corner_radius=0.1, width=2.1, height=1.18, fill_color=PALETTE["card"], fill_opacity=1,
                                stroke_color=PALETTE["accent"], stroke_width=4).move_to([-0.85, -0.85, 0])
        w_tri = Polygon([-0.12, 0.18, 0], [-0.12, -0.18, 0], [0.19, 0, 0], fill_color=PALETTE["accent"],
                        fill_opacity=1, stroke_width=0).move_to(wide.get_center())
        tall = RoundedRectangle(corner_radius=0.1, width=0.85, height=1.51, fill_color=PALETTE["card"], fill_opacity=1,
                                stroke_color=PALETTE["blue"], stroke_width=4).move_to([1.0, -0.7, 0])
        t_tri = Polygon([-0.1, 0.16, 0], [-0.1, -0.16, 0], [0.17, 0, 0], fill_color=PALETTE["blue"], fill_opacity=1,
                        stroke_width=0).move_to(tall.get_center())
        l169 = Text("16:9", font_size=20, color=PALETTE["accent"], weight="BOLD").move_to([-0.85, -1.75, 0])
        l916 = Text("9:16", font_size=20, color=PALETTE["blue"], weight="BOLD").move_to([1.0, -1.75, 0])
        cap = chip("one wide screen,\nand one tall screen", w=W, h=0.75, border=PALETTE["ink"], color=PALETTE["ink"],
                   fs=15).move_to([0, -2.5, 0])
        done = chip("part 2 of 4: done", w=2.6, h=0.42, border=PALETTE["good"], color=PALETTE["good"], fs=12
                    ).move_to([0, -3.2, 0])

        self.play(FadeIn(prog0), run_time=0.3)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.6)
        self.play(FadeIn(c0, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 3.9)
        self.play(FadeIn(c1, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 6.1)
        self.play(FadeIn(c2, shift=RIGHT * 0.1), run_time=0.5)
        wait_until(self, 8.5)
        self.play(Create(wide), FadeIn(w_tri), run_time=0.8)
        self.play(FadeIn(l169), run_time=0.3)
        wait_until(self, 11.1)
        self.play(Create(tall), FadeIn(t_tri), run_time=0.8)
        self.play(FadeIn(l916), run_time=0.3)
        wait_until(self, 13.1)
        self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 16.6)
        self.play(FadeOut(cap), run_time=0.3)
        self.play(FadeIn(done, shift=UP * 0.1), FadeIn(prog1), FadeOut(prog0), run_time=0.5)
        wait_until(self, 18.2)


class B05_PartMeeting(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = head_p(3, "Team meeting")
        prog0 = progress_p(2, 3)
        prog1 = progress_p(3, None)
        lab = chip("weekly meeting", w=2.6, h=0.5, border=PALETTE["ink"], color=PALETTE["ink"], fs=15).move_to([0, 1.8, 0])
        cols = [PALETTE["ink"], PALETTE["accent"], PALETTE["blue"], PALETTE["good"]]
        ppl = VGroup(*[person(0.9, c) for c in cols]).arrange(RIGHT, buff=0.5).move_to([0, -0.5, 0])
        b1 = bubble_icon(0.6, PALETTE["accent"]).move_to([ppl[0].get_center()[0] + 0.3, 0.75, 0])
        b2 = bubble_icon(0.6, PALETTE["blue"]).move_to([ppl[2].get_center()[0] + 0.3, 0.75, 0])
        nina = chip("Nina and the team", w=W, h=0.55, border=PALETTE["accent"], color=PALETTE["accent"], fs=17
                    ).move_to([0, -1.9, 0])
        done = chip("part 3 of 4: done", w=2.6, h=0.42, border=PALETTE["good"], color=PALETTE["good"], fs=12
                    ).move_to([0, -2.8, 0])

        self.play(FadeIn(prog0), run_time=0.3)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.0)
        self.play(FadeIn(lab, shift=DOWN * 0.1), run_time=0.4)
        self.play(FadeIn(ppl), run_time=0.6)
        wait_until(self, 2.9)
        self.play(FadeIn(b1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 3.7)
        self.play(FadeIn(b2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 4.0)
        self.play(FadeIn(nina, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 5.5)
        self.play(FadeIn(done, shift=UP * 0.1), FadeIn(prog1), FadeOut(prog0), run_time=0.5)
        wait_until(self, 7.02)


class B06_PartSupport(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = head_p(4, "Support work")
        prog0 = progress_p(3, 4)
        prog1 = progress_p(4, None)
        clip = clip_icon(1.1).move_to([0, 1.4, 0])

        def row(title, sub, y):
            box = card_bg(W, 1.2, stroke_color=PALETTE["accent"])
            t = VGroup(Text(title, font_size=17, color=PALETTE["ink"], weight="BOLD"),
                       Text(sub, font_size=14, color=PALETTE["accent"])).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            fit(t, 2.4)
            t.move_to(box.get_left() + RIGHT * 0.3 + RIGHT * t.width / 2)
            ck = check_mark(0.7).move_to(box.get_right() + LEFT * 0.45)
            return VGroup(box, VGroup(t, ck)).move_to([0, y, 0])
        r1 = row("Giving Tuesday post", "helped Yatra", -0.1)
        r2 = row("Madison social strategy", "reviewed", -1.5)
        done = chip("all four parts: done", w=3.0, h=0.5, border=PALETTE["good"], color=PALETTE["good"], fs=14
                    ).move_to([0, -2.8, 0])

        self.play(FadeIn(prog0), run_time=0.3)
        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 1.6)
        self.play(FadeIn(clip, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.2)
        reveal(self, r1)
        wait_until(self, 5.2)
        reveal(self, r2)
        wait_until(self, 8.0)
        self.play(FadeIn(done, shift=UP * 0.1), FadeIn(prog1), FadeOut(prog0), run_time=0.5)
        wait_until(self, 9.55)


class B09_StatusWeek(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        head = Text("Run it again", font_size=26, color=PALETTE["ink"], weight="BOLD").move_to([0, 3.1, 0])
        data = [("PUBLISHED", "1. Article", "Substack: Should a Brand\nSay Made With AI?", PALETTE["good"]),
                ("MADE", "2. Videos", "Brutalist videos, 16:9 + 9:16\n(explainer + this recap)", PALETTE["blue"]),
                ("ATTENDED", "3. Team meeting", "Weekly meeting with\nNina and the team", PALETTE["accent"]),
                ("SUPPORTED", "4. Support work", "Giving Tuesday post (Yatra);\nMadison social strategy review",
                 PALETTE["ink"])]

        def row(st, part, item, col, y):
            box = card_bg(W, 1.15, stroke_color=col)
            sc = chip(st, w=1.1, h=0.34, border=col, color=col, fs=9)
            tx = VGroup(Text(part, font_size=14, color=PALETTE["ink"], weight="BOLD"),
                        lines(item, 11, PALETTE["dim"], buff=0.04)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            inner = VGroup(sc, tx).arrange(RIGHT, buff=0.18)
            fit_in(inner, W - 0.3, 1.0)
            return VGroup(box, inner.move_to(box.get_center())).move_to([0, y, 0])
        rows = [row(*d, y) for d, y in zip(data, [2.15, 0.9, -0.35, -1.6])]
        cnt = VGroup(card_bg(W, 1.1, stroke_color=PALETTE["good"]), VGroup(
            Text("4 of 4", color=PALETTE["good"], font_size=34, weight="BOLD"),
            Text("parts done", color=PALETTE["ink"], font_size=16))).move_to([0, -2.85, 0])
        cnt[1].arrange(RIGHT, buff=0.2).move_to(cnt[0].get_center())

        self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.5)
        wait_until(self, 2.4)
        reveal(self, cnt)
        wait_until(self, 5.4)
        reveal(self, rows[0])
        wait_until(self, 6.2)
        reveal(self, rows[1])
        wait_until(self, 7.1)
        reveal(self, rows[2])
        wait_until(self, 7.9)
        reveal(self, rows[3])
        wait_until(self, 11.85)


class B10_Closing(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]

        def tile(icon, label, x):
            box = card_bg(0.84, 1.15, stroke_color=PALETTE["border"])
            ic = icon.copy().scale(0.38)
            tx = Text(label, font_size=10, color=PALETTE["ink"])
            inner = VGroup(ic, tx).arrange(DOWN, buff=0.1)
            return VGroup(box, inner.move_to(box.get_center())).move_to([x, 2.6, 0])
        xs = [-1.4, -0.47, 0.47, 1.4]
        t1 = tile(doc_icon(1.0), "article", xs[0])
        t2 = tile(play_icon(1.0), "videos", xs[1])
        t3 = tile(bubble_icon(1.0), "meeting", xs[2])
        t4 = tile(clip_icon(1.0), "support", xs[3])
        note = VGroup(card_bg(W, 2.1, stroke_color=PALETTE["ink"]), VGroup(
            folder_icon(0.6),
            lines("Links to all work are in\nmy weekly report on GitHub.", 17, PALETTE["ink"], buff=0.1)
        ).arrange(DOWN, buff=0.25)).move_to([0, 0.6, 0])
        note[1].move_to(note[0].get_center())
        nxt = chip("next week: I will\ncontinue this work", w=W, h=0.85, border=PALETTE["accent"],
                   color=PALETTE["accent"], fs=16).move_to([0, -1.4, 0])
        thx = chip("thank you for watching", w=W, h=0.6, border=PALETTE["good"], color=PALETTE["good"], fs=16
                   ).move_to([0, -2.5, 0])

        wait_until(self, 0.4)
        self.play(FadeIn(t1, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 1.1)
        self.play(FadeIn(t2, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 1.9)
        self.play(FadeIn(t3, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 3.0)
        self.play(FadeIn(t4, shift=UP * 0.1), run_time=0.4)
        wait_until(self, 4.8)
        reveal(self, note)
        wait_until(self, 9.4)
        self.play(FadeIn(nxt, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 12.0)
        self.play(FadeIn(thx, shift=UP * 0.1), run_time=0.5)
        wait_until(self, 13.18)
