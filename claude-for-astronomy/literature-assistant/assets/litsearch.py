"""litsearch.py -- the arithmetic of searching a literature you cannot read.

EXECUTABLE EVIDENCE (docs/EXECUTABLE-EVIDENCE.md). Every number this episode
says out loud is produced here and asserted in gen_lit.py.

THE EPISODE IS ONE DECISION, REPEATED WITH DIFFERENT STAKES:

    how many search results do I actually read?

Call that k. Reading one more result costs c hours. Stopping too early risks
MISSING a paper that already answers the question, which costs D hours -- and
D is not a property of the literature, it is a property of what you were
going to do next.

    C(k) = P(miss after k results) * D  +  k * c

THE RETRIEVER IS ONE PARAMETER. Model the rank of the paper you need as
geometric: each successive result is the right one with probability g, so

    P(found by k) = 1 - (1-g)^k          P(miss) = (1-g)^k

g is the whole quality of the search. g = 1/N is ranking at random over a
corpus of N. This is a STATED MODEL, not a measurement, and the film says so:
what it buys is that k* can be solved in closed form and the SHAPE of the
answer -- that k* moves with D and collapses with g -- does not depend on the
particular curve.
"""
import math

# ---- the literature ---------------------------------------------------------
PAPERS_PER_YEAR_NOW = 25_000   # refereed astronomy papers in a recent year
GROWTH = 0.035                 # compound annual growth in that rate
CAREER_Y = 30
READ_PER_YEAR = 100            # papers a working scientist reads properly

# ---- the search -------------------------------------------------------------
G_GOOD = 0.15      # a decent semantic retriever
G_WEAK = 0.02      # a keyword search on the wrong vocabulary
G_NONE = 0.0       # the paper is not in the index at all
COST_PER_RESULT_H = 0.5        # hours to read one result properly enough

# ---- two questions, same tool ----------------------------------------------
D_BIG_H = 2000.0   # "has anyone done this?" -- a person-year of duplicated work
D_SMALL_H = 4.0    # "what is the current best value?" -- half a day


def papers_in_year(t):
    return PAPERS_PER_YEAR_NOW * (1.0 + GROWTH) ** t


def papers_over(years):
    """Total published across a career, compounding."""
    r = 1.0 + GROWTH
    return PAPERS_PER_YEAR_NOW * (r ** years - 1.0) / (r - 1.0)


def doubling_years():
    return math.log(2.0) / math.log(1.0 + GROWTH)


def read_fraction(years=CAREER_Y):
    return (READ_PER_YEAR * years) / papers_over(years)


def recall(k, g):
    """P(the paper you need is inside the first k results)."""
    if g <= 0.0:
        return 0.0
    return 1.0 - (1.0 - g) ** k


def cost(k, g, d_h, c_h=COST_PER_RESULT_H):
    return (1.0 - recall(k, g)) * d_h + k * c_h


def best_k(g, d_h, c_h=COST_PER_RESULT_H, kmax=5000):
    """The k that minimises C(k).

    SOLVED BY SEARCH, NOT BY THE CLOSED FORM, and deliberately. The
    derivative gives k* = ln(c / (-D ln(1-g))) / ln(1-g), which is right for
    g > 0 and undefined at g = 0 -- exactly the case beat B09 is about. A
    scan over integers returns 0 there, which is the true answer: when the
    paper is not in the index, every result you read is pure cost.
    """
    ks = range(0, kmax + 1)
    return min(ks, key=lambda k: cost(k, g, d_h, c_h))


def closed_form_k(g, d_h, c_h=COST_PER_RESULT_H):
    """The continuous optimum, for checking best_k() against algebra."""
    if g <= 0.0:
        return 0.0
    lg = math.log(1.0 - g)
    return math.log(c_h / (-d_h * lg)) / lg


if __name__ == "__main__":
    print("literature doubles every %.1f years" % doubling_years())
    print("a %d-year career publishes %s papers; one person reads %s -- %.3f%%"
          % (CAREER_Y, f"{papers_over(CAREER_Y):,.0f}",
             f"{READ_PER_YEAR * CAREER_Y:,}", 100 * read_fraction()))
    print()
    print("  g      D (h)    k*    recall@k*   C(k*) h    C(1) h")
    for g in (G_GOOD, G_WEAK, G_NONE):
        for d in (D_BIG_H, D_SMALL_H):
            k = best_k(g, d)
            print("  %.2f  %7.0f  %4d     %6.3f   %8.1f  %8.1f"
                  % (g, d, k, recall(k, g), cost(k, g, d), cost(1, g, d)))
    print()
    print("closed form vs scan, g=0.15: %.2f vs %d  |  D small: %.2f vs %d"
          % (closed_form_k(G_GOOD, D_BIG_H), best_k(G_GOOD, D_BIG_H),
             closed_form_k(G_GOOD, D_SMALL_H), best_k(G_GOOD, D_SMALL_H)))
