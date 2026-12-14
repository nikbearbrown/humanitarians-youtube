"""defocus-reveals-phase.py — TEM Chapter 9, Focal-Series Reconstruction.

A thin phase object leaves the amplitude unchanged, so the ideal image is
I = 1. In the complex plane the image is a projection onto the real axis;
the scattered part (along Im) casts no shadow. A lens phase shift chi rotates
the projection axis, the scattered part casts a shadow |s| sin chi, and
contrast appears. Several angles rebuild the whole wave (tomographic view).

Shorts series (portrait only):
  manim -r 1080,1920 --fps 30 --disable_caching defocus-reveals-phase.py DefocusRevealsPhase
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

# ---- complex plane geometry ----
X0, Y0 = -1.2, -0.75          # origin of the complex plane
UNIT = 2.1                    # length of the unscattered (unit) arrow
SC = 0.7                      # length of the scattered arrow (thin-specimen regime)
AX_LEN = 2.55                 # drawn length of the projection axis
CHI_MAX = 50 * DEGREES
GHOSTS = [20 * DEGREES, 45 * DEGREES, 70 * DEGREES]
O = np.array([X0, Y0, 0])
BASE = O + RIGHT * UNIT
TIP = BASE + UP * SC


def udir(chi):
    return np.array([np.cos(chi), np.sin(chi), 0])


def foot(p, chi):
    u = udir(chi)
    return O + np.dot(p - O, u) * u


class DefocusRevealsPhase(MedhavyScene):
    def construct(self):
        self.PORTRAIT = PORTRAIT
        self.init_captions(build_caption_schedule(SHEET, DURS, NARR), -safe_half_h() + 0.5)
        self.question_card(NARR["B00Q"], DURS["B00Q"])

        self.b00_flat_image()
        self.b01_plane()
        self.b02_rotate()
        self.b03_tomography()

    # ---------- helpers ----------
    def finish_beat(self, bid, t0):
        left = DURS[bid] - (self.time - t0)
        if left > 0.05:
            self.wait(left)

    def wait_until(self, bid, t0, frac):
        left = frac * DURS[bid] - (self.time - t0)
        if left > 0.05:
            self.wait(left)

    # ---------- B00 — phase changes, image is flat ----------
    def b00_flat_image(self):
        t0 = self.time
        WY, AMP, LAM, SX = 2.15, 0.4, 1.0, -0.3
        DPH = 1.6                          # drawn phase shift (radians)
        hw = safe_half_w()
        k = 2 * PI / LAM
        slab = Rectangle(width=0.14, height=1.5, color=SLATE, stroke_width=3,
                         fill_color=SLATE, fill_opacity=0.6).move_to([SX, WY, 0])
        slab_lbl = crisp_text("thin specimen", 15, color=INK).next_to(slab, UP, buff=0.15)
        w_in = FunctionGraph(lambda x: WY + AMP * np.sin(k * (x - SX)), x_range=[-hw, SX - 0.07, 0.01],
                             color=TEAL, stroke_width=6)
        ghost = DashedVMobject(FunctionGraph(lambda x: WY + AMP * np.sin(k * (x - SX)),
                                             x_range=[SX + 0.07, hw, 0.01], color=SLATE, stroke_width=3),
                               num_dashes=40).set_stroke(opacity=0.5)
        w_out = FunctionGraph(lambda x: WY + AMP * np.sin(k * (x - SX) - DPH), x_range=[SX + 0.07, hw, 0.01],
                              color=TEAL, stroke_width=6)
        self.play(FadeIn(slab), FadeIn(slab_lbl), run_time=0.8)
        self.play(Create(w_in), run_time=1.2, rate_func=linear)
        self.play(Create(ghost), Create(w_out), run_time=1.4, rate_func=linear)

        # phase bracket between a ghost trough and the shifted trough
        xg = SX + 0.75 * LAM                     # ghost trough
        xs = xg + DPH / k                        # shifted trough
        by = WY - AMP - 0.14
        ph = VGroup(Line([xg, by, 0], [xs, by, 0], color=CRIMSON, stroke_width=6),
                    Line([xg, by - 0.08, 0], [xg, by + 0.08, 0], color=CRIMSON, stroke_width=5),
                    Line([xs, by - 0.08, 0], [xs, by + 0.08, 0], color=CRIMSON, stroke_width=5))
        ph_lbl = crisp_text("phase shift", 15, color=INK).next_to(ph, DOWN, buff=0.1)
        # amplitude bracket at a shifted crest (same height as before)
        xc = SX + (PI / 2 + DPH) / k + LAM
        am = VGroup(Line([xc, WY, 0], [xc, WY + AMP, 0], color=GOLD, stroke_width=7),
                    Line([xc - 0.08, WY, 0], [xc + 0.08, WY, 0], color=GOLD, stroke_width=6),
                    Line([xc - 0.08, WY + AMP, 0], [xc + 0.08, WY + AMP, 0], color=GOLD, stroke_width=6))
        am_lbl = crisp_text("amplitude = 1", 15, color=INK)
        am_lbl.move_to([min(xc, hw - am_lbl.width / 2), WY + AMP + 0.25, 0])
        self.wait_until("B00", t0, 0.17)
        self.play(Create(ph), FadeIn(ph_lbl), run_time=0.9)
        self.wait_until("B00", t0, 0.30)
        self.play(Create(am), FadeIn(am_lbl), run_time=0.9)

        # the image: flat, I = 1
        panel = Square(1.9, color=INK, stroke_width=4, fill_color=GREY_B, fill_opacity=0).move_to([0, -0.45, 0])
        p_lbl = crisp_text("image", 15, color=INK).next_to(panel, UP, buff=0.12)
        self.wait_until("B00", t0, 0.47)
        self.play(Create(panel), FadeIn(p_lbl), run_time=0.8)
        self.play(panel.animate.set_fill(opacity=1), run_time=1.2)
        i1 = crisp_text("I = 1", 40, color=INK).move_to(panel)
        self.wait_until("B00", t0, 0.66)
        self.play(FadeIn(i1, scale=1.3), run_time=0.6)
        self.finish_beat("B00", t0)
        self.b00_mobs = VGroup(slab, slab_lbl, w_in, ghost, w_out, ph, ph_lbl, am, am_lbl, panel, p_lbl, i1)

    # ---------- B01 — complex plane, zero shadow ----------
    def b01_plane(self):
        t0 = self.time
        self.play(FadeOut(self.b00_mobs), run_time=0.8)
        hw = safe_half_w()
        re_ax = Arrow([X0 - 0.35, Y0, 0], [hw - 0.2, Y0, 0], buff=0, color=INK, stroke_width=3,
                      max_tip_length_to_length_ratio=0.05)
        im_ax = Arrow([X0, Y0 - 0.45, 0], [X0, 2.15, 0], buff=0, color=INK, stroke_width=3,
                      max_tip_length_to_length_ratio=0.05)
        re_lbl = crisp_text("Re", 16, color=INK).next_to(re_ax.get_end(), RIGHT, buff=0.06)
        im_lbl = crisp_text("Im", 16, color=INK).next_to(im_ax.get_end(), RIGHT, buff=0.12)
        self.play(GrowArrow(re_ax), GrowArrow(im_ax), FadeIn(re_lbl), FadeIn(im_lbl), run_time=1.2)

        self.unit = Arrow(O, BASE, buff=0, color=SLATE, stroke_width=6, max_tip_length_to_length_ratio=0.1)
        u_lbl = crisp_text("unscattered part", 14, color=INK).next_to(self.unit, UP, buff=0.12).shift(LEFT * 0.1)
        self.wait_until("B01", t0, 0.12)
        self.play(GrowArrow(self.unit), FadeIn(u_lbl), run_time=1.0)
        self.scat = Arrow(BASE, TIP, buff=0, color=TEAL, stroke_width=8, max_tip_length_to_length_ratio=0.3)
        s_lbl = crisp_text("scattered\npart", 14, color=INK, line_spacing=1.0).next_to(self.scat, RIGHT, buff=0.1)
        self.wait_until("B01", t0, 0.25)
        self.play(GrowArrow(self.scat), FadeIn(s_lbl), run_time=1.0)

        # the image keeps only the projection onto Re: the crimson axis
        self.chi = ValueTracker(0)
        self.axis = always_redraw(lambda: Line(O, O + udir(self.chi.get_value()) * AX_LEN,
                                               color=CRIMSON, stroke_width=18, stroke_opacity=0.85))
        ax_lbl = crisp_text("projection axis\n(what the image keeps)", 14, color=INK, line_spacing=1.0)
        ax_lbl.next_to([X0 + 1.25, Y0, 0], DOWN, buff=0.5)
        self.wait_until("B01", t0, 0.55)
        self.add(self.axis)
        self.bring_to_front(self.unit, self.scat)
        self.play(Create(self.axis), FadeIn(ax_lbl), run_time=1.0)

        # drop-lines and the shadow on the axis
        def drop_tip():
            c = self.chi.get_value()
            g = VGroup(DashedLine(TIP, foot(TIP, c), color=GOLD, stroke_width=5, dash_length=0.08))
            if np.linalg.norm(foot(BASE, c) - BASE) > 0.1:
                g.add(DashedLine(BASE, foot(BASE, c), color=SLATE, stroke_width=3, dash_length=0.08))
            return g

        def shadow():
            c = self.chi.get_value()
            a, b = foot(BASE, c), foot(TIP, c)
            if np.linalg.norm(b - a) < 0.03:
                return Dot(a, radius=0.08, color=GOLD, stroke_color=INK, stroke_width=2)
            return Line(a, b, color=GOLD, stroke_width=12)

        self.drop = always_redraw(drop_tip)
        self.shadow = always_redraw(shadow)
        self.wait_until("B01", t0, 0.72)
        self.play(Create(self.drop), run_time=1.0)
        self.add(self.shadow)
        sh_lbl = crisp_text("shadow = 0", 15, color=INK).next_to(BASE, DOWN, buff=0.2)
        self.play(FadeIn(self.shadow, scale=0.5), FadeIn(sh_lbl), run_time=0.7)
        self.finish_beat("B01", t0)
        self.plane = VGroup(re_ax, im_ax, re_lbl, im_lbl)
        self.b01_lbls = VGroup(u_lbl, s_lbl, ax_lbl, sh_lbl)

    # ---------- B02 — rotate the projection axis ----------
    def b02_rotate(self):
        t0 = self.time
        u_lbl, s_lbl, ax_lbl, sh_lbl = self.b01_lbls
        self.play(FadeOut(ax_lbl), FadeOut(sh_lbl), FadeOut(u_lbl), FadeOut(s_lbl), run_time=0.6)

        # small image panel above the plane: contrast grows with sin(chi)
        pc = np.array([0.75, 2.75, 0])
        side = 0.95

        def image_panel():
            c = np.sin(self.chi.get_value())
            sq = Square(side, color=INK, stroke_width=3, fill_color=GREY_B, fill_opacity=1).move_to(pc)
            dots = VGroup(*[Dot(pc + np.array([i * 0.28, j * 0.28, 0]), radius=0.07, color=INK,
                                fill_opacity=0.85 * c) for i in (-1, 0, 1) for j in (-1, 0, 1)])
            return VGroup(sq, dots)

        img = always_redraw(image_panel)
        img_lbl = crisp_text("image", 15, color=INK).next_to(Square(side).move_to(pc), LEFT, buff=0.15)
        self.play(FadeIn(img), FadeIn(img_lbl), run_time=0.8)

        arc = always_redraw(lambda: Arc(radius=0.55, start_angle=0, angle=max(self.chi.get_value(), 1e-3),
                                        arc_center=O, color=GOLD, stroke_width=7))
        chi_lbl = always_redraw(lambda: crisp_text("χ", 22, color=INK, slant=ITALIC).move_to(
            O + udir(self.chi.get_value() / 2) * 0.8))
        self.wait_until("B02", t0, 0.12)
        self.add(arc, chi_lbl)
        tag = crisp_text("defocus", 15, color=INK).move_to(O + np.array([0.55, -0.32, 0]))
        self.play(self.chi.animate.set_value(0.25 * CHI_MAX), FadeIn(tag), run_time=1.2)
        self.wait_until("B02", t0, 0.42)
        self.play(self.chi.animate.set_value(CHI_MAX), run_time=4.0, rate_func=smooth)

        sh_lbl2 = crisp_text("shadow", 15, color=INK)
        mid = (foot(BASE, CHI_MAX) + foot(TIP, CHI_MAX)) / 2
        sh_lbl2.move_to(mid + udir(CHI_MAX + PI / 2) * 0.32)
        self.wait_until("B02", t0, 0.80)
        self.play(FadeIn(sh_lbl2), Indicate(self.shadow, color=GOLD, scale_factor=1.15), run_time=1.0)
        self.finish_beat("B02", t0)
        self.b02_mobs = VGroup(img, img_lbl, arc, chi_lbl, tag, sh_lbl2)
        self.s_lbl = s_lbl

    # ---------- B03 — several views rebuild the wave ----------
    def b03_tomography(self):
        t0 = self.time
        for m in (self.axis, self.drop, self.shadow, *self.b02_mobs):
            m.clear_updaters()
        self.play(FadeOut(self.b02_mobs), FadeOut(self.axis), FadeOut(self.drop), FadeOut(self.shadow),
                  run_time=0.8)

        ghosts, shadows, drops = VGroup(), VGroup(), VGroup()
        for c in GHOSTS:
            ghosts.add(Line(O, O + udir(c) * 2.6, color=CRIMSON, stroke_width=14, stroke_opacity=0.4))
            drops.add(DashedLine(TIP, foot(TIP, c), color=GOLD, stroke_width=3, dash_length=0.07))
            shadows.add(Line(foot(BASE, c), foot(TIP, c), color=GOLD, stroke_width=12))
        self.bring_to_front(self.unit, self.scat)
        for i in range(3):
            self.play(FadeIn(ghosts[i]), Create(drops[i]), Create(shadows[i]), run_time=1.0)
            self.bring_to_front(self.unit, self.scat)
            self.wait(0.6)

        # the three shadows fly into a stack in the upper frame
        self.wait_until("B03", t0, 0.40)
        stack = VGroup()
        for i, sh in enumerate(shadows):
            L = np.linalg.norm(sh.get_end() - sh.get_start())
            stack.add(Line([0.5, 2.15 + 0.3 * i, 0], [0.5 + L, 2.15 + 0.3 * i, 0], color=GOLD, stroke_width=12))
        st_lbl = crisp_text("views", 15, color=INK).next_to(stack, LEFT, buff=0.2)
        self.play(*[Transform(shadows[i], stack[i]) for i in range(3)], FadeOut(drops), run_time=1.5)
        self.play(FadeIn(st_lbl), run_time=0.5)

        # combined: the scattered arrow redrawn bright
        self.wait_until("B03", t0, 0.62)
        bright = Arrow(BASE, TIP, buff=0, color=TEAL, stroke_width=14, max_tip_length_to_length_ratio=0.35)
        self.play(ReplacementTransform(shadows.copy(), bright), FadeOut(self.scat), run_time=1.4)

        t1 = crisp_text("real + imaginary", 17, color=INK)
        ar = Arrow(LEFT * 0.25, RIGHT * 0.25, buff=0, color=INK, stroke_width=4, max_tip_length_to_length_ratio=0.35)
        t2 = crisp_text("full wavefunction", 17, color=INK)
        label = VGroup(t1, ar, t2).arrange(RIGHT, buff=0.12)
        if label.width > 2 * safe_half_w():
            label.scale_to_fit_width(2 * safe_half_w())
        label.move_to([0, 3.15, 0])
        under = Line(label.get_corner(DL) + DOWN * 0.1, label.get_corner(DR) + DOWN * 0.1, color=TEAL, stroke_width=5)
        self.play(FadeIn(label), Create(under), run_time=1.0)
        self.finish_beat("B03", t0)
