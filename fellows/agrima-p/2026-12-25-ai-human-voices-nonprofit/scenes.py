"""
Manim scenes for ai-human-voices-nonprofit (16:9)

A calm, balanced Deep Explainer on how lower-cost AI video may support, not replace, the people behind a nonprofit's
mission, from the user-supplied article "AI and Human Voices: A Balanced Path for Nonprofit Storytelling". Every
visual is generated and abstract: vertical frames, bars, dots, icons and clean type. No logos, no brand names on
screen (the only names are inside the required sources note in the final 8 seconds), no real people, no faces
(figures are faceless silhouettes), no real ads (the holiday ad is shown as abstract shapes). Company-reported
figures are labeled as such and the author's views as her own opinion. Reveals are timed to the narration word
clock (mp3/words.json) and every scene ends on the measured beat duration, so the cut is exactly 4:00.

B00 Title - B01 FeedAndVoice - B02 MicroDrama - B03 WhatToMeasure - B04 CostClaim - B05 CompanyResults
B06 Dubbing - B07 HolidayAd - B08 PublicComfort - B09 Possibilities - B10 CoCreate - B11 MyOpinion
B12 QuestionHelp - B13 QuestionHuman - B14 SourcesNote (text only)
"""

import re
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


CUES = {"B00": [["Hi,", 0.0], ["I'm", 0.67], ["Agrima.", 1.5], ["I", 2.04], ["work", 2.25], ["in", 2.46], ["the", 2.62], ["nonprofit", 2.96], ["sector,", 3.21], ["and", 3.71], ["I'm", 4.29], ["a", 4.46], ["fellow", 4.5], ["with", 4.79], ["Humanitarians", 5.12], ["AI.", 6.12]], "B01": [["I've", 0.0], ["noticed", 0.21], ["how", 0.5], ["many", 0.83], ["short,", 1.08], ["polished", 2.04], ["videos", 2.38], ["in", 3.0], ["our", 3.17], ["feeds", 3.29], ["are", 3.54], ["now", 3.96], ["made", 4.12], ["with", 4.42], ["AI.", 4.75], ["And", 5.79], ["I", 6.29], ["wonder", 6.38], ["what", 6.62], ["a", 6.83], ["mission-driven", 7.29], ["organization", 7.67], ["could", 8.42], ["learn", 8.88], ["from", 9.12], ["them,", 9.33], ["without", 9.58], ["losing", 10.21], ["its", 10.75], ["human", 11.04], ["voice.", 11.33]], "B02": [["One", 0.0], ["format", 0.25], ["worth", 0.75], ["watching", 1.17], ["is", 1.67], ["the", 2.0], ["micro-drama.", 2.92], ["It", 3.71], ["is", 3.92], ["a", 4.0], ["short,", 4.12], ["serialized", 4.92], ["story,", 5.79], ["about", 6.88], ["one", 7.04], ["to", 7.38], ["two", 7.54], ["minutes", 7.75], ["per", 7.96], ["episode,", 8.25], ["made", 9.42], ["for", 9.5], ["vertical", 9.75], ["viewing.", 10.17], ["It", 11.33], ["has", 11.58], ["grown", 11.71], ["from", 11.96], ["an", 12.21], ["app", 12.38], ["trend", 12.62], ["into", 13.0], ["a", 13.38], ["regular", 13.5], ["habit", 13.88], ["for", 14.29], ["many", 14.5], ["viewers.", 14.75]], "B03": [["Analysts", 0.0], ["say", 0.75], ["the", 0.83], ["format", 1.0], ["lacks", 1.46], ["the", 1.88], ["standard", 2.08], ["measurement", 2.54], ["advertisers", 3.17], ["expect.", 4.0], ["So", 4.71], ["views", 5.62], ["alone", 5.92], ["may", 6.42], ["not", 6.71], ["show", 6.92], ["success.", 7.21], ["For", 8.54], ["a", 8.83], ["nonprofit,", 9.5], ["the", 10.04], ["question", 10.08], ["may", 10.5], ["be", 10.75], ["different:", 10.88], ["does", 11.96], ["a", 12.17], ["story", 12.33], ["move", 12.75], ["someone", 13.0], ["to", 13.42], ["understand,", 13.62], ["or", 14.21], ["to", 14.92], ["act?", 15.08]], "B04": [["So", 0.0], ["how", 0.17], ["might", 0.42], ["AI", 0.75], ["change", 0.96], ["the", 1.5], ["making?", 1.67], ["One", 2.79], ["agency", 2.96], ["reports", 3.5], ["an", 4.0], ["AI-generated", 4.96], ["vertical", 5.62], ["drama,", 6.08], ["made", 6.96], ["in", 7.33], ["six", 7.58], ["weeks,", 8.0], ["with", 8.38], ["costs", 9.0], ["cut", 9.5], ["by", 9.96], ["ninety", 10.67], ["percent.", 11.12], ["But", 11.58], ["it", 11.96], ["does", 12.04], ["not", 12.17], ["say", 12.42], ["what", 12.71], ["that", 12.92], ["is", 13.08], ["compared", 13.25], ["against.", 13.62], ["AI", 15.08], ["may", 15.46], ["also", 15.88], ["make", 16.21], ["once-impractical", 17.04], ["subjects", 17.54], ["easier", 18.0], ["to", 18.75], ["portray.", 19.0]], "B05": [["Meta", 0.0], ["reports", 0.33], ["that", 0.83], ["advertisers", 1.12], ["who", 1.96], ["used", 2.38], ["its", 2.75], ["AI", 3.0], ["video", 3.25], ["tool", 3.79], ["for", 4.25], ["most", 4.46], ["of", 4.71], ["their", 4.88], ["ads", 5.04], ["saw", 5.5], ["modest", 6.25], ["gains", 6.71], ["in", 7.21], ["clicks", 7.67], ["and", 8.0], ["conversions", 8.33], ["in", 8.92], ["testing.", 9.29], ["These", 10.33], ["are", 11.0], ["the", 11.17], ["company's", 11.29], ["own", 11.92], ["results,", 12.04], ["so", 13.08], ["they", 13.29], ["may", 13.46], ["be", 13.62], ["worth", 13.79], ["reading", 14.08], ["with", 14.42], ["care.", 14.67]], "B06": [["Meta", 0.33], ["also", 0.33], ["says", 0.79], ["AI", 1.25], ["dubbing", 1.75], ["now", 2.33], ["works", 2.67], ["in", 3.04], ["nine", 3.29], ["languages.", 3.58], ["That", 4.67], ["could", 5.25], ["help", 5.42], ["a", 5.62], ["message", 5.75], ["reach", 6.17], ["people", 6.5], ["in", 6.96], ["more", 7.21], ["languages.", 7.42]], "B07": [["Now,", 0.0], ["the", 0.33], ["other", 0.67], ["side.", 0.92], ["A", 2.12], ["well-known", 2.5], ["AI", 2.83], ["holiday", 3.38], ["ad", 4.0], ["was", 4.46], ["criticized", 4.71], ["for", 5.29], ["visual", 5.75], ["inconsistencies.", 6.25], ["Yet", 8.12], ["it", 8.46], ["still", 8.58], ["scored", 8.92], ["above", 9.33], ["average", 9.62], ["on", 10.12], ["attention", 10.38], ["and", 10.88], ["recall,", 11.33], ["according", 12.42], ["to", 12.75], ["a", 13.0], ["testing", 13.08], ["company.", 13.46], ["So", 14.71], ["criticism", 14.92], ["and", 15.5], ["effectiveness", 16.0], ["can", 16.58], ["exist", 17.0], ["together.", 17.33]], "B08": [["Public", 0.0], ["comfort", 0.29], ["may", 0.79], ["depend", 1.17], ["on", 1.46], ["how", 1.71], ["AI", 2.0], ["is", 2.38], ["used.", 2.88], ["A", 4.0], ["US", 4.21], ["survey", 4.54], ["found", 5.08], ["people", 5.5], ["least", 5.88], ["accepting", 6.21], ["when", 6.88], ["charities", 7.17], ["used", 7.67], ["AI", 8.25], ["to", 8.67], ["invent", 9.33], ["stories", 9.62], ["or", 10.38], ["images", 10.71], ["of", 11.17], ["the", 11.5], ["people", 11.62], ["they", 11.92], ["help.", 12.12], ["They", 13.17], ["were", 13.38], ["more", 13.46], ["accepting", 13.62], ["of", 14.25], ["behind-the-scenes", 14.92], ["uses.", 15.42]], "B09": [["So", 0.0], ["what", 0.17], ["could", 0.33], ["this", 0.5], ["mean", 0.67], ["for", 0.88], ["nonprofits?", 1.08], ["These", 2.46], ["are", 2.75], ["ideas,", 2.92], ["not", 3.92], ["instructions.", 4.0], ["AI", 5.58], ["might", 5.83], ["help", 6.21], ["with", 6.5], ["explainer", 6.71], ["drafts,", 7.29], ["captions,", 8.17], ["translations,", 9.12], ["and", 9.58], ["storyboards.", 10.17], ["Real", 11.62], ["people,", 12.04], ["real", 12.96], ["consent,", 13.25], ["and", 13.75], ["real", 14.12], ["stories", 14.38], ["stay", 15.0], ["in", 15.46], ["human", 15.67], ["hands.", 16.0]], "B10": [["Researchers", 0.0], ["at", 0.58], ["the", 0.92], ["University", 1.04], ["of", 1.71], ["East", 2.04], ["Anglia", 2.33], ["note", 2.83], ["that", 3.58], ["AI", 3.88], ["imagery", 4.29], ["can", 5.08], ["spare", 5.5], ["people", 5.88], ["from", 6.33], ["being", 6.54], ["photographed", 6.79], ["at", 7.46], ["vulnerable", 7.88], ["moments.", 8.38], ["They", 9.67], ["recommend", 10.08], ["co-creating", 11.08], ["images", 11.54], ["with", 11.96], ["the", 12.33], ["communities", 12.46], ["involved,", 12.96], ["because", 14.21], ["labeling", 14.54], ["did", 15.0], ["not", 15.38], ["stop", 15.58], ["doubts", 16.04], ["about", 16.5], ["authenticity.", 16.88]], "B11": [["This", 0.0], ["is", 0.21], ["my", 0.38], ["own", 0.62], ["opinion,", 0.92], ["not", 1.96], ["a", 2.17], ["guaranteed", 2.29], ["solution.", 2.79], ["A", 4.08], ["small", 4.54], ["trial,", 4.92], ["with", 5.5], ["careful", 5.79], ["human", 6.25], ["review,", 6.67], ["may", 7.17], ["be", 7.75], ["a", 7.88], ["sensible", 8.0], ["way", 8.42], ["to", 8.71], ["learn", 8.92], ["what", 9.12], ["fits.", 9.38]], "B12": [["So", 0.0], ["here", 0.25], ["is", 0.5], ["a", 0.62], ["question", 0.71], ["I", 1.08], ["am", 1.67], ["still", 1.79], ["thinking", 2.04], ["about.", 2.46], ["Where", 3.38], ["could", 3.67], ["AI", 3.92], ["genuinely", 4.17], ["help", 4.96], ["your", 5.29], ["work?", 5.46]], "B13": [["And", 0.0], ["which", 0.12], ["parts", 0.33], ["of", 0.58], ["your", 0.79], ["story", 0.88], ["should", 1.29], ["always", 1.5], ["stay", 1.79], ["in", 2.08], ["human", 2.29], ["hands?", 2.58]], "B14": [["Thank", 0.0], ["you", 0.25], ["for", 0.42], ["watching.", 0.54]]}
DUR = {"B00": 9.94, "B01": 15.06, "B02": 19.957, "B03": 20.043, "B04": 22.007, "B05": 17.463, "B06": 10.53, "B07": 23.396, "B08": 21.604, "B09": 18.587, "B10": 19.632, "B11": 11.781, "B12": 12.227, "B13": 9.773, "B14": 8.0}


# --- cue helpers (CUES / DUR are injected from mp3/words.json and the measured mp3 durations) ----------------

def _nrm(s):
    return re.sub(r"[^a-z0-9']+", "", s.lower())


def cue(bid, word, n=1, off=0.0):
    k = 0
    for text, t in CUES[bid]:
        if _nrm(text).startswith(_nrm(word)):
            k += 1
            if k == n:
                return t + off
    raise KeyError("%s: no word %r (#%d)" % (bid, word, n))


def at(scene, bid, word, n=1, off=0.0):
    wait_until(scene, cue(bid, word, n, off))


def fin(scene, bid):
    wait_until(scene, DUR[bid] - 0.04)


# --- abstract icons (generated shapes only: no logos, no faces, no real people) ------------------------------

def vframe(w=1.0, h=1.78, col=None, fill=None, tri=True, sw=4):
    c = col or PALETTE["accent"]
    r = RoundedRectangle(corner_radius=min(w, h) * 0.12, width=w, height=h, fill_color=fill or PALETTE["card"],
                         fill_opacity=1, stroke_color=c, stroke_width=sw)
    g = VGroup(r)
    if tri:
        s = min(w, h) * 0.28
        g.add(Polygon([-s * 0.5, s * 0.6, 0], [-s * 0.5, -s * 0.6, 0], [s * 0.7, 0, 0], fill_color=c, fill_opacity=1,
                      stroke_width=0).move_to(r.get_center()))
    return g


def heart_icon(s=1.0, col=None):
    c = col or PALETTE["accent"]
    f = lambda t: np.array([16 * np.sin(t) ** 3, 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t), 0]) / 18
    h = ParametricFunction(f, t_range=[0, TAU], fill_color=c, fill_opacity=1, stroke_color=c, stroke_width=3)
    return h.scale(s)


def eye_icon(s=1.0, col=None):
    c = col or PALETTE["dim"]
    f = lambda t: np.array([t, 0.35 * (1 - (t / 0.9) ** 2), 0])
    top = ParametricFunction(f, t_range=[-0.9, 0.9], color=c, stroke_width=4)
    bot = ParametricFunction(lambda t: np.array([t, -0.35 * (1 - (t / 0.9) ** 2), 0]), t_range=[-0.9, 0.9], color=c,
                             stroke_width=4)
    iris = Circle(radius=0.2, color=c, fill_color=c, fill_opacity=1, stroke_width=2)
    return VGroup(top, bot, iris).scale(s)


def gauge_icon(s=1.0, col=None, dashed=False):
    c = col or PALETTE["dim"]
    arc = Arc(radius=0.8, start_angle=PI * 0.15, angle=PI * 0.7, color=c, stroke_width=6)
    if dashed:
        arc = DashedVMobject(arc, num_dashes=12)
    needle = Line([0, -0.45, 0], [0.38, 0.15, 0], color=c, stroke_width=5)
    hub = Dot([0, -0.45, 0], radius=0.07, color=c)
    return VGroup(arc, needle, hub).scale(s)


def magnifier(s=1.0, col=None):
    c = col or PALETTE["blue"]
    ring = Circle(radius=0.45, color=c, stroke_width=6, fill_color=PALETTE["card"], fill_opacity=1)
    handle = Line([0.32, -0.32, 0], [0.8, -0.8, 0], color=c, stroke_width=8)
    return VGroup(handle, ring).scale(s)


def building(s=1.0, col=None):
    """A simple organization icon: a gabled block with a door and two windows."""
    c = col or PALETTE["blue"]
    body = Rectangle(width=1.3, height=0.9, fill_color=PALETTE["card"], fill_opacity=1, stroke_color=c, stroke_width=5)
    roof = Polygon([-0.8, 0.45, 0], [0.8, 0.45, 0], [0, 1.05, 0], fill_color=PALETTE["warm"], fill_opacity=1,
                   stroke_color=c, stroke_width=5)
    door = Rectangle(width=0.28, height=0.45, fill_color=c, fill_opacity=1, stroke_width=0).move_to([0, -0.225, 0])
    w1 = Square(side_length=0.22, color=c, stroke_width=3).move_to([-0.42, 0.05, 0])
    w2 = Square(side_length=0.22, color=c, stroke_width=3).move_to([0.42, 0.05, 0])
    return VGroup(body, roof, door, w1, w2).scale(s)


def up_arrow(h=0.8, col=None):
    c = col or PALETTE["good"]
    return Arrow([0, -h / 2, 0], [0, h / 2, 0], buff=0, color=c, stroke_width=6, max_tip_length_to_length_ratio=0.5)


def bar(w, h, col=None, fill=None, dashed=False):
    c = col or PALETTE["accent"]
    if dashed:
        r = Rectangle(width=w, height=h, stroke_color=c, stroke_width=3, fill_opacity=0)
        return DashedVMobject(r, num_dashes=24)
    return RoundedRectangle(corner_radius=min(w, h) * 0.2, width=w, height=h, fill_color=fill or c, fill_opacity=1,
                            stroke_width=0)


def scale_icon(s=1.0, col=None):
    c = col or PALETTE["ink"]
    post = Line([0, -0.9, 0], [0, 0.7, 0], color=c, stroke_width=6)
    base = Line([-0.5, -0.9, 0], [0.5, -0.9, 0], color=c, stroke_width=7)
    beam = Line([-1.4, 0.7, 0], [1.4, 0.7, 0], color=c, stroke_width=6)
    pans = VGroup()
    for x in (-1.4, 1.4):
        pans.add(Line([x, 0.7, 0], [x - 0.35, -0.1, 0], color=c, stroke_width=3))
        pans.add(Line([x, 0.7, 0], [x + 0.35, -0.1, 0], color=c, stroke_width=3))
        pans.add(Arc(radius=0.4, start_angle=PI, angle=PI, color=c, stroke_width=5).rotate(PI).move_to([x, -0.1, 0]))
    return VGroup(base, post, beam, pans).scale(s)


def cc_icon(s=1.0, col=None):
    c = col or PALETTE["blue"]
    r = RoundedRectangle(corner_radius=0.12, width=1.3, height=0.9, fill_color=PALETTE["card"], fill_opacity=1,
                         stroke_color=c, stroke_width=5)
    t = Text("CC", font_size=30, color=c, weight="BOLD").move_to(r.get_center())
    return VGroup(r, t).scale(s)


def page_icon(s=1.0, col=None):
    c = col or PALETTE["accent"]
    page = Polygon([-0.5, -0.65, 0], [0.5, -0.65, 0], [0.5, 0.4, 0], [0.25, 0.65, 0], [-0.5, 0.65, 0], color=c,
                   fill_color=PALETTE["card"], fill_opacity=1, stroke_width=5)
    ln = VGroup(*[Line([-0.3, 0.25 - 0.24 * i, 0], [0.3 - 0.12 * (i % 2), 0.25 - 0.24 * i, 0], color=PALETTE["dim"],
                       stroke_width=4) for i in range(4)])
    return VGroup(page, ln).scale(s)


def panels_icon(s=1.0, col=None):
    c = col or PALETTE["good"]
    ps = VGroup(*[Rectangle(width=0.5, height=0.7, fill_color=PALETTE["card"], fill_opacity=1, stroke_color=c,
                            stroke_width=4) for _ in range(3)]).arrange(RIGHT, buff=0.12)
    marks = VGroup(*[Line([-0.13, -0.1, 0], [0.13, 0.12, 0], color=c, stroke_width=3).move_to(p.get_center()) for p in ps])
    return VGroup(ps, marks).scale(s)


def talk_icon(s=1.0, col=None):
    """Translation: two speech bubbles, one marked A and one marked B."""
    c = col or PALETTE["accent"]
    b1 = RoundedRectangle(corner_radius=0.15, width=0.85, height=0.6, fill_color=PALETTE["card"], fill_opacity=1,
                          stroke_color=c, stroke_width=4).move_to([-0.3, 0.2, 0])
    b2 = RoundedRectangle(corner_radius=0.15, width=0.85, height=0.6, fill_color=PALETTE["warm"], fill_opacity=1,
                          stroke_color=PALETTE["blue"], stroke_width=4).move_to([0.3, -0.2, 0])
    ta = Text("A", font_size=22, color=c, weight="BOLD").move_to(b1.get_center())
    tb = Text("B", font_size=22, color=PALETTE["blue"], weight="BOLD").move_to(b2.get_center())
    return VGroup(b1, b2, ta, tb).scale(s)


def bubble_icon(s=1.0, color=None):
    c = color or PALETTE["accent"]
    box = RoundedRectangle(corner_radius=0.2, width=1.5, height=1.0, fill_color=PALETTE["card"], fill_opacity=1,
                           stroke_color=c, stroke_width=5)
    tail = Polygon([-0.3, 0, 0], [0.0, 0, 0], [-0.4, -0.38, 0], color=c, fill_color=PALETTE["card"], fill_opacity=1,
                   stroke_width=5).next_to(box, DOWN, buff=-0.04).shift(LEFT * 0.35)
    dots = VGroup(*[Dot(radius=0.07, color=c) for _ in range(3)]).arrange(RIGHT, buff=0.2).move_to(box.get_center())
    return VGroup(tail, box, dots).scale(s)


def bulb_icon(s=1.0, col=None):
    c = col or PALETTE["accent"]
    g = Circle(radius=0.38, color=c, stroke_width=5, fill_color=PALETTE["warm"], fill_opacity=1)
    base = RoundedRectangle(corner_radius=0.05, width=0.3, height=0.2, fill_color=c, fill_opacity=1,
                            stroke_width=0).next_to(g, DOWN, buff=0.0)
    return VGroup(g, base).scale(s)


def arrow_right(w=0.9, col=None):
    return Arrow([-w / 2, 0, 0], [w / 2, 0, 0], buff=0, color=col or PALETTE["ink"], stroke_width=6,
                 max_tip_length_to_length_ratio=0.4)


def viewfinder(w=1.8, h=1.8, col=None):
    c = col or PALETTE["dim"]
    g = VGroup()
    for sx in (-1, 1):
        for sy in (-1, 1):
            p = np.array([sx * w / 2, sy * h / 2, 0])
            g.add(VGroup(Line(p, p - np.array([sx * 0.4, 0, 0]), color=c, stroke_width=6),
                         Line(p, p - np.array([0, sy * 0.4, 0]), color=c, stroke_width=6)))
    return g


def silhouette(s=1.0, col=None):
    """A generic, faceless figure: a circle head and a rounded body."""
    c = col or PALETTE["blue"]
    head = Circle(radius=0.28, color=c, fill_color=c, fill_opacity=0.9, stroke_width=0).move_to([0, 0.55, 0])
    body = RoundedRectangle(corner_radius=0.3, width=0.9, height=0.8, fill_color=c, fill_opacity=0.9,
                            stroke_width=0).move_to([0, -0.1, 0])
    return VGroup(body, head).scale(s)


def venn(r=0.9, c1=None, c2=None):
    a = Circle(radius=r, color=c1 or PALETTE["blue"], stroke_width=5, fill_color=c1 or PALETTE["blue"],
               fill_opacity=0.18).move_to([-r * 0.55, 0, 0])
    b = Circle(radius=r, color=c2 or PALETTE["accent"], stroke_width=5, fill_color=c2 or PALETTE["accent"],
               fill_opacity=0.18).move_to([r * 0.55, 0, 0])
    return VGroup(a, b)


def cog_icon(s=1.0, col=None):
    c = col or PALETTE["dim"]
    ring = Circle(radius=0.38, color=c, stroke_width=6, fill_color=PALETTE["card"], fill_opacity=1)
    teeth = VGroup(*[Square(side_length=0.2, fill_color=c, fill_opacity=1, stroke_width=0).move_to(
        [0.5 * np.cos(a), 0.5 * np.sin(a), 0]).rotate(a) for a in np.linspace(0, TAU, 9)[:-1]])
    return VGroup(teeth, ring).scale(s)


def scene_frame(kind, w=1.6, h=1.0, col=None):
    """A soft abstract picture in a frame: 'hills', 'stars' or 'city' (no real imagery)."""
    c = col or PALETTE["blue"]
    fr = RoundedRectangle(corner_radius=0.1, width=w, height=h, fill_color=PALETTE["warm"], fill_opacity=1,
                          stroke_color=c, stroke_width=4)
    g = VGroup(fr)
    if kind == "hills":
        g.add(Polygon([-w * 0.45, -h * 0.4, 0], [-w * 0.1, h * 0.15, 0], [w * 0.2, -h * 0.4, 0], fill_color=c,
                      fill_opacity=0.85, stroke_width=0))
        g.add(Polygon([0, -h * 0.4, 0], [w * 0.25, h * 0.0, 0], [w * 0.45, -h * 0.4, 0], fill_color=PALETTE["good"],
                      fill_opacity=0.85, stroke_width=0))
    elif kind == "stars":
        g.add(Dot([-w * 0.25, h * 0.15, 0], radius=0.06, color=c), Dot([w * 0.05, h * 0.28, 0], radius=0.05, color=c),
              Dot([w * 0.3, h * 0.05, 0], radius=0.07, color=c), Dot([-w * 0.05, -h * 0.15, 0], radius=0.05, color=c))
        g.add(Circle(radius=h * 0.18, color=PALETTE["accent"], fill_color=PALETTE["accent"], fill_opacity=0.9,
                     stroke_width=0).move_to([w * 0.22, -h * 0.12, 0]))
    else:
        for i, hh in enumerate([0.45, 0.7, 0.35, 0.55]):
            g.add(Rectangle(width=w * 0.16, height=h * hh, fill_color=c, fill_opacity=0.85, stroke_width=0
                            ).move_to([-w * 0.3 + i * w * 0.2, -h * 0.5 + h * hh / 2 + h * 0.08, 0]))
    return g


def sparkle(s=1.0, col=None):
    c = col or PALETTE["accent"]
    pts = [[0, 1, 0], [0.25, 0.25, 0], [1, 0, 0], [0.25, -0.25, 0], [0, -1, 0], [-0.25, -0.25, 0], [-1, 0, 0],
           [-0.25, 0.25, 0]]
    return Polygon(*pts, fill_color=c, fill_opacity=1, stroke_width=0).scale(s)

def kick(txt):
    return Text(txt.upper(), font_size=20, color=PALETTE["dim"]).move_to([-6.0, 3.05, 0], aligned_edge=LEFT)


def note(txt, col=None, w=None, fs=22, h=0.7, y=0.0, x=0.0):
    c = col or PALETTE["ink"]
    ww = w or max(2.6, 0.2 * len(txt) + 0.9)
    return chip(txt, w=ww, h=h, border=c, color=c, fs=fs).move_to([x, y, 0])


# --- scenes -----------------------------------------------------------------

class B00_Title(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("A deep explainer")
        t1 = Text("AI and Human Voices", font_size=64, color=PALETTE["ink"], weight="BOLD").move_to([0, 1.75, 0])
        t2 = Text("A Balanced Path for Nonprofit Storytelling", font_size=34, color=PALETTE["accent"]).move_to([0, 0.85, 0])
        t3 = Text("How lower-cost AI video may support, not replace, the people behind the mission", font_size=22,
                  color=PALETTE["dim"])
        fit(t3, 11.6)
        t3.move_to([0, 0.2, 0])
        cols = [PALETTE["accent"], PALETTE["blue"], PALETTE["good"], PALETTE["wood"], PALETTE["accent"]]
        fr = VGroup(*[vframe(0.8, 1.42, c) for c in cols]).arrange(RIGHT, buff=0.5).move_to([0, -1.5, 0])
        for i, f in enumerate(fr):
            f.shift(UP * (0.18 if i % 2 else -0.05))
        c1 = note("nonprofit worker", PALETTE["blue"], w=3.6, x=-2.3, y=-3.05)
        c2 = note("fellow", PALETTE["good"], w=2.0, x=0.9, y=-3.05)

        self.play(FadeIn(k), run_time=0.4)
        self.play(FadeIn(t1, shift=UP * 0.1), run_time=0.7)
        at(self, "B00", "Agrima.")
        self.play(FadeIn(t2, shift=UP * 0.1), run_time=0.6)
        wait_until(self, 2.5)
        self.play(FadeIn(t3), run_time=0.5)
        at(self, "B00", "nonprofit")
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in fr], lag_ratio=0.3), run_time=1.4)
        at(self, "B00", "sector,", off=0.1)
        self.play(FadeIn(c1, shift=UP * 0.1), run_time=0.4)
        at(self, "B00", "fellow", off=0.1)
        self.play(FadeIn(c2, shift=UP * 0.1), run_time=0.4)
        fin(self, "B00")


class B01_FeedAndVoice(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("What I have noticed")
        cols = [PALETTE["accent"], PALETTE["blue"], PALETTE["good"], PALETTE["wood"]]
        fr = VGroup(*[vframe(1.05, 1.87, c) for c in cols]).arrange(RIGHT, buff=0.4).move_to([-3.2, 0.5, 0])
        tags = VGroup(*[label_tag(0.55, PALETTE["dim"], "AI").move_to(f.get_corner(UR) + LEFT * 0.12 + DOWN * 0.12)
                        for f in fr])
        c1 = note("short, polished videos", PALETTE["ink"], w=4.6, x=-3.2, y=-1.2)
        org = building(1.5, PALETTE["blue"]).move_to([3.2, 1.0, 0])
        arr = arrow_right(1.2, PALETTE["dim"]).move_to([0.5, 0.5, 0])
        c2 = note("a mission-driven organization", PALETTE["blue"], w=5.0, fs=21, x=3.2, y=-0.3)
        hrt = heart_icon(0.7, PALETTE["accent"]).move_to([3.2, -1.7, 0])
        c3 = note("without losing its human voice", PALETTE["accent"], w=5.4, fs=21, x=3.2, y=-2.7)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B01", "polished", off=-0.4)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in fr], lag_ratio=0.3), run_time=1.6)
        self.play(FadeIn(c1, shift=UP * 0.1), run_time=0.4)
        at(self, "B01", "made")
        self.play(FadeIn(tags), run_time=0.5)
        at(self, "B01", "mission-driven", off=-0.2)
        self.play(FadeIn(org, shift=LEFT * 0.1), FadeIn(c2, shift=UP * 0.1), run_time=0.6)
        at(self, "B01", "learn")
        self.play(GrowArrow(arr), run_time=0.6)
        at(self, "B01", "human")
        self.play(FadeIn(hrt, scale=0.7), FadeIn(c3, shift=UP * 0.1), run_time=0.6)
        fin(self, "B01")


class B02_MicroDrama(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("The micro-drama")
        big = vframe(2.4, 3.6, PALETTE["accent"], tri=False, sw=6).move_to([-4.0, 0.05, 0])
        bt = Text("micro-\ndrama", font_size=26, line_spacing=0.9, color=PALETTE["accent"], weight="BOLD").move_to(big.get_center())
        eps = VGroup(*[VGroup(vframe(0.9, 1.6, c, tri=False),
                              Text("ep %d" % (i + 1), font_size=20, color=c, weight="BOLD")).arrange(DOWN, buff=0.12)
                       for i, c in enumerate([PALETTE["blue"], PALETTE["good"], PALETTE["wood"]])]
                      ).arrange(RIGHT, buff=0.5).move_to([0.8, 0.9, 0])
        dur = note("about 1-2 minutes per episode", PALETTE["ink"], w=5.8, x=0.8, y=-0.7)
        vert = note("made for vertical viewing", PALETTE["blue"], w=3.8, fs=20, x=-4.0, y=-2.3)
        base = Line([-0.5, -3.0, 0], [5.3, -3.0, 0], color=PALETTE["border"], stroke_width=3)
        b1 = bar(0.8, 0.4, PALETTE["wood"]).move_to([0.2, -2.8, 0])
        b2 = bar(0.8, 1.0, PALETTE["blue"]).move_to([1.9, -2.5, 0])
        b3 = bar(0.8, 1.6, PALETTE["good"]).move_to([3.6, -2.2, 0])
        l1 = Text("app trend", font_size=20, color=PALETTE["dim"]).next_to(base, DOWN, buff=0.12).align_to(b1, LEFT)
        l3 = Text("regular habit", font_size=20, color=PALETTE["good"], weight="BOLD").next_to(base, DOWN, buff=0.12
                                                                                              ).align_to(b3, RIGHT)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B02", "micro-drama.", off=-0.8)
        self.play(Create(big), FadeIn(bt), run_time=0.8)
        at(self, "B02", "serialized", off=-0.3)
        self.play(LaggedStart(*[FadeIn(e, shift=UP * 0.15) for e in eps], lag_ratio=0.35), run_time=1.6)
        at(self, "B02", "about")
        self.play(FadeIn(dur, shift=UP * 0.1), run_time=0.5)
        at(self, "B02", "vertical")
        self.play(FadeIn(vert, shift=UP * 0.1), big.animate.set_stroke(PALETTE["blue"]), run_time=0.5)
        at(self, "B02", "grown", off=-0.2)
        self.play(FadeIn(base), FadeIn(b1, shift=UP * 0.1), FadeIn(l1), run_time=0.6)
        at(self, "B02", "regular")
        self.play(FadeIn(b2, shift=UP * 0.1), run_time=0.4)
        self.play(FadeIn(b3, shift=UP * 0.1), FadeIn(l3), run_time=0.5)
        fin(self, "B02")


class B03_WhatToMeasure(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("What to measure")
        left = card_bg(5.8, 4.6, stroke_color=PALETTE["dim"]).move_to([-3.2, -0.15, 0])
        lt = Text("Views alone", font_size=28, color=PALETTE["dim"], weight="BOLD").move_to(left.get_top() + DOWN * 0.5)
        eye = eye_icon(1.1, PALETTE["dim"]).move_to([-4.4, 0.7, 0])
        gg = gauge_icon(1.0, PALETTE["dim"], dashed=True).move_to([-2.2, 0.55, 0])
        lc1 = note("standard measurement: lacking", PALETTE["dim"], w=4.9, fs=19, h=0.6, x=-3.2, y=-0.7)
        lc2 = note("may not show success", PALETTE["ink"], w=4.2, fs=20, h=0.6, x=-3.2, y=-1.55)
        right = card_bg(5.8, 4.6, stroke_color=PALETTE["accent"]).move_to([3.2, -0.15, 0])
        rt = Text("A nonprofit may care more", font_size=26, color=PALETTE["accent"], weight="BOLD"
                  ).move_to(right.get_top() + DOWN * 0.5)
        hrt = heart_icon(0.8, PALETTE["accent"]).move_to([3.2, 0.7, 0])
        rc1 = VGroup(bulb_icon(0.75, PALETTE["accent"]),
                     Text("understand", font_size=24, color=PALETTE["ink"])).arrange(RIGHT, buff=0.3).move_to([1.6, -0.75, 0])
        rc2 = VGroup(arrow_right(0.7, PALETTE["good"]),
                     Text("act", font_size=24, color=PALETTE["ink"])).arrange(RIGHT, buff=0.3).move_to([4.7, -0.75, 0])
        rq = note("does a story move someone?", PALETTE["accent"], w=5.0, fs=20, h=0.6, x=3.2, y=-1.75)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B03", "lacks", off=-0.2)
        self.play(FadeIn(left), FadeIn(lt), FadeIn(gg), run_time=0.6)
        self.play(FadeIn(lc1, shift=UP * 0.1), run_time=0.4)
        at(self, "B03", "views")
        self.play(FadeIn(eye, shift=UP * 0.1), run_time=0.4)
        at(self, "B03", "may")
        self.play(FadeIn(lc2, shift=UP * 0.1), run_time=0.4)
        at(self, "B03", "nonprofit,", off=-0.3)
        self.play(FadeIn(right), FadeIn(rt), FadeIn(hrt, scale=0.7), run_time=0.6)
        at(self, "B03", "does")
        self.play(FadeIn(rq, shift=UP * 0.1), run_time=0.4)
        at(self, "B03", "understand,", off=-0.3)
        self.play(FadeIn(rc1, shift=UP * 0.1), run_time=0.4)
        at(self, "B03", "act?", off=-0.2)
        self.play(FadeIn(rc2, shift=UP * 0.1), run_time=0.4)
        fin(self, "B03")


class B04_CostClaim(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("How AI may change the making")
        fr = vframe(1.5, 2.67, PALETTE["accent"]).move_to([-4.6, 0.55, 0])
        ag = note("agency-reported", PALETTE["blue"], w=3.6, fs=20, h=0.6, x=-4.6, y=-1.35)
        cells = VGroup(*[Square(side_length=0.42, fill_color=PALETTE["good"], fill_opacity=0.9, stroke_width=0)
                         for _ in range(6)]).arrange(RIGHT, buff=0.1).move_to([-4.6, -2.2, 0])
        wk = Text("6 weeks", font_size=28, color=PALETTE["good"], weight="BOLD").next_to(cells, DOWN, buff=0.2)
        base = bar(1.3, 3.0, PALETTE["dim"], dashed=True).move_to([0.6, 0.25, 0])
        q = Text("?", font_size=64, color=PALETTE["dim"], weight="BOLD").move_to(base.get_center())
        low = bar(1.3, 0.3, PALETTE["good"]).move_to([3.3, -1.0, 0])
        pct = Text("90%", font_size=54, color=PALETTE["good"], weight="BOLD").move_to([3.3, 0.1, 0])
        lowl = Text("lower costs", font_size=24, color=PALETTE["ink"]).move_to([3.3, 0.85, 0])
        cmpq = note("compared against what?", PALETTE["dim"], w=4.6, fs=21, h=0.6, x=1.9, y=-2.5)
        axis = Line([-0.3, -1.25, 0], [4.4, -1.25, 0], color=PALETTE["border"], stroke_width=3)
        subs = VGroup(scene_frame("hills", 2.4, 1.5, PALETTE["blue"]), scene_frame("stars", 2.4, 1.5, PALETTE["accent"]),
                      scene_frame("city", 2.4, 1.5, PALETTE["good"])).arrange(RIGHT, buff=0.6).move_to([0, 0.5, 0])
        sub_c = note("once-impractical subjects, easier to portray", PALETTE["accent"], w=8.0, fs=24, x=0, y=-1.5)
        sub_n = note("AI may make this easier", PALETTE["ink"], w=5.0, fs=20, h=0.6, x=0, y=-2.5)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B04", "agency", off=0.0)
        self.play(FadeIn(fr, shift=UP * 0.1), FadeIn(ag, shift=UP * 0.1), run_time=0.6)
        at(self, "B04", "six", off=-0.1)
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.15), FadeIn(wk), run_time=1.0)
        at(self, "B04", "costs", off=-0.3)
        self.play(FadeIn(axis), Create(base), FadeIn(q), run_time=0.6)
        at(self, "B04", "ninety", off=-0.1)
        self.play(FadeIn(low, shift=UP * 0.1), FadeIn(pct), FadeIn(lowl), run_time=0.6)
        at(self, "B04", "not", off=0.0)
        self.play(FadeIn(cmpq, shift=UP * 0.1), run_time=0.5)
        at(self, "B04", "AI", n=3, off=-0.5)
        self.play(*[FadeOut(m) for m in (fr, ag, cells, wk, base, q, low, pct, lowl, cmpq, axis)], run_time=0.5)
        at(self, "B04", "once-impractical", off=-0.3)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.15) for s in subs], lag_ratio=0.4), run_time=1.4)
        self.play(FadeIn(sub_c, shift=UP * 0.1), run_time=0.5)
        at(self, "B04", "portray.", off=-0.4)
        self.play(FadeIn(sub_n, shift=UP * 0.1), run_time=0.4)
        fin(self, "B04")


class B05_CompanyResults(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("Company-reported results")
        rep = note("company report", PALETTE["blue"], w=3.6, fs=22, x=-4.2, y=2.0)
        tool = VGroup(vframe(1.5, 1.0, PALETTE["accent"]), sparkle(0.32, PALETTE["accent"])).arrange(RIGHT, buff=0.3
                                                                                          ).move_to([-4.2, 0.4, 0])
        tl = Text("AI video tool", font_size=22, color=PALETTE["dim"]).next_to(tool, DOWN, buff=0.25)
        axis = Line([0.4, -1.6, 0], [5.8, -1.6, 0], color=PALETTE["border"], stroke_width=3)
        b1 = bar(1.3, 0.7, PALETTE["good"]).move_to([1.9, -1.25, 0])
        b2 = bar(1.3, 0.55, PALETTE["good"]).move_to([4.2, -1.325, 0])
        a1 = up_arrow(0.8, PALETTE["good"]).move_to([1.9, -0.45, 0])
        a2 = up_arrow(0.7, PALETTE["good"]).move_to([4.2, -0.5, 0])
        l1 = Text("clicks", font_size=24, color=PALETTE["ink"]).next_to(axis, DOWN, buff=0.15).align_to(b1, LEFT)
        l2 = Text("conversions", font_size=24, color=PALETTE["ink"]).next_to(axis, DOWN, buff=0.15).align_to(b2, LEFT)
        mod = note("modest gains, in testing", PALETTE["good"], w=5.2, fs=22, x=3.05, y=1.5)
        own = note("the company's own results", PALETTE["blue"], w=4.9, fs=22, x=-3.6, y=-2.9)
        mag = magnifier(0.9, PALETTE["accent"]).move_to([-0.2, -2.8, 0])
        care = note("worth reading with care", PALETTE["accent"], w=5.0, fs=22, x=3.3, y=-2.9)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B05", "Meta")
        self.play(FadeIn(rep, shift=UP * 0.1), run_time=0.5)
        at(self, "B05", "AI", off=-0.1)
        self.play(FadeIn(tool, shift=UP * 0.1), FadeIn(tl), run_time=0.6)
        at(self, "B05", "modest", off=-0.2)
        self.play(FadeIn(mod, shift=UP * 0.1), FadeIn(axis), run_time=0.5)
        at(self, "B05", "clicks", off=-0.2)
        self.play(FadeIn(b1, shift=UP * 0.1), FadeIn(a1), FadeIn(l1), run_time=0.5)
        at(self, "B05", "conversions", off=-0.1)
        self.play(FadeIn(b2, shift=UP * 0.1), FadeIn(a2), FadeIn(l2), run_time=0.5)
        at(self, "B05", "company's", off=-0.1)
        self.play(FadeIn(own, shift=UP * 0.1), run_time=0.5)
        at(self, "B05", "reading", off=-0.5)
        self.play(FadeIn(mag, scale=0.7), FadeIn(care, shift=UP * 0.1), run_time=0.6)
        fin(self, "B05")


class B06_Dubbing(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("AI dubbing")
        rep = note("company-reported", PALETTE["blue"], w=3.8, fs=22, x=0, y=2.1)
        fr = vframe(1.3, 2.3, PALETTE["accent"]).move_to([-4.5, 0.0, 0])
        cols = [PALETTE["accent"], PALETTE["blue"], PALETTE["good"], PALETTE["wood"], PALETTE["accent"],
                PALETTE["blue"], PALETTE["good"], PALETTE["wood"], PALETTE["accent"]]
        bs = VGroup(*[bubble_icon(0.55, c) for c in cols]).arrange_in_grid(3, 3, buff=(0.7, 0.35)).move_to([0.6, 0.0, 0])
        nine = Text("9", font_size=84, color=PALETTE["accent"], weight="BOLD").move_to([4.1, 0.35, 0])
        nl = Text("languages", font_size=28, color=PALETTE["ink"]).next_to(nine, DOWN, buff=0.1)
        arr = arrow_right(1.5, PALETTE["dim"]).move_to([-2.5, 0.0, 0])
        ppl = VGroup(*[silhouette(0.5, c) for c in (PALETTE["blue"], PALETTE["good"], PALETTE["wood"])]
                     ).arrange(RIGHT, buff=0.4).move_to([-4.3, -2.35, 0])
        more = note("could help a message reach more people", PALETTE["good"], w=6.8, fs=22, x=1.9, y=-2.55)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B06", "Meta")
        self.play(FadeIn(rep, shift=UP * 0.1), FadeIn(fr, shift=UP * 0.1), run_time=0.5)
        at(self, "B06", "dubbing", off=-0.2)
        self.play(GrowArrow(arr), run_time=0.4)
        at(self, "B06", "nine", off=-0.2)
        self.play(LaggedStart(*[FadeIn(b, scale=0.6) for b in bs], lag_ratio=0.12), run_time=1.2)
        self.play(FadeIn(nine, scale=0.8), FadeIn(nl), run_time=0.4)
        at(self, "B06", "reach")
        self.play(FadeIn(ppl, shift=UP * 0.1), FadeIn(more, shift=UP * 0.1), run_time=0.6)
        fin(self, "B06")


class B07_HolidayAd(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("The other side")
        # stage A: an abstract ad frame whose shapes drift between frames
        ad = RoundedRectangle(corner_radius=0.15, width=4.6, height=2.6, fill_color=PALETTE["warm"], fill_opacity=1,
                              stroke_color=PALETTE["accent"], stroke_width=5).move_to([-3.4, 0.9, 0])
        deco = VGroup(*[Circle(radius=0.18, fill_color=c, fill_opacity=0.9, stroke_width=0).move_to(
            [-3.4 + dx, 0.9 + dy, 0]) for (dx, dy, c) in [(-1.4, 0.6, PALETTE["accent"]), (-0.5, -0.3, PALETTE["blue"]),
                                                          (0.4, 0.5, PALETTE["good"]), (1.3, -0.4, PALETTE["wood"])]])
        tri = Polygon([-3.9, 0.3, 0], [-3.2, 1.5, 0], [-2.5, 0.3, 0], fill_color=PALETTE["good"], fill_opacity=0.85,
                      stroke_width=0)
        adl = note("a well-known AI holiday ad", PALETTE["ink"], w=5.4, fs=21, h=0.6, x=-3.4, y=-0.9)
        minis = VGroup()
        for i, d in enumerate([0.0, 0.18, -0.12]):
            f = RoundedRectangle(corner_radius=0.08, width=1.25, height=0.85, fill_color=PALETTE["warm"], fill_opacity=1,
                                 stroke_color=PALETTE["dim"], stroke_width=3)
            t = Polygon([-0.3, -0.25, 0], [0, 0.25 + d, 0], [0.3 - d, -0.25, 0], fill_color=PALETTE["good"],
                        fill_opacity=0.85, stroke_width=0).move_to(f.get_center())
            minis.add(VGroup(f, t))
        minis.arrange(RIGHT, buff=0.3).move_to([3.0, 0.9, 0])
        flag = label_tag(0.7, PALETTE["miss"], "!").move_to([5.35, 1.65, 0])
        crit = note("criticized: visual inconsistencies", PALETTE["miss"], w=6.0, fs=21, h=0.65, x=3.0, y=-0.9)
        # stage B: above-average attention and recall (both bars run past the average line)
        avg = DashedLine([-0.8, 2.3, 0], [-0.8, -1.4, 0], color=PALETTE["dim"], stroke_width=3)
        avl = Text("average", font_size=20, color=PALETTE["dim"]).move_to([-0.8, 2.6, 0])
        att = bar(6.4, 0.55, PALETTE["good"]).move_to([-4.6 + 3.2, 1.4, 0])
        rec = bar(5.3, 0.55, PALETTE["good"]).move_to([-4.6 + 2.65, -0.3, 0])
        attl = Text("attention", font_size=24, color=PALETTE["ink"]).move_to([-4.6, 2.0, 0], aligned_edge=LEFT)
        recl = Text("recall", font_size=24, color=PALETTE["ink"]).move_to([-4.6, 0.3, 0], aligned_edge=LEFT)
        above = note("above average", PALETTE["good"], w=3.2, fs=22, x=4.0, y=0.55)
        tco = note("according to a testing company", PALETTE["blue"], w=6.2, fs=21, h=0.6, x=0, y=-2.2)
        # stage C: a balanced scale
        sc = scale_icon(1.5, PALETTE["ink"]).move_to([0, 0.3, 0])
        cr = note("criticism", PALETTE["miss"], w=2.8, fs=22, x=-2.1, y=-1.75)
        ef = note("effectiveness", PALETTE["good"], w=3.2, fs=22, x=2.1, y=-1.75)
        tog = note("can exist together", PALETTE["ink"], w=4.2, fs=22, x=0, y=-2.7)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B07", "holiday", off=-0.6)
        self.play(FadeIn(ad), FadeIn(deco), FadeIn(tri), run_time=0.6)
        self.play(FadeIn(adl, shift=UP * 0.1), run_time=0.4)
        at(self, "B07", "criticized", off=0.2)
        self.play(FadeIn(minis, shift=UP * 0.1), run_time=0.6)
        at(self, "B07", "inconsistencies.", off=-0.4)
        self.play(FadeIn(flag, scale=0.7), FadeIn(crit, shift=UP * 0.1), run_time=0.5)
        at(self, "B07", "Yet", off=-0.2)
        self.play(*[FadeOut(m) for m in (ad, deco, tri, adl, minis, flag, crit)], run_time=0.5)
        at(self, "B07", "scored", off=-0.3)
        self.play(FadeIn(avg), FadeIn(avl), run_time=0.4)
        at(self, "B07", "attention")
        self.play(FadeIn(att, shift=RIGHT * 0.3), FadeIn(attl), run_time=0.6)
        at(self, "B07", "recall,")
        self.play(FadeIn(rec, shift=RIGHT * 0.3), FadeIn(recl), FadeIn(above, shift=UP * 0.1), run_time=0.6)
        at(self, "B07", "according", off=0.0)
        self.play(FadeIn(tco, shift=UP * 0.1), run_time=0.5)
        at(self, "B07", "So", off=-0.1)
        self.play(*[FadeOut(m) for m in (avg, avl, att, rec, attl, recl, above, tco)], run_time=0.5)
        self.play(FadeIn(sc, scale=0.8), run_time=0.5)
        at(self, "B07", "criticism")
        self.play(FadeIn(cr, shift=UP * 0.1), run_time=0.4)
        at(self, "B07", "effectiveness")
        self.play(FadeIn(ef, shift=UP * 0.1), run_time=0.4)
        at(self, "B07", "together.", off=-0.4)
        self.play(FadeIn(tog, shift=UP * 0.1), run_time=0.4)
        fin(self, "B07")


class B08_PublicComfort(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("Public comfort")
        src = note("a US survey of the general public", PALETTE["blue"], w=6.0, fs=21, h=0.6, x=3.0, y=3.0)
        axl = Text("comfort with AI", font_size=22, color=PALETTE["dim"]).move_to([-5.0, 1.55, 0], aligned_edge=LEFT)
        lo = Text("less", font_size=20, color=PALETTE["dim"]).move_to([1.9, 1.55, 0])
        hi = Text("more", font_size=20, color=PALETTE["dim"]).move_to([5.8, 1.55, 0])
        track1 = bar(4.4, 0.42, PALETTE["border"]).move_to([3.9, 0.55, 0])
        track2 = bar(4.4, 0.42, PALETTE["border"]).move_to([3.9, -1.35, 0])
        sil = VGroup(silhouette(0.7, PALETTE["blue"]),
                     DashedVMobject(RoundedRectangle(corner_radius=0.2, width=1.2, height=1.2, color=PALETTE["miss"],
                                                     stroke_width=4), num_dashes=16)).move_to([-5.0, 0.55, 0])
        cog = cog_icon(1.0, PALETTE["good"]).move_to([-5.0, -1.35, 0])
        r1 = Text("invent stories or images\nof the people they help", font_size=22, color=PALETTE["ink"],
                  line_spacing=0.9).move_to([-2.9, 0.55, 0], aligned_edge=LEFT)
        r2 = Text("behind-the-scenes uses", font_size=22, color=PALETTE["ink"]).move_to([-2.9, -1.35, 0],
                                                                                         aligned_edge=LEFT)
        m1 = bar(1.0, 0.42, PALETTE["miss"]).move_to(track1.get_left() + RIGHT * 0.5)
        m2 = bar(3.3, 0.42, PALETTE["good"]).move_to(track2.get_left() + RIGHT * 1.65)
        t1 = note("least accepting", PALETTE["miss"], w=3.0, fs=20, h=0.55, x=4.4, y=-0.25)
        t2 = note("more accepting", PALETTE["good"], w=3.0, fs=20, h=0.55, x=4.4, y=-2.15)
        sch = Text("schematic, not to scale", font_size=18, color=PALETTE["dim"]).move_to([0, -3.1, 0])

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B08", "Public")
        self.play(FadeIn(axl), FadeIn(lo), FadeIn(hi), run_time=0.5)
        at(self, "B08", "survey", off=-0.3)
        self.play(FadeIn(src, shift=UP * 0.1), run_time=0.5)
        at(self, "B08", "least", off=-0.3)
        self.play(FadeIn(sil), FadeIn(r1), FadeIn(track1), run_time=0.6)
        at(self, "B08", "invent")
        self.play(FadeIn(m1, shift=RIGHT * 0.3), run_time=0.6)
        self.play(FadeIn(t1, shift=UP * 0.1), run_time=0.4)
        at(self, "B08", "more", off=-0.2)
        self.play(FadeIn(cog), FadeIn(r2), FadeIn(track2), run_time=0.6)
        at(self, "B08", "behind-the-scenes", off=-0.2)
        self.play(FadeIn(m2, shift=RIGHT * 0.4), run_time=0.7)
        self.play(FadeIn(t2, shift=UP * 0.1), FadeIn(sch), run_time=0.4)
        fin(self, "B08")


class B09_Possibilities(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("Possibilities for nonprofits")
        idea = note("ideas, not instructions", PALETTE["accent"], w=4.6, fs=22, x=3.7, y=3.05)
        mig = Text("AI might help with", font_size=24, color=PALETTE["dim"]).move_to([0, 2.05, 0])

        def tile(icon, label, x):
            box = card_bg(2.7, 1.9, stroke_color=PALETTE["border"])
            tx = Text(label, font_size=22, color=PALETTE["ink"])
            fit(tx, 2.4)
            inner = VGroup(icon, tx).arrange(DOWN, buff=0.2)
            return VGroup(box, inner.move_to(box.get_center())).move_to([x, 0.7, 0])
        tiles = [tile(page_icon(0.8, PALETTE["accent"]), "explainer drafts", -4.7),
                 tile(cc_icon(0.75, PALETTE["blue"]), "captions", -1.6),
                 tile(talk_icon(0.85, PALETTE["accent"]), "translations", 1.5),
                 tile(panels_icon(0.9, PALETTE["good"]), "storyboards", 4.6)]
        hh = Text("and these stay in human hands", font_size=24, color=PALETTE["dim"]).move_to([0, -0.75, 0])
        tags = [note("real people", PALETTE["good"], w=3.2, fs=22, x=-4.3, y=-1.65),
                note("real consent", PALETTE["good"], w=3.4, fs=22, x=-0.5, y=-1.65),
                note("real stories", PALETTE["good"], w=3.2, fs=22, x=3.2, y=-1.65)]
        hrt = heart_icon(0.7, PALETTE["accent"]).move_to([-0.2, -2.9, 0])
        hold = note("in human hands", PALETTE["accent"], w=4.0, fs=22, x=2.0, y=-2.9)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B09", "ideas,")
        self.play(FadeIn(idea, shift=UP * 0.1), run_time=0.5)
        at(self, "B09", "might", off=-0.3)
        self.play(FadeIn(mig), run_time=0.4)
        at(self, "B09", "explainer", off=-0.2)
        reveal(self, tiles[0])
        at(self, "B09", "captions,", off=-0.1)
        reveal(self, tiles[1])
        at(self, "B09", "translations,", off=-0.1)
        reveal(self, tiles[2])
        at(self, "B09", "storyboards.", off=-0.2)
        reveal(self, tiles[3])
        at(self, "B09", "Real", off=-0.3)
        self.play(FadeIn(hh), run_time=0.4)
        self.play(FadeIn(tags[0], shift=UP * 0.1), run_time=0.4)
        at(self, "B09", "consent,", off=-0.2)
        self.play(FadeIn(tags[1], shift=UP * 0.1), run_time=0.4)
        at(self, "B09", "stories", off=-0.2)
        self.play(FadeIn(tags[2], shift=UP * 0.1), run_time=0.4)
        at(self, "B09", "human", off=-0.2)
        self.play(FadeIn(hrt, scale=0.7), FadeIn(hold, shift=UP * 0.1), run_time=0.5)
        fin(self, "B09")


class B10_CoCreate(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("What researchers suggest")
        res = note("university researchers", PALETTE["blue"], w=4.8, fs=22, x=3.6, y=3.05)
        # stage A
        vf = viewfinder(2.2, 2.2, PALETTE["dim"]).move_to([-3.5, 0.4, 0])
        sil = silhouette(1.1, PALETTE["dim"]).move_to([-3.5, 0.35, 0])
        cap1 = note("photographed at a vulnerable moment", PALETTE["miss"], w=5.4, fs=20, h=0.6, x=-3.5, y=-1.5)
        arr = arrow_right(1.6, PALETTE["dim"]).move_to([-1.4, 0.4, 0])
        ill = scene_frame("hills", 3.0, 2.2, PALETTE["blue"]).move_to([1.5, 0.4, 0])
        cap2 = note("AI imagery may spare them", PALETTE["good"], w=5.0, fs=20, h=0.6, x=2.2, y=-1.5)
        # stage B
        vn = venn(1.4).move_to([0, 0.4, 0])
        vl = Text("organization", font_size=24, color=PALETTE["blue"], weight="BOLD").move_to([-2.0, 2.2, 0])
        vr = Text("community", font_size=24, color=PALETTE["accent"], weight="BOLD").move_to([2.0, 2.2, 0])
        vc = scene_frame("stars", 1.0, 0.75, PALETTE["good"]).move_to(vn.get_center())
        co = note("co-create images with the communities involved", PALETTE["good"], w=9.2, fs=22, x=0, y=-2.1)
        # stage C
        ai = VGroup(scene_frame("hills", 3.0, 2.2, PALETTE["blue"]), label_tag(0.8, PALETTE["blue"], "AI")
                    ).move_to([-1.6, 0.5, 0])
        ai[1].move_to(ai[0].get_corner(UR) + LEFT * 0.4 + DOWN * 0.4)
        qs = VGroup(q_mark(0.9, PALETTE["accent"]), q_mark(0.7, PALETTE["accent"]), q_mark(0.9, PALETTE["accent"])
                    ).arrange(RIGHT, buff=0.35).move_to([2.7, 0.5, 0])
        dd = note("labeling did not stop doubts about authenticity", PALETTE["accent"], w=9.4, fs=22, x=0, y=-1.8)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B10", "Researchers", off=0.4)
        self.play(FadeIn(res, shift=UP * 0.1), run_time=0.5)
        at(self, "B10", "photographed", off=-0.6)
        self.play(FadeIn(vf), FadeIn(sil), run_time=0.5)
        self.play(FadeIn(cap1, shift=UP * 0.1), run_time=0.4)
        at(self, "B10", "vulnerable", off=0.3)
        self.play(GrowArrow(arr), FadeIn(ill, shift=LEFT * 0.2), run_time=0.7)
        self.play(FadeIn(cap2, shift=UP * 0.1), run_time=0.4)
        at(self, "B10", "They", off=-0.3)
        self.play(*[FadeOut(m) for m in (vf, sil, cap1, arr, ill, cap2)], run_time=0.5)
        at(self, "B10", "co-creating", off=-0.5)
        self.play(FadeIn(vn), FadeIn(vl), FadeIn(vr), FadeIn(vc, scale=0.7), run_time=0.7)
        at(self, "B10", "communities", off=-0.3)
        self.play(FadeIn(co, shift=UP * 0.1), run_time=0.5)
        at(self, "B10", "because", off=-0.4)
        self.play(*[FadeOut(m) for m in (vn, vl, vr, vc, co)], run_time=0.5)
        self.play(FadeIn(ai, shift=UP * 0.1), run_time=0.5)
        at(self, "B10", "doubts", off=-0.2)
        self.play(FadeIn(qs, shift=UP * 0.1), run_time=0.5)
        at(self, "B10", "authenticity.", off=-0.5)
        self.play(FadeIn(dd, shift=UP * 0.1), run_time=0.5)
        fin(self, "B10")


class B11_MyOpinion(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("My view")
        op = note("my own opinion", PALETTE["accent"], w=4.2, fs=28, h=0.85, x=-3.4, y=2.0)
        ng = note("not a guaranteed solution", PALETTE["ink"], w=6.0, fs=26, h=0.85, x=2.8, y=2.0)

        def node(icon, label, x, col):
            box = card_bg(3.4, 2.3, stroke_color=col)
            tx = Text(label, font_size=24, color=PALETTE["ink"])
            fit(tx, 3.0)
            inner = VGroup(icon, tx).arrange(DOWN, buff=0.2)
            return VGroup(box, inner.move_to(box.get_center())).move_to([x, -0.7, 0])
        n1 = node(vframe(0.7, 0.9, PALETTE["blue"], tri=False), "a small trial", -4.0, PALETTE["blue"])
        n2 = node(VGroup(silhouette(0.6, PALETTE["good"]), check_mark(0.5, PALETTE["good"])).arrange(RIGHT, buff=0.15),
                  "careful human review", 0.0, PALETTE["good"])
        n3 = node(bulb_icon(0.8, PALETTE["accent"]), "learn what fits", 4.0, PALETTE["accent"])
        a1 = arrow_right(0.6, PALETTE["dim"]).move_to([-2.0, -0.7, 0])
        a2 = arrow_right(0.6, PALETTE["dim"]).move_to([2.0, -0.7, 0])
        sen = note("a sensible way, not a promise", PALETTE["dim"], w=6.0, fs=20, h=0.6, x=0, y=-2.75)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B11", "opinion,", off=-0.5)
        self.play(FadeIn(op, shift=UP * 0.1), run_time=0.5)
        at(self, "B11", "guaranteed", off=-0.2)
        self.play(FadeIn(ng, shift=UP * 0.1), run_time=0.5)
        at(self, "B11", "small", off=-0.1)
        reveal(self, n1)
        at(self, "B11", "careful", off=-0.1)
        self.play(GrowArrow(a1), run_time=0.3)
        reveal(self, n2)
        at(self, "B11", "learn", off=-0.1)
        self.play(GrowArrow(a2), run_time=0.3)
        reveal(self, n3)
        at(self, "B11", "fits.", off=-0.3)
        self.play(FadeIn(sen, shift=UP * 0.1), run_time=0.4)
        fin(self, "B11")


class B12_QuestionHelp(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("A closing question")
        still = note("a question I am still thinking about", PALETTE["dim"], w=7.0, fs=24, x=0, y=2.1)
        card = card_bg(10.4, 2.8, stroke_color=PALETTE["accent"]).move_to([0, -0.4, 0])
        ic = robot(1.0, PALETTE["accent"]).move_to([-4.2, -0.4, 0])
        q = lines("Where could AI\ngenuinely help your work?", 40, PALETTE["ink"], buff=0.2, weight="BOLD")
        fit(q, 7.0)
        q.move_to([1.2, -0.4, 0])

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B12", "question", off=-0.3)
        self.play(FadeIn(still, shift=UP * 0.1), run_time=0.5)
        at(self, "B12", "Where", off=-0.2)
        self.play(FadeIn(card), FadeIn(ic, scale=0.8), run_time=0.6)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.6)
        fin(self, "B12")


class B13_QuestionHuman(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("A closing question")
        prev = note("where could AI genuinely help your work?", PALETTE["dim"], w=8.6, fs=22, x=0, y=2.1)
        card = card_bg(10.4, 2.8, stroke_color=PALETTE["good"]).move_to([0, -0.4, 0])
        ic = heart_icon(1.1, PALETTE["accent"]).move_to([-4.2, -0.4, 0])
        q = lines("Which parts of your story should\nalways stay in human hands?", 38, PALETTE["ink"], buff=0.2,
                  weight="BOLD")
        fit(q, 7.4)
        q.move_to([1.2, -0.4, 0])

        self.add(k, prev)
        wait_until(self, 0.2)
        self.play(FadeIn(card), FadeIn(ic, scale=0.8), run_time=0.6)
        self.play(FadeIn(q, shift=UP * 0.1), run_time=0.6)
        fin(self, "B13")


class B14_SourcesNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        p1 = left_lines("Sources: EMARKETER (2026); Fernandes (2026, YouGov);\n"
                        "Humanitarians AI (n.d.); Jones (2026); Mao (2026, VML);\n"
                        "Meta (2026); O'Reilly (2025);\n"
                        "University of East Anglia (2026).", 33, PALETTE["ink"], buff=0.22)
        p2 = left_lines("Some figures are company-reported.\n"
                        "Full APA references are in the written article.", 33, PALETTE["accent"], buff=0.22)
        fit(p1, 11.4)
        fit(p2, 11.4)
        grp = VGroup(p1, p2).arrange(DOWN, buff=0.6, aligned_edge=LEFT)
        box = card_bg(12.2, grp.height + 1.0, stroke_color=PALETTE["ink"]).move_to([0, 0, 0])
        grp.move_to(box.get_center())
        self.play(FadeIn(box), FadeIn(grp), run_time=0.6)
        fin(self, "B14")
