"""
Real, reproducible local demo of the general pattern this video teaches:
"the same business rule, needed in two places in a system, encoded as TWO
INDEPENDENT COPIES of the same condition -- rather than one shared
definition -- creates a SYNCHRONIZATION HAZARD: nothing forces the two
copies to stay equal, so the first time either one changes without the
other, they silently diverge."

This is a GENERALIZED, minimal illustration of the same general shape as a
real, already-fixed bug found today in a reference project's alert pipeline
(I1, mycroft/scripts/regulatory-intel/I1-VERIFICATION.md -- see FACTCHECK.md
/ BEAT-SHEET.md for the honest real-world tie-in). This script does NOT
import or run any mycroft code and does NOT touch the real
`mycroft_intelligence` database; mycroft is read-only reference for this
build. Instead it builds its own small, from-scratch, deterministic toy
dataset and its own small "gate" functions written for teaching clarity.

THE SHAPE (mirrors I1 exactly, genericized):
  A single business rule -- "is this item alert-worthy?" -- used to decide
  TWO different things: (a) what gets raised as an alert, and (b) what gets
  a safety double-check before it's trusted. Both decisions are SUPPOSED to
  mean exactly the same thing. The rule itself changed once, from an old
  numeric definition (urgency_score > 6) to a new categorical one
  (impact_level in {Critical, High}) -- a one-time business decision, not
  part of the bug.

PART 1 -- DUPLICATED, UNSYNCHRONIZED COPIES (the failure mode):
  alert_gate(item)         -- decides what raises an alert. Encodes the
                              CURRENT rule (impact_level in {Critical,High}).
  review_gate_stale(item)  -- decides what gets the safety double-check.
                              Meant to encode the EXACT SAME rule, as its OWN
                              separate copy -- but that copy was never
                              updated, so it still checks the OLD rule
                              (urgency_score > 6).
  Nothing in either function's definition, or anywhere else in this script,
  ties these two copies together -- there is no shared constant, no shared
  predicate, no cross-check. This script measures how many toy items now
  pass alert_gate() but fail review_gate_stale() -- items that would alert
  with ZERO chance of ever reaching the safety check, exactly I1's
  documented failure mode.

PART 2 -- SINGLE SOURCE OF TRUTH (the fix):
  is_alert_worthy(item)    -- ONE shared predicate, defined exactly once,
                              encoding the CURRENT rule.
  alert_gate_fixed(item)   = is_alert_worthy(item)
  review_gate_fixed(item)  = is_alert_worthy(item)
  Both gates call the SAME function object. There is no second copy of the
  condition left anywhere to forget to update -- a future change to the rule
  is structurally incapable of updating only one of the two gates, because
  there is only one gate definition for both to share.

Run with:  python3 -I duplicated_gates_demo.py
Captured real output of this exact run: demo_output.txt (same directory).
No numbers below are hypothetical or hand-written -- every number printed
comes from this exact script actually executing against its own toy
dataset.
"""

from dataclasses import dataclass


# ---------------------------------------------------------------------------
# The two independent signals the rule is built from -- same general shape
# as I1's real root cause (a narrow numeric scorer, a broader categorical
# classifier), kept here as two small, auditable rule-based functions rather
# than a trained model, for a fully reproducible, dependency-free demo.
# ---------------------------------------------------------------------------

# The NARROW list -- what the OLD numeric urgency_score definition keyed off.
NARROW_KEYWORDS = {"fraud": 4, "manipulation": 4, "charged": 3, "lawsuit": 2}

# The BROAD list -- what the NEW categorical impact_level definition keys
# off. A superset of concerning terms, including several terms
# NARROW_KEYWORDS never scores on at all (e.g. "ponzi", "insider trading").
BROAD_KEYWORDS = {
    "fraud": 3, "manipulation": 3, "charged": 2, "lawsuit": 1,
    "ponzi": 3, "insider trading": 3, "scheme": 2, "embezzlement": 2,
}


def urgency_score(text: str) -> int:
    """Numeric signal, 0-10. Baseline 5, bumped by NARROW_KEYWORDS hits,
    capped at 10. Backs the OLD rule definition (urgency_score > 6)."""
    score = 5
    lowered = text.lower()
    for kw, bump in NARROW_KEYWORDS.items():
        if kw in lowered:
            score += bump
    return min(score, 10)


def impact_level(text: str) -> str:
    """Categorical signal. Independent keyword weighting over
    BROAD_KEYWORDS -- a different, wider list than urgency_score's. Backs
    the NEW (current) rule definition (impact_level in {Critical, High})."""
    lowered = text.lower()
    weight = sum(w for kw, w in BROAD_KEYWORDS.items() if kw in lowered)
    if weight >= 5:
        return "Critical"
    if weight >= 3:
        return "High"
    if weight >= 1:
        return "Medium"
    return "Low"


# ---------------------------------------------------------------------------
# PART 1 -- two gates that are SUPPOSED to encode the same rule ("is this
# alert-worthy?"), as two independent, hand-written copies of the condition.
# ---------------------------------------------------------------------------

GATE_THRESHOLD = 6          # the OLD rule's numeric threshold
ALERT_LEVELS = {"Critical", "High"}   # the NEW rule's categorical set


def alert_gate(item_text: str) -> bool:
    """What gets raised as an alert. Encodes the CURRENT business rule."""
    return impact_level(item_text) in ALERT_LEVELS


def review_gate_stale(item_text: str) -> bool:
    """What gets a safety double-check before being trusted. Meant to
    encode the EXACT SAME rule as alert_gate() -- but as its own separate
    literal copy, which was never updated when the rule changed. Still
    checks the OLD definition."""
    return urgency_score(item_text) > GATE_THRESHOLD


# ---------------------------------------------------------------------------
# PART 2 -- the fix: one shared predicate, both gates call it. There is only
# one place the rule is written down.
# ---------------------------------------------------------------------------

def is_alert_worthy(item_text: str) -> bool:
    """THE single source of truth for 'is this item alert-worthy?' --
    defined exactly once. Encodes the CURRENT business rule."""
    return impact_level(item_text) in ALERT_LEVELS


def alert_gate_fixed(item_text: str) -> bool:
    return is_alert_worthy(item_text)


def review_gate_fixed(item_text: str) -> bool:
    return is_alert_worthy(item_text)


# ---------------------------------------------------------------------------
# Toy dataset: 20 items -- 14 ordinary items where the rule is unambiguous
# either way, plus 6 constructed edge-case items designed to trip
# BROAD_KEYWORDS (so impact_level reads Critical/High, so alert_gate says
# YES) without tripping NARROW_KEYWORDS past the old threshold (so
# urgency_score stays at baseline, so review_gate_stale says NO) -- the
# exact shape of I1's 12 real rows.
# ---------------------------------------------------------------------------

@dataclass
class Item:
    id: str
    text: str


ORDINARY_ITEMS = [
    Item("o01", "Routine quarterly filing update, no action required."),
    Item("o02", "CFTC margin rule update affecting clearing members."),
    Item("o03", "Standard advisory bulletin on reporting deadlines."),
    Item("o04", "Broker charged with fraud and manipulation in a lawsuit."),
    Item("o05", "Minor compliance reminder, administrative notice only."),
    Item("o06", "FINRA routine exam notice, no violations found."),
    Item("o07", "Company charged with fraud; lawsuit filed in federal court."),
    Item("o08", "Scheduled maintenance notice for filing portal."),
    Item("o09", "Advisor charged with manipulation and fraud, lawsuit pending."),
    Item("o10", "Public comment period opened on a proposed technical rule."),
    Item("o11", "Routine license renewal notice, no issues identified."),
    Item("o12", "Firm charged with fraud; manipulation lawsuit also filed."),
    Item("o13", "Non-substantive correction to a previously filed notice."),
    Item("o14", "Standard annual disclosure reminder, no deficiencies."),
]

# Constructed to trip BROAD_KEYWORDS (Critical/High) while NOT tripping
# NARROW_KEYWORDS past the old gate's threshold -- exactly I1's documented
# gap ("12 items now pass the updated alert gate but fail the stale review
# gate").
EDGE_CASE_ITEMS = [
    Item("e01", "Regulator charges 21 individuals in a wide-reaching insider trading scheme."),
    Item("e02", "Investment advisor indicted in a multi-million dollar Ponzi scheme."),
    Item("e03", "Firm accused of embezzlement in an elaborate Ponzi scheme."),
    Item("e04", "Unregistered advisor implicated in an insider trading and Ponzi scheme."),
    Item("e05", "Executives indicted for embezzlement and an insider trading scheme."),
    Item("e06", "Advisor indicted: Ponzi scheme and insider trading scheme alleged."),
]

ALL_ITEMS = ORDINARY_ITEMS + EDGE_CASE_ITEMS


def run():
    print("Real local demo -- duplicated_gates_demo.py")
    print(f"Total toy items: {len(ALL_ITEMS)} ({len(ORDINARY_ITEMS)} ordinary + {len(EDGE_CASE_ITEMS)} constructed edge-case)")
    print()
    print("=" * 78)
    print("  PART 1 -- TWO INDEPENDENT COPIES OF 'IS THIS ALERT-WORTHY?'")
    print("=" * 78)
    print(f"{'id':4} {'score':>5} {'level':>9} {'alert_gate':>11} {'review_gate_stale':>18}  text")
    print("-" * 100)
    rows = []
    for item in ALL_ITEMS:
        score = urgency_score(item.text)
        level = impact_level(item.text)
        a = alert_gate(item.text)
        r = review_gate_stale(item.text)
        rows.append({"id": item.id, "text": item.text, "score": score, "level": level,
                      "alert": a, "review_stale": r})
        print(f"{item.id:4} {score:>5} {level:>9} {str(a):>11} {str(r):>18}  {item.text[:48]}")

    gap = [r for r in rows if r["alert"] and not r["review_stale"]]
    both_pass = [r for r in rows if r["alert"] and r["review_stale"]]
    neither = [r for r in rows if not r["alert"] and not r["review_stale"]]
    reviewed_but_not_alerted = [r for r in rows if r["review_stale"] and not r["alert"]]

    print()
    print(f"Items that ALERT but are NEVER REVIEWED (alert_gate=YES, review_gate_stale=NO): {len(gap)}")
    for r in gap:
        print(f"  - [{r['id']}] score={r['score']} (review_gate_stale: NO) level={r['level']} (alert_gate: YES) -- {r['text']}")
    print(f"Items where both gates agree YES: {len(both_pass)}")
    print(f"Items where both gates agree NO: {len(neither)}")
    print(f"Items reviewed but never alerted (review_gate_stale=YES, alert_gate=NO): {len(reviewed_but_not_alerted)}")

    assert len(gap) == len(EDGE_CASE_ITEMS), (
        "expected every constructed edge-case item to fall in the "
        "alerts-but-never-reviewed gap"
    )
    assert len(reviewed_but_not_alerted) == 0, (
        "expected no items to be reviewed without also alerting in this toy set"
    )
    for r in ORDINARY_ITEMS:
        matched = next(x for x in rows if x["id"] == r.id)
        assert matched["alert"] == matched["review_stale"], (
            f"expected ordinary item {r.id} to show gate agreement"
        )
    print(f"\nOn the {len(ORDINARY_ITEMS)} ordinary items, the two gates agree 100% of the time -- "
          f"which is exactly why the duplication looked fine for as long as it did. The drift "
          f"only shows up on the {len(EDGE_CASE_ITEMS)} edge-case items, and nothing anywhere "
          f"raises an error when it does: {len(gap)} of {len(EDGE_CASE_ITEMS)} edge-case items "
          f"pass the alert gate with ZERO chance of ever reaching the review gate.")

    print()
    print("=" * 78)
    print("  PART 2 -- SINGLE SOURCE OF TRUTH: ONE SHARED PREDICATE, BOTH GATES CALL IT")
    print("=" * 78)
    rows_fixed = []
    for item in ALL_ITEMS:
        a = alert_gate_fixed(item.text)
        r = review_gate_fixed(item.text)
        rows_fixed.append({"id": item.id, "alert_fixed": a, "review_fixed": r})
    gap_fixed = [r for r in rows_fixed if r["alert_fixed"] and not r["review_fixed"]]
    print("alert_gate_fixed() and review_gate_fixed() both call is_alert_worthy() directly -- "
          "there is exactly one function body defining the rule, not two literals that happen "
          "to currently agree.")
    print(f"Items that alert but are never reviewed, under the fixed gates: {len(gap_fixed)} / {len(ALL_ITEMS)}")

    assert len(gap_fixed) == 0, "expected zero drift once both gates share one predicate"
    for rf in rows_fixed:
        assert rf["alert_fixed"] == rf["review_fixed"], (
            f"expected {rf['id']} to show gate equality once both call is_alert_worthy()"
        )
    print("\nAll assertions passed: Part 1's duplicated copies drift on exactly the edge cases "
          "that matter (0 errors raised); Part 2's single shared predicate cannot drift at all, "
          "because there is no second copy of the condition left to fall out of sync -- both "
          "gates are, by construction, the same question asked twice, not two questions that "
          "happen to agree today.")


if __name__ == "__main__":
    run()
