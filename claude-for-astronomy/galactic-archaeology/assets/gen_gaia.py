"""gen_gaia.py -- the self-check and the plates for Ep. 19.

Run:  python -I assets/gen_gaia.py        (a few seconds)

NINE claims are ASSERTED. If any one fails, NOTHING is written. A plate that
disagrees with the narration is worse than no plate at all.

Plates carry IMAGERY ONLY. No text, no tick labels, no legend, no axis
numbers: every label on screen is placed by scenes.py OUTSIDE the plate,
because a plate arrives in Manim as an ImageMobject and the layout gate is
nearly blind to its interior.

COLOUR MAP -- fixed across every plate, never flipped:
    terracotta  THE ACCRETED SATELLITE -- the thing we are trying to find
    ink         EVERYTHING ELSE -- the smooth halo it is hiding in
    ghost       scaffolding only (frames, axes, the dendrogram, the cut)
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gaia as G  # noqa: E402

OUT = os.path.join(HERE, "plots")

CREAM = (242, 240, 233)
INK = (61, 57, 41)
SOFT = (110, 106, 87)
GHOST = (185, 180, 160)
FAINT = (214, 210, 196)
ACC = (217, 119, 87)

SS = 3

# ── the toy galaxy ───────────────────────────────────────────────────────────
N_SAT, N_HALO = 260, 1500

# THE SATELLITE IS A RADIAL MERGER, AND THAT IS NOT A FREE CHOICE.
# The first version gave the debris one shared orbital plane with a tight
# inclination. That is a coherent STREAM, and it traced a band across the sky
# -- 29% of sky cells -- which would have made the "no pattern in position"
# beat teach the opposite of itself.
#
# The real Gaia-Enceladus is the opposite kind of object: its defining
# signature is that the orbits are nearly RADIAL (the "Sausage"), so angular
# momentum is small, Lz sits near zero, and stars on radial orbits pass
# through the inner Galaxy from every direction. Low L therefore buys both
# things at once -- a tight clump in (E, Lz, Lperp) AND debris that genuinely
# covers the sky. Physics fixed the plate; the plate did not fix the physics.
SAT = dict(n=N_SAT, e_mu=1.60e5, e_sig=3.0e3, l_mu=400, l_sig=120,
           inc_mu=math.pi / 2, inc_sig=1.00, seed=1901)
HALO = dict(n=N_HALO, e_mu=1.58e5, e_sig=2.2e4, l_mu=3000, l_sig=1500,
            inc_mu=math.pi / 2, inc_sig=1.00, seed=1902)

# ── the published numbers the episode speaks ─────────────────────────────────
GAIA_SOURCES = 1.8e9            # DR3 total
GAIA_5PAR = 585_416_709         # DR3 five-parameter astrometry
GAIA_RV = 33_812_183            # DR3 radial velocities
DR2_RV = 7_224_631              # DR2 radial velocities, for the contrast
LOVDAL_CLUSTERS = 67            # clusters above 3 sigma (EDR3)
LOVDAL_SHARE = 0.12             # share of the halo sample they hold
DODD_CLUSTERS = 89              # the DR3 follow-up


def selfcheck():
    """Assert, don't print. A failure must stop the build, not scroll past."""
    rep = []

    # C1 -- the satellite really is tight in the integrals, and only there
    e_ratio = HALO["e_sig"] / SAT["e_sig"]
    assert e_ratio > 5.0, e_ratio
    rep.append("C1  satellite energy spread is %.1fx tighter than the halo's"
               % e_ratio)

    # C2 -- ... and genuinely spread out in space
    r_sat = np.sqrt(SATP["x"] ** 2 + SATP["y"] ** 2 + SATP["z"] ** 2)
    assert r_sat.max() / r_sat.min() > 8.0, (r_sat.min(), r_sat.max())
    rep.append("C2  its debris spans %.1f - %.1f kpc: a factor of %.0f in radius"
               % (r_sat.min(), r_sat.max(), r_sat.max() / r_sat.min()))

    # C3 -- it covers the sky rather than sitting in one patch
    lon, lat = G.sky(SATP)
    occupied = _sky_coverage(lon, lat, nlon=12, nlat=6)
    assert occupied > 0.85, occupied
    rep.append("C3  it lands in %.0f%% of the sky cells - not a patch, a shell"
               % (100 * occupied))

    # C4/C5 -- THE EXPERIMENT. One algorithm, one cut, two spaces.
    pc, pp, pn = RES["position"]
    ic, ip, inn = RES["iom"]
    assert ic > 0.95 and ip > 0.85, (ic, ip)
    assert pc < 0.50 and pp < 0.40, (pc, pp)
    rep.append("C4  IoM space      : completeness %.0f%%  purity %.0f%%  (n=%d)"
               % (100 * ic, 100 * ip, inn))
    rep.append("C5  position space : completeness %.0f%%  purity %.0f%%  (n=%d)"
               % (100 * pc, 100 * pp, pn))

    # C6 -- and the gap between them is the headline
    assert ip / max(pp, 1e-9) > 3.0, ip / pp
    rep.append("C6  same cut, same stars: purity is %.1fx higher in IoM space"
               % (ip / pp))

    # C7 -- Gaia's own funnel: the 6th number is the scarce one
    assert GAIA_RV < GAIA_5PAR / 10.0
    rep.append("C7  Gaia DR3: %.2fB sources, %.0fM with 5-par astrometry, "
               "%.1fM with a radial velocity" % (GAIA_SOURCES / 1e9,
                                                 GAIA_5PAR / 1e6,
                                                 GAIA_RV / 1e6))

    # C8 -- the DR2 -> DR3 jump in radial velocities
    jump = GAIA_RV / DR2_RV
    assert 4.0 < jump < 5.5, jump
    rep.append("C8  radial velocities grew %.1fx from DR2 to DR3" % jump)

    # C9 -- the real result the episode quotes
    assert LOVDAL_CLUSTERS == 67 and DODD_CLUSTERS == 89
    rep.append("C9  Lovdal+2022: %d clusters above 3 sigma, ~%.0f%% of the "
               "halo sample; Dodd+2022 on DR3: %d"
               % (LOVDAL_CLUSTERS, 100 * LOVDAL_SHARE, DODD_CLUSTERS))
    return rep


def _sky_coverage(lon, lat, nlon, nlat):
    """Fraction of equal-area sky cells containing at least one star."""
    i = np.floor((lon + math.pi) / (2 * math.pi) * nlon).astype(int) % nlon
    j = np.floor((np.sin(lat) + 1.0) / 2.0 * nlat).astype(int)
    j = np.clip(j, 0, nlat - 1)
    return len(set(zip(i.tolist(), j.tolist()))) / float(nlon * nlat)


# ═════════════════════════════════════════════════════════════════════════════
#  drawing helpers
# ═════════════════════════════════════════════════════════════════════════════
def canvas(w, h):
    im = Image.new("RGB", (w * SS, h * SS), CREAM)
    return im, ImageDraw.Draw(im, "RGBA")


def finish(im, name, w, h, crop=False):
    """Downsample and write. `crop=True` first trims to the drawn content.

    WHY CROP IS AN OPTION. A dendrogram's height is whatever the merge
    sequence happens to reach, so the canvas it is drawn on is sized for the
    worst case and the drawing then occupies ~60% of it. Inside a Manim figure
    band that empty 40% is not neutral -- the plate is scaled to fit its
    frame, so the dead space shrinks the actual content and leaves a gap under
    the title. FILL-THE-CANVAS LAW calls that a defect, and it is, even though
    no gate can see inside a plate. Trimming to the ink fixes it at the source.
    Callers that crop MUST re-read the written size: scenes.py hard-codes each
    plate's aspect ratio.
    """
    if crop:
        a = np.asarray(im.convert("RGB")).astype(int)
        d = np.abs(a - a[2, 2]).sum(axis=2) > 18
        rows = np.where(d.any(axis=1))[0]
        cols = np.where(d.any(axis=0))[0]
        if len(rows) and len(cols):
            m = 14 * SS
            im = im.crop((max(int(cols[0]) - m, 0), max(int(rows[0]) - m, 0),
                          min(int(cols[-1]) + m + 1, a.shape[1]),
                          min(int(rows[-1]) + m + 1, a.shape[0])))
        w, h = im.size[0] // SS, im.size[1] // SS
    im = im.resize((w, h), Image.LANCZOS)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    im.save(p)
    return p


def dot(dr, x, y, r, col, alpha=255):
    dr.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS],
               fill=col + (alpha,))


def line(dr, pts, col, w=2):
    dr.line([(x * SS, y * SS) for (x, y) in pts], fill=col,
            width=int(w * SS), joint="curve")


def rect(dr, x0, y0, x1, y1, outline=None, fill=None, w=2):
    dr.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS],
                 outline=outline, fill=fill, width=int(w * SS))


# ═════════════════════════════════════════════════════════════════════════════
#  P1  sky.png -- the same stars, where they happen to BE. No pattern.
# ═════════════════════════════════════════════════════════════════════════════
def plate_sky():
    W, H = 1880, 980
    im, dr = canvas(W, H)
    cx, cy = W / 2.0, H / 2.0
    ax, by = (W - 160) / 2.0, (H - 150) / 2.0

    def moll(lon, lat):                       # equal-area, so density is honest
        return cx + ax * (lon / math.pi) * np.cos(lat), cy - by * np.sin(lat)

    # the frame of the projection, drawn as an ellipse outline
    pts = []
    for t in np.linspace(-math.pi / 2, math.pi / 2, 180):
        pts.append((cx + ax * np.cos(t), cy - by * np.sin(t)))
    for t in np.linspace(math.pi / 2, -math.pi / 2, 180):
        pts.append((cx - ax * np.cos(t), cy - by * np.sin(t)))
    pts.append(pts[0])
    line(dr, pts, GHOST, 1.8)

    for pop, col, r, a in ((HALOP, INK, 2.6, 150), (SATP, ACC, 3.4, 245)):
        lon, lat = G.sky(pop)
        xs, ys = moll(lon, lat)
        for x, y in zip(xs, ys):
            dot(dr, x, y, r, col, a)
    return finish(im, "sky.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P2  iom.png -- the same stars, by what their orbits REMEMBER. One clump.
# ═════════════════════════════════════════════════════════════════════════════
IOM_W, IOM_H = 1560, 1040
IOM_L, IOM_R, IOM_T, IOM_B = 150, IOM_W - 110, 90, IOM_H - 120


def _iom_xy():
    lz = np.concatenate([SATP["Lz"], HALOP["Lz"]])
    e = np.concatenate([SATP["E"], HALOP["E"]])
    lo_x, hi_x = np.percentile(lz, 0.5), np.percentile(lz, 99.5)
    lo_y, hi_y = np.percentile(e, 0.5), np.percentile(e, 99.5)

    def fx(v):
        return IOM_L + (np.clip(v, lo_x, hi_x) - lo_x) / (hi_x - lo_x) * (IOM_R - IOM_L)

    def fy(v):
        return IOM_B - (np.clip(v, lo_y, hi_y) - lo_y) / (hi_y - lo_y) * (IOM_B - IOM_T)

    return fx, fy


def plate_iom(highlight=True, name="iom.png"):
    im, dr = canvas(IOM_W, IOM_H)
    fx, fy = _iom_xy()
    line(dr, [(IOM_L, IOM_T - 18), (IOM_L, IOM_B)], GHOST, 2)
    line(dr, [(IOM_L, IOM_B), (IOM_R + 18, IOM_B)], GHOST, 2)
    for pop, col, r, a in ((HALOP, INK, 2.8, 140),
                           (SATP, ACC if highlight else INK,
                            3.6 if highlight else 2.8,
                            245 if highlight else 140)):
        for x, y in zip(fx(pop["Lz"]), fy(pop["E"])):
            dot(dr, x, y, r, col, a)
    return finish(im, name, IOM_W, IOM_H)


# ═════════════════════════════════════════════════════════════════════════════
#  P3  orbit.png -- WHY it works: one star, ten billion years, one dot.
# ═════════════════════════════════════════════════════════════════════════════
def plate_orbit():
    """Left: a rosette, traced in position. Right: its (Lz, E), which never
    moves. Same star, same ten billion years."""
    W, H = 1880, 900
    im, dr = canvas(W, H)
    half = W / 2.0

    # LEFT -- the orbit itself, integrated in the plane by quadrature
    E, L = 1.60e5, 1800.0
    rp, ra = G.peri_apo(E, L)
    cx, cy = half * 0.5, H / 2.0
    scale = (min(half, H) * 0.40) / ra
    pts = []
    r, th = ra, 0.0
    dt = 0.9
    vr = 0.0
    for _ in range(14000):
        vr2 = G.v_r_sq(r, E, L)
        vr2 = max(vr2, 0.0)
        if (r >= ra and vr > 0) or (r <= rp and vr < 0):
            vr = -vr
        vr = math.copysign(math.sqrt(vr2), vr if vr != 0 else -1.0)
        r += vr * dt * 1.0227e-3          # km/s -> kpc/Myr
        r = min(max(r, rp), ra)
        th += (L / (r * r)) * dt * 1.0227e-3
        pts.append((cx + scale * r * math.cos(th), cy - scale * r * math.sin(th)))
    line(dr, pts, ACC, 1.4)
    dot(dr, cx, cy, 5, INK, 255)

    # RIGHT -- the same star in (Lz, E): a single point that never moves
    gx0, gx1 = half + 120, W - 120
    gy0, gy1 = 150, H - 150
    rect(dr, gx0, gy0, gx1, gy1, outline=GHOST, w=1.8)
    dot(dr, (gx0 + gx1) / 2.0, (gy0 + gy1) / 2.0, 11, ACC, 255)
    return finish(im, "orbit.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  B07 HAS NO PLATE. Its bars must GROW to 99/90 and then crawl to 33/28 --
#  that motion IS the beat -- and a plate is a still image. scenes.py draws
#  them with GrowFromEdge instead, reading the numbers from this module's
#  asserted results rather than from a picture of them.
# ═════════════════════════════════════════════════════════════════════════════


# ═════════════════════════════════════════════════════════════════════════════
#  P4  funnel.png -- Gaia's three numbers, on a log axis with decade rails.
# ═════════════════════════════════════════════════════════════════════════════
def plate_funnel():
    """THE DECADE RAILS ARE LOAD-BEARING. 1.8e9 against 3.4e7 is a factor of
    53; on a linear axis the third bar vanishes and on an unlabelled log axis
    it reads as 'a bit smaller'. The rails say 'each step is another ten'."""
    W, H = 1880, 620
    im, dr = canvas(W, H)
    x0, x1 = 150, W - 150
    lo, hi = 6.6, 9.45
    bh, gap = 112, 70
    top = 70
    bot = top + 3 * bh + 2 * gap
    for dec in range(7, 10):
        x = x0 + (dec - lo) / (hi - lo) * (x1 - x0)
        line(dr, [(x, top - 14), (x, bot + 14)], FAINT, 2)
    y = top
    for n in (GAIA_SOURCES, GAIA_5PAR, GAIA_RV):
        f = (math.log10(n) - lo) / (hi - lo)
        rect(dr, x0, y, x0 + f * (x1 - x0), y + bh, fill=ACC + (235,), w=0)
        y += bh + gap
    line(dr, [(x0, top - 14), (x0, bot + 14)], GHOST, 2)
    return finish(im, "funnel.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P6  linkage.png -- a dendrogram and the cut that decides what counts.
# ═════════════════════════════════════════════════════════════════════════════
LINK_CUT = 0.46        # where the 3-sigma threshold falls, in merge-height units


def _linkage_merges(n, seed):
    """The merge sequence, as (x_left, y_left, x_right, y_right, height).

    Run FIRST without drawing so the tallest merge is known. A dendrogram's
    height is whatever the sequence happens to reach -- here about 0.55 of
    the nominal range -- so drawing straight onto a fixed canvas leaves ~40%
    of it empty, the plate gets scaled to fit its Manim frame anyway, and the
    content ends up undersized with a gap under the title. FILL-THE-CANVAS
    LAW calls that a defect and no gate can see inside a plate, so it has to
    be fixed here.
    """
    rng = np.random.default_rng(seed)
    xs = np.linspace(0.0, 1.0, n)
    nodes = [(x, 0.0) for x in xs]
    heights = list(rng.uniform(0.12, 0.42, n - 1))
    out = []
    while len(nodes) > 1:
        i = int(np.argmin(heights))
        h = heights[i]
        (ax_, ay), (bx, by) = nodes[i], nodes[i + 1]
        out.append((ax_, ay, bx, by, h))
        nodes[i:i + 2] = [((ax_ + bx) / 2.0, h)]
        heights[i:i + 1] = []
        if heights:
            heights[max(i - 1, 0)] = max(heights[max(i - 1, 0)], h + 0.06)
    return out


def plate_linkage():
    """Imagery only: the shape of the decision, not the real dendrogram of
    the real halo. scenes.py labels the cut."""
    W, H = 1560, 760
    im, dr = canvas(W, H)
    base_y, top_y = H - 90, 70
    merges = _linkage_merges(26, seed=7)

    # normalise so the tallest merge reaches 92% of the drawing range
    scale = 0.92 / max(m[4] for m in merges)

    def px(u):
        return 170.0 + u * (W - 340.0)

    def py(h):
        return base_y - h * scale * (base_y - top_y)

    for ax_, ay, bx, by, h in merges:
        col = ACC if h < LINK_CUT else GHOST
        w = 2.4 if h < LINK_CUT else 1.8
        y = py(h)
        line(dr, [(px(ax_), py(ay)), (px(ax_), y)], col, w)
        line(dr, [(px(bx), py(by)), (px(bx), y)], col, w)
        line(dr, [(px(ax_), y), (px(bx), y)], col, w)

    y_cut = py(LINK_CUT)
    for seg in range(0, W, 46):             # the threshold, dashed
        line(dr, [(seg, y_cut), (min(seg + 24, W), y_cut)], SOFT, 2.2)
    return finish(im, "linkage.png", W, H, crop=True)


# ═════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    SATP = G.population(**SAT)
    HALOP = G.population(**HALO)
    RES = G.run_experiment(SATP, HALOP)

    for lineout in selfcheck():
        print("  " + lineout)
    print()
    for fn in (plate_sky, plate_iom, plate_orbit,
               plate_funnel, plate_linkage):
        print("  wrote " + os.path.relpath(fn(), HERE))
