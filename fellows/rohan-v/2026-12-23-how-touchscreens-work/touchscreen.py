"""Evidence for "How Touchscreens Work": the electric field at one wire crossing, solved in 3D, then a whole simulated screen.

1. field(): a finite-volume solve of Laplace's equation around one crossing of a drive row and a sense column under cover
   glass (the row at 1 V; the column, its neighbours, the display behind and the finger at 0 V). The charge on the
   column is the crossing's mutual capacitance. Solved with nothing on the glass, with a fingertip, with a gloved
   fingertip, a screen protector and a plastic pen.
2. The drop is solved for fingertip positions around the crossing; that response, moved to every crossing of a
   15 x 32 grid plus sensor noise, gives the map the controller sees.
3. On that map: how far off is the nearest crossing, and how far off is the weighted average (centroid) of the
   crossings round the peak? And what do whole-row/whole-column totals show with two fingers?

A model with assumed dimensions (below), not a measurement of any phone.

    python touchscreen.py        # writes evidence/measurements.json, evidence/run.log
"""
import json
import os
import platform
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np  # noqa: E402
from scipy.interpolate import RectBivariateSpline  # noqa: E402
from scipy.ndimage import maximum_filter  # noqa: E402
from scipy.sparse import coo_matrix, diags  # noqa: E402
from scipy.sparse.linalg import cg  # noqa: E402

HERE = Path(__file__).resolve().parent
EV = HERE / "evidence"
E0 = 8.854e-12
G = dict(pitch=4.1, row_w=3.6, col_w=1.0, glass=0.55, glass_eps=7.0, glue=0.1, glue_eps=3.5, gap=0.2, gap_eps=3.5, back=0.3, back_eps=3.5,
         finger_r=8.0, contact_r=4.0, cols=15, rows=32)          # millimetres; _research/facts-touchscreen.md, section 7
HX = 4.1 / 16                                                        # lateral cell, mm
HALF = 2.75 * 4.1


def zgrid():
    """(thickness, layer) of each cell layer from the display up."""
    z = [(0.1, "back")] * 3 + [(0.05, "row")] + [(0.2 / 3, "gap")] * 3 + [(0.05, "col")] + [(0.05, "glue")] * 2 + [(0.55 / 5, "glass")] * 5
    z += [(0.1, "air")] * 10 + [(0.2, "air")] * 5
    h = 0.26
    while sum(t for t, l in z if l == "air") < 18:
        z.append((h, "air"))
        h *= 1.3
    return z


Z = zgrid()


def field(finger=None, over=None, pen=None, pad=None, n_out=False, rtol=1e-5):
    """Mutual capacitance (farads) of the centre crossing. finger=(x, y, lift mm); over=(thickness mm, permittivity) lies
    on the glass; pen=(radius mm, permittivity) stands on the glass at the centre (a plain insulator); pad=radius of a
    conducting patch on the glass joined to the finger (the thread in a touchscreen glove's tip)."""
    n = round(2 * HALF / HX)
    xc = (np.arange(n) + 0.5) * HX - HALF
    X, Y = np.meshgrid(xc, xc, indexing="ij")
    nz = len(Z)
    dz = np.array([t for t, _ in Z])
    eps = np.ones((n, n, nz))
    V = np.full((n, n, nz), np.nan)                 # nan = unknown
    is_col = np.zeros((n, n, nz), bool)
    p = G["pitch"]
    dxr = np.abs((Y + p / 2) % p - p / 2) < G["row_w"] / 2      # rows run along x, spaced in y
    dxc = np.abs((X + p / 2) % p - p / 2) < G["col_w"] / 2      # columns run along y, spaced in x
    h = 0.0
    for k, (t, lay) in enumerate(Z):
        if lay in ("back", "row"):
            eps[:, :, k] = G["back_eps"]
        elif lay in ("gap", "col", "glue"):
            eps[:, :, k] = G["gap_eps"]
        elif lay == "glass":
            eps[:, :, k] = G["glass_eps"]
        if lay == "row":
            V[:, :, k][dxr] = 0.0
            V[:, :, k][dxr & (np.abs(Y) < p / 2)] = 1.0
        if lay == "col":
            V[:, :, k][dxc] = 0.0
            is_col[:, :, k] = dxc & (np.abs(X) < p / 2) & (np.abs(Y) < p / 2)
        if lay == "air":
            mid = h + t / 2
            h += t
            if over and mid < over[0]:
                eps[:, :, k] = over[1]
            if pen:
                eps[:, :, k][X ** 2 + Y ** 2 < pen[0] ** 2] = pen[1]
            if pad and mid < 0.1:
                V[:, :, k][X ** 2 + Y ** 2 < pad ** 2] = 0.0
            if finger:
                fx, fy, lift = finger
                zz = mid - lift
                if zz > 0:
                    c = np.sqrt(G["finger_r"] ** 2 - G["contact_r"] ** 2)
                    r2 = G["finger_r"] ** 2 - (zz - c) ** 2 if zz < c else G["finger_r"] ** 2
                    V[:, :, k][(X - fx) ** 2 + (Y - fy) ** 2 < r2] = 0.0
    N = n * n * nz
    idx = np.arange(N).reshape(n, n, nz)
    A = HX * HX * 1e-6
    rows, cols_, vals = [], [], []

    def link(a, b, g):
        rows.append(a.ravel()), cols_.append(b.ravel()), vals.append(g.ravel())

    har = lambda e1, e2: 2 * e1 * e2 / (e1 + e2)
    gx = har(eps[:-1], eps[1:]) * dz * 1e-3                          # eps * (HX*dz)/HX
    link(idx[:-1], idx[1:], gx)
    gy = har(eps[:, :-1], eps[:, 1:]) * dz * 1e-3
    link(idx[:, :-1], idx[:, 1:], gy)
    gz = A / ((dz[:-1] / 2 / eps[:, :, :-1] + dz[1:] / 2 / eps[:, :, 1:]) * 1e-3)
    link(idx[:, :, :-1], idx[:, :, 1:], gz)
    a, b, g = np.concatenate(rows), np.concatenate(cols_), np.concatenate(vals)
    diag = np.bincount(a, g, N) + np.bincount(b, g, N)
    gb = (A / (dz[0] / 2 / eps[:, :, 0] * 1e-3)).ravel()              # the display's grounded layer under the stack
    diag[idx[:, :, 0].ravel()] += gb
    M = coo_matrix((np.concatenate([-g, -g, diag]), (np.concatenate([a, b, np.arange(N)]), np.concatenate([b, a, np.arange(N)]))),
                   shape=(N, N)).tocsr()
    v = V.ravel().copy()
    fixed = ~np.isnan(v)
    free = np.flatnonzero(~fixed)
    fx_ = np.flatnonzero(fixed)
    Mf = M[free]
    rhs = -Mf[:, fx_] @ v[fx_]
    Af = Mf[:, free]
    D = 1 / np.sqrt(Af.diagonal())
    S = diags(D)
    sol, info = cg(S @ Af @ S, D * rhs, rtol=rtol, maxiter=6000)
    assert info == 0, info
    v[free] = sol * D
    # charge on the centre column's stretch over the centre row: sum of conductance * (V_nb - 0) into its cells
    q = -(M @ v)[is_col.ravel()].sum() * E0
    if n_out:
        return q, v.reshape(n, n, nz), xc
    return q


def lines(finger):
    """Electric field lines in the plane across the column (y = 0, where the field has no sideways part), from the solve:
    seeds along the top of the row, followed until they land. Returns [{pts: [[x, z] mm], end: column|finger|away}]."""
    from scipy.interpolate import RegularGridInterpolator as RGI
    _, v, xc = field(finger=(0, 0, 0.0) if finger else None, n_out=True, rtol=1e-6)
    dz = np.array([t for t, _ in Z])
    zc = np.cumsum(dz) - dz / 2
    top = sum(t for t, l in Z if l != "air")
    j = len(xc) // 2
    s = (v[:, j - 1] + v[:, j]) / 2
    f = RGI((xc, zc), s, bounds_error=False, fill_value=None)
    zr = sum(t for t, l in Z if l in ("back", "row")) + 0.012
    zcol0 = zr - 0.012 + 0.2
    out, e = [], 0.01
    for x0 in np.r_[-2.0:-0.5:7j, -0.3:0.3:3j, 0.5:2.0:7j]:
        x, z, pts, end = float(x0), zr, [[float(x0), zr]], "away"
        for _ in range(6000):
            gx = (f((x + e, z)) - f((x - e, z))) / (2 * e)
            gz = (f((x, z + e)) - f((x, z - e))) / (2 * e)
            m = float(np.hypot(gx, gz)) + 1e-12
            st = 0.012 if z < top + 0.3 else 0.03
            x, z = x - st * float(gx) / m, z - st * float(gz) / m
            pts.append([round(x, 3), round(z, 3)])
            if abs(x) <= 0.52 and zcol0 - 0.01 <= z <= zcol0 + 0.07:
                end = "column"
                break
            if finger and z >= top - 0.01 and (z - top - np.sqrt(48)) ** 2 + x * x <= 64.5:
                end = "finger"
                break
            if abs(x) > 6 or z > top + 9 or z < zr - 0.05:
                break
        k = max(1, len(pts) // 60)
        out.append(dict(pts=pts[::k] + [pts[-1]], end=end))
    return dict(lines=out, glass_top_mm=round(top, 3), row_top_mm=round(zr - 0.012, 3), column_mm=[round(zcol0, 3), round(zcol0 + 0.05, 3)])


def _job(a):
    kw = dict(a)
    return field(**kw)


def main():
    EV.mkdir(exist_ok=True)
    offs = np.array([0, 1.0, 2.0, 3.0, 4.5, 6.25, 9.0])
    jobs = [{}, dict(over=(0.4, 7.0)), dict(over=(1.0, 1.6)), dict(over=(2.0, 1.6)), dict(pen=(1.0, 2.5)),
            dict(finger=(0, 0, 0.4), over=(0.4, 7.0)), dict(finger=(0, 0, 1.0), over=(1.0, 1.6)), dict(finger=(0, 0, 2.0), over=(2.0, 1.6)),
            dict(finger=(0, 0, 2.0)), dict(finger=(0, 0, 10.0)),
            dict(finger=(0, 0, 1.0), over=(1.0, 1.6), pad=3.0)]
    grid = [dict(finger=(x, y, 0.0)) for x in offs for y in offs]
    key = json.dumps([G, HX, HALF, Z, jobs, grid])
    cache = EV / "field_solves.json"                                 # the solves are the slow part: kept, and re-used if nothing changed
    old = json.loads(cache.read_text(encoding="utf-8")) if cache.exists() else {}
    if old.get("key") == key:
        res = old["farads"]
    else:
        with ProcessPoolExecutor(8) as ex:
            res = list(ex.map(_job, jobs + grid))
        cache.write_text(json.dumps({"key": key, "farads": res}), encoding="utf-8")
    C = res[:len(jobs)]
    base = C[0]
    F = np.array(res[len(jobs):]).reshape(len(offs), len(offs))
    drop = base - F                                                  # farads, finger at (x, y) from the crossing
    d0 = drop[0, 0]
    pc = lambda q, b: round((b - q) / b * 100, 1)
    M = {"geometry_mm": G, "cell_mm": HX, "crossings": G["cols"] * G["rows"],
         "crossing_pF": round(base * 1e12, 3), "finger_pF": round(F[0, 0] * 1e12, 3), "finger_drop_pct": pc(F[0, 0], base),
         "through": {
             "bare": 100.0,
             "protector_0.4mm_glass": round((C[1] - C[5]) / d0 * 100, 1),
             "glove_1mm": round((C[2] - C[6]) / d0 * 100, 1),
             "glove_2mm": round((C[3] - C[7]) / d0 * 100, 1),
             "glove_1mm_conductive_tip": round((C[2] - C[10]) / d0 * 100, 1)},
         "hover_2mm_pct_of_touch": round((base - C[8]) / d0 * 100, 1), "hover_10mm_pct_of_touch": round((base - C[9]) / d0 * 100, 2),
         "plastic_pen_drop_pct": pc(C[4], base), "plastic_pen_pct_of_touch": round((base - C[4]) / d0 * 100, 1)}
    f = RectBivariateSpline(offs, offs, drop / d0, kx=3, ky=3)
    p, nc, nr = G["pitch"], G["cols"], G["rows"]
    cx, ry = (np.arange(nc) - (nc - 1) / 2) * p, (np.arange(nr) - (nr - 1) / 2) * p

    def smap(fingers, noise, rng):
        m = np.zeros((nr, nc))
        for x, y in fingers:
            dx, dy = np.abs(cx - x), np.abs(ry - y)
            m += np.where((dy[:, None] < 9.0) & (dx[None] < 9.0), f.ev(np.minimum(dx, 9.0)[None], np.minimum(dy, 9.0)[:, None]), 0)
        return m + rng.normal(0, noise, m.shape)

    rng = np.random.default_rng(17)
    NOISE = 0.02                                                     # of a full touch, i.e. 50:1
    e_near, e_cen = [], []

    def centroid(m, r, c):
        rs, cs = slice(max(r - 1, 0), r + 2), slice(max(c - 1, 0), c + 2)
        w = np.maximum(m[rs, cs], 0)
        return (w.sum(0) @ cx[cs]) / w.sum(), (w.sum(1) @ ry[rs]) / w.sum()

    for _ in range(5000):
        x, y = rng.uniform(cx[1], cx[-2]), rng.uniform(ry[1], ry[-2])
        m = smap([(x, y)], NOISE, rng)
        r, c = np.unravel_index(m.argmax(), m.shape)
        e_near.append(np.hypot(cx[c] - x, ry[r] - y))
        X, Y = centroid(m, r, c)
        e_cen.append(np.hypot(X - x, Y - y))
    e_near, e_cen = np.array(e_near), np.array(e_cen)
    M["position"] = dict(touches=5000, noise_of_touch=NOISE, nearest_mean_mm=round(e_near.mean(), 2), nearest_p95_mm=round(np.percentile(e_near, 95), 2),
                         centroid_mean_mm=round(e_cen.mean(), 2), centroid_p95_mm=round(np.percentile(e_cen, 95), 2),
                         times_finer=round(e_near.mean() / e_cen.mean(), 1), pitch_over_centroid=round(p / e_cen.mean(), 1))
    one = (cx[7] + 1.4, ry[17] + 1.6)
    m1 = smap([one], NOISE, np.random.default_rng(3))
    r, c = np.unravel_index(m1.argmax(), m1.shape)
    M["one_finger"] = dict(at=[round(v, 2) for v in one], nearest=[round(cx[c], 2), round(ry[r], 2)], centroid=[round(float(v), 2) for v in centroid(m1, r, c)],
                           map=np.round(m1, 3).tolist())
    two = [(cx[3] + 0.8, ry[9] - 0.6), (cx[10] - 0.7, ry[21] + 0.9)]
    m2 = smap(two, NOISE, np.random.default_rng(4))

    def peaks1(v, th):
        return [i for i in range(len(v)) if v[i] > th and v[i] == max(v[max(i - 2, 0):i + 3])]

    cs, rs = m2.sum(0), m2.sum(1)
    pcx, prx = peaks1(cs, 0.5 * cs.max()), peaks1(rs, 0.5 * rs.max())
    pk = np.argwhere((m2 == maximum_filter(m2, 5)) & (m2 > 0.4))
    ghosts = [[int(b), int(a)] for a in pcx for b in prx if m2[b, a] < 0.4]
    M["two_fingers"] = dict(at=[[round(v, 2) for v in q] for q in two], map=np.round(m2, 3).tolist(), column_peaks=pcx, row_peaks=prx,
                            candidates_from_totals=len(pcx) * len(prx), ghosts=ghosts, peaks_from_crossings=[[int(a), int(b)] for a, b in pk])
    with ProcessPoolExecutor(2) as ex:
        off, on = ex.map(lines, [False, True])
    M["field_lines"] = {"untouched": off, "touched": on}
    ends = lambda d: {k: sum(l["end"] == k for l in d["lines"]) for k in ("column", "finger", "away")}
    M["field_line_ends"] = {"untouched": ends(off), "touched": ends(on)}
    M["response"] = dict(offsets_mm=offs.tolist(), drop_of_touch=np.round(drop / d0, 3).tolist())
    (EV / "measurements.json").write_text(json.dumps(M, indent=1), encoding="utf-8")
    t, q = M["through"], M["position"]
    L = [f"touchscreen.py · {platform.platform()} · python {platform.python_version()}",
         f"one crossing: {M['crossing_pF']} pF untouched, {M['finger_pF']} pF under a fingertip: a drop of {M['finger_drop_pct']}%",
         f"signal compared with a bare touch: 0.4 mm glass protector {t['protector_0.4mm_glass']}%, 1 mm glove {t['glove_1mm']}%, 2 mm glove {t['glove_2mm']}%, "
         f"1 mm glove with a 6 mm conductive patch in the tip {t['glove_1mm_conductive_tip']}%, "
         f"finger 2 mm above the glass {M['hover_2mm_pct_of_touch']}%, 10 mm above {M['hover_10mm_pct_of_touch']}%, plastic pen {M['plastic_pen_pct_of_touch']}%",
         f"screen: {nc} columns x {nr} rows = {M['crossings']} crossings, {p} mm apart; {q['touches']} random touches, noise {NOISE * 100:.0f}% of a touch",
         f"position error: nearest crossing {q['nearest_mean_mm']} mm (95%: {q['nearest_p95_mm']}), weighted average {q['centroid_mean_mm']} mm (95%: {q['centroid_p95_mm']}): "
         f"{q['times_finer']}x closer; {q['pitch_over_centroid']}x finer than the wire spacing",
         f"two fingers: column totals peak at {pcx}, row totals at {prx} -> {len(pcx) * len(prx)} possible spots, ghosts {ghosts}; every crossing read: {len(pk)} spots {pk.tolist()}",
         f"field lines drawn (17 seeds): untouched {M['field_line_ends']['untouched']}, touched {M['field_line_ends']['touched']}"]
    (EV / "run.log").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    if "--time" in sys.argv:
        import time
        a = time.time()
        print(field(), field(finger=(0, 0, 0)), field(rtol=1e-8), field(finger=(0, 0, 0), rtol=1e-8), time.time() - a)
    else:
        main()
