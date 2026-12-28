"""gen_traj.py -- the self-check and the plates for Ep. 20, *trajectory-search*.

Run:  python -I assets/gen_traj.py          (~70 s cold, ~6 s cached)

NINE claims are ASSERTED. If any one fails, NOTHING is written. A plate that
disagrees with the narration is worse than no plate at all.

Plates carry IMAGERY ONLY. No text, no tick labels, no legend, no axis
numbers: every label on screen is placed by scenes.py OUTSIDE the plate,
because a plate arrives in Manim as an ImageMobject and the layout gate is
nearly blind to its interior.

COLOUR MAP -- fixed across every plate, never flipped:
    terracotta  THE ANSWER THE SEARCH IS LOOKING FOR, and the route that
                uses a gravity assist
    ink         everything the search has to get through to reach it --
                the cost surface, the direct route, the failed descents
    cream       NOT "cheap". Cream inside a landscape panel means the
                itinerary DOES NOT EXIST: the flyby cannot bend far enough
                even skimming the planet. That is the single most important
                thing these plates say, and it is why the assisted panel
                looks like confetti and the direct one looks like weather.
    ghost       scaffolding only (frames, axes, the tree's branches)

THE EXPENSIVE PART IS CACHED. The two landscapes and the 1200 descents take
about a minute; plate geometry gets tweaked far more often than the physics
does. Delete assets/cache.npz to force a recompute. The cache key records
every grid parameter, so changing one invalidates it automatically.
"""
import hashlib
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import traj as T  # noqa: E402

np.seterr(all="ignore")

OUT = os.path.join(HERE, "plots")
CACHE = os.path.join(HERE, "cache.npz")

CREAM = (242, 240, 233)
INK = (61, 57, 41)
SOFT = (110, 106, 87)
GHOST = (185, 180, 160)
FAINT = (214, 210, 196)
ACC = (217, 119, 87)

SS = 3

# ── The experiment's parameters. Changing any of these changes the numbers ──
# the narration speaks, so they live here, once, and the cache keys off them.
GRID = dict(
    # ONE departure window, shared by both landscapes, so the comparison is
    # between ROUTE TYPES and not between two different launch opportunities.
    # Two and a half years spans more than one Earth-Venus synodic period
    # (584 days), which is what keeps the assisted optimum off the edge of
    # the grid. The first version ran only to mid-2028, put its "global"
    # minimum in the very last departure column, and was therefore reporting
    # a boundary rather than a minimum. Found by looking at the plate.
    dep=(2027, 1, 1, 2029, 7, 1, 4.0),
    # Trimmed from 420 to 300 days: beyond ~300 every direct transfer to
    # Mercury costs the same large amount, so the extra rows were a flat
    # grey slab filling the bottom 45% of the left panel of land.png with
    # no information. FILL-THE-CANVAS LAW, applied inside a plate.
    d_tof=(70.0, 250.0, 1.5),
    a_tof1=(80.0, 320.0, 4.0),
    a_tof2=(60.0, 400.0, 4.0),
    starts=600,
    seed=2012,
    tol=0.10,            # km/s: how close to the global optimum counts as
)                        # "found it". 100 m/s is generous, not strict.

ISP = 320.0              # s, a storable bipropellant stage. One number, used
                         # only to turn dv into a mass ratio on one plate.
# One absolute cost scale for every landscape panel in the reel, so that
# darker really does mean cheaper ACROSS panels and not just within one.
SCALE_LO, SCALE_HI = 13.0, 32.0

# How many illustrative descents descent.png draws. TWENTY-FOUR, NOT TEN.
# Local search succeeds on that surface 17 times in 600 -- about 3%. With
# ten paths drawn, the one success that turns up reads as "one in ten",
# which overstates it by a factor of three. Twenty-four is dense enough
# that a single terracotta ending reads as the rarity it is, and still
# sparse enough that the individual walks stay legible.
N_PATHS = 24

ALT_FLOOR = 1000.0       # km: the Venus clearance the falsification beat asks
                         # for instead of the model's own 300 km floor.

VINF_DEMO = 6.0          # km/s, the canonical unpowered Venus flyby drawn on
ALPHA_DEMO = 140.0       # assist.png, at this approach angle to the planet's
                         # velocity. Not the optimum's own flyby -- that one
                         # is powered, and the teaching plate is about the
                         # free case.

TREE_B, TREE_D = 4, 4    # the itinerary tree drawn on tree.png
TREE_DATES, TREE_TOFS = 200, 40


# ─────────────────────────────────────────────────────────────────────────────
#  Compute (cached)
# ─────────────────────────────────────────────────────────────────────────────
def _span(a):
    if len(a) == 7:
        y0, m0, d0, y1, m1, d1, st = a
        return np.arange(T.jd(y0, m0, d0), T.jd(y1, m1, d1), st)
    lo, hi, st = a
    return np.arange(lo, hi, st)


def _key():
    return hashlib.sha256(json.dumps(GRID, sort_keys=True).encode()).hexdigest()


def descend(grid, start):
    """Steepest-neighbour descent. Returns (final value, path as indices).

    The plainest local optimiser there is: look at the 2N axis neighbours,
    step to the best one that improves, stop when none does. Everything a
    gradient method would do on a smooth surface, and nothing it would not.
    It is the control in this experiment, not a strawman -- the whole claim
    is about what happens to DOWNHILL on this particular surface.
    """
    idx = list(start)
    shape = grid.shape
    path = [tuple(idx)]
    while True:
        cur = grid[tuple(idx)]
        best, bidx = cur, None
        for ax in range(len(shape)):
            for s in (-1, 1):
                k = list(idx)
                k[ax] += s
                if 0 <= k[ax] < shape[ax] and grid[tuple(k)] < best:
                    best, bidx = grid[tuple(k)], k
        if bidx is None:
            return cur, path
        idx = bidx
        path.append(tuple(idx))


def compute():
    if os.path.exists(CACHE):
        z = np.load(CACHE, allow_pickle=True)
        if str(z["key"]) == _key():
            return {k: z[k] for k in z.files}

    dep, d_tof = _span(GRID["dep"]), _span(GRID["d_tof"])
    dvd, vdd, vad = T.porkchop_tof("earth", "mercury", dep, d_tof)

    tof1, tof2 = _span(GRID["a_tof1"]), _span(GRID["a_tof2"])
    R = T.mga2("earth", "venus", "mercury", dep, tof1, tof2)

    rng = np.random.default_rng(GRID["seed"])
    res = {}
    for nm, g in (("direct", dvd), ("assisted", R["dv"])):
        gg = np.where(np.isfinite(g), g, np.inf)
        ok = np.argwhere(np.isfinite(g))
        pick = ok[rng.choice(len(ok), size=GRID["starts"], replace=False)]
        finals = np.array([descend(gg, tuple(p))[0] for p in pick])
        res[nm + "_finals"] = finals

    # Ten illustrative descents on the PROJECTED assisted surface (min over
    # the second leg's time of flight). The projection is honest: every cell
    # of it is a real itinerary, the best one available at that departure
    # date and first-leg duration.
    proj = np.nanmin(np.where(np.isfinite(R["dv"]), R["dv"], np.nan), axis=2)
    pg = np.where(np.isfinite(proj), proj, np.inf)
    okp = np.argwhere(np.isfinite(proj))
    rng2 = np.random.default_rng(GRID["seed"] + 1)
    # THE PLATE AND THE NUMBER MUST SHARE AN ARENA. The headline statistic is
    # the 3-D one, but descent.png can only draw a 2-D surface, and the first
    # version drew ten 2-D walks beside a 3-D "0 of 600" -- so a walk that
    # happened to reach the projected optimum would have contradicted the
    # sentence underneath it. Both now come from this same projected surface,
    # and the ten drawn paths are simply its first ten samples: not chosen,
    # not filtered, not re-seeded.
    pick2 = okp[rng2.choice(len(okp), size=GRID["starts"], replace=False)]
    pf, paths = [], []
    for k, p in enumerate(pick2):
        val, pth = descend(pg, tuple(p))
        pf.append(val)
        if k < N_PATHS:
            paths.append(np.array(pth))

    out = {
        "key": np.array(_key()),
        "dep": dep, "d_tof": d_tof, "dvd": dvd, "vdd": vdd, "vad": vad,
        "tof1": tof1, "tof2": tof2,
        "dva": R["dv"], "vdep": R["vdep"], "varr": R["varr"],
        "vfb": R["vfb"], "rp": R["rp"], "proj": proj,
        "paths": np.array(paths, dtype=object),
        "direct_finals": res["direct_finals"],
        "assisted_finals": res["assisted_finals"],
        "proj_finals": np.array(pf),
    }
    np.savez(CACHE, **out)
    return out


# ─────────────────────────────────────────────────────────────────────────────
#  The nine claims
# ─────────────────────────────────────────────────────────────────────────────
def selfcheck(D):
    """Assert, don't print. A failure must stop the build, not scroll past."""
    rep = []

    # C1 -- the ephemeris is the real one, not a circular-orbit stand-in.
    for p, lo, hi in (("mercury", 0.307, 0.467), ("venus", 0.718, 0.729),
                      ("earth", 0.983, 1.017), ("mars", 1.381, 1.667)):
        r = np.linalg.norm(T.planet_state(
            p, np.arange(T.J2000, T.J2000 + 4000, 7.0))[0], axis=0) / T.AU
        assert lo - 0.004 <= r.min() and r.max() <= hi + 0.004, (p, r.min(), r.max())
    rep.append("C1  ephemeris: every planet's radius stays inside its real "
               "perihelion-aphelion range over 11 years")

    # C2 -- the Lambert solver is checked by a calculation sharing no code
    # with it: recover the flight time from the orbital elements instead.
    d0 = np.array([T.jd(2027, 3, 1) + 11.0 * k for k in range(40)])
    a0 = d0 + np.linspace(140.0, 380.0, 40)
    r1, _ = T.planet_state("earth", d0)
    r2, _ = T.planet_state("mars", a0)
    want = (a0 - d0) * T.DAY
    v1, v2 = T.lambert(r1, r2, want)
    got, da, de = T.tof_from_elements(r1, v1, r2, v2)
    err = np.abs(got - want)
    assert np.nanmax(err) < 1.0, np.nanmax(err)
    assert np.nanmax(da) < 1e-9 and np.nanmax(de) < 1e-9, (da.max(), de.max())
    rep.append("C2  Lambert checked against Kepler's equation: 40 transfers "
               "of 140-380 days reproduce their flight time to %.1e s, both "
               "endpoints on one orbit to %.0e in a and e"
               % (np.nanmax(err), max(np.nanmax(da), np.nanmax(de))))

    # C3 -- what a direct shot at Mercury costs.
    dvd = D["dvd"]
    gd = float(np.nanmin(dvd))
    assert 18.0 < gd < 19.5, gd
    i, j = np.unravel_index(np.nanargmin(dvd), dvd.shape)
    rep.append("C3  direct Earth-Mercury, best of %d transfers: %.2f km/s "
               "(depart %s, %.0f-day flight)"
               % (np.isfinite(dvd).sum(), gd, T.datestr(D["dep"][j]),
                  D["d_tof"][i]))

    # C4 -- and what ONE flyby is worth.
    dva = D["dva"]
    ga = float(np.nanmin(dva))
    assert gd - ga > 4.0, (gd, ga)
    a, b, c = np.unravel_index(np.nanargmin(np.where(np.isfinite(dva), dva, 1e9)),
                               dva.shape)
    rep.append("C4  one Venus flyby: %.2f km/s -- it saves %.2f km/s "
               "(depart %s, Venus +%.0f d, Mercury +%.0f d)"
               % (ga, gd - ga, T.datestr(D["dep"][a]), D["tof1"][b],
                  D["tof2"][c]))

    # C5 -- the assisted landscape is mostly holes, not hills.
    frac = float(np.isfinite(dva).mean())
    assert frac < 0.15, frac
    fd = float(np.isfinite(dvd).mean())
    assert fd > 0.5, fd
    rep.append("C5  %.1f%% of the %d assisted itineraries do not exist at all "
               "(the flyby cannot bend far enough); direct: %.0f%% exist"
               % (100 * (1 - frac), dva.size, 100 * fd))

    # C6 -- THE EXPERIMENT. One optimiser, two landscapes.
    tol = GRID["tol"]
    hd = int((D["direct_finals"] <= gd + tol).sum())
    ha = int((D["assisted_finals"] <= ga + tol).sum())
    n = GRID["starts"]
    hp = int((D["proj_finals"] <= float(np.nanmin(D["proj"])) + tol).sum())
    assert ha == 0, ha
    assert hd < n * 0.10, hd
    assert hp < n * 0.03, hp
    rep.append("C6  steepest descent, %d random starts: it reaches the best "
               "route %d/%d of the time on the direct surface and %d/%d on "
               "the assisted one. Even on the FLATTENED 2-D view that "
               "descent.png draws, %d/%d." % (n, hd, n, ha, n, hp, n))

    # C7 -- and it does not merely miss, it lands somewhere useless.
    med = float(np.median(D["assisted_finals"]))
    assert med > gd, (med, gd)
    rep.append("C7  the median landing in the assisted landscape is %.1f km/s "
               "-- worse than the best DIRECT route (%.1f), so a local search "
               "there is worse than not using a flyby at all" % (med, gd))

    # C8 -- the winner buys its margin from the engineering, not the physics.
    fin = np.isfinite(dva)
    alt = D["rp"][fin] - T.RPLANET["venus"]
    vals = dva[fin]
    best_alt = float(alt[np.argmin(vals)])
    assert best_alt < 600.0, best_alt
    above = vals[alt >= ALT_FLOOR]
    pen = float(above.min() - ga)
    assert pen > 1.2, pen
    rep.append("C8  the best route skims Venus at %.0f km. Require %.0f km "
               "clearance instead and the best available route costs "
               "%.2f km/s -- %.0f m/s more" % (best_alt, ALT_FLOOR,
                                               float(above.min()), 1000 * pen))

    # C9 -- why any of it matters: the rocket equation is exponential.
    rd, ra = T.mass_ratio(gd, ISP), T.mass_ratio(ga, ISP)
    assert rd / ra > 4.0, (rd, ra)
    rep.append("C9  at Isp %.0f s that is a wet/dry mass ratio of %.0f versus "
               "%.0f -- the flyby makes the stack %.1fx lighter"
               % (ISP, rd, ra, rd / ra))
    return rep


# ─────────────────────────────────────────────────────────────────────────────
#  Drawing helpers
# ─────────────────────────────────────────────────────────────────────────────
def canvas(w, h):
    im = Image.new("RGB", (w * SS, h * SS), CREAM)
    return im, ImageDraw.Draw(im, "RGBA")


def finish(im, name, w, h):
    im = im.resize((w, h), Image.LANCZOS)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name)
    im.save(p)
    return p


def dot(dr, x, y, r, col, alpha=255):
    dr.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS],
               fill=col + (alpha,))


def ring(dr, x, y, r, col, w=2, alpha=255):
    dr.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS],
               outline=col + (alpha,), width=int(w * SS))


def line(dr, pts, col, w=2, alpha=255):
    if len(pts) < 2:
        return
    dr.line([(x * SS, y * SS) for (x, y) in pts], fill=col + (alpha,),
            width=max(int(w * SS), 1), joint="curve")


def rect(dr, x0, y0, x1, y1, outline=None, fill=None, w=2):
    dr.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS],
                 outline=outline, fill=fill, width=int(w * SS))


def arrow(dr, p0, p1, col, w=3, head=13):
    """A vector. The head is a filled triangle, not two strokes: at plate
    scale two strokes read as a fork and the eye loses the direction."""
    line(dr, [p0, p1], col, w)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    n = math.hypot(dx, dy)
    if n < 1e-6:
        return
    ux, uy = dx / n, dy / n
    bx, by = p1[0] - ux * head, p1[1] - uy * head
    px, py = -uy * head * 0.44, ux * head * 0.44
    dr.polygon([((p1[0]) * SS, (p1[1]) * SS),
                ((bx + px) * SS, (by + py) * SS),
                ((bx - px) * SS, (by - py) * SS)], fill=col)


def heat(im, x0, y0, x1, y1, Z, lo, hi):
    """A cost surface, drawn as an image and pasted.

    DARK MEANS GOOD, AND THAT IS NOT A STYLE CHOICE. The first version ran
    the ramp the other way -- opacity rising with COST -- so the cheap
    regions came out near-white and were indistinguishable from the cream
    cells that mean "this route does not exist". The two things the plate has
    to separate were rendered in almost the same colour, which is the one
    failure no gate can see. Opening the plate showed it immediately.

    So, three states, and they are three different values:
        darkest ink   the cheapest routes -- the answer, where the eye goes
        pale ink      a real route, but an expensive one
        bare cream    NO ROUTE AT ALL: the flyby cannot bend far enough even
                      skimming the planet
    The floor is 0.18 rather than 0, so the worst real route is still clearly
    darker than a hole. Both panels share one absolute scale, so the assisted
    panel being darker overall is a true statement about cost, not a
    normalisation artefact.
    """
    h, w = Z.shape
    img = np.zeros((h, w, 3), dtype=np.uint8)
    img[:] = CREAM
    t = np.clip((Z - lo) / max(hi - lo, 1e-9), 0.0, 1.0)
    good = np.isfinite(t)
    # FLOOR 0.38, NOT 0.28. The single most important distinction in this
    # plate is route-exists (ink) against route-does-not-exist (bare page),
    # and at a 0.28 floor the worst real routes sat close enough to cream
    # that the boundary softened. Raising the floor costs a little range at
    # the expensive end -- where the plate has nothing to say anyway -- and
    # buys a hard edge exactly where the plate's claim lives.
    a = np.where(good, 1.0 - 0.62 * t, 0.0)
    for k in range(3):
        img[..., k] = np.where(good,
                               CREAM[k] + (INK[k] - CREAM[k]) * a,
                               CREAM[k]).astype(np.uint8)
    tile = Image.fromarray(img, "RGB").resize(
        (int((x1 - x0) * SS), int((y1 - y0) * SS)), Image.NEAREST)
    im.paste(tile, (int(x0 * SS), int(y0 * SS)))


# ═════════════════════════════════════════════════════════════════════════════
#  P1  fuel.png -- why a kilometre per second is expensive
# ═════════════════════════════════════════════════════════════════════════════
def plate_fuel(D):
    W, H = 1880, 760
    im, dr = canvas(W, H)
    L, R_, Tp, B = 150, 1810, 50, 690

    # THE Y AXIS IS LINEAR, AND THAT IS THE WHOLE PLATE.
    # The first version used a log scale, which is the natural choice for a
    # quantity spanning 1 to 400 -- and on a log scale an exponential is a
    # STRAIGHT LINE. The beat says "a small saving in dv is an enormous
    # saving in mass"; a straight line says "they are proportional". It
    # taught the exact opposite of its own sentence, and nothing but opening
    # the plate would have caught it, because every number on it was right.
    # Linear axis, and the curve does what the rocket equation does: nothing
    # for a long time, then everything at once.
    dv_max, rat_max = 19.5, 420.0

    def px(dv):
        return L + (R_ - L) * dv / dv_max

    def py(r):
        return B - (B - Tp) * min(r, rat_max) / rat_max

    # The rails carry the only sense of SCALE on this plate -- without them
    # a smooth rising curve has no units and "five times" is unreadable off
    # it. They were in FAINT (214,210,196), which is four values from the
    # page. GHOST for the majors, FAINT for the minors, so the decades
    # actually read.
    for d in (100, 200, 300, 400):
        y = py(d)
        line(dr, [(L, y), (R_, y)], GHOST, 2.2)
    for d in (50, 150, 250, 350):
        y = py(d)
        for seg in range(L, R_, 34):
            line(dr, [(seg, y), (min(seg + 16, R_), y)], FAINT, 1.6)

    line(dr, [(L, Tp), (L, B), (R_, B)], GHOST, 2.6)

    # STOP the curve at the top of the axis; do NOT clamp it. Clamping drew
    # a horizontal run along the ceiling, which on a curve whose entire
    # meaning is "it never stops rising" reads as the function levelling
    # off -- the opposite of the beat, again, in the top right corner.
    pts = []
    for k in range(721):
        dv = dv_max * k / 720.0
        r = T.mass_ratio(dv, ISP)
        if r > rat_max:
            break
        pts.append((px(dv), py(r)))
    line(dr, pts, INK, 4.4)

    gd = float(np.nanmin(D["dvd"]))
    ga = float(np.nanmin(D["dva"]))
    for dv, col, w in ((ga, ACC, 4.0), (gd, INK, 4.0)):
        r = T.mass_ratio(dv, ISP)
        x, y = px(dv), py(r)
        for seg in range(int(y), B, 26):            # drop to the dv axis
            line(dr, [(x, seg), (x, min(seg + 13, B))], col, w * 0.55)
        for seg in range(L, int(x), 26):            # lead to the ratio axis
            line(dr, [(seg, y), (min(seg + 13, x), y)], col, w * 0.55)
        dot(dr, x, y, 11, col)
        ring(dr, x, y, 19, col, 3)
    return finish(im, "fuel.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P2  assist.png -- the flyby, in two frames
# ═════════════════════════════════════════════════════════════════════════════
def plate_assist():
    """Two frames, one flyby.

    REDRAWN. The first version put the two resultant speeds as free-floating
    horizontal bars next to the triangles that were supposed to produce
    them, so the construction and its answer sat side by side without ever
    touching -- the viewer had no way to see that the long arrow WAS the two
    short ones added. It also ran the hyperbola straight through the panel
    divider and left half the canvas empty. Now: proper head-to-tail
    addition, the resultant closing each triangle from the common origin,
    and both panels sized to fill their half.
    """
    W, H = 1880, 700
    im, dr = canvas(W, H)
    rp = T.RPLANET["venus"] + T.ALT_MIN["venus"]
    delta = T.turn_angle(VINF_DEMO, rp, "venus")
    al = math.radians(ALPHA_DEMO)
    vin = np.array([VINF_DEMO * math.cos(al), VINF_DEMO * math.sin(al)])
    c, s = math.cos(-delta), math.sin(-delta)
    vout = np.array([c * vin[0] - s * vin[1], s * vin[0] + c * vin[1]])
    vp = np.array([35.02, 0.0])            # Venus's orbital speed, km/s

    # ── LEFT: the planet's frame. One circle, and both arrows touch it.
    # THE CIRCLE IS THE ARGUMENT. Speed is unchanged in this frame; only
    # the direction turns. Both arrows ending on the same circle is the
    # proof, so the circle is drawn first and nothing is allowed to cross it
    # that is not one of those two arrows.
    # No bend-angle arc. One was drawn here and removed: PIL's arc angles run
    # clockwise from three o'clock in SCREEN coordinates while the velocities
    # are in maths coordinates, so it swept between two directions that were
    # neither of the arrows, and read as a stray pen mark. The circle and the
    # two arrows already carry the whole argument.
    cx, cy, S = 400, 350, 50.0
    ring(dr, cx, cy, VINF_DEMO * S, FAINT, 3.4)
    dot(dr, cx, cy, 18, INK)
    arrow(dr, (cx - vin[0] * S, cy + vin[1] * S), (cx, cy), INK, 5.4, 26)
    arrow(dr, (cx, cy), (cx + vout[0] * S, cy - vout[1] * S), ACC, 5.4, 26)

    rect(dr, 838, 54, 841, 646, fill=FAINT, w=0)

    # ── RIGHT: the Sun's frame. Head to tail, resultant closing the triangle.
    bx, S2 = 950, 19.0
    # BEFORE ON TOP, AFTER BELOW. These were the other way round, so a
    # viewer reading the panel top-to-bottom met the faster
    # heliocentric velocity FIRST and the slower one second -- the
    # flyby running backwards. Nothing overlapped and every vector was
    # correct; only the reading order was wrong.
    for v, col, oy in ((vin, INK, 220), (vout, ACC, 490)):
        tipx, tipy = bx + vp[0] * S2, oy
        endx, endy = tipx + v[0] * S2, oy - v[1] * S2
        arrow(dr, (bx, oy), (tipx, tipy), GHOST, 4.4, 20)     # the planet
        arrow(dr, (tipx, tipy), (endx, endy), col, 4.4, 20)   # v_inf
        arrow(dr, (bx, oy), (endx, endy), col, 7.0, 26)       # the resultant
        dot(dr, bx, oy, 9, SOFT)
    return finish(im, "assist.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P3  tree.png -- the itineraries, fanning out
# ═════════════════════════════════════════════════════════════════════════════
def plate_tree():
    W, H = 1880, 680
    im, dr = canvas(W, H)
    L, R_, Tp, B = 90, 1790, 70, 600
    levels = TREE_D + 1

    def ylev(i):
        return Tp + (B - Tp) * i / (levels - 1.0)

    nodes = {0: [(L + R_) / 2.0]}
    for i in range(1, levels):
        xs = []
        span = (R_ - L) * (0.30 + 0.70 * i / (levels - 1.0))
        n = TREE_B ** i
        for k in range(n):
            xs.append((L + R_) / 2.0 - span / 2.0
                      + span * (k + 0.5) / n)
        nodes[i] = xs

    for i in range(1, levels):
        par, kid = nodes[i - 1], nodes[i]
        y0, y1 = ylev(i - 1), ylev(i)
        for k, x in enumerate(kid):
            p = par[k // TREE_B]
            fade = 200 - 34 * i
            line(dr, [(p, y0), (p, y0 + (y1 - y0) * 0.34),
                      (x, y0 + (y1 - y0) * 0.70), (x, y1)],
                 GHOST, max(2.6 - 0.45 * i, 0.8), alpha=fade)

    # ONE route through the tree, in the accent: the thing the search is for.
    rng = np.random.default_rng(20)
    pick = 0
    chain = [(nodes[0][0], ylev(0))]
    for i in range(1, levels):
        pick = pick * TREE_B + int(rng.integers(0, TREE_B))
        chain.append((nodes[i][pick], ylev(i)))
    for i in range(1, levels):
        (x0, y0), (x1, y1) = chain[i - 1], chain[i]
        line(dr, [(x0, y0), (x0, y0 + (y1 - y0) * 0.34),
                  (x1, y0 + (y1 - y0) * 0.70), (x1, y1)], ACC, 3.4)

    for i in range(levels):
        r = max(9.0 - 1.6 * i, 2.2)
        for k, x in enumerate(nodes[i]):
            dot(dr, x, ylev(i), r, INK, 255 if i < 3 else 190)
    for i, (x, y) in enumerate(chain):
        dot(dr, x, y, max(10.0 - 1.6 * i, 3.0), ACC)
    return finish(im, "tree.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P4  land.png -- weather on the left, a minefield on the right
# ═════════════════════════════════════════════════════════════════════════════
def plate_land(D):
    W, H = 1880, 900
    im, dr = canvas(W, H)
    pad, top, bot = 60, 46, 854
    gap = 96
    pw = (W - 2 * pad - gap) / 2.0

    gd = float(np.nanmin(D["dvd"]))
    ga = float(np.nanmin(D["dva"]))

    # LEFT -- the direct porkchop. Rows are arrival dates, columns departure.
    Zd = D["dvd"]
    heat(im, pad, top, pad + pw, bot, Zd, SCALE_LO, SCALE_HI)
    rect(dr, pad, top, pad + pw, bot, outline=GHOST, w=2)
    i, j = np.unravel_index(np.nanargmin(Zd), Zd.shape)
    gx = pad + pw * (j + 0.5) / Zd.shape[1]
    gy = top + (bot - top) * (i + 0.5) / Zd.shape[0]
    ring(dr, gx, gy, 26, ACC, 4)

    # RIGHT -- the assisted landscape, projected onto (departure, leg-1 time)
    # by taking the best second leg available. Every cell is a real route.
    Za = D["proj"].T                       # rows = leg-1 time, cols = departure
    x0 = pad + pw + gap
    heat(im, x0, top, x0 + pw, bot, Za, SCALE_LO, SCALE_HI)
    rect(dr, x0, top, x0 + pw, bot, outline=GHOST, w=2)
    a, b = np.unravel_index(np.nanargmin(np.where(np.isfinite(Za), Za, 1e9)),
                            Za.shape)
    ax = x0 + pw * (b + 0.5) / Za.shape[1]
    ay = top + (bot - top) * (a + 0.5) / Za.shape[0]
    ring(dr, ax, ay, 26, ACC, 4)
    return finish(im, "land.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P5  descent.png -- ten honest attempts to walk downhill
# ═════════════════════════════════════════════════════════════════════════════
def plate_descent(D):
    W, H = 1880, 820
    im, dr = canvas(W, H)
    pad, top, bot = 70, 44, 776
    right = W - 70
    Za = D["proj"].T
    ga = float(np.nanmin(Za[np.isfinite(Za)]))
    heat(im, pad, top, right, bot, Za, SCALE_LO, SCALE_HI)
    rect(dr, pad, top, right, bot, outline=GHOST, w=2)

    nr, nc = Za.shape

    def pt(idx):
        dep, t1 = idx                       # paths are (dep, tof1) in proj
        return (pad + (right - pad) * (dep + 0.5) / nc,
                top + (bot - top) * (t1 + 0.5) / nr)

    a, b = np.unravel_index(np.nanargmin(np.where(np.isfinite(Za), Za, 1e9)),
                            Za.shape)
    gxy = (pad + (right - pad) * (b + 0.5) / nc,
           top + (bot - top) * (a + 0.5) / nr)

    for path in D["paths"]:
        p = np.array(path)
        pts = [pt(tuple(q)) for q in p]
        end = pts[-1]
        hit = abs(end[0] - gxy[0]) < 9 and abs(end[1] - gxy[1]) < 9
        col = ACC if hit else INK
        dot(dr, pts[0][0], pts[0][1], 7.5, col, 170)
        line(dr, pts, col, 3.0, alpha=235)
        dot(dr, end[0], end[1], 11.5, col)
        ring(dr, end[0], end[1], 19, col, 2.6, alpha=200)

    ring(dr, gxy[0], gxy[1], 34, ACC, 5)
    ring(dr, gxy[0], gxy[1], 48, ACC, 2.4, alpha=150)
    return finish(im, "descent.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    D = compute()
    for lineout in selfcheck(D):
        print("  " + lineout)
    print()
    print("  naive enumeration, %d bodies to depth %d, %d launch dates, "
          "%d times of flight per leg:" % (TREE_B, TREE_D, TREE_DATES,
                                           TREE_TOFS))
    print("    %.3e itineraries"
          % T.route_count(TREE_B, TREE_D, TREE_DATES, TREE_TOFS))
    print()
    for fn, arg in ((plate_fuel, D), (plate_assist, None), (plate_tree, None),
                    (plate_land, D), (plate_descent, D)):
        p = fn() if arg is None else fn(arg)
        print("  wrote %-16s %s" % (os.path.relpath(p, HERE),
                                    Image.open(p).size))
