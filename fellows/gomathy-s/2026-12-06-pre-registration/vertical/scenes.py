"""scenes.py — portrait (9:16) Manim scenes for pre-registration/vertical.

Rendered by run.sh at 2160x3840 → frame is 4.5 x 8 units.
Patterns from insider-buying-noise/vertical (passed final): cream #FAF9F5,
ink #3D3929, INK ONLY — no terracotta text or fills. EB Garamond on every
Text. GHOST for shapes only. Math is MathTex; ≈ glyph scaled to APPROX_K
(GATE T glyph-fragment note). Every label >= size 32 and inside the
title-safe box (y between -2.85 and 3.4). Same text and facts as ../scenes.py.
"""
from manim import *
import numpy as np

BG    = ManimColor("#FAF9F5")
INK   = ManimColor("#3D3929")
SOFT  = ManimColor("#6E6A57")   # >= 4.5:1 on cream
GHOST = ManimColor("#A8A491")   # shapes only
CARD  = ManimColor("#FFFFFF")

# Portrait sync: Manim CE takes pixel dims from -r W,H but leaves frame_width
# at the 16:9 default (14.22).
try:
    _pw, _ph = config.pixel_width, config.pixel_height
    if _pw and _ph and abs(config.frame_width - config.frame_height * _pw / _ph) > 0.01:
        config.frame_width = config.frame_height * (_pw / _ph)
except Exception:
    pass

SAFE_W = 3.9
APPROX_K = 0.58

DUR = {"B01": 4.13, "B02": 4.61, "B03": 4.32, "B05": 5.23, "B06": 6.38, "B08": 4.63, "B11": 5.38}
T06 = (1.0, 3.7, 4.6)   # B06 station cues; synced to ../scenes.py

ALPHA, K = 0.05, 20
P_ANY = 1 - (1 - ALPHA) ** K
assert abs(P_ANY - 0.641514) < 1e-6 and round(P_ANY, 2) == 0.64
N_OUT, N_OUTLIER, N_TEST = 3, 2, 2
N_PATHS = N_OUT * N_OUTLIER * N_TEST
assert N_PATHS == 12


def _label(text, size=32, color=None, weight=None, fit=True, max_w=SAFE_W):
    m = 4 if len(text) * size < 1100 else 2
    kw = {"font_size": size * m, "color": color or INK, "font": "EB Garamond"}
    if weight:
        kw["weight"] = weight
    t = Text(text, **kw).scale(1 / m)
    if fit and t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


def _stack(lines, size, weight=None, color=None, buff=0.14, aligned_edge=None):
    ts = [_label(l, size=size, weight=weight, color=color, fit=False) for l in lines]
    g = VGroup(*ts).arrange(DOWN, buff=buff, **({"aligned_edge": aligned_edge} if aligned_edge is not None else {}))
    if g.width > SAFE_W:
        g.scale_to_fit_width(SAFE_W)
    return g


def _approx(lhs, rhs, size):
    m = MathTex(lhs, r"\approx", rhs, font_size=size, color=INK)
    m[1].scale(APPROX_K, about_point=m[1].get_center())
    m.arrange(RIGHT, buff=0.1)
    for part in m:
        part.set_y(m[-1].get_center()[1])
    return m


def _check(c, s=0.14, color=INK, width=5):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [c + [-s, 0.0, 0], c + [-s * 0.3, -s * 0.75, 0], c + [s, s * 0.8, 0]])


def _cross(c, s=0.13, color=INK, width=5):
    return VGroup(Line(c + [-s, -s, 0], c + [s, s, 0], color=color, stroke_width=width),
                  Line(c + [-s, s, 0], c + [s, -s, 0], color=color, stroke_width=width))


# Audio-clock helpers, attached to Scene so every class stays `(Scene)`
# (run.sh only discovers scene classes whose base is literally Scene).
def _p(self, *anims, rt=0.5, **kw):
    self.play(*anims, run_time=rt, **kw)
    self.t = getattr(self, "t", 0.0) + rt


def _w(self, d):
    self.wait(d)
    self.t = getattr(self, "t", 0.0) + d


def _finish(self, total):
    # End on the frame compile expects: render_duration_s = ceil(audio * fps) / fps.
    # Stopping at the raw audio length leaves the clip one frame short; compile does
    # not pad it, so picture drifts ahead of sound and the master's tail is cut.
    # renderer.time advances per frame written. The closing wait is static, and
    # Manim writes a static wait as int(d * fps) frozen frames: k/24 can truncate
    # to k-1, so ask for k + 0.5 frames, which truncates to exactly k.
    import math
    want = math.ceil(total * 24 - 1e-8)
    done = round(self.renderer.time * 24)
    self.wait((max(3, want - done) + 0.5) / 24)


Scene.p, Scene.w, Scene.finish = _p, _w, _finish


class B01_HesitantWriter(Scene):
    """'Pre-registration is' / 'extra paperwork.' types in, dims and
    backspaces out; 'writing your plan' / 'down before you' / 'see the data.'
    types in. AI narration disclosure at the foot for the whole beat.
    ~4.1s (audio 4.13s)."""

    def construct(self):
        self.camera.background_color = BG

        size = 42
        line1 = _label("Pre-registration is", size=size, fit=False)
        wrong = VGroup(_label("extra", size=size, fit=False), _label("paperwork.", size=size, fit=False))
        right = VGroup(*[_label(t, size=size, fit=False)
                         for t in ("writing your", "plan down", "before you see", "the data.")])
        allw = max(line1.width, *[t.width for t in [*wrong, *right]])
        k = min(1.0, 3.8 / allw)
        for t in (line1, *wrong, *right):
            t.scale(k)
        gap = 0.3
        line1.move_to(UP * 2.0)
        for grp in (wrong, right):
            grp.arrange(DOWN, buff=gap, aligned_edge=LEFT)
            grp.next_to(line1, DOWN, buff=gap, aligned_edge=LEFT)
        left_x = -allw * k / 2
        for t in (line1, wrong, right):
            t.shift(RIGHT * (left_x - t.get_left()[0]))
        dy = 1.05 - VGroup(line1, right).get_center()[1]
        for t in (line1, wrong, right):
            t.shift(UP * dy)

        note = _stack(["Narration: AI voice", "(Kokoro)"], size=32, color=SOFT,
                      buff=0.08).move_to(DOWN * 2.4)   # inside GATE T safe line (y ≈ −2.88)
        self.add(note)

        self.w(0.3)
        self.p(AddTextLetterByLetter(line1), rt=0.45)
        self.p(AddTextLetterByLetter(wrong[0]), rt=0.25)
        self.p(AddTextLetterByLetter(wrong[1]), rt=0.3)
        self.w(0.25)
        self.p(wrong.animate.set_color(SOFT), rt=0.2)
        self.p(RemoveTextLetterByLetter(wrong[1]), rt=0.2)
        self.p(RemoveTextLetterByLetter(wrong[0]), rt=0.15)
        for t in right:
            self.p(AddTextLetterByLetter(t), rt=0.3)
        self.finish(DUR["B01"])


class B02_ForkingPaths(Scene):
    """'Many Ways to Analyze': one data set → 3 scores → keep/drop outliers
    → 2 tests each = 12 analyses (dots); one dot boxed, 'one hits p < 0.05'.
    ~4.6s (audio 4.61s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _stack(["Many Ways", "to Analyze"], size=44, weight="BOLD", buff=0.1).move_to(UP * 2.7)
        root_t = _label("One data set", size=36, weight="BOLD")
        root_b = RoundedRectangle(width=2.5, height=0.62, corner_radius=0.1, color=INK,
                                  stroke_width=3, fill_color=CARD, fill_opacity=1)
        root = VGroup(root_b, root_t).move_to(UP * 1.62)

        XS = [-1.1, 0.25, 1.45]
        top, bot = 1.0, -1.38
        leaf_ys = [top - i * (top - bot) / (N_PATHS - 1) for i in range(N_PATHS)]
        mid_ys = [(leaf_ys[2 * i] + leaf_ys[2 * i + 1]) / 2 for i in range(N_OUT * N_OUTLIER)]
        out_ys = [(mid_ys[2 * i] + mid_ys[2 * i + 1]) / 2 for i in range(N_OUT)]

        BOXW = (1.35, 0.95)                       # fixed box widths: score, outlier columns

        def node(txt, x, y, w):
            t = _label(txt, size=32, max_w=w - 0.12)
            b = RoundedRectangle(width=w, height=0.42, corner_radius=0.08, color=INK,
                                 stroke_width=2.5, fill_color=CARD, fill_opacity=1)
            return VGroup(b, t).move_to([x, y, 0])

        outs = VGroup(*[node(f"Score {c}", XS[0], y, BOXW[0]) for c, y in zip("ABC", out_ys)])
        mids = VGroup(*[node("keep" if i % 2 == 0 else "drop", XS[1], y, BOXW[1]) for i, y in enumerate(mid_ys)])
        leaves = VGroup(*[Dot([XS[2], y, 0], radius=0.075, color=INK) for y in leaf_ys])

        # Edge endpoints from fixed geometry, not text widths (GATE A stub lesson).
        def ln(x0, y0, x1, y1):
            return Line([x0, y0, 0], [x1, y1, 0], color=GHOST, stroke_width=2.5)

        SPX = -1.9                                # spine x, just inside the safe edge
        e1 = VGroup(ln(-1.25, 1.62, SPX, 1.62), ln(SPX, 1.62, SPX, out_ys[-1]),
                    *[ln(SPX, y, XS[0] - BOXW[0] / 2, y) for y in out_ys])
        e2 = VGroup(*[ln(XS[0] + BOXW[0] / 2, out_ys[j // N_OUTLIER], XS[1] - BOXW[1] / 2, y)
                      for j, y in enumerate(mid_ys)])
        e3 = VGroup(*[ln(XS[1] + BOXW[1] / 2, mid_ys[j // N_TEST], XS[2], y) for j, y in enumerate(leaf_ys)])

        lucky = leaves[7]
        ring = Circle(radius=0.18, color=INK, stroke_width=5).move_to(lucky)
        count = _stack([f"{N_OUT} scores × {N_OUTLIER} outlier rules", f"× {N_TEST} tests = {N_PATHS} analyses"],
                       size=32, weight="BOLD", buff=0.06).move_to(DOWN * 1.95)
        hit = VGroup(_label("One hits", size=34), MathTex(r"p < 0.05", font_size=44, color=INK))
        hit.arrange(RIGHT, buff=0.2).move_to(DOWN * 2.6)

        self.p(FadeIn(title), FadeIn(root), rt=0.45)
        self.p(Create(e1), FadeIn(outs), rt=0.5)
        self.p(Create(e2), FadeIn(mids), rt=0.5)
        self.p(Create(e3), FadeIn(leaves), rt=0.5)
        self.p(FadeIn(count, shift=UP * 0.1), rt=0.35)
        self.w(0.35)
        self.p(Create(ring), FadeIn(hit), rt=0.45)
        self.finish(DUR["B02"])


class B03_TwentyTests(Scene):
    """'Twenty Tests on Pure Noise': 4 x 5 tiles; typeset
    P(at least one passes) = 1 − 0.95^20 ≈ 0.64 on two lines, 0.64 boxed;
    one tile fills; assumption footer. ~4.3s (audio 4.32s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _stack(["Twenty Tests", "on Pure Noise"], size=44, weight="BOLD", buff=0.1).move_to(UP * 2.7)
        tiles = VGroup(*[RoundedRectangle(width=0.46, height=0.46, corner_radius=0.08, color=INK,
                                          stroke_width=3) for _ in range(K)])
        tiles.arrange_in_grid(4, 5, buff=0.13).move_to(UP * 0.78)
        hit = tiles[13].copy().set_fill(INK, opacity=1)

        l1 = MathTex(r"P(\text{at least one passes})", font_size=40, color=INK)
        if l1.width > SAFE_W:
            l1.scale_to_fit_width(SAFE_W)
        l2 = _approx(r"= 1 - 0.95^{20}", r"0.64", 48)
        if l2.width > 3.45:                       # leave room for the ring inside ±1.95
            l2.scale_to_fit_width(3.45)
        eq = VGroup(l1, l2).arrange(DOWN, buff=0.25).move_to(DOWN * 1.08)
        ring = SurroundingRectangle(l2[2], color=INK, stroke_width=5, buff=0.12, corner_radius=0.08)
        foot = _stack(["Assumes 20 independent", "tests, no real effect,", "α = 0.05 each"],
                      size=32, color=SOFT, buff=0.08).move_to(DOWN * 2.4)

        self.p(FadeIn(title), Create(tiles), FadeIn(foot), rt=0.6)
        self.p(Write(l1), Write(l2[0]), rt=0.9)
        self.w(0.3)
        self.p(Write(l2[1:]), rt=0.5)
        self.p(Create(ring), FadeIn(hit), rt=0.4)
        self.finish(DUR["B03"])


class B05_StudyApp(Scene):
    """'A Simple Plan' (constructed example): plan sheet — question,
    outcome, test — stamp 'Registered before any scores'; note 'Anything
    else is labeled exploratory'. ~5.2s (audio 5.23s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("A Simple Plan", size=44, weight="BOLD").move_to(UP * 3.07)
        tag = _label("Constructed example", size=32, color=SOFT).move_to(UP * 2.55)

        def field(name, lines):
            return VGroup(_label(name, size=32, color=SOFT),
                          *[_label(l, size=32, fit=False) for l in lines]).arrange(DOWN, buff=0.04,
                                                                                    aligned_edge=LEFT)
        def lines(*ls, bold=False):
            return VGroup(*[_label(l, size=32, weight="BOLD" if bold else None, fit=False) for l in ls]).arrange(
                DOWN, buff=0.1, aligned_edge=LEFT)
        rows = VGroup(lines("Does a study app", "raise exam scores?", bold=True),
                      lines("Outcome: final", "exam score"),
                      lines("Test: two-sided", "t-test, α = 0.05"))
        rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        SHEET_TOP, SHEET_H = 2.25, 4.15
        sheet = RoundedRectangle(width=3.95, height=SHEET_H, corner_radius=0.12, color=INK, stroke_width=3,
                                 fill_color=CARD, fill_opacity=1).move_to([0, SHEET_TOP - SHEET_H / 2, 0])
        rows.next_to(sheet.get_corner(UL), DR, buff=0.2)

        stamp = _stack(["Registered before", "any scores"], size=34, weight="BOLD", buff=0.06)
        stamp_b = RoundedRectangle(width=stamp.width + 0.3, height=stamp.height + 0.25, corner_radius=0.08,
                                   color=INK, stroke_width=4)
        stamp_g = VGroup(stamp_b, stamp).move_to(DOWN * 1.33)   # inside the sheet's foot
        side = _stack(["Anything else is", "labeled exploratory"], size=34, buff=0.08).move_to(DOWN * 2.45)

        self.p(FadeIn(title), FadeIn(tag), Create(sheet), rt=0.5)
        self.p(FadeIn(rows[0], shift=RIGHT * 0.1), rt=0.45)
        self.w(0.35)
        self.p(FadeIn(rows[1], shift=RIGHT * 0.1), rt=0.4)
        self.p(FadeIn(rows[2], shift=RIGHT * 0.1), rt=0.4)
        self.w(0.4)
        self.p(FadeIn(stamp_g, scale=1.1), rt=0.4)
        self.w(0.3)
        self.p(FadeIn(side), rt=0.5)
        self.finish(DUR["B05"])


class B06_MycroftTimeline(Scene):
    """'Mycroft: Rules First' vertical timeline, three stations: Rules 1–6
    before any price (Nov 4–5, 2026); later rules (7–14, incl. commit
    9a21a37) before any return was viewed; backtest not yet run."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("Mycroft: Rules First", size=42, weight="BOLD").move_to(UP * 3.05)
        AX = -1.6
        YS = [2.5, 1.0, -1.8]
        axis = Line([AX, 2.55, 0], [AX, -2.6, 0], color=GHOST, stroke_width=4)
        events = [("Nov 4–5, 2026", ["Rules 1–6:", "before any price"], []),
                  ("Nov 9 – Dec 5", ["Later rules:", "before any return", "was viewed"],
                   ["Rules 7–14, incl.", "commit 9a21a37"]),
                  ("Now", ["Backtest:", "not yet run"], [])]
        groups = []
        for (date, lines, notes), y in zip(events, YS):
            dot = Dot([AX, y, 0], radius=0.11, color=INK)
            parts = [_label(date, size=32, color=SOFT, fit=False)]
            parts += [_label(t, size=38, weight="BOLD" if i == 0 else None, fit=False)
                      for i, t in enumerate(lines)]
            parts += [_label(t, size=32, color=SOFT, fit=False) for t in notes]
            txt = VGroup(*parts).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            if txt.width > 3.2:
                txt.scale_to_fit_width(3.2)
            txt.move_to([AX + 0.3 + txt.width / 2, y - txt.height / 2 + 0.17, 0])
            groups.append(VGroup(dot, txt))

        self.p(FadeIn(title), Create(axis), rt=0.55)
        self.w(T06[0] - self.t)
        self.p(FadeIn(groups[0], shift=LEFT * 0.1), rt=0.5)
        self.w(T06[1] - self.t)
        self.p(FadeIn(groups[1], shift=LEFT * 0.1), rt=0.5)
        self.w(T06[2] - self.t)
        self.p(FadeIn(groups[2], shift=LEFT * 0.1), rt=0.5)
        self.finish(DUR["B06"])


class B08_DoesDoesnt(Scene):
    """'Does' / 'Doesn't' stacked: 'Stop every change' first, 'Make every
    change visible' boxed, the Mycroft amendment chip, then the other rows.
    ~4.6s (audio 4.63s)."""

    def construct(self):
        self.camera.background_color = BG

        LX = -1.75

        def head(t, y):
            return _label(t, size=44, weight="BOLD").move_to([0, y, 0])

        def row(lines, y, good, bold=False):
            # y = centre of the FIRST line; fixed geometry (GATE A stub lesson).
            t = VGroup(*[_label(s, size=32, weight="BOLD" if bold else None, fit=False) for s in lines])
            t.arrange(DOWN, buff=0.04, aligned_edge=LEFT)
            c = np.array([LX, y, 0])
            mark = _check(c) if good else _cross(c)
            t.next_to(mark, RIGHT, buff=0.18)
            t.shift(UP * (y - t[0].get_center()[1]))
            return VGroup(mark, t)

        h1 = head("Does", 3.18)
        does = [row(["Make every change", "visible"], 2.53, True, bold=True),
                row(["Separate planned", "from unplanned"], 1.62, True)]
        h2 = head("Doesn't", 0.62)
        dont = [row(["Stop every change"], 0.07, False, bold=True),
                row(["Forbid exploring"], -0.41, False),
                row(["Guarantee a", "true result"], -0.89, False)]
        ring = SurroundingRectangle(does[0], color=INK, stroke_width=4, buff=0.08, corner_radius=0.08)
        chip_t = _stack(["Mycroft:", "1 amendment (Rule 8),", "reason logged"], size=32, buff=0.04)
        if chip_t.width > 3.3:
            chip_t.scale_to_fit_width(3.3)
        chip_b = RoundedRectangle(width=chip_t.width + 0.4, height=chip_t.height + 0.16, corner_radius=0.12,
                                  color=GHOST, stroke_width=3, fill_color=CARD, fill_opacity=1)   # GHOST: an INK ring reads as a text run to GATE T §8.6b
        chip = VGroup(chip_b, chip_t).move_to(DOWN * 2.16)   # text stays above y ≈ −2.88

        # Cues from B08 word timing: "stop changes" 0.30, "shows them" 1.54, "Mycroft" 2.70 s.
        # Rows and the empty chip frame land by ~2.3 s (mid-beat fill); chip text on "Mycroft".
        self.p(FadeIn(h1), FadeIn(h2), rt=0.3)
        self.p(FadeIn(dont[0], shift=LEFT * 0.1), rt=0.35)
        self.w(1.3 - self.t)
        self.p(FadeIn(does[0], shift=RIGHT * 0.1), rt=0.35)
        self.p(Create(ring), FadeIn(chip_b), rt=0.25)
        self.p(LaggedStart(FadeIn(does[1]), FadeIn(dont[1]), FadeIn(dont[2]), lag_ratio=0.15), rt=0.35)
        self.w(2.7 - self.t)
        self.p(FadeIn(chip_t, shift=UP * 0.05), rt=0.35)
        self.finish(DUR["B08"])


class B11_OutroCard(Scene):
    """Portrait title card standing in for the landscape OutroSeries (no
    OutroSeries916). Eyebrow '@HumanitariansAI', the title, ink underline;
    'Narration: AI voice (Kokoro)' in soft ink for the whole beat.
    ~5.4s (audio 5.38s)."""

    def construct(self):
        self.camera.background_color = BG

        eyebrow = _label("@HumanitariansAI", size=34, color=SOFT, weight="BOLD")
        line = _stack(["Why You Decide", "the Rules Before", "You See", "the Results"], size=50, buff=0.18)
        group = VGroup(eyebrow, line).arrange(DOWN, buff=0.55).move_to(UP * 0.35)
        underline = Line(LEFT * 0.75, RIGHT * 0.75, color=INK, stroke_width=5)
        underline.next_to(line, DOWN, buff=0.4)
        note = _stack(["Narration: AI voice", "(Kokoro)"], size=32, color=SOFT,
                      buff=0.08).move_to(DOWN * 2.4)   # inside GATE T safe line (y ≈ −2.88)

        self.add(note)
        self.p(FadeIn(eyebrow, shift=UP * 0.1), rt=0.5)
        self.w(0.5)
        self.p(FadeIn(line, shift=UP * 0.1), rt=0.7)
        self.w(0.4)
        self.p(Create(underline), rt=0.7)
        self.finish(DUR["B11"])
