#!/usr/bin/env python3
"""query_spread_evidence.py — one table, one question, five defensible answers.

Numpy only. No pandas, no database, no downloads. Seed 20261225.

The question every one of these queries is answering:

    "How many orders did we ship in November?"

Five analysts write five queries. None of them is wrong. None of them is
careless. Every one is the query you would write if you had been told a
slightly different, equally reasonable thing about the data. They return
five different numbers.

This is NOT the 2026-09-18 freshness argument (`dae-the-numbers-arent-final-yet`),
which was about a metric being revised over time. Nothing here is revised and
nothing arrives late. The table is frozen. The disagreement is entirely in
how five people read the same frozen rows.

The five readings, and the single decision each one turns on:

  Q1  calendar      — November by UTC, or by the shipper's local clock?
  Q2  grain         — one row per order, or one row per order line?
  Q3  null rule     — is an order with no recorded status shipped or not?
  Q4  filter timing — filter in the JOIN, or in the WHERE after a LEFT JOIN?
  Q5  duplicates    — the source replays rows; count them or dedupe them?
"""
from __future__ import annotations
import json
import numpy as np

SEED = 20261225
N_ORDERS = 120_000
DAY = 86_400
NOV_START_UTC = 0                      # t=0 is 1 Nov 00:00 UTC
NOV_END_UTC = 30 * DAY                 # 30 days


def build_table(rng):
    """A frozen orders table. Nothing in here changes after this function."""
    # shipped_at spread across late Oct to early Dec so the boundaries matter
    shipped_at = rng.integers(-2 * DAY, 32 * DAY, size=N_ORDERS)

    # each order ships from a warehouse with a UTC offset in hours
    offsets_h = np.array([-8, -5, 0, 1, 5, 8, 9])
    weights = np.array([0.22, 0.26, 0.14, 0.12, 0.13, 0.08, 0.05])
    tz_offset = rng.choice(offsets_h, size=N_ORDERS, p=weights) * 3600

    # line items per order: most are 1, a long tail is more
    lines = rng.choice([1, 2, 3, 4, 5], size=N_ORDERS,
                       p=[0.58, 0.22, 0.11, 0.06, 0.03])

    # status: shipped / cancelled / NULL (never written by the shipping job)
    status = rng.choice([0, 1, 2], size=N_ORDERS, p=[0.86, 0.06, 0.08])
    #            0 = 'shipped'   1 = 'cancelled'   2 = NULL

    # the ingest replays a slice of rows: those appear twice in the raw table
    dup = rng.random(N_ORDERS) < 0.021

    return {"shipped_at": shipped_at, "tz_offset": tz_offset, "lines": lines,
            "status": status, "dup": dup}


def main() -> None:
    rng = np.random.default_rng(SEED)
    t = build_table(rng)
    shipped_at, tz, lines, status, dup = (
        t["shipped_at"], t["tz_offset"], t["lines"], t["status"], t["dup"])

    # row multiplicity in the RAW table (replayed rows appear twice)
    mult = np.where(dup, 2, 1)

    in_nov_utc = (shipped_at >= NOV_START_UTC) & (shipped_at < NOV_END_UTC)
    local = shipped_at + tz
    in_nov_local = (local >= NOV_START_UTC) & (local < NOV_END_UTC)

    not_cancelled = status != 1
    is_shipped = status == 0            # NULL excluded
    not_null = status != 2

    # ---- Q1. the obvious one: UTC calendar, one row per order, dedup ----
    q1 = int(np.sum(in_nov_utc & not_cancelled))

    # ---- Q2. same, but November means the shipper's local November -------
    q2 = int(np.sum(in_nov_local & not_cancelled))

    # ---- Q3. joined to order_lines, so one row per LINE ------------------
    q3 = int(np.sum(lines[in_nov_utc & not_cancelled]))

    # ---- Q4. LEFT JOIN status, then WHERE status = 'shipped' -------------
    #       the WHERE silently drops the NULL-status rows
    q4 = int(np.sum(in_nov_utc & is_shipped))

    # ---- Q5. straight off the raw feed, replays and all ------------------
    q5 = int(np.sum(mult[in_nov_utc & not_cancelled]))

    answers = [
        {"id": "Q1", "label": "UTC calendar, orders",
         "decision": "November by UTC", "value": q1},
        {"id": "Q2", "label": "Local calendar, orders",
         "decision": "November where the warehouse is", "value": q2},
        {"id": "Q3", "label": "Joined to order lines",
         "decision": "one row per line, not per order", "value": q3},
        {"id": "Q4", "label": "status = 'shipped'",
         "decision": "a NULL status is not a shipment", "value": q4},
        {"id": "Q5", "label": "Raw feed, not deduped",
         "decision": "count the rows the source sent", "value": q5},
    ]
    vals = [a["value"] for a in answers]

    out = {
        "seed": SEED, "n_orders": N_ORDERS,
        "answers": answers,
        "lowest": min(vals), "highest": max(vals),
        "spread_abs": max(vals) - min(vals),
        "spread_pct_of_lowest": (max(vals) - min(vals)) / min(vals) * 100.0,
        "median": int(np.median(vals)),
    }

    # ---- how much each single decision is worth, holding the rest ------
    base = q1
    out["cost_of_each_decision"] = [
        {"decision": "calendar: local instead of UTC",
         "delta": q2 - base, "pct": (q2 - base) / base * 100.0},
        {"decision": "grain: lines instead of orders",
         "delta": q3 - base, "pct": (q3 - base) / base * 100.0},
        {"decision": "nulls: require status = shipped",
         "delta": q4 - base, "pct": (q4 - base) / base * 100.0},
        {"decision": "duplicates: keep the replayed rows",
         "delta": q5 - base, "pct": (q5 - base) / base * 100.0},
    ]

    # ---- the table itself, for the record -------------------------------
    out["table_facts"] = {
        "orders": N_ORDERS,
        "pct_cancelled": float((status == 1).mean() * 100),
        "pct_null_status": float((status == 2).mean() * 100),
        "pct_replayed": float(dup.mean() * 100),
        "mean_lines_per_order": float(lines.mean()),
        "pct_crossing_a_day_boundary_on_tz": float(
            (in_nov_utc != in_nov_local).mean() * 100),
    }

    with open("query_spread_results.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2)

    # ------------------------------------------------------------ report --
    print("ONE TABLE · %s orders · ONE QUESTION" % "{:,}".format(N_ORDERS))
    print('  "How many orders did we ship in November?"')
    print()
    for a in answers:
        print("  %s  %-26s %10s   (%s)" % (
            a["id"], a["label"], "{:,}".format(a["value"]), a["decision"]))
    print()
    print("  lowest  %s" % "{:,}".format(out["lowest"]))
    print("  highest %s" % "{:,}".format(out["highest"]))
    print("  spread  %s  (%.1f%% of the lowest)" % (
        "{:,}".format(out["spread_abs"]), out["spread_pct_of_lowest"]))
    print()
    print("WHAT EACH SINGLE DECISION IS WORTH, against Q1")
    for d in out["cost_of_each_decision"]:
        print("  %-42s %+9s  %+6.1f%%" % (
            d["decision"], "{:,}".format(d["delta"]), d["pct"]))
    print()
    print("THE TABLE")
    for k, v in out["table_facts"].items():
        print("  %-38s %s" % (k, round(v, 2) if isinstance(v, float) else v))


if __name__ == "__main__":
    main()
