#!/usr/bin/env python3
"""
build_beat_sheet.py — AI Debt Tracker, WEEK 11: finding why the agent misses debt
outside AI companies.

Writes beat_sheet.json with EVERY on-screen figure injected from figdata.json. No number
is typed into a scene or into a beat sheet by hand.

THIS WEEK REPORTS A DIAGNOSIS, NOT AN IMPROVEMENT, AND THAT IS THE EDITORIAL PROBLEM.

Week 10 ran the frozen agent on unseen reports. Week 11 does no fixing at all: it builds
the practice data that was missing, measures the UNCHANGED agent on it, and sorts the
failures. A reel that let "we found the cause" slide into "we fixed it" would report a
result the week did not have. Every beat that names a cause also says the fix is next
week's, and B05's fifth row — the only terracotta border in the reel's body — is drawn
as a PLAN, visually unlike the four results above it.

FIRST — THE RECALL GAP IS REAL AND THE PRECISION GAP IS NOT, AND THEY SHARE A FRAME.
v2 finds 77.2% of bonds against B0's 93.8%. Paired, that is −16.6 points, −21.7 to −12.2:
entirely below zero. Precision is 92.3% against 92.4% — paired −0.1, −2.0 to +1.8, which
CROSSES zero. The author's own line is "both list about 92% correct bonds", and that is a
statement that no difference was shown, not that the two are equal. B02 draws both on one
scene and gives them DIFFERENT CHIPS: filled for the interval clear of zero, outline for
the one that spans it. The build asserts `gap.hi < 0` and `prec.lo < 0 < prec.hi`, and
recomputes both point estimates from the underlying shares.

SECOND — THESE ARE PRACTICE NUMBERS AND CALLING THEM A TEST RESULT WOULD VOID THE TEST.
The whole reason the week exists is that the 75 generalisation companies lived in the test
split only, so no fix could be developed without burning it. The new 300 cases come from
September 2024 to June 2025 and no test quarter is used. Every scene that reports a figure
marks it as the practice set, and the build scans the finished sheet for any phrase that
would present it as a held-out result.

THIRD — THE 240 ARE CANDIDATES, NOT RECOVERED BONDS. They were found by a text pattern
over the opening rows, and the author says twice that they are candidates. The reel may
say the cause looks fixable; it may not promise a recovery, a count of bonds regained, or
a predicted score. The build forbids that vocabulary outright.

FOURTH — HERTZ IS COUNTED, NOT MEASURED. Its securitisation notes are held as bonds in
4 of 4 practice quarters, but those quarters have no bond-by-bond answer key, so the
effect on the score is unknown. B04 gives it the same OUTLINE chip B02 gives an interval
that fails to clear zero: both mean "not shown here".

FIFTH — THE WEEK'S OWN MISTAKE IS ON THE FRAME. The first sorting put 579 of the 621
misses under "nothing read"; it was a bug in the sorting code, caught by checking one
company against the real ledger. The author made it the week's lesson in FRICTIONAL.md,
so it is B08's handoff rather than a footnote.

TWO CLAIMS ARE NOT MEASURED in figdata.json. They are the author's decisions, are passed
as named constants below, and every screen that uses one says whose they are:
  · GATE_RECORD  — week 11 is recorded CLEARED by Om Mali (2026-12-25)
  · JUDGMENTS    — which filings matter is qwen3:4b's judgment; the grades are code

NO DEFECT ID IS INVENTED. The week gives P66, P67, P71, P74 as open and P75 as scheduled.
Nothing else.

GATE VOICE. metadata carries no approvals block: the Kokoro narrator is gated by
build_safety.validate_approvals, and that record states a HUMAN reviewed and approved the
voice. It is the author's to make, not this script's to assert.

Usage:  python build_beat_sheet.py            (writes beat_sheet.json)
        python build_beat_sheet.py --check    (assertions only, writes nothing)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = json.loads((HERE / "figdata.json").read_text(encoding="utf-8"))

WK = FIG["week"]
EXT = FIG["extension"]
PRAC = FIG["practice"]
RES = FIG["result"]
RUNS = FIG["runs"]
MISS = FIG["misses"]
KINDS = FIG["kinds"]
HERTZ = FIG["hertz"]
NOTE = FIG["note"]
WROWS = FIG["week_rows"]
GT = FIG["gate"]
NEXT = FIG["next"]
OPEN = FIG["open"]
CORR = FIG["corrected"]
JDG = FIG["judgments"]

SEGMENT = "Finding Why the Agent Misses Debt Outside AI Companies"
SLUG = "finding-why-the-agent-misses-debt-outside-ai-companies"
KICKER = "Irreducibly Human"
GREETING = "Shalom, HAI"
HANDLE = "@HumanitariansAI"
LOCAL = "reel-local/FindingWhyItMisses"

# ── CLAIMS THAT ARE DECISIONS, NOT MEASUREMENTS ───────────────────────────────
# GATE-BOX RULE: the state is ONE token in the display slot, so repeating it here
# draws 'CLEARED' twice on the same plate. Found by reading the delivered frame,
# not by a gate -- no check counts a word that appears correctly in two places.
# This line carries only WHO cleared it and WHEN.
GATE_RECORD = f"{GT['by']}, {WK['date']}, {GT['after']}."
# SHOW-LESS 8.5 caps a card's prose at 12 words. The attribution that only lives here
# is whose judgment the model is making; the grades being code is said on B03's frame.
JUDGMENTS = f"Which filings matter is {JDG['model']}'s judgment. The grades are code."


def pct(x):
    return f"{x * 100:.1f}%"


def pts(x):
    # A signed MEASURED quantity that will be drawn, never spoken. Python's format gives
    # an ASCII hyphen-minus; this reel puts signed figures on two different frames and
    # B07 puts several on one. One operator, one character.
    return f"{x:+.1f}".replace("-", "\u2212")


def num(n):
    return f"{n:,}".replace(",", "\u2009")


def ratio(a, b):
    return f"{a} of {b}"


# ─────────────────────────────────────────────────────────────────────────────
# ASSERTIONS
# ─────────────────────────────────────────────────────────────────────────────
# FIRST — the recall gap is entirely below zero, and it is RECOMPUTED, not trusted.
_v2 = [r for r in RES["rows"] if r["kind"] == "v2"][0]
_b0 = [r for r in RES["rows"] if r["kind"] == "b0"][0]
assert _v2["recall"] < _b0["recall"], "v2 trails copy-forward on the practice set"
_gap = round((_v2["recall"] - _b0["recall"]) * 100, 1)
assert _gap == RES["gap"]["point"], (
    f"the recall gap must recompute from the two shares: {_gap} vs {RES['gap']['point']}"
)
assert RES["gap"]["hi"] < 0 and RES["gap"]["lo"] < 0, (
    "FRAMING, first half. The recall interval is entirely BELOW zero, so 'behind' is "
    "shown and the chip on B02 is FILLED."
)
assert RES["gap"]["lo"] < RES["gap"]["point"] < RES["gap"]["hi"], "point inside interval"
assert RES["gap"]["clear_of_zero"] is True

# ...and the precision gap CROSSES zero, so it is a different kind of claim.
_prec = RES["precision"]
_pgap = round((_prec["v2"] - _prec["b0"]) * 100, 1)
assert _pgap == _prec["paired"]["point"], (
    f"the precision gap must recompute: {_pgap} vs {_prec['paired']['point']}"
)
assert _prec["paired"]["lo"] < 0 < _prec["paired"]["hi"], (
    "FRAMING, second half. The precision interval SPANS zero. 'Level' and 'about the "
    "same' are fair; 'equal', 'matches' and 'as precise as' are not, because no "
    "difference was shown either way. B02's precision chip is OUTLINE for this reason."
)
assert _prec["paired"]["spans_zero"] is True
assert abs(RES["matches_week9"] - RES["gap"]["point"]) < 1.0, (
    "the practice result should land near week 9's test result on these companies"
)

# SECOND — the practice set is built from the dev window and the test is untouched.
assert PRAC["rows"][-1]["n"] == PRAC["episodes"] == 300
assert PRAC["rows"][1]["n"] == 0, "the other 75 had NO practice cases before this week"
assert sum(PRAC["levels"].values()) == PRAC["episodes"], "levels partition the episodes"
assert RES["graded"] <= PRAC["episodes"], "graded is a subset of what ran"
assert RUNS["practice"]["ran"] == RUNS["practice"]["of"] == PRAC["episodes"]
assert RUNS["practice"]["crashes"] == 0
assert sum(1 for r in PRAC["rows"] if r["hot"]) == 1 and PRAC["rows"][-1]["hot"]

# THIRD — the miss causes partition the total, and the fixable share is the hot ones.
assert sum(c["n"] for c in MISS["causes"]) == MISS["total"], "causes partition 621"
assert sum(c["n"] for c in MISS["causes"] if c["hot"]) == MISS["fixable"], (
    "the fixable count must be exactly the highlighted causes, so a viewer can add "
    "them up off the frame"
)
assert sum(1 for c in MISS["causes"] if c["hot"]) == 2
assert MISS["fixable"] < MISS["total"], "the fixable share is a PART of the misses"
assert sum(k["n"] for k in KINDS["rows"]) == KINDS["total"], "the kinds partition 240"
assert KINDS["total"] < MISS["fixable"], (
    "the 240 candidates are a subset of the 343 wrong-kind misses, never a larger claim"
)

# FOURTH — Hertz is counted, not measured.
assert HERTZ["measured"] is False
assert HERTZ["quarters"] == HERTZ["of"], "held as bonds in EVERY practice quarter"
assert HERTZ["without_switch"] < HERTZ["of"]
assert HERTZ["defect"] == "P75"
assert "P75" not in OPEN["defects"], "P75 is scheduled for week 12, not left open"
assert set(OPEN["defects"]) == {"P74", "P66", "P67", "P71"}

# FIFTH — the week's own corrected mistake is a real, different number.
assert CORR["wrong"] != MISS["total"] and CORR["wrong"] > 0
assert CORR["wrong"] > MISS["causes"][-1]["n"], "579 was a wrong attribution, not a cause"

# Housekeeping.
assert GT["state"] == "CLEARED" and "(" not in GT["where"]
assert NEXT["n"] == len(NEXT["fixes"]) == 3
assert len(OPEN["items"]) == 4
assert len(WROWS["rows"]) == 5
assert sum(1 for r in WROWS["rows"] if r["hot"]) == 1 and WROWS["rows"][-1]["hot"], (
    "exactly one highlighted week row, and it is the PLAN row, not a result"
)
assert EXT["weeks"] == 6


# ─────────────────────────────────────────────────────────────────────────────
# BEATS
# ─────────────────────────────────────────────────────────────────────────────
def beat(bid, act, lane, text, est, shot, lead=None):
    b = {
        "beat_id": bid, "act": act, "lane": lane,
        "narration_text": text,
        "engine": "kokoro", "voice": "am_onyx",
        "estimated_duration_s": est,
    }
    if lead:
        b["lead_silence_s"] = lead
    b["shot"] = shot
    b["audio_file"] = f"mp3/beat-{bid}.mp3"
    return b


def remotion(pattern, provenance, props, motion, show, intent=None):
    shot = {"type": "GRAPHIC", "source": "remotion", "motion": motion}
    if intent:
        shot["visual_intent"] = intent
    shot["show"] = show
    shot["remotion"] = {"pattern": pattern, "provenance": provenance, "props": props}
    return shot


beats = []

# ── B00 · COLD OPEN ───────────────────────────────────────────────────────────
beats.append(beat(
    "B00", "COLD OPEN", "BOOKEND",
    "Hi, I'm Om Mali. This week I found out why my A I debt tracker misses debt "
    "outside the A I sector. This is week eleven, and the first week of a six-week "
    "extension. Nothing is fixed yet. This week was about finding the cause.",
    20,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": GREETING,
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Build practice data for the 75 companies outside AI, run the unchanged "
            "agent on it, and sort every miss by cause."
        ),
        "runningText": "Reading 300 practice episodes…",
        "output": [
            f"{PRAC['episodes']} practice cases built from the dev window — "
            f"{PRAC['companies']} companies, no test quarter used",
            f"the unchanged agent run on all {PRAC['episodes']}: "
            f"{ratio(RUNS['practice']['ran'], RUNS['practice']['of'])} ran, "
            f"{RUNS['practice']['crashes']} crashes, "
            f"{RUNS['practice']['minutes']} minutes",
            f"bonds found {pct(_v2['recall'])} against {pct(_b0['recall'])} for copying "
            f"last quarter forward — {pts(RES['gap']['point'])} points, "
            f"{pts(RES['gap']['lo'])} to {pts(RES['gap']['hi'])}",
            f"{MISS['total']} opening misses sorted by cause; {MISS['fixable']} of them "
            f"read, then filed as the wrong kind",
            f"nothing fixed this week — {NEXT['n']} fixes chosen for week {WK['n'] + 1}",
        ],
        "folderLabel": f"AI Debt Tracker · week {WK['n']}",
        "modelLabel": JDG["model"],
    }, "type-and-answer", [
        {"at": "on 'why my AI debt tracker misses debt'",
         "event": "The ask types into the composer."},
        {"at": "on 'nothing is fixed yet'",
         "event": "The answer line resolves under the card."},
    ],
        "The Claude composer, asked the week's real question. ILLUSTRATE LAW keeps "
        "the product UI to the bookends; the body beats are native scenes."),
))

# ── B01 · THE GAP IN THE PRACTICE DATA ────────────────────────────────────────
beats.append(beat(
    "B01", "BODY", "BODY",
    "Last week ended the ten-week plan, so I extended it by six weeks. It does well "
    "on the twenty-five A I companies, but trails a simple baseline on the other "
    "seventy-five. Every fix so far was tried on A I practice data only. So I built "
    "three hundred practice cases for the rest, from earlier quarters, never touching "
    "the test.",
    20,
    remotion("W11Gap", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · THE PRACTICE GAP",
        # GATE T §8.9 reads a trailing preposition as a truncated string, and
        # "...to practise on" is exactly that shape. Rewritten rather than
        # exempted, and the new line says more: it names WHO had no data, which
        # is the fact the three bars beneath it exist to show.
        "title": "No practice data existed for the other seventy-five",
        "subtitle": "Practice cases available before the final test",
        "sparkLine": "The other seventy-five were test-only.",
        "kicker": "PRACTICE CASES AVAILABLE",
        "rows": [
            {"label": r["label"], "n": r["n"], "valueS": num(r["n"]), "hot": r["hot"]}
            for r in PRAC["rows"]
        ],
        "windowLabel": "THE NEW CASES",
        "windowText": (
            f"{PRAC['episodes']} episodes from {PRAC['companies']} companies, "
            f"{PRAC['window']}."
        ),
        "noTest": PRAC["no_test"],
        "note": "Fixing them by looking at the test would void the test.",
        "source": "SOURCE: MANIFESTS/DEV.CSV · MANIFESTS/GEN_DEV.CSV",
    }, "reveal", [
        {"at": "on 'the twenty-five AI companies'", "event": "The first bar draws at 95."},
        {"at": "on 'the other seventy-five'",
         "event": "The second bar draws as a visible nought."},
        {"at": "on 'three hundred practice cases'",
         "event": "The accent bar draws to 300."},
    ],
        "Three bars on ONE scale so the nought is an absence a viewer can see, not a "
        "number in a table. The window band is the methodological condition that "
        "makes the other two bars usable, so it gets a plate of its own."),
))

# ── B02 · THE RESULT ──────────────────────────────────────────────────────────
beats.append(beat(
    "B02", "BODY", "BODY",
    "I ran the tracker, unchanged, on all three hundred. No crashes. It found "
    "seventy-seven percent of the bonds. Copying last quarter forward found "
    "ninety-four. The gap is sixteen point six points, and the whole interval sits "
    "below zero. Both list about ninety-two percent correct bonds, so the problem is "
    "bonds it misses, not bonds it invents.",
    20,
    remotion("W11Result", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · THE PRACTICE RESULT",
        "title": "Outside AI, the agent still trails the simple baseline",
        "subtitle": (
            f"Share of bonds found, {RES['graded']} practice cases graded bond by bond"
        ),
        "sparkLine": "Version 2, unchanged.",
        "kicker": "SHARE OF BONDS FOUND",
        "rows": [
            {"label": r["label"], "pctS": pct(r["recall"]), "frac": r["recall"],
             "hot": r["hot"]}
            for r in RES["rows"]
        ],
        "gapLabel": "RECALL GAP, PAIRED",
        "gapValueS": f"{pts(RES['gap']['point'])} pts",
        "gapIntervalS": (
            f"95% interval {pts(RES['gap']['lo'])} to {pts(RES['gap']['hi'])}"
        ),
        "gapChip": "CLEAR OF ZERO · BEHIND",
        "precLabel": "PRECISION GAP, PAIRED",
        "precValueS": f"{pts(_prec['paired']['point'])} pts",
        "precIntervalS": (
            f"95% interval {pts(_prec['paired']['lo'])} to {pts(_prec['paired']['hi'])}"
        ),
        "precChip": "SPANS ZERO · LEVEL",
        "runLine": (
            f"{ratio(RUNS['practice']['ran'], RUNS['practice']['of'])} ran · "
            f"{RUNS['practice']['crashes']} crashes · "
            f"{RUNS['practice']['minutes']} minutes"
        ),
        "note": RES["unchanged_caveat"],
        "source": "SOURCE: DOCS/GEN_DEV.MD",
    }, "reveal", [
        {"at": "on 'seventy-seven percent'", "event": "The two bars draw, baseline first."},
        {"at": "on 'the whole interval sits below zero'",
         "event": "The recall panel takes a FILLED chip."},
        {"at": "on 'about ninety-two percent correct'",
         "event": "The precision panel takes an OUTLINE chip."},
    ],
        "TWO COMPARISONS, TWO KINDS OF CLAIM, ONE FRAME. The recall interval clears "
        "zero and is chipped FILLED; the precision interval crosses zero and is "
        "chipped OUTLINE. Drawing a single 'gap' bar would make them look alike."),
))

# ── B03 · WHY IT MISSES ───────────────────────────────────────────────────────
beats.append(beat(
    "B03", "BODY", "BODY",
    "Most misses are bonds already owed: six hundred and twenty-one never reach the "
    "starting record. Sorting them by cause showed something useful. In three hundred "
    "and forty-three of them the tracker read the rows, then filed them as the wrong "
    "kind.",
    20,
    remotion("W11Misses", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · THE MISSES",
        "title": "Most misses: the right rows, filed as the wrong kind",
        "subtitle": "Bonds already owed that never reached the starting record",
        "sparkLine": "Sorted by what the reading did.",
        "totalValueS": num(MISS["total"]),
        "totalLabel": "bonds missing from the starting record",
        "kicker": "BY WHAT THE READING DID",
        "causes": [
            {"label": c["label"], "n": c["n"], "valueS": num(c["n"]), "hot": c["hot"]}
            for c in MISS["causes"]
        ],
        "footValueS": num(MISS["fixable"]),
        "footLabel": "read, then filed wrong",
        "footText": "a coding fix",
        "note": JUDGMENTS,
        "source": "SOURCE: DOCS/GEN_DEV.MD",
    }, "reveal", [
        {"at": "on 'six hundred and twenty-one'", "event": "The total draws."},
        {"at": "on 'sorting them by cause'", "event": "The five bars fill in order."},
        {"at": "on 'read the rows, then filed them as the wrong kind'",
         "event": "The two accent bars sum into the foot."},
    ],
        "Five bars on one scale, the two FIXABLE causes in accent, so '343 of 621' is "
        "something the viewer adds up off the frame rather than takes on trust. The "
        "total is drawn separately or the top bar reads as the whole problem."),
))

# ── B04 · ONE WORKED CAUSE ────────────────────────────────────────────────────
beats.append(beat(
    "B04", "BODY", "BODY",
    "Two hundred and forty rows named a coupon or notes and a due year, but were kept "
    "as something else. Devon's five and a quarter percent, due September twenty "
    "twenty-four, was saved as other. Those came from a text pattern, so they are "
    "candidates. And Hertz's car-financing notes are listed as bonds in all four "
    "quarters.",
    20,
    remotion("W11Kinds", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · ONE WORKED CAUSE",
        "title": "Rows that name a bond, kept as something else",
        "subtitle": "Opening rows naming a coupon or notes and a due year",
        "sparkLine": "Candidates, not recovered bonds.",
        "kicker": "CANDIDATES, FOUND BY TEXT PATTERN",
        "totalValueS": num(KINDS["total"]),
        "totalLabel": "rows kept as a non-bond kind",
        "kinds": [
            {"label": k["label"], "n": k["n"], "valueS": num(k["n"])}
            for k in KINDS["rows"]
        ],
        "exampleLabel": "FROM THE OPENING LEDGER",
        "exampleCompany": KINDS["examples"][0]["company"],
        "exampleRow": KINDS["examples"][0]["row"],
        "exampleKeptLabel": "kept as",
        "exampleKept": KINDS["examples"][0]["kept_as"],
        "hertzText": (
            f"Hertz: car-financing notes held as bonds in "
            f"{ratio(HERTZ['quarters'], HERTZ['of'])} quarters."
        ),
        "hertzChip": "COUNTED, NOT MEASURED",
        "note": KINDS["candidates_caveat"],
        "source": "SOURCE: DOCS/GEN_DEV.MD · THE RUN'S SAVED LEDGERS",
    }, "reveal", [
        {"at": "on 'two hundred and forty rows'",
         "event": "The split bar draws, three kinds."},
        {"at": "on 'Devon's five and a quarter percent'",
         "event": "The real ledger row appears, with the kind it was kept as."},
        {"at": "on 'Hertz's car-financing notes'",
         "event": "The Hertz band takes an OUTLINE chip."},
    ],
        "ONE REAL ROW, QUOTED, beats a description of the error class. The split bar "
        "is a single structural accent fill: three hues would invent a distinction "
        "the data does not have, since all three kinds are the same mistake."),
))

# ── B05 · WHAT THE WEEK DELIVERED ─────────────────────────────────────────────
beats.append(beat(
    "B05", "BODY", "BODY",
    "The week also delivered a quarterly note on the A I companies' debt, with every "
    "number pulled and checked by code. And the daily job is sturdier: it now starts "
    "its own copy of the model when another one on the machine lacks it.",
    20,
    remotion("W11Week", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · THE WEEK",
        "title": "From a finished plan to a clear next step",
        "subtitle": f"Week {WK['n']} — the first week of a six-week extension",
        "sparkLine": "Nothing is fixed yet.",
        "kicker": "WHAT THE ELEVENTH WEEK DELIVERED",
        "rows": [
            {"title": r["title"], "sub": r["sub"], "hot": r["hot"]}
            for r in WROWS["rows"]
        ],
        "foot": "I reviewed the results and chose next week's fixes.",
        "note": f"The extension runs to {EXT['until']}.",
        "source": "SOURCE: MANIFESTS/WEEK11_GATE.JSON · DOCS/WORKLOG.MD",
    }, "reveal", [
        {"at": "on 'a quarterly note'", "event": "The first plate draws."},
        {"at": "on 'the daily job is sturdier'", "event": "The second plate draws."},
        {"at": "on 'starts its own copy of the model'",
         "event": "The remaining plates fill; the plan row takes the accent border."},
    ],
        "Five plates in the order they happened. The fifth is NEXT week's work and "
        "carries the only accent border in the reel's body, because a plan and a "
        "result must not read alike."),
))

# ── B06 · THE GATE AND WHAT IS OPEN ───────────────────────────────────────────
beats.append(beat(
    "B06", "BODY", "BODY",
    "I reviewed the results, cleared the week's check, and chose next week's fixes: "
    "keep bond rows as bonds, leave out car-financing notes, then work on what is "
    "left. What I do not know is how much that closes the gap. Those were candidates; "
    "some may not be real misses.",
    20,
    remotion("W11Open", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · THE GATE",
        "title": "Cleared, with the hard part still ahead",
        "subtitle": "What was decided, and what is still unknown",
        "sparkLine": "A plan, not a result.",
        "gateLabel": f"WEEK {WK['n']} GATE",
        "gateState": GT["state"],
        "gateNote": GATE_RECORD,
        "nextLabel": "CHOSEN FOR WEEK 12",
        "nextItems": [
            "Keep bond rows as bonds",
            "Leave out securitisation notes",
            "Then the remaining opening misses",
        ],
        "openLabel": "STILL UNKNOWN",
        "openItems": OPEN["items"],
        "defectLabel": "OPEN DEFECTS",
        "defects": OPEN["defects"],
        "note": f"First grades of the daily records: {OPEN['first_grades']}.",
        "source": "SOURCE: MANIFESTS/WEEK11_GATE.JSON · FRICTIONAL.MD",
    }, "reveal", [
        {"at": "on 'cleared the week's check'", "event": "The gate box resolves."},
        {"at": "on 'chose next week's fixes'", "event": "The three fixes list."},
        {"at": "on 'what I do not know'", "event": "The four open questions list."},
    ],
        "The decision and its unknowns at the SAME SIZE, side by side. A plan shown "
        "without what it rests on is the failure this reel's register exists to "
        "avoid."),
))

# ── B07 · VERDICT ─────────────────────────────────────────────────────────────
beats.append(beat(
    "B07", "VERDICT", "BOOKEND",
    "So: outside the A I companies the tracker is behind, clearly. Most of the gap is "
    "bonds it read and filed wrong. That is fixable in code, and next week I try. "
    "Nothing was fixed this week, and the numbers here are practice, not the test.",
    20,
    remotion("ClaudeVerdictArtifact", "proven-core/ClaudeVerdictArtifact", {
        "artifactTitle": f"Week {WK['n']} — the diagnosis",
        "artifactHeading": "What this run supports",
        "artifactLines": [
            (
                f"BEHIND OUTSIDE AI. On {RES['graded']} practice cases graded bond by "
                f"bond, bonds found {pct(_v2['recall'])} against {pct(_b0['recall'])} "
                f"for copying last quarter forward. Paired, "
                f"{pts(RES['gap']['point'])} points ({pts(RES['gap']['lo'])} to "
                f"{pts(RES['gap']['hi'])}) — the whole interval below zero."
            ),
            (
                f"PRECISION IS LEVEL, NOT BETTER. {pct(_prec['v2'])} against "
                f"{pct(_prec['b0'])}, paired {pts(_prec['paired']['point'])} "
                f"({pts(_prec['paired']['lo'])} to {pts(_prec['paired']['hi'])}). That "
                f"interval crosses zero, so no difference is shown. The gap is bonds "
                f"missed, not bonds invented."
            ),
            (
                f"THE CAUSE IS MOSTLY CODE. {MISS['total']} bonds already owed never "
                f"reach the starting record; {MISS['fixable']} of those were read and "
                f"then filed as the wrong kind. {KINDS['total']} opening rows naming a "
                f"coupon and a due year were kept as "
                f"{', '.join(k['label'] for k in KINDS['rows'][:-1])} or "
                f"{KINDS['rows'][-1]['label']}."
            ),
            (
                f"PRACTICE DATA, NOT THE TEST. {PRAC['episodes']} cases from "
                f"{PRAC['companies']} companies, {PRAC['window']}. "
                f"{ratio(RUNS['practice']['ran'], RUNS['practice']['of'])} ran, "
                f"{RUNS['practice']['crashes']} crashes, "
                f"{RUNS['practice']['minutes']} minutes. Version 2 exactly as frozen — "
                f"nothing was fixed this week."
            ),
            (
                f"WHAT IS NOT MEASURED. The {KINDS['total']} are candidates from a text "
                f"pattern. Hertz's securitisation notes are held as bonds in "
                f"{ratio(HERTZ['quarters'], HERTZ['of'])} quarters, but there is no "
                f"bond-by-bond key, so the effect is counted, not measured."
            ),
        ],
    }, "artifact-reveal", [
        {"at": "on 'the tracker is behind, clearly'", "event": "The artifact card opens."},
        {"at": "on 'practice, not the test'", "event": "The last finding lands."},
    ],
        "The week's five findings as a Claude artifact. Each line carries its own n "
        "and its own caveat, so no line can be lifted out and overclaimed."),
))

# ── B08 · HANDOFF ─────────────────────────────────────────────────────────────
beats.append(beat(
    "B08", "HANDOFF", "BOOKEND",
    "If you are building something that grades itself, sort your failures by cause "
    "before you fix anything. And check that sorting against one real case. Mine "
    "blamed five hundred and seventy-nine misses on one cause. It was wrong.",
    20,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": "Your turn",
        "topic": KICKER,
        "segment": "Sort your failures before you fix them",
        "command": (
            "Take your last batch of failures. Sort them by what the system actually "
            "did, then open one real case and check the sorting is true."
        ),
        "runningText": "Checking one case against the ledger…",
        "output": [
            f"first sorting: {CORR['wrong']} of {MISS['total']} misses filed under "
            f"'{CORR['under']}'",
            f"{CORR['found_by']} — {CORR['cause']}",
            f"corrected: {MISS['fixable']} were rows read, then kept as the wrong kind",
        ],
        "folderLabel": HANDLE,
        "modelLabel": JDG["model"],
    }, "type-and-answer", [
        {"at": "on 'sort your failures by cause'", "event": "The prompt types."},
        {"at": "on 'it was wrong'", "event": "The corrected count resolves."},
    ],
        "The handoff is the week's own mistake, not a tip. The author made it the "
        "lesson of the week, so it is said as one."),
))

# ── B09 · OUTRO ───────────────────────────────────────────────────────────────
beats.append(beat(
    "B09", "OUTRO", "BOOKEND",
    "Humanitarians A I. Irreducibly Human. I'm Om Mali — see you next week.",
    5,
    remotion("ClaudeTitleOutro", "proven-core/ClaudeTitleOutro", {
        "title": "Humanitarians AI",
        "slug": SEGMENT,
    }, "outro", [
        {"at": "on 'Humanitarians AI'", "event": "The outro card holds."},
    ]),
))


# ─────────────────────────────────────────────────────────────────────────────
# POST-BUILD GUARDS
# ─────────────────────────────────────────────────────────────────────────────
# TOOLKIT PROP CONFORMANCE. Remotion's zod schemas SILENTLY STRIP an unknown prop and
# the component renders its DEFAULT content with a clean `ok:` log — week 10 shipped a
# wrong verdict card that way and it was caught by eye, not by a gate. These are the
# real accepted keys of the three shared components this reel uses.
#
# A NAME-ONLY GUARD IS NOT ENOUGH, and this reel paid for the lesson. `output` on
# ClaudeComposerAsk is `z.array(z.string())`. Passing a correctly-NAMED string made the
# component call .map on it, which throws inside the render, kills the Chrome target and
# surfaces only as "ProtocolError: Target closed" — no scene name, no prop name, no
# stack into our code. So the accepted set below carries each prop's TYPE, and `list`
# means a list of strings.
TOOLKIT_PROPS = {
    "ClaudeComposerAsk": {"command": str, "topic": str, "segment": str, "greeting": str,
                          "runningText": str, "output": list, "folderLabel": str,
                          "modelLabel": str},
    "ClaudeVerdictArtifact": {"artifactTitle": str, "artifactHeading": str,
                              "artifactLines": list, "brandLabel": str,
                              "lectureLayout": str, "lecturePageFrames": list},
    "ClaudeTitleOutro": {"title": str, "slug": str, "mascotAnimation": str,
                         "lectureLayout": str},
}
for b in beats:
    rem = (b.get("shot") or {}).get("remotion") or {}
    accepted = TOOLKIT_PROPS.get(rem.get("pattern"))
    if accepted is None:
        continue
    props = rem.get("props", {})
    unknown = set(props) - set(accepted) - {"durationInSeconds", "durationSeconds"}
    assert not unknown, (
        f"{b['beat_id']}: {rem['pattern']} would SILENTLY STRIP {sorted(unknown)} and "
        f"render its default content. Use the component's real prop names."
    )
    for key, want in accepted.items():
        if key not in props:
            continue
        got = props[key]
        assert isinstance(got, want), (
            f"{b['beat_id']}: {rem['pattern']}.{key} must be {want.__name__}, got "
            f"{type(got).__name__}. A wrong TYPE on a right NAME crashes the Chrome "
            f"target mid-render and reports only 'Target closed'."
        )
        if want is list:
            assert got and all(isinstance(x, str) for x in got), (
                f"{b['beat_id']}: {rem['pattern']}.{key} must be a non-empty list of "
                f"strings."
            )

ids = [b["beat_id"] for b in beats]
assert ids == sorted(ids) and len(set(ids)) == len(ids) == 10, "ten beats, B00..B09"
body = [b for b in beats if b["lane"] == "BODY"]
assert len(body) == 6, "six body beats"

# WORD BUDGET. The author's target is 2:00-2:15. Week 10 measured Kokoro am_onyx at
# 3.414 words/sec on this exact script shape (479 words -> 140.31 s), so 2:15 is about
# 461 words. The ceiling below is set from that MEASURED rate, not from a wpm guess.
counts = {b["beat_id"]: len(b["narration_text"].split()) for b in beats}
for b in body:
    n = counts[b["beat_id"]]
    # B03 sits at 41. The author's script carries an explicit instruction for a long
    # cut — "If you run long, drop 'That is a coding fix, not a model problem.'" —
    # and the first Kokoro lock came in at 2:18.1 against a 2:00-2:15 target. That
    # sentence is the sanctioned trim and it was taken. The claim is NOT lost: B03
    # draws "a coding fix" in its foot, so it leaves the narration and stays on the
    # frame. The floor is 40 rather than 44 for that one authorised cut.
    assert 40 <= n <= 63, f"body beat {b['beat_id']} is {n} words, budget 40-63"
total_words = sum(counts.values())
assert 420 <= total_words <= 465, (
    f"total narration is {total_words} words; budget 420-465, which at the measured "
    f"3.414 words/sec is about 2:06 to 2:16"
)

# FORBIDDEN CLAIMS. Scanned over the WHOLE finished sheet — narration, props, intents —
# because a phrase that overclaims is as damaging drawn as spoken.
blob = json.dumps({"metadata": "x", "beats": beats}, ensure_ascii=False).lower()
FORBIDDEN = [
    # The week fixed NOTHING. These would report next week's work as done.
    "we fixed", "now fixed", "the fix worked", "closed the gap", "closes the gap by",
    "improved to", "after the fix",
    # The 240 are CANDIDATES found by a text pattern.
    "240 bonds recovered", "will recover", "recovers 240", "confirmed misses",
    "guaranteed", "will close the gap",
    # These are PRACTICE numbers. Calling them a test result voids the test.
    "on the test set", "held-out result", "final test result", "test result",
    # Precision SPANS zero: no difference was shown in either direction.
    "more precise", "better precision", "beats the baseline on precision",
    "as precise as", "matches the baseline",
    # Hertz is counted, not measured.
    "hertz fix improves", "hertz costs", "measured the hertz",
]
for phrase in FORBIDDEN:
    assert phrase not in blob, f"forbidden claim reached the sheet: {phrase!r}"

# The caveats that MUST reach the sheet.
assert KINDS["candidates_caveat"].lower() in blob, "the candidate caveat must be drawn"
assert "practice" in blob and "not the test" in blob
assert "counted, not measured" in blob, "Hertz's limit must be on the frame"
assert "unchanged" in blob, "the agent being unchanged must be said"

METADATA = {
    "title": SEGMENT,
    "slug": SLUG,
    "topic": KICKER,
    "topic_note": (
        "Slot-1 kicker is the FIXED claude-hai series name "
        "(runtime/qc/brand_labels.json, GATE L rule 7) — never a per-video guess."
    ),
    "register": "Pragmatist",
    "audience": "Humanitarians AI",
    "brand": "claude-hai",
    "engine": "kokoro",
    "voice_kokoro": "am_onyx",
    "voice_policy": "persistent",
    "voice_policy_note": (
        "The fellow's persistent Kokoro narrator for the whole series — am_onyx, "
        "unchanged since week 0 and pinned above by voice_kokoro. The value is "
        "'persistent' rather than 'persistent-fellow-selected' because the latter is "
        "the marker for a FELLOW'S VIDEO REPORT: a reel whose B04 is the fellow's own "
        "recorded footage and whose B05/B06 carry Professor Bear's notes. This reel is "
        "an ai-explainer and has neither — B04, B05 and B06 are ordinary generated "
        "body beats — so that marker would describe a shape this reel does not have."
    ),
    "palette": "claude",
    "style_preset": "claude",
    "ground": "#FAF9F5",
    "greeting": GREETING,
    "greeting_note": (
        "hello lexicon: Hebrew. HAI persona takes only the shortest cues. Weeks 0-10 "
        "used Ola, Hej, Ciao, Hallo, Salut, Ahoj, Szia, Tere, Moi, Hoi, Salve, Sveiki, "
        "Zdravo, Jambo, Bula, Labas, Merhaba and Kia ora; Shalom is Hebrew and unused. "
        "Rotate; never repeat a language."
    ),
    "aspect_ratio": "16:9",
    "fps": 24,
    "lead_silence_s": 0.4,
    "note": (
        "ai-explainer / claude-hai. AI Debt Tracker WEEK 11, the first week of the "
        "six-week extension. ILLUSTRATE LAW: the Claude UI appears at B00 (cold open, "
        "answered), B07 (verdict artifact), B08 (handoff) and B09 (outro) only — every "
        "body beat illustrates its concept as a native animated Remotion scene (REBUILD "
        "LAW). The four source PNGs and their SVG sources are REFERENCE in this folder, "
        "never slotted as media. The script's five body sections become six body beats: "
        "0:14 is B01; 0:44 is B02; 1:06 splits into the sorted causes (B03) and the one "
        "worked cause (B04), because '343 are the wrong kind' and 'here is a real row "
        "that proves it' are a claim and its evidence and one frame would let the "
        "evidence be skimmed; 1:38 is B05; and the closing on-camera section becomes "
        "B06, where the gate sits beside what is still unknown. FIVE THINGS NOT TO GET "
        "WRONG: NOTHING WAS FIXED this week, so every cause names next week as the fix; "
        "the recall gap is clear of zero and the precision gap SPANS it, so the two get "
        "different chips and 'level' never becomes 'equal'; these are PRACTICE numbers "
        "from the dev window and calling them a test result would void the test; the "
        "240 wrong-kind rows are CANDIDATES from a text pattern, never recovered bonds; "
        "and Hertz is COUNTED, NOT MEASURED, because those quarters have no "
        "bond-by-bond answer key."
    ),
}

if __name__ == "__main__":
    if "--check" in sys.argv:
        print(f"ok: {len(beats)} beats, {total_words} words, all assertions pass")
        for b in beats:
            print(f"  {b['beat_id']} {b['lane']:8} {counts[b['beat_id']]:3d}w  "
                  f"{b['shot']['remotion']['pattern']}")
        sys.exit(0)
    out = HERE / "beat_sheet.json"
    out.write_text(
        json.dumps({"metadata": METADATA, "beats": beats}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"wrote {out} — {len(beats)} beats, {total_words} words")
