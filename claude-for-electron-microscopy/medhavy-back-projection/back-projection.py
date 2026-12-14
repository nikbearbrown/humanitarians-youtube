"""back-projection.py — TEM Chapter 12, Back-projection.

A projection sums an object along parallel lines; back-projection smears it
back through an empty volume as a band of rays. Bands from different angles
add where they cross. One Gaussian is well described by 2 projections; six
Gaussians need 16 to reach a similar certainty (Fig. 12.5). Raw
back-projection is hazy; weighting sharpens it (Fig. 12.6).

Every image is computed, not hand-drawn: analytic Gaussian projections, summed
back-projections over evenly spaced angles, and a ramp-filtered version for
the weighted result.

Shorts series (portrait only):
  manim -r 1080,1920 --fps 30 --disable_caching back-projection.py BackProjection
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
SQ = np.array([0.25, 1.2, 0])     # centre of the reconstruction field
S = 2.6                           # its side
BASE_Y = -1.75                    # bottom projection baseline
PROF_H = 1.0
LEFT_BASE_X = SQ[0] - S / 2 - 0.12
LEFT_PROF_W = 0.45
N_PIX = 220
N_RAYS = 110

ONE = [(0.3, 0.2)]
ONE_SIG = 0.13
SIX = [(-0.62, 0.08), (-0.35, -0.65), (-0.08, 0.62), (0.18, -0.2), (0.42, 0.35), (0.65, -0.42)]
SIX_SIG = 0.085

g = np.linspace(-1, 1, N_PIX)
UU, VV = np.meshgrid(g, -g)       # row 0 = top of the square (v = +1)


def to_screen(u, v):
    return SQ + np.array([u, v, 0]) * S / 2


def obj(blobs, sig):
    return sum(np.exp(-((UU - u) ** 2 + (VV - v) ** 2) / (2 * sig ** 2)) for u, v in blobs)


def proj(blobs, sig, theta):
    """Analytic projection of the Gaussians onto the s axis at angle theta."""
    def p(s):
        s = np.asarray(s, dtype=float)
        return sum(np.sqrt(2 * PI) * sig * np.exp(-(s - (u * np.cos(theta) + v * np.sin(theta))) ** 2 / (2 * sig ** 2))
                   for u, v in blobs)
    return p


def backproject(blobs, sig, n, weighted=False):
    out = np.zeros_like(UU)
    s_grid = np.linspace(-2, 2, 2048)
    freqs = np.abs(np.fft.fftfreq(s_grid.size, d=s_grid[1] - s_grid[0]))
    for k in range(n):
        th = k * PI / n
        p = proj(blobs, sig, th)(s_grid)
        if weighted:
            p = np.real(np.fft.ifft(np.fft.fft(p) * freqs))
        out += np.interp(UU * np.cos(th) + VV * np.sin(th), s_grid, p)
    return out


def hex_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=float)


W_RGB, G_RGB, C_RGB, T_RGB = hex_rgb("#FFFFFF"), hex_rgb(GOLD), hex_rgb(CRIMSON), hex_rgb(TEAL)


def heat(vals, alpha=None):
    """white -> gold -> crimson map for summed intensity (vals in 0..1)."""
    t = np.clip(vals, 0, 1)[..., None]
    lo = W_RGB + (G_RGB - W_RGB) * np.clip(t / 0.55, 0, 1)
    rgb = np.where(t < 0.55, lo, G_RGB + (C_RGB - G_RGB) * np.clip((t - 0.55) / 0.45, 0, 1))
    a = np.full(vals.shape, 255.0) if alpha is None else 255 * np.clip(alpha, 0, 1)
    return np.dstack([rgb, a]).astype(np.uint8)


def teal_img(f):
    a = 255 * np.clip(f / f.max(), 0, 1) * 0.9
    rgb = np.broadcast_to(T_RGB, f.shape + (3,))
    return np.dstack([rgb, a]).astype(np.uint8)


def image(arr):
    m = ImageMobject(arr)
    m.height = S
    m.move_to(SQ)
    return m


class BackProjection(MedhavyScene):
    def construct(self):
        self.PORTRAIT = PORTRAIT
        self.init_captions(build_caption_schedule(SHEET, DURS, NARR), -safe_half_h() + 0.5)
        self.question_card(NARR["B00Q"], DURS["B00Q"])

        self.square = Square(side_length=S, color=SLATE, stroke_width=3).move_to(SQ)
        self.b00_projection()
        self.b01_smear()
        self.b02_cross()
        self.b03_six()
        self.b04_weighted()

    # ---------- helpers ----------
    def finish_beat(self, bid, t0):
        """Pad the beat so it lasts exactly its measured narration length."""
        left = DURS[bid] - (self.time - t0)
        if left > 0.05:
            self.wait(left)

    def wait_until(self, t0, at):
        self.wait(max(at - (self.time - t0), 0.1))

    def top_label(self, text):
        return crisp_text(text, 17, color=INK).move_to([SQ[0], SQ[1] + S / 2 + 0.3, 0])

    def rays(self, p, vertical, color):
        """Band of thin rays, opacity proportional to the profile value."""
        pmax = max(p(np.linspace(-1, 1, 400)))
        w = S / N_RAYS
        grp = VGroup()
        for c in np.linspace(-1 + 1 / N_RAYS, 1 - 1 / N_RAYS, N_RAYS):
            val = p(c) / pmax
            if val < 0.02:
                continue
            if vertical:
                r = Rectangle(width=w * 1.02, height=S, stroke_width=0, fill_color=color,
                              fill_opacity=0.85 * val).move_to(to_screen(c, 0))
            else:
                r = Rectangle(width=S, height=w * 1.02, stroke_width=0, fill_color=color,
                              fill_opacity=0.85 * val).move_to(to_screen(0, c))
            grp.add(r)
        return grp

    # ---------- B00 — what a projection is ----------
    def b00_projection(self):
        t0 = self.time
        self.blob = image(teal_img(obj(ONE, ONE_SIG)))
        self.play(Create(self.square), run_time=0.8)
        self.play(FadeIn(self.blob), run_time=0.8)

        p = proj(ONE, ONE_SIG, 0.0)
        pmax = p(ONE[0][0])
        x0, x1 = SQ[0] - S / 2, SQ[0] + S / 2
        self.baseline = Line([x0, BASE_Y, 0], [x1, BASE_Y, 0], color=INK, stroke_width=3)
        self.profile = FunctionGraph(lambda x: BASE_Y + PROF_H * p((x - SQ[0]) / (S / 2)) / pmax,
                                     x_range=[x0, x1, 0.01], color=CRIMSON, stroke_width=5)
        lbl = crisp_text("projection", 15, color=INK).next_to(self.baseline, DOWN, buff=0.12)
        self.play(Create(self.baseline), run_time=0.6)

        lines = VGroup(*[
            Line([x, SQ[1] + S / 2, 0], [x, BASE_Y + 0.02, 0], color=SLATE, stroke_width=2, stroke_opacity=0.35)
            for x in np.linspace(x0 + 0.1, x1 - 0.1, 14)
        ])
        self.wait_until(t0, 2.6)
        self.play(LaggedStart(*[Create(l) for l in lines], lag_ratio=0.15),
                  Create(self.profile, rate_func=linear), run_time=4.0)
        self.play(FadeOut(lines), FadeIn(lbl), run_time=0.8)
        self.finish_beat("B00", t0)
        self.p_lbl = lbl

    # ---------- B01 — one back-projection is a smear ----------
    def b01_smear(self):
        t0 = self.time
        self.play(FadeOut(self.blob), run_time=0.8)
        lift = (SQ[1] - S / 2) - BASE_Y
        self.play(self.profile.animate.shift(UP * lift), FadeOut(self.p_lbl), FadeOut(self.baseline), run_time=1.2)
        band = self.rays(proj(ONE, ONE_SIG, 0.0), True, CRIMSON)
        self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in band], lag_ratio=0.0),
                  self.profile.animate.shift(UP * S).set_stroke(opacity=0), run_time=2.4)
        self.remove(self.profile)
        self.add(self.square)
        self.label = self.top_label("1 back-projection")
        self.play(FadeIn(self.label), run_time=0.6)
        self.finish_beat("B01", t0)
        self.band_v = band

    # ---------- B02 — two directions cross ----------
    def b02_cross(self):
        t0 = self.time
        p = proj(ONE, ONE_SIG, PI / 2)
        pmax = p(ONE[0][1])
        y0, y1 = SQ[1] - S / 2, SQ[1] + S / 2
        lbase = Line([LEFT_BASE_X, y0, 0], [LEFT_BASE_X, y1, 0], color=INK, stroke_width=3)
        lprof = ParametricFunction(
            lambda t: np.array([LEFT_BASE_X - LEFT_PROF_W * p((t - SQ[1]) / (S / 2)) / pmax, t, 0]),
            t_range=[y0, y1], color=SLATE, stroke_width=5)
        self.play(Create(lbase), Create(lprof), run_time=1.2)
        band = self.rays(p, False, SLATE)
        self.play(LaggedStart(*[GrowFromEdge(r, LEFT) for r in band], lag_ratio=0.0), run_time=2.0)
        self.add(self.square)

        # where the two bands cross, intensities add: show only the excess over one band
        bp = backproject(ONE, ONE_SIG, 2)
        single = bp.max() / 2
        excess = np.clip((bp - single) / single, 0, 1)
        spot = image(heat(0.55 + 0.45 * excess, alpha=excess ** 0.7))
        new_lbl = self.top_label("2 back-projections")
        self.wait_until(t0, 5.4)
        self.play(FadeIn(spot), FadeOut(self.label), FadeIn(new_lbl), run_time=1.2)
        self.label = new_lbl

        u, v = ONE[0]
        ring = Circle(radius=2 * ONE_SIG * S / 2, color=TEAL, stroke_width=4).move_to(to_screen(u, v))
        self.wait_until(t0, 10.5)
        self.play(Create(ring), run_time=0.5)
        self.wait(1.0)
        self.play(FadeOut(ring), run_time=0.5)
        self.finish_beat("B02", t0)
        self.b02_mobs = Group(self.band_v, band, spot, lbase, lprof)

    # ---------- B03 — six blobs need more angles ----------
    def b03_six(self):
        t0 = self.time
        self.play(FadeOut(self.b02_mobs), FadeOut(self.label), run_time=0.8)
        self.add(self.square)
        blobs = image(teal_img(obj(SIX, SIX_SIG)))
        self.play(FadeIn(blobs), run_time=0.7)
        self.wait(1.6)
        self.play(FadeOut(blobs), run_time=0.7)

        def recon(n):
            bp = backproject(SIX, SIX_SIG, n)
            return image(heat(bp / bp.max()))

        counter = crisp_text("projections: 2", 17, color=INK).move_to(self.top_label("x").get_center())
        img = recon(2)
        self.wait_until(t0, 4.2)
        self.play(FadeIn(img), FadeIn(counter), run_time=1.0)
        self.add(self.square)

        for n, at in ((4, 10.4), (8, 13.8), (16, 17.4)):
            self.wait_until(t0, at)
            new = recon(n)
            new_c = crisp_text(f"projections: {n}", 17, color=INK).move_to(counter)
            self.play(FadeIn(new), FadeOut(counter), FadeIn(new_c), run_time=1.0)
            self.remove(img)
            self.add(self.square)
            img, counter = new, new_c

        rings = VGroup(*[Circle(radius=2 * SIX_SIG * S / 2, color=TEAL, stroke_width=4).move_to(to_screen(u, v))
                         for u, v in SIX])
        self.wait_until(t0, 20.6)
        self.play(Create(rings), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(rings), run_time=0.5)
        self.finish_beat("B03", t0)
        self.img, self.counter = img, counter

    # ---------- B04 — raw is hazy, weighting sharpens ----------
    def b04_weighted(self):
        t0 = self.time
        cap_y = SQ[1] - S / 2 - 0.45
        raw = crisp_text("raw: hazy", 18, color=INK).move_to([SQ[0], cap_y, 0])
        self.play(FadeIn(raw), run_time=0.7)
        w = backproject(SIX, SIX_SIG, 16, weighted=True)
        w = np.clip(w / w.max(), 0, 1)
        sharp = image(heat(w))
        done = crisp_text("weighted: sharp", 18, color=INK).move_to(raw)
        self.wait_until(t0, 3.8)
        self.play(FadeIn(sharp), FadeOut(raw), FadeIn(done), run_time=1.4)
        self.remove(self.img)
        self.add(self.square)
        under = Line(done.get_corner(DL) + DOWN * 0.1, done.get_corner(DR) + DOWN * 0.1, color=GOLD, stroke_width=6)
        self.play(Create(under), run_time=0.5)
        self.finish_beat("B04", t0)
