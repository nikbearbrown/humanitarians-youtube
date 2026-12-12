"""traj.py -- interplanetary transfer physics for Ep. 20, *trajectory-search*.

Everything on screen in this episode is computed here. Nothing is a stock
number typed in by hand, and nothing is a figure lifted from a paper.

WHAT IS REAL AND WHAT IS A MODEL
  REAL    the planetary ephemeris. Standish's Keplerian elements for
          1800-2050 (JPL / "Approximate Positions of the Planets"), with
          secular rates, Kepler's equation solved to machine precision.
  REAL    the Lambert solver. Universal-variable formulation (Bate-Mueller-
          White, as given by Vallado), bisection on psi. Vectorised over
          numpy arrays so a 200x200 porkchop grid is one call, not 40000.
  MODEL   patched conics. Each leg is pure two-body Sun gravity; a planet's
          own gravity is a point event at a single instant. This is what a
          porkchop plot IS -- the real thing used for preliminary design --
          but it is a preliminary tool and the episode says so.
  MODEL   "total dv" here means v_inf at departure + v_inf at arrival, both
          as speeds relative to the planet. It is NOT a launch-vehicle C3
          budget and it is NOT an orbit-insertion budget; it is the standard
          two-impulse characteristic cost, which is what a porkchop grades.

THE ONE NUMBER THE EPISODE TURNS ON is computed in sensitivity(), and it is
a COMPARISON, not an absolute: the same landscape, the same slip, two
different launch dates. Absolute dv depends on the model; the ratio between
two points in one model does not.
"""
import math

import numpy as np

# ── Constants ────────────────────────────────────────────────────────────────
MU_SUN = 1.32712440018e11        # km^3/s^2
AU = 1.495978707e8               # km
DAY = 86400.0                    # s
J2000 = 2451545.0                # JD

MU = {"venus": 3.24859e5, "earth": 3.986004418e5, "jupiter": 1.26686534e8,
      "mercury": 2.2032e4}
RPLANET = {"venus": 6051.8, "earth": 6378.14, "jupiter": 71492.0,
           "mercury": 2439.7}
# Minimum flyby altitude. 300 km over Venus is the usual preliminary-design
# floor: low enough to be useful, high enough to clear the atmosphere.
ALT_MIN = {"venus": 300.0, "earth": 300.0, "mercury": 200.0,
           "jupiter": 71492.0}

G0 = 9.80665e-3                  # km/s^2, for the rocket equation


# ── Ephemeris: Standish Keplerian elements, 1800-2050 ────────────────────────
# a (AU), e, I (deg), L (deg), varpi (deg), Omega (deg) and their rates per
# Julian century. Source: E.M. Standish, "Keplerian Elements for Approximate
# Positions of the Major Planets", JPL Solar System Dynamics.
ELEM = {
    "earth": (1.00000261, 0.01671123, -0.00001531, 100.46457166,
              102.93768193, 0.0,
              0.00000562, -0.00004392, -0.01294668, 35999.37244981,
              0.32327364, 0.0),
    "mars": (1.52371034, 0.09339410, 1.84969142, -4.55343205,
             -23.94362959, 49.55953891,
             0.00001847, 0.00007882, -0.00813131, 19140.30268499,
             0.44441088, -0.29257343),
    "venus": (0.72333566, 0.00677672, 3.39467605, 181.97909950,
              131.60246718, 76.67984255,
              0.00000390, -0.00004107, -0.00078890, 58517.81538729,
              0.00268329, -0.27769418),
    "jupiter": (5.20288700, 0.04838624, 1.30439695, 34.39644051,
                14.72847983, 100.47390909,
                -0.00011607, -0.00013253, -0.00183714, 3034.74612775,
                0.21252668, 0.20469106),
    "mercury": (0.38709927, 0.20563593, 7.00497902, 252.25032350,
                77.45779628, 48.33076593,
                0.00000037, 0.00001906, -0.00594749, 149472.67411175,
                0.16047689, -0.12534081),
}


def _kepler(M, e, iters=60):
    """Solve M = E - e sin E. Newton from E0 = M + e sin M; vectorised.

    60 iterations is absurd overkill for e < 0.1 (Newton doubles digits each
    step) and costs nothing here, because the whole thing is one numpy array
    operation. Fixed iteration count keeps it branch-free, which is what lets
    it run over a whole grid at once.
    """
    E = M + e * np.sin(M)
    for _ in range(iters):
        E = E - (E - e * np.sin(E) - M) / (1.0 - e * np.cos(E))
    return E


def planet_state(name, jd):
    """Heliocentric ecliptic position (km) and velocity (km/s) at Julian date.

    `jd` may be a scalar or an array; the return is (3,) or (3, N).
    """
    (a0, e0, i0, L0, w0, O0,
     ad, ed, idd, Ld, wd, Od) = ELEM[name]
    T = (np.asarray(jd, dtype=float) - J2000) / 36525.0

    a = (a0 + ad * T) * AU
    e = e0 + ed * T
    inc = np.radians(i0 + idd * T)
    L = np.radians(L0 + Ld * T)
    varpi = np.radians(w0 + wd * T)
    Om = np.radians(O0 + Od * T)
    w = varpi - Om

    M = np.mod(L - varpi + np.pi, 2 * np.pi) - np.pi
    E = _kepler(M, e)

    # In-plane coordinates of the orbit
    xv = a * (np.cos(E) - e)
    yv = a * np.sqrt(1.0 - e * e) * np.sin(E)
    n = np.sqrt(MU_SUN / a**3)                      # mean motion, rad/s
    Edot = n / (1.0 - e * np.cos(E))
    xvd = -a * np.sin(E) * Edot
    yvd = a * np.sqrt(1.0 - e * e) * np.cos(E) * Edot

    cw, sw = np.cos(w), np.sin(w)
    cO, sO = np.cos(Om), np.sin(Om)
    ci, si = np.cos(inc), np.sin(inc)

    def rot(x, y):
        # R_z(Om) R_x(inc) R_z(w) applied to (x, y, 0)
        px = (cw * cO - sw * sO * ci) * x + (-sw * cO - cw * sO * ci) * y
        py = (cw * sO + sw * cO * ci) * x + (-sw * sO + cw * cO * ci) * y
        pz = (sw * si) * x + (cw * si) * y
        return np.array([px, py, pz])

    return rot(xv, yv), rot(xvd, yvd)


# ── Lambert: universal variables, bisection on psi, vectorised ───────────────
def _stumpff(psi):
    """C2(psi), C3(psi), evaluated branchlessly over an array.

    np.where evaluates BOTH branches, so the arguments must be finite
    everywhere. sqrt of a negative psi would make nan and poison the ellipse
    branch even where it is not selected -- hence the clips.
    """
    ps = np.clip(psi, 1e-12, None)
    ng = np.clip(-psi, 1e-12, None)
    sp, sn = np.sqrt(ps), np.sqrt(ng)
    c2_e = (1.0 - np.cos(sp)) / ps
    c3_e = (sp - np.sin(sp)) / (ps * sp)
    c2_h = (1.0 - np.cosh(sn)) / psi
    c3_h = (np.sinh(sn) - sn) / (ng * sn)
    c2 = np.where(psi > 1e-6, c2_e, np.where(psi < -1e-6, c2_h, 0.5))
    c3 = np.where(psi > 1e-6, c3_e, np.where(psi < -1e-6, c3_h, 1.0 / 6.0))
    return c2, c3


def lambert(r1, r2, tof, prograde=True, iters=70, mu=MU_SUN):
    """Solve Lambert's problem. r1, r2: (3, N) km. tof: (N,) seconds.

    Returns (v1, v2) each (3, N) km/s, with nan where no solution was found.

    Bisection, not Newton. Newton converges faster and diverges on the
    transfer-angle ridge, where a porkchop is most interesting; a fixed
    70-step bisection on a bracket that is known to contain the root cannot
    diverge, costs one array pass per step, and is exact to ~1e-18 of the
    bracket. The whole grid runs the same 70 steps whatever each cell needs,
    which is the point of vectorising.
    """
    r1 = np.asarray(r1, dtype=float)
    r2 = np.asarray(r2, dtype=float)
    tof = np.asarray(tof, dtype=float)

    n1 = np.linalg.norm(r1, axis=0)
    n2 = np.linalg.norm(r2, axis=0)
    cosdnu = np.clip(np.sum(r1 * r2, axis=0) / (n1 * n2), -1.0, 1.0)
    dnu = np.arccos(cosdnu)
    cz = r1[0] * r2[1] - r1[1] * r2[0]          # z of r1 x r2
    if prograde:
        dnu = np.where(cz < 0, 2 * np.pi - dnu, dnu)
    else:
        dnu = np.where(cz >= 0, 2 * np.pi - dnu, dnu)

    sdnu = np.sin(dnu)
    denom = 1.0 - np.cos(dnu)
    bad = np.abs(denom) < 1e-12
    A = sdnu * np.sqrt(np.where(bad, 1.0, n1 * n2 / np.where(bad, 1.0, denom)))
    bad |= np.abs(A) < 1e-9

    lo = np.full(A.shape, -4.0 * np.pi * np.pi)
    hi = np.full(A.shape, 4.0 * np.pi * np.pi)
    psi = np.zeros_like(A)

    for _ in range(iters):
        c2, c3 = _stumpff(psi)
        c2s = np.clip(c2, 1e-12, None)
        y = n1 + n2 + A * (psi * c3 - 1.0) / np.sqrt(c2s)
        # y < 0 with A > 0 means psi is too low for this transfer angle.
        raise_lo = (A > 0) & (y < 0)
        lo = np.where(raise_lo, psi, lo)
        y = np.clip(y, 1e-9, None)
        chi = np.sqrt(y / c2s)
        dt = (chi**3 * c3 + A * np.sqrt(y)) / np.sqrt(mu)
        lo = np.where((~raise_lo) & (dt <= tof), psi, lo)
        hi = np.where((~raise_lo) & (dt > tof), psi, hi)
        psi = 0.5 * (lo + hi)

    c2, c3 = _stumpff(psi)
    c2s = np.clip(c2, 1e-12, None)
    y = np.clip(n1 + n2 + A * (psi * c3 - 1.0) / np.sqrt(c2s), 1e-9, None)
    f = 1.0 - y / n1
    gdot = 1.0 - y / n2
    g = A * np.sqrt(y / mu)
    gs = np.where(np.abs(g) < 1e-12, np.nan, g)

    v1 = (r2 - f * r1) / gs
    v2 = (gdot * r2 - r1) / gs
    v1 = np.where(bad, np.nan, v1)
    v2 = np.where(bad, np.nan, v2)
    return v1, v2


def elements(r, v, mu=MU_SUN):
    """Classical orbital elements from a state vector. Vectorised.

    Returns (a, e, nu) -- semi-major axis km, eccentricity, true anomaly rad.
    """
    rn = np.linalg.norm(r, axis=0)
    vn = np.linalg.norm(v, axis=0)
    a = 1.0 / (2.0 / rn - vn * vn / mu)
    rdv = np.sum(r * v, axis=0)
    ev = ((vn * vn - mu / rn) * r - rdv * v) / mu
    e = np.linalg.norm(ev, axis=0)
    cosnu = np.clip(np.sum(ev * r, axis=0) / np.clip(e * rn, 1e-12, None),
                    -1.0, 1.0)
    nu = np.arccos(cosnu)
    nu = np.where(rdv < 0, 2 * np.pi - nu, nu)
    return a, e, nu


def tof_from_elements(r1, v1, r2, v2, mu=MU_SUN):
    """Time of flight between two states on one orbit, from Kepler's equation.

    THIS EXISTS TO CHECK THE LAMBERT SOLVER and it shares no code with it.
    Lambert works in universal variables and never forms an element set; this
    takes the element set and integrates the mean anomaly. If the two agree
    on the flight time to a second over 300 days, the solver is solving the
    problem it claims to -- gen_traj.py asserts exactly that (claim C2).

    Elliptical orbits only, which every transfer in this episode is.
    """
    a1, e1, nu1 = elements(r1, v1, mu)
    a2, e2, nu2 = elements(r2, v2, mu)
    # Same orbit? If f and g are right, these agree to rounding.
    a = 0.5 * (a1 + a2)
    e = 0.5 * (e1 + e2)

    def mean(nu, e):
        E = 2.0 * np.arctan2(np.sqrt(np.clip(1 - e, 0, None)) * np.sin(nu / 2),
                             np.sqrt(np.clip(1 + e, 0, None)) * np.cos(nu / 2))
        return E - e * np.sin(E)

    n = np.sqrt(mu / np.clip(a, 1e-6, None) ** 3)
    dM = np.mod(mean(nu2, e) - mean(nu1, e), 2 * np.pi)
    return dM / n, np.abs(a1 - a2) / np.clip(a1, 1e-6, None), np.abs(e1 - e2)


# ── The porkchop ─────────────────────────────────────────────────────────────
def porkchop(origin, target, dep_jd, arr_jd, prograde=True):
    """Total characteristic dv over a departure x arrival grid.

    Returns (DV, VINF_DEP, VINF_ARR), each shaped (n_arr, n_dep) so that
    row = arrival date and column = departure date -- the orientation a
    porkchop is always drawn in.

    dv = |v1 - v_origin| + |v2 - v_target|. Both terms are hyperbolic excess
    speeds. Cells whose time of flight is non-positive come back as nan.
    """
    dep = np.asarray(dep_jd, dtype=float)
    arr = np.asarray(arr_jd, dtype=float)
    D, A = np.meshgrid(dep, arr)                    # (n_arr, n_dep)
    tof = (A - D) * DAY

    r1, vo = planet_state(origin, D.ravel())
    r2, vt = planet_state(target, A.ravel())
    v1, v2 = lambert(r1, r2, tof.ravel(), prograde=prograde)

    vinf_d = np.linalg.norm(v1 - vo, axis=0).reshape(D.shape)
    vinf_a = np.linalg.norm(v2 - vt, axis=0).reshape(D.shape)
    dv = vinf_d + vinf_a
    dead = tof <= 1.0 * DAY
    dv = np.where(dead, np.nan, dv)
    return dv, np.where(dead, np.nan, vinf_d), np.where(dead, np.nan, vinf_a)


def porkchop_tof(origin, target, dep_jd, tof_days, prograde=True):
    """Same cost surface as porkchop(), gridded on DEPARTURE x TIME OF FLIGHT.

    WHY NOT DEPARTURE x ARRIVAL. On arrival-date axes every cell with
    arrival <= departure is a hole, so a third of the panel is a dead
    triangle that carries no information and, drawn as "no route exists",
    reads exactly like the genuine holes in the assisted landscape next to
    it. On time-of-flight axes every cell is a real transfer, which is what
    makes the two panels of land.png comparable: the ONLY cream in either of
    them then means the same thing.

    Returns (DV, VINF_DEP, VINF_ARR) shaped (n_tof, n_dep).
    """
    dep = np.asarray(dep_jd, dtype=float)
    tof = np.asarray(tof_days, dtype=float)
    D, F = np.meshgrid(dep, tof)
    r1, vo = planet_state(origin, D.ravel())
    r2, vt = planet_state(target, (D + F).ravel())
    v1, v2 = lambert(r1, r2, F.ravel() * DAY, prograde=prograde)
    vd = np.linalg.norm(v1 - vo, axis=0).reshape(D.shape)
    va = np.linalg.norm(v2 - vt, axis=0).reshape(D.shape)
    return vd + va, vd, va


def sensitivity(dv, dep, arr, slip_days):
    """The episode's experiment, in one function.

    For every cell of the landscape, hold the ARRIVAL date fixed and ask what
    the cost becomes if the launch slips, in either direction, by up to
    `slip_days`. Two answers come back:

      best   the dv at the nominal departure date (what an optimiser reports)
      worst  the largest dv anywhere in the slip window (what you must budget)

    HOLDING ARRIVAL FIXED IS NOT A SIMPLIFICATION, IT IS THE REAL CONSTRAINT
    on a large class of missions -- an entry-descent-and-landing season, a
    relay orbiter already in place, a solar-conjunction blackout to clear. A
    mission free to re-target its arrival has a different and easier problem,
    and this one is the one that bites.

    Returns (best, worst), both shaped like dv.
    """
    step = float(np.median(np.diff(dep)))
    k = int(round(slip_days / step))
    worst = np.array(dv, dtype=float)
    for s in range(-k, k + 1):
        if s == 0:
            continue
        sh = np.full_like(dv, np.nan)
        if s > 0:
            sh[:, s:] = dv[:, :-s]
        else:
            sh[:, :s] = dv[:, -s:]
        worst = np.fmax(worst, sh)
        # A slip that walks off the grid is not "free" -- mark it unusable.
        worst = np.where(np.isnan(sh), np.nan, worst)
    return np.array(dv, dtype=float), worst


# ── The flyby penalty: the standard powered-flyby periapsis solve ────────────
def flyby_dv(vin, vout, planet, iters=60):
    """Cost of bending v_inf_in into v_inf_out at a planet. Vectorised.

    THIS IS THE MODEL EVERY PRELIMINARY MGA SEARCH USES (it is PyKEP's, and
    ESA's GTOP problems are posed on it). Two hyperbolas share one periapsis
    radius r_p. Each bends its own v_inf by

        delta_i(r_p) = 2 asin( 1 / (1 + r_p v_inf_i^2 / mu) )

    and the total bend available, delta_in/2 + delta_out/2, FALLS as r_p
    rises. So: bisect on r_p for the one that supplies exactly the bend the
    two legs demand, then charge the speed change at that periapsis:

        dv = | sqrt(v_out^2 + 2mu/r_p) - sqrt(v_in^2 + 2mu/r_p) |

    Charging it at PERIAPSIS and not out at infinity is the honest form --
    the Oberth effect makes it genuinely cheaper there, and pretending
    otherwise would overstate the cost of every assisted route in the
    episode, i.e. would bias the comparison toward the answer I want.

    Returns (dv, rp). dv is nan where even a grazing pass cannot bend enough
    -- an INFEASIBLE flyby, which is a hard wall in the landscape and not a
    large cost. That distinction is the whole reason the assisted landscape
    looks nothing like the direct one.
    """
    mu = MU[planet]
    rp_min = RPLANET[planet] + ALT_MIN[planet]
    vi = np.linalg.norm(vin, axis=0)
    vo = np.linalg.norm(vout, axis=0)
    cosd = np.clip(np.sum(vin * vout, axis=0) / np.clip(vi * vo, 1e-9, None),
                   -1.0, 1.0)
    need = np.arccos(cosd)

    def bend(rp):
        a = np.clip(1.0 / (1.0 + rp * vi * vi / mu), -1.0, 1.0)
        b = np.clip(1.0 / (1.0 + rp * vo * vo / mu), -1.0, 1.0)
        return np.arcsin(a) + np.arcsin(b)

    lo = np.full(need.shape, rp_min)
    hi = np.full(need.shape, 200.0 * RPLANET[planet])
    feasible = bend(lo) >= need
    for _ in range(iters):
        mid = 0.5 * (lo + hi)
        too_much = bend(mid) > need
        lo = np.where(too_much, mid, lo)
        hi = np.where(too_much, hi, mid)
    rp = 0.5 * (lo + hi)
    dv = np.abs(np.sqrt(vo * vo + 2 * mu / rp) - np.sqrt(vi * vi + 2 * mu / rp))
    return np.where(feasible, dv, np.nan), np.where(feasible, rp, np.nan)


def mga2(origin, swing, target, t0, tof1, tof2):
    """Two-leg gravity-assist transfer: origin -> swing -> target.

    t0, tof1, tof2 are 1-D grids (JD, days, days). Returns a dict of arrays
    shaped (len(t0), len(tof1), len(tof2)):

        dv     v_inf at origin + flyby dv + v_inf at target
        vdep   v_inf leaving origin
        varr   v_inf arriving at target
        vfb    the flyby dv alone
        rp     the periapsis radius the flyby needs

    nan marks an infeasible itinerary -- a flyby that cannot bend far enough
    even skimming the planet. Those cells are not expensive; they do not
    exist, and that is what shatters the landscape into separate basins.
    """
    T0, T1, T2 = np.meshgrid(np.asarray(t0, float), np.asarray(tof1, float),
                             np.asarray(tof2, float), indexing="ij")
    shape = T0.shape
    t_sw = (T0 + T1).ravel()
    t_ar = (T0 + T1 + T2).ravel()

    r0, v0 = planet_state(origin, T0.ravel())
    rs, vs = planet_state(swing, t_sw)
    rt, vt = planet_state(target, t_ar)

    a1, b1 = lambert(r0, rs, T1.ravel() * DAY)
    a2, b2 = lambert(rs, rt, T2.ravel() * DAY)

    vdep = np.linalg.norm(a1 - v0, axis=0)
    varr = np.linalg.norm(b2 - vt, axis=0)
    vfb, rp = flyby_dv(b1 - vs, a2 - vs, swing)

    out = {"dv": (vdep + vfb + varr).reshape(shape),
           "vdep": vdep.reshape(shape), "varr": varr.reshape(shape),
           "vfb": vfb.reshape(shape), "rp": rp.reshape(shape)}
    return out


# ── Gravity assist ───────────────────────────────────────────────────────────
def turn_angle(v_inf, r_p, planet):
    """Maximum bend of the v_inf vector in a planet's frame, radians.

    sin(delta/2) = 1 / (1 + r_p v_inf^2 / mu). The SPEED is unchanged in that
    frame -- a flyby is a rotation, nothing else. The spacecraft's speed
    around the SUN changes because the frame itself is moving.
    """
    return 2.0 * math.asin(1.0 / (1.0 + r_p * v_inf * v_inf / MU[planet]))


def assist_gain(v_inf, r_p, planet, v_planet, alpha_in):
    """Heliocentric speed before and after a maximum-bend flyby.

    `alpha_in` is the angle of the incoming v_inf vector relative to the
    planet's velocity. Planar, which is what a vector diagram shows.

    Returns (v_before, v_after, delta_deg).
    """
    d = turn_angle(v_inf, r_p, planet)
    vin = np.array([v_inf * math.cos(alpha_in), v_inf * math.sin(alpha_in)])
    c, s = math.cos(-d), math.sin(-d)
    vout = np.array([c * vin[0] - s * vin[1], s * vin[0] + c * vin[1]])
    vp = np.array([v_planet, 0.0])
    return (float(np.linalg.norm(vp + vin)),
            float(np.linalg.norm(vp + vout)),
            math.degrees(d))


# ── The rocket equation ──────────────────────────────────────────────────────
def mass_ratio(dv, isp):
    """m_wet / m_dry = exp(dv / (g0 Isp)). dv km/s, Isp seconds."""
    return math.exp(dv / (G0 * isp))


def prop_fraction(dv, isp):
    """Fraction of the stack that must be propellant for this dv."""
    r = mass_ratio(dv, isp)
    return (r - 1.0) / r


# ── The size of the search ───────────────────────────────────────────────────
def route_count(bodies, depth, dep_dates, tof_steps):
    """How many distinct flyby itineraries a brute-force search would enumerate.

    sum over k = 1..depth of (bodies^k)            flyby sequences of length k
      x dep_dates                                  launch dates on the grid
      x tof_steps^(k+1)                            a time of flight per leg

    Deliberately the NAIVE count: no pruning, no feasibility, nothing thrown
    away. That is the point -- it is the number a pruning method has to beat,
    and it is what makes the problem a search problem instead of a formula.
    """
    total = 0
    for k in range(1, depth + 1):
        total += (bodies ** k) * dep_dates * (tof_steps ** (k + 1))
    return total


def jd(y, m, d):
    """Julian date at 00:00 TT on a Gregorian calendar date."""
    if m <= 2:
        y, m = y - 1, m + 12
    a = y // 100
    b = 2 - a + a // 4
    return (math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1))
            + d + b - 1524.5)


def cal(j):
    """Gregorian calendar date from a Julian date. Returns (y, m, d)."""
    j = j + 0.5
    z = int(math.floor(j))
    a = z
    if z >= 2299161:
        al = int((z - 1867216.25) / 36524.25)
        a = z + 1 + al - al // 4
    b = a + 1524
    c = int((b - 122.1) / 365.25)
    d = int(365.25 * c)
    e = int((b - d) / 30.6001)
    day = b - d - int(30.6001 * e)
    mon = e - 1 if e < 14 else e - 13
    yr = c - 4716 if mon > 2 else c - 4715
    return yr, mon, day


MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def datestr(j):
    y, m, d = cal(j)
    return "%d %s %d" % (d, MONTHS[m - 1], y)
