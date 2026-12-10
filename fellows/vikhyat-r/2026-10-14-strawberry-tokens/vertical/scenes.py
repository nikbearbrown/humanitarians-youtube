"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-strawberry-tokens ("Strawberry Has Three R's").

WORD-SYNCED. Every visual event is keyed to the word it illustrates. `Clock`
reads mp3/words.json (written by align.py from the real narration) and holds
each animation until its anchor word is spoken, then pads the scene to the
beat's exact frame-rounded length, so compile.py has nothing to stretch. Every
cue's scheduled time and actual start are written to _sync/<beat>-<w>x<h>.json
so the sync can be checked rather than assumed.

ONE FILE, TWO COMPOSITIONS. PORTRAIT is False here; vertical/scenes.py is this
file with PORTRAIT = True and the 4.5 x 8.0 frame forced. Every scene has an
explicit portrait layout via P(landscape, portrait) — a rewrite, not a crop.

Carried over from the last two reels' gate failures:
  - _title buff 0.65 (0.55 overshoots Gate B's 3.4 safe edge by 0.05)
  - cards OUTLINE ONLY (white fill on cream fails Gate V contrast)
  - content inside x +/-6.3 (portrait +/-1.95, as Gate B measures it), y +/-3.4
  - structure lands in the first half of each beat (Gate V samples at 50%)
  - every scene changes shape, not just text (Gate A)
  - GOLD never used; GHOST only for shapes, never text (Gate W)
  - check and cross marks are drawn as lines, not glyphs
Nothing in this file lives in the toolkit tree; it belongs to the reel.
"""
from manim import *

# ── PORTRAIT FRAME — load-bearing, do not remove ──
config.frame_width = 4.5
config.frame_height = 8.0
import json
import math
import re
from pathlib import Path

PORTRAIT = True
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-strawberry-tokens/vertical")
FPS = 24

# ── Humanitarians palette ────────────────────────────────────────────────────
BG      = ManimColor("#F3EBDD")   # cream ground
INK     = ManimColor("#2F2A26")   # warm ink — body text
TEAL    = ManimColor("#1F4E5F")   # checked / true / works
CRIMSON = ManimColor("#E4572E")   # wrong / no key / fails
SLATE   = ManimColor("#29335C")   # structure
SOFT    = ManimColor("#6E675E")   # secondary text, citations
GHOST   = ManimColor("#B6AE9F")   # dimmed shapes only

XS = 1.95 if PORTRAIT else 6.3    # safe half-width
K = 0.74 if PORTRAIT else 1.0     # text scale


def P(land, port):
    return port if PORTRAIT else land


def _t(text, size=24, color=None, weight=None, lead=0.9):
    kw = {"font_size": size * K, "color": color or INK, "line_spacing": lead}
    if weight:
        kw["weight"] = weight
    return Text(text, **kw)


def _cite(text, size=16):
    return Text(text, font_size=max(size * K, 12.5), color=SOFT, line_spacing=0.85)


def _fit(m, w=None):
    w = w or 2 * XS
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def _title(text, size=32):
    return _fit(_t(text, size=size, weight="BOLD")).to_edge(UP, buff=0.65)


def _card(w, h, stroke=INK, width=1.6):
    return Rectangle(width=w, height=h, color=stroke, stroke_width=width, fill_opacity=0.0)


def _node(label, w, h, stroke=SLATE, size=22):
    box = RoundedRectangle(corner_radius=0.12, width=w, height=h, color=stroke,
                           stroke_width=2.0, fill_opacity=0.0)
    txt = _fit(_t(label, size=size, color=stroke, weight="BOLD"), w - 0.2)
    return VGroup(box, txt.move_to(box.get_center()))


def _arrow(a, b, color=INK, buff=0.15, width=2.0):
    return Arrow(a, b, buff=buff, stroke_width=width, color=color,
                 max_tip_length_to_length_ratio=P(0.18, 0.3))


def _tick(s=0.28, color=TEAL, width=4):
    a = Line(LEFT * s * 0.5 + UP * 0.02, DOWN * s * 0.45 + LEFT * s * 0.05, color=color, stroke_width=width)
    b = Line(DOWN * s * 0.45 + LEFT * s * 0.05, RIGHT * s * 0.6 + UP * s * 0.55, color=color, stroke_width=width)
    return VGroup(a, b)


def _xmark(s=0.26, color=CRIMSON, width=4):
    return VGroup(Line(UL * s * 0.5, DR * s * 0.5, color=color, stroke_width=width),
                  Line(UR * s * 0.5, DL * s * 0.5, color=color, stroke_width=width))


def _bars(n, w, h=0.12, gap=0.16, color=GHOST, widths=None):
    widths = widths or [1.0, 0.8, 0.92, 0.66, 0.85, 0.72][:n]
    g = VGroup(*[Rectangle(width=w * f, height=h, color=color, stroke_width=0,
                           fill_color=color, fill_opacity=1.0) for f in widths])
    g.arrange(DOWN, buff=gap, aligned_edge=LEFT)
    return g


def _person(s=0.3, color=SOFT):
    head = Circle(radius=s * 0.28, color=color, stroke_width=2.4).shift(UP * s * 0.42)
    body = Arc(radius=s * 0.5, start_angle=0, angle=PI, color=color, stroke_width=2.4).shift(DOWN * s * 0.35)
    return VGroup(head, body)


def _loop_arcs(ctr, r, half_m, half_c, color=GHOST):
    """The loop as two arcs that stop at each node's edge (Gate B: no label on a line).

    Landscape nodes sit at 9 and 3 o'clock, so the circle meets them travelling
    vertically and the gap is set by each node's half-HEIGHT; portrait nodes sit
    at 12 and 6, so it is set by half-WIDTH. half_m / half_c are those extents
    for the model node and the checker-side node.
    """
    gm = math.asin(min(0.98, (half_m + 0.1) / r))
    gc = math.asin(min(0.98, (half_c + 0.1) / r))
    span = PI - gm - gc
    if PORTRAIT:
        a1 = Arc(radius=r, start_angle=-PI / 2 + gc, angle=span, arc_center=ctr)
        a2 = Arc(radius=r, start_angle=PI / 2 + gm, angle=span, arc_center=ctr)
    else:
        a1 = Arc(radius=r, start_angle=gc, angle=span, arc_center=ctr)
        a2 = Arc(radius=r, start_angle=PI + gm, angle=span, arc_center=ctr)
    return VGroup(a1, a2).set_stroke(color, 3.0)


def _loop_paths(ctr, r, half_m, half_c):
    """Motion paths along the drawn arcs, gap edge to gap edge — so a travelling
    dot never parks on a node's label (it did: 'MO●DEL', and Gate B caught it).
    Returns (go: model -> checker, back: checker -> model), both clockwise."""
    gm = math.asin(min(0.98, (half_m + 0.1) / r))
    gc = math.asin(min(0.98, (half_c + 0.1) / r))
    span = PI - gm - gc
    if PORTRAIT:   # model at 12 o'clock, checker at 6: down the right, up the left
        go = Arc(radius=r, start_angle=PI / 2 - gm, angle=-span, arc_center=ctr)
        back = Arc(radius=r, start_angle=-PI / 2 - gc, angle=-span, arc_center=ctr)
    else:          # model at 9, checker at 3: over the top, under the bottom
        go = Arc(radius=r, start_angle=PI - gm, angle=-span, arc_center=ctr)
        back = Arc(radius=r, start_angle=-gc, angle=-span, arc_center=ctr)
    return go, back


# ── the word clock ───────────────────────────────────────────────────────────
def _norm(w):
    return re.sub(r"[^a-z0-9]", "", str(w).lower())


def _q(x):
    return max(1, round(x * FPS)) / FPS


def _load(bid):
    here = Path(__file__).resolve().parent
    for base in (Path.cwd(), here, REEL):
        sheet = base / "beat_sheet.json"
        if not sheet.is_file():
            continue
        beats = {b["beat_id"]: b for b in json.loads(sheet.read_text(encoding="utf-8"))["beats"]}
        beat = beats.get(bid) or {}
        dur = beat.get("render_duration_s") or beat.get("actual_duration_s") or beat.get("estimated_duration_s")
        words = None
        for wj in (base / "mp3" / "words.json", base.parent / "mp3" / "words.json"):
            if wj.is_file():
                words = json.loads(wj.read_text(encoding="utf-8"))["beats"].get(bid)
                if words:
                    break
        return words, (math.ceil(float(dur) * FPS - 1e-8) / FPS if dur else None), base
    return None, None, None


class Clock:
    """Holds each animation until its anchor word, then pads to the beat length."""

    def __init__(self, scene, bid):
        self.s, self.bid = scene, bid
        self.words, self.dur, self.base = _load(bid)
        self.toks = [_norm(w["text"]) for w in (self.words or [])]
        self.log = []

    def now(self):
        return float(getattr(getattr(self.s, "renderer", None), "time", 0.0) or 0.0)

    def at(self, phrase):
        want = [t for t in (_norm(x) for x in phrase.split()) if t]
        if not self.toks:
            return None
        for i in range(len(self.toks) - len(want) + 1):
            if self.toks[i:i + len(want)] == want:
                return self.words[i]["startFrame"] / FPS
        raise KeyError(f"{self.bid}: anchor '{phrase}' is not in the narration")

    def cue(self, phrase, *anims, rt=0.6, until=None, add=()):
        t = self.at(phrase)
        if t is not None:
            gap = t - self.now()
            if gap >= 0.5 / FPS:
                self.s.wait(_q(gap))
            if until:
                rt = max(3 / FPS, min(rt, self.at(until) - t - 1 / FPS))
        if add:   # objects that must not exist on screen before their word (e.g. a label riding a moving dot)
            self.s.add(*add)
        start = self.now()
        self.s.play(*anims, run_time=_q(rt))
        self.log.append({"anchor": phrase, "word_s": None if t is None else round(t, 3),
                         "start_s": round(start, 3),
                         "lag_s": None if t is None else round(start - t, 3)})

    def hold(self, *anims, rt=0.6):
        """Un-anchored motion (before the first word, or silent beats)."""
        self.s.play(*anims, run_time=_q(rt))

    def finish(self):
        if self.dur:
            rest = self.dur - self.now()
            if rest >= 0.5 / FPS:
                self.s.wait(_q(rest))
        if type(getattr(self.s, "renderer", None)).__name__ == "_Renderer" or not self.base:
            return   # Gate A's stub, or no reel on this machine: log nothing
        out = self.base / "_sync"
        try:
            out.mkdir(exist_ok=True)
            (out / f"{self.bid}-{config.pixel_width}x{config.pixel_height}.json").write_text(
                json.dumps({"beat": self.bid, "target_s": self.dur, "end_s": round(self.now(), 3),
                            "cues": self.log}, indent=1), encoding="utf-8")
        except OSError:
            pass

# ── shared shapes for reels 5-6 (shapes only; labels are separate Text) ─────────
def _wave(w, h, n=40, color=SLATE, seed=3, gaps=()):
    """A waveform drawn as bars, centred on the origin. gaps: (start, end) fractions left silent."""
    import random
    rnd = random.Random(seed)
    bw = w / n
    bars = VGroup()
    for i in range(n):
        f = (i + 0.5) / n
        if any(a <= f < b for a, b in gaps):
            continue
        hh = h * (0.25 + 0.75 * rnd.random())
        bars.add(Rectangle(width=bw * 0.6, height=hh, stroke_width=0, fill_color=color, fill_opacity=1.0)
                 .move_to([-w / 2 + (i + 0.5) * bw, 0, 0]))
    return bars


def _bar(x0, y, w, h, color):
    """A filled bar whose LEFT edge sits at x0."""
    return Rectangle(width=max(w, 0.01), height=h, stroke_width=0, fill_color=color,
                     fill_opacity=1.0).move_to([x0 + max(w, 0.01) / 2, y, 0])


def _axis(x0, x1, y, marks, color=SOFT):
    """A horizontal axis with tick marks; marks = [(x, label)]."""
    g = VGroup(Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=1.8))
    for x, lab in marks:
        g.add(Line([x, y - 0.07, 0], [x, y + 0.07, 0], color=color, stroke_width=1.8))
        if lab:
            g.add(_cite(lab).move_to([x, y - 0.28, 0]))
    return g


def _eye(s, color=INK):
    return VGroup(Ellipse(width=s, height=s * 0.5, color=color, stroke_width=2.4),
                  Circle(radius=s * 0.13, color=color, stroke_width=0, fill_color=color, fill_opacity=1.0))


def _magnifier(s, color=SLATE):
    ring = Circle(radius=s * 0.35, color=color, stroke_width=3)
    handle = Line([s * 0.25, -s * 0.25, 0], [s * 0.55, -s * 0.55, 0], color=color, stroke_width=5)
    return VGroup(ring, handle)


def _page(w, h, color=INK):
    card = _card(w, h, stroke=color, width=1.5)
    lines = _bars(4, w * 0.7, h=0.07, gap=h * 0.12, color=GHOST).move_to(card.get_center())
    return VGroup(card, lines)


def _stopwatch(r, color=INK):
    face = Circle(radius=r, color=color, stroke_width=2.4)
    knob = Rectangle(width=r * 0.35, height=r * 0.22, color=color, stroke_width=2.0).next_to(face, UP, buff=0.02)
    hand = Line(ORIGIN, UP * r * 0.75, color=CRIMSON, stroke_width=3)
    return VGroup(face, knob, hand)


def _clockface(r, color=TEAL):
    face = Circle(radius=r, color=color, stroke_width=2.6)
    h1 = Line(ORIGIN, UP * r * 0.6, color=color, stroke_width=3)
    h2 = Line(ORIGIN, RIGHT * r * 0.45, color=color, stroke_width=3)
    return VGroup(face, h1, h2)


def _outro(c, title_lines, subtitle):
    ax_, ay_ = XS - 0.15, 3.28
    anchors = VGroup(*[Dot(point=[sx * ax_, sy * ay_, 0], radius=0.022, color=GHOST)
                       for sx in (-1, 1) for sy in (-1, 1)])
    eyebrow = _t("HUMANITARIANS AI", size=19, color=TEAL, weight="BOLD").move_to(UP * P(2.35, 2.35))
    c.hold(FadeIn(anchors), FadeIn(eyebrow), rt=0.6)
    size = P(44, 36)
    lines = [_t(s, size=size, weight="BOLD") for s in title_lines]
    dot = _t(".", size=size, color=CRIMSON, weight="BOLD")
    dot.next_to(lines[-1], RIGHT, buff=0.04).align_to(lines[-1], DOWN)
    head = VGroup(*lines[:-1], VGroup(lines[-1], dot)).arrange(DOWN, buff=0.2).move_to(UP * P(1.0, 1.15))
    sub = _fit(_cite(subtitle, size=20), 2 * XS - 0.2)
    sub.next_to(head, DOWN, buff=0.35)
    c.hold(FadeIn(head, shift=UP * 0.25), FadeIn(sub), rt=1.0)
    rule = Line(LEFT * P(1.6, 1.1), RIGHT * P(1.6, 1.1), stroke_width=2.6, color=CRIMSON).move_to(DOWN * P(0.75, 0.6))
    handle = _t("@HumanitariansAI", size=32, color=INK).move_to(DOWN * P(1.7, 1.45))
    disc = _cite("Narration: AI voice (Kokoro am_onyx)").move_to(DOWN * P(2.7, 2.45))
    c.hold(Create(rule), rt=0.6)
    c.hold(FadeIn(handle), FadeIn(disc), rt=0.7)
    c.finish()

def _pipeline(labels, w, h, gap, vertical, strokes=None):
    """Boxes in a row (or column) with arrows between edges, never across labels."""
    strokes = strokes or [SLATE] * len(labels)
    boxes = VGroup(*[_node(l, w, h, stroke=s, size=20) for l, s in zip(labels, strokes)])
    boxes.arrange(DOWN if vertical else RIGHT, buff=gap)
    arrows = VGroup(*[_arrow(boxes[i].get_bottom() if vertical else boxes[i].get_right(),
                             boxes[i + 1].get_top() if vertical else boxes[i + 1].get_left(), buff=0.06)
                      for i in range(len(labels) - 1)])
    return boxes, arrows



def _fit(m, w=None):   # this reel: default leaves a margin inside the safe width
    w = w or 2 * XS - 0.2
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


# ── shared for this reel: token chips. Every piece and ID on screen is real tiktoken output. ─────
SRC_O200 = "tokens and IDs: o200k_base (GPT-4o), via tiktoken"


def _chip(text, color=SLATE, size=24, h=None, pad=0.16, minw=0.42):
    h = h or P(0.62, 0.5)
    t = _t(text, size=size, color=color, weight="BOLD")
    w = max(t.width + 2 * pad, minw)
    box = RoundedRectangle(corner_radius=0.1, width=w, height=h, color=color, stroke_width=2.0, fill_opacity=0.0)
    return VGroup(box, t.move_to(box))


def _chiprow(texts, per_row=None, buff=0.1, vbuff=0.3, **kw):
    chips = [_chip(s, **kw) for s in texts]
    per_row = per_row or len(chips)
    rows = VGroup(*[VGroup(*chips[i:i + per_row]).arrange(RIGHT, buff=buff) for i in range(0, len(chips), per_row)])
    rows.arrange(DOWN, buff=vbuff)
    return VGroup(*chips), rows


def _ids(chips, ids, color=SLATE, size=17):
    return VGroup(*[_t(str(i), size=size, color=color).next_to(ch, DOWN, buff=0.1) for ch, i in zip(chips, ids)])


def _letterboxes(n, s, color=GHOST, dashed=True):
    boxes = VGroup(*[Square(side_length=s, color=color, stroke_width=1.8) for _ in range(n)]).arrange(RIGHT, buff=0.05)
    if dashed:
        boxes = VGroup(*[DashedVMobject(b, num_dashes=10).set_stroke(color, 1.8) for b in boxes])
    return boxes


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — not letters: text → pieces (tokens) → numbers.
# ─────────────────────────────────────────────────────────────────────────────
class B01_NotLetters(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("What the model receives")
        toks = [("Models", 15999), ("read", 1729), ("tokens", 20290), (",", 11), ("not", 625), ("letters", 18151), (".", 13)]
        sent = _fit(_t("Models read tokens, not letters.", size=32, color=INK))
        chips, rows = _chiprow([t for t, _ in toks], per_row=P(7, 4), buff=P(0.16, 0.1), vbuff=0.62, size=P(24, 19))
        ids = _ids(chips, [i for _, i in toks], size=18)
        if PORTRAIT:
            sent.move_to(UP * 2.0)
            rows.move_to(DOWN * 0.15)
            ids = _ids(chips, [i for _, i in toks], size=18)
            names = VGroup(_cite("text").next_to(sent, UP, buff=0.12).align_to(sent, LEFT),
                           _cite("tokens, each with its number").next_to(rows, UP, buff=0.22).align_to(rows, LEFT))
            ax = names[1].get_center()[0]
            a1 = _arrow([ax, sent.get_bottom()[1] - 0.04, 0], [ax, names[1].get_top()[1] + 0.04, 0], buff=0.0)
            a2 = VGroup()
        else:
            ys = [1.45, 0.05, -1.25]
            sent.move_to([-4.9 + sent.width / 2, ys[0], 0])
            rows.move_to([0.35, ys[1], 0])
            for t in ids:
                t.set_y(ys[2])
            names = VGroup(*[_cite(n).move_to([-5.75, y, 0]) for n, y in zip(("text", "tokens", "numbers"), ys)])
            a1 = _arrow([-5.75, ys[0] - 0.22, 0], [-5.75, ys[1] + 0.22, 0], buff=0.0)
            a2 = _arrow([-5.75, ys[1] - 0.22, 0], [-5.75, ys[2] + 0.22, 0], buff=0.0)
        src = _cite(SRC_O200).to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("A language model", Write(title), FadeIn(sent), FadeIn(names[0]), FadeIn(src), rt=0.8)

        pieces = VGroup(*[ch[1] for ch in chips])
        c.cue("cuts the text", TransformFromCopy(sent, pieces), GrowArrow(a1), FadeIn(names[1]), rt=0.8)
        c.cue("called tokens", LaggedStart(*[Create(ch[0]) for ch in chips], lag_ratio=0.1), rt=0.8)
        rest = [FadeIn(names[2]), GrowArrow(a2)] if not PORTRAIT else []
        c.cue("for a number", LaggedStart(*[FadeIn(t, shift=DOWN * 0.1) for t in ids], lag_ratio=0.08), *rest, rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — the question: 31 characters → 8 tokens.
# ─────────────────────────────────────────────────────────────────────────────
Q = "How many r's are in strawberry?"
QTOKS = [("How", 5299), ("many", 1991), ("r", 428), ("'s", 885), ("are", 553), ("in", 306), ("strawberry", 101830), ("?", 30)]


class B02_Question(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("Your question, as the model gets it")
        q = _fit(_t(Q, size=34, color=INK, weight="BOLD"), 2 * XS - 0.2).move_to(P(UP * 1.95, UP * 2.45))
        src = _cite(SRC_O200).to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("Take the question", Write(title), FadeIn(q), FadeIn(src), rt=0.8)

        s = P(0.355, 0.44)
        cells = VGroup()
        for ch in Q:
            sq = Square(side_length=s, color=GHOST, stroke_width=1.5)
            cells.add(VGroup(sq, _t(ch, size=17, color=INK).move_to(sq)) if ch != " " else VGroup(sq))
        if PORTRAIT:
            cells.arrange_in_grid(rows=4, cols=8, buff=0.03).move_to(UP * 1.15)
        else:
            cells.arrange(RIGHT, buff=0.02).move_to(UP * 0.8)
        cl = _t("31 characters", size=20, color=SOFT, weight="BOLD").next_to(cells, DOWN, buff=0.15)
        c.cue("thirty-one characters", LaggedStart(*[FadeIn(x) for x in cells], lag_ratio=0.02), FadeIn(cl), rt=1.0)

        chips, rows = _chiprow([t for t, _ in QTOKS], per_row=P(8, 4), buff=0.12, vbuff=0.18, size=24)
        rows.next_to(cl, DOWN, buff=P(0.45, 0.4))
        tl = _t("8 tokens", size=24, color=TEAL, weight="BOLD").next_to(rows, DOWN, buff=0.18)
        c.cue("eight tokens", LaggedStart(*[GrowFromCenter(x) for x in chips], lag_ratio=0.08), FadeIn(tl), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — one token: " strawberry" is one piece, ID 101830; no letters inside.
# ─────────────────────────────────────────────────────────────────────────────
class B03_OneToken(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("One word, one token")
        chips, rows = _chiprow([t for t, _ in QTOKS], per_row=P(8, 4), buff=0.12, vbuff=0.18, size=22)
        rows.move_to(P(UP * 1.75, UP * 2.0))
        src = _cite(SRC_O200).to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("Now look at", Write(title), FadeIn(rows), chips[6][0].animate.set_stroke(TEAL, 3),
              chips[6][1].animate.set_color(TEAL), FadeIn(src), rt=0.8)

        big = _chip("strawberry", color=TEAL, size=44, h=P(1.05, 0.85), pad=0.35).move_to(P(UP * 0.25, UP * 0.45))
        bl = _cite("one token, space included").next_to(big, DOWN, buff=0.12)
        c.cue("single token", TransformFromCopy(chips[6], big), FadeIn(bl), rt=0.8)

        num = _t("101830", size=52, color=SLATE, weight="BOLD").next_to(bl, DOWN, buff=P(0.3, 0.35))
        nl = _cite("what the model actually receives").next_to(num, DOWN, buff=0.1)
        c.cue("one number", FadeIn(num, scale=1.3), FadeIn(nl), rt=0.6)

        boxes = _letterboxes(10, P(0.36, 0.3)).next_to(nl, DOWN, buff=P(0.3, 0.35))
        xm = _xmark(P(0.32, 0.26)).next_to(boxes, RIGHT, buff=0.2)
        if PORTRAIT:
            xm.next_to(boxes, DOWN, buff=0.12).align_to(boxes, LEFT)
        lb = _cite("no letters").next_to(xm, RIGHT, buff=0.1)
        c.cue("no letters inside", Create(boxes), Create(xm), FadeIn(lb), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — where the pieces come from: common words whole, rare words in fragments.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Pieces(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("Where the pieces come from")
        block = _bars(P(6, 5), P(4.2, 3.2), h=0.1, gap=P(0.28, 0.14), color=GHOST, widths=[1.0, 0.9, 0.97, 0.8, 0.93, 0.6][:P(6, 5)])
        block.move_to(P([-3.75, 0.1, 0], [0, 1.75, 0]))
        frame = _card(block.width + 0.5, block.height + 0.5, stroke=SOFT, width=1.4).move_to(block)
        bl = _cite("huge amounts of text").next_to(frame, DOWN, buff=0.1)
        src = _cite("byte pair encoding · Sennrich et al., 2016 · IDs: o200k_base").to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("The pieces are", Write(title), Create(frame), FadeIn(block), FadeIn(bl), FadeIn(src), rt=0.8)

        rx = P(2.6, 0)
        the = _chip("the", color=TEAL, size=30).move_to([rx, P(1.2, 0.15), 0])
        tid = _t("290", size=19, color=SLATE).next_to(the, DOWN, buff=0.1)
        tl = _cite("a common word: one token").next_to(tid, DOWN, buff=0.1)
        c.cue("Common words", GrowFromCenter(the), FadeIn(tid), FadeIn(tl), rt=0.6)

        word = _t("tokenization", size=34, color=INK, weight="BOLD").move_to([rx, P(-0.75, -1.4), 0])
        c.cue("built from fragments", FadeIn(word), rt=0.5)

        parts = VGroup(_chip("token", size=30), _chip("ization", size=30)).arrange(RIGHT, buff=0.14).move_to(word)
        pid = _ids(parts, [10346, 2860], size=19)
        pl = _cite("a rarer word: two pieces").next_to(pid, DOWN, buff=0.1)
        c.cue("plus ization", ReplacementTransform(word, parts), FadeIn(pid), FadeIn(pl), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — same word, different cuts: st·raw·berry (o200k), str·aw·berry (cl100k); never letters.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Cuts(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Same word, different cuts")
        word = _t("strawberry", size=42, color=INK, weight="BOLD").move_to(P(UP * 1.85, UP * 2.3))
        ys = P([0.55, -0.6, -1.75], [1.05, -0.35, -1.75])
        names = ["GPT-4o's tokenizer", "older tokenizer (GPT-4)", "letter by letter"]
        labs = VGroup(*[_cite(n) for n in names])
        for lb, y in zip(labs, ys):
            if PORTRAIT:
                lb.move_to([-1.85 + lb.width / 2, y + 0.48, 0])
            else:
                lb.move_to([-3.2 - lb.width / 2, y, 0])
        src = _cite("no leading space · o200k_base and cl100k_base, via tiktoken").to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("Even one word", Write(title), FadeIn(word), FadeIn(labs), FadeIn(src), rt=0.8)

        x0 = P(-2.8, -1.95)
        r1, _ = _chiprow(["st", "raw", "berry"], buff=0.12, size=28)
        r1.arrange(RIGHT, buff=0.12).move_to([x0 + r1.width / 2, ys[0], 0])
        c.cue("no space", LaggedStart(*[GrowFromCenter(x) for x in r1], lag_ratio=0.2), rt=0.7)

        r2, _ = _chiprow(["str", "aw", "berry"], buff=0.12, size=28)
        r2.arrange(RIGHT, buff=0.12).move_to([x0 + r2.width / 2, ys[1], 0])
        c.cue("older tokenizer", LaggedStart(*[GrowFromCenter(x) for x in r2], lag_ratio=0.2), rt=0.7)

        s = P(0.48, 0.3)
        lets = VGroup()
        for ch in "strawberry":
            sq = DashedVMobject(Square(side_length=s), num_dashes=10).set_stroke(GHOST, 1.8)
            lets.add(VGroup(sq, _t(ch, size=P(20, 19), color=SOFT).move_to(sq)))
        lets.arrange(RIGHT, buff=0.04).move_to([x0 + lets.width / 2 + 0.02, ys[2], 0])
        xm = _xmark(P(0.34, 0.24)).next_to(lets, RIGHT, buff=0.2)
        nv = _t("never", size=22, color=CRIMSON, weight="BOLD").next_to(xm, RIGHT, buff=0.12)
        if PORTRAIT:
            xm.next_to(lets, DOWN, buff=0.15).align_to(lets, LEFT); nv.next_to(xm, RIGHT, buff=0.12)
        c.cue("into letters", Create(lets), Create(xm), FadeIn(nv), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — counting from memory: the model must recall how each piece is spelled.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Memory(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("Counting from memory")
        chips, rows = _chiprow(["st", "raw", "berry"], buff=0.14, size=30)
        rows.move_to(P([-2.6, 1.45, 0], [0, 2.25, 0]))
        ask = _t("how many r?", size=30, color=INK, weight="BOLD")
        ask.next_to(rows, RIGHT, buff=1.6) if not PORTRAIT else ask.next_to(rows, DOWN, buff=0.3)
        src = _cite("the model never sees the letters; it has to know them").to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("So to count", Write(title), FadeIn(rows), FadeIn(ask), FadeIn(src), rt=0.8)

        card = _card(P(8.4, 3.7), P(2.3, 2.4), stroke=SLATE, width=2.0).move_to(P([-0.9, -1.0, 0], [0, -0.6, 0]))
        lines = VGroup(*[_t(s, size=P(28, 24), color=INK) for s in ("st  →  s · t", "raw  →  r · a · w", "berry  →  b · e · r · r · y")])
        lines.arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to(card)
        _fit(lines, card.width - 0.4)
        cl = _cite("spellings it has to recall from training").next_to(card, UP, buff=0.1).align_to(card, LEFT)
        c.cue("rely on what", Create(card), FadeIn(lines), FadeIn(cl), rt=0.8)

        qm = _t("?", size=80, color=CRIMSON, weight="BOLD")
        qm.next_to(card, RIGHT, buff=0.6) if not PORTRAIT else qm.next_to(card, DOWN, buff=0.15)
        if PORTRAIT:
            qm.scale(0.7)
        c.cue("can be shaky", FadeIn(qm, scale=1.5), card.animate.set_stroke(CRIMSON, 2.4), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — spell it out: s t r a w b e r r y → 10 tokens, 3 are r.
# ─────────────────────────────────────────────────────────────────────────────
class B07_SpellOut(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("Spell it out")
        sp = _t("s t r a w b e r r y", size=40, color=INK, weight="BOLD").move_to(P(UP * 1.8, UP * 2.35))
        src = _cite(P(SRC_O200 + " · each spaced letter is one token", SRC_O200 + "\neach spaced letter is one token")).to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("Spell the word", Write(title), FadeIn(sp), FadeIn(src), rt=0.8)

        chips, rows = _chiprow(list("strawberry"), per_row=P(10, 5), buff=P(0.16, 0.14), vbuff=0.7, size=30,
                               h=P(0.78, 0.6), minw=P(0.7, 0.56))
        rows.move_to(P(UP * 0.35, UP * 0.65))
        c.cue("its own token", LaggedStart(*[GrowFromCenter(x) for x in chips], lag_ratio=0.06), rt=0.8)

        rs = [2, 7, 8]
        nums = VGroup(*[_t(str(k + 1), size=20, color=TEAL, weight="BOLD").next_to(chips[i], DOWN, buff=0.1)
                        for k, i in enumerate(rs)])
        c.cue("three of them", *[chips[i][0].animate.set_stroke(TEAL, 3.2) for i in rs],
              *[chips[i][1].animate.set_color(TEAL) for i in rs], LaggedStart(*[FadeIn(n) for n in nums], lag_ratio=0.25),
              rt=0.8)

        tk = _tick(0.5)
        three = _t("3 r's", size=40, color=TEAL, weight="BOLD")
        res = VGroup(tk, three).arrange(RIGHT, buff=0.25).move_to(P(DOWN * 1.6, DOWN * 1.65))
        c.cue("something to count", Create(tk), FadeIn(three), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — numbers: 12345678 → 123·456·78; with commas → 12·,·345·,·678.
# ─────────────────────────────────────────────────────────────────────────────
class B08_Numbers(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Numbers, too")
        num = _t("12345678", size=46, color=INK, weight="BOLD").move_to(P(UP * 1.85, UP * 2.3))
        ys = P([0.45, -0.85], [0.95, -0.55])
        labs = VGroup(_cite("as typed"), _cite("with commas"))
        for lb, y in zip(labs, ys):
            lb.move_to([-3.0 - lb.width / 2, y, 0]) if not PORTRAIT else lb.move_to([-1.85 + lb.width / 2, y + 0.5, 0])
        src = _cite("Singh & Strouse, 2024 · splits: o200k_base and cl100k_base agree").to_edge(DOWN, buff=P(0.65, 0.65))
        _fit(src)
        c.cue("Numbers get chopped", Write(title), FadeIn(num), FadeIn(labs), FadeIn(src), rt=0.8)

        x0 = P(-2.6, -1.95)
        r1, _ = _chiprow(["123", "456", "78"], size=30)
        r1.arrange(RIGHT, buff=0.14).move_to([x0 + r1.width / 2, ys[0], 0])
        n1 = _cite("from the left, up to 3 digits").next_to(r1, RIGHT, buff=0.3)
        if PORTRAIT:
            n1.next_to(r1, DOWN, buff=0.1).align_to(r1, LEFT)
        c.cue("three digits", TransformFromCopy(num, r1), FadeIn(n1), rt=0.8)

        r2, _ = _chiprow(["12", ",", "345", ",", "678"], size=30)
        r2.arrange(RIGHT, buff=0.12).move_to([x0 + r2.width / 2, ys[1], 0])
        n2 = _cite("chunks line up with thousands").next_to(r2, RIGHT, buff=0.3)
        if PORTRAIT:
            n2.next_to(r2, DOWN, buff=0.1).align_to(r2, LEFT)
        c.cue("adding commas", LaggedStart(*[GrowFromCenter(x) for x in r2], lag_ratio=0.12), FadeIn(n2), rt=0.8)

        tk = _tick(0.4)
        better = _t("commas: much better arithmetic", size=26, color=TEAL, weight="BOLD")
        res = VGroup(tk, better).arrange(RIGHT, buff=0.2)
        _fit(res).move_to(P(DOWN * 2.15, DOWN * 2.15))
        c.cue("much better", Create(tk), FadeIn(better), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — languages: one question, 8 / 28 / 53 tokens (cl100k) → 8 / 9 / 11 (o200k).
# ─────────────────────────────────────────────────────────────────────────────
LANGS = [("English", 8, 8), ("Hindi", 28, 9), ("Telugu", 53, 11)]


class B09_Languages(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("Not equal across languages")
        x0, x1 = P(-2.6, -1.9), P(5.0, 1.3)
        unit = (x1 - x0) / 53
        ys = P([0.95, -0.35, -1.65], [1.25, -0.05, -1.35])
        bh, off = P(0.3, 0.24), P(0.2, 0.15)
        labs = VGroup()
        for (name, *_), y in zip(LANGS, ys):
            lb = _t(name, size=24, color=INK, weight="BOLD")
            lb.move_to([x0 - 0.3 - lb.width / 2, y, 0]) if not PORTRAIT else lb.move_to([x0 + lb.width / 2, y + 0.5, 0])
            labs.add(lb)
        sw1 = Rectangle(width=0.4, height=0.2, stroke_width=0, fill_color=SOFT, fill_opacity=1.0)
        sw2 = sw1.copy().set_fill(TEAL)
        leg = VGroup(VGroup(sw1, _cite("older tokenizer (GPT-4)")).arrange(RIGHT, buff=0.1),
                     VGroup(sw2, _cite("newer (GPT-4o)")).arrange(RIGHT, buff=0.1))
        (leg.arrange(RIGHT, buff=0.6) if not PORTRAIT else leg.arrange(DOWN, buff=0.12, aligned_edge=LEFT)).move_to(P(UP * 2.2, UP * 2.45))
        q = _cite("same question: “How many letters are in this word?”").to_edge(DOWN, buff=P(1, 1.15))
        _fit(q)
        c.cue("Tokens aren't shared", Write(title), FadeIn(labs), FadeIn(leg), FadeIn(q), rt=0.8)

        def bar(i, n, color, dy):
            b = _bar(x0, ys[i] + dy, unit * n, bh, color)
            v = _t(str(n), size=20, color=color, weight="BOLD").next_to(b, RIGHT, buff=0.1)
            return b, v

        ob = [bar(i, o, SOFT, off) for i, (_, o, _) in enumerate(LANGS)]
        c.cue("eight tokens in", GrowFromEdge(ob[0][0], LEFT), FadeIn(ob[0][1]), rt=0.5)
        c.cue("fifty-three in", GrowFromEdge(ob[1][0], LEFT), FadeIn(ob[1][1]), GrowFromEdge(ob[2][0], LEFT),
              FadeIn(ob[2][1]), rt=0.9)

        nb = [bar(i, n, TEAL, -off) for i, (_, _, n) in enumerate(LANGS)]
        voc = _cite("vocabulary: about 100,000 → 200,000 tokens").next_to(q, UP, buff=0.12)
        _fit(voc)
        c.cue("twice the vocabulary", *[GrowFromEdge(b, LEFT) for b, _ in nb], *[FadeIn(v) for _, v in nb], FadeIn(voc),
              rt=0.9)

        foot = _cite(P("more tokens: higher cost, slower, less fits · up to 15× between languages, Petrov et al., 2023",
                       "more tokens: higher cost, slower, less fits\nup to 15× between languages · Petrov et al., 2023"))
        _fit(foot).next_to(q, DOWN, buff=0.12)
        c.cue("higher cost", FadeIn(foot), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — takeaway: the letters were never there; spelling it out puts them in.
# ─────────────────────────────────────────────────────────────────────────────
class B10_Takeaway(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("Spell it out first")
        tok = _chip("strawberry", color=SLATE, size=36, h=P(0.9, 0.7), pad=0.3).move_to(P([-3.3, 1.2, 0], [0, 2.2, 0]))
        tl = _cite("one token").next_to(tok, DOWN, buff=0.1)
        hid = _letterboxes(10, P(0.38, 0.3)).next_to(tl, DOWN, buff=P(0.3, 0.25))
        hl = _cite("letters: never seen").next_to(hid, DOWN, buff=0.1)
        chips, rows = _chiprow(list("strawberry"), per_row=5, buff=0.12, vbuff=0.25, size=26, h=P(0.62, 0.52),
                               minw=P(0.58, 0.5))
        rows.move_to(P([3.0, 0.15, 0], [0, -1.35, 0]))
        slots = VGroup(*[DashedVMobject(ch[0].copy(), num_dashes=12).set_stroke(GHOST, 1.6) for ch in chips])
        for i in (2, 7, 8):
            chips[i][0].set_stroke(TEAL, 3); chips[i][1].set_color(TEAL)
        sl = _cite("what it needs: the letters").next_to(rows, UP, buff=0.15)
        src = _cite("a workaround, not a guarantee").to_edge(DOWN, buff=P(0.65, 0.65))
        c.cue("So when an", Write(title), GrowFromCenter(tok), FadeIn(tl), Create(slots), FadeIn(sl), FadeIn(src), rt=0.8)

        c.cue("never have seen", Create(hid), FadeIn(hl), rt=0.6)

        if PORTRAIT:
            arr = _arrow(hl.get_bottom(), sl.get_top(), buff=0.1)
        else:
            arr = _arrow([hid.get_right()[0] + 0.15, rows.get_y(), 0], rows.get_left(), buff=0.15)
        rl = _cite("spelled out: 10 tokens").next_to(rows, DOWN, buff=0.12)
        c.cue("spell the word out first", GrowArrow(arr), LaggedStart(*[GrowFromCenter(x) for x in chips], lag_ratio=0.05),
              FadeOut(slots), FadeIn(rl), rt=0.9)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["Strawberry Has Three R's"], ["Strawberry Has", "Three R's"]),
               "why AI reads tokens, not letters")
