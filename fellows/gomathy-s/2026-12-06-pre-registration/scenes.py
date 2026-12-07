"""scenes.py — Manim scenes for pre-registration (16:9).

Patterns reused from insider-buying-noise (passed final): cream #FAF9F5, ink
#3D3929, INK ONLY — no terracotta text or fills (GATE T §8.3). Explicit EB
Garamond on every Text via _label() (4x layout). GHOST is for shapes only,
never text. Math is MathTex. Marks (checks, crosses) are drawn, not glyphs.
Every Mycroft fact below is from PRE_REGISTRATION.md at mycroft-work commit
9a21a37 (or status.md at HEAD 2c52d54); see SOURCES.md.
Each scene ends on finish(T) so its length matches mp3/timings.json.
"""
from manim import *
import numpy as np

BG    = ManimColor("#FAF9F5")   # claude cream
INK   = ManimColor("#3D3929")   # warm ink — all text and fills
SOFT  = ManimColor("#6E6A57")   # secondary text (>= 4.5:1 on cream)
GHOST = ManimColor("#A8A491")   # shapes only
CARD  = ManimColor("#FFFFFF")

SAFE_W = 12.4                   # usable width inside the 14.22-unit frame

# ---- audio clock (mp3/timings.json, Kokoro af_bella @ 1.08) ------------------
DUR = {"B01": 4.13, "B02": 4.61, "B03": 4.32, "B05": 5.23, "B06": 6.38, "B08": 4.63, "B11": 5.38}
# B06 station cue times (s), set from the B06 narration's word timing after re-voicing.
T06 = (1.0, 3.7, 4.6)

# ---- B03 arithmetic (evidence/twenty_tests.py) -------------------------------
ALPHA, K = 0.05, 20
P_ANY = 1 - (1 - ALPHA) ** K
assert abs(P_ANY - 0.641514) < 1e-6 and round(P_ANY, 2) == 0.64

# ---- B02 tree -----------------------------------------------------------------
N_OUT, N_OUTLIER, N_TEST = 3, 2, 2
N_PATHS = N_OUT * N_OUTLIER * N_TEST
assert N_PATHS == 12


def _label(text, size=32, color=None, weight=None, fit=True, max_w=SAFE_W):
    # Lay out at 4x then scale down: Pango kerning at small sizes collapses
    # word spaces; the big layout keeps them. Long lines at 4x wrap, so 2x there.
    m = 4 if len(text) * size < 1100 else 2
    kw = {"font_size": size * m, "color": color or INK, "font": "EB Garamond"}
    if weight:
        kw["weight"] = weight
    t = Text(text, **kw).scale(1 / m)
    if fit and t.width > max_w:
        t.scale_to_fit_width(max_w)
    return t


def _check(center, s=0.22, color=INK, width=6):
    c = center
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(
        [c + [-s, 0.0, 0], c + [-s * 0.3, -s * 0.75, 0], c + [s, s * 0.8, 0]])


def _cross(center, s=0.2, color=INK, width=6):
    c = center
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
    """Beat 2 BLUF, hesitant writer. 'Pre-registration is' / 'extra
    paperwork.' types in; the second line dims and backspaces out; 'writing
    your plan down' / 'before you see the data.' types in its place. The AI
    narration disclosure sits at the foot for the whole beat.
    ~4.1s (audio 4.13s, incl. 0.8s lead silence)."""

    def construct(self):
        self.camera.background_color = BG

        line1 = _label("Pre-registration is", size=72, fit=False)
        wrong = _label("extra paperwork.", size=72, fit=False)
        right = VGroup(_label("writing your plan down", size=72, fit=False),
                       _label("before you see the data.", size=72, fit=False))
        allw = max(line1.width, wrong.width, *[t.width for t in right])
        k = min(1.0, 11.6 / allw)
        for t in (line1, wrong, *right):
            t.scale(k)
        gap = 0.45
        line1.move_to(UP * 1.4)
        wrong.next_to(line1, DOWN, buff=gap, aligned_edge=LEFT)
        right.arrange(DOWN, buff=gap, aligned_edge=LEFT)
        right.next_to(line1, DOWN, buff=gap, aligned_edge=LEFT)
        left_x = -allw * k / 2
        for t in (line1, wrong, right):
            t.shift(RIGHT * (left_x - t.get_left()[0]))
        dy = 0.35 - VGroup(line1, right).get_center()[1]
        for t in (line1, wrong, right):
            t.shift(UP * dy)

        note = _label("Narration: AI voice (Kokoro)", size=36, color=SOFT).move_to(DOWN * 2.7)
        self.add(note)

        self.w(0.3)
        self.p(AddTextLetterByLetter(line1), rt=0.45)
        self.p(AddTextLetterByLetter(wrong), rt=0.5)
        self.w(0.3)
        self.p(wrong.animate.set_color(SOFT), rt=0.2)
        self.p(RemoveTextLetterByLetter(wrong), rt=0.35)
        self.p(AddTextLetterByLetter(right[0]), rt=0.65)
        self.p(AddTextLetterByLetter(right[1]), rt=0.6)
        self.finish(DUR["B01"])


class B02_ForkingPaths(Scene):
    """'Many Ways to Analyze': one data set fans out into 3 outcomes x
    outliers kept/dropped x 2 tests = 12 analyses; one leaf is boxed
    'p < 0.05' on 'works by luck'. ~4.6s (audio 4.61s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("Many Ways to Analyze One Data Set", size=44, weight="BOLD").move_to(UP * 3.0)

        root_box = RoundedRectangle(width=3.0, height=1.0, corner_radius=0.12, color=INK,
                                    stroke_width=3, fill_color=CARD, fill_opacity=1)
        root_txt = _label("One data set", size=36, weight="BOLD")
        root = VGroup(root_box, root_txt).move_to([-4.6, -0.05, 0])   # = ROOT_X, ROOT_Y below

        XS = [-1.95, 0.95, 3.75]                  # outcome, outlier rule, test columns
        top, bot = 2.02, -2.62
        leaf_ys = [top - i * (top - bot) / (N_PATHS - 1) for i in range(N_PATHS)]
        mid_ys = [(leaf_ys[2 * i] + leaf_ys[2 * i + 1]) / 2 for i in range(N_OUT * N_OUTLIER)]
        out_ys = [(mid_ys[2 * i] + mid_ys[2 * i + 1]) / 2 for i in range(N_OUT)]

        heads = VGroup(*[_label(h, size=30, color=SOFT).move_to([x, 2.42, 0])
                         for h, x in zip(["Outcome", "Outliers", "Test"], XS)])

        BOXW = (1.45, 1.6)                        # fixed box widths: score, outlier columns

        def node(txt, x, y, w, size=30, h=0.5):
            t = _label(txt, size=size, max_w=w - 0.2)
            box = RoundedRectangle(width=w, height=h, corner_radius=0.1,
                                   color=INK, stroke_width=2.5, fill_color=CARD, fill_opacity=1)
            return VGroup(box, t).move_to([x, y, 0])

        outs = VGroup(*[node(f"Score {c}", XS[0], y, BOXW[0]) for c, y in zip("ABC", out_ys)])
        mids = VGroup(*[node("kept" if i % 2 == 0 else "dropped", XS[1], y, BOXW[1])
                        for i, y in enumerate(mid_ys)])
        leaves = VGroup(*[_label(f"Test {1 + i % 2}", size=29).move_to([XS[2], y, 0])
                          for i, y in enumerate(leaf_ys)])

        # Edge endpoints from fixed geometry, not text widths (GATE A stub lesson).
        ROOT_X, ROOT_Y, ROOT_HW = -4.6, -0.05, 1.5

        def ln(x0, y0, x1, y1):
            return Line([x0, y0, 0], [x1, y1, 0], color=GHOST, stroke_width=2.5)

        e1 = VGroup(*[ln(ROOT_X + ROOT_HW, ROOT_Y, XS[0] - BOXW[0] / 2, y) for y in out_ys])
        e2 = VGroup(*[ln(XS[0] + BOXW[0] / 2, out_ys[j // N_OUTLIER], XS[1] - BOXW[1] / 2, y)
                      for j, y in enumerate(mid_ys)])
        e3 = VGroup(*[ln(XS[1] + BOXW[1] / 2, mid_ys[j // N_TEST], XS[2] - 0.55, y)
                      for j, y in enumerate(leaf_ys)])

        count = _label(f"{N_OUT} × {N_OUTLIER} × {N_TEST} = {N_PATHS} analyses",
                       size=36, weight="BOLD").move_to([0, -3.08, 0])

        lucky = leaves[7]
        ring = SurroundingRectangle(lucky, color=INK, stroke_width=5, buff=0.08, corner_radius=0.08)
        pv = MathTex(r"p < 0.05", font_size=48, color=INK).next_to(lucky, RIGHT, buff=0.35)

        self.p(Write(title), FadeIn(root), rt=0.45)
        self.p(Create(e1), FadeIn(outs), FadeIn(heads[0]), rt=0.5)
        self.p(Create(e2), FadeIn(mids), FadeIn(heads[1]), rt=0.5)
        self.p(Create(e3), FadeIn(leaves), FadeIn(heads[2]), rt=0.5)
        self.p(FadeIn(count, shift=UP * 0.1), rt=0.35)
        self.w(0.35)
        self.p(Create(ring), Write(pv), rt=0.45)
        self.finish(DUR["B02"])


class B03_TwentyTests(Scene):
    """'Twenty Tests on Pure Noise': 20 tiles; typeset
    P(at least one passes) = 1 − 0.95^20 ≈ 0.64, 0.64 boxed; one tile fills;
    assumption footer. ~4.3s (audio 4.32s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("Twenty Tests on Pure Noise", size=44, weight="BOLD").move_to(UP * 3.0)
        tiles = VGroup(*[RoundedRectangle(width=0.95, height=0.95, corner_radius=0.1, color=INK,
                                          stroke_width=3) for _ in range(K)])
        tiles.arrange_in_grid(2, 10, buff=0.22).move_to(UP * 1.35)
        hit = tiles[13].copy().set_fill(INK, opacity=1)

        eq = MathTex(r"P(\text{at least one passes})", r"=", r"1 - 0.95^{20}", r"\approx", r"0.64",
                     font_size=66, color=INK).move_to(DOWN * 0.95)
        if eq.width > SAFE_W:
            eq.scale_to_fit_width(SAFE_W)
        ring = SurroundingRectangle(eq[4], color=INK, stroke_width=5, buff=0.15, corner_radius=0.08)
        foot = _label("Assumes 20 independent tests, no real effect, α = 0.05 each",
                      size=32, color=SOFT).move_to(DOWN * 2.85)

        self.p(Write(title), Create(tiles), FadeIn(foot), rt=0.6)
        self.p(Write(eq[:3]), rt=0.9)
        self.w(0.3)
        self.p(Write(eq[3:]), rt=0.5)
        self.p(Create(ring), FadeIn(hit), rt=0.4)
        self.finish(DUR["B03"])


class B05_StudyApp(Scene):
    """'A Simple Plan' (constructed example): a plan sheet writes in —
    question, outcome, test — then the stamp 'Registered before any scores';
    side note 'Anything else → labeled exploratory'. ~5.2s (audio 5.23s)."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("A Simple Plan", size=44, weight="BOLD")
        tag = _label("Constructed example", size=30, color=SOFT)
        head = VGroup(title, tag).arrange(RIGHT, buff=0.5, aligned_edge=DOWN).move_to(UP * 3.0)

        sheet = RoundedRectangle(width=8.4, height=5.0, corner_radius=0.14, color=INK,
                                 stroke_width=3, fill_color=CARD, fill_opacity=1).move_to([-1.75, -0.2, 0])
        rows = VGroup(
            VGroup(_label("Question", size=30, color=SOFT),
                   _label("Does a study app raise exam scores?", size=38, max_w=7.6)),
            VGroup(_label("Outcome", size=30, color=SOFT), _label("Final exam score", size=38)),
            VGroup(_label("Test", size=30, color=SOFT), _label("Two-sided t-test, α = 0.05", size=38)),
        )
        for r in rows:
            r.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        rows.arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        rows.move_to(sheet.get_center() + UP * 0.55)
        rows.shift(RIGHT * (sheet.get_left()[0] + 0.45 - rows.get_left()[0]))

        stamp_t = _label("Registered before any scores", size=34, weight="BOLD")
        stamp_b = RoundedRectangle(width=stamp_t.width + 0.5, height=0.75, corner_radius=0.1,
                                   color=INK, stroke_width=4)
        stamp = VGroup(stamp_b, stamp_t).move_to(sheet.get_bottom() + UP * 0.7)

        side = VGroup(_label("Anything else", size=36, weight="BOLD"),
                      _label("is labeled", size=36),
                      _label("exploratory", size=36, weight="BOLD"))
        side.arrange(DOWN, buff=0.18).move_to([4.85, -0.2, 0])
        arrow = Arrow(sheet.get_right() + LEFT * 0.05, side.get_left() + LEFT * 0.1, color=GHOST,
                      stroke_width=4, buff=0.15)

        self.p(FadeIn(head), Create(sheet), rt=0.5)
        self.p(FadeIn(rows[0], shift=RIGHT * 0.15), rt=0.45)
        self.w(0.35)
        self.p(FadeIn(rows[1], shift=RIGHT * 0.15), rt=0.4)
        self.p(FadeIn(rows[2], shift=RIGHT * 0.15), rt=0.4)
        self.w(0.4)
        self.p(FadeIn(stamp, scale=1.15), rt=0.4)
        self.w(0.3)
        self.p(GrowArrow(arrow), FadeIn(side), rt=0.5)
        self.finish(DUR["B05"])


class B06_MycroftTimeline(Scene):
    """'Mycroft: Rules First' timeline from PRE_REGISTRATION.md, three
    stations: Rules 1–6 before any price (Nov 4–5, 2026); later rules
    (7–14, Nov 9 – Dec 5, incl. commit 9a21a37) before any return was
    viewed; backtest not yet run. Each lands on its phrase."""

    def construct(self):
        self.camera.background_color = BG

        title = _label("Mycroft: Rules First", size=44, weight="BOLD").move_to(UP * 3.0)
        XS = [-4.25, 0.0, 4.25]
        Y = 1.15
        axis = Line([-6.0, Y, 0], [6.0, Y, 0], color=GHOST, stroke_width=4)
        events = [("Nov 4–5, 2026", ["Rules 1–6:", "before any price"], []),
                  ("Nov 9 – Dec 5", ["Later rules:", "before any return", "was viewed"],
                   ["Rules 7–14", "incl. commit 9a21a37"]),
                  ("Now", ["Backtest:", "not yet run"], [])]
        groups = []
        for (date, lines, notes), x in zip(events, XS):
            dot = Dot([x, Y, 0], radius=0.15, color=INK)
            d = _label(date, size=34, color=SOFT, max_w=3.8).move_to([x, Y + 0.6, 0])
            body = VGroup(*[_label(t, size=40, weight="BOLD" if i == 0 else None, max_w=3.8)
                            for i, t in enumerate(lines)])
            body.arrange(DOWN, buff=0.14).next_to(dot, DOWN, buff=0.45)
            g = VGroup(dot, d, body)
            if notes:
                n = VGroup(*[_label(t, size=32, color=SOFT, max_w=3.8) for t in notes])
                n.arrange(DOWN, buff=0.1).next_to(body, DOWN, buff=0.3)
                g.add(n)
            groups.append(g)
        src = _label("Source: PRE_REGISTRATION.md, mycroft-work commit 9a21a37", size=30,
                     color=SOFT).move_to(DOWN * 3.05)

        self.p(Write(title), Create(axis), FadeIn(src), rt=0.55)
        self.w(T06[0] - self.t)
        self.p(FadeIn(groups[0], shift=UP * 0.15), rt=0.5)
        self.w(T06[1] - self.t)
        self.p(FadeIn(groups[1], shift=UP * 0.15), rt=0.5)
        self.w(T06[2] - self.t)
        self.p(FadeIn(groups[2], shift=UP * 0.15), rt=0.5)
        self.finish(DUR["B06"])


class B08_DoesDoesnt(Scene):
    """'What Pre-Registration Does / Doesn't Do' two columns. 'Stop every
    change' (doesn't) lands first, 'Make every change visible' (does) is
    boxed, the Mycroft amendment chip, then the other rows.
    ~4.6s (audio 4.63s)."""

    def construct(self):
        self.camera.background_color = BG

        LX, RX = -3.25, 3.25
        h_l = _label("Does", size=48, weight="BOLD").move_to([LX, 2.95, 0])
        h_r = _label("Doesn't", size=48, weight="BOLD").move_to([RX, 2.95, 0])
        div = Line([0, 3.3, 0], [0, -1.55, 0], color=GHOST, stroke_width=3)

        def row(text, x, y, good, bold=False):
            parts = [_label(s, size=36, weight="BOLD" if bold else None, max_w=4.9) for s in text.split("\n")]
            t = VGroup(*parts).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            mark_c = np.array([x - 2.75, y, 0])
            mark = _check(mark_c) if good else _cross(mark_c)
            t.move_to([mark_c[0] + 0.45 + t.width / 2, y, 0])
            return VGroup(mark, t)

        ys = [1.75, 0.65, -0.45]
        does = [row("Make every change visible", LX, ys[0], True, bold=True),
                row("Separate planned\nfrom unplanned", LX, ys[1] - 0.2, True)]
        dont = [row("Stop every change", RX, ys[0], False, bold=True),
                row("Forbid exploring", RX, ys[1], False),
                row("Guarantee a true result", RX, ys[2], False)]
        ring = SurroundingRectangle(does[0], color=INK, stroke_width=4, buff=0.15, corner_radius=0.1)

        chip_t = _label("Mycroft: 1 amendment (Rule 8, 2026-11-13), reason logged", size=32)
        chip_b = RoundedRectangle(width=chip_t.width + 0.6, height=0.8, corner_radius=0.14, color=GHOST,   # GHOST: an INK ring reads as a text run to GATE T §8.6b
                                  stroke_width=3, fill_color=CARD, fill_opacity=1)
        chip = VGroup(chip_b, chip_t).move_to(DOWN * 2.55)

        self.p(FadeIn(h_l), FadeIn(h_r), Create(div), rt=0.35)
        self.p(FadeIn(dont[0], shift=LEFT * 0.15), rt=0.4)
        self.w(0.35)
        self.p(FadeIn(does[0], shift=RIGHT * 0.15), rt=0.4)
        self.p(Create(ring), rt=0.3)
        self.w(0.25)
        self.p(FadeIn(chip, shift=UP * 0.15), rt=0.45)
        self.p(LaggedStart(FadeIn(does[1]), FadeIn(dont[1]), FadeIn(dont[2]), lag_ratio=0.3), rt=0.8)
        self.finish(DUR["B08"])


class B11_OutroCard(Scene):
    """Title-restate outro as a Manim card. Replaces OutroSeries so the outro
    can carry the AI-voice note inside title-safe, as in
    insider-signals-scoring. Eyebrow '@HumanitariansAI', the title, ink
    underline; 'Narration: AI voice (Kokoro)' in soft ink for the whole beat.
    ~5.4s (audio 5.38s)."""

    def construct(self):
        self.camera.background_color = BG

        eyebrow = _label("@HumanitariansAI", size=36, color=SOFT, weight="BOLD")
        line = _label("Why You Decide the Rules Before You See the Results", size=60, max_w=11.6)
        group = VGroup(eyebrow, line).arrange(DOWN, buff=0.5).move_to(UP * 0.5)
        underline = Line(LEFT * 1.2, RIGHT * 1.2, color=INK, stroke_width=5)
        underline.next_to(line, DOWN, buff=0.45)
        note = _label("Narration: AI voice (Kokoro)", size=36, color=SOFT).move_to(DOWN * 2.7)

        self.add(note)
        self.p(FadeIn(eyebrow, shift=UP * 0.1), rt=0.5)
        self.w(0.4)
        self.p(FadeIn(line, shift=UP * 0.1), rt=0.7)
        self.w(0.3)
        self.p(Create(underline), rt=0.6)
        self.finish(DUR["B11"])
