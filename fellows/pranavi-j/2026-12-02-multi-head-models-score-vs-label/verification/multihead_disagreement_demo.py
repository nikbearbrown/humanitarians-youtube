"""
Real, reproducible local demo of the general pattern this video teaches:
"two independently-computed signals over the same input, correlated in
design/training data but never mathematically constrained to agree, WILL
diverge on some inputs."

This is a GENERALIZED, minimal illustration of the same general shape as a
real, already-fixed bug found this week in a reference project's alert
pipeline (H1,
mycroft/scripts/regulatory-intel/H1-VERIFICATION.md -- see FACTCHECK.md /
BEAT-SHEET.md for the honest real-world tie-in). This script does NOT import
or run any mycroft code and does NOT touch the real `mycroft_intelligence`
database; mycroft is read-only reference for this build. Instead it builds
its own small, from-scratch, deterministic toy dataset and two small,
independent scoring functions written for teaching clarity:

  urgency_score(item)   -- a numeric "regression-head"-style signal, built
                           from one keyword list (NARROW_KEYWORDS) plus a
                           length-based signal, 0-10.
  impact_level(item)    -- a categorical "classification-head"-style signal,
                           built from a DIFFERENT, broader keyword list
                           (BROAD_KEYWORDS) -- Low / Medium / High / Critical.

Both signals are computed independently from the same input text. On most
items in this toy dataset the two agree (high score <-> Critical/High label,
low score <-> Low/Medium label) because the keyword lists overlap heavily --
exactly the "usually correlated" property the video's premise describes nad
exactly why this failure mode is easy to miss: on the overlap, nothing looks
wrong. Nothing in either function's definition, or in any downstream
decision rule, MATHEMATICALLY constrains them to agree -- there is no shared
loss term, no joint calibration, no cross-check. This script constructs a
small set of EDGE-CASE items specifically designed to trip the broader
keyword list (and so the categorical label) without tripping the narrower
one (and so the numeric score) -- mirroring H1's own documented failure mode
exactly: rare-but-severe items that one keyword list catches and the other
doesn't -- and measures how often a numeric-only gate (score > 6, the exact
threshold H1's real alert gate used) would have silently dropped an item the
categorical label calls Critical or High.

Run with:  python3 -I multihead_disagreement_demo.py
Captured real output of this exact run: demo_output.txt (same directory).
No numbers below are hypothetical or hand-written -- every number printed
comes from this exact script actually executing against its own toy
dataset.
"""

from dataclasses import dataclass


# ---------------------------------------------------------------------------
# The two independent signals. Different keyword lists, different logic --
# exactly the "different training objectives / different feature subsets"
# shape the video's premise describes, kept here as two small, auditable
# rule-based functions rather than a trained model, for a fully reproducible,
# dependency-free demo.
# ---------------------------------------------------------------------------

# The NARROW list -- what the numeric urgency_score head keys off. Deliberately
# a strict subset of BROAD_KEYWORDS below (mirrors H1's own documented root
# cause: "a broader fraud-keyword list ... than the narrower list that bumps
# urgency_score").
NARROW_KEYWORDS = {"fraud": 4, "manipulation": 4, "charged": 3, "lawsuit": 2}

# The BROAD list -- what the categorical impact_level head keys off. A
# superset of concerning terms, including several NARROW_KEYWORDS never
# scores on at all (e.g. "ponzi", "insider trading", "scheme").
BROAD_KEYWORDS = {
    "fraud": 3, "manipulation": 3, "charged": 2, "lawsuit": 1,
    "ponzi": 3, "insider trading": 3, "scheme": 2, "scorches": 2,
}


def urgency_score(text: str) -> int:
    """Numeric 'regression-head'-style signal, 0-10. Baseline 5, bumped by
    NARROW_KEYWORDS hits, capped at 10."""
    score = 5
    lowered = text.lower()
    for kw, bump in NARROW_KEYWORDS.items():
        if kw in lowered:
            score += bump
    return min(score, 10)


def impact_level(text: str) -> str:
    """Categorical 'classification-head'-style signal. Independent keyword
    weighting over BROAD_KEYWORDS -- a different, wider list than
    urgency_score's."""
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
# The gate under test: H1's own real gate shape -- "alert only if
# urgency_score > 6" -- checked against a toy dataset of 20 items: 14 ordinary
# items where the two signals usually agree, plus 6 constructed edge-case
# items designed to trip BROAD_KEYWORDS without tripping NARROW_KEYWORDS (the
# exact shape of H1's 6 real Critical-impact, baseline-score items).
# ---------------------------------------------------------------------------

@dataclass
class Item:
    id: str
    text: str


ORDINARY_ITEMS = [
    Item("o01", "Routine quarterly filing update, no action required."),
    Item("o02", "CFTC margin rule update affecting clearing members."),
    Item("o03", "Standard advisory bulletin on reporting deadlines."),
    Item("o04", "SEC charged a broker with fraud and manipulation in a lawsuit."),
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
# NARROW_KEYWORDS past the score > 6 gate -- exactly H1's documented failure
# mode ("Critical item never alerts ... reached via ... the gate checking the
# wrong field entirely").
EDGE_CASE_ITEMS = [
    Item("e01", "SEC charges 21 individuals in a wide-reaching insider trading scheme."),
    Item("e02", "Investment advisor indicted in a multi-million dollar Ponzi scheme."),
    Item("e03", "SEC scorches advisers for allegedly misleading elderly clients in a scheme."),
    Item("e04", "Unregistered advisor implicated in an insider trading and Ponzi scheme."),
    Item("e05", "Regulators scorches a firm over an alleged insider trading scheme."),
    Item("e06", "Advisor indicted: Ponzi scheme and insider trading scheme alleged."),
]

ALL_ITEMS = ORDINARY_ITEMS + EDGE_CASE_ITEMS

GATE_THRESHOLD = 6  # H1's real gate: urgency_score > 6
ALERT_LEVELS = {"Critical", "High"}


def run():
    rows = []
    for item in ALL_ITEMS:
        score = urgency_score(item.text)
        level = impact_level(item.text)
        old_gate_passes = score > GATE_THRESHOLD
        new_gate_passes = level in ALERT_LEVELS
        rows.append({
            "id": item.id,
            "text": item.text,
            "score": score,
            "level": level,
            "old_gate_passes": old_gate_passes,
            "new_gate_passes": new_gate_passes,
        })

    newly_included = [r for r in rows if r["new_gate_passes"] and not r["old_gate_passes"]]
    newly_excluded = [r for r in rows if r["old_gate_passes"] and not r["new_gate_passes"]]
    agree = [r for r in rows if r["old_gate_passes"] == r["new_gate_passes"]]

    print("Real local demo -- multihead_disagreement_demo.py")
    print(f"Total toy items: {len(rows)} ({len(ORDINARY_ITEMS)} ordinary + {len(EDGE_CASE_ITEMS)} constructed edge-case)")
    print()
    print(f"{'id':4} {'score':>5} {'level':>9} {'old_gate(>6)':>13} {'new_gate(Crit/High)':>20}  text")
    print("-" * 100)
    for r in rows:
        print(f"{r['id']:4} {r['score']:>5} {r['level']:>9} {str(r['old_gate_passes']):>13} "
              f"{str(r['new_gate_passes']):>20}  {r['text'][:52]}")

    print()
    print("=" * 70)
    print("  SUMMARY")
    print("=" * 70)
    print(f"Items where old gate (urgency_score > {GATE_THRESHOLD}) and new gate "
          f"(impact_level in Critical/High) AGREE: {len(agree)} / {len(rows)}")
    print(f"Items where the signals DISAGREE (old gate says no, new gate says yes -- "
          f"'newly included'): {len(newly_included)}")
    for r in newly_included:
        print(f"  - [{r['id']}] score={r['score']} (gate: NO) level={r['level']} (gate: YES) -- {r['text']}")
    print(f"Items where old gate said yes but new gate says no ('newly excluded'): {len(newly_excluded)}")

    agreement_rate = len(agree) / len(rows)
    print()
    print(f"Agreement rate across the whole toy set: {agreement_rate:.0%} "
          f"({len(agree)}/{len(rows)}) -- the two signals are 'usually correlated.'")
    print(f"But on the {len(EDGE_CASE_ITEMS)} constructed edge-case items (same two independent "
          f"functions, no special-casing), {len(newly_included)} of {len(EDGE_CASE_ITEMS)} are "
          f"scored Critical/High by impact_level while staying at or under the numeric gate's "
          f"threshold -- a numeric-only gate would have silently dropped every one of them, with "
          f"zero error raised.")

    assert len(newly_included) == len(EDGE_CASE_ITEMS), (
        "expected every constructed edge-case item to trip the categorical gate "
        "while missing the numeric gate"
    )
    assert len(newly_excluded) == 0, "expected a strict widening, not a tradeoff (matches H1)"
    for r in ORDINARY_ITEMS:
        matched = next(x for x in rows if x["id"] == r.id)
        assert matched["old_gate_passes"] == matched["new_gate_passes"], (
            f"expected ordinary item {r.id} to show signal agreement"
        )
    print("\nAll assertions passed: the two signals agree on every ordinary item, and diverge on "
          "every constructed edge-case item -- divergence only shows up on the edge cases that "
          "matter most, exactly as the premise describes.")


if __name__ == "__main__":
    run()
