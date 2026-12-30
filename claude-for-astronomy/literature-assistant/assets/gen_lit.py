"""gen_lit.py -- the self-check and the plates for Ep. 23.

Run:  python -I assets/gen_lit.py

TEN claims are ASSERTED. If any one fails, NOTHING is written: a plate that
disagrees with the narration is worse than no plate at all.

Plates carry IMAGERY ONLY -- no text, no ticks, no legend. Every label on
screen is placed by scenes.py OUTSIDE the plate, because a plate reaches
Manim as an ImageMobject and GATE B is nearly blind to its interior.

COLOUR MAP -- fixed across all five plates, never flipped:
    terracotta  THE CHOICE THAT GOES WRONG -- the summary's k = 1, the
                un-indexed case, the optimum you are being steered away from
    ink         what you read, and the search that is working
    ghost/faint scaffolding only -- axes, rails, the weaker curve's guide
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import litsearch as L  # noqa: E402

OUT = os.path.join(HERE, "plots")

CREAM = (242, 240, 233)
INK = (61, 57, 41)
SOFT = (110, 106, 87)
GHOST = (185, 180, 160)
FAINT = (214, 210, 196)
ACC = (217, 119, 87)

SS = 3

# Filled by the plates, consumed by scenes.py so a mark placed OUTSIDE a
# plate still lands on the right feature inside it.
MIN_BIG_XY = None     # cost.png, left panel: the optimum for the big question
MIN_SMALL_XY = None   # cost.png, right panel: and for the small one
WEAK_MIN_XY = None    # weak.png: the shallow optimum that survives
PANEL_CX = None       # cost.png: the two panels' CENTRES, for captions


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


def axes(dr, L_, R_, T_, B_, rows=4, cols=4):
    for i in range(rows + 1):
        y = B_ - (B_ - T_) * i / float(rows)
        line(dr, [(L_ - 8, y), (R_, y)], FAINT, 1)
    for i in range(cols + 1):
        x = L_ + (R_ - L_) * i / float(cols)
        line(dr, [(x, T_), (x, B_ + 8)], FAINT, 1)
    line(dr, [(L_, T_ - 6), (L_, B_)], GHOST, 2)
    line(dr, [(L_, B_), (R_, B_)], GHOST, 2)


# ---------------------------------------------------------------------------
#  The ten claims
# ---------------------------------------------------------------------------
def selfcheck():
    rep = []

    # C1 -- the literature outruns anybody.
    d = L.doubling_years()
    assert 19.5 < d < 20.5, d
    rep.append("C1  at %.1f%% a year the astronomy literature doubles every "
               "%.1f years" % (100 * L.GROWTH, d))

    # C2 -- and the fraction one person reads is not a shortfall, it is a
    #       rounding error.
    tot = L.papers_over(L.CAREER_Y)
    frac = L.read_fraction()
    assert 1.25e6 < tot < 1.35e6, tot
    assert frac < 0.003, frac
    rep.append("C2  a %d-year career publishes %s papers; one person reads "
               "%s of them -- %.3f%%"
               % (L.CAREER_Y, f"{tot:,.0f}", f"{L.READ_PER_YEAR*L.CAREER_Y:,}",
                  100 * frac))

    # C3 -- the retriever, as one number.
    r20 = L.recall(20, L.G_GOOD)
    assert 0.95 < r20 < 0.97, r20
    rep.append("C3  a decent retriever (g = %.2f) has the paper inside its "
               "top 20 about %.0f%% of the time" % (L.G_GOOD, 100 * r20))

    # C4 -- THE DECISION. Same tool, same retriever, two questions.
    kb = L.best_k(L.G_GOOD, L.D_BIG_H)
    ks = L.best_k(L.G_GOOD, L.D_SMALL_H)
    assert kb == 40 and ks == 2, (kb, ks)
    rep.append("C4  same retriever: read %d results when a miss costs a "
               "person-year, %d when it costs an afternoon -- %dx"
               % (kb, ks, kb // ks))

    # C5 -- and the scan agrees with the algebra, so the shape is not an
    #       artifact of the search.
    for g, d in ((L.G_GOOD, L.D_BIG_H), (L.G_GOOD, L.D_SMALL_H),
                 (L.G_WEAK, L.D_BIG_H)):
        assert abs(L.closed_form_k(g, d) - L.best_k(g, d)) <= 1.0
    rep.append("C5  the scanned optimum matches the derivative's "
               "k* = ln(c / -D ln(1-g)) / ln(1-g) to within one result")

    # C6 -- what the right k is worth.
    cb = L.cost(kb, L.G_GOOD, L.D_BIG_H)
    assert 22.0 < cb < 24.0, cb
    rep.append("C6  reading %d costs %.1f expected hours on the big "
               "question" % (kb, cb))

    # C7 -- THE FALSIFICATION'S SETUP. A summary is k = 1, chosen for you.
    c1 = L.cost(1, L.G_GOOD, L.D_BIG_H)
    assert 1700.0 < c1 < 1701.0, c1
    assert c1 / cb > 70.0, c1 / cb
    rep.append("C7  one answer instead of a list is k = 1: %s expected hours "
               "-- %.0f times the cost of reading %d"
               % (f"{c1:,.1f}", c1 / cb, kb))

    # C8 -- but on the small question the summary is FINE, and saying so is
    #       what keeps C7 honest rather than a scare.
    cs1, csk = L.cost(1, L.G_GOOD, L.D_SMALL_H), L.cost(ks, L.G_GOOD,
                                                        L.D_SMALL_H)
    assert abs(cs1 - csk) < 0.05, (cs1, csk)
    rep.append("C8  on the small question k = 1 costs %.2f h against the "
               "optimum's %.2f h -- the summary is the right call there"
               % (cs1, csk))

    # C9 -- a weak retriever does not change the decision, it raises the bill.
    kw = L.best_k(L.G_WEAK, L.D_BIG_H)
    cw = L.cost(kw, L.G_WEAK, L.D_BIG_H)
    assert kw > 200 and cw / cb > 5.0, (kw, cw)
    rep.append("C9  at g = %.2f the optimum is %d results and %.0f hours -- "
               "%.1f times the bill for the same answer"
               % (L.G_WEAK, kw, cw, cw / cb))

    # C10 -- and when the paper is not in the index at all, the curve loses
    #        its minimum entirely. This is beat B09.
    kn = L.best_k(L.G_NONE, L.D_BIG_H)
    assert kn == 0, kn
    c0, c50 = L.cost(0, L.G_NONE, L.D_BIG_H), L.cost(50, L.G_NONE, L.D_BIG_H)
    assert c50 > c0, (c0, c50)
    rep.append("C10 if it is not in the index, C(k) only rises: the best k "
               "is %d, and %d results cost %.0f hours more than none"
               % (kn, 50, c50 - c0))

    return rep


# ---------------------------------------------------------------------------
#  Plates
# ---------------------------------------------------------------------------
def plate_growth(w=1880, h=900):
    """WHAT IS PUBLISHED AGAINST WHAT ONE PERSON READS, cumulative, over a
    career. LINEAR, and that is the whole plate: the read line is not a bit
    lower, it is indistinguishable from the axis. A log axis would make 3,000
    look like a respectable fraction of 1.3 million, which is the opposite of
    the beat."""
    im, dr = canvas(w, h)
    Lx, R_, T_, B_ = w * 0.07, w * 0.96, h * 0.10, h * 0.86
    axes(dr, Lx, R_, T_, B_)
    yrs = np.linspace(0, L.CAREER_Y, 400)
    ymax = L.papers_over(L.CAREER_Y) * 1.04

    def px(t):
        return Lx + (R_ - Lx) * t / L.CAREER_Y

    def py(v):
        return B_ - (B_ - T_) * v / ymax

    pub = [(px(t), py(L.papers_over(t))) for t in yrs]
    line(dr, pub, INK, 4)
    read = [(px(t), py(L.READ_PER_YEAR * t)) for t in yrs]
    line(dr, read, ACC, 4)
    # the gap, drawn as the thing it is
    for t in np.linspace(2, L.CAREER_Y, 11):
        dashed(dr, px(t), py(L.READ_PER_YEAR * t), px(t),
               py(L.papers_over(t)), FAINT, 1, 9, 9)
    return finish(im, "growth.png", w, h)


def plate_recall(w=1880, h=880):
    """P(the paper is in the first k results), for a decent retriever and a
    poor one. The decent curve is ink; the poor one is ghost, because it is
    the thing the next-but-one beat takes away."""
    im, dr = canvas(w, h)
    Lx, R_, T_, B_ = w * 0.07, w * 0.96, h * 0.10, h * 0.86
    axes(dr, Lx, R_, T_, B_, rows=4, cols=6)
    kmax = 60.0

    def px(k):
        return Lx + (R_ - Lx) * k / kmax

    def py(r):
        return B_ - (B_ - T_) * r

    ks = np.linspace(0, kmax, 400)
    line(dr, [(px(k), py(L.recall(k, L.G_WEAK))) for k in ks], GHOST, 4)
    line(dr, [(px(k), py(L.recall(k, L.G_GOOD))) for k in ks], INK, 4)
    kb = L.best_k(L.G_GOOD, L.D_BIG_H)
    dashed(dr, px(kb), py(L.recall(kb, L.G_GOOD)), px(kb), B_, ACC, 2, 11, 9)
    dot(dr, px(kb), py(L.recall(kb, L.G_GOOD)), 6.0, ACC)
    return finish(im, "recall.png", w, h)


def _cost_panel(dr, g, d_h, kmax, Lx, R_, T_, B_, ymax=None, mark=True):
    """One C(k) curve, with the y-window chosen so the MINIMUM is visible.

    THE DEFAULT WINDOW HIDES THE POINT OF THE PANEL. Scaled to its own
    maximum, the big question's curve is a cliff from 2,000 hours and the
    whole neighbourhood of the optimum lies flattened along the axis -- the
    beat says "there is a best k" over a picture in which every k from 20 to
    120 looks identical. An explicit window shows the bowl; the cliff is
    STOPPED where it leaves the top rather than clamped along it, so nothing
    is drawn at a value it does not have.
    """
    ks = np.linspace(0, kmax, 800)
    vals = [L.cost(k, g, d_h) for k in ks]
    if ymax is None:
        ymax = max(vals) * 1.06

    def px(k):
        return Lx + (R_ - Lx) * k / kmax

    def py(v):
        return B_ - (B_ - T_) * v / ymax

    axes(dr, Lx, R_, T_, B_, rows=4, cols=4)
    seg = []
    for k, v in zip(ks, vals):
        if v <= ymax:
            seg.append((px(k), py(v)))
        elif seg:
            line(dr, seg, INK, 4)
            seg = []
    line(dr, seg, INK, 4)
    kb = L.best_k(g, d_h)
    if mark:
        dashed(dr, px(kb), py(L.cost(kb, g, d_h)), px(kb), B_, ACC, 2, 11, 9)
        dot(dr, px(kb), py(L.cost(kb, g, d_h)), 6.5, ACC)
    return px(kb), py(L.cost(kb, g, d_h))


def plate_cost(w=1880, h=820):
    """TWO PANELS, TWO Y SCALES, ONE SHAPE. The left is the question whose
    miss costs a person-year; the right is the one whose miss costs an
    afternoon.

    THE SCALES ARE DELIBERATELY NOT SHARED. On a shared axis the right panel
    is a flat line on the floor and its minimum -- the entire point of the
    panel -- is invisible. What the beat compares is WHERE the minimum sits
    along k, not how tall the curves are, and the labels outside the plate
    say so."""
    global MIN_BIG_XY, MIN_SMALL_XY, PANEL_CX
    im, dr = canvas(w, h)
    gap = w * 0.07
    pw = (w - gap * 3.0) / 2.0
    T_, B_ = h * 0.10, h * 0.84
    x1, y1 = _cost_panel(dr, L.G_GOOD, L.D_BIG_H, 120.0,
                         gap, gap + pw, T_, B_, ymax=150.0)
    x2, y2 = _cost_panel(dr, L.G_GOOD, L.D_SMALL_H, 12.0,
                         gap * 2 + pw, gap * 2 + pw * 2, T_, B_)
    MIN_BIG_XY = ((x1 / w) - 0.5, 0.5 - (y1 / h))
    MIN_SMALL_XY = ((x2 / w) - 0.5, 0.5 - (y2 / h))
    # The panel CENTRES, which is where a caption below the plate belongs --
    # not the minima, which sit at different places inside each panel.
    PANEL_CX = (((gap + pw / 2.0) / w) - 0.5,
                ((gap * 2 + pw * 1.5) / w) - 0.5,
                0.5 - (B_ / h))
    return finish(im, "cost.png", w, h)


def plate_summary(w=1880, h=760):
    """WHAT THE SUMMARY COSTS. Two bars, linear: k = 1 against the optimum,
    on the question where a miss is a person-year. The accented bar is the
    convenient one."""
    im, dr = canvas(w, h)
    kb = L.best_k(L.G_GOOD, L.D_BIG_H)
    vals = [L.cost(1, L.G_GOOD, L.D_BIG_H), L.cost(kb, L.G_GOOD, L.D_BIG_H)]
    cols = [ACC, INK]
    Lx, R_, T_, B_ = w * 0.05, w * 0.955, h * 0.16, h * 0.84
    vmax = max(vals) * 1.06
    for i in range(0, 5):
        x = Lx + (R_ - Lx) * i / 4.0
        line(dr, [(x, T_ - 10), (x, B_ + 10)], FAINT, 1)
    pitch = (B_ - T_) / 2.0
    for i, (v, c) in enumerate(zip(vals, cols)):
        y0 = T_ + i * pitch + pitch * 0.20
        y1 = T_ + i * pitch + pitch * 0.72
        bar(dr, Lx, y0, Lx + (R_ - Lx) * v / vmax, y1, c)
    line(dr, [(Lx, B_ + 10), (R_, B_ + 10)], GHOST, 2)
    return finish(im, "summary.png", w, h)


def plate_weak(w=1880, h=860):
    """WHERE THE WHOLE ARGUMENT STOPS WORKING. C(k) for a poor retriever
    still has a minimum, far to the right and expensive. C(k) when the paper
    is not indexed at all has none: it only rises, so the best k is zero.

    BOTH ON ONE AXIS, because here the heights ARE the comparison."""
    global WEAK_MIN_XY
    im, dr = canvas(w, h)
    Lx, R_, T_, B_ = w * 0.07, w * 0.96, h * 0.10, h * 0.84
    kmax = 400.0
    ks = np.linspace(0, kmax, 600)
    weak = [L.cost(k, L.G_WEAK, L.D_BIG_H) for k in ks]
    none = [L.cost(k, L.G_NONE, L.D_BIG_H) for k in ks]
    ymax = max(max(weak), max(none)) * 1.06

    def px(k):
        return Lx + (R_ - Lx) * k / kmax

    def py(v):
        return B_ - (B_ - T_) * v / ymax

    axes(dr, Lx, R_, T_, B_)
    line(dr, [(px(k), py(v)) for k, v in zip(ks, weak)], INK, 4)
    line(dr, [(px(k), py(v)) for k, v in zip(ks, none)], ACC, 4)
    kw = L.best_k(L.G_WEAK, L.D_BIG_H)
    xw, yw = px(kw), py(L.cost(kw, L.G_WEAK, L.D_BIG_H))
    dashed(dr, xw, yw, xw, B_, SOFT, 2, 11, 9)
    dot(dr, xw, yw, 6.0, INK)
    WEAK_MIN_XY = ((xw / w) - 0.5, 0.5 - (yw / h))
    return finish(im, "weak.png", w, h)


if __name__ == "__main__":
    for r in selfcheck():
        print(r)
    print()
    for fn in (plate_growth, plate_recall, plate_cost, plate_summary,
               plate_weak):
        p = fn()
        with Image.open(p) as q:
            print("wrote %-14s %dx%d" % (os.path.basename(p), q.width,
                                         q.height))
    print()
    print("MIN_BIG_DX,   MIN_BIG_DY   = %.4f, %.4f" % MIN_BIG_XY)
    print("MIN_SMALL_DX, MIN_SMALL_DY = %.4f, %.4f" % MIN_SMALL_XY)
    print("WEAK_MIN_DX,  WEAK_MIN_DY  = %.4f, %.4f" % WEAK_MIN_XY)
    print("PANEL_CX                   = %.4f, %.4f   (panel floor dy %.4f)"
          % PANEL_CX)
