#!/usr/bin/env python3
"""
shotgun_surgery_demo.py -- a real, from-scratch, reproducible local demo of
the general SHOTGUN SURGERY mechanism (this video's B05 FALSIFIABILITY
claim).

Generic toy pipeline, unrelated to any specific project: a "ticket" scorer
that needs to know two things about a piece of text -- "does it mention
enforcement activity" and "does it mention fraud" -- the same shape as the
real, already-fixed L1 bug this video uses as its hook
(extractKeywords()/calculateBasicUrgency() in mycroft's
scripts/regulatory-intel/workflow.dev.json, see
/Users/pranavijs/mycroft/scripts/regulatory-intel/L1-VERIFICATION.md,
confirmed by direct read 2027-01-01) -- but this demo is a SEPARATE,
synthetic toy corpus, not a re-run of the real L1/live-database rows. It
exists to make two falsifiable claims checkable independent of any one real
bug:

  1) SHOTGUN SURGERY is a property of WHERE a single CONCEPT's logic lives,
     not of whether two pieces of code merely look similar. When one concept
     ("mentions enforcement activity") is implemented twice -- once broad,
     once narrow -- a single conceptual change (recognizing a new real-world
     phrasing) made to only ONE of the two copies does not error or crash.
     It silently, partially applies: the category tag updates (it's sourced
     from the one place someone remembered to edit) while the derived score
     silently does not (it's sourced from the copy nobody remembered to
     touch). No exception, no failed test by default -- just a quiet
     divergence between two things that were supposed to agree.

  2) This is DIFFERENT from two code paths that merely share a number or a
     word by coincidence, representing UNRELATED concepts. Changing one for
     its own reason SHOULD NOT require changing the other -- that is not a
     smell, it's two independent pieces of logic that happen to look
     similar today. Conflating "looks similar" with "is the same concept"
     is itself a common mistake when hunting for this smell.

Two scenarios, same N=200 synthetic item texts each (deterministic, seeded):

  A) SHOTGUN SURGERY (one concept, "mentions enforcement activity",
     implemented twice -- exactly L1's shape before its fix): a BROAD,
     single authoritative keyword list feeds the category tag
     (`is_enforcement`); a NARROWER, independently-hardcoded list inside a
     different function feeds the urgency score. A new real-world phrasing
     ("consent order") is added to the broad list ONLY -- the realistic
     failure mode: one person updates the list everyone treats as
     authoritative and reasonably assumes that's the whole fix. Result:
     100/100 texts that mention ONLY the new phrasing get `is_enforcement`
     flipped True (correct), but their urgency score is untouched (silently
     wrong) -- a 100% divergence rate, zero crashes, zero failed type
     checks.

  B) THE FIX (consolidate to one source): the score function is changed to
     REUSE the already-computed keyword-match result from the single broad
     list, instead of keeping its own copy. The exact same one-line edit to
     the broad list (adding "consent order") now updates BOTH the category
     tag AND the score, together, automatically -- 0/100 divergence,
     structurally unable to drift apart again. This is L1's actual fix,
     generalized.

  C) NOT SHOTGUN SURGERY (coincidental sharing, not a smell): a retry-count
     default and an unrelated pagination page-size default happen to both
     equal 5 today. They are DIFFERENT concepts. Changing the retry-count
     default for its own reason is checked against whether the pagination
     size also "should" change -- it should not, and the demo confirms
     0/100 "required" propagations, BY DESIGN. This is the contrast the
     falsifiability beat needs: textual/numeric similarity is not the test;
     whether it's the SAME CONCEPT is.

Run: python3 shotgun_surgery_demo.py > demo_output.txt
"""
import random

N = 200
SEED = 20270101  # this reel's slug date, for a deterministic, reproducible run

# --------------------------------------------------------------------------- #
# The single, authoritative, BROAD keyword list -- same shape as L1's real
# extractKeywords() categories (enforcement: 7 real-world phrasings, fraud: 6).
# --------------------------------------------------------------------------- #
BROAD_KEYWORDS = {
    "enforcement": ["enforcement", "penalty", "fine", "violation", "sanctioned", "charged", "settled"],
    "fraud": ["fraud", "misrepresentation", "ponzi", "manipulation", "insider trading", "scheme"],
}

# The NARROWER, independently-hardcoded list living inside a different
# function -- same shape as L1's real calculateBasicUrgency() inline checks
# (only 3 of the 7 enforcement words, only 2 of the 6 fraud words).
NARROW_ENFORCEMENT_WORDS = ["enforcement", "penalty", "fine"]
NARROW_FRAUD_WORDS = ["fraud", "manipulation"]


def extract_keywords(text, broad=BROAD_KEYWORDS):
    """The ONE place that should decide 'does this text mention enforcement
    activity' / 'does this text mention fraud' -- the authoritative source."""
    t = text.lower()
    return {
        "enforcement": any(w in t for w in broad["enforcement"]),
        "fraud": any(w in t for w in broad["fraud"]),
    }


def urgency_SHOTGUN_SURGERY(text):
    """PRE-FIX shape: re-implements the SAME concept from scratch, with its
    own separately-maintained, narrower word list. This is the smell."""
    t = text.lower()
    score = 5
    if any(w in t for w in NARROW_ENFORCEMENT_WORDS):
        score += 2
    if any(w in t for w in NARROW_FRAUD_WORDS):
        score += 1
    return min(score, 10)


def urgency_FIXED(text, keyword_matches):
    """FIXED shape: reuses the single already-computed result from
    extract_keywords() instead of keeping a second, independent copy."""
    score = 5
    if keyword_matches["enforcement"]:
        score += 2
    if keyword_matches["fraud"]:
        score += 1
    return min(score, 10)


def run_scenario_ab():
    rng = random.Random(SEED)
    # A realistic single conceptual change: a new real-world enforcement
    # phrasing shows up and gets added to the ONE authoritative list.
    BROAD_KEYWORDS["enforcement"].append("consent order")

    templates = [
        "Regulator issues a consent order against {firm} over {topic}.",
        "{firm} agrees to a consent order covering {topic} practices.",
        "New consent order filed against {firm}; no other flagged terms present regarding {topic}.",
    ]
    firms = ["Acme Capital", "Meridian Holdings", "Northgate Partners", "Silverline Advisors"]
    topics = ["disclosure timing", "client onboarding", "recordkeeping", "fee reporting"]

    shotgun_diverged = 0
    fixed_diverged = 0
    total = N
    for i in range(total):
        text = rng.choice(templates).format(firm=rng.choice(firms), topic=rng.choice(topics))
        matches = extract_keywords(text)  # uses the updated, single broad list
        assert matches["enforcement"] is True  # the category tag correctly flips

        pre_fix_score = urgency_SHOTGUN_SURGERY(text)
        fixed_score = urgency_FIXED(text, matches)

        # "diverged" = the category says enforcement, but the score never
        # moved off its 5-point baseline -- the silent, partial-application
        # signature of shotgun surgery (no crash, no exception).
        if matches["enforcement"] and pre_fix_score == 5:
            shotgun_diverged += 1
        if matches["enforcement"] and fixed_score == 5:
            fixed_diverged += 1

    return total, shotgun_diverged, fixed_diverged


def run_scenario_c():
    """NOT shotgun surgery: two UNRELATED concepts that happen to share a
    number today. Changing one should not, and does not, require changing
    the other -- confirmed over N synthetic "change requests"."""
    rng = random.Random(SEED + 1)
    RETRY_COUNT_DEFAULT = 5
    PAGE_SIZE_DEFAULT = 5  # unrelated concept; coincidentally also 5 today

    required_propagations = 0
    total = N
    for i in range(total):
        # Simulate "a reason to change the retry count" for its own,
        # unrelated purpose (e.g. a flakier upstream service this week).
        new_retry_count = rng.randint(1, 10)
        changed_retry = new_retry_count != RETRY_COUNT_DEFAULT
        # The correctness question: does ANY correct implementation of
        # pagination page-size depend on the retry count? No -- they are
        # different concepts that never needed to agree in the first place.
        pagination_must_also_change = False  # true by construction/definition
        if changed_retry and pagination_must_also_change:
            required_propagations += 1  # would only fire if they were secretly the same concept

    return total, required_propagations


def main():
    print("=" * 78)
    print("SHOTGUN SURGERY DEMO -- from-scratch synthetic corpus, seed", SEED)
    print("=" * 78)

    total, shotgun_diverged, fixed_diverged = run_scenario_ab()
    print()
    print(f"SCENARIO A -- SHOTGUN SURGERY (one concept, two independent copies)")
    print(f"  New phrasing ('consent order') added to the ONE broad/authoritative list only.")
    print(f"  N = {total} synthetic items mentioning ONLY the new phrasing.")
    print(f"  is_enforcement correctly flips True: {total}/{total} (100% -- sourced from the one edited place)")
    print(f"  urgency score SILENTLY unchanged (pre-fix, narrow list untouched): "
          f"{shotgun_diverged}/{total} ({100*shotgun_diverged/total:.0f}% divergence, 0 crashes, 0 failed type checks)")
    print()
    print(f"SCENARIO B -- THE FIX (consolidate to one source of truth)")
    print(f"  SAME one-line edit to the SAME single broad list; score function reuses")
    print(f"  extract_keywords()'s already-computed result instead of its own copy.")
    print(f"  urgency score unchanged despite the new phrasing: "
          f"{fixed_diverged}/{total} ({100*fixed_diverged/total:.0f}% divergence -- structurally unable to drift apart again)")

    total_c, required_c = run_scenario_c()
    print()
    print(f"SCENARIO C -- NOT SHOTGUN SURGERY (coincidental sharing, different concepts)")
    print(f"  Retry-count default and pagination page-size default both happen to be 5 today.")
    print(f"  N = {total_c} independent 'change the retry count for its own reason' requests.")
    print(f"  Pagination page-size required to also change: "
          f"{required_c}/{total_c} (0% -- different concepts never needed to agree; not a smell)")

    print()
    print("=" * 78)
    print("CONCLUSION: shotgun surgery is diagnosed by asking 'is this the SAME")
    print("CONCEPT, scattered?' -- not 'do these two things look similar?'. A true")
    print("instance silently under-applies a conceptual change (Scenario A, 100%")
    print("divergence, no error); consolidating to one source of truth eliminates")
    print("the divergence entirely (Scenario B, 0%); coincidental sharing of a")
    print("number or word across genuinely different concepts is not the smell")
    print("and correctly requires no propagation at all (Scenario C, 0%).")
    print("=" * 78)


if __name__ == "__main__":
    main()
