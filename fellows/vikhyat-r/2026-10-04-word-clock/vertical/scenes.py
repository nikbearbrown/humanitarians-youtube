"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-word-clock ("The Word Clock").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-word-clock/vertical")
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

# ─────────────────────────────────────────────────────────────────────────────
#  B01 — the voice: script → Kokoro → one audio file per beat → the clock.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Voice(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title("1 · The voice")
        page = _page(P(2.0, 1.5), P(2.5, 1.5)).move_to(P(LEFT * 4.7 + DOWN * 0.1, UP * 1.75))
        plbl = _cite("the script").next_to(page, DOWN, buff=0.12)
        model = VGroup(RoundedRectangle(corner_radius=0.12, width=P(2.6, 2.4), height=P(1.25, 0.75), color=SLATE,
                                        stroke_width=2.0, fill_opacity=0.0)).move_to(P(LEFT * 0.9 + DOWN * 0.1, UP * 0.05))
        strips = VGroup(*[_card(P(3.4, 3.0), P(0.36, 0.3), stroke=GHOST, width=1.2) for _ in range(5)])
        strips.arrange(DOWN, buff=P(0.16, 0.1)).move_to(P(RIGHT * 4.0 + DOWN * 0.1, DOWN * 1.95 + RIGHT * 0.25))
        c.cue("It starts", Write(title), FadeIn(page), FadeIn(plbl), Create(model[0]),
              LaggedStart(*[Create(s) for s in strips], lag_ratio=0.1), rt=0.9)

        klbl = _t("Kokoro", size=26, color=SLATE, weight="BOLD").move_to(model[0])
        a1 = _arrow(page.get_right() if not PORTRAIT else page.get_bottom(),
                    model[0].get_left() if not PORTRAIT else model[0].get_top(), color=INK)
        c.cue("Kokoro", FadeIn(klbl), GrowArrow(a1), rt=0.6)

        spec = _fit(_cite("82M parameters · open weights · runs locally"), P(4.4, 3.8))
        spec.next_to(model[0], DOWN, buff=0.2)
        if PORTRAIT:   # below the strips, clear of the model→strips arrow and the clock label
            spec.move_to([0, -3.2, 0])
        c.cue("eighty two million", FadeIn(spec, shift=UP * 0.1), rt=0.6)

        waves = VGroup(*[_wave(s.width - 0.3, s.height - 0.08, n=P(34, 30), color=SLATE, seed=7 + i)
                         .move_to(s.get_center()) for i, s in enumerate(strips)])
        labels = VGroup(*[_cite(f"B0{i}").next_to(s, LEFT, buff=0.1) for i, s in enumerate(strips)])
        a2 = _arrow(model[0].get_right() if not PORTRAIT else model[0].get_bottom(),
                    strips.get_left() + LEFT * 0.45 if not PORTRAIT else strips.get_top(), color=INK)
        c.cue("one audio file", GrowArrow(a2), LaggedStart(*[FadeIn(w) for w in waves], lag_ratio=0.12),
              *[s.animate.set_stroke(color=SLATE) for s in strips], FadeIn(labels), rt=1.0)

        clk = _clockface(P(0.42, 0.3)).next_to(strips, UP, buff=0.18).align_to(strips, RIGHT)
        clbl = _t("the clock", size=20, color=TEAL, weight="BOLD").next_to(clk, LEFT, buff=0.15)
        c.cue("the clock", FadeIn(clk, scale=0.6), FadeIn(clbl), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — a beat's length isn't enough: stretching a scene drifts it off its words.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Stretch(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        W = P(9.0, 3.6)
        x0 = -W / 2 + P(0.5, 0.15)
        title = _title("A beat isn't enough")
        beat = _bar(x0, P(0.9, 1.3), W, P(0.32, 0.26), SLATE)
        blbl = _cite("beat (its audio)").next_to(beat, LEFT if not PORTRAIT else DOWN, buff=0.15)
        if PORTRAIT:
            blbl.align_to(beat, LEFT)
        words_f = [0.08, 0.27, 0.45, 0.63, 0.86]
        wt = VGroup(*[Line([x0 + W * f, P(1.25, 1.6), 0], [x0 + W * f, P(1.5, 1.85), 0], color=TEAL, stroke_width=4)
                      for f in words_f])
        wlbl = _cite("words").next_to(wt, UP, buff=0.08)
        scene_w = W / 1.5
        sb = _bar(x0, P(-0.5, -0.1), scene_w, P(0.32, 0.26), INK)
        slbl = _cite("scene").next_to(sb, LEFT if not PORTRAIT else DOWN, buff=0.15)
        if PORTRAIT:
            slbl.align_to(sb, LEFT)
        events_f = [0.12, 0.32, 0.52, 0.74, 0.95]          # where the scene's own events sit (fractions of the scene)
        ev = VGroup(*[Line([x0 + scene_w * f, P(-0.85, -0.45), 0], [x0 + scene_w * f, P(-1.1, -0.7), 0],
                           color=INK, stroke_width=4) for f in events_f])
        cap = _fit(_cite("in time with the beat · out of time with its words"), 2 * XS - 0.4)
        cap.to_edge(DOWN, buff=P(0.95, 1.1))
        c.cue("But a beat's", Write(title), FadeIn(beat), FadeIn(blbl), FadeIn(wt), FadeIn(wlbl),
              FadeIn(sb), FadeIn(slbl), FadeIn(ev), FadeIn(cap), rt=0.9)

        sb2 = _bar(x0, P(-0.5, -0.1), W, P(0.32, 0.26), INK)
        ev2 = VGroup(*[Line([x0 + W * f, P(-0.85, -0.45), 0], [x0 + W * f, P(-1.1, -0.7), 0], color=CRIMSON,
                            stroke_width=4) for f in events_f])
        c.cue("stretches it", Transform(sb, sb2), Transform(ev, ev2), rt=0.9)

        x15 = _t("×1.5", size=34, color=CRIMSON, weight="BOLD")
        x15.next_to(sb2, DOWN, buff=P(0.75, 0.75)).align_to(sb2, RIGHT)
        c.cue("one and a half", FadeIn(x15, scale=1.3), rt=0.5)

        drift = VGroup()
        for fw, fe in zip(words_f, events_f):
            xa, xb = x0 + W * fw, x0 + W * fe
            if abs(xb - xa) > 0.08:
                drift.add(Arrow([xa, P(0.25, 0.6), 0], [xb, P(0.25, 0.6), 0], buff=0, color=CRIMSON, stroke_width=2.5,
                                max_tip_length_to_length_ratio=0.35, max_stroke_width_to_length_ratio=8))
        c.cue("out of time", LaggedStart(*[GrowArrow(d) for d in drift], lag_ratio=0.15), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — listen back: faster-whisper reports when every word starts.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Listen(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        title = _title("2 · Listen back")
        wv = _wave(P(10.0, 3.7), P(0.9, 0.6), n=P(60, 36), seed=11).move_to(P(UP * 1.45, UP * 2.0))
        model = _node("faster-whisper", P(3.2, 2.6), P(0.9, 0.62), stroke=TEAL, size=22).move_to(P(DOWN * 0.2, UP * 0.55))
        a1 = _arrow(wv.get_bottom(), model[0].get_top(), color=INK)
        row_y = P(-1.55, -0.85)
        base = Line([-P(5.0, 1.85), row_y, 0], [P(5.0, 1.85), row_y, 0], color=GHOST, stroke_width=2)
        a2 = _arrow(model[0].get_bottom(), [0, row_y + 0.1, 0], color=INK)
        c.cue("So the system", Write(title), FadeIn(wv), Create(model), GrowArrow(a1), Create(base), GrowArrow(a2), rt=0.9)

        times = ["0.00", "0.40", "0.94", "1.31", "1.87", "2.30"] if not PORTRAIT else ["0.00", "0.94", "1.87"]
        n = len(times)
        ticks = VGroup()
        for i, tm in enumerate(times):
            x = -P(4.6, 1.55) + i * (2 * P(4.6, 1.55) / (n - 1))
            ticks.add(VGroup(Line([x, row_y - 0.08, 0], [x, row_y + 0.2, 0], color=TEAL, stroke_width=4),
                             _cite(f"{tm} s").move_to([x, row_y - 0.32, 0])))
        c.cue("every word starts", LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in ticks], lag_ratio=0.15), rt=1.0)

        re_ = _fit(_cite("a reimplementation of OpenAI's Whisper (CTranslate2)"), 2 * XS - 0.4)
        re_.move_to([0, row_y - P(0.85, 0.95), 0])
        c.cue("reimplementation", FadeIn(re_), rt=0.6)

        big = _t("680,000 hours", size=P(34, 26), color=SLATE, weight="BOLD").next_to(re_, DOWN, buff=0.22)
        blb = _cite("of training audio").next_to(big, RIGHT if not PORTRAIT else DOWN, buff=P(0.2, 0.08))
        if not PORTRAIT:
            VGroup(big, blb).move_to([0, big.get_center()[1], 0])
        c.cue("six hundred and eighty", FadeIn(big, scale=1.2), FadeIn(blb), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — align: the script is known, so it is laid onto the transcript's timings.
# ─────────────────────────────────────────────────────────────────────────────
class B04_Align(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        title = _title("3 · Align to the known script")
        script = ["Cambridge's", "Aardvark", "went", "further"]
        heard = ["Cambridge's", "ArtVark", None, "further"]
        times = ["12.31 s", "12.84 s", None, "13.62 s"]
        cw, ch = P(2.4, 1.6), P(0.62, 0.48)
        if PORTRAIT:
            centers = [(-0.95, 1.35), (0.95, 1.35), (-0.95, -0.55), (0.95, -0.55)]
            s_dy, h_dy = 0.5, -0.4
        else:
            centers = [(-4.35 + 2.9 * i, 0) for i in range(4)]
            s_dy, h_dy = 1.0, -0.75
        hchips, tlabs = VGroup(), VGroup()
        for (x, y), w, tm in zip(centers, heard, times):
            if w is None:
                hchips.add(DashedVMobject(RoundedRectangle(corner_radius=0.1, width=cw, height=ch), num_dashes=24)
                           .set_stroke(GHOST, 1.8).move_to([x, y + h_dy, 0]))
                tlabs.add(_cite("—").move_to([x, y + h_dy - ch / 2 - 0.22, 0]))
            else:
                hchips.add(_node(w, cw, ch, stroke=INK, size=20).move_to([x, y + h_dy, 0]))
                tlabs.add(_cite(tm).move_to([x, y + h_dy - ch / 2 - 0.22, 0]))
        hl = _cite("heard (timed)")
        sl = _cite("script (known)")
        if PORTRAIT:
            hl.move_to([0, -1.85, 0]); sl.move_to([0, 2.35, 0])
        else:
            hl.next_to(hchips, LEFT, buff=0.2).shift(LEFT * 0.0); sl.move_to([-5.15, s_dy + 0.62, 0])
            hl.move_to([-5.15, h_dy - 1.0, 0])
        foot = _cite("faster-whisper output, beat B07 of the weather reel").to_edge(DOWN, buff=P(0.9, 0.9))
        _fit(foot)
        c.cue("Speech recognition makes", Write(title), LaggedStart(*[FadeIn(h) for h in hchips], lag_ratio=0.15),
              FadeIn(tlabs), FadeIn(hl), FadeIn(foot), rt=0.9)

        c.cue("misspelled", hchips[1][0].animate.set_stroke(color=CRIMSON, width=3),
              hchips[1][1].animate.set_color(CRIMSON), rt=0.5)

        schips = VGroup(*[_node(w, cw, ch, stroke=TEAL, size=20).move_to([x, y + s_dy, 0])
                          for (x, y), w in zip(centers, script)])
        c.cue("already known", LaggedStart(*[FadeIn(s, shift=DOWN * 0.1) for s in schips], lag_ratio=0.12),
              FadeIn(sl), rt=0.8)

        links = VGroup(*[Line(schips[i][0].get_bottom(), hchips[i].get_top() if heard[i] is None else hchips[i][0].get_top(),
                              color=TEAL, stroke_width=2.4) for i in range(4) if heard[i] is not None])
        c.cue("lines the script up", LaggedStart(*[Create(l) for l in links], lag_ratio=0.15), rt=0.8)

        guess = _t("13.23 s", size=18 * 1.0, color=TEAL, weight="BOLD").move_to(tlabs[2])
        fill = _node("went", cw, ch, stroke=TEAL, size=20).move_to(hchips[2].get_center())
        c.cue("interpolating", FadeIn(fill), Transform(tlabs[2], guess), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — the word clock: every word, the frame it is spoken on, 24 fps. Real data.
# ─────────────────────────────────────────────────────────────────────────────
class B05_Clock(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        title = _title("4 · The word clock")
        rows = [(w["text"].strip(".,:"), w["startFrame"]) for w in (c.words or [])][:6]
        if len(rows) < 6:
            rows = [("The", 0), ("result", 3), ("is", 9), ("a", 12), ("word", 14), ("clock", 19)]
        hx = P(-3.0, -0.8)
        head = VGroup(_t("word", size=20, color=SOFT, weight="BOLD").move_to([hx - 1.0, P(1.9, 2.3), 0]),
                      _t("frame", size=20, color=SOFT, weight="BOLD").move_to([hx + 1.2, P(1.9, 2.3), 0]))
        rule = Line([hx - 2.0, P(1.62, 2.05), 0], [hx + 2.0, P(1.62, 2.05), 0], color=INK, stroke_width=1.8)
        if PORTRAIT:
            rule = Line([hx - 1.1, 2.05, 0], [hx + 2.6, 2.05, 0], color=INK, stroke_width=1.8)
            head[0].move_to([hx - 0.2, 2.3, 0]); head[1].move_to([hx + 1.9, 2.3, 0])
        ruler_y = P(-2.35, -2.3)
        rx0, rx1 = P(-5.4, -1.8), P(5.4, 1.8)
        ruler = _axis(rx0, rx1, ruler_y, [(rx0 + (rx1 - rx0) * i / 24, ("0" if i == 0 else ("1 s" if i == 24 else "")))
                                          for i in range(25)])
        rlbl = _cite("one second = 24 frames").next_to(ruler, UP, buff=0.12)
        c.cue("The result", Write(title), FadeIn(head), Create(rule), Create(ruler), FadeIn(rlbl), rt=0.8)

        cells = VGroup()
        for i, (w, f) in enumerate(rows):
            y = P(1.3, 1.7) - i * P(0.44, 0.42)
            wx, fx = (hx - 1.0, hx + 1.2) if not PORTRAIT else (hx - 0.2, hx + 1.9)
            cells.add(VGroup(_t(w, size=22).move_to([wx, y, 0]),
                             _t(str(f), size=22, color=TEAL, weight="BOLD").move_to([fx, y, 0])))
        c.cue("every word", LaggedStart(*[FadeIn(r, shift=LEFT * 0.1) for r in cells], lag_ratio=0.12), rt=1.0,
              until="twenty four frames")

        fps = _t("24 fps", size=P(40, 30), color=TEAL, weight="BOLD").move_to(P([3.6, 0.2, 0], [0.9, -1.4, 0]))
        hot = VGroup(*[Line([rx0 + (rx1 - rx0) * i / 24, ruler_y - 0.12, 0], [rx0 + (rx1 - rx0) * i / 24, ruler_y + 0.12, 0],
                            color=TEAL, stroke_width=3) for i in range(25)])
        c.cue("twenty four frames", FadeIn(fps, scale=1.2), LaggedStart(*[Create(h) for h in hot], lag_ratio=0.03), rt=0.9)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — wait for the word: ask the clock, hold, play on the tick.
# ─────────────────────────────────────────────────────────────────────────────
class B06_Wait(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        title = _title("5 · Wait for the word")
        L, R, y = -P(5.4, 1.75), P(5.4, 1.75), P(0.5, 0.6)
        line = Line([L, y, 0], [R, y, 0], color=INK, stroke_width=2.2)
        wlist = ["a", "box", "appears", "here"] if not PORTRAIT else ["a", "box", "appears"]
        xs = [L + (R - L) * f for f in ([0.12, 0.36, 0.62, 0.88] if not PORTRAIT else [0.15, 0.5, 0.85])]
        ticks = VGroup(*[Line([x, y - 0.12, 0], [x, y + 0.12, 0], color=INK, stroke_width=3) for x in xs])
        wl = VGroup(*[_t(w, size=22).move_to([x, y - 0.42, 0]) for w, x in zip(wlist, xs)])
        vlab = _cite("the narration").next_to(line, UP, buff=0.12).align_to(line, LEFT)
        sm = Triangle(color=SLATE, stroke_width=2).scale(0.16).rotate(-PI / 2).move_to([L, y - P(1.4, 1.3), 0])
        slab = _cite("the scene").next_to(sm, DOWN, buff=0.12).align_to(sm, LEFT)
        cap = _fit(_cite("the scene's clock is the narration's clock"), 2 * XS - 0.4).to_edge(DOWN, buff=P(0.85, 0.95))
        c.cue("Each animation", Write(title), Create(line), FadeIn(ticks), FadeIn(wl), FadeIn(vlab), FadeIn(sm),
              FadeIn(slab), FadeIn(cap), rt=0.9)

        tx = xs[2]
        q = CurvedArrow([L + 0.25, y - P(1.25, 1.15), 0], [tx - 0.15, y - 0.82, 0], angle=P(-PI / 5, -PI / 4), color=TEAL,
                        stroke_width=2.6)
        ql = _cite("when is “appears”?").next_to(q, DOWN, buff=0.08).shift(RIGHT * P(0.4, 0.0))
        if PORTRAIT:
            ql.move_to([0.0, y - 1.95, 0])
        c.cue("asks the clock", Create(q), FadeIn(ql), rt=0.7)

        hold = _bar(L + 0.2, y - P(1.4, 1.3), 0.02, 0.18, GHOST)
        hold2 = _bar(L + 0.2, y - P(1.4, 1.3), tx - (L + 0.2), 0.18, GHOST)
        hlab = _cite("hold").next_to(hold2, UP, buff=0.05)
        c.cue("holds until", FadeOut(q), FadeOut(ql), Transform(hold, hold2), FadeIn(hlab), rt=0.9)

        box = Square(side_length=P(0.8, 0.55), color=TEAL, stroke_width=3).move_to([tx, y + P(1.15, 1.0), 0])
        stem = DashedLine([tx, y + 0.15, 0], box.get_bottom(), color=TEAL, stroke_width=2, dash_length=0.07)
        c.cue("only then plays", GrowFromCenter(box), Create(stem), rt=0.5)

        c.cue("when the voice says it", wl[2].animate.set_color(TEAL), box.animate.set_fill(TEAL, opacity=0.25),
              ticks[2].animate.set_stroke(color=TEAL, width=5), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — pad to the frame: scene + pad = beat; nothing left to stretch.
# ─────────────────────────────────────────────────────────────────────────────
class B07_Pad(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        title = _title("6 · Pad to the frame")
        W = P(9.0, 3.2)
        x0 = -W / 2 + P(0.6, 0.1)
        beat = _bar(x0, P(1.0, 1.55), W, P(0.34, 0.26), SLATE)
        blab = _cite("beat · 9.64 s of audio → 232 frames").next_to(beat, UP, buff=0.12).align_to(beat, LEFT)
        _fit(blab, 2 * XS - 0.3)
        sw = W * 0.955
        scene = _bar(x0, P(0.1, 0.8), sw, P(0.34, 0.26), INK)
        slab = _cite("scene").next_to(scene, DOWN, buff=0.1).align_to(scene, LEFT)
        rule = _cite("length = audio rounded UP to a whole frame").to_edge(DOWN, buff=P(0.9, 1.0))
        _fit(rule)
        c.cue("Finally", Write(title), FadeIn(beat), FadeIn(blab), FadeIn(scene), FadeIn(slab), FadeIn(rule), rt=0.8)

        padw = W - sw
        pad = Rectangle(width=padw, height=P(0.34, 0.26), color=TEAL, stroke_width=2, fill_color=TEAL,
                        fill_opacity=0.25).move_to([x0 + sw + padw / 2, P(0.1, 0.8), 0])
        plab = _t("pad", size=20, color=TEAL, weight="BOLD").next_to(pad, DOWN, buff=0.1)
        c.cue("pads itself", GrowFromEdge(pad, LEFT), FadeIn(plab), rt=0.6)

        gx = x0 + W
        gy = P(-1.3, -0.6)
        grid = VGroup(*[Line([gx - k * P(0.42, 0.3), gy - 0.4, 0], [gx - k * P(0.42, 0.3), gy + 0.4, 0], color=GHOST,
                             stroke_width=2) for k in range(5)])
        endm = Line([gx, gy - 0.5, 0], [gx, gy + 0.5, 0], color=TEAL, stroke_width=4)
        glab = _cite("frame lines").next_to(grid, LEFT, buff=0.15)
        c.cue("whole frame", Create(grid), Create(endm), FadeIn(glab), rt=0.7)

        one = _t("×1.0", size=P(40, 30), color=TEAL, weight="BOLD").move_to(P([-3.0, -1.3, 0], [-0.8, -1.7, 0]))
        olab = _cite("nothing to stretch").next_to(one, DOWN, buff=0.1)
        c.cue("nothing left to stretch", FadeIn(one, scale=1.3), FadeIn(olab), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — measured: every cue logs scheduled vs actual. 198 cues, 0 frames late.
# ─────────────────────────────────────────────────────────────────────────────
class B08_Measured(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        title = _title("7 · Measured, not assumed")
        card = _card(P(6.0, 3.8), P(3.2, 2.5), stroke=INK).move_to(P(LEFT * 2.9 + DOWN * 0.3, UP * 0.85))
        cx, cy = card.get_center()[0], card.get_center()[1]
        hdr = VGroup(*[_t(s, size=18, color=SOFT, weight="BOLD") for s in ("cue", "should", "did")])
        cols = [cx - P(1.6, 1.0), cx + P(0.75, 0.55), cx + P(2.05, 1.4)]
        for h, x in zip(hdr, cols):
            h.move_to([x, cy + P(1.15, 0.85), 0])
        tag = _cite("weather reel · B05 · sync log").next_to(card, UP, buff=0.12).align_to(card, LEFT)
        right = _cite("cues checked").move_to(P([3.6, 1.2, 0], [0, -1.25, 0]))
        c.cue("And it's checked", Write(title), Create(card), FadeIn(hdr), FadeIn(tag), FadeIn(right), rt=0.8)

        rowsrc = [("Atlantic season", "5.750", "5.750"), ("Hurricane Humberto", "8.958", "8.958"),
                  ("best performing", "10.667", "10.667")]
        rows = VGroup()
        for i, (a, s, d) in enumerate(rowsrc):
            y = cy + P(0.45, 0.25) - i * P(0.6, 0.5)
            rows.add(VGroup(_fit(_t(a, size=18), P(2.4, 1.5)).move_to([cols[0], y, 0]),
                            _t(s, size=18).move_to([cols[1], y, 0]),
                            _t(d, size=18, color=TEAL, weight="BOLD").move_to([cols[2], y, 0])))
        rules = VGroup(*[Line([card.get_left()[0] + 0.2, cy + P(0.45, 0.25) - i * P(0.6, 0.5) - P(0.3, 0.25), 0],
                              [card.get_right()[0] - 0.2, cy + P(0.45, 0.25) - i * P(0.6, 0.5) - P(0.3, 0.25), 0],
                              color=GHOST, stroke_width=1.2) for i in range(3)])
        c.cue("when it did", LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.2), LaggedStart(*[Create(r) for r in rules], lag_ratio=0.2),
              rt=0.9)

        n = _t("198", size=P(64, 46), color=SLATE, weight="BOLD").next_to(right, DOWN, buff=0.15)
        nl = _cite("two reels · both formats").next_to(n, DOWN, buff=0.06)
        c.cue("one hundred and ninety eight", FadeIn(n, scale=1.3), FadeIn(nl), rt=0.7)

        zero = _t("0 frames late", size=P(28, 22), color=TEAL, weight="BOLD").next_to(nl, DOWN, buff=0.3)
        ok = _tick(P(0.36, 0.26)).next_to(zero, RIGHT, buff=0.15)
        if PORTRAIT:
            ok.next_to(zero, LEFT, buff=0.12)
        c.cue("not one late", FadeIn(zero, shift=UP * 0.15), Create(ok), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — where it failed: an empty screen while the voice talked; caught by looking.
# ─────────────────────────────────────────────────────────────────────────────
class B09_Blank(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        title = _title("Where it failed")
        L, R = -P(4.8, 1.65), P(5.4, 1.7)
        sec = (R - L) / 5.0
        vy, py = P(1.1, 1.55), P(-0.25, 0.35)
        voice = _wave(R - L, P(0.6, 0.45), n=P(54, 30), seed=21).move_to([(L + R) / 2, vy, 0])
        vlab = _cite("voice").next_to(voice, LEFT if not PORTRAIT else UP, buff=0.15)
        frames = VGroup(*[_card(sec * 0.9, P(0.62, 0.45), stroke=INK, width=1.4)
                          .move_to([L + sec * (k + 0.5), py, 0]) for k in range(5)])
        plab = _cite("pictures").next_to(frames, LEFT if not PORTRAIT else DOWN, buff=0.15)
        if PORTRAIT:
            vlab.align_to(voice, LEFT); plab.align_to(frames, LEFT)
        ax = _axis(L, R, P(-1.25, -0.85), [(L + sec * k, f"{k} s") for k in range(6)])
        c.cue("It didn't catch", Write(title), FadeIn(voice), FadeIn(vlab), FadeIn(frames), FadeIn(plab), Create(ax), rt=0.9)

        gap = Rectangle(width=sec * 2.0, height=P(0.8, 0.6), stroke_width=0, fill_color=CRIMSON,
                        fill_opacity=0.18).move_to([L + sec, py, 0])
        glab = _t("empty · up to 2 s", size=20, color=CRIMSON, weight="BOLD").next_to(gap, UP, buff=0.08)
        c.cue("empty", FadeIn(gap), frames[0].animate.set_stroke(color=GHOST), frames[1].animate.set_stroke(color=GHOST),
              FadeIn(glab), rt=0.6)

        mk = Triangle(color=TEAL, stroke_width=0, fill_color=TEAL, fill_opacity=1.0).scale(0.12).rotate(PI)
        mk.move_to([L + sec * 2.0, vy + P(0.55, 0.45), 0])
        mlab = _cite("first anchor word").next_to(mk, UP, buff=0.05)
        c.cue("halfway into", FadeIn(mk, shift=DOWN * 0.1), FadeIn(mlab), rt=0.6)

        eye = _eye(P(0.9, 0.6)).move_to(P([3.0, -2.35, 0], [-0.9, -2.0, 0]))
        elab = _t("found by looking at the finished video", size=20, weight="BOLD")
        _fit(elab, P(7.0, 3.0)).next_to(eye, RIGHT, buff=0.25)
        if PORTRAIT:
            elab = _t("found by looking at\nthe finished video", size=20, weight="BOLD")
            _fit(elab, 2.6).next_to(eye, RIGHT, buff=0.2)
        if not PORTRAIT:
            VGroup(eye, elab).move_to([0, -2.35, 0])
        c.cue("Looking at", FadeIn(eye, scale=0.7), FadeIn(elab), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — the order is the idea; sync is a measurement, not a setting.
# ─────────────────────────────────────────────────────────────────────────────
class B10_Order(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        title = _title("The order is the idea")
        names = ["voice", "words timed", "pictures"]
        steps = VGroup(*[_node(n, P(3.0, 2.6), P(0.85, 0.62), stroke=s, size=22) for n, s in zip(names, (SLATE, TEAL, INK))])
        steps.arrange(P(RIGHT, DOWN), buff=P(1.0, 0.45)).move_to(P(UP * 0.85, UP * 1.0))
        arrows = VGroup(*[_arrow(steps[i].get_right() if not PORTRAIT else steps[i].get_bottom(),
                                 steps[i + 1].get_left() if not PORTRAIT else steps[i + 1].get_top()) for i in range(2)])
        isnt = _t("Sync isn't", size=26, weight="BOLD")
        sett = _t("a setting", size=26, color=SOFT, weight="BOLD")
        row = VGroup(isnt, sett).arrange(RIGHT, buff=0.25).move_to(P(DOWN * 1.25, DOWN * 1.35))
        c.cue("So the order", Write(title), LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.25),
              LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3), FadeIn(isnt), rt=0.9)

        x = _xmark(P(0.3, 0.22)).next_to(sett, RIGHT, buff=0.18)
        c.cue("a setting", FadeIn(sett), Create(x), rt=0.5)

        meas = _t("it's a measurement", size=28, color=TEAL, weight="BOLD").move_to(P(DOWN * 2.3, DOWN * 2.3))
        rul = _axis(-1.6, 1.6, P(-2.85, -2.85), [(-1.6 + 0.4 * k, "") for k in range(9)], color=TEAL)
        if PORTRAIT:
            rul = _axis(-1.2, 1.2, -2.85, [(-1.2 + 0.3 * k, "") for k in range(9)], color=TEAL)
        c.cue("a measurement", FadeIn(meas, shift=UP * 0.1), Create(rul), rt=0.6)
        c.finish()


class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        _outro(Clock(self, "B11"), P(["The Word Clock"], ["The Word", "Clock"]),
               "how the voice in these videos lines up with the pictures")
