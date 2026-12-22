"""alchemi-channeling-tilt.py — TEM Chapter 15, ALCHEMI.

Under strong diffraction the beam-electron intensity takes on the crystal's
period. Tilting slightly either side of the Bragg position slides the peaks
onto the Ni planes (s < 0) or the Al planes (s > 0) of NiAl, so the element
whose X-rays dominate swaps. A third element's X-rays follow its sublattice.

Shorts series (portrait only):
  manim -r 1080,1920 --fps 30 --disable_caching alchemi-channeling-tilt.py AlchemiChannelingTilt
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
SLAB_W, SLAB_H = 3.0, 1.7
SLAB_C = np.array([0, 1.35, 0])            # slab spans y 0.5 .. 2.2
COL_X = [-1.25 + 0.5 * k for k in range(6)]  # even k = Ni plane, odd k = Al plane
ROW_Y = [0.75, 1.15, 1.55, 1.95]
R_NI, R_AL = 0.13, 0.09
REPEAT = 1.0                               # one Ni + Al repeat
WAVE_Y, WAVE_A = 2.5, 0.18
BAR_BASE = -1.95
BAR_W = 0.42
BAR_LBL_Y = -2.12
TILT_DEG = 7                               # drawing choice; the source gives no angle
GUEST_SITES = [(1, 1), (3, 3), (5, 0)]     # (column, row) of Al sites given to the third element


def intensity(x, p):
    """Beam-electron intensity (0..1) at x for tilt state p in [-1, 1].
    p = -1 (s < 0): peaks on Ni planes; p = +1 (s > 0): peaks on Al planes."""
    phase = 0.25 * p
    return 0.5 * (1 + np.cos(2 * PI * (x - phase) / REPEAT))


I_NI = lambda p: intensity(COL_X[0], p)
I_AL = lambda p: intensity(COL_X[1], p)


class AlchemiChannelingTilt(MedhavyScene):
    def construct(self):
        self.PORTRAIT = PORTRAIT
        self.init_captions(build_caption_schedule(SHEET, DURS, NARR), -safe_half_h() + 0.5)
        self.question_card(NARR["B00Q"], DURS["B00Q"])

        self.p = ValueTracker(0.0)          # tilt state
        self.b00_hook()
        self.b01_rhythm()
        self.b02_slosh()
        self.b03_guest()

    # ---------- helpers ----------
    def finish_beat(self, bid, t0):
        """Pad the beat so it lasts exactly its measured narration length."""
        left = DURS[bid] - (self.time - t0)
        if left > 0.05:
            self.wait(left)

    def wait_until(self, frac, bid, t0):
        target = frac * DURS[bid]
        left = target - (self.time - t0)
        if left > 0.05:
            self.wait(left)

    def tilt_to(self, value, run_time):
        self.play(self.p.animate.set_value(value), run_time=run_time,
                  rate_func=rate_functions.ease_in_out_sine)

    def make_bar(self, x_fn, i_fn, color, amp, op_tracker):
        def draw():
            h = 0.15 + amp * i_fn(self.p.get_value())
            op = op_tracker.get_value()
            r = Rectangle(width=BAR_W, height=h, stroke_color=INK, stroke_width=2,
                          fill_color=color, fill_opacity=0.9 * op, stroke_opacity=op if op < 0.25 else max(op, 0.35))
            r.move_to([x_fn(), BAR_BASE + h / 2, 0])
            return r
        return always_redraw(draw)

    # ---------- B00 — same spot, different signal ----------
    def b00_hook(self):
        t0 = self.time
        D = DURS["B00"]
        slab = Rectangle(width=SLAB_W, height=SLAB_H, color=INK, stroke_width=3).move_to(SLAB_C)
        self.atoms = {}
        atoms = VGroup()
        for k, x in enumerate(COL_X):
            for j, y in enumerate(ROW_Y):
                if k % 2 == 0:
                    a = Circle(radius=R_NI, stroke_color=INK, stroke_width=1.5,
                               fill_color=SLATE, fill_opacity=1).move_to([x, y, 0])
                else:
                    a = Circle(radius=R_AL, stroke_color=INK, stroke_width=1.5,
                               fill_color=GOLD, fill_opacity=1).move_to([x, y, 0])
                self.atoms[(k, j)] = a
                atoms.add(a)
        col_lbls = VGroup(*[
            crisp_text("Ni" if k % 2 == 0 else "Al", 13, color=INK).move_to([x, 0.3, 0])
            for k, x in enumerate(COL_X)
        ])
        self.slab, self.atom_grp, self.col_lbls = slab, atoms, col_lbls
        self.slab_grp = VGroup(slab, atoms, col_lbls)

        beam = VGroup(*[
            Arrow([x, 3.15, 0], [x, 2.42, 0], buff=0, color=INK, stroke_width=4,
                  max_tip_length_to_length_ratio=0.25)
            for x in (-0.8, 0, 0.8)
        ])
        beam_lbl = crisp_text("beam", 14, color=INK).next_to(beam, RIGHT, buff=0.15)
        self.beam = VGroup(beam, beam_lbl)

        # bar meters (positions slide apart in B03 to make room for a third bar)
        self.bar_shift = ValueTracker(0.0)
        self.bar_op = ValueTracker(1.0)
        ni_x = lambda: -0.6 - 0.55 * self.bar_shift.get_value()
        al_x = lambda: 0.6 - 0.65 * self.bar_shift.get_value()
        self.ni_x, self.al_x = ni_x, al_x
        self.ni_bar = self.make_bar(ni_x, I_NI, SLATE, 1.15, self.bar_op)
        self.al_bar = self.make_bar(al_x, I_AL, GOLD, 1.15, self.bar_op)
        ni_lbl = crisp_text("Ni X-rays", 13, color=INK)
        al_lbl = crisp_text("Al X-rays", 13, color=INK)
        ni_lbl.add_updater(lambda m: m.move_to([ni_x(), BAR_LBL_Y, 0]))
        al_lbl.add_updater(lambda m: m.move_to([al_x(), BAR_LBL_Y, 0]))
        ni_lbl.update(); al_lbl.update()
        self.bar_lbls = VGroup(ni_lbl, al_lbl)

        self.play(FadeIn(self.slab_grp), run_time=1.0)
        self.play(FadeIn(self.beam), FadeIn(self.ni_bar), FadeIn(self.al_bar),
                  FadeIn(self.bar_lbls), run_time=1.0)

        # the slab tilts with the tilt state (beam stays fixed)
        self.cur_angle = 0.0

        def tilt_slab(m):
            target = -self.p.get_value() * TILT_DEG * DEGREES
            m.rotate(target - self.cur_angle, about_point=SLAB_C)
            self.cur_angle = target

        self.slab_grp.add_updater(tilt_slab)

        self.wait_until(0.30, "B00", t0)
        self.tilt_to(-1, 2.2)                 # nickel X-rays dominate
        self.wait_until(0.48, "B00", t0)
        self.tilt_to(1, 3.4)                  # the other way: aluminum dominates
        self.wait_until(0.80, "B00", t0)
        self.tilt_to(0, 1.6)                  # back to the start: same crystal, same spot
        self.slab_grp.clear_updaters()
        self.finish_beat("B00", t0)

    # ---------- B01 — the beam takes on the crystal's rhythm ----------
    def b01_rhythm(self):
        t0 = self.time
        self.play(FadeOut(self.beam), self.bar_op.animate.set_value(0.3), run_time=1.0)

        # teal shading inside the slab, strong where intensity is high
        n = 60
        w = SLAB_W / n
        strips = VGroup(*[
            Rectangle(width=w * 1.02, height=SLAB_H - 0.06, stroke_width=0, fill_color=TEAL,
                      fill_opacity=0).move_to([-SLAB_W / 2 + w * (i + 0.5), SLAB_C[1], 0])
            for i in range(n)
        ])
        self.wave_op = ValueTracker(0.0)

        def shade(m):
            pv, op = self.p.get_value(), self.wave_op.get_value()
            for s in m:
                s.set_fill(opacity=0.42 * op * intensity(s.get_center()[0], pv))

        strips.add_updater(shade)
        strips.set_z_index(-1)
        self.strips = strips
        self.add(strips)

        self.wave = always_redraw(lambda: FunctionGraph(
            lambda x: WAVE_Y + WAVE_A * (2 * intensity(x, self.p.get_value()) - 1),
            x_range=[-SLAB_W / 2, SLAB_W / 2, 0.02], color=TEAL, stroke_width=5,
            stroke_opacity=self.wave_op.get_value()))
        self.add(self.wave)
        self.wave_lbl = crisp_text("beam electron\nintensity", 14, color=INK, line_spacing=1.0)
        self.wave_lbl.move_to([-1.65 + self.wave_lbl.width / 2, 3.08, 0])

        self.wait_until(0.30, "B01", t0)
        self.play(self.wave_op.animate.set_value(1.0), run_time=2.5)
        self.play(FadeIn(self.wave_lbl), run_time=0.8)
        # a gentle pulse of the peaks: "piling up ... and thinning out"
        self.wait_until(0.62, "B01", t0)
        self.play(self.wave_op.animate.set_value(0.55), run_time=1.0)
        self.play(self.wave_op.animate.set_value(1.0), run_time=1.0)
        self.finish_beat("B01", t0)

    # ---------- B02 — tilt sloshes the peaks between the planes ----------
    def b02_slosh(self):
        t0 = self.time
        # tilt dial
        dc = np.array([0.95, 2.95, 0])
        R = 0.28
        arc = Arc(radius=R, start_angle=30 * DEGREES, angle=120 * DEGREES, color=INK,
                  stroke_width=3, arc_center=dc)
        tick = lambda a: Line(dc + 0.8 * R * np.array([np.cos(a), np.sin(a), 0]),
                              dc + 1.2 * R * np.array([np.cos(a), np.sin(a), 0]),
                              color=INK, stroke_width=3)
        t_l, t_r = tick(150 * DEGREES), tick(30 * DEGREES)
        lbl_l = crisp_text("s < 0", 14, color=INK).next_to(t_l, LEFT, buff=0.06)
        lbl_r = crisp_text("s > 0", 14, color=INK).next_to(t_r, RIGHT, buff=0.06)
        hub = Dot(dc, radius=0.04, color=INK)
        needle = always_redraw(lambda: Line(
            dc, dc + 0.95 * R * np.array([np.cos((90 - 60 * self.p.get_value()) * DEGREES),
                                          np.sin((90 - 60 * self.p.get_value()) * DEGREES), 0]),
            color=CRIMSON, stroke_width=4))
        tilt_lbl = crisp_text("tilt", 13, color=INK).next_to(arc, UP, buff=0.06)
        self.dial = VGroup(arc, t_l, t_r, lbl_l, lbl_r, tilt_lbl, hub)
        self.needle = needle

        # halos: atoms glow when the intensity peaks sit on their plane
        self.glow = ValueTracker(0.0)
        halos = VGroup()
        for (k, j), a in self.atoms.items():
            h = Circle(radius=a.width / 2 * 1.9, stroke_width=0,
                       fill_color=SLATE if k % 2 == 0 else GOLD, fill_opacity=0).move_to(a)
            h.col_x = COL_X[k]
            halos.add(h)

        def glow(m):
            pv, g = self.p.get_value(), self.glow.get_value()
            for h in m:
                i = intensity(h.col_x, pv)
                h.set_fill(opacity=0.55 * g * max(0.0, 2 * i - 1))

        halos.add_updater(glow)
        halos.set_z_index(-0.5)
        self.halos = halos
        self.add(halos)

        # "planes alternate between pure nickel and pure aluminum"
        self.play(Indicate(VGroup(*self.col_lbls[0::2]), color=SLATE, scale_factor=1.3), run_time=1.2)
        self.play(Indicate(VGroup(*self.col_lbls[1::2]), color=TEAL, scale_factor=1.3), run_time=1.2)
        self.play(FadeIn(self.dial), FadeIn(needle), self.bar_op.animate.set_value(1.0),
                  self.glow.animate.set_value(1.0), run_time=1.0)

        self.wait_until(0.24, "B02", t0)
        self.tilt_to(-1, 2.6)                 # s < 0: channeled along the Ni planes
        self.wait_until(0.47, "B02", t0)
        self.tilt_to(1, 3.4)                  # s > 0: channeled along the Al planes
        self.wait_until(0.70, "B02", t0)
        self.tilt_to(-1, 1.6)                 # faster slosh
        self.tilt_to(1, 1.6)
        self.tilt_to(-1, 1.6)
        self.finish_beat("B02", t0)

    # ---------- B03 — a guest atom reveals its sublattice ----------
    def b03_guest(self):
        t0 = self.time
        D = DURS["B03"]
        self.wait_until(0.12, "B03", t0)

        # third element replaces a few Al sites
        guests = VGroup()
        anims = []
        for (k, j) in GUEST_SITES:
            a = self.atoms[(k, j)]
            g = Circle(radius=R_AL + 0.01, stroke_color=INK, stroke_width=1.5,
                       fill_color=CRIMSON, fill_opacity=1).move_to(a)
            guests.add(g)
            anims.append(FadeTransform(a, g))
        third_x = lambda: 1.05
        self.third_op = ValueTracker(0.0)
        third_bar = self.make_bar(third_x, I_AL, CRIMSON, 0.8, self.third_op)
        third_lbl = crisp_text("third element", 13, color=INK).move_to([1.05, BAR_LBL_Y, 0])
        self.add(third_bar)
        self.play(*anims, self.bar_shift.animate.set_value(1.0), run_time=1.4)
        self.play(self.third_op.animate.set_value(1.0), FadeIn(third_lbl), run_time=0.8)

        # tilt back and forth: the third element follows Al, not Ni
        self.wait_until(0.30, "B03", t0)
        self.tilt_to(1, 1.6)
        self.tilt_to(-1, 1.6)
        self.tilt_to(1, 1.6)

        # bracket: crimson bar tracks the Al bar
        self.wait_until(0.55, "B03", t0)
        y = -0.47
        xa, xt = self.al_x(), 1.05
        bracket = VGroup(
            Line([xa, y, 0], [xt, y, 0], color=INK, stroke_width=3),
            Line([xa, y, 0], [xa, y - 0.12, 0], color=INK, stroke_width=3),
            Line([xt, y, 0], [xt, y - 0.12, 0], color=INK, stroke_width=3),
        )
        same = crisp_text("same sublattice", 14, color=INK).next_to(bracket, UP, buff=0.08)
        self.play(Create(bracket), FadeIn(same), run_time=1.0)
        self.tilt_to(-1, 1.6)
        self.tilt_to(1, 1.6)

        # ALCHEMI title replaces the wave label
        self.wait_until(0.72, "B03", t0)
        title = Text("ALCHEMI", font_size=24, color=INK, weight=BOLD)
        title.move_to([-1.65 + title.width / 2, 3.08, 0])
        under = Line(title.get_corner(DL) + DOWN * 0.1, title.get_corner(DR) + DOWN * 0.1,
                     color=GOLD, stroke_width=6)
        self.play(FadeOut(self.wave_lbl), run_time=0.5)
        self.play(Write(title), Create(under), run_time=1.2)
        self.finish_beat("B03", t0)
