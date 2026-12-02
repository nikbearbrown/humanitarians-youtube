"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-voice-assistant ("Two Hundred Milliseconds").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-voice-assistant/vertical")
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


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — the human bar: across 10 languages, turns overlap rarely and the gap is short.
# ─────────────────────────────────────────────────────────────────────────────
class B01_HumanGap(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("The human bar")
        L, R, y = -P(5.4, 1.95), P(5.4, 1.95), P(1.55, 2.05)
        gx0, gx1 = P(-0.35, -0.15), P(0.35, 0.15)
        a = _bar(L, y, gx0 - L, P(0.34, 0.26), SLATE)
        b = _bar(gx1, y, R - gx1, P(0.34, 0.26), TEAL)
        al = _t("A", size=20, color=BG, weight="BOLD").move_to(a)
        bl = _t("B", size=20, color=BG, weight="BOLD").move_to(b)
        c.cue("In ordinary conversation", Write(title), FadeIn(a), FadeIn(b), FadeIn(al), FadeIn(bl), rt=0.8)

        rows = VGroup()
        top = P(0.75, 1.2)
        import random
        rnd = random.Random(5)
        for k in range(10):
            yy = top - k * P(0.28, 0.27)
            g = rnd.uniform(0.05, 0.25) * P(1.0, 0.45)
            mid = rnd.uniform(-0.6, 0.6) * P(1.0, 0.35)
            rows.add(VGroup(_bar(L + P(1.3, 0.0), yy, mid - g / 2 - (L + P(1.3, 0.0)), 0.12, GHOST),
                            _bar(mid + g / 2, yy, R - (mid + g / 2), 0.12, GHOST)))
        rl = _cite("10 languages").next_to(rows, LEFT, buff=0.15) if not PORTRAIT else _cite("10 languages").next_to(rows, UP, buff=0.1)
        if not PORTRAIT:
            rl.move_to([L + 0.55, rows.get_center()[1], 0])
        else:
            rl.next_to(rows, DOWN, buff=0.1)
        c.cue("ten languages", LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.08), FadeIn(rl), rt=1.0)

        oy = P(-2.25, -2.15)
        o1 = _bar(L + P(1.3, 0.2), oy, P(4.2, 2.0), 0.2, SLATE)
        o2 = _bar(L + P(4.3, 1.4), oy - 0.12, P(4.0, 1.8), 0.2, TEAL)
        ox = _xmark(0.3).move_to([L + P(4.95, 1.9), oy + 0.45, 0])
        olab = _cite("talking over each other — avoided").next_to(VGroup(o1, o2), DOWN, buff=0.12)
        c.cue("talking over", FadeIn(o1), FadeIn(o2), Create(ox), FadeIn(olab), rt=0.7)

        br = Brace(Line([gx0, y, 0], [gx1, y, 0]), UP, buff=0.22, color=CRIMSON)
        bt = _t("≈ 200 ms", size=24, color=CRIMSON, weight="BOLD").next_to(br, UP, buff=0.06)
        bt2 = _cite("most common gap").next_to(bt, RIGHT if not PORTRAIT else LEFT, buff=0.15)
        if PORTRAIT:
            _fit(bt2, 1.2).next_to(bt, RIGHT, buff=0.1)
        c.cue("a fifth of a second", FadeIn(br), FadeIn(bt), FadeIn(bt2), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — the classic pipeline, four parts in a row.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Pipeline(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("The classic pipeline")
        labels = ["end of turn", "speech → text", "language model", "text → speech"]
        boxes = VGroup(*[RoundedRectangle(corner_radius=0.12, width=P(2.55, 3.0), height=P(1.4, 0.72), color=SLATE,
                                          stroke_width=2.0) for _ in labels])
        boxes.arrange(P(RIGHT, DOWN), buff=P(0.5, 0.42)).move_to(P(UP * 0.35, UP * 0.3))
        arrows = VGroup(*[_arrow(boxes[i].get_right() if not PORTRAIT else boxes[i].get_bottom(),
                                 boxes[i + 1].get_left() if not PORTRAIT else boxes[i + 1].get_top(), buff=0.06)
                          for i in range(3)])
        nums = VGroup(*[_t(str(i + 1), size=18, color=SOFT, weight="BOLD").next_to(bx, UP if not PORTRAIT else LEFT, buff=0.1)
                        for i, bx in enumerate(boxes)])
        yin = _cite("your voice in").next_to(boxes, UP if PORTRAIT else LEFT, buff=0.15)
        yout = _cite("its voice out").next_to(boxes, DOWN if PORTRAIT else RIGHT, buff=0.15)
        if not PORTRAIT:
            yin = _cite("your voice →").move_to([-4.5, -1.6, 0]); yout = _cite("→ its voice").move_to([4.5, -1.6, 0])
            flow = Line([-3.3, -1.6, 0], [3.3, -1.6, 0], color=GHOST, stroke_width=2)
        else:
            flow = VGroup()
        c.cue("The classic assistant", Write(title), LaggedStart(*[Create(bx) for bx in boxes], lag_ratio=0.15),
              LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.15), FadeIn(nums), FadeIn(yin), FadeIn(yout),
              Create(flow), rt=0.9)

        txt = [_fit(_t(l, size=22, color=SLATE, weight="BOLD"), bx.width - 0.25).move_to(bx) for l, bx in zip(labels, boxes)]
        for anchor, i in (("stopped talking", 0), ("speech into text", 1), ("writes a reply", 2), ("back into speech", 3)):
            ul = Line([boxes[i].get_left()[0] + 0.3, boxes[i].get_bottom()[1] + P(0.18, 0.1), 0],
                      [boxes[i].get_right()[0] - 0.3, boxes[i].get_bottom()[1] + P(0.18, 0.1), 0], color=TEAL, stroke_width=3)
            c.cue(anchor, FadeIn(txt[i], scale=0.9), boxes[i].animate.set_stroke(color=TEAL, width=2.6), Create(ul), rt=0.5)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — when are you done? a pause or the end; the 0.55 s default vs ~0.2 s.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Endpoint(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("When are you done?")
        W = P(11.0, 3.9)
        wv = _wave(W, P(0.9, 0.6), n=P(64, 36), seed=31, gaps=[(0.36, 0.44), (0.8, 1.0)]).move_to(P(UP * 1.2, UP * 1.85))
        x0 = -P(3.6, 1.5)
        unit = P(7.0, 3.2)             # one second
        ax = _axis(x0, x0 + unit, P(-2.15, -1.55), [(x0 + unit * k / 4, f"{k / 4:g} s".replace("0.", ".") if k else "0")
                                                   for k in range(5)])
        c.cue("Deciding you've finished", Write(title), FadeIn(wv), Create(ax), rt=0.8)

        mid = -W / 2 + W * 0.40
        b1 = _t("a breath?", size=20, color=SOFT, weight="BOLD").move_to([mid, wv.get_top()[1] + 0.3, 0])
        end = -W / 2 + W * 0.9
        b2 = _t("the end?", size=20, color=SOFT, weight="BOLD").move_to([end, wv.get_top()[1] + 0.3, 0])
        if PORTRAIT:
            b2.shift(LEFT * 0.2)
        c.cue("just a breath", FadeIn(b1), FadeIn(b2), rt=0.5)

        vy = P(-0.55, -0.35)
        vad = _bar(x0, vy, unit * 0.55, P(0.3, 0.24), CRIMSON)
        vl = _cite("default wait: 0.55 s of silence").next_to(vad, UP, buff=0.08).align_to(vad, LEFT)
        _fit(vl, 2 * XS - 0.3)
        c.cue("zero point five five", GrowFromEdge(vad, LEFT), FadeIn(vl), rt=0.7)

        hy = P(-1.35, -1.0)
        hum = _bar(x0, hy, unit * 0.2, P(0.3, 0.24), TEAL)
        hl = _cite("people: ≈ 0.2 s").next_to(hum, RIGHT, buff=0.15)
        src = _cite("LiveKit Agents · Silero VAD default").to_edge(DOWN, buff=P(0.7, 0.8))
        _fit(src)
        c.cue("typical human gap", GrowFromEdge(hum, LEFT), FadeIn(hl), FadeIn(src), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — delays add up: ChatGPT Voice Mode before GPT-4o, 2.8 s and 5.4 s.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Delays(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("Delays add up")
        x0 = -P(4.4, 1.7)
        sec = P(1.9, 0.62)
        widths = [0.55, 0.4, 0.9, 0.6]
        blocks = VGroup()
        xx = x0
        for i, w in enumerate(widths):
            blk = Rectangle(width=w * P(1.6, 0.8), height=P(0.42, 0.32), color=SLATE, stroke_width=1.6,
                            fill_color=SLATE, fill_opacity=0.15 + 0.18 * i)
            blk.move_to([xx + blk.width / 2, P(1.6, 2.2), 0])
            xx += blk.width + 0.04
            blocks.add(blk)
        bl = _cite("one stage after another").next_to(blocks, DOWN, buff=0.1).align_to(blocks, LEFT)
        ay = P(-2.4, -2.55)
        ax = _axis(x0, x0 + sec * 5.5, ay, [(x0 + sec * k, f"{k} s") for k in range(6)])
        c.cue("Then each stage", Write(title), LaggedStart(*[GrowFromEdge(b, LEFT) for b in blocks], lag_ratio=0.25),
              FadeIn(bl), Create(ax), rt=1.0)

        three, tarr = _pipeline(["speech → text", "text model", "text → speech"], P(2.5, 1.15), P(0.6, 0.5),
                                P(0.45, 0.12), False)
        three.move_to(P(UP * 0.35, UP * 0.85))
        tarr = VGroup(*[_arrow(three[i].get_right(), three[i + 1].get_left(), buff=0.04) for i in range(2)])
        tl = _cite("ChatGPT Voice Mode, until May 2024").next_to(three, UP, buff=0.1)
        c.cue("three models", FadeIn(three), FadeIn(tarr), FadeIn(tl), rt=0.7)

        y1, y2, yh = P(-0.75, -0.45), P(-1.35, -1.25), P(-1.85, -1.85)
        g35 = _bar(x0, y1, sec * 2.8, P(0.3, 0.24), SLATE)
        g35l = _cite("GPT-3.5 · 2.8 s").next_to(g35, RIGHT, buff=0.12)
        c.cue("two point eight", GrowFromEdge(g35, LEFT), FadeIn(g35l), rt=0.8)

        g4 = _bar(x0, y2, sec * 5.4, P(0.3, 0.24), CRIMSON)
        g4l = _cite("GPT-4 · 5.4 s").next_to(g4, UP, buff=0.05).align_to(g4, RIGHT)
        hm = _bar(x0, yh, sec * 0.2, P(0.3, 0.24), TEAL)
        hml = _cite("people ≈ 0.2 s").next_to(hm, RIGHT, buff=0.12)
        c.cue("five point four", GrowFromEdge(g4, LEFT), FadeIn(g4l), FadeIn(hm), FadeIn(hml), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — streaming: the voice starts before the reply is finished.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Streaming(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("Streaming")
        lm = _node("language model", P(2.8, 2.6), P(1.1, 0.62), stroke=SLATE, size=20).move_to(P([-4.3, 0.6, 0], [0, 2.0, 0]))
        tts = _node("text → speech", P(2.6, 2.6), P(1.1, 0.62), stroke=TEAL, size=20).move_to(P([0.9, 0.6, 0], [0, -0.25, 0]))
        a = _arrow(lm.get_right() if not PORTRAIT else lm.get_bottom(), tts.get_left() if not PORTRAIT else tts.get_top())
        ty, ay = P(-1.45, -1.55), P(-2.2, -2.2)
        tx0, tx1 = -P(3.6, 1.9), P(5.4, 1.9)
        ttrack = Line([tx0, ty, 0], [tx1, ty, 0], color=GHOST, stroke_width=2)
        atrack = Line([tx0, ay, 0], [tx1, ay, 0], color=GHOST, stroke_width=2)
        tl = _cite("text written").next_to(ttrack, LEFT if not PORTRAIT else UP, buff=P(0.2, 0.25))
        al = _cite("speech heard").next_to(atrack, LEFT if not PORTRAIT else DOWN, buff=P(0.2, 0.25))
        if PORTRAIT:
            tl.align_to(ttrack, LEFT); al.align_to(atrack, LEFT)
        c.cue("Pipelines win", Write(title), FadeIn(lm), FadeIn(tts), GrowArrow(a), Create(ttrack), Create(atrack),
              FadeIn(tl), FadeIn(al), rt=0.9)

        seg = (tx1 - tx0) / 6
        chunks = VGroup(*[_bar(tx0 + k * seg + 0.05, ty, seg - 0.1, 0.22, SLATE) for k in range(4)])
        speech = _bar(tx0 + seg * 1.2, ay, seg * 2.7, 0.22, TEAL)
        wv = _wave(P(2.6, 1.6), P(0.6, 0.4), n=20, seed=41, color=TEAL)
        wv.next_to(tts, RIGHT if not PORTRAIT else DOWN, buff=P(0.35, 0.25))
        if PORTRAIT:
            wv.move_to([0, -0.9, 0])
        c.cue("starts speaking", LaggedStart(*[FadeIn(ch) for ch in chunks], lag_ratio=0.2), GrowFromEdge(speech, LEFT),
              FadeIn(wv), rt=1.0)

        ghosts = VGroup(*[DashedVMobject(Rectangle(width=seg - 0.1, height=0.22), num_dashes=10).set_stroke(GHOST, 1.6)
                          .move_to([tx0 + k * seg + seg / 2, ty, 0]) for k in (4, 5)])
        gl = _cite("not written yet").next_to(ghosts, UP, buff=0.06)
        c.cue("the last ones exist", Create(ghosts), FadeIn(gl), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — what text throws away: emotion, laughter, hesitation.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Lost(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("What text throws away")
        if PORTRAIT:
            pos = dict(chips=[0, 2.45, 0], wv=[0, 1.75, 0], stt=[0, 0.75, 0], page=[0, -0.35, 0], lm=[0, -1.45, 0],
                       bin=[0, -2.6, 0])
        else:
            pos = dict(chips=[-4.6, 1.75, 0], wv=[-4.6, 0.55, 0], stt=[-1.4, 0.55, 0], page=[1.4, 0.55, 0],
                       lm=[4.6, 0.55, 0], bin=[-4.6, -2.2, 0])
        wv = _wave(P(2.6, 3.0), P(0.9, 0.5), n=24, seed=51, color=TEAL).move_to(pos["wv"])
        stt = _node("speech → text", P(2.4, 2.4), P(0.9, 0.52), stroke=SLATE, size=20).move_to(pos["stt"])
        page = _page(P(1.6, 1.2), P(1.2, 0.62)).move_to(pos["page"])
        pl = _cite("just the words").next_to(page, DOWN if not PORTRAIT else LEFT, buff=0.12)
        lm = _node("language model", P(2.4, 2.4), P(0.9, 0.52), stroke=SLATE, size=20).move_to(pos["lm"])
        arrs = VGroup(*[_arrow(p.get_right() if not PORTRAIT else p.get_bottom(),
                               q.get_left() if not PORTRAIT else q.get_top(), buff=0.08)
                        for p, q in ((wv, stt), (stt, page), (page, lm))])
        chips = VGroup(*[_node(t, P(1.75, 1.15), P(0.42, 0.34), stroke=CRIMSON, size=17)
                         for t in ("emotion", "laughter", "hesitation")])
        chips.arrange(RIGHT, buff=P(0.12, 0.08)).move_to(pos["chips"])
        if not PORTRAIT:
            chips.arrange(RIGHT, buff=0.12).move_to([-3.3, 1.55, 0])
        binbox = DashedVMobject(Rectangle(width=P(5.9, 3.7), height=P(0.75, 0.5)), num_dashes=40).set_stroke(GHOST, 1.8)
        binbox.move_to(pos["bin"]) if PORTRAIT else binbox.move_to([-3.3, -2.15, 0])
        binl = _cite("lost").next_to(binbox, RIGHT if not PORTRAIT else DOWN, buff=0.15)
        if PORTRAIT:
            binl.next_to(binbox, UP, buff=0.06).align_to(binbox, LEFT)
        c.cue("The bigger problem", Write(title), FadeIn(wv), FadeIn(stt), FadeIn(page), FadeIn(pl), FadeIn(lm),
              LaggedStart(*[GrowArrow(a) for a in arrs], lag_ratio=0.2), FadeIn(chips), Create(binbox), FadeIn(binl), rt=1.0)

        target = chips.copy().move_to(binbox.get_center())
        for ch in target:
            ch.set_opacity(0.45)
        xs = VGroup(*[_xmark(P(0.22, 0.16)).next_to(t, UP, buff=0.05) for t in target])
        c.cue("the emotion", Transform(chips, target), LaggedStart(*[Create(x) for x in xs], lag_ratio=0.2), rt=1.0)

        ring = SurroundingRectangle(lm, buff=0.1, color=TEAL, stroke_width=3)
        c.cue("only ever reads", Create(ring), page[0].animate.set_stroke(color=TEAL), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — skip the text: one model end to end; 320 ms average.
# ─────────────────────────────────────────────────────────────────────────────
class B07_EndToEnd(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("Skip the text")
        old, oarr = _pipeline(["end of turn", "speech → text", "language model", "text → speech"],
                              P(2.4, 1.75), P(0.62, 0.42), P(0.3, 0.12), False, strokes=[GHOST] * 4)
        old.move_to(P(UP * 1.6, UP * 2.15))
        oarr = VGroup(*[_arrow(old[i].get_right(), old[i + 1].get_left(), color=GHOST, buff=0.03) for i in range(3)])
        for b in old:
            b[1].set_color(SOFT)
        if PORTRAIT:
            old.arrange_in_grid(rows=2, cols=2, buff=0.12).move_to(UP * 2.15)
            oarr = VGroup()
        ay = P(-2.2, -2.45)
        sec = P(9.0, 6.5)
        x0 = -P(4.3, 1.6)
        ax = _axis(x0, x0 + sec * 0.4, ay, [(x0 + sec * k / 10, f"{k * 100}") for k in range(5)])
        axl = _cite("ms").next_to(ax, RIGHT, buff=0.1)
        c.cue("Newer models", Write(title), FadeIn(old), FadeIn(oarr), Create(ax), FadeIn(axl), rt=0.8)

        one = _node("one model · GPT-4o", P(4.0, 3.2), P(0.95, 0.65), stroke=TEAL, size=22).move_to(P(UP * 0.0, UP * 0.6))
        ain = _cite("audio in").next_to(one, LEFT if not PORTRAIT else UP, buff=0.5)
        aout = _cite("audio out").next_to(one, RIGHT if not PORTRAIT else DOWN, buff=0.5)
        if PORTRAIT:
            ain.next_to(one, UP, buff=0.12); aout.next_to(one, DOWN, buff=0.12)
            a1, a2 = VGroup(), VGroup()
        else:
            a1 = _arrow(ain.get_right(), one.get_left(), buff=0.08)
            a2 = _arrow(one.get_right(), aout.get_left(), buff=0.08)
        c.cue("end to end", ReplacementTransform(old.copy(), one), old.animate.set_opacity(0.25), FadeIn(ain), FadeIn(aout),
              FadeIn(a1), FadeIn(a2), rt=0.9)

        by1, by2 = P(-0.95, -0.75), P(-1.55, -1.45)
        g = _bar(x0, by1, sec * 0.32, P(0.3, 0.24), TEAL)
        gl = _cite("GPT-4o · 320 ms average").next_to(g, RIGHT, buff=0.12)
        if PORTRAIT:
            gl.next_to(g, UP, buff=0.06).align_to(g, LEFT)
        h = _bar(x0, by2, sec * 0.2, P(0.3, 0.24), SLATE)
        hl = _cite("people ≈ 200 ms").next_to(h, RIGHT, buff=0.12)
        if PORTRAIT:
            hl.next_to(h, UP, buff=0.06).align_to(h, LEFT)
        c.cue("three hundred and twenty", GrowFromEdge(g, LEFT), FadeIn(gl), GrowFromEdge(h, LEFT), FadeIn(hl), rt=0.8)

        br = Brace(VGroup(g, h), LEFT if not PORTRAIT else RIGHT, buff=0.12, color=TEAL)
        bl = _cite("similar").next_to(br, LEFT if not PORTRAIT else RIGHT, buff=0.08)
        c.cue("similar to a person", FadeIn(br), FadeIn(bl), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — full duplex: listening while speaking; 200 ms in practice (Moshi).
# ─────────────────────────────────────────────────────────────────────────────
class B08_Duplex(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("Listening while speaking")
        L, R = -P(4.6, 1.5), P(5.4, 1.95)
        uy, my = P(1.0, 1.4), P(-0.3, 0.2)
        ul = _cite("you").next_to([L, uy, 0], LEFT if not PORTRAIT else UP, buff=0.15)
        ml = _cite("model").next_to([L, my, 0], LEFT if not PORTRAIT else UP, buff=0.15)
        if PORTRAIT:
            ul.move_to([L + 0.25, uy + 0.32, 0]); ml.move_to([L + 0.35, my + 0.32, 0])
        ut = Line([L, uy, 0], [R, uy, 0], color=GHOST, stroke_width=2)
        mt = Line([L, my, 0], [R, my, 0], color=GHOST, stroke_width=2)
        span = R - L
        you1 = _bar(L, uy, span * 0.42, 0.26, SLATE)
        mod1 = _bar(L + span * 0.48, my, span * 0.4, 0.26, TEAL)
        tl = _cite("strict turns").move_to([0.5 * (L + R), P(-1.25, -0.65), 0])
        ax = _axis(L, R, P(-1.9, -1.35), [(L + span * k / 4, "") for k in range(5)])
        c.cue("Some go further", Write(title), Create(ut), Create(mt), FadeIn(ul), FadeIn(ml), FadeIn(you1),
              FadeIn(mod1), FadeIn(tl), Create(ax), rt=0.9)

        mod2 = _bar(L + span * 0.12, my, span * 0.1, 0.26, TEAL)
        mod3 = _bar(L + span * 0.3, my, span * 0.55, 0.26, TEAL)
        you2 = _bar(L + span * 0.62, uy, span * 0.12, 0.26, SLATE)
        fl = _cite("full duplex: both at once").move_to(tl)
        c.cue("at the same time", ReplacementTransform(mod1, mod3), FadeIn(mod2), FadeIn(you2), Transform(tl, fl), rt=0.9)

        lat = _t("200 ms in practice", size=P(30, 24), color=TEAL, weight="BOLD").move_to(P([0.4, -2.55, 0], [0, -2.2, 0]))
        src = _cite("Moshi · Kyutai, 2024 · reported by its designers").next_to(lat, DOWN, buff=0.1)
        _fit(src)
        c.cue("two hundred milliseconds", FadeIn(lat, scale=1.2), FadeIn(src), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — what a pipeline still offers: swappable, inspectable, leaves a transcript.
# ─────────────────────────────────────────────────────────────────────────────
class B09_Tradeoff(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("What a pipeline still offers")
        labels = ["end of turn", "speech → text", "language model", "text → speech"]
        boxes, arrows = _pipeline(labels, P(2.55, 3.0), P(1.1, 0.6), P(0.5, 0.3), PORTRAIT)
        boxes.move_to(P(UP * 0.7, UP * 1.15))
        arrows = VGroup(*[_arrow(boxes[i].get_right() if not PORTRAIT else boxes[i].get_bottom(),
                                 boxes[i + 1].get_left() if not PORTRAIT else boxes[i + 1].get_top(), buff=0.06)
                          for i in range(3)])
        fy = P(-1.05, -1.25)
        flow = Line([-P(5.0, 1.8), fy, 0], [P(5.0, 1.8), fy, 0], color=GHOST, stroke_width=2)
        fl = _cite("each part on its own").next_to(flow, DOWN, buff=0.08)
        c.cue("Speed isn't everything", Write(title), FadeIn(boxes), FadeIn(arrows), Create(flow), FadeIn(fl), rt=0.8)

        new = _node("speech → text v2", boxes[1][0].width, boxes[1][0].height, stroke=TEAL, size=20).move_to(boxes[1])
        c.cue("swapped", boxes[1].animate.set_opacity(0.0), FadeIn(new, shift=DOWN * 0.3), rt=0.7, until="inspected")

        mag = _magnifier(P(0.9, 0.6)).next_to(boxes[2], UP if not PORTRAIT else RIGHT, buff=0.1)
        if not PORTRAIT:
            mag.align_to(boxes[2], RIGHT)
        else:
            mag.move_to([boxes[2].get_right()[0] - 0.32, boxes[2].get_top()[1] + 0.02, 0])
        c.cue("inspected", FadeIn(mag, scale=0.6), boxes[2][0].animate.set_stroke(color=TEAL, width=2.6), rt=0.6)

        page = _page(P(1.4, 1.1), P(0.95, 0.6)).move_to(P([0, -2.15, 0], [1.25, -1.15, 0]))
        if PORTRAIT:
            page.move_to([-0.4, -2.45, 0])
        pl = _cite("a transcript").next_to(page, RIGHT, buff=0.12)
        c.cue("a record", FadeIn(page, shift=DOWN * 0.3), FadeIn(pl), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — the budget: about a fifth of a second, set by people.
# ─────────────────────────────────────────────────────────────────────────────
class B10_Budget(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("The budget")
        sw = _stopwatch(P(1.0, 0.65)).move_to(P([-4.6, 0.3, 0], [0, 1.75, 0]))
        x0 = P(-2.6, -1.7)
        unit = P(8.0, 3.4)               # one second
        line_x = x0 + unit * 0.2
        ax = _axis(x0, x0 + unit, P(-1.0, -0.85), [(x0 + unit * k / 5, (f"{k * 200}" if k % 5 == 0 or k == 1 else "")
                                                   if not PORTRAIT else ("0" if k == 0 else ("200" if k == 1 else "")))
                                                  for k in range(6)])
        axl = _cite("ms").next_to(ax, RIGHT if not PORTRAIT else DOWN, buff=0.08)
        if PORTRAIT:
            axl.shift(DOWN * 0.2)
        foot = _cite("a budget set by people, not by machines").to_edge(DOWN, buff=P(0.9, 1.0))
        _fit(foot)
        c.cue("So when an assistant", Write(title), FadeIn(sw), Create(ax), FadeIn(axl), FadeIn(foot), rt=0.8)

        p1 = _bar(x0, P(0.75, 0.45), unit * 0.9, P(0.3, 0.22), CRIMSON)
        p1l = _cite("pipeline").next_to(p1, UP, buff=0.05).align_to(p1, LEFT)
        p2 = _bar(x0, P(0.05, -0.15), unit * 0.24, P(0.3, 0.22), TEAL)
        p2l = _cite("end to end").next_to(p2, RIGHT, buff=0.12)
        c.cue("racing a budget", GrowFromEdge(p1, LEFT), FadeIn(p1l), GrowFromEdge(p2, LEFT), FadeIn(p2l),
              Rotate(sw[2], angle=-TAU * 0.6, about_point=sw[0].get_center()), rt=1.0)

        fin = DashedLine([line_x, P(1.35, 0.95), 0], [line_x, P(-0.65, -0.55), 0], color=TEAL, stroke_width=3, dash_length=0.08)
        fl = _t("≈ 200 ms", size=24, color=TEAL, weight="BOLD").next_to(fin, UP, buff=0.08)
        c.cue("about a fifth", Create(fin), FadeIn(fl), rt=0.6)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["Two Hundred Milliseconds"], ["Two Hundred", "Milliseconds"]),
               "how a voice assistant hears, thinks and speaks")
