"""gen_search.py -- the self-check and the plates for Ep. 22.

Run:  python -I assets/gen_search.py

TEN claims are ASSERTED. If any one fails, NOTHING is written: a plate that
disagrees with the narration is worse than no plate at all.

Plates carry IMAGERY ONLY -- no text, no ticks, no legend. Every label on
screen is placed by scenes.py OUTSIDE the plate, because a plate reaches
Manim as an ImageMobject and GATE B is nearly blind to its interior.

COLOUR MAP -- fixed across all five plates, never flipped:
    terracotta  THE STONE, and the quantity that does not fit
    ink         what the search actually does: the flown path, the bars,
                the curve
    ghost/faint scaffolding only -- grid, axes, rails, the field outline
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import search as S  # noqa: E402

OUT = os.path.join(HERE, "plots")

CREAM = (242, 240, 233)
INK = (61, 57, 41)
SOFT = (110, 106, 87)
GHOST = (185, 180, 160)
FAINT = (214, 210, 196)
ACC = (217, 119, 87)

SS = 3

# Filled by the plates, consumed by scenes.py so that a mark placed OUTSIDE
# the plate still lands on the right feature inside it.
STONE_XY = None     # plate_field(): (dx, dy) in plate widths from centre
KINK_XY = None      # plate_rate():  (dx, dy) in plate widths from centre
PANEL_DX = None     # plate_gsd():   centre of each panel, in plate widths


def canvas(w, h):
    im = Image.new("RGB", (w * SS, h * SS), CREAM)
    return im, ImageDraw.Draw(im, "RGBA")


def finish(im, name, w, h):
    im = im.resize((w, h), Image.LANCZOS)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    im.save(p)
    return p


def line(dr, pts, col, w=2, alpha=255):
    if len(pts) < 2:
        return
    dr.line([(x * SS, y * SS) for (x, y) in pts], fill=col + (alpha,),
            width=max(int(w * SS), 1), joint="curve")


def dot(dr, x, y, r, col, alpha=255):
    dr.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS],
               fill=col + (alpha,))


def bar(dr, x0, y0, x1, y1, col, alpha=255):
    dr.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=col + (alpha,))


def dashed(dr, x0, y0, x1, y1, col, w=2, on=12, off=10, alpha=255):
    n = int(math.hypot(x1 - x0, y1 - y0))
    if n == 0:
        return
    ux, uy = (x1 - x0) / n, (y1 - y0) / n
    t = 0.0
    while t < n:
        t2 = min(t + on, n)
        line(dr, [(x0 + ux * t, y0 + uy * t), (x0 + ux * t2, y0 + uy * t2)],
             col, w, alpha)
        t = t2 + off


# ---------------------------------------------------------------------------
#  The ten claims
# ---------------------------------------------------------------------------
def selfcheck():
    rep = []
    g = {r["n_px"]: r for r in S.grade_table()}

    # C1 -- the geometry the whole film rests on.
    gsd = S.gsd_m(30.0)
    assert abs(gsd - 0.0082239) < 1e-6, gsd
    rep.append("C1  GSD = p*h/f: at 30 m this camera resolves %.2f cm of "
               "ground per pixel" % (gsd * 100))

    # C2 -- pixels on a 6 cm stone, and the altitude each model grade allows.
    assert abs(S.pixels_on_stone(27.36) - 8.0) < 0.01, S.pixels_on_stone(27.36)
    for n in S.GRADES:
        assert abs(S.pixels_on_stone(S.altitude_for_pixels(n)) - n) < 1e-9
    rep.append("C2  a %.0f cm stone is 16 px at %.1f m, 8 px at %.1f m and "
               "4 px at %.1f m" % (S.STONE_M * 100, g[16]["alt_m"],
                                   g[8]["alt_m"], g[4]["alt_m"]))

    # C3 -- the blur limit. Speed is not free; it is bought with pixels.
    v = S.gsd_m(27.36) / S.EXPOSURE_S
    assert abs(v - 15.0) < 0.05, v
    rep.append("C3  at 1/%.0f s and a one-pixel blur budget, 27.4 m allows "
               "%.1f m/s -- which is exactly where this airframe caps out"
               % (1.0 / S.EXPOSURE_S, v))

    # C4 -- THE SCALING CLAIM. Both swath and allowed speed grow with h, so
    #       ground covered per hour grows as h SQUARED.
    r1, r2 = S.rate_km2_h(10.0), S.rate_km2_h(20.0)
    assert abs(r2 / r1 - 4.0) < 1e-6, (r1, r2, r2 / r1)
    rep.append("C4  below the cap, doubling altitude covers %.1f times the "
               "ground per hour (swath x speed, both linear in h)" % (r2 / r1))

    # C5 -- and ABOVE the cap it is only linear. This is beat B09, and it
    #       comes out of min() in search.py, not an editorial decision.
    r3, r4 = S.rate_km2_h(40.0), S.rate_km2_h(80.0)
    assert abs(r4 / r3 - 2.0) < 1e-6, (r3, r4)
    rep.append("C5  above the airframe's %.0f m/s the same doubling covers "
               "only %.1f times as much -- the payoff halves"
               % (S.V_MAX_MS, r4 / r3))

    # C6 -- the search itself, at the middle grade.
    assert 11.0 < g[8]["hours"] < 11.5, g[8]["hours"]
    assert g[8]["fits"]
    rep.append("C6  %.0f km2 at 8 px takes %.2f flight hours, inside the "
               "%.0f-hour weather window" % (S.AREA_KM2, g[8]["hours"],
                                             S.WINDOW_H))

    # C7 -- the weakest grade does not fit, and that is the stakes.
    assert g[16]["hours"] > S.WINDOW_H * 2.9, g[16]["hours"]
    assert not g[16]["fits"]
    rep.append("C7  the same field at 16 px needs %.1f hours -- %.1f times "
               "the window. That search does not happen at all."
               % (g[16]["hours"], g[16]["hours"] / S.WINDOW_H))

    # C8 -- the two halvings, and the fact that they are NOT equal.
    s1 = g[16]["hours"] / g[8]["hours"]
    s2 = g[8]["hours"] / g[4]["hours"]
    assert abs(s1 - 4.0) < 1e-6 and abs(s2 - 2.0) < 1e-6, (s1, s2)
    rep.append("C8  16->8 px saves %.0fx; 8->4 px saves only %.0fx. The "
               "second halving is worth half the first." % (s1, s2))

    # C9 -- why there is a model at all: nobody can look at the frames.
    f8 = g[8]["frames"]
    hh = S.human_hours(f8)
    assert 74_000 < f8 < 74_500, f8
    assert hh > S.WINDOW_H * 5, hh
    rep.append("C9  that flight returns %s frames. At 4 s each a person "
               "would be looking for %.0f hours -- %.1f times the window "
               "itself" % (f"{f8:,.0f}", hh, hh / S.WINDOW_H))

    # C10 -- and what the model hands back is a walk, not an answer.
    c = S.candidates(f8)
    assert 70 < c < 80, c
    rep.append("C10 at one false positive per thousand frames the shortlist "
               "is %.0f rocks to walk to -- for one stone" % c)

    return rep


# ---------------------------------------------------------------------------
#  Plates
# ---------------------------------------------------------------------------
def _field_poly(cx, cy, rx, ry, n=220):
    """A strewn field: an ellipse roughened slightly so it reads as a FIT
    rather than a drawing. The long axis is the fall direction."""
    th = np.linspace(0, 2 * np.pi, n)
    wob = 1.0 + 0.035 * np.sin(3 * th + 0.6) + 0.02 * np.sin(7 * th + 2.1)
    return [(cx + rx * wob[i] * math.cos(t), cy + ry * wob[i] * math.sin(t))
            for i, t in enumerate(th)]


def plate_field(w=1880, h=950):
    """THE HAYSTACK. The predicted strewn field, the lawnmower track the drone
    actually flies, and one terracotta stone sitting inside it.

    THE TRACK COVERS ONLY PART OF THE FIELD, ON PURPOSE. Drawing a completed
    sweep would quietly promise the search is finished, which is the opposite
    of what the beat says. The unflown rows are ghost dashes.

    THE GRID IS DERIVED FROM THE AREA, NOT CHOSEN. The first version used a
    round `rx * 2 / 6.4` step, which made the ellipse about 13 square
    kilometres while the caption beside it said 20 -- a plate quietly
    contradicting its own label, which no gate can see. One kilometre is now
    sqrt(pi * rx * ry / AREA_KM2) pixels, so counting the squares gives the
    number the beat speaks. (The boundary wobble adds about 0.1%; it is
    cosmetic and is not corrected for.)"""
    global STONE_XY
    im, dr = canvas(w, h)
    cx, cy = w * 0.50, h * 0.50
    rx, ry = w * 0.44, h * 0.30

    step = math.sqrt(math.pi * rx * ry / S.AREA_KM2)
    x = cx - rx * 1.06
    while x < cx + rx * 1.06:
        line(dr, [(x, cy - ry * 1.10), (x, cy + ry * 1.10)], FAINT, 1)
        x += step
    y = cy - ry * 1.10
    while y < cy + ry * 1.10:
        line(dr, [(cx - rx * 1.06, y), (cx + rx * 1.06, y)], FAINT, 1)
        y += step

    poly = _field_poly(cx, cy, rx, ry)
    dr.polygon([(px * SS, py * SS) for px, py in poly], fill=GHOST + (46,))
    line(dr, poly + [poly[0]], GHOST, 3)

    rows, y0, y1 = 13, cy - ry * 0.86, cy + ry * 0.86
    done = 8
    prev_end = None
    for i in range(rows):
        yy = y0 + (y1 - y0) * i / (rows - 1.0)
        frac = 1.0 - ((yy - cy) / ry) ** 2
        if frac <= 0.02:
            continue
        half = rx * 0.92 * math.sqrt(frac)
        a, b = cx - half, cx + half
        if i % 2:
            a, b = b, a
        if i < done:
            if prev_end is not None:
                line(dr, [prev_end, (a, yy)], INK, 2, 180)
            line(dr, [(a, yy), (b, yy)], INK, 2, 215)
            prev_end = (b, yy)
        else:
            dashed(dr, a, yy, b, yy, GHOST, 2, 14, 12)

    sx, sy = cx + rx * 0.44, cy + ry * 0.34
    dot(dr, sx, sy, 5.0, ACC)
    STONE_XY = ((sx / w) - 0.5, 0.5 - (sy / h))
    return finish(im, "field.png", w, h)


def plate_review(w=1880, h=600):
    """THREE DURATIONS ON ONE LINEAR AXIS: the flight, the weather window,
    and what looking at every frame by eye would cost.

    LINEAR, NOT LOG. The beat's point is that the third bar is not somewhat
    longer -- it runs off the end of the week. A log axis would compress
    exactly the fact the plate exists to show."""
    g = {r["n_px"]: r for r in S.grade_table()}
    vals = [g[8]["hours"], S.WINDOW_H, S.human_hours(g[8]["frames"])]
    cols = [INK, SOFT, ACC]

    im, dr = canvas(w, h)
    L, R_, T_, B_ = w * 0.05, w * 0.955, h * 0.15, h * 0.87
    vmax = 90.0
    for i in range(0, int(vmax) + 1, 15):
        x = L + (R_ - L) * i / vmax
        line(dr, [(x, T_ - 10), (x, B_ + 10)], FAINT, 1)

    pitch = (B_ - T_) / len(vals)
    for i, (v, c) in enumerate(zip(vals, cols)):
        y0 = T_ + i * pitch + pitch * 0.18
        y1 = T_ + i * pitch + pitch * 0.74
        bar(dr, L, y0, L + (R_ - L) * min(v, vmax) / vmax, y1, c)

    xw = L + (R_ - L) * S.WINDOW_H / vmax
    dashed(dr, xw, T_ - 10, xw, B_ + 10, INK, 3, 16, 12)
    line(dr, [(L, B_ + 10), (R_, B_ + 10)], GHOST, 2)
    return finish(im, "review.png", w, h)


def _stone_rgb(n=256):
    """ONE stone, drawn once at high resolution. Every panel of gsd.png is
    this same stone; only the sampling changes."""
    yy, xx = np.mgrid[0:n, 0:n]
    cy = cx = (n - 1) / 2.0
    th = np.arctan2(yy - cy, xx - cx)
    rr = np.hypot(yy - cy, xx - cx) / (n / 2.0)
    edge = (0.86 + 0.07 * np.sin(3 * th + 0.9) + 0.045 * np.sin(5 * th + 2.3)
            + 0.028 * np.sin(8 * th - 1.1))
    inside = rr < edge
    relief = 0.62 + 0.38 * np.clip(1.25 - rr * 1.15, 0, 1)
    relief = relief * (1.0 - 0.18 * np.clip((xx - cx + yy - cy) / n, -1, 1))
    img = np.empty((n, n, 3), dtype=float)
    stone = np.empty((n, n, 3), dtype=float)
    base = np.array([70, 62, 55], dtype=float) / 255.0
    for c in range(3):
        img[..., c] = CREAM[c] / 255.0
        stone[..., c] = np.clip(base[c] * relief * 1.9, 0, 1)
    out = np.where(inside[..., None], stone, img)
    return (out * 255).astype(np.uint8)


def plate_gsd(w=1880, h=700):
    """THE SAME STONE, SAMPLED THREE WAYS: 16, 8 and 4 pixels across.

    AREA FILTER ON THE WAY DOWN, NEAREST ON THE WAY UP. Averaging into the
    small grid is what a camera does; magnifying with NEAREST is what makes
    the pixel the visible unit. Smoothing the magnification would erase the
    only thing this plate is for."""
    im, dr = canvas(w, h)
    hi = Image.fromarray(_stone_rgb())

    global PANEL_DX
    panel = int(min(h * 0.70, w * 0.245))
    gap = (w - 3.0 * panel) / 4.0
    top = (h - panel) * 0.46
    PANEL_DX = []
    for i, npx in enumerate(S.GRADES):
        x0 = gap + i * (panel + gap)
        # the stone fills ~0.86 of the source frame, so a grid of npx/0.86
        # samples puts almost exactly npx across the stone itself.
        grid = max(2, int(round(npx / 0.86)))
        small = hi.resize((grid, grid), Image.BOX)
        big = small.resize((int(panel * SS), int(panel * SS)), Image.NEAREST)
        im.paste(big, (int(x0 * SS), int(top * SS)))
        dr.rectangle([x0 * SS, top * SS,
                      (x0 + panel) * SS, (top + panel) * SS],
                     outline=GHOST + (255,), width=int(2 * SS))
        PANEL_DX.append(((x0 + panel / 2.0) / w) - 0.5)
    # the panels' lower edge, so a caption can be hung from it rather than
    # from a guessed y that happens to clear the frame on this one canvas.
    PANEL_DX.append(0.5 - (top + panel) / h)
    return finish(im, "gsd.png", w, h)


def _kink_h():
    return S.V_MAX_MS * S.EXPOSURE_S / S.BLUR_BUDGET_PX / (
        S.PITCH_M / (S.FOCAL_MM / 1000.0))


def plate_rate(w=1880, h=980):
    """GROUND COVERED PER HOUR against altitude, with the kink where the
    airframe's own speed limit takes over from the blur limit.

    PLOTTED LINEAR IN BOTH AXES. On log-log the h^2 stretch and the h^1
    stretch are both straight lines and the kink is a change of slope the
    viewer has to be told about. Linear, the curve visibly stops bending --
    which is the claim."""
    global KINK_XY
    im, dr = canvas(w, h)
    L, R_, T_, B_ = w * 0.07, w * 0.96, h * 0.12, h * 0.84
    hmax, ymax = 80.0, S.rate_km2_h(80.0) * 1.06

    for i in range(0, 5):
        y = B_ - (B_ - T_) * i / 4.0
        line(dr, [(L - 8, y), (R_, y)], FAINT, 1)
        x = L + (R_ - L) * i / 4.0
        line(dr, [(x, T_), (x, B_ + 8)], FAINT, 1)
    line(dr, [(L, T_ - 6), (L, B_)], GHOST, 2)
    line(dr, [(L, B_), (R_, B_)], GHOST, 2)

    def px(hh):
        return L + (R_ - L) * hh / hmax

    def py(r):
        return B_ - (B_ - T_) * r / ymax

    hs = np.linspace(1.0, hmax, 600)
    kink = _kink_h()
    cut = [(px(x), py(S.rate_km2_h(x))) for x in hs if x <= kink]
    rest = [(px(x), py(S.rate_km2_h(x))) for x in hs if x >= kink]
    line(dr, cut, INK, 4)
    line(dr, rest, INK, 4, 150)

    kx, ky = px(kink), py(S.rate_km2_h(kink))
    dashed(dr, kx, ky, kx, B_, ACC, 2, 11, 9)
    dot(dr, kx, ky, 6.0, ACC)
    KINK_XY = ((kx / w) - 0.5, 0.5 - (ky / h))
    return finish(im, "rate.png", w, h)


def plate_payoff(w=1880, h=980):
    """WHAT EACH HALVING BUYS: flight hours for the three model grades.

    LOG AXIS, AND FOR ONE REASON. On a log axis an EQUAL saving is an EQUAL
    drop, so the second step visibly falling short of the first IS the
    finding rather than a drawing choice. The bar that overruns the weather
    window is the accented one."""
    g = {r["n_px"]: r for r in S.grade_table()}
    im, dr = canvas(w, h)
    L, R_, T_, B_ = w * 0.09, w * 0.95, h * 0.13, h * 0.82
    lo, hi_ = math.log10(3.0), math.log10(60.0)

    def py(v):
        return B_ - (B_ - T_) * (math.log10(v) - lo) / (hi_ - lo)

    for d in (3, 5, 10, 20, 30, 50):
        line(dr, [(L - 8, py(d)), (R_, py(d))], FAINT, 1)
    line(dr, [(L, T_ - 6), (L, B_ + 6)], GHOST, 2)
    line(dr, [(L, B_ + 6), (R_, B_ + 6)], GHOST, 2)

    pitch = (R_ - L) / 3.0
    xs, ys = [], []
    for i, n in enumerate(S.GRADES):
        hrs = g[n]["hours"]
        x0 = L + i * pitch + pitch * 0.22
        x1 = L + i * pitch + pitch * 0.78
        col = ACC if not g[n]["fits"] else INK
        bar(dr, x0, py(hrs), x1, B_ + 6, col)
        xs.append((x0 + x1) / 2.0)
        ys.append(py(hrs))

    for i in range(2):
        line(dr, [(xs[i], ys[i]), (xs[i + 1], ys[i])], SOFT, 2, 225)
        line(dr, [(xs[i + 1], ys[i]), (xs[i + 1], ys[i + 1])], SOFT, 4, 225)
    dashed(dr, L, py(S.WINDOW_H), R_, py(S.WINDOW_H), SOFT, 3, 16, 12)
    return finish(im, "payoff.png", w, h)


if __name__ == "__main__":
    rep = selfcheck()
    for r in rep:
        print(r)
    print()
    for fn in (plate_field, plate_review, plate_gsd, plate_rate, plate_payoff):
        p = fn()
        with Image.open(p) as q:
            print("wrote %-14s %dx%d" % (os.path.basename(p), q.width,
                                         q.height))
    print()
    print("STONE_DX, STONE_DY = %.4f, %.4f" % STONE_XY)
    print("KINK_DX,  KINK_DY  = %.4f, %.4f" % KINK_XY)
    print("PANEL_DX           = %.4f, %.4f, %.4f   (panel bottom dy %.4f)"
          % tuple(PANEL_DX))
    _rx, _ry = 1880 * 0.44, 950 * 0.30
    _step = math.sqrt(math.pi * _rx * _ry / S.AREA_KM2)
    print("field.png scale    : 1 km = %.1f px -> ellipse %.2f x %.2f km, "
          "area %.2f km2" % (_step, 2 * _rx / _step, 2 * _ry / _step,
                             math.pi * _rx * _ry / _step ** 2))
