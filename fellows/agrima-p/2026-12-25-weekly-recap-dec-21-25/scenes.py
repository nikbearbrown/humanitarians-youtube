"""
Manim scenes for weekly-recap-dec-21-25 (16:9)

CLI Explainer weekly recap for December 21-25, 2026. Every visual is generated: terminal-style panels (dark mono text
on white panels), a pipeline with steps ticking off, timelines, progress bars, simple shapes and clean type. No logos,
no real people, no faces. Strictly the user's own facts: the Substack article, the Brutalist video work and its
process, the technical issues, no presentation this week, and a text-only note (the final 6 seconds) with the
evidence links. Reveals are timed to the narration word clock (mp3/words.json); each scene ends on the measured beat
duration.

B00 Title - B01 Article - B02 ArticleAbout - B03 Verified - B04 VideosMade - B05 PipelinePlan - B06 PipelineExport
B07 FormatChecks - B08 ThreeWeeks - B09 MemoryFull - B10 RetryAllPass - B11 Presentations - B12 NextWeek
B13 ThanksNote (thank-you, then the text-only note)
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


CUES = {"B00": [["Hi,", 0.0], ["I'm", 0.71], ["Agrima.", 1.54], ["This", 2.08], ["is", 2.46], ["my", 2.58], ["weekly", 2.83], ["work", 3.17], ["recap", 3.5], ["for", 3.92], ["December", 4.21], ["twenty-first", 5.0], ["to", 5.42], ["twenty-fifth,", 6.08], ["as", 6.67], ["a", 6.92], ["Humanitarians", 7.0], ["AI", 8.17], ["fellow.", 8.54]], "B01": [["This", 0.0], ["week,", 0.25], ["I", 0.71], ["wrote", 0.79], ["and", 0.96], ["published", 1.17], ["a", 1.5], ["Substack", 1.75], ["article.", 2.25], ["It", 3.21], ["is", 3.58], ["titled,", 3.75], ["AI", 4.21], ["and", 5.12], ["Human", 5.62], ["Voices:", 5.96], ["A", 7.25], ["Balanced", 7.29], ["Path", 7.67], ["for", 8.12], ["Nonprofit", 8.75], ["Storytelling.", 9.08]], "B02": [["The", 0.0], ["article", 0.12], ["is", 0.58], ["about", 0.88], ["how", 1.04], ["nonprofits", 1.29], ["might", 1.75], ["use", 2.42], ["AI", 2.79], ["video,", 3.21], ["while", 3.75], ["keeping", 4.5], ["human", 4.88], ["voices", 5.29], ["at", 5.79], ["the", 6.04], ["center.", 6.12]], "B03": [["I", 0.0], ["verified", 0.17], ["the", 0.62], ["sources,", 0.88], ["and", 2.08], ["I", 2.17], ["wrote", 2.29], ["the", 2.5], ["references", 2.67], ["in", 3.17], ["APA", 3.54], ["format.", 4.21]], "B04": [["I", 0.0], ["also", 0.12], ["created", 0.46], ["AI", 0.88], ["videos", 1.21], ["in", 1.83], ["Brutalist", 2.25], ["this", 2.88], ["week.", 3.08]], "B05": [["The", 0.0], ["process", 0.12], ["starts", 0.54], ["with", 0.96], ["writing", 1.25], ["the", 1.54], ["script,", 1.79], ["and", 2.17], ["then", 2.83], ["writing", 3.0], ["the", 3.46], ["plan", 3.67], ["file.", 4.0], ["The", 5.0], ["plan", 5.46], ["file", 5.75], ["has", 6.25], ["to", 6.5], ["pass", 6.62], ["a", 6.92], ["gate", 7.08], ["before", 7.38], ["anything", 7.79], ["is", 8.29], ["rendered.", 8.58]], "B06": [["Then", 0.0], ["I", 0.21], ["render,", 0.38], ["and", 0.96], ["export", 1.25], ["in", 1.62], ["two", 1.92], ["versions:", 2.12], ["sixteen", 3.12], ["by", 3.71], ["nine,", 4.17], ["and", 4.33], ["nine", 4.92], ["by", 5.04], ["sixteen.", 5.38]], "B07": [["In", 0.0], ["each", 0.17], ["format,", 0.46], ["I", 1.33], ["check", 1.42], ["the", 1.62], ["exact", 1.88], ["duration,", 2.21], ["the", 3.54], ["caption", 3.71], ["placement,", 4.0], ["and", 4.92], ["the", 5.0], ["safe", 5.08], ["margins.", 5.42]], "B08": [["I", 0.0], ["also", 0.12], ["spent", 0.46], ["a", 0.71], ["lot", 0.88], ["of", 1.0], ["time", 1.12], ["this", 1.46], ["week", 1.75], ["finishing", 2.08], ["Brutalist", 2.67], ["work", 3.38], ["for", 3.67], ["the", 4.08], ["three", 4.21], ["previous", 4.54], ["weeks.", 5.04], ["That", 6.0], ["work", 6.46], ["had", 6.75], ["been", 6.96], ["delayed", 7.12], ["by", 7.5], ["technical", 7.88], ["issues.", 8.29]], "B09": [["Claude", 0.0], ["kept", 0.46], ["reporting", 0.62], ["that", 1.21], ["its", 1.5], ["memory", 1.71], ["was", 2.08], ["full.", 2.42], ["Reading", 3.58], ["files", 3.88], ["and", 4.46], ["generating", 4.79], ["videos", 5.29], ["took", 5.92], ["much", 6.29], ["longer", 6.54], ["than", 7.04], ["usual.", 7.21]], "B10": [["I", 0.0], ["responded", 0.17], ["by", 0.79], ["repeating", 1.04], ["steps,", 1.54], ["re-running", 2.62], ["renders,", 3.12], ["and", 4.12], ["re-checking", 4.67], ["both", 5.0], ["formats,", 5.25], ["until", 5.79], ["each", 6.71], ["one", 7.08], ["met", 7.29], ["the", 7.5], ["requirements.", 7.67]], "B11": [["On", 0.0], ["presentations:", 0.25], ["I", 1.42], ["did", 1.83], ["not", 1.96], ["present", 2.12], ["this", 2.5], ["week.", 2.83]], "B12": [["Next", 0.0], ["week,", 0.33], ["I", 1.12], ["plan", 1.29], ["to", 1.54], ["continue", 1.71], ["my", 2.17], ["work", 2.33], ["as", 2.71], ["a", 2.92], ["Humanitarians", 2.96], ["AI", 4.08], ["fellow.", 4.46]], "B13": [["Thank", 0.0], ["you", 0.21], ["for", 0.42], ["watching.", 0.54]]}
DUR = {"B00": 15.0, "B01": 16.256, "B02": 12.8, "B03": 10.944, "B04": 9.812, "B05": 15.401, "B06": 12.372, "B07": 12.415, "B08": 15.604, "B09": 14.41, "B10": 14.986, "B11": 15.0, "B12": 8.0, "B13": 12.0}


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


# --- terminal-style helpers (light theme: dark mono text on a white panel; generated shapes only) -----------

MONO = "Consolas"


def mono(txt, fs=24, color=None, weight=None):
    kw = {"weight": weight} if weight else {}
    return Text(txt, font=MONO, font_size=fs, color=color or PALETTE["ink"], **kw)


def term_panel(w, h, title, fs=16):
    box = RoundedRectangle(corner_radius=0.14, width=w, height=h, fill_color="#FFFFFF", fill_opacity=1,
                           stroke_color=PALETTE["ink"], stroke_width=2.5)
    sh = max(0.42, fs * 0.028)
    strip = Rectangle(width=w - 0.3, height=sh, fill_color="#F1ECE0", fill_opacity=1, stroke_width=0)
    strip.move_to(box.get_top() + DOWN * (sh / 2 + 0.12))
    ds = VGroup(*[Dot(radius=fs * 0.0045, color=c) for c in (PALETTE["accent"], PALETTE["wood"], PALETTE["good"])]
                ).arrange(RIGHT, buff=fs * 0.008).move_to(strip.get_left() + RIGHT * (fs * 0.03 + 0.15))
    t = mono(title, fs, PALETTE["dim"]).move_to(strip.get_center())
    return VGroup(box, strip, ds, t)


def make_rows(labels, fs=24, w_chars=22, num=True, buff=0.3, pass_txt="pass", col=None, gap=0.3):
    """Returns (group, checks). Each row = [box, label, status]; status starts hidden. Position the group first,
    then call place_checks(group, checks)."""
    rows, checks = VGroup(), []
    s = fs * 0.016
    for i, lab in enumerate(labels):
        sq = RoundedRectangle(corner_radius=0.05, width=s, height=s, stroke_color=PALETTE["dim"], stroke_width=3,
                              fill_opacity=0)
        lbl = mono(("%d  " % (i + 1) if num else "") + lab.ljust(w_chars), fs, PALETTE["ink"])
        pt = pass_txt[i] if isinstance(pass_txt, (list, tuple)) else pass_txt
        st = mono(pt, fs, col or PALETTE["good"], weight="BOLD").set_opacity(0)
        rows.add(VGroup(sq, lbl, st).arrange(RIGHT, buff=gap))
        checks.append(check_mark(s * 1.5, col or PALETTE["good"], 6))
    rows.arrange(DOWN, buff=buff, aligned_edge=LEFT)
    return rows, checks


def place_checks(rows, checks):
    for r, c in zip(rows, checks):
        c.move_to(r[0].get_center())


def tick(scene, row, ck, rt=0.35, extra=()):
    scene.play(FadeIn(ck, scale=0.6), row[2].animate.set_opacity(1), row[0].animate.set_stroke(PALETTE["good"]),
               *extra, run_time=rt)


def done_row(row, ck):
    """Show a row as already ticked (no animation)."""
    row[2].set_opacity(1)
    row[0].set_stroke(PALETTE["good"])
    return ck


def hour_glass(s=1.0, col=None):
    c = col or PALETTE["accent"]
    t1 = Polygon([-0.4, 0.7, 0], [0.4, 0.7, 0], [0, 0, 0], stroke_color=c, stroke_width=5, fill_color=PALETTE["warm"],
                 fill_opacity=1)
    t2 = Polygon([0, 0, 0], [0.4, -0.7, 0], [-0.4, -0.7, 0], stroke_color=c, stroke_width=5, fill_color=PALETTE["warm"],
                 fill_opacity=1)
    return VGroup(t1, t2).scale(s)


def loop_arrow(r=1.0, col=None):
    c = col or PALETTE["accent"]
    a = Arc(radius=r, start_angle=PI * 0.25, angle=PI * 1.5, color=c, stroke_width=8)
    a.add_tip(tip_length=r * 0.35)
    return a


def day_cell(day, num, w, h, col=None, fs_d=22, fs_n=30):
    c = col or PALETTE["blue"]
    box = card_bg(w, h, stroke_color=c)
    d = Text(day, font_size=fs_d, color=PALETTE["dim"])
    n = Text(num, font_size=fs_n, color=c, weight="BOLD")
    return VGroup(box, VGroup(d, n).arrange(DOWN, buff=0.08).move_to(box.get_center()))

def kick(txt):
    return Text(txt.upper(), font_size=20, color=PALETTE["dim"]).move_to([0, 3.05, 0])


def note(txt, col=None, w=None, fs=22, h=0.7, y=0.0, x=0.0):
    c = col or PALETTE["ink"]
    ww = w or max(2.6, 0.2 * len(txt) + 0.9)
    return chip(txt, w=ww, h=h, border=c, color=c, fs=fs).move_to([x, y, 0])


STEPS = ["write the script", "write the plan file", "pass the gate", "render", "export 16:9 and 9:16"]


def gate_icon(s=1.0, col=None):
    c = col or PALETTE["blue"]
    p1 = Rectangle(width=0.22, height=1.5, fill_color=c, fill_opacity=1, stroke_width=0).move_to([-0.7, 0, 0])
    p2 = Rectangle(width=0.22, height=1.5, fill_color=c, fill_opacity=1, stroke_width=0).move_to([0.7, 0, 0])
    bars = VGroup(*[Rectangle(width=1.2, height=0.16, fill_color=PALETTE["accent"], fill_opacity=1, stroke_width=0
                              ).move_to([0, y, 0]) for y in (0.45, 0.0, -0.45)])
    return VGroup(p1, p2, bars).scale(s)


def pipeline(cx, cy, w=9.4, h=5.2, fs=26):
    panel = term_panel(w, h, "pipeline", fs=16).move_to([cx, cy, 0])
    rows, cks = make_rows(STEPS, fs=fs, w_chars=22, num=True, buff=0.38)
    rows.move_to(panel.get_center() + DOWN * 0.35)
    place_checks(rows, cks)
    return panel, rows, cks


# --- scenes -----------------------------------------------------------------

class B00_Title(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("A weekly recap")
        t1 = Text("Weekly Work Recap", font_size=72, color=PALETTE["ink"], weight="BOLD").move_to([0, 1.95, 0])
        t2 = Text("December 21-25, 2026", font_size=40, color=PALETTE["accent"]).move_to([0, 0.95, 0])
        c = note("a Humanitarians AI fellow", PALETTE["blue"], w=5.4, fs=24, h=0.7, y=0.2)
        days = VGroup(*[day_cell(d, n, 1.7, 1.0) for d, n in zip(["Mon", "Tue", "Wed", "Thu", "Fri"],
                                                                  ["21", "22", "23", "24", "25"])]
                      ).arrange(RIGHT, buff=0.3).move_to([0, -0.95, 0])
        panel = term_panel(8.6, 1.7, "terminal", fs=14).move_to([0, -2.6, 0])
        cmd = mono("$ weekly-recap --week 21..25", 24, PALETTE["ink"]).move_to(panel.get_center() + DOWN * 0.3)

        self.play(FadeIn(k), run_time=0.4)
        self.play(FadeIn(t1, shift=UP * 0.1), run_time=0.7)
        at(self, "B00", "Agrima.")
        self.play(FadeIn(t2, shift=UP * 0.1), run_time=0.6)
        at(self, "B00", "weekly", off=-0.2)
        self.play(FadeIn(panel), run_time=0.4)
        self.play(AddTextLetterByLetter(cmd, run_time=1.0))
        at(self, "B00", "December", off=-0.3)
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.1) for d in days], lag_ratio=0.25), run_time=1.2)
        at(self, "B00", "twenty-first", off=-0.1)
        self.play(days[0][0].animate.set_fill(PALETTE["warm"]).set_stroke(PALETTE["accent"]), run_time=0.4)
        at(self, "B00", "twenty-fifth,", off=-0.1)
        self.play(days[4][0].animate.set_fill(PALETTE["warm"]).set_stroke(PALETTE["accent"]),
                  *[d[0].animate.set_fill(PALETTE["warm"]) for d in days[1:4]], run_time=0.5)
        at(self, "B00", "Humanitarians", off=-0.1)
        self.play(FadeIn(c, shift=UP * 0.1), run_time=0.5)
        fin(self, "B00")


class B01_Article(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("The article")
        panel = term_panel(8.0, 4.6, "article", fs=16).move_to([-2.3, -0.1, 0])
        l1 = mono("$ publish --to substack", 24)
        l2 = mono("status: published", 24, PALETTE["good"], weight="BOLD")
        l3 = mono("title:", 24, PALETTE["dim"])
        t1 = mono('  "AI and Human Voices:', 26, weight="BOLD")
        t2 = mono('   A Balanced Path for', 26, weight="BOLD")
        t3 = mono('   Nonprofit Storytelling"', 26, weight="BOLD")
        grp = VGroup(l1, l2, l3, t1, t2, t3).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        grp.move_to(panel.get_center() + DOWN * 0.35)
        grp.align_to(panel.get_left() + RIGHT * 0.6, LEFT)
        pg = page_icon(2.4, PALETTE["accent"]).move_to([4.2, 0.8, 0])
        cs = note("Substack article", PALETTE["blue"], w=3.6, fs=24, y=-0.95, x=4.2)
        pub = note("published", PALETTE["good"], w=2.6, fs=22, h=0.6, y=-1.85, x=4.2)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B01", "wrote", off=-0.3)
        self.play(FadeIn(panel), run_time=0.4)
        self.play(AddTextLetterByLetter(l1, run_time=1.0))
        self.play(FadeIn(pg, shift=UP * 0.1), FadeIn(cs, shift=UP * 0.1), run_time=0.5)
        at(self, "B01", "published", off=-0.1)
        self.play(FadeIn(l2, shift=UP * 0.1), FadeIn(pub, shift=UP * 0.1), run_time=0.5)
        at(self, "B01", "titled,", off=-0.2)
        self.play(FadeIn(l3), run_time=0.3)
        at(self, "B01", "AI", off=-0.1)
        self.play(FadeIn(t1, shift=RIGHT * 0.1), run_time=0.5)
        at(self, "B01", "A", off=-0.1)
        self.play(FadeIn(t2, shift=RIGHT * 0.1), run_time=0.5)
        at(self, "B01", "Nonprofit", off=-0.2)
        self.play(FadeIn(t3, shift=RIGHT * 0.1), run_time=0.5)
        fin(self, "B01")


class B02_ArticleAbout(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("What the article is about")

        def card(icon, label, x, col):
            box = card_bg(3.4, 2.9, stroke_color=col)
            tx = lines(label, 24, PALETTE["ink"], buff=0.08)
            fit(tx, 3.0)
            inner = VGroup(icon, tx).arrange(DOWN, buff=0.3)
            return VGroup(box, inner.move_to(box.get_center())).move_to([x, 0.7, 0])
        c1 = card(building(1.3, PALETTE["blue"]), "nonprofits", -4.4, PALETTE["blue"])
        c2 = card(vframe(0.95, 1.69, PALETTE["accent"]), "AI video", 0.0, PALETTE["accent"])
        c3 = card(VGroup(heart_icon(0.7, PALETTE["accent"]), silhouette(0.9, PALETTE["blue"])).arrange(RIGHT, buff=0.2),
                  "human voices\nat the center", 4.4, PALETTE["good"])
        a1 = arrow_right(0.8, PALETTE["dim"]).move_to([-2.2, 0.7, 0])
        a2 = arrow_right(0.8, PALETTE["dim"]).move_to([2.2, 0.7, 0])
        w1 = note("how nonprofits might use AI video", PALETTE["ink"], w=7.6, fs=26, h=0.8, y=-2.1)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B02", "nonprofits", off=-0.4)
        reveal(self, c1)
        at(self, "B02", "AI", off=-0.3)
        self.play(GrowArrow(a1), run_time=0.3)
        reveal(self, c2)
        at(self, "B02", "human", off=-0.4)
        self.play(GrowArrow(a2), run_time=0.3)
        reveal(self, c3)
        at(self, "B02", "center.", off=0.2)
        self.play(FadeIn(w1, shift=UP * 0.1), run_time=0.5)
        fin(self, "B02")


class B03_Verified(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("Sources and references")
        panel = term_panel(9.0, 3.6, "checks", fs=16).move_to([-1.6, 0.0, 0])
        rows, cks = make_rows(["sources", "references"], fs=30, w_chars=12, num=False, buff=0.7,
                              pass_txt=["verified", "APA format"])
        rows.move_to(panel.get_center() + DOWN * 0.3)
        place_checks(rows, cks)
        mg = magnifier(1.5, PALETTE["blue"]).move_to([5.0, 0.9, 0])
        apa = VGroup(page_icon(1.4, PALETTE["accent"]), note("APA", PALETTE["accent"], w=1.8, fs=24, h=0.6)
                     ).arrange(DOWN, buff=0.25).move_to([5.0, -1.2, 0])

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B03", "I")
        self.play(FadeIn(panel), FadeIn(rows[0]), run_time=0.5)
        at(self, "B03", "verified", off=0.1)
        self.play(FadeIn(mg, scale=0.7), run_time=0.4)
        at(self, "B03", "sources,", off=0.3)
        tick(self, rows[0], cks[0])
        at(self, "B03", "wrote", off=-0.1)
        self.play(FadeIn(rows[1]), run_time=0.4)
        at(self, "B03", "APA", off=-0.3)
        self.play(FadeIn(apa, shift=UP * 0.1), run_time=0.4)
        at(self, "B03", "format.", off=0.2)
        tick(self, rows[1], cks[1])
        fin(self, "B03")


class B04_VideosMade(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("The video work")
        panel = term_panel(8.6, 1.5, "terminal", fs=14).move_to([0, 2.0, 0])
        cmd = mono("$ create ai-video", 26).move_to(panel.get_center() + DOWN * 0.3)
        f1 = vframe(3.2, 1.8, PALETTE["accent"]).move_to([-3.7, -0.3, 0])
        f2 = vframe(1.1, 1.96, PALETTE["blue"]).move_to([0, -0.3, 0])
        f3 = vframe(3.2, 1.8, PALETTE["good"]).move_to([3.7, -0.3, 0])
        ch = note("made in Brutalist this week", PALETTE["ink"], w=7.4, fs=28, h=0.85, y=-2.4)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B04", "created", off=-0.2)
        self.play(FadeIn(panel), run_time=0.4)
        self.play(AddTextLetterByLetter(cmd, run_time=0.9))
        at(self, "B04", "videos", off=0.2)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.1) for f in (f1, f2, f3)], lag_ratio=0.3), run_time=1.2)
        at(self, "B04", "Brutalist", off=-0.2)
        self.play(FadeIn(ch, shift=UP * 0.1), run_time=0.5)
        fin(self, "B04")


class B05_PipelinePlan(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("The process")
        panel, rows, cks = pipeline(-1.5, -0.15)
        pg = VGroup(page_icon(1.6, PALETTE["accent"]), note("plan file", PALETTE["accent"], w=2.2, fs=22, h=0.6)
                    ).arrange(DOWN, buff=0.2).move_to([4.7, 1.0, 0])
        gt = VGroup(gate_icon(1.0, PALETTE["blue"]), note("gate", PALETTE["blue"], w=2.2, fs=22, h=0.6)
                    ).arrange(DOWN, buff=0.2).move_to([4.7, -1.7, 0])

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B05", "process", off=-0.1)
        self.play(FadeIn(panel), FadeIn(rows), run_time=0.7)
        at(self, "B05", "script,", off=0.2)
        tick(self, rows[0], cks[0])
        at(self, "B05", "plan", off=-0.2)
        self.play(FadeIn(pg, shift=UP * 0.1), run_time=0.4)
        at(self, "B05", "file.", off=0.3)
        tick(self, rows[1], cks[1])
        at(self, "B05", "gate", off=-0.2)
        self.play(FadeIn(gt, shift=UP * 0.1), run_time=0.4)
        at(self, "B05", "rendered.", off=-0.4)
        tick(self, rows[2], cks[2])
        fin(self, "B05")


class B06_PipelineExport(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("The process")
        panel, rows, cks = pipeline(-1.5, -0.15)
        done = [done_row(rows[i], cks[i]) for i in range(3)]
        wide = VGroup(vframe(2.2, 1.24, PALETTE["accent"]), note("16:9", PALETTE["accent"], w=1.6, fs=24, h=0.6)
                      ).arrange(DOWN, buff=0.2).move_to([4.7, 1.1, 0])
        tall = VGroup(vframe(1.0, 1.78, PALETTE["blue"]), note("9:16", PALETTE["blue"], w=1.6, fs=24, h=0.6)
                      ).arrange(DOWN, buff=0.2).move_to([4.7, -1.6, 0])

        self.add(k, panel, rows, *cks[:3])
        at(self, "B06", "render,", off=0.2)
        tick(self, rows[3], cks[3])
        at(self, "B06", "sixteen", off=-0.2)
        self.play(FadeIn(wide, shift=UP * 0.1), run_time=0.4)
        at(self, "B06", "nine", n=2, off=-0.2)
        self.play(FadeIn(tall, shift=UP * 0.1), run_time=0.4)
        at(self, "B06", "sixteen.", off=0.5)
        tick(self, rows[4], cks[4])
        fin(self, "B06")


class B07_FormatChecks(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("Checked in each format")
        panel = term_panel(11.6, 4.9, "checks", fs=16).move_to([0, 0.05, 0])
        h1 = VGroup(vframe(0.5, 0.28, PALETTE["accent"], tri=False, sw=3), note("16:9", PALETTE["accent"], w=1.6, fs=22,
                                                                                h=0.55)).arrange(RIGHT, buff=0.15)
        h2 = VGroup(vframe(0.25, 0.44, PALETTE["blue"], tri=False, sw=3), note("9:16", PALETTE["blue"], w=1.6, fs=22,
                                                                               h=0.55)).arrange(RIGHT, buff=0.15)
        h1.move_to([2.2, 1.55, 0])
        h2.move_to([4.6, 1.55, 0])
        labs = ["exact duration", "caption placement", "safe margins"]
        ys = [0.45, -0.6, -1.65]
        ltx = VGroup(*[mono(t, 28).move_to([-5.2 + 0.0, y, 0], aligned_edge=LEFT) for t, y in zip(labs, ys)])
        cks = [[check_mark(0.9, PALETTE["good"], 7).move_to([x, y, 0]) for x in (2.2, 4.6)] for y in ys]

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B07", "In", off=0.0)
        self.play(FadeIn(panel), FadeIn(h1), FadeIn(h2), run_time=0.6)
        at(self, "B07", "check", off=0.0)
        self.play(FadeIn(ltx[0], shift=RIGHT * 0.1), run_time=0.3)
        at(self, "B07", "duration,", off=0.2)
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cks[0]], lag_ratio=0.5), run_time=0.7)
        at(self, "B07", "caption", off=-0.1)
        self.play(FadeIn(ltx[1], shift=RIGHT * 0.1), run_time=0.3)
        at(self, "B07", "placement,", off=0.5)
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cks[1]], lag_ratio=0.5), run_time=0.7)
        at(self, "B07", "safe", off=-0.1)
        self.play(FadeIn(ltx[2], shift=RIGHT * 0.1), run_time=0.3)
        at(self, "B07", "margins.", off=0.4)
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cks[2]], lag_ratio=0.5), run_time=0.7)
        fin(self, "B07")


class B08_ThreeWeeks(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("Catching up")
        this = VGroup(card_bg(3.4, 2.3, stroke_color=PALETTE["accent"]).set_fill(PALETTE["warm"]),
                      VGroup(Text("this week", font_size=26, color=PALETTE["accent"], weight="BOLD"),
                             hour_glass(0.7, PALETTE["accent"])).arrange(DOWN, buff=0.25)).move_to([4.2, 0.0, 0])
        this[1].move_to(this[0].get_center())

        def prev(lbl, x):
            box = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=2.3, height=1.5, color=PALETTE["miss"],
                                                  stroke_width=4), num_dashes=28)
            tx = Text(lbl, font_size=24, color=PALETTE["ink"])
            return VGroup(box, tx).move_to([x, 0.0, 0])
        pv = [prev("week -3", -4.6), prev("week -2", -2.1), prev("week -1", 0.4)]
        arc = CurvedArrow([4.2, 1.35, 0], [-1.9, 1.0, 0], angle=PI / 3.5, color=PALETTE["accent"], stroke_width=6)
        fin_c = note("finishing Brutalist work", PALETTE["accent"], w=5.6, fs=24, x=1.2, y=2.35)
        br = note("the three previous weeks", PALETTE["ink"], w=6.6, fs=24, x=-2.1, y=-1.55)
        dl = VGroup(label_tag(0.8, PALETTE["miss"], "!"), note("delayed", PALETTE["miss"], w=2.6, fs=24, h=0.65)
                    ).arrange(RIGHT, buff=0.25).move_to([-3.7, -2.6, 0])
        ti = note("technical issues", PALETTE["miss"], w=4.4, fs=24, h=0.65, x=0.6, y=-2.6)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B08", "spent", off=-0.3)
        self.play(FadeIn(this, shift=LEFT * 0.2), run_time=0.6)
        at(self, "B08", "finishing", off=-0.2)
        self.play(FadeIn(fin_c, shift=UP * 0.1), run_time=0.4)
        at(self, "B08", "three", off=-0.4)
        self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.15) for p in pv], lag_ratio=0.3), Create(arc), run_time=1.3)
        self.play(FadeIn(br, shift=UP * 0.1), run_time=0.4)
        at(self, "B08", "delayed", off=-0.3)
        self.play(FadeIn(dl, shift=UP * 0.1), run_time=0.4)
        at(self, "B08", "technical", off=-0.2)
        self.play(FadeIn(ti, shift=UP * 0.1), run_time=0.4)
        fin(self, "B08")


class B09_MemoryFull(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("The technical issues")
        panel = term_panel(12.0, 4.9, "session", fs=16).move_to([0, -0.15, 0])
        warns = VGroup(*[mono("! WARNING: memory full", 26, PALETTE["miss"], weight="BOLD") for _ in range(3)]
                       ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([-3.0, 0.4, 0])
        tw, th = 4.8, 0.42
        lb1 = mono("reading files", 24).move_to([3.1, 1.25, 0])
        lb2 = mono("generating video", 24).move_to([3.1, -0.2, 0])
        tr1 = RoundedRectangle(corner_radius=0.1, width=tw, height=th, fill_color=PALETTE["border"], fill_opacity=1,
                               stroke_width=0).move_to([3.1, 0.7, 0])
        tr2 = RoundedRectangle(corner_radius=0.1, width=tw, height=th, fill_color=PALETTE["border"], fill_opacity=1,
                               stroke_width=0).move_to([3.1, -0.75, 0])
        v1, v2 = ValueTracker(0.001), ValueTracker(0.001)

        def fill_of(vt, tr, col):
            return always_redraw(lambda: Rectangle(width=max(0.001, vt.get_value() * tw), height=th, fill_color=col,
                                                   fill_opacity=1, stroke_width=0).move_to(
                [tr.get_left()[0] + max(0.001, vt.get_value() * tw) / 2, tr.get_center()[1], 0]))
        fl1, fl2 = fill_of(v1, tr1, PALETTE["accent"]), fill_of(v2, tr2, PALETTE["accent"])
        hg = hour_glass(0.55, PALETTE["accent"]).move_to([-4.6, -2.0, 0])
        lg = note("much longer than usual", PALETTE["accent"], w=5.4, fs=24, h=0.7, x=1.2, y=-2.0)

        self.play(FadeIn(k), run_time=0.4)
        self.play(FadeIn(panel), run_time=0.5)
        at(self, "B09", "kept", off=0.0)
        self.play(FadeIn(warns[0], shift=RIGHT * 0.1), run_time=0.4)
        at(self, "B09", "memory", off=-0.2)
        self.play(FadeIn(warns[1], shift=RIGHT * 0.1), run_time=0.4)
        at(self, "B09", "full.", off=0.0)
        self.play(FadeIn(warns[2], shift=RIGHT * 0.1), run_time=0.4)
        at(self, "B09", "Reading", off=-0.2)
        self.play(FadeIn(lb1), FadeIn(tr1), run_time=0.4)
        self.add(fl1)
        self.play(v1.animate.set_value(0.1), run_time=1.0, rate_func=linear)
        at(self, "B09", "generating", off=-0.2)
        self.play(FadeIn(lb2), FadeIn(tr2), run_time=0.4)
        self.add(fl2)
        self.play(v1.animate.set_value(0.2), v2.animate.set_value(0.08), run_time=1.6, rate_func=linear)
        at(self, "B09", "longer", off=-0.3)
        self.play(FadeIn(hg, scale=0.7), FadeIn(lg, shift=UP * 0.1), run_time=0.5)
        rest = DUR["B09"] - 0.06 - self.renderer.time
        if rest > 0.3:
            self.play(v1.animate.set_value(0.36), v2.animate.set_value(0.24), run_time=rest, rate_func=linear)
        fin(self, "B09")


class B10_RetryAllPass(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("Repeating until it passed")
        loop = loop_arrow(1.0, PALETTE["accent"]).move_to([-3.9, 1.6, 0])
        cen = loop.get_arc_center()
        c1 = note("repeat steps", PALETTE["accent"], w=4.2, fs=24, h=0.7, x=-3.9, y=-0.2)
        c2 = note("re-run renders", PALETTE["accent"], w=4.2, fs=24, h=0.7, x=-3.9, y=-1.1)
        c3 = note("re-check both formats", PALETTE["accent"], w=4.2, fs=24, h=0.7, x=-3.9, y=-2.0)
        panel = term_panel(6.6, 4.7, "status", fs=16).move_to([2.7, 0.0, 0])
        labs = ["exact duration", "caption placement", "safe margins", "render", "export"]
        ys = [0.95, 0.2, -0.55, -1.3, -2.05]
        ltx = VGroup(*[mono(t, 22).move_to([-0.2, y, 0], aligned_edge=LEFT) for t, y in zip(labs, ys)])
        hd = VGroup(mono("16:9", 22, PALETTE["accent"], weight="BOLD").move_to([3.6, 1.65, 0]),
                    mono("9:16", 22, PALETTE["blue"], weight="BOLD").move_to([5.2, 1.65, 0]))
        cks = VGroup(*[check_mark(0.75, PALETTE["good"], 6).move_to([x, y, 0]) for y in ys for x in (3.6, 5.2)])
        ap = note("every step: pass", PALETTE["good"], w=4.6, fs=26, h=0.7, x=2.7, y=-2.95)
        loop.add_updater(lambda m, dt: m.rotate(-1.6 * dt, about_point=cen))

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B10", "responded", off=-0.3)
        self.play(FadeIn(loop, scale=0.7), run_time=0.5)
        at(self, "B10", "repeating", off=-0.2)
        self.play(FadeIn(c1, shift=UP * 0.1), run_time=0.4)
        at(self, "B10", "re-running", off=-0.2)
        self.play(FadeIn(c2, shift=UP * 0.1), run_time=0.4)
        at(self, "B10", "re-checking", off=-0.2)
        self.play(FadeIn(c3, shift=UP * 0.1), run_time=0.4)
        at(self, "B10", "until", off=-0.2)
        loop.clear_updaters()
        self.play(FadeIn(panel), FadeIn(ltx), FadeIn(hd), loop.animate.set_color(PALETTE["good"]), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in cks], lag_ratio=0.12), run_time=1.6)
        at(self, "B10", "requirements.", off=0.0)
        self.play(FadeIn(ap, shift=UP * 0.1), run_time=0.5)
        fin(self, "B10")


class B11_Presentations(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("Presentations")
        days = VGroup(*[day_cell(d, n, 1.9, 1.2, PALETTE["dim"]) for d, n in zip(["Mon", "Tue", "Wed", "Thu", "Fri"],
                                                                                ["21", "22", "23", "24", "25"])]
                      ).arrange(RIGHT, buff=0.3).move_to([0, 1.6, 0])
        panel = term_panel(8.6, 1.9, "terminal", fs=14).move_to([0, -0.45, 0])
        cmd = mono("$ presentations --week 21..25", 24)
        res = mono("result: none", 24, PALETTE["dim"], weight="BOLD")
        cmd_res = VGroup(cmd, res).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(panel.get_center() + DOWN * 0.25)
        ch = note("I did not present this week", PALETTE["ink"], w=8.4, fs=32, h=0.95, y=-2.5)

        self.play(FadeIn(k), run_time=0.4)
        at(self, "B11", "presentations:", off=-0.2)
        self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.1) for d in days], lag_ratio=0.2), run_time=1.0)
        at(self, "B11", "I", off=-0.1)
        self.play(FadeIn(panel), run_time=0.4)
        self.play(AddTextLetterByLetter(cmd_res[0], run_time=0.9))
        at(self, "B11", "present", off=-0.1)
        self.play(FadeIn(cmd_res[1], shift=RIGHT * 0.1), run_time=0.4)
        at(self, "B11", "week.", off=-0.1)
        self.play(FadeIn(ch, shift=UP * 0.1), run_time=0.5)
        fin(self, "B11")


class B12_NextWeek(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        k = kick("Looking ahead")
        a = VGroup(card_bg(4.4, 2.0, stroke_color=PALETTE["good"]),
                   VGroup(Text("December 21-25", font_size=28, color=PALETTE["ink"]),
                          check_mark(0.8, PALETTE["good"], 7)).arrange(DOWN, buff=0.25)).move_to([-3.7, 1.0, 0])
        a[1].move_to(a[0].get_center())
        b = VGroup(card_bg(4.4, 2.0, stroke_color=PALETTE["accent"]).set_fill(PALETTE["warm"]),
                   Text("next week", font_size=32, color=PALETTE["accent"], weight="BOLD")).move_to([3.7, 1.0, 0])
        b[1].move_to(b[0].get_center())
        ar = arrow_right(1.6, PALETTE["dim"]).move_to([0, 1.0, 0])
        pl = note("continue my work as a Humanitarians AI fellow", PALETTE["ink"], w=10.4, fs=30, h=1.0, y=-1.5)

        self.play(FadeIn(k), run_time=0.4)
        self.play(FadeIn(a, shift=RIGHT * 0.1), run_time=0.5)
        at(self, "B12", "Next", off=0.0)
        self.play(GrowArrow(ar), FadeIn(b, shift=LEFT * 0.1), run_time=0.6)
        at(self, "B12", "continue", off=-0.3)
        self.play(FadeIn(pl, shift=UP * 0.1), run_time=0.6)
        fin(self, "B12")


class B13_ThanksNote(Scene):
    def construct(self):
        self.camera.background_color = PALETTE["bg"]
        hrt = heart_icon(0.9, PALETTE["accent"]).move_to([0, 1.7, 0])
        t1 = Text("Thank you for watching.", font_size=60, color=PALETTE["ink"], weight="BOLD").move_to([0, 0.2, 0])
        t2 = Text("@HumanitariansAI", font_size=32, color=PALETTE["accent"]).move_to([0, -0.8, 0])
        # last 6 seconds: text only
        p1 = Text("Week of December 21-25, 2026.", font_size=42, color=PALETTE["ink"], weight="BOLD")
        p2 = Text("Evidence:", font_size=34, color=PALETTE["accent"], weight="BOLD")
        p3 = Text("Substack article:", font_size=30, color=PALETTE["ink"])
        u1 = mono("humanitariansai.substack.com/p/ai-and-human-voices-a-balanced-path", 24, PALETTE["blue"])
        p4 = Text("Video links:", font_size=30, color=PALETTE["ink"])
        u2 = mono("drive.google.com/drive/folders/16HKUJU8PpQe-6taElAN23enypGw6MbmN", 24, PALETTE["blue"])
        for u in (u1, u2):
            fit(u, 11.2)
        grp = VGroup(p1, p2, p3, u1, p4, u2).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        grp.set_x(0)
        box = card_bg(12.2, grp.height + 0.9, stroke_color=PALETTE["ink"]).move_to([0, 0, 0])
        grp.move_to(box.get_center())

        self.play(FadeIn(hrt, scale=0.7), FadeIn(t1, shift=UP * 0.1), run_time=0.7)
        at(self, "B13", "watching.", off=0.2)
        self.play(FadeIn(t2), run_time=0.4)
        wait_until(self, DUR["B13"] - 6.0)
        self.play(FadeOut(VGroup(hrt, t1, t2)), run_time=0.4)
        self.play(FadeIn(box), FadeIn(grp), run_time=0.5)
        fin(self, "B13")
