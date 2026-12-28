"""
Real, reproducible local demo of the general pattern this video teaches:
TRAINING-SERVING SKEW -- the same feature, computed independently once in a
TRAINING pipeline (batch/offline) and once in a SERVING pipeline (online),
quietly stops producing the same value, with no error -- because nothing
enforces that the two implementations agree.

This is a GENERALIZED, minimal illustration of the general mechanism named
in Google's Rules of Machine Learning ("Rule #37: Measure Training/Serving
Skew") and TensorFlow Data Validation's "feature skew" category ("Engineered
data differs between training and serving [because] feature engineering code
differs between training and serving, producing different engineered data.")
-- see FACTCHECK.md / SOURCES.md for the full citation trail. This script
does NOT import or run any mycroft code and does NOT touch the real
`mycroft_intelligence` database; mycroft is read-only reference for the
separate real-world note (J1) described in FACTCHECK.md #3/#5. This script
instead builds its own small, from-scratch, deterministic toy dataset and its
own small feature-computation functions, written for teaching clarity.

THE SHAPE:
  A single feature -- "recency_score" (how recently a customer last ordered,
  used by a downstream model as one of its inputs) -- is SUPPOSED to mean
  exactly the same thing wherever it is computed: once in the TRAINING
  pipeline (a batch job computing features for historical labeled examples)
  and once in the SERVING pipeline (an online feature service computing the
  same feature at prediction time, in a separate codebase, often a different
  language/runtime). For customers who HAVE order history, both
  implementations agree -- the ordinary case, which is exactly why this kind
  of duplication can look fine for a long time. The divergence is a NULL-
  HANDLING difference (one of the most common real-world causes of feature
  skew): what each implementation fills in when a customer has NO prior
  orders at all.

PART 1 -- TWO INDEPENDENT IMPLEMENTATIONS OF THE SAME FEATURE (the failure
mode):
  train_recency_score(customer)   -- the TRAINING pipeline's own, independent
                                      implementation. For a no-history
                                      customer, fills the missing value with
                                      the sentinel 999 ("treat as maximally
                                      stale / cold-start the model should be
                                      cautious on") -- the convention the
                                      training pipeline's author chose.
  serving_recency_score(customer) -- the SERVING pipeline's own, SEPARATE
                                      implementation (written later, by a
                                      different engineer, in the online
                                      feature service, with no reference back
                                      to the training pipeline's convention).
                                      For a no-history customer, fills the
                                      missing value with 0 ("zero days since
                                      last order" -- i.e. ordered TODAY,
                                      the opposite meaning).
  Nothing in either function's definition, or anywhere else in this script,
  ties these two implementations together -- there is no shared constant, no
  shared null-handling policy, no cross-check. This script measures how many
  toy customers get a DIFFERENT recency_score at training time than they
  would at serving time, for the exact same underlying order history.

PART 2 -- ONE SHARED FEATURE-COMPUTATION FUNCTION (the fix, the shape of what
a feature store / shared feature library buys you):
  compute_recency_score(customer)  -- ONE function, defined exactly once,
                                      encoding one explicit, documented
                                      null-handling policy (NO_HISTORY_SENTINEL
                                      = 999).
  train_recency_score_fixed(customer)   = compute_recency_score(customer)
  serving_recency_score_fixed(customer) = compute_recency_score(customer)
  Both pipelines call the SAME function object. There is no second copy of
  the null-handling policy left anywhere to forget to update -- a future
  change to the convention is structurally incapable of updating only one of
  the two pipelines, because there is only one feature definition for both
  to share. This is, in miniature, what a feature store's "define a feature
  transformation once, then calculate and serve its values consistently"
  promise (Databricks, see SOURCES.md) actually buys a real system.

Run with:  python3 -I training_serving_skew_demo.py
Captured real output of this exact run: demo_output.txt (same directory).
No numbers below are hypothetical or hand-written -- every number printed
comes from this exact script actually executing against its own toy
dataset.
"""

from dataclasses import dataclass, field
from datetime import date, timedelta


# ---------------------------------------------------------------------------
# Toy order history. Each customer has a (possibly empty) list of order
# dates. "today" is fixed (not wall-clock) so this demo is fully
# deterministic and reproducible on any machine, any day.
# ---------------------------------------------------------------------------

TODAY = date(2026, 12, 15)

NO_HISTORY_SENTINEL = 999   # the TRAINING pipeline's chosen convention for
                            # "this customer has never ordered" -- maximally
                            # stale, so a downstream model treats them
                            # cautiously (cold-start handling).


@dataclass
class Customer:
    id: str
    order_dates: list = field(default_factory=list)   # list[date], empty = no history


# 14 ordinary customers: every one of them HAS at least one real order in
# history, so both implementations below compute the identical
# days-since-last-order number for every one of them -- the duplication
# looks completely fine on this slice.
ORDINARY_CUSTOMERS = [
    Customer("c01", [date(2026, 11, 20)]),
    Customer("c02", [date(2026, 10, 1), date(2026, 12, 2)]),
    Customer("c03", [date(2026, 12, 14)]),
    Customer("c04", [date(2026, 9, 5), date(2026, 11, 30)]),
    Customer("c05", [date(2026, 12, 10)]),
    Customer("c06", [date(2026, 8, 1), date(2026, 12, 1)]),
    Customer("c07", [date(2026, 12, 13)]),
    Customer("c08", [date(2026, 11, 1)]),
    Customer("c09", [date(2026, 12, 5)]),
    Customer("c10", [date(2026, 7, 4), date(2026, 11, 15)]),
    Customer("c11", [date(2026, 12, 9)]),
    Customer("c12", [date(2026, 10, 20)]),
    Customer("c13", [date(2026, 12, 1)]),
    Customer("c14", [date(2026, 11, 28)]),
]

# 6 constructed edge-case customers: NO order history at all (a brand-new
# signup, or a customer whose historical orders fall outside this toy
# dataset's window) -- exactly the condition where each implementation's
# own, independently-chosen null-handling convention takes over, and the
# two conventions disagree by construction.
EDGE_CASE_CUSTOMERS = [
    Customer("e01", []),
    Customer("e02", []),
    Customer("e03", []),
    Customer("e04", []),
    Customer("e05", []),
    Customer("e06", []),
]

ALL_CUSTOMERS = ORDINARY_CUSTOMERS + EDGE_CASE_CUSTOMERS


# ---------------------------------------------------------------------------
# PART 1 -- two independent implementations of the SAME feature
# ("recency_score": days since this customer's last order, as of TODAY).
# ---------------------------------------------------------------------------

def train_recency_score(customer: Customer) -> int:
    """The TRAINING pipeline's own, independent implementation -- a batch
    job over historical order data. No-history convention: NO_HISTORY_SENTINEL
    (999), chosen by whoever wrote the training feature code."""
    if not customer.order_dates:
        return NO_HISTORY_SENTINEL
    most_recent = max(customer.order_dates)
    return (TODAY - most_recent).days


def serving_recency_score(customer: Customer) -> int:
    """The SERVING pipeline's own, SEPARATE implementation -- an online
    feature service, written later by a different engineer, with no
    reference back to the training pipeline's null-handling convention.
    No-history convention: 0 (read naively as 'days since last order = 0',
    i.e. a customer who just ordered -- the opposite signal from 999)."""
    if not customer.order_dates:
        return 0
    most_recent = max(customer.order_dates)
    return (TODAY - most_recent).days


# ---------------------------------------------------------------------------
# PART 2 -- the fix: one shared feature-computation function, both pipelines
# call it. There is only one place the null-handling convention is written.
# ---------------------------------------------------------------------------

def compute_recency_score(customer: Customer) -> int:
    """THE single source of truth for 'recency_score' -- defined exactly
    once. Encodes ONE explicit, documented null-handling policy."""
    if not customer.order_dates:
        return NO_HISTORY_SENTINEL
    most_recent = max(customer.order_dates)
    return (TODAY - most_recent).days


def train_recency_score_fixed(customer: Customer) -> int:
    return compute_recency_score(customer)


def serving_recency_score_fixed(customer: Customer) -> int:
    return compute_recency_score(customer)


def run():
    print("Real local demo -- training_serving_skew_demo.py")
    print(f"Total toy customers: {len(ALL_CUSTOMERS)} "
          f"({len(ORDINARY_CUSTOMERS)} ordinary + {len(EDGE_CASE_CUSTOMERS)} constructed edge-case, no order history)")
    print()
    print("=" * 86)
    print("  PART 1 -- TWO INDEPENDENT IMPLEMENTATIONS OF ONE FEATURE ('recency_score')")
    print("=" * 86)
    print(f"{'id':4} {'train_recency_score':>20} {'serving_recency_score':>22} {'MATCH?':>8}  orders")
    print("-" * 100)
    rows = []
    for cust in ALL_CUSTOMERS:
        t = train_recency_score(cust)
        s = serving_recency_score(cust)
        match = (t == s)
        rows.append({"id": cust.id, "train": t, "serve": s, "match": match, "n_orders": len(cust.order_dates)})
        print(f"{cust.id:4} {t:>20} {s:>22} {str(match):>8}  {len(cust.order_dates)} order(s)")

    mismatches = [r for r in rows if not r["match"]]
    matches = [r for r in rows if r["match"]]

    print()
    print(f"Customers where train_recency_score != serving_recency_score (SKEW): {len(mismatches)}")
    for r in mismatches:
        print(f"  - [{r['id']}] train={r['train']} (no history -> sentinel) "
              f"serve={r['serve']} (no history -> 0) -- DIFFERENT FEATURE VALUE, SAME CUSTOMER")
    print(f"Customers where both implementations agree: {len(matches)}")

    assert len(mismatches) == len(EDGE_CASE_CUSTOMERS), (
        "expected every constructed no-history edge-case customer to show skew"
    )
    for r in ORDINARY_CUSTOMERS:
        matched = next(x for x in rows if x["id"] == r.id)
        assert matched["match"], f"expected ordinary customer {r.id} to show feature agreement"
    print(f"\nOn the {len(ORDINARY_CUSTOMERS)} ordinary customers (real order history), the two "
          f"independent implementations agree 100% of the time -- which is exactly why this kind of "
          f"duplication can ship and look fine for a long time. The skew only shows up on the "
          f"{len(EDGE_CASE_CUSTOMERS)} no-history edge-case customers, and nothing anywhere raises an "
          f"error when it does: {len(mismatches)} of {len(EDGE_CASE_CUSTOMERS)} edge-case customers get "
          f"a DIFFERENT value for the exact same feature, the exact same customer, depending only on "
          f"whether the value was computed by the training pipeline or the serving pipeline -- a "
          f"999-point swing in a feature a downstream model was trained to treat as 0-to-~180.")

    print()
    print("=" * 86)
    print("  PART 2 -- ONE SHARED FEATURE DEFINITION: BOTH PIPELINES CALL compute_recency_score()")
    print("=" * 86)
    rows_fixed = []
    for cust in ALL_CUSTOMERS:
        t = train_recency_score_fixed(cust)
        s = serving_recency_score_fixed(cust)
        rows_fixed.append({"id": cust.id, "train_fixed": t, "serve_fixed": s})
    mismatches_fixed = [r for r in rows_fixed if r["train_fixed"] != r["serve_fixed"]]
    print("train_recency_score_fixed() and serving_recency_score_fixed() both call "
          "compute_recency_score() directly -- there is exactly one function body defining the "
          "feature (including its null-handling policy), not two independent implementations that "
          "happen to currently agree.")
    print(f"Customers with a train/serve mismatch, under the fixed, shared implementation: "
          f"{len(mismatches_fixed)} / {len(ALL_CUSTOMERS)}")

    assert len(mismatches_fixed) == 0, "expected zero skew once both pipelines share one feature function"
    for rf in rows_fixed:
        assert rf["train_fixed"] == rf["serve_fixed"], (
            f"expected {rf['id']} to show feature-value equality once both call compute_recency_score()"
        )
    print("\nAll assertions passed: Part 1's two independent implementations skew on exactly the "
          "no-history edge cases that matter (0 errors raised, 0 warnings -- the model simply trains "
          "on one value and serves on another); Part 2's single shared feature function cannot skew "
          "at all, because there is no second copy of the null-handling policy left to fall out of "
          "sync -- both pipelines are, by construction, computing the same feature twice, not two "
          "features that happen to agree today.")


if __name__ == "__main__":
    run()
