"""gen_telemetry.py -- the self-check and the plates for Ep. 21.

Run:  python -I assets/gen_telemetry.py          (a few seconds)

NINE claims are ASSERTED. If any one fails, NOTHING is written. A plate that
disagrees with the narration is worse than no plate at all.

Plates carry IMAGERY ONLY. No text, no tick labels, no legend, no axis
numbers: every label on screen is placed by scenes.py OUTSIDE the plate,
because a plate arrives in Manim as an ImageMobject and the layout gate is
nearly blind to its interior.

COLOUR MAP -- fixed across every plate, never flipped:
    terracotta  THE ONE CHANNEL THAT IS ACTUALLY FAILING, and the rule that
                catches it well
    ink         the other 2,499 channels, and the rule that does not
    ghost       scaffolding only (axes, threshold bands, rails)
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import telemetry as T  # noqa: E402

OUT = os.path.join(HERE, "plots")

CREAM = (242, 240, 233)
INK = (61, 57, 41)
SOFT = (110, 106, 87)
GHOST = (185, 180, 160)
FAINT = (214, 210, 196)
ACC = (217, 119, 87)

SS = 3

# ── The two rules the episode compares. One number each, used everywhere. ────
RULE_A = dict(k=6, m=1, label="six sigma, once")
RULE_B = dict(k=3, m=5, label="three sigma, five times")
ONSET_H = 4.0
WALL_N = 96
WALL_RING = None           # filled by plate_wall(): (dx, dy, r) of plate width                # traces drawn on wall.png; the fleet is 2,500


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


def rect(dr, x0, y0, x1, y1, outline=None, fill=None, w=2):
    dr.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS],
                 outline=outline, fill=fill, width=int(w * SS))


def dot(dr, x, y, r, col, alpha=255):
    dr.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS],
               fill=col + (alpha,))


def ring(dr, x, y, r, col, w=2, alpha=255):
    dr.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS],
               outline=col + (alpha,), width=int(w * SS))


def bar(dr, x0, y0, x1, y1, col, alpha=255):
    dr.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=col + (alpha,))


# ─────────────────────────────────────────────────────────────────────────────
#  The nine claims
# ─────────────────────────────────────────────────────────────────────────────
def selfcheck(D):
    rep = []

    # C1 -- the size of the haystack, which every later number rests on.
    s = T.samples_per_day()
    assert abs(s - 21_600_000) < 1, s
    rep.append("C1  %d channels at one sample per %.0f s = %.1f million "
               "readings a day" % (T.N_CHANNELS, T.DT_S, s / 1e6))

    # C2 -- alpha(k) is the exact normal tail, checked against known values.
    for k, want in ((1.0, 0.3173105), (2.0, 0.0455003), (3.0, 0.0026998),
                    (5.0, 5.733e-7)):
        got = T.alpha(k)
        assert abs(got - want) / want < 1e-3, (k, got, want)
    rep.append("C2  alpha(k) = erfc(k/sqrt 2) matches the standard normal "
               "two-sided tail at k = 1, 2, 3 and 5")

    # C3 -- the flood. A 3-sigma alarm on this fleet is unusable.
    fp3 = T.false_alarms_per_day(3)
    assert 58_000 < fp3 < 58_600, fp3
    rep.append("C3  a plain 3-sigma alarm fires %s times a day on noise alone"
               % f"{fp3:,.0f}")

    # C4 -- and its precision, which is the number that ends the argument.
    p3 = T.precision(3)
    assert p3 < 2e-5, p3
    rep.append("C4  with one real fault a day that is a precision of %.1e "
               "-- about 1 useful alarm in %s" % (p3, f"{1/p3:,.0f}"))

    # C5 -- raising the threshold is a real but insufficient fix.
    fp5, fp6 = T.false_alarms_per_day(5), T.false_alarms_per_day(6)
    assert 12.0 < fp5 < 13.0 and 0.04 < fp6 < 0.05, (fp5, fp6)
    rep.append("C5  5 sigma still wakes you %.1f times a day; 6 sigma, once "
               "every %.0f days" % (fp5, 1.0 / fp6))

    # C6 -- asking the same question m times is an EXPONENT, not a division.
    a, b = D["fp_a"], D["fp_b"]
    assert b < a / 1000.0, (a, b)
    rep.append("C6  %s: one false alarm every %.0f days. %s: one every "
               "%.0f YEARS -- %s times fewer"
               % (RULE_A["label"], 1.0 / a, RULE_B["label"],
                  1.0 / b / 365.0, f"{a/b:,.0f}"))

    # C7 -- THE EXPERIMENT. The cheaper rule is also the FASTER one.
    da, db = D["drift_a"], D["drift_b"]
    assert db < da, (da, db)
    rep.append("C7  on the same drifting channel it also finds the fault "
               "%.0f minutes EARLIER (+%.2f h against +%.2f h after onset)"
               % ((da - db) * 60.0, db - ONSET_H, da - ONSET_H))

    # C8 -- and the falsification: what persistence actually costs.
    sa, sb = D["step_a"], D["step_b"]
    cost = (sb - sa) * 3600.0
    assert cost > 0, cost
    rep.append("C8  on a STEP fault the same rule is %.0f s LATER, because "
               "waiting for %d samples is pure delay when the fault does not "
               "grow while you wait" % (cost, RULE_B["m"]))

    # C9 -- the toy run confirms the arithmetic rather than replacing it.
    emp, theo = D["emp_rate"], T.alpha(3)
    assert abs(emp - theo) / theo < 0.12, (emp, theo)
    rep.append("C9  a %s-sample noise run crosses 3 sigma at a rate of %.3e "
               "against the predicted %.3e -- within %.0f%%"
               % (f"{D['emp_n']:,}", emp, theo, 100 * abs(emp - theo) / theo))
    return rep


def compute():
    t, x = T.drift_channel(seed=2101)
    t2, x2 = T.step_channel(seed=2103)
    A, B = RULE_A, RULE_B
    rng = np.random.default_rng(7)
    n = 4_000_000
    emp = float((np.abs(rng.standard_normal(n)) >= 3.0).mean())
    return {
        "t": t, "x": x, "t2": t2, "x2": x2,
        "fp_a": T.false_alarms_per_day(A["k"], A["m"]),
        "fp_b": T.false_alarms_per_day(B["k"], B["m"]),
        "drift_a": T.first_detection_h(t, x, A["k"], A["m"], after_h=ONSET_H),
        "drift_b": T.first_detection_h(t, x, B["k"], B["m"], after_h=ONSET_H),
        "step_a": T.first_detection_h(t2, x2, A["k"], A["m"], after_h=ONSET_H),
        "step_b": T.first_detection_h(t2, x2, B["k"], B["m"], after_h=ONSET_H),
        "emp_rate": emp, "emp_n": n,
    }


# ═════════════════════════════════════════════════════════════════════════════
#  P1  wall.png -- 96 traces, one of them dying
# ═════════════════════════════════════════════════════════════════════════════
def plate_wall(D):
    W, H = 1880, 820
    im, dr = canvas(W, H)
    cols, rows = 8, 12
    pad, gap = 24, 6
    cw = (W - 2 * pad - (cols - 1) * gap) / cols
    ch = (H - 2 * pad - (rows - 1) * gap) / rows
    noise = T.quiet_channels(WALL_N, seed=2102)
    # THE FAULTY CHANNEL IS NOT IN A CORNER AND NOT IN THE MIDDLE. Either
    # reads as a designed position; the beat's claim is that you cannot find
    # it by looking, so it sits at an unremarkable index.
    bad_idx = 53
    for i in range(WALL_N):
        r, c = divmod(i, cols)
        x0 = pad + c * (cw + gap)
        y0 = pad + r * (ch + gap)
        # EVERY TRACE IS INK, INCLUDING THE FAULTY ONE. The first version
        # drew the failing channel in terracotta, which made the beat's
        # whole claim -- "you cannot find it by looking" -- false on its own
        # plate: the eye goes straight to the one coloured line. The reveal
        # belongs to the NEXT beat, which zooms into this channel. scenes.py
        # rings the cell at WALL_RING_DX/DY once the narration has asked.
        if i == bad_idx:
            series, col, wdt = D["x"], INK, 1.1
        else:
            series, col, wdt = noise[i], INK, 1.1
        step = max(1, len(series) // int(cw))
        s = series[::step][:int(cw)]
        mid = y0 + ch / 2.0
        sc = (ch / 2.0 - 1.5) / 7.0          # +-7 sigma spans the cell
        pts = [(x0 + j, mid - float(v) * sc) for j, v in enumerate(s)]
        line(dr, pts, col, wdt, alpha=235)
    # Where scenes.py must put the ring, as a fraction of the plate's size,
    # measured from its CENTRE. Derived from the grid above, never eyeballed.
    r, c = divmod(bad_idx, cols)
    cx = pad + c * (cw + gap) + cw / 2.0
    cy = pad + r * (ch + gap) + ch / 2.0
    global WALL_RING
    WALL_RING = (cx / W - 0.5, 0.5 - cy / H, (cw * 0.62) / W)
    return finish(im, "wall.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P2  drift.png -- that one channel, and the two thresholds
# ═════════════════════════════════════════════════════════════════════════════
def plate_drift(D):
    # ylim 8, not 9, and a shorter canvas: the fault drifts UPWARD only, so
    # at +-9 sigma the bottom fifth of the plate held nothing at all and the
    # scaling-to-fit then shrank the part that matters. The band stays
    # symmetric because the test is two-sided.
    W, H = 1880, 640
    im, dr = canvas(W, H)
    L, R_, Tp, B = 90, 1830, 46, 594
    t, x = D["t"], D["x"]
    tmax = float(t[-1])
    ylim = 8.0

    def px(h):
        return L + (R_ - L) * h / tmax

    def py(v):
        return (Tp + B) / 2.0 - (B - Tp) / 2.0 * v / ylim

    for s in (3, 6):
        for sgn in (1, -1):
            y = py(sgn * s)
            for seg in range(L, R_, 30):
                line(dr, [(seg, y), (min(seg + 15, R_), y)],
                     GHOST if s == 3 else SOFT, 1.8 if s == 3 else 2.2)
    line(dr, [(L, py(0)), (R_, py(0))], FAINT, 1.6)
    line(dr, [(L, Tp), (L, B)], GHOST, 2.2)

    step = max(1, len(t) // 1700)
    pts = [(px(float(t[i])), py(float(x[i]))) for i in range(0, len(t), step)]
    line(dr, pts, INK, 1.6, alpha=200)
    on = px(ONSET_H)
    for seg in range(Tp, B, 26):
        line(dr, [(on, seg), (on, min(seg + 13, B))], ACC, 2.4)

    for hval, col in ((D["drift_b"], ACC), (D["drift_a"], INK)):
        xx = px(hval)
        dot(dr, xx, py(float(x[min(int(hval * 3600 / T.DT_S), len(x) - 1)])),
            9, col)
        ring(dr, xx, py(float(x[min(int(hval * 3600 / T.DT_S), len(x) - 1)])),
             17, col, 3)
    return finish(im, "drift.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P3  flood.png -- false alarms a day against the threshold
# ═════════════════════════════════════════════════════════════════════════════
def plate_flood(D):
    W, H = 1880, 760
    im, dr = canvas(W, H)
    L, R_, Tp, B = 150, 1810, 50, 690
    # RANGE CHOSEN SO THE WHOLE CURVE FITS. At k = 7 the rate is 5e-5/day,
    # which fell off the bottom of an earlier [-2, 6] axis and took the
    # 6-sigma drop line with it. Ten decades, and the curve is STOPPED
    # rather than clamped where it would leave -- a clamped curve draws a
    # flat run along the edge, which on a log plot reads as "it levels off".
    kmin, kmax = 2.0, 6.6
    lo, hi = -4.0, 6.0                       # log10 alarms per day

    def px(k):
        return L + (R_ - L) * (k - kmin) / (kmax - kmin)

    def py(v):
        return B - (B - Tp) * (v - lo) / (hi - lo)

    # DECADE RAILS, VISIBLE. Without them a falling line on a log axis reads
    # as a gentle slope and "sixty thousand to one in twenty days" reads as
    # "a bit fewer". Ep. 18 paid for this on pile.png and Ep. 20 again.
    for d in range(int(lo), int(hi) + 1):
        y = py(d)
        major = (d % 2 == 0)
        line(dr, [(L, y), (R_, y)], GHOST if major else FAINT,
             2.4 if major else 1.4)
    line(dr, [(L, Tp), (L, B), (R_, B)], GHOST, 2.4)

    pts = []
    for i in range(401):
        k = kmin + (kmax - kmin) * i / 400.0
        v = T.false_alarms_per_day(k)
        if v <= 0 or math.log10(v) < lo:
            continue
        pts.append((px(k), py(math.log10(v))))
    line(dr, pts, INK, 4.4)

    for k, col in ((3.0, INK), (5.0, INK), (6.0, ACC)):
        v = math.log10(T.false_alarms_per_day(k))
        dot(dr, px(k), py(v), 10, col)
        ring(dr, px(k), py(v), 18, col, 3)
        for seg in range(int(py(v)), B, 24):
            line(dr, [(px(k), seg), (px(k), min(seg + 12, B))], col, 2.0)
    return finish(im, "flood.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P4  persist.png -- the same threshold, asked m times
# ═════════════════════════════════════════════════════════════════════════════
def plate_persist(D):
    W, H = 1880, 760
    im, dr = canvas(W, H)
    L, R_, Tp, B = 120, 1820, 56, 680
    lo, hi = -6.0, 5.0

    def py(v):
        return B - (B - Tp) * (v - lo) / (hi - lo)

    for d in range(int(lo), int(hi) + 1):
        y = py(d)
        line(dr, [(L, y), (R_, y)], FAINT if d % 2 else GHOST,
             1.6 if d % 2 else 2.2)
    line(dr, [(L, Tp), (L, B), (R_, B)], GHOST, 2.4)

    # EVEN PITCH ACROSS THE FULL WIDTH. The first spacing left a quarter of
    # the plate empty on the right, which inside a Manim figure band shrinks
    # the whole plate to fit a margin that carries nothing.
    ms = [1, 2, 3, 4, 5]
    pitch = (R_ - L) / len(ms)
    for i, m in enumerate(ms):
        v = math.log10(T.false_alarms_per_day(3, m))
        x0 = L + i * pitch + 0.11 * pitch
        col = ACC if m == RULE_B["m"] else INK
        bar(dr, x0, py(v), x0 + 0.78 * pitch, B, col)
    return finish(im, "persist.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
#  P5  latency.png -- what persistence costs, and when that matters
# ═════════════════════════════════════════════════════════════════════════════
def plate_latency(D):
    W, H = 1880, 700
    im, dr = canvas(W, H)
    pad, gap = 70, 110
    pw = (W - 2 * pad - gap) / 2.0
    top, bot = 60, 640

    def panel(x0, series_t, series_x, ta, tb, span_h, title_mark):
        # SHOW THE QUIET PERIOD BEFORE THE FAULT. Windowed from the onset
        # exactly, the step panel opened with the trace already displaced and
        # the jump -- the whole reason that panel exists -- happened off the
        # left edge. Three tenths of each panel is now pre-fault.
        pre = 0.30 * span_h
        tmax = span_h + pre
        ylim = 9.0

        def px(h):
            return x0 + pw * (h - (ONSET_H - pre)) / tmax

        def py(v):
            return (top + bot) / 2.0 - (bot - top) / 2.0 * v / ylim

        rect(dr, x0, top, x0 + pw, bot, outline=GHOST, w=2)
        for s in (3, 6):
            for sgn in (1, -1):
                y = py(sgn * s)
                for seg in range(int(x0), int(x0 + pw), 26):
                    line(dr, [(seg, y), (min(seg + 13, x0 + pw), y)],
                         GHOST if s == 3 else SOFT, 1.6)
        n0 = max(0, int((ONSET_H - pre) * 3600 / T.DT_S))
        n1 = int((ONSET_H - pre + tmax) * 3600 / T.DT_S)
        n1 = min(n1, len(series_t) - 1)
        step = max(1, (n1 - n0) // 900)
        pts = [(px(float(series_t[i])), py(float(series_x[i])))
               for i in range(n0, n1, step)]
        line(dr, pts, INK, 1.8, alpha=205)
        ox = px(ONSET_H)
        for seg in range(top, bot, 24):
            line(dr, [(ox, seg), (ox, min(seg + 12, bot))], SOFT, 2.2)
        for hv, col in ((tb, ACC), (ta, INK)):
            if hv is None:
                continue
            xx = min(max(px(hv), x0 + 3), x0 + pw - 3)
            line(dr, [(xx, top + 10), (xx, bot - 10)], col, 3.4)
            dot(dr, xx, top + 26, 11, col)

    panel(pad, D["t"], D["x"], D["drift_a"], D["drift_b"], 7.0, "drift")
    panel(pad + pw + gap, D["t2"], D["x2"], D["step_a"], D["step_b"],
          0.06, "step")
    rect(dr, pad + pw + gap / 2 - 1, top, pad + pw + gap / 2 + 1, bot,
         fill=FAINT, w=0)
    return finish(im, "latency.png", W, H)


# ═════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    D = compute()
    for lineout in selfcheck(D):
        print("  " + lineout)
    print()
    for fn in (plate_wall, plate_drift, plate_flood, plate_persist,
               plate_latency):
        p = fn(D)
        print("  wrote %-16s %s" % (os.path.relpath(p, HERE),
                                    Image.open(p).size))
    print("\n  wall.png ring (dx, dy, r as fractions of plate WIDTH/HEIGHT):")
    print("    WALL_RING_DX, WALL_RING_DY, WALL_RING_R = %.4f, %.4f, %.4f"
          % WALL_RING)
