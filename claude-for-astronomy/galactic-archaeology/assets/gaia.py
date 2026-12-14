"""gaia.py -- the physics and the toy galaxy for Ep. 19, *galactic-archaeology*.

Nothing here draws. `gen_gaia.py` imports this, re-derives every number the
narration says, asserts it, and only then writes the plates.

TWO KINDS OF THING LIVE HERE AND MUST NEVER BE CONFUSED.

  EXACT   Energy and angular momentum are conserved in a spherically
          symmetric potential. That is not an approximation and not a
          simulation result -- it is the reason the episode exists. Every
          star below is constructed FROM its (E, L), so the conservation is
          exact by construction rather than demonstrated by integration.

  TOY     The star counts, the radial phase sampling, and the split between
          "satellite" and "smooth halo" are a drawing. Their only honest
          claim is the one gen_gaia.py asserts: run the SAME clustering
          algorithm on the SAME stars in two different coordinate spaces and
          it recovers the satellite in one and not the other.

WHAT THIS DELIBERATELY DOES NOT MODEL
  No chemistry, no metallicity, no spectra -- that is Ep. 14's subject and
  ideas.md draws the boundary at it. Nothing here uses anything but
  positions and motions.
"""
import math

import numpy as np

# ─────────────────────────────────────────────────────────────────────────────
#  EXACT -- a spherical logarithmic halo
#
#      Phi(r) = v0^2 ln(r)
#
#  chosen because it gives a flat rotation curve, which is roughly what the
#  Milky Way has outside the bulge. The only property the episode relies on is
#  SPHERICAL SYMMETRY: in any spherically symmetric potential the energy E and
#  the full angular momentum vector L are constants of the motion. A star's
#  position wanders over a rosette for ten billion years; its (E, L) does not
#  move at all. That is the whole trick of galactic archaeology.
# ─────────────────────────────────────────────────────────────────────────────
V0 = 220.0          # km/s, flat circular speed
R_SUN = 8.2         # kpc, for the heliocentric sky projection only


def phi(r):
    return V0 * V0 * np.log(r)


def v_r_sq(r, E, L):
    """Radial velocity squared along the orbit. Zero at peri- and apocentre."""
    return 2.0 * (E - phi(r)) - (L * L) / (r * r)


def peri_apo(E, L, lo=0.05, hi=400.0, iters=200):
    """The two radii where v_r = 0, by bisection on each side of r_circ.

    r_circ for the log potential is L / V0: there d/dr [L^2/2r^2 + phi] = 0.
    v_r_sq is positive there for any bound, non-circular orbit, so bisecting
    outward on each side is unconditional.
    """
    rc = L / V0
    if v_r_sq(rc, E, L) <= 0:
        return rc, rc                      # circular (or numerically so)
    a, b = lo, rc
    for _ in range(iters):
        m = 0.5 * (a + b)
        if v_r_sq(m, E, L) > 0:
            b = m
        else:
            a = m
    rp = 0.5 * (a + b)
    a, b = rc, hi
    for _ in range(iters):
        m = 0.5 * (a + b)
        if v_r_sq(m, E, L) > 0:
            a = m
        else:
            b = m
    return rp, 0.5 * (a + b)


def _sample_radius(rp, ra, u):
    """A radius along the orbit, from a uniform phase u in [0, 1).

        r = (ra+rp)/2 - (ra-rp)/2 * cos(pi*u)

    A DRAWING CHOICE. The exact time-weighted radial distribution goes as
    1/|v_r|, which diverges at both turning points; this cosine phase is the
    standard well-behaved stand-in and piles stars up near peri- and apocentre
    the same way. NO SPOKEN NUMBER DEPENDS ON IT -- every claim the episode
    makes is about (E, Lz), which are inputs here, not outputs.
    """
    return 0.5 * (ra + rp) - 0.5 * (ra - rp) * np.cos(math.pi * u)


def population(n, e_mu, e_sig, l_mu, l_sig, inc_mu, inc_sig, seed):
    """n stars built FROM their integrals of motion.

    Each star gets an energy, a total angular momentum, and an orbital-plane
    inclination. A random phase along the orbit and a random orientation
    within the plane then fix where it happens to be right now.

    An accreted satellite arrives on one orbit, so its debris shares E, L and
    the orbital plane -- which is why its Lz = L cos(i) stays tight while its
    POSITION spreads around the whole rosette and all the way around the
    plane. The smooth halo is the same construction with every parameter
    drawn broadly.

    Returns a dict of flat arrays.
    """
    rng = np.random.default_rng(seed)
    E = rng.normal(e_mu, e_sig, n)
    L = np.abs(rng.normal(l_mu, l_sig, n))
    inc = rng.normal(inc_mu, inc_sig, n)

    xs, ys, zs = np.empty(n), np.empty(n), np.empty(n)
    for i in range(n):
        rp, ra = peri_apo(E[i], L[i])
        r = _sample_radius(rp, ra, rng.random())
        # position within the orbital plane, then tilt the plane by inc about x
        psi = rng.uniform(0.0, 2.0 * math.pi)
        px, py = r * math.cos(psi), r * math.sin(psi)
        ci, si = math.cos(inc[i]), math.sin(inc[i])
        xs[i], ys[i], zs[i] = px, py * ci, py * si

    Lz = L * np.cos(inc)
    Lperp = np.abs(L * np.sin(inc))
    return {"x": xs, "y": ys, "z": zs, "E": E, "L": L,
            "Lz": Lz, "Lperp": Lperp, "inc": inc}


def sky(pop):
    """Galactic (l, b) as seen from the Sun, in radians. Sky view only.

    LONGITUDE IS MEASURED FROM THE SUN->CENTRE DIRECTION, which is -x. Using
    `arctan2(dy, dx)` instead puts the Galactic centre at l = +-180, i.e. on
    the seam, so the densest part of the Galaxy gets sliced in half and piled
    against both edges of the projection. That looks like structure and is
    purely a choice of origin.
    """
    dx = pop["x"] - R_SUN
    dy, dz = pop["y"], pop["z"]
    d = np.sqrt(dx * dx + dy * dy + dz * dz)
    lon = np.arctan2(dy, -dx)
    lat = np.arcsin(np.clip(dz / d, -1.0, 1.0))
    return lon, lat


# ─────────────────────────────────────────────────────────────────────────────
#  The experiment: ONE algorithm, TWO spaces
# ─────────────────────────────────────────────────────────────────────────────
def _standardise(cols):
    X = np.column_stack(cols).astype(float)
    return (X - X.mean(axis=0)) / X.std(axis=0)


# The dendrogram cut, in units of the standardised coordinates. ONE value,
# used for BOTH spaces -- that is the entire point of the experiment, so it
# must not be tuned per space. Chosen once, on the IoM run, as the smallest
# cut that recovers the satellite essentially whole.
#
# CUT BY DISTANCE, NOT BY CLUSTER COUNT. `criterion="maxclust"` asks single
# linkage for k groups and it answers by chaining everything into one giant
# cluster plus k-1 singletons -- 100% completeness at 15% purity, in BOTH
# spaces, which measures nothing. A distance cut asks the question the
# method is actually for: what is connected at this density?
LINK_T = 0.15


def best_cluster(X, truth, t=LINK_T):
    """Single-linkage in X; score the cluster that best matches `truth`.

    Single linkage is the family Lovdal et al. (2022) use on the real halo,
    and it is the right one here: it grows along a connected overdensity
    rather than assuming blobs of a particular shape.

    Returns (completeness, purity, size) for the single cluster with the best
    F1 against true satellite membership -- i.e. the most generous possible
    reading of what the algorithm found in that space.
    """
    from scipy.cluster.hierarchy import fcluster, linkage

    Z = linkage(X, method="single")
    lab = fcluster(Z, t=t, criterion="distance")
    n_true = int(truth.sum())
    best_f1, best = -1.0, (0.0, 0.0, 0)
    for c in np.unique(lab):
        m = lab == c
        hit = int((m & truth).sum())
        if hit == 0:
            continue
        comp = hit / n_true
        pur = hit / int(m.sum())
        f1 = 2 * comp * pur / (comp + pur)
        if f1 > best_f1:
            best_f1, best = f1, (comp, pur, int(m.sum()))
    return best


def run_experiment(sat, halo, t=LINK_T):
    """The episode's worked example: ONE algorithm, ONE cut, TWO spaces.

    Both spaces are standardised to zero mean and unit variance per axis
    first, so the shared threshold means the same thing in each and neither
    space is handed an advantage by its units.
    """
    truth = np.concatenate([np.ones(len(sat["x"]), bool),
                            np.zeros(len(halo["x"]), bool)])

    def cat(k):
        return np.concatenate([sat[k], halo[k]])

    pos = _standardise([cat("x"), cat("y"), cat("z")])
    iom = _standardise([cat("E"), cat("Lz"), cat("Lperp")])
    return {
        "truth": truth,
        "position": best_cluster(pos, truth, t),
        "iom": best_cluster(iom, truth, t),
    }
