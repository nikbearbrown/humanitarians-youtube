"""PORTRAIT scenes — GENERATED from ../scenes.py by mkvertical.py. Edit the source, not this file.

scenes.py — Manim scenes for hai-verification-asymmetry ("The Answer Key").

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
REEL = Path(r"C:/Users/vikhy/Claude/Brutalist_automation_project/youtube/hai-verification-asymmetry/vertical")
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


# ─────────────────────────────────────────────────────────────────────────────
#  B01 — the Olympiad: four of six, silver, and a proof a computer checks.
# ─────────────────────────────────────────────────────────────────────────────
class B01_Olympiad(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B01")

        title = _title(P("International Mathematical Olympiad · 2024",
                         "International Mathematical\nOlympiad · 2024"))
        cards = VGroup(*[_card(P(1.45, 1.15), P(2.2, 1.4), stroke=INK) for _ in range(6)])
        if PORTRAIT:
            cards.arrange_in_grid(rows=2, cols=3, buff=0.22).move_to(UP * 0.75)
        else:
            cards.arrange(RIGHT, buff=0.45).move_to(UP * 0.15)
        caption = _cite("six problems · two days").next_to(cards, DOWN, buff=P(0.35, 0.25))
        c.cue("In 2024", Write(title), LaggedStart(*[Create(k) for k in cards], lag_ratio=0.12),
              FadeIn(caption), rt=1.1)

        ticks = VGroup(*[_tick(P(0.5, 0.36)).move_to(cards[i].get_center()) for i in range(4)])
        c.cue("four of the six", LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.25),
              *[cards[i].animate.set_stroke(color=TEAL, width=2.4) for i in range(4)], rt=1.0)

        ring = SurroundingRectangle(VGroup(*cards[:4]), buff=0.14, color=SLATE, stroke_width=2.4)
        if PORTRAIT:   # the four are not contiguous in a 3x2 grid; ring each one
            ring = VGroup(*[SurroundingRectangle(cards[i], buff=0.06, color=SLATE, stroke_width=2.2)
                            for i in range(4)])
        medal = _t("a silver-medal score", size=22, color=SLATE, weight="BOLD")
        medal.move_to(caption.get_center() + DOWN * P(0.55, 0.45))
        c.cue("silver medal", Create(ring), FadeIn(medal, shift=UP * 0.15), rt=0.8)

        top = VGroup(cards, ticks, ring, caption, medal)
        proof_box = _card(P(6.4, 3.6), P(2.6, 2.3), stroke=SLATE)
        proof_box.move_to(P(DOWN * 0.35, DOWN * 0.95))
        lines = _bars(5, P(4.6, 2.4), h=P(0.14, 0.1), gap=P(0.26, 0.2), color=INK)
        lines.move_to(proof_box.get_center() + LEFT * P(0.45, 0.3))
        label = _t("AlphaProof → a formal proof in Lean", size=22, color=SLATE, weight="BOLD")
        _fit(label).next_to(proof_box, UP, buff=0.2)
        c.cue("AlphaProof", FadeOut(top, shift=UP * 0.3), Create(proof_box), FadeIn(lines),
              FadeIn(label), rt=0.9)

        checks = VGroup(*[_tick(P(0.3, 0.22)).next_to(l, RIGHT, buff=0.0)
                          .set_x(proof_box.get_right()[0] - P(0.5, 0.3)) for l in lines])
        note = _cite("every step checked by a computer").next_to(proof_box, DOWN, buff=0.25)
        c.cue("checks every", LaggedStart(*[Create(k) for k in checks], lag_ratio=0.35),
              FadeIn(note), rt=1.3)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B02 — the assumption: checking is cheaper than producing. Three quick proofs.
# ─────────────────────────────────────────────────────────────────────────────
class B02_Assumption(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B02")

        title = _title("One assumption")
        pivot = P(UP * 0.9, UP * 2.0)
        span = P(3.3, 1.25)
        fulcrum = Triangle(color=INK, stroke_width=2.0).scale(P(0.3, 0.2)).move_to(pivot + DOWN * P(0.3, 0.2))
        beam = Line(pivot + LEFT * span, pivot + RIGHT * span, color=INK, stroke_width=3.0)
        panL = _card(P(2.3, 1.1), P(0.5, 0.36), stroke=CRIMSON).move_to(pivot + LEFT * span + DOWN * P(0.35, 0.3))
        panR = _card(P(2.3, 1.1), P(0.5, 0.36), stroke=TEAL).move_to(pivot + RIGHT * span + DOWN * P(0.35, 0.3))
        balance = VGroup(beam, panL, panR)
        # the three example panels are laid out with the balance (Gate V samples the
        # frame at 50%); their contents still arrive on their own words
        panels = VGroup(*[_card(P(3.8, 3.6), P(1.9, 1.05), stroke=SLATE) for _ in range(3)])
        if PORTRAIT:
            panels.arrange(DOWN, buff=0.22).move_to(DOWN * 1.35)
        else:
            panels.arrange(RIGHT, buff=0.35).move_to(DOWN * 1.95)
        heads = ["proof", "code", "maths"]
        hl = VGroup(*[_cite(h).move_to(p.get_corner(UL) + RIGHT * P(0.45, 0.35) + DOWN * 0.2)
                      for h, p in zip(heads, panels)])
        c.cue("Most recent progress", Write(title), Create(fulcrum), Create(balance),
              LaggedStart(*[Create(p) for p in panels], lag_ratio=0.15), FadeIn(hl), rt=0.9)

        check = _t("CHECK", size=20, color=TEAL, weight="BOLD").move_to(panR.get_center())
        cheap = _cite("cheap").next_to(panR, DOWN, buff=0.12)
        c.cue("checking an answer", FadeIn(check), FadeIn(cheap), rt=0.5)

        prod = _t("PRODUCE", size=20, color=CRIMSON, weight="BOLD").move_to(panL.get_center())
        costly = _cite("costly").next_to(panL, DOWN, buff=0.12)
        balance.add(check, prod, cheap, costly)
        c.cue("producing one", FadeIn(prod), FadeIn(costly), rt=0.4)
        self.play(Rotate(balance, angle=P(0.12, 0.14), about_point=pivot), run_time=_q(0.6))

        steps = _bars(3, P(1.9, 1.5), h=0.1, gap=P(0.2, 0.12), color=INK).move_to(panels[0].get_center() + LEFT * 0.35 + DOWN * 0.1)
        sticks = VGroup(*[_tick(0.2).next_to(b, RIGHT, buff=0.18) for b in steps])
        c.cue("line by line", FadeIn(steps), LaggedStart(*[Create(s) for s in sticks], lag_ratio=0.3), rt=1.0)

        code = _bars(3, P(1.6, 1.2), h=0.09, gap=P(0.16, 0.1), color=INK).move_to(panels[1].get_center() + LEFT * P(0.5, 0.6))
        track = _card(P(1.1, 1.0), 0.18, stroke=TEAL, width=1.4).move_to(panels[1].get_center() + RIGHT * P(0.95, 1.05))
        fill = Rectangle(width=P(1.1, 1.0), height=0.18, stroke_width=0, fill_color=TEAL, fill_opacity=1.0).move_to(track)
        c.cue("run against its tests", FadeIn(code), Create(track), GrowFromEdge(fill, LEFT), rt=0.8)

        eq = _t("= 42", size=26, weight="BOLD").move_to(panels[2].get_center() + LEFT * P(0.7, 0.8))
        ok, no = _tick(0.3), _xmark(0.28)
        ok.move_to(panels[2].get_center() + RIGHT * P(0.45, 0.4))
        no.move_to(panels[2].get_center() + RIGHT * P(1.15, 1.1))
        c.cue("either matches", FadeIn(eq), Create(ok), Create(no), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B03 — the loop: try, check, reward, update, repeat. No person grading.
# ─────────────────────────────────────────────────────────────────────────────
class B03_Loop(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B03")

        ctr = P(LEFT * 1.6 + DOWN * 0.05, UP * 0.75)
        r = P(2.3, 1.6)
        # MODEL is 1.9 x 0.8 (portrait 1.3 x 0.5); CHECKER 2.2 x 0.8 (portrait 1.45 x 0.5)
        loop = _loop_arcs(ctr, r, P(0.4, 0.65), P(0.4, 0.725))
        go, back = _loop_paths(ctr, r, P(0.4, 0.65), P(0.4, 0.725))
        if PORTRAIT:
            pm, pc = ctr + UP * r, ctr + DOWN * r
        else:
            pm, pc = ctr + LEFT * r, ctr + RIGHT * r
        title = _title("The loop")
        c.cue("So you can", Write(title), Create(loop), rt=0.8, until="The model tries")

        model = _node("MODEL", P(1.9, 1.3), P(0.8, 0.5), stroke=SLATE).move_to(pm)
        counter_lbl = _cite("attempts")
        counter = _t("1", size=30, weight="BOLD")
        cg = VGroup(counter_lbl, counter).arrange(DOWN, buff=0.12)
        cg.move_to(P(RIGHT * 4.3 + UP * 1.1, ctr + DOWN * r + DOWN * 1.05))
        attempt = Dot(go.get_start(), radius=P(0.11, 0.08), color=SLATE)   # at the node's edge, not on its label
        c.cue("The model tries", FadeIn(model), FadeIn(cg), FadeIn(attempt), rt=0.5)

        checker = _node("CHECKER", P(2.2, 1.45), P(0.8, 0.5), stroke=TEAL).move_to(pc)
        c.cue("automatic checker", FadeIn(checker), MoveAlongPath(attempt, go), rt=0.8)

        plus = _t("+1", size=24, color=TEAL, weight="BOLD")
        pulse = Dot(back.get_start(), radius=P(0.12, 0.09), color=TEAL)
        plus.next_to(pulse, P(DOWN, LEFT), buff=0.12)   # placed before it exists, so frame one is right
        plus.add_updater(lambda m: m.next_to(pulse, P(DOWN, LEFT), buff=0.12))
        c.cue("earns a reward", FadeOut(attempt), MoveAlongPath(pulse, back), rt=0.9, until="earns nothing",
              add=(pulse, plus))   # on screen only from its word, never before

        zero = _t("0", size=24, color=SOFT, weight="BOLD").next_to(checker, P(UP, RIGHT), buff=0.2)
        c.cue("earns nothing", FadeIn(zero, scale=1.4), FadeOut(pulse), FadeOut(plus), rt=0.5)
        plus.clear_updaters()

        c.cue("nudged", model[0].animate.set_stroke(color=TEAL, width=3.0),
              model[1].animate.set_color(TEAL), FadeOut(zero), rt=0.6)

        spinner = Dot(go.get_start(), radius=P(0.1, 0.07), color=TEAL)   # four full turns end where they began
        big = _t("1,000,000", size=30, weight="BOLD").move_to(counter)
        # the spinner rides the FULL circle, so it passes through both nodes: give their boxes a
        # background-coloured fill and keep them in front, so the dot goes behind, not over the words
        for nd in (model, checker):
            nd[0].set_fill(BG, opacity=1.0)
        self.add(spinner)
        self.bring_to_front(model, checker)
        c.cue("millions of times", Rotate(spinner, angle=-4 * TAU, about_point=ctr),
              ReplacementTransform(counter, big), rt=1.4, until="no person")
        self.remove(spinner)

        who = _person(P(0.7, 0.5))
        who.move_to(P(RIGHT * 4.3 + DOWN * 0.9, cg.get_center() + LEFT * 1.2))   # portrait: left of the counter, clear of 1,000,000
        no = Cross(who, stroke_color=CRIMSON, stroke_width=4).scale(0.9)
        nolbl = _cite("no person grading").next_to(who, DOWN, buff=0.15)
        if PORTRAIT:
            nolbl.next_to(who, DOWN, buff=0.08)
        c.cue("no person", FadeIn(who), Create(no), FadeIn(nolbl), rt=0.6)

        name = _t("reinforcement learning with verifiable rewards", size=24, color=SLATE, weight="BOLD")
        short = _t("RLVR", size=22, color=TEAL, weight="BOLD")
        tag = _fit(VGroup(name, short).arrange(P(RIGHT, DOWN), buff=0.3))
        tag.move_to(P(DOWN * 3.0, DOWN * 3.05))
        c.cue("verifiable rewards", Write(tag), rt=1.0)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B04 — DeepSeek-R1: the boxed answer, the rule, the checker as teacher.
# ─────────────────────────────────────────────────────────────────────────────
class B04_DeepSeek(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B04")

        name = _t("DeepSeek-R1", size=34, weight="BOLD")
        src = _cite("Nature, 2025")
        head = VGroup(name, src).arrange(DOWN, buff=0.15)
        head.move_to(P(LEFT * 4.1 + UP * 1.1, UP * 2.55))
        frame = SurroundingRectangle(head, buff=0.3, color=INK, stroke_width=1.6)
        foot = _cite("rule-based rewards for maths and code").to_edge(DOWN, buff=0.75)
        # "trained this way" = with a checker, so it is on screen from the start; it lights up on "simple rule"
        checker = _node("CHECKER", P(2.4, 1.9), P(0.9, 0.55), stroke=TEAL)
        checker.move_to(P(RIGHT * 4.2 + UP * 1.1, DOWN * 2.05))
        c.cue("DeepSeek R1", FadeIn(head), Create(frame), FadeIn(foot), FadeIn(checker), rt=0.7)

        ans_lbl = _cite("final answer")
        val = _t("17", size=34, weight="BOLD")
        box = Rectangle(width=P(1.3, 1.0), height=P(0.95, 0.75), color=SLATE, stroke_width=2.6)
        ans = VGroup(ans_lbl, VGroup(val, box)).arrange(DOWN, buff=0.2)
        ans.move_to(P(UP * 1.1, UP * 0.8))
        c.cue("set format", FadeIn(ans_lbl), FadeIn(val, shift=DOWN * 0.3), Create(box), rt=0.7)

        rule = _card(P(5.4, 3.6), P(0.8, 0.6), stroke=INK)
        rule.move_to(P(DOWN * 1.1, DOWN * 0.75))
        rtxt = _t("rule:  boxed answer = key", size=22).move_to(rule.get_center() + LEFT * P(0.35, 0.3))
        _fit(rtxt, rule.width - 0.8)
        rok = _tick(0.32).move_to(rule.get_right() + LEFT * 0.4)
        c.cue("simple rule", Create(rule), FadeIn(rtxt), Create(rok), Indicate(checker, color=TEAL, scale_factor=1.08),
              rt=0.8)

        teacher = _t("TEACHER", size=22, color=TEAL, weight="BOLD").move_to(checker[1])
        _fit(teacher, checker[0].width - 0.2)
        back = CurvedArrow(checker.get_left() + LEFT * 0.1, frame.get_right() + RIGHT * 0.1,
                           angle=-PI / 3, color=TEAL, stroke_width=3)
        if PORTRAIT:
            back = CurvedArrow(checker.get_left() + LEFT * 0.1, frame.get_left() + LEFT * 0.05,
                               angle=-PI / 2.2, color=TEAL, stroke_width=3)
        c.cue("the teacher", Transform(checker[1], teacher),
              checker[0].animate.set_stroke(width=3.2), Create(back), rt=0.7)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B05 — no answer key: the slot empties; a guessing model fills it.
# ─────────────────────────────────────────────────────────────────────────────
class B05_NoKey(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B05")

        ctr = P(LEFT * 2.9 + DOWN * 0.1, UP * 1.2)
        r = P(1.6, 1.3)
        # MODEL 1.8 x 0.75 (portrait 1.2 x 0.46); the slot / reward model up to 2.6 x 0.9 (portrait 1.55 x 0.55)
        loop = _loop_arcs(ctr, r, P(0.375, 0.6), P(0.45, 0.775))
        pm = ctr + P(LEFT, UP) * r
        pc = ctr + P(RIGHT, DOWN) * r
        model = _node("MODEL", P(1.8, 1.2), P(0.75, 0.46), stroke=SLATE).move_to(pm)
        slot = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=P(2.2, 1.55), height=P(0.8, 0.5)),
                              num_dashes=28).set_stroke(CRIMSON, 2.2).move_to(pc)
        q = _t("?", size=34, color=CRIMSON, weight="BOLD").move_to(pc)
        title = _title("No answer key")
        c.cue("Now take a task", Write(title), Create(loop), FadeIn(model), Create(slot), FadeIn(q), rt=0.9)

        memo = _node("strategy memo", P(3.2, 3.4), P(0.62, 0.42), stroke=INK, size=20)
        memo.move_to(P(RIGHT * 3.7 + UP * 0.9, DOWN * 0.95))
        c.cue("strategy memo", FadeIn(memo, shift=LEFT * 0.3), rt=0.5)

        angry = _node("angry customer", P(3.2, 3.4), P(0.62, 0.42), stroke=INK, size=20)
        angry.next_to(memo, DOWN, buff=P(0.4, 0.22))
        c.cue("angry", FadeIn(angry, shift=LEFT * 0.3), rt=0.5)

        bounce = VGroup(memo, angry)
        xs = VGroup(_xmark(0.24).next_to(memo, P(RIGHT, RIGHT), buff=0.15),
                    _xmark(0.24).next_to(angry, P(RIGHT, RIGHT), buff=0.15))
        if PORTRAIT:   # the cards fill the width here, so the marks sit inside their right ends
            for mk, card in zip(xs, (memo, angry)):
                mk.move_to(card.get_right() + LEFT * 0.3)
        c.cue("Nothing compiles", bounce.animate.shift(P(LEFT * 0.6, UP * 0.25)), rt=0.35)
        self.play(bounce.animate.shift(P(RIGHT * 0.6, DOWN * 0.25)), Create(xs), run_time=_q(0.4))

        rm_box = DashedVMobject(RoundedRectangle(corner_radius=0.12, width=P(2.6, 1.55), height=P(0.9, 0.55)),
                                num_dashes=32).set_stroke(SLATE, 2.4).move_to(pc)
        rm_txt = _fit(_t("REWARD MODEL", size=20, color=SLATE, weight="BOLD"), P(2.4, 1.4)).move_to(pc)
        c.cue("second model", FadeOut(q), ReplacementTransform(slot, rm_box), FadeIn(rm_txt), rt=0.7)

        guess = _cite("a guess at what a person would prefer")
        _fit(guess).move_to([pc[0], ctr[1] - r - 0.45, 0])   # below the loop, never across it
        if PORTRAIT:
            guess.to_edge(DOWN, buff=0.75)
        c.cue("would prefer", FadeIn(guess, shift=UP * 0.15), rt=0.5)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B06 — the proxy is gamed: true score rises, peaks, falls; imitation keeps rising.
# ─────────────────────────────────────────────────────────────────────────────
def _gold(x):
    return 0.8 * x * math.exp(-x / 4.5) / (4.5 * math.exp(-1))


def _proxy(x):
    return 1.05 * (1 - math.exp(-x / 3.5))


class B06_Proxy(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B06")

        ax = Axes(x_range=[0, 10, 2], y_range=[0, 1.1, 0.5],
                  x_length=P(7.6, 3.3), y_length=P(4.2, 3.3), tips=False,
                  axis_config={"color": INK, "stroke_width": 2.0, "include_ticks": False})
        ax.move_to(P(LEFT * 1.4 + DOWN * 0.35, DOWN * 0.45 + RIGHT * 0.12))
        xl = _cite("more optimisation →").next_to(ax, DOWN, buff=0.18)
        yl = _cite("score").rotate(PI / 2).next_to(ax, LEFT, buff=0.15)
        cite = _cite("controlled experiment · Gao, Schulman & Hilton, 2022")
        _fit(cite).to_edge(DOWN, buff=0.65)
        title = _title("A stand-in can be gamed")
        c.cue("And a stand-in", Write(title), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(cite), rt=0.9)

        def key(label, color, dashed):
            ln = Line(ORIGIN, RIGHT * P(0.7, 0.5), color=color, stroke_width=4)
            if dashed:
                ln = DashedLine(ORIGIN, RIGHT * P(0.7, 0.5), color=color, stroke_width=4, dash_length=0.09)
            return VGroup(ln, _t(label, size=20, color=color, weight="BOLD")).arrange(RIGHT, buff=0.2)

        k_true = key("true score", TEAL, False)
        k_prox = key("imitation score", CRIMSON, True)
        if PORTRAIT:
            k_true.move_to(UP * 2.35)
            k_prox.move_to(UP * 1.85)
        else:
            leg = VGroup(k_true, k_prox).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            leg.move_to(RIGHT * 4.5 + UP * 0.85)
            leg.shift(LEFT * max(0.0, leg.get_right()[0] - 6.1))   # inside the 6.3 safe edge
        c.cue("human judgement", FadeIn(k_true), rt=0.5)
        c.cue("imitated it", FadeIn(k_prox), rt=0.5)

        def seg(f, a, b, color, dashed):
            g = ax.plot(f, x_range=[a, b, 0.05], color=color, stroke_width=4.5)
            return DashedVMobject(g, num_dashes=max(4, int((b - a) * 4))) if dashed else g

        rise_t, rise_p = seg(_gold, 0, 3.4, TEAL, False), seg(_proxy, 0, 3.4, CRIMSON, True)
        c.cue("rose", Create(rise_t), Create(rise_p), rt=1.0, until="peaked")

        peak_t, peak_p = seg(_gold, 3.4, 5.6, TEAL, False), seg(_proxy, 3.4, 5.6, CRIMSON, True)
        pk = Dot(ax.c2p(4.5, _gold(4.5)), radius=P(0.09, 0.06), color=TEAL)
        c.cue("peaked", Create(peak_t), Create(peak_p), FadeIn(pk, scale=1.6), rt=0.5, until="then fell")

        fall_t, fall_p = seg(_gold, 5.6, 10, TEAL, False), seg(_proxy, 5.6, 10, CRIMSON, True)
        c.cue("then fell", Create(fall_t), Create(fall_p), rt=1.3)

        full_t = ax.plot(_gold, x_range=[4.5, 10, 0.05])
        full_p = ax.plot(_proxy, x_range=[4.5, 10, 0.05])
        gap = ax.get_area(full_p, x_range=[4.5, 10], bounded_graph=full_t, color=CRIMSON, opacity=0.18)
        glbl = _t("the gap", size=20, color=CRIMSON, weight="BOLD").move_to(ax.c2p(8.6, 0.78))
        c.cue("real thing", FadeIn(gap), FadeIn(glbl), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B07 — the researchers' own words.
# ─────────────────────────────────────────────────────────────────────────────
class B07_Limit(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B07")

        ref = VGroup(_t("Yu et al., 2025", size=22, weight="BOLD"),
                     _cite("RLPR · arXiv 2506.18254")).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        ref.move_to(P(LEFT * 3.9 + UP * 2.55, UP * 2.7))
        refbox = SurroundingRectangle(ref, buff=0.22, color=INK, stroke_width=1.5)
        doms = VGroup(*[_node(t, P(2.6, 1.15), P(0.7, 0.45), stroke=GHOST, size=P(20, 17))
                        for t in ("maths", "code", "everything else")])
        doms.arrange(RIGHT, buff=P(0.4, 0.12)).move_to(P(DOWN * 2.2, DOWN * 2.45))
        c.cue("2025 paper", FadeIn(ref), Create(refbox), LaggedStart(*[Create(d[0]) for d in doms], lag_ratio=0.2),
              rt=0.8)

        quote = _t("“remains largely confined\nto mathematical and\ncode domains”" if PORTRAIT else
                   "“remains largely confined to\nmathematical and code domains”",
                   size=P(38, 34), weight="BOLD", lead=1.0)
        _fit(quote, P(10.8, 3.3)).move_to(P(UP * 0.35, UP * 0.55 + RIGHT * 0.15))
        bar = Line(quote.get_corner(UL) + LEFT * 0.3, quote.get_corner(DL) + LEFT * 0.3,
                   color=SLATE, stroke_width=5)
        c.cue("largely confined", Create(bar), Write(quote), rt=2.6, until="because")

        why = _cite("because RLVR depends on domain-specific verifiers")
        _fit(why, P(2 * XS, 3.5)).next_to(quote, DOWN, buff=P(0.4, 0.3))
        why.move_to([0, why.get_center()[1], 0])   # centred on the frame, not on the nudged quote
        wl, wr = why.get_corner(DL), why.get_corner(DR)
        ul = Line([wl[0], wl[1] - 0.08, 0], [wr[0], wr[1] - 0.08, 0], color=SLATE, stroke_width=2)
        lit = [doms[0][0].animate.set_stroke(color=TEAL, width=2.6), doms[1][0].animate.set_stroke(color=TEAL, width=2.6)]
        labels = [FadeIn(d[1]) for d in doms]
        doms[0][1].set_color(TEAL); doms[1][1].set_color(TEAL); doms[2][1].set_color(SOFT)
        c.cue("checkers built", FadeIn(why), Create(ul), *lit, *labels, rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B08 — even a real checker has blind spots.
# ─────────────────────────────────────────────────────────────────────────────
class B08_Leaky(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B08")

        w, h = P(2.4, 1.5), P(1.3, 0.8)
        o = P(LEFT * 4.5 + UP * 1.3, UP * 2.2)
        # a checker outline with a gap in its right side — the blind spot
        chk = VGroup(Line(o + LEFT * w / 2 + UP * h / 2, o + RIGHT * w / 2 + UP * h / 2),
                     Line(o + RIGHT * w / 2 + UP * h / 2, o + RIGHT * w / 2 + UP * h * 0.1),
                     Line(o + RIGHT * w / 2 + DOWN * h * 0.25, o + RIGHT * w / 2 + DOWN * h / 2),
                     Line(o + RIGHT * w / 2 + DOWN * h / 2, o + LEFT * w / 2 + DOWN * h / 2),
                     Line(o + LEFT * w / 2 + DOWN * h / 2, o + LEFT * w / 2 + UP * h / 2)).set_stroke(TEAL, 2.4)
        chk_t = _t("CHECKER", size=22, color=TEAL, weight="BOLD").move_to(o)
        runs = VGroup(*[_card(P(2.5, 1.15), P(0.8, 1.0), stroke=GHOST) for _ in range(3)])
        runs.arrange(RIGHT, buff=P(0.6, 0.2)).move_to(P(DOWN * 2.35, DOWN * 2.3))
        rl = VGroup(*[_cite(f"run {i + 1}").move_to(r.get_center() + UP * P(0.28, 0.3)) for i, r in enumerate(runs)])
        c.cue("Even a real checker", Create(chk), FadeIn(chk_t), LaggedStart(*[Create(r) for r in runs], lag_ratio=0.15),
              FadeIn(rl), rt=0.8)

        codebox = _card(P(4.6, 3.2), P(2.2, 1.35), stroke=INK).move_to(P(RIGHT * 2.4 + UP * 0.6, UP * 0.3))
        code = _bars(4, P(3.4, 2.4), h=0.11, gap=P(0.28, 0.15), color=INK).move_to(codebox.get_center() + LEFT * 0.2)
        track = _card(P(4.6, 3.2), 0.22, stroke=TEAL, width=1.4).next_to(codebox, UP, buff=0.18)
        fill = Rectangle(width=track.width, height=0.22, stroke_width=0, fill_color=TEAL,
                         fill_opacity=1.0).move_to(track)
        pas = _t("tests passed", size=20, color=TEAL, weight="BOLD").next_to(track, UP, buff=0.12)
        c.cue("pass code", Create(codebox), FadeIn(code), Create(track), GrowFromEdge(fill, LEFT), FadeIn(pas), rt=0.8)

        bad = Rectangle(width=code[2].width, height=0.2, stroke_width=0, fill_color=CRIMSON,
                        fill_opacity=0.35).move_to(code[2])
        wx = _xmark(0.26).next_to(codebox, P(RIGHT, RIGHT), buff=0.18).align_to(code[2], UP)
        if PORTRAIT:
            wx.move_to(codebox.get_right() + LEFT * 0.25 + (code[2].get_center()[1] - codebox.get_center()[1]) * UP)
        c.cue("still wrong", FadeIn(bad), Create(wx), rt=0.6)

        minis = VGroup(*[VGroup(_bars(3, P(1.1, 0.5), h=0.07, gap=0.08, color=INK),
                                _tick(P(0.26, 0.18))).arrange(RIGHT, buff=0.15).move_to(r.get_center() + DOWN * P(0.15, 0.15))
                         for r in runs])
        c.cue("every time", LaggedStart(*[FadeIn(m, shift=UP * 0.15) for m in minis], lag_ratio=0.35),
              *[r.animate.set_stroke(color=TEAL) for r in runs], rt=1.0)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B09 — the lens: don't ask how smart; ask whether there's an answer key.
# ─────────────────────────────────────────────────────────────────────────────
def _rows():
    rows = []
    for lbl, key, arrow_len, col, out in (("task", True, P(4.2, 1.35), TEAL, "fast progress"),
                                          ("task", False, P(1.6, 0.5), SOFT, "slower")):
        card = _node(lbl, P(1.7, 0.95), P(0.8, 0.5), stroke=INK, size=20)
        mark = _node("checker" if key else "?", P(1.7, 0.95), P(0.8, 0.5),
                     stroke=TEAL if key else CRIMSON, size=20)
        row = VGroup(card, mark).arrange(RIGHT, buff=P(0.4, 0.15))
        rows.append((row, col, arrow_len, out))
    return rows


class B09_Lens(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B09")

        news = _card(P(10.0, 3.8), P(1.2, 0.95), stroke=INK).move_to(P(UP * 2.25, UP * 2.55))
        eyebrow = _t("AI NEWS", size=18, color=SOFT, weight="BOLD").move_to(news.get_corner(UL) + RIGHT * 0.7 + DOWN * 0.25)
        hl = _bars(2, P(7.6, 2.8), h=0.12, gap=0.14, color=GHOST, widths=[1.0, 0.7]).move_to(news.get_center() + DOWN * 0.12)
        spec = _rows()
        placed = VGroup()
        for i, (row, col, L, out) in enumerate(spec):
            row.move_to(P(LEFT * 3.9 + DOWN * (0.95 + 1.35 * i), LEFT * 0.85 + DOWN * (0.85 + 1.35 * i)))
            placed.add(row)
        c.cue("So here's a useful", Create(news), FadeIn(eyebrow), FadeIn(hl),
              *[FadeIn(r[0]) for r in placed], rt=0.8)   # task cards only; the mark arrives on its word

        q1 = _fit(_t("how smart is the model?", size=30, weight="BOLD"), 2 * XS - 0.7).move_to(P(UP * 0.6, UP * 1.1))
        c.cue("how smart", FadeIn(q1, shift=UP * 0.15), rt=0.5)
        # greyed out with a cross beside it — a line THROUGH the text fails Gate B (label on a line)
        strike = _xmark(P(0.34, 0.24)).next_to(q1, RIGHT, buff=0.2)
        c.cue("model is", Create(strike), q1.animate.set_color(SOFT), rt=0.4)

        q2 = _t("does the task have an answer key?" if not PORTRAIT else "does the task have\nan answer key?",
                size=30, color=TEAL, weight="BOLD")
        _fit(q2).move_to(q1)
        c.cue("answer key", FadeOut(VGroup(q1, strike), shift=UP * 0.2), FadeIn(q2, shift=UP * 0.2), rt=0.6)

        arrows = []
        for row, (_, col, L, out) in zip(placed, spec):
            a = Arrow(row.get_right(), row.get_right() + RIGHT * L, buff=0.15, color=col, stroke_width=4,
                      max_tip_length_to_length_ratio=P(0.12, 0.3))
            lab = _t(out, size=20, color=col, weight="BOLD").next_to(a, P(RIGHT, DOWN), buff=0.15)
            if PORTRAIT:
                lab.next_to(a, DOWN, buff=0.06).align_to(a, LEFT)
            arrows.append(VGroup(a, lab))
        c.cue("reliable", FadeIn(placed[0][1]), GrowArrow(arrows[0][0]), FadeIn(arrows[0][1]), rt=0.8)
        c.cue("nobody can", FadeIn(placed[1][1]), GrowArrow(arrows[1][0]), FadeIn(arrows[1][1]), rt=0.6)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B10 — a lens, not a law: some skill may carry; how much is open.
# ─────────────────────────────────────────────────────────────────────────────
class B10_NotALaw(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B10")

        spec = _rows()
        placed = VGroup()
        for i, (row, col, L, out) in enumerate(spec):
            row.move_to(P(LEFT * 3.9 + DOWN * (0.35 + 1.35 * i), DOWN * (-0.15 + 1.5 * i)))
            placed.add(row)
        self.add(placed)

        if not PORTRAIT:
            # landscape opens where B09 ended: both rows WITH their outcome arrows
            outs = []
            for row, (_, col, L, out) in zip(placed, spec):
                a = Arrow(row.get_right(), row.get_right() + RIGHT * L, buff=0.15, color=col, stroke_width=4,
                          max_tip_length_to_length_ratio=0.12)
                lab = _t(out, size=20, color=col, weight="BOLD")
                lab.next_to(a, RIGHT if col == TEAL else DOWN, buff=0.15)
                if col != TEAL:
                    lab.align_to(a, LEFT)
                outs.append(VGroup(a, lab))
            self.add(*outs)

        head = _title("a lens, not a law", size=34)
        lr = P(2.15, 1.55)
        lens = Circle(radius=lr, color=SLATE, stroke_width=3.0).move_to(placed.get_center())
        lc = placed.get_center()
        rim = [lc[0] + lr * math.cos(-PI / 4), lc[1] + lr * math.sin(-PI / 4), 0]
        handle = Line(rim, [rim[0] + P(0.64, 0.35), rim[1] - P(0.64, 0.35), 0],
                      color=SLATE, stroke_width=6)
        c.cue("a lens", Write(head), Create(lens), Create(handle), rt=0.9)

        if PORTRAIT:
            a, b = placed[0].get_right() + RIGHT * 0.15, placed[1].get_right() + RIGHT * 0.15
            carry = CurvedArrow(a, b + UP * 0.05, angle=-PI / 2, color=TEAL, stroke_width=3)
            tail_start = b + RIGHT * 0.1
            dotted = DashedLine(tail_start, tail_start + RIGHT * 0.4, color=SOFT, stroke_width=3, dash_length=0.08)
        else:
            # from under the fast arrow down to the slow arrow's tip; then the slow arrow's
            # possible extension, dotted, out to where the fast one reached
            fast_tip, slow_tip = outs[0][0].get_end(), outs[1][0].get_end()
            carry = CurvedArrow([fast_tip[0] - 0.9, fast_tip[1] - 0.25, 0], [slow_tip[0] + 0.3, slow_tip[1] + 0.2, 0],
                                angle=-PI / 3, color=TEAL, stroke_width=3)
            dotted = DashedLine([slow_tip[0] + 0.1, slow_tip[1], 0], [fast_tip[0], slow_tip[1], 0],
                                color=SOFT, stroke_width=3, dash_length=0.08)
        c.cue("carry some skill", Create(carry), rt=0.8)

        qm = _t("how much?", size=22, color=SOFT, weight="BOLD").next_to(dotted, P(RIGHT, RIGHT), buff=0.15)
        if PORTRAIT:
            qm.next_to(placed, DOWN, buff=0.55)
        c.cue("still being measured", Create(dotted), FadeIn(qm), rt=0.8)
        c.finish()


# ─────────────────────────────────────────────────────────────────────────────
#  B11 — outro card (silent, 7 s).
# ─────────────────────────────────────────────────────────────────────────────
class B11_Outro(Scene):
    def construct(self):
        self.camera.background_color = BG
        c = Clock(self, "B11")

        ax_, ay_ = XS - 0.15, 3.28
        anchors = VGroup(*[Dot(point=[sx * ax_, sy * ay_, 0], radius=0.022, color=GHOST)
                           for sx in (-1, 1) for sy in (-1, 1)])
        eyebrow = _t("HUMANITARIANS AI", size=19, color=TEAL, weight="BOLD").move_to(UP * P(2.35, 2.2))
        c.hold(FadeIn(anchors), FadeIn(eyebrow), rt=0.6)

        last = _t("The Answer Key", size=P(46, 40), weight="BOLD")
        dot = _t(".", size=P(46, 40), color=CRIMSON, weight="BOLD")
        dot.next_to(last, RIGHT, buff=0.04).align_to(last, DOWN)
        head = VGroup(last, dot).move_to(UP * P(1.0, 1.1))
        sub = _fit(_cite("why AI improves fastest where it can be checked", size=20), 2 * XS - 0.2)
        sub.next_to(head, DOWN, buff=0.35)
        c.hold(FadeIn(head, shift=UP * 0.25), FadeIn(sub), rt=1.0)

        rule = Line(LEFT * P(1.6, 1.1), RIGHT * P(1.6, 1.1), stroke_width=2.6, color=CRIMSON).move_to(DOWN * P(0.75, 0.55))
        handle = _t("@HumanitariansAI", size=32, color=INK).move_to(DOWN * P(1.7, 1.4))
        disc = _cite("Narration: AI voice (Kokoro am_onyx)").move_to(DOWN * P(2.7, 2.4))
        c.hold(Create(rule), rt=0.6)
        c.hold(FadeIn(handle), FadeIn(disc), rt=0.7)
        c.finish()
