"""eftem-vs-stem-eels-cube.py — TEM Chapter 13, Why Use EFTEM.

Energy-loss mapping fills a block of counts: two position axes and one
energy-loss axis. EFTEM records whole images through a stepped energy slit
(parallel in space, serial in energy); STEM-EELS records a whole spectrum at
each probe position and steps the probe (parallel in energy, serial in space).

Shorts series (portrait only):
  manim -r 1080,1920 --fps 30 --disable_caching eftem-vs-stem-eels-cube.py EftemVsStemEelsCube
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from medhavy_common import *

HERE = Path(__file__).parent
SHEET = json.loads((HERE / "beat_sheet.json").read_text())
DURS = {b["beat_id"]: b["actual_duration_s"] for b in SHEET["beats"]}
NARR = {b["beat_id"]: b["narration_text"] for b in SHEET["beats"]}

PORTRAIT = is_portrait()

# ---- oblique cube geometry (portrait frame is 4.5 x 8 units) ----
A = 2.0                          # x edge (screen right)
DEPTH = np.array([0.75, 0.5, 0])  # y edge (into the screen: up-right)
HC = 2.4                         # energy-loss edge (screen up)
ORIGIN_BIG = np.array([-1.15, -0.6, 0])
NG = 6                           # x-y grid cells per side
SHEET_E = [0.14, 0.38, 0.62, 0.86]
FILL_OP = 0.5


class Cube:
    def __init__(self, origin, s=1.0):
        self.o, self.s = np.array(origin, dtype=float), s

    def P(self, x, y, e):
        return self.o + self.s * (x * A * RIGHT + y * DEPTH + e * HC * UP)

    def edges(self):
        P = self.P
        hidden_v = (0, 1, 0)
        corners = [(x, y, e) for x in (0, 1) for y in (0, 1) for e in (0, 1)]
        grp = VGroup()
        for i, a in enumerate(corners):
            for b in corners[i + 1:]:
                if sum(abs(p - q) for p, q in zip(a, b)) != 1:
                    continue
                if a == hidden_v or b == hidden_v:
                    grp.add(DashedLine(P(*a), P(*b), color=SLATE, stroke_width=2, dash_length=0.07))
                else:
                    grp.add(Line(P(*a), P(*b), color=INK, stroke_width=3))
        return grp

    def prism(self, x0, x1, y0, y1, e0, e1, color, op=0.85, sw=1.2):
        """Front, right and top faces of a box (the faces this view shows)."""
        P = self.P
        front = Polygon(P(x0, y0, e0), P(x1, y0, e0), P(x1, y0, e1), P(x0, y0, e1))
        right = Polygon(P(x1, y0, e0), P(x1, y1, e0), P(x1, y1, e1), P(x1, y0, e1))
        top = Polygon(P(x0, y0, e1), P(x1, y0, e1), P(x1, y1, e1), P(x0, y1, e1))
        faces = VGroup(front, right, top)
        for f, k in zip(faces, (1.0, 0.75, 0.55)):
            f.set_fill(interpolate_color(ManimColor(color), ManimColor(CREAM), 1 - k), opacity=op)
            f.set_stroke(INK, width=sw * self.s)
        return faces

    def sheet(self, e, color=TEAL):
        P = self.P
        return Polygon(P(0, 0, e), P(1, 0, e), P(1, 1, e), P(0, 1, e), color=INK, stroke_width=1.5 * self.s,
                       fill_color=color, fill_opacity=FILL_OP)

    def column(self, i, j, color=CRIMSON):
        g = 0.12 / NG
        c = self.prism(i / NG + g, (i + 1) / NG - g, j / NG + g, (j + 1) / NG - g, 0, 1, color, op=0.9)
        c.set_z_index(-10 * j + i)   # painter's order: back rows first, left to right
        return c


class EftemVsStemEelsCube(MedhavyScene):
    def construct(self):
        self.PORTRAIT = PORTRAIT
        self.init_captions(build_caption_schedule(SHEET, DURS, NARR), -safe_half_h() + 0.5)
        self.question_card(NARR["B00Q"], DURS["B00Q"])

        self.cube = Cube(ORIGIN_BIG)
        self.b00_cube()
        self.b01_eftem()
        self.b02_stem()
        self.b03_same_block()

    # ---------- helpers ----------
    def finish_beat(self, bid, t0):
        """Pad the beat so it lasts exactly its measured narration length."""
        left = DURS[bid] - (self.time - t0)
        if left > 0.05:
            self.wait(left)

    def wait_until(self, t0, at):
        self.wait(max(at - (self.time - t0), 0.1))

    def method_label(self, text):
        return crisp_text(text, 22, color=INK, weight=BOLD).move_to([0.2, -1.45, 0])

    # ---------- B00 — the data cube ----------
    def b00_cube(self):
        t0 = self.time
        c = self.cube
        self.edges = c.edges()
        self.play(LaggedStart(*[Create(e) for e in self.edges], lag_ratio=0.08), run_time=2.0)

        x_lbl = crisp_text("x", 18, color=INK, slant=ITALIC).next_to(Line(c.P(0, 0, 0), c.P(1, 0, 0)), DOWN, buff=0.12)
        y_lbl = crisp_text("y", 18, color=INK, slant=ITALIC).move_to(c.P(1, 0.5, 0) + np.array([0.28, -0.12, 0]))
        e_lbl = crisp_text("energy loss", 16, color=INK).rotate(PI / 2)
        e_lbl.move_to(c.P(0, 0, 0.45) + LEFT * 0.25)
        e_arr = Arrow(c.P(0, 0, 0.78) + LEFT * 0.25, c.P(0, 0, 0.98) + LEFT * 0.25, buff=0, color=INK,
                      stroke_width=3, max_tip_length_to_length_ratio=0.35)
        self.wait_until(t0, 3.2)
        self.play(FadeIn(x_lbl), FadeIn(y_lbl), run_time=0.8)
        self.wait_until(t0, 6.4)
        self.play(FadeIn(e_lbl), GrowArrow(e_arr), run_time=0.8)

        # one cell lights up: a count of electrons
        cell = c.prism(2 / NG, 3 / NG, 2 / NG, 3 / NG, 0.5, 0.7, GOLD, op=1.0, sw=1.5)
        call = crisp_text("electrons counted here", 15, color=INK).move_to([0.35, 2.95, 0])
        lead = Line(call.get_bottom() + DOWN * 0.05, cell[2].get_center(), color=INK, stroke_width=1.5)
        self.wait_until(t0, 11.0)
        self.play(FadeIn(cell, scale=0.6), run_time=0.7)
        self.play(Create(lead), FadeIn(call), run_time=0.8)
        self.finish_beat("B00", t0)
        self.axes_lbls = VGroup(x_lbl, y_lbl, e_lbl, e_arr)
        self.cell, self.call = VGroup(cell, lead), call

    # ---------- B01 — EFTEM fills by sheets ----------
    def b01_eftem(self):
        t0 = self.time
        c = self.cube
        self.play(FadeOut(self.cell), FadeOut(self.call), run_time=0.6)
        top_l, top_r = c.P(0, 1, 1)[0], c.P(1, 0, 1)[0]
        xs = np.linspace(c.P(0, 0, 1)[0] + 0.1, c.P(1, 1, 1)[0] - 0.1, 7)
        band = Rectangle(width=xs[-1] - xs[0] + 0.3, height=0.7, stroke_width=0, fill_color=TEAL,
                         fill_opacity=0.15).move_to([(xs[0] + xs[-1]) / 2, 3.0, 0])
        arrows = VGroup(*[Arrow([x, 3.3, 0], [x, 2.65, 0], buff=0, color=TEAL, stroke_width=4,
                                max_tip_length_to_length_ratio=0.3) for x in xs])
        lbl = self.method_label("EFTEM")
        self.play(FadeIn(band), LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.05),
                  FadeIn(lbl), run_time=1.2)

        def slit_at(e):
            p = c.P(0, 0, e)
            # sits just right of the energy axis, clear of the rotated 'energy loss' label
            return Rectangle(width=0.36, height=0.09, color=INK, stroke_width=1.5, fill_color=GOLD,
                             fill_opacity=1).move_to(p + RIGHT * 0.08)

        slit = slit_at(SHEET_E[0])
        self.wait_until(t0, 5.0)
        self.play(FadeIn(slit, scale=0.5), run_time=0.6)
        self.sheets = VGroup()
        times = [8.6, 16.4, 18.6, 20.8]
        for k, (e, at) in enumerate(zip(SHEET_E, times)):
            self.wait_until(t0, at)
            if k > 0:
                self.play(slit.animate.move_to(c.P(0, 0, e) + RIGHT * 0.08), run_time=0.5)
            sh = c.sheet(e)
            self.play(FadeIn(sh, run_time=0.25), Flash(c.P(0.5, 0.5, e), color=TEAL, line_length=0.25,
                                                        num_lines=10, run_time=0.5))
            self.sheets.add(sh)
        self.add(slit)
        self.finish_beat("B01", t0)
        self.beam, self.slit, self.lbl = VGroup(band, arrows), slit, lbl

    # ---------- B02 — STEM-EELS fills by columns ----------
    def b02_stem(self):
        t0 = self.time
        c = self.cube
        lbl = self.method_label("STEM-EELS")
        self.play(FadeOut(self.sheets), FadeOut(self.beam), FadeOut(self.slit),
                  FadeOut(self.lbl), FadeIn(lbl), run_time=0.8)

        def probe_at(i, j):
            tip = c.P((i + 0.5) / NG, (j + 0.5) / NG, 1)
            return Arrow(tip + UP * 0.75, tip, buff=0, color=CRIMSON, stroke_width=5,
                         max_tip_length_to_length_ratio=0.3)

        order = [(i, j) for j in range(NG // 2) for i in range(NG)]   # raster, front rows first
        self.wait_until(t0, 3.0)
        probe = probe_at(*order[0])
        self.play(GrowArrow(probe), run_time=0.6)
        self.columns = VGroup()
        self.wait_until(t0, 5.6)
        # first column slowly (whole spectrum at once), then the raster speeds up
        steps = [1.6, 1.1, 0.9] + [0.55] * 3 + [0.35] * 12
        for n, ((i, j), rt) in enumerate(zip(order, steps)):
            if n == 1:
                self.wait_until(t0, 12.8)   # "Then the probe steps to the next point" 
            if n > 0:
                self.play(Transform(probe, probe_at(i, j)), run_time=rt * 0.35)
            col = c.column(i, j)
            self.add(col)
            self.play(GrowFromEdge(col, DOWN), run_time=rt * 0.65)
            self.columns.add(col)
            self.add(probe)
        self.finish_beat("B02", t0)
        self.probe, self.lbl = probe, lbl

    # ---------- B03 — same block, perpendicular cuts ----------
    def b03_same_block(self):
        t0 = self.time
        s = 0.62
        x0 = -(A + DEPTH[0]) * s / 2
        top = Cube([x0, 1.4, 0], s)
        bot = Cube([x0, -1.35, 0], s)
        te, be = top.edges(), bot.edges()
        self.play(FadeOut(self.columns), FadeOut(self.probe), FadeOut(self.lbl), FadeOut(self.axes_lbls),
                  run_time=0.6)
        self.play(ReplacementTransform(self.edges, te), TransformFromCopy(te, be), run_time=1.2)

        def caption(name, text, cube):
            g = VGroup(crisp_text(name, 17, color=INK, weight=BOLD),
                       crisp_text(text, 14, color=INK)).arrange(DOWN, buff=0.08)
            g.next_to(Line(cube.P(0, 0, 0), cube.P(1, 0, 0)), DOWN, buff=0.24)
            g.set_x(0)
            return g

        cap_t = caption("EFTEM", "parallel in space, serial in energy", top)
        cap_b = caption("STEM-EELS", "parallel in energy, serial in space", bot)
        self.play(FadeIn(cap_t), FadeIn(cap_b), run_time=0.8)

        # both fill at once, each in its own manner
        sheets = VGroup(*[top.sheet(e) for e in SHEET_E])
        cols = VGroup(*[bot.column(i, j) for j in range(NG) for i in range(NG)])
        self.wait_until(t0, 3.0)
        self.play(Succession(*[FadeIn(sh, run_time=1.0, rate_func=rate_functions.rush_from) for sh in sheets]),
                  LaggedStart(*[GrowFromEdge(cl, DOWN) for cl in cols], lag_ratio=0.5, run_time=4.0))

        outline = VGroup(
            SurroundingRectangle(te, color=SLATE, buff=0.1, stroke_width=3),
            SurroundingRectangle(be, color=SLATE, buff=0.1, stroke_width=3))
        self.wait_until(t0, 8.6)
        self.play(Create(outline), run_time=0.8)
        self.play(outline.animate.set_stroke(width=7), run_time=0.5, rate_func=there_and_back)
        self.play(outline.animate.set_stroke(width=7), run_time=0.5, rate_func=there_and_back)
        self.finish_beat("B03", t0)
