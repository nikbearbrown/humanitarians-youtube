"""column-thickness-vanish.py — TEM Chapter 10, Exit-Wave Interpretation.

Each atom of a column acts as a thin lens, so the electron wave is refocused
at a periodic depth (the extinction distance). In the Argand plot the exit
wave walks around a circle through the origin (the entrance wave) and returns
to it at the extinction distance: the column becomes invisible. The radius is
universal; the angular step per atom depends on the atom type (Au ~ 8 x Si).

Shorts series (portrait only):
  manim -r 1080,1920 --fps 30 --disable_caching column-thickness-vanish.py ColumnThicknessVanish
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

# ---- geometry (portrait frame is 4.5 x 8 units) ----
ATOM_R = 0.12
SPACING = 0.3
N_EXT = 8                       # atoms per extinction distance (drawing units)
COL_X = -0.9                    # B01 tall column
COL_TOP = 2.95
ORIGIN = np.array([0.8, 0.25, 0])   # Argand origin = entrance wave
RADIUS = 1.2
CENTER = ORIGIN + LEFT * RADIUS     # circle centred on the (negative) Re axis
SI_STEP = 5 * DEGREES
AU_STEP = 8 * SI_STEP
N_STEPS = 4


def atom(pos, r=ATOM_R):
    return Circle(radius=r, color=CRIMSON, stroke_width=2, fill_color=CRIMSON,
                  fill_opacity=0.85).move_to(pos)


class ColumnThicknessVanish(MedhavyScene):
    def construct(self):
        self.PORTRAIT = PORTRAIT
        self.init_captions(build_caption_schedule(SHEET, DURS, NARR), -safe_half_h() + 0.5)
        self.question_card(NARR["B00Q"], DURS["B00Q"])

        self.b00_compare()
        self.b01_lenses()
        self.b02_argand()
        self.b03_heavy()

    # ---------- helpers ----------
    def finish_beat(self, bid, t0):
        """Pad the beat so it lasts exactly its measured narration length."""
        left = DURS[bid] - (self.time - t0)
        if left > 0.05:
            self.wait(left)

    def wait_until(self, t0, at):
        self.wait(max(at - (self.time - t0), 0.1))

    def beam_arrow(self, top, bottom):
        return Arrow(top, bottom, color=TEAL, stroke_width=6, buff=0,
                     max_tip_length_to_length_ratio=0.35)

    # ---------- B00 — the column that is not there ----------
    def b00_compare(self):
        t0 = self.time
        # upper panel: a real five-atom column
        ys = [2.8 - SPACING * i for i in range(5)]
        col = VGroup(*[atom([0, y, 0]) for y in ys])
        arr1 = self.beam_arrow([0, 3.4, 0], [0, 3.0, 0])
        col_lbl = crisp_text("atom column", 15, color=INK).next_to(col, RIGHT, buff=0.3)
        self.play(GrowArrow(arr1), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(a, scale=0.5) for a in col], lag_ratio=0.25),
                  FadeIn(col_lbl), run_time=1.8)

        W = 0.6
        front1 = Line([-W, 3.0, 0], [W, 3.0, 0], color=TEAL, stroke_width=6)
        self.play(Create(front1), run_time=0.4)
        self.play(front1.animate.move_to([0, 1.2, 0]), run_time=2.2, rate_func=linear)
        exit_lbl = crisp_text("exit wave", 15, color=INK).next_to(front1, RIGHT, buff=0.25)
        self.play(FadeIn(exit_lbl), run_time=0.5)

        # lower panel: the same beam with no column at all
        self.wait_until(t0, 8.4)
        outline = DashedVMobject(Rectangle(width=0.4, height=1.4, color=SLATE, stroke_width=3),
                                 num_dashes=28).move_to([0, -0.8, 0])
        arr2 = self.beam_arrow([0, 0.4, 0], [0, 0.0, 0])
        none_lbl = crisp_text("no column", 15, color=INK).next_to(outline, RIGHT, buff=0.3)
        self.play(GrowArrow(arr2), Create(outline), FadeIn(none_lbl), run_time=1.2)
        front2 = Line([-W, 0.0, 0], [W, 0.0, 0], color=TEAL, stroke_width=6)
        self.play(Create(front2), run_time=0.4)
        self.play(front2.animate.move_to([0, -1.8, 0]), run_time=2.2, rate_func=linear)

        # the two exit waves are identical
        bars = VGroup(*[
            Rectangle(width=0.5, height=0.08, color=INK, stroke_width=1.5,
                      fill_color=GOLD, fill_opacity=1).move_to([0, 0.75 + dy, 0])
            for dy in (0.09, -0.09)
        ])
        self.wait_until(t0, 13.0)
        self.play(FadeIn(bars, scale=0.6),
                  Indicate(front1, color=TEAL, scale_factor=1.15),
                  Indicate(front2, color=TEAL, scale_factor=1.15), run_time=1.2)
        self.finish_beat("B00", t0)
        self.b00_mobs = VGroup(col, arr1, col_lbl, front1, exit_lbl, outline, arr2,
                               none_lbl, front2, bars)

    # ---------- B01 — atoms as lenses ----------
    def b01_lenses(self):
        t0 = self.time
        self.play(FadeOut(self.b00_mobs), run_time=0.7)

        ys = [COL_TOP - SPACING * i for i in range(2 * N_EXT)]
        atoms = VGroup(*[atom([COL_X, y, 0], r=0.1) for y in ys])
        lenses = VGroup(*[
            Ellipse(width=0.62, height=0.09, color=SLATE, stroke_width=2.5).move_to([COL_X, y, 0])
            for y in ys
        ])
        self.play(LaggedStart(*[FadeIn(a, scale=0.5) for a in atoms], lag_ratio=0.08), run_time=1.4)
        self.play(LaggedStart(*[Create(l) for l in lenses], lag_ratio=0.08), run_time=1.6)

        # beam envelope: wide at entrance, focused, wide again after one period
        y_in = COL_TOP + SPACING / 2
        period = N_EXT * SPACING
        y_out = y_in - 2 * period
        half_w = 0.28

        def edge(sign):
            return ParametricFunction(
                lambda t: np.array([COL_X + sign * half_w * abs(np.cos(PI * (y_in - t) / period)), t, 0]),
                t_range=[y_out, y_in], color=TEAL, stroke_width=4)

        env = VGroup(edge(1), edge(-1))
        for e in env:
            e.reverse_points()   # draw from the entrance downward
        rays = VGroup(*[
            Arrow([COL_X + dx, y_in + 0.42, 0], [COL_X + dx, y_in + 0.02, 0], color=TEAL,
                  stroke_width=4, buff=0, max_tip_length_to_length_ratio=0.3)
            for dx in (-half_w, 0, half_w)
        ])
        self.wait_until(t0, 4.0)
        self.play(LaggedStart(*[GrowArrow(r) for r in rays], lag_ratio=0.2), run_time=0.8)
        self.play(Create(env[0]), Create(env[1]), run_time=4.4, rate_func=linear)

        # one period = the extinction distance
        bx = COL_X + 0.55
        top, bot = np.array([bx, y_in, 0]), np.array([bx, y_in - period, 0])
        bar = Line(top, bot, color=GOLD, stroke_width=7)
        ticks = VGroup(*[Line(p + LEFT * 0.12, p + RIGHT * 0.12, color=GOLD, stroke_width=7)
                         for p in (top, bot)])
        lbl = crisp_text("extinction\ndistance", 17, color=INK, line_spacing=1.1).next_to(bar, RIGHT, buff=0.25)
        self.wait_until(t0, 10.0)
        self.play(Create(bar), Create(ticks), run_time=0.9)
        self.play(FadeIn(lbl), run_time=0.6)
        self.finish_beat("B01", t0)
        self.atoms, self.lenses, self.env, self.rays = atoms, lenses, env, rays
        self.bracket = VGroup(bar, ticks, lbl)

    # ---------- B02 — the Argand circle ----------
    def b02_argand(self):
        t0 = self.time
        keep = self.atoms[:N_EXT]
        self.play(FadeOut(self.lenses), FadeOut(self.env), FadeOut(self.rays), FadeOut(self.bracket),
                  FadeOut(self.atoms[N_EXT:]), run_time=0.8)
        # one extinction distance of column turns to lie across the top; beam from the left
        self.play(Rotate(keep, 90 * DEGREES), run_time=1.0)
        self.play(keep.animate.move_to([0.15, 2.95, 0]), run_time=0.8)
        beam = self.beam_arrow(keep[0].get_center() + LEFT * 0.6, keep[0].get_center() + LEFT * 0.17)

        # Argand axes, origin = entrance wave
        re_ax = Line([-1.62, ORIGIN[1], 0], [1.3, ORIGIN[1], 0], color=SLATE, stroke_width=3)
        im_ax = Line([ORIGIN[0], -1.3, 0], [ORIGIN[0], 1.75, 0], color=SLATE, stroke_width=3)
        re_lbl = crisp_text("Re", 15, color=INK).next_to(re_ax, RIGHT, buff=0.08)
        im_lbl = crisp_text("Im", 15, color=INK).next_to(im_ax, UP, buff=0.08)
        o_dot = Dot(ORIGIN, radius=0.05, color=INK)
        o_lbl = crisp_text("entrance\nwave", 14, color=INK, line_spacing=1.05).next_to(o_dot, DR, buff=0.1)
        self.play(GrowArrow(beam), Create(re_ax), Create(im_ax), FadeIn(re_lbl), FadeIn(im_lbl), run_time=1.2)
        self.wait_until(t0, 5.0)
        self.play(FadeIn(o_dot), FadeIn(o_lbl), Flash(o_dot, color=TEAL, line_length=0.15), run_time=1.0)

        # depth marker + exit-wave point step together, one atom = one step
        dot = Dot(ORIGIN, radius=0.08, color=TEAL)
        marker = Triangle(color=INK, stroke_width=2, fill_color=GOLD, fill_opacity=1).scale(0.11)
        marker.next_to(keep[0], DOWN, buff=0.08).shift(LEFT * SPACING)
        self.play(FadeIn(dot), FadeIn(marker), run_time=0.6)
        trail = VGroup()
        self.wait_until(t0, 8.6)
        step = TAU / N_EXT
        for i in range(N_EXT):
            a0 = i * step
            seg = Arc(radius=RADIUS, start_angle=a0, angle=step, arc_center=CENTER,
                      color=TEAL, stroke_width=4, stroke_opacity=0.55)
            self.play(Rotate(dot, step, about_point=CENTER),
                      Create(seg),
                      marker.animate.next_to(keep[i], DOWN, buff=0.08),
                      run_time=0.85)
            trail.add(seg)
            if i < N_EXT - 1:
                trail.add(Dot(dot.get_center(), radius=0.035, color=TEAL))
                self.add(trail[-1])

        # back at the origin: the column is invisible
        inv = crisp_text("column invisible", 18, color=CRIMSON).next_to(keep, DOWN, buff=0.42)
        self.wait_until(t0, 16.8)
        self.play(keep.animate.set_opacity(0.3), Flash(o_dot, color=CRIMSON, line_length=0.2),
                  FadeIn(inv), run_time=1.0)
        self.finish_beat("B02", t0)
        self.keep, self.beam, self.marker, self.inv, self.trail, self.dot = keep, beam, marker, inv, trail, dot
        self.plot = VGroup(re_ax, im_ax, re_lbl, im_lbl, o_dot)
        self.o_lbl = o_lbl

    # ---------- B03 — heavy columns turn faster ----------
    def b03_heavy(self):
        t0 = self.time
        circle = Circle(radius=RADIUS, color=TEAL, stroke_width=4).move_to(CENTER)
        self.play(FadeOut(self.keep), FadeOut(self.beam), FadeOut(self.marker), FadeOut(self.inv),
                  FadeOut(self.dot), FadeOut(self.o_lbl), FadeOut(self.trail), FadeIn(circle),
                  run_time=1.0)
        group = VGroup(self.plot, circle)
        self.play(group.animate.move_to([0.1, 0.75, 0]), run_time=1.0)
        C = circle.get_center()
        R = circle.width / 2
        O = C + RIGHT * R

        rad = DashedLine(C, C + DOWN * R, color=INK, stroke_width=3, dash_length=0.08)
        c_dot = Dot(C, radius=0.035, color=INK)
        same = crisp_text("same\nradius", 15, color=INK, line_spacing=1.0).next_to(rad, RIGHT, buff=0.14)
        self.play(Create(rad), FadeIn(c_dot), FadeIn(same), run_time=1.0)

        si = Dot(O, radius=0.08, color=SLATE)
        au = Dot(O, radius=0.1, color=GOLD, stroke_color=INK, stroke_width=2)
        si_lbl = crisp_text("Si", 16, color=INK)
        au_lbl = crisp_text("Au", 16, color=INK)

        def place(lbl, d, bias):
            u = d.get_center() - C
            u = u / np.linalg.norm(u)
            v = rotate_vector(u, bias)
            lbl.move_to(d.get_center() + v * 0.32)

        si_lbl.add_updater(lambda m: place(m, si, -50 * DEGREES))
        # Au label sits above its dot, shifted left only near the origin (clear of the Im axis)
        au_lbl.add_updater(lambda m: m.move_to(
            au.get_center() + UP * 0.3 + LEFT * 0.24 * np.clip((au.get_center()[0] - C[0]) / R, 0, 1)))
        self.wait_until(t0, 4.6)
        self.play(FadeIn(si), FadeIn(au), FadeIn(si_lbl), FadeIn(au_lbl), run_time=0.8)

        top = crisp_text("step per atom:  Au ≈ 8 × Si", 18, color=INK).move_to([0, 3.15, 0])
        spokes = VGroup()
        self.wait_until(t0, 7.6)
        for i in range(N_STEPS):
            s_sp = Line(C, si.get_center(), color=SLATE, stroke_width=2)
            a_sp = Line(C, au.get_center(), color=GOLD, stroke_width=4)
            self.add(s_sp, a_sp)
            spokes.add(s_sp, a_sp)
            self.bring_to_front(si, au)
            self.play(Rotate(si, SI_STEP, about_point=C), Rotate(au, AU_STEP, about_point=C),
                      run_time=1.1)
        s_end = Line(C, si.get_center(), color=SLATE, stroke_width=2)
        a_end = Line(C, au.get_center(), color=GOLD, stroke_width=4)
        spokes.add(s_end, a_end)
        self.add(s_end, a_end)
        self.bring_to_front(si, au, si_lbl, au_lbl)
        self.play(FadeIn(top), run_time=0.8)
        ul = Line(top.get_corner(DL) + DOWN * 0.1, top.get_corner(DR) + DOWN * 0.1, color=GOLD, stroke_width=6)
        self.play(Create(ul), run_time=0.5)

        # the angle reports the column's composition
        ang = Arc(radius=0.35, start_angle=0, angle=N_STEPS * AU_STEP, arc_center=C,
                  color=CRIMSON, stroke_width=5)
        self.wait_until(t0, 15.0)
        self.play(Create(ang), run_time=1.2)
        self.finish_beat("B03", t0)
        si_lbl.clear_updaters()
        au_lbl.clear_updaters()
