#!/usr/bin/env python3
"""
build_beat_sheet.py — AI Debt Tracker, WEEK 9: fixing the agent's mistakes and testing it
again.

Writes beat_sheet.json with EVERY on-screen figure injected from figdata.json. No number
is typed into a scene or into a beat sheet by hand.

THE FRAMING ASSERTION of this reel has TWO HALVES THAT POINT IN OPPOSITE DIRECTIONS, and
reporting either one alone would misreport the week.

HALF ONE — THE GAIN IS SHOWN. Paired on the same 400 unseen quarters, v2 − v1 on recall
is +5.3 points, +2.3 to +9.0. That interval is clear of zero on the LOW side, so unlike
most weeks in this series the reel IS entitled to say the fixes worked. The build asserts
`lo > 0`. If that interval ever reached zero, B04 would be claiming a gain this run
cannot support.

HALF TWO — AND IT IS STILL BELOW THE FLOOR. v2 − B0 is −12.5 points, −16.7 to −8.5,
clear of zero on the HIGH side. The tracker improved and still loses to copying last
quarter's report forward. The build asserts `hi < 0`. A reel that reported only half one
would be reporting a success the week did not have; the author's own one-line summary is
"It got better, and it is still not the best", and both halves are on the same frame.

A THIRD assertion holds the subgroup, and it is the one most likely to be overclaimed.
On the 25 AI companies v2 − B0 is +3.6 (−0.6 to +8.3), which CONTAINS ZERO. There the
honest sentence is "level with", never "better than", and B05 draws two DIFFERENT
verdicts, one per group. On the other 75 companies the interval is clear of zero and the
tracker is 16.3 points behind.

A FOURTH holds the cost, because a reel that reported the gain and not the price would be
selling the week. Precision FELL: v2 − v1 is −2.0 points, −4.3 to −0.3, also clear of
zero. The build asserts `hi < 0`, so the drop is reported as shown, not as noise.

A FIFTH holds the honesty of the practice data. On the 95 development quarters the fixed
agent gained +10.5 points; on the test split it gained +5.3. The build asserts the dev
gain is strictly larger, because B02's whole job is to say that the number it is showing
is the one that proves the least.

A SIXTH holds the gains ledger: seven companies gained matched bonds and NONE lost any.
The build asserts every row is positive, because "none got worse" is said aloud.

A SEVENTH holds the scope decision. The look-back took 59 Hertz bonds the answer key does
not hold, and Hertz's MATCHED gain is only 2. The build asserts the extras exceed the
match, because that gap is the entire reason the decision had to be made by a person.

FIVE CLAIMS ARE NOT MEASURED in figdata.json. They come from narration_script.md,
FRICTIONAL.md, report.md and the project manifests, are passed as named constants below,
and every screen that uses one says where it came from:
  · GATE_RECORD  — the week is recorded CLEARED by Om Mali after manual review (2026-12-11)
  · JUDGMENTS    — which filings matter is qwen3:4b's judgment, not a person's
  · SCOPE_CALL   — Hertz's car-fleet notes are out of scope BY THE AUTHOR'S DECISION
  · READING      — that the reader fits the AI-25's tables is the author's reading
  · TAG_NOT_MADE — the v2 git tag is made when the week's work is committed

NO DEFECT ID IS INVENTED. The week gives P66, P67, P68, P69, P70, P71, P72, P73, P74,
P75. Nothing else.

Usage:  python build_beat_sheet.py            (writes beat_sheet.json)
        python build_beat_sheet.py --check    (assertions only, writes nothing)
"""
import json, sys
from pathlib import Path

# This sheet carries real typography — a true minus (U+2212), en dashes, curly quotes.
# On a Windows console defaulting to cp1252 the SUMMARY PRINT raises UnicodeEncodeError
# and the script exits non-zero even though beat_sheet.json was written correctly a few
# lines earlier. Make stdout tolerant instead of stripping the characters from the data.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
FIG = json.loads((HERE / "figdata.json").read_text(encoding="utf-8"))

WK = FIG["week"]
FX = FIG["fixes"]
DV = FIG["dev"]
FZ = FIG["freeze"]
TS = FIG["test"]
GR = FIG["groups"]
GN = FIG["gains"]
SC = FIG["scope"]
LM = FIG["limits"]
RM = FIG["remaining"]
SV = FIG["server"]
GT = FIG["gate"]
JG = FIG["judgments"]
NX = FIG["next"]

DROW = {r["key"]: r for r in DV["rows"]}
D_V2, D_V1, D_B0 = DROW["v2"], DROW["v1"], DROW["b0"]
TROW = {r["key"]: r for r in TS["rows"]}
T_V2, T_V1, T_B0, T_B1 = TROW["v2"], TROW["v1"], TROW["b0"], TROW["b1"]
GAIN, FLOOR, COST = TS["gain"], TS["floor"], TS["cost"]
G_AI, G_OTHER = GR["rows"][0], GR["rows"][1]


def pct(x):
    return f"{x * 100:.1f}%"


def pts(x):
    # A signed quantity that will be DRAWN, never spoken. Python's format gives an ASCII
    # hyphen-minus; this reel puts signed figures on six different frames and B09 puts
    # several on one. One operator, one character. No caller of this feeds narration_text,
    # so the Kokoro audio is untouched by it. (Week 7, defect 12.)
    return f"{x:+.1f}".replace("-", "−")


def cnt(n):
    # A signed COUNT OF BONDS, which is a tally and not a measured quantity. pts() would
    # draw 59 as "+59.0" and 2 as "+2.0", reading as measurements to one decimal — on
    # B06 and B07 these are whole bonds that were either matched or not. Same single
    # minus character as pts(), so one operator is still drawn one way on every frame.
    return f"{n:+d}".replace("-", "−")


# ── ASSERTIONS ────────────────────────────────────────────────────────────────
# FIRST — the five fixes, and the one that mattered.
assert len(FX["rows"]) == FX["n"] == 5, "five causes were fixed; the frame draws five"
hotfix = [r for r in FX["rows"] if r["hot"]]
assert len(hotfix) == 1 and hotfix[0]["id"] == "P73", (
    "exactly one fix takes the accent, and it is P73 — the annual-report look-back. It is "
    "the fix the plan did NOT contain, and that is the point of B01."
)
assert FX["concentration"]["bonds"] < FX["concentration"]["of"], (
    "70 of 83 missed bonds sat at three companies. If that were 83 of 83 the sentence "
    "'most of them' would understate it, and if it were a minority the beat has no claim."
)
assert FX["concentration"]["bonds"] * 2 > FX["concentration"]["of"], (
    "'most of the missed bonds were there' requires a majority: 70 of 83"
)
assert DV["missed"]["after"] < DV["missed"]["before"], "P73 cut the missed bonds, 83 -> 22"

# SECOND — the planned fixes did NOT move the grade, and that is said on the frame.
assert abs(D_V1["recall"] - 0.858) < 1e-9, (
    "v1's dev recall is the number the four planned fixes did not move; FRICTIONAL.md "
    "records recall unchanged at 85.8% with P68, P69, P70 and P72 in"
)

# THIRD — practice data: better than the floor, and it proves the least.
assert D_V2["recall"] > D_B0["recall"] > D_V1["recall"], (
    "on practice data v2 is ahead of carry-forward, which is ahead of v1"
)
assert DV["vs_b0"]["lo"] > 0, "the dev gain over the floor is clear of zero"
assert DV["vs_b0"]["lo"] < DV["vs_b0"]["point"] < DV["vs_b0"]["hi"]
assert D_V2["lo"] < D_V2["recall"] < D_V2["hi"], "96.2% sits inside its own 94.1-98.0 interval"

# FOURTH — the freeze. One pass, nothing tuned on it, nothing refused.
assert FZ["quarters"] == FZ["of"] == TS["quarters"] == 400, (
    "the test split is the SAME 400 quarters version 1 ran; a different denominator would "
    "make v2 - v1 an unpaired comparison"
)
assert FZ["crashes"] == 0, "0 crashes is said aloud"
assert FZ["contract"]["refused"] == 0 < FZ["contract"]["v1_refused"], (
    "the output check refused 0 of 400 v2 records against 2 of v1's. This is the one "
    "number that is unambiguously better and it is NOT the headline."
)

# FIFTH — FRAMING, half one: THE GAIN IS SHOWN.
assert T_V2["recall"] > T_V1["recall"], "v2 finds more bonds than v1 on unseen data"
assert GAIN["lo"] > 0, (
    "FRAMING half one. The paired gain's interval is clear of zero on the LOW side "
    "(+2.3 to +9.0), which is what entitles B04 to say the fixes worked rather than 'no "
    "difference shown'. If the lower end ever reached zero, B04 would be overclaiming."
)
assert GAIN["lo"] < GAIN["point"] < GAIN["hi"], "point estimate inside its own interval"
assert abs(GAIN["point"] - (T_V2["recall"] - T_V1["recall"]) * 100) < 0.6, (
    "the paired gain must agree with the two printed recalls to within rounding; they are "
    "computed on the same quarters"
)

# SIXTH — FRAMING, half two: AND IT IS STILL BELOW THE FLOOR.
assert T_V2["recall"] < T_B0["recall"] < T_B1["recall"], (
    "v2 is still behind carry-forward, which is still behind the naive regex baseline"
)
assert FLOOR["hi"] < 0, (
    "FRAMING half two. v2 - B0 is -16.7 to -8.5, clear of zero on the HIGH side: the "
    "tracker improved AND still loses to copying last quarter forward. A reel that "
    "reported the gain without this would be reporting a success the week did not have."
)
assert FLOOR["point"] < 0 < GAIN["point"], (
    "the two bands on B04 point in OPPOSITE directions on one scale. That opposition is "
    "the beat: 'It got better. It is still not the best.'"
)
assert TS["scale"]["min"] < FLOOR["lo"] and GAIN["hi"] < TS["scale"]["max"], (
    "both intervals must fit inside the drawn scale with room to spare, or an end cap "
    "lands on the frame edge and reads as a clipped value"
)

# SEVENTH — the subgroup that forbids the word 'better'.
assert G_AI["lo"] < 0 < G_AI["hi"], (
    "On the 25 AI companies v2 - B0 STRADDLES ZERO (-0.6 to +8.3), so the honest sentence "
    "is 'level with copying forward', never 'better than'. This is the single most "
    "likely overclaim in the week and B05 must keep its own verdict chip."
)
assert G_AI["crosses"] is True and G_OTHER["crosses"] is False
assert G_OTHER["hi"] < 0, "the other 75 companies ARE clear of zero, and behind"
assert G_AI["v2"] > G_AI["v1"] and G_OTHER["v2"] > G_OTHER["v1"], "v2 gained in both groups"
assert G_OTHER["v2"] < G_AI["v2"], "v2 still does worse on the companies it never saw"
assert G_AI["v2"] > G_AI["b0"] and G_OTHER["v2"] < G_OTHER["b0"], (
    "the point estimates fall on OPPOSITE sides of the baseline in the two groups, which "
    "is exactly why each group needs its own verdict and neither may borrow the other's"
)

# EIGHTH — the cost. Precision fell, and the drop is shown, not waved away.
assert T_V2["precision"] < T_V1["precision"], "precision fell from v1 to v2"
assert COST["hi"] < 0, (
    "the precision drop's interval is clear of zero, so it is a SHOWN cost. Reporting the "
    "recall gain as shown while calling an equally-clear precision drop noise would be "
    "choosing which interval to believe by whether it flattered the week."
)
assert abs(COST["point"] - (T_V2["precision"] - T_V1["precision"]) * 100) < 0.3

# NINTH — the gains ledger. Seven companies, and none got worse.
assert len(GN["rows"]) == GN["companies"] == 7
assert all(r["n"] > 0 for r in GN["rows"]) and GN["worse"] == 0, (
    "'seven companies improved, and none got worse' is said aloud. A single negative row "
    "would make it false."
)
assert GN["rows"] == sorted(GN["rows"], key=lambda r: -r["n"]), (
    "the gains are drawn as a ranked ledger, largest first"
)
assert sum(r["n"] for r in GN["rows"][:4]) > sum(r["n"] for r in GN["rows"][4:]) * 10, (
    "four companies carry essentially all of the gain; that is why B06 names those four "
    "and sums the rest"
)
# WHICH FIX CARRIED THE GAIN. The look-back (Oracle + Intel) is 69 of the 195 bonds
# gained; the reading fixes (Gilead + Carnival) are 117. The first cut of B06 said the
# look-back was "most of the week's gain", which is false by a factor of two — it is the
# fix that mattered on PRACTICE data (B01), and that is a different claim. No frame may
# attribute the majority of the test-split gain to it.
_LOOKBACK = GN["rows"][2]["n"] + GN["rows"][3]["n"]
_READING = GN["rows"][0]["n"] + GN["rows"][1]["n"]
_GAINED = sum(r["n"] for r in GN["rows"])
assert _LOOKBACK < _READING and _LOOKBACK * 2 < _GAINED, (
    f"the annual-report look-back is {_LOOKBACK} of {_GAINED} bonds gained and the "
    f"reading fixes are {_READING}. The look-back is NOT most of the test gain."
)

# TENTH — the scope call. The extras dwarf the match, so a person had to decide.
HERTZ = next(r for r in GN["rows"] if r["label"] == GN["cost"]["who"])
assert GN["cost"]["n"] > HERTZ["n"] * 10, (
    "Hertz contributed 2 matched bonds and 59 the answer key does not hold. That is the "
    "whole shape of the scope problem and B07 draws both numbers together."
)
assert SC["logged"] == "P75" and "out of scope" in SC["decision"]
assert "stands" in SC["stands"], "version 2's result stands as run; nothing was re-scored"

# ELEVENTH — practice data overpromised, and B02 says so while showing it.
assert DV["vs_v1"]["point"] > GAIN["point"], (
    "the dev gain (+10.5) must be strictly larger than the test gain (+5.3). B02's job is "
    "to show a number and say in the same breath that it proves the least."
)
assert abs(DV["vs_v1"]["point"] - (D_V2["recall"] - D_V1["recall"]) * 100) < 0.6

# TWELFTH — what is left, and it is still the same class.
assert RM["n"] < RM["was"], "626 bonds against 749: smaller, and unchanged in kind"

# THIRTEENTH — no invented defect ids.
IDS = {"P66", "P67", "P68", "P69", "P70", "P71", "P72", "P73", "P74", "P75"}
seen = {w.strip(".,;:()") for w in json.dumps(FIG).replace('"', " ").split()
        if len(w.strip(".,;:()")) == 3 and w.strip(".,;:()").startswith("P")
        and w.strip(".,;:()")[1:].isdigit()}
assert seen <= IDS, f"invented defect id(s): {sorted(seen - IDS)}"

# ── NAMED CONSTANTS — not measured, and every frame that uses one says so ─────
GATE_RECORD = {"state": GT["state"], "by": GT["by"], "where": GT["where"], "note": GT["note"]}
JUDGMENTS = {"note": JG["note"]}
SCOPE_CALL = SC["mine"]
READING = GR["reading"]
TAG_NOT_MADE = LM["tag"]
NOT_IN_FIGDATA = "Not measured in figdata.json"

HANDLE = "@HumanitariansAI"
SEGMENT = "Fixing the Agent's Mistakes and Testing It Again"
SLUG = "fixing-the-agents-mistakes-and-testing-it-again"
KICKER = "Irreducibly Human"     # GATE L rule 7 — the FIXED claude-hai series name
GREETING = "Merhaba, HAI"        # Turkish. Never repeats a language; see metadata note.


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


LOCAL = "reel-local/FixingAndTestingAgain"
beats = []

# ── B00 · COLD OPEN ───────────────────────────────────────────────────────────
beats.append(beat(
    "B00", "COLD OPEN", "BOOKEND",
    "Hi, I'm Om Mali. Last week my A I debt tracker lost to the simplest baseline on data "
    "it had never seen. This video is about fixing what went wrong — on practice data only "
    "— then freezing it and testing it once more. This is week nine of the A I Debt "
    "Tracker. It got better. And it is still not the best.",
    21,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": GREETING,
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Sort every mistake version one still makes by its cause. Fix the top causes "
            "on the practice data only. Then freeze it, and run the held-back four hundred "
            "quarters exactly once — and tell me what the fix cost as well as what it won."
        ),
        "runningText": "run_week9.py — 400 quarters, one pass…",
        "folderLabel": HANDLE,
        "modelLabel": "Opus 5",
        "effortLabel": "High",
        "output": [
            f"five causes fixed on the {DV['quarters']} practice quarters only; the one "
            f"that mattered was {hotfix[0]['id']}, the annual-report look-back — "
            f"{FX['concentration']['bonds']} of the {FX['concentration']['of']} missed "
            f"bonds sat at {FX['concentration']['companies']} companies that list their "
            f"bonds nowhere else",
            f"on the {TS['quarters']} unseen quarters, run once with {FZ['crashes']} "
            f"crashes: bonds found {pct(T_V1['recall'])} → {pct(T_V2['recall'])}, paired "
            f"{pts(GAIN['point'])} points, interval {pts(GAIN['lo'])} to "
            f"{pts(GAIN['hi'])} — clear of zero, so the gain is shown",
            f"and it is still below the floor: carrying last quarter forward finds "
            f"{pct(T_B0['recall'])}, paired {pts(FLOOR['point'])} points "
            f"({pts(FLOOR['lo'])} to {pts(FLOOR['hi'])}). Precision fell "
            f"{pts(COST['point'])} points — the gain was not free",
        ],
    }, "type-on", [
        {"at": "on 'fixing what went wrong'",
         "event": "The ask types into the Claude composer."},
        {"at": "on 'It got better. And it is still not the best.'",
         "event": "The result lands ANSWERED with three output lines — the fix, the gain that is shown, and the floor it still sits under."},
    ], intent="COLD OPEN LAW: the ask is the week itself and it lands ANSWERED. Nothing is held for a reveal. The THIRD output line is the one that keeps the reel honest — the gain is real and the tracker still loses, and both are said before the first body beat."),
))

# ── B01 · THE FIVE FIXES ──────────────────────────────────────────────────────
beats.append(beat(
    "B01", "FIVE CAUSES", "BODY",
    "So I sorted every remaining mistake by where it came from, and fixed five causes. The "
    "one that mattered most was not the one I planned for. Some companies — Oracle, Intel, "
    "Cipher Mining — list their bonds one by one only in their annual report, and the "
    "tracker never looked back to it. Seventy of the eighty-three missed bonds were there.",
    23,
    remotion("W9Fixes", LOCAL, {
        "sparkLine": "The cause that mattered was not the one I planned for.",
        "eyebrow": "AI DEBT TRACKER · SORTED BY CAUSE",
        "title": f"{FX['n']} causes, and the one the plan missed",
        "subtitle": FX["what"],
        "rows": [{"id": r["id"], "label": r["label"], "wrong": r["wrong"],
                  "now": r["now"], "hot": r["hot"]} for r in FX["rows"]],
        "plannedLabel": "what the plan expected",
        "planned": FX["planned"],
        "foundLabel": "what sorting by cause found",
        "found": (
            f"{FX['concentration']['bonds']} of the {FX['concentration']['of']} missed "
            f"bonds were at {FX['concentration']['companies']} companies "
            f"({FX['concentration']['who']}) whose {FX['concentration']['what']}."
        ),
        "missedS": (
            f"Bonds missed on practice data: {DV['missed']['before']} before "
            f"{hotfix[0]['id']}, {DV['missed']['after']} after."
        ),
        "note": FX["how"],
        "source": "SOURCE: AI Debt Tracker DESIGN.md P68–P73 · docs/v2_dev.md §9.6 · adt-w9-fixes.svg · figdata.json",
    }, "stagger", [
        {"at": "on 'fixed five causes'", "event": "Five cause rows stagger in, each carrying its defect id, what was wrong, and what it does now."},
        {"at": "on 'was not the one I planned for'", "event": "The planned-against-found pair lands: four fixes that did not move the grade, and the one that did."},
        {"at": "on 'Seventy of the eighty-three missed bonds'", "event": "The look-back row takes the accent and the concentration line lands under it."},
    ], intent="Five WRONG/NOW rows, because a fix is only legible as the difference between two behaviours. The accent is on P73 alone — the fix that was NOT in the plan — and the frame carries the planned-versus-found pair so the viewer can see that four reasonable fixes moved nothing. That is the week's method, not an anecdote."),
))

# ── B02 · PRACTICE DATA ───────────────────────────────────────────────────────
beats.append(beat(
    "B02", "PRACTICE DATA", "BODY",
    "On practice data the fixed version found ninety-six percent of the bonds, against "
    "eighty-six for last week's version and ninety-one for copying last quarter forward. "
    "Five points clear of the floor, and that interval does not touch zero. But this is "
    "where I made the fixes. It proves very little. The real test is data the tracker has "
    "never seen.",
    23,
    remotion("W9Dev", LOCAL, {
        "sparkLine": "Measured where the fixes were made.",
        "eyebrow": "AI DEBT TRACKER · PRACTICE DATA",
        # Ends on a noun, not a preposition: SHOW-LESS 8.9 reads a trailing "on" as a
        # string cut off at a character limit, and a dangling preposition is weaker
        # writing anyway. The subtitle under it still names the 95 development quarters.
        "title": "The fixes work where the fixes were made",
        "subtitle": DV["metric"],
        "rows": [{
            "label": r["label"], "note": r["note"], "hot": r["hot"],
            "recall": r["recall"], "recallS": pct(r["recall"]),
            "precisionS": pct(r["precision"]),
        } for r in DV["rows"]],
        "precisionLabel": "precision",
        "gainLabel": DV["vs_b0"]["name"],
        "gainS": f"{pts(DV['vs_b0']['point'])} points",
        "rangeS": f"{pts(DV['vs_b0']['lo'])} to {pts(DV['vs_b0']['hi'])}",
        "ciLabel": f"{pct(D_V2['recall'])} interval",
        "ciS": f"{pct(D_V2['lo'])} to {pct(D_V2['hi'])}",
        # The frame already carries a "bonds missed" kicker above this value, so the
        # string must not repeat the label. B01 has no kicker and keeps its own prefix.
        "missedS": (
            f"{DV['missed']['before']} before {hotfix[0]['id']}, "
            f"{DV['missed']['after']} after"
        ),
        "caveatLabel": "and this is why it proves little",
        "caveat": DV["caveat"],
        "note": "",
        "source": "SOURCE: AI Debt Tracker docs/v2_dev.md · adt-w9-dev.svg · figdata.json",
    }, "grow", [
        {"at": "on 'found ninety-six percent of the bonds'", "event": "The three recall bars grow on one scale, v2 in the accent and longest."},
        {"at": "on 'Five points clear of the floor'", "event": "The paired gain and its interval land beside the bars."},
        {"at": "on 'It proves very little'", "event": "The caveat lands across the foot of the frame, under the result it qualifies."},
    ], intent="Three bars on one scale, and a caveat that is NOT a footnote. The caveat band runs the width of the frame directly beneath the number it disqualifies, because this is the one result in the reel that looks best and means least. A frame that drew 96.2% large and put 'made on this data' in grey small type would be the exact misreading this beat exists to prevent."),
))

# ── B03 · FROZEN, THEN OPENED ONCE ────────────────────────────────────────────
beats.append(beat(
    "B03", "OPENED ONCE", "BODY",
    "Before that test I froze the code — fifty-three files, the same model, the same digest "
    "— and approved exactly one run. No fix was made on this data. Four hundred of four "
    "hundred quarters finished, zero crashes, thirty-one minutes. That is the whole "
    "discipline. You only get to open a test split once.",
    20,
    remotion("W9Freeze", LOCAL, {
        "sparkLine": "A test split is spent, not used.",
        "eyebrow": "AI DEBT TRACKER · THE FREEZE",
        "title": "Frozen first, then opened once",
        # FZ['once'] is the foot rule of this frame; it must not also be the subtitle.
        "subtitle": f"The tree was hashed and the single run approved on {FZ['approved']}.",
        "freezeLabel": "what was frozen",
        "freezeRows": [
            {"label": "files hashed into the freeze", "value": str(FZ["files"])},
            {"label": "the model", "value": FZ["model"]},
            {"label": "model digest", "value": "unchanged from version 1"},
            {"label": "runs approved", "value": "one"},
        ],
        "runLabel": "what the run did",
        "runRows": [
            {"label": "Quarters finished", "value": f"{FZ['quarters']} of {FZ['of']}", "hot": True},
            {"label": "Crashes", "value": str(FZ["crashes"]), "hot": False},
            {"label": "Wall time", "value": f"{FZ['minutes']} minutes", "hot": False},
            {"label": FZ["contract"]["label"], "value":
                f"{FZ['contract']['refused']} of {FZ['contract']['of']}", "hot": False},
        ],
        "fastNote": f"It took {FZ['minutes']} minutes because {FZ['why_fast']}.",
        "contractNote": (
            f"The output check refused {FZ['contract']['refused']} of "
            f"{FZ['contract']['of']} version 2 records. Version 1's run had "
            f"{FZ['contract']['v1_refused']} refused."
        ),
        "once": FZ["once"],
        "note": f"Recorded in {FZ['where']}.",
        "source": "SOURCE: AI Debt Tracker manifests/v2_freeze.json · docs/v2_test.md · figdata.json",
    }, "fill", [
        {"at": "on 'I froze the code'", "event": "The freeze record sets out on the left — files, model, digest, one approved run."},
        {"at": "on 'Four hundred of four hundred quarters finished'", "event": "The run's four counts fill on the right."},
        {"at": "on 'You only get to open a test split once'", "event": "The one-pass line lands across the foot."},
    ], intent="Two columns that must be read in order: what was fixed in place BEFORE the data was touched, and what happened when it was. The freeze is drawn first and larger, because the discipline is the claim here — the run's numbers mean nothing if the freeze came after them. The 0-of-400 refusal is deliberately NOT given the accent: it is the week's only unambiguously better number and it is not the headline."),
))

# ── B04 · UNSEEN DATA ─────────────────────────────────────────────────────────
beats.append(beat(
    "B04", "UNSEEN DATA", "BODY",
    "On the four hundred held-back quarters, version two found seventy-nine percent of the "
    "bonds, up from seventy-four. Paired on the same quarters that is five points, and the "
    "range runs from two to nine. It does not touch zero, so the gain is real. Copying last "
    "quarter forward still finds ninety-two. Better — and still not the best.",
    23,
    remotion("W9Test", LOCAL, {
        "sparkLine": "Both of these are shown.",
        "eyebrow": "AI DEBT TRACKER · WHAT THE RUN WILL SUPPORT",
        "title": "A gain that is shown, under a floor that is also shown",
        "subtitle": f"Paired differences in recall points, on {TS['graded_n']} graded quarters · {TS['intervals']}",
        "scaleMin": TS["scale"]["min"],
        "scaleMax": TS["scale"]["max"],
        "zeroLabel": TS["zero_label"],
        "bands": [{
            "name": b["name"], "point": b["point"], "lo": b["lo"], "hi": b["hi"],
            "hot": b["hot"], "read": b["read"],
            "pointS": pts(b["point"]),
            "rangeS": f"{pts(b['lo'])} to {pts(b['hi'])}",
        } for b in (GAIN, FLOOR)],
        "ladderLabel": TS["metric"],
        "ladder": [{"label": r["label"], "note": r["note"], "hot": r["hot"],
                    "recall": r["recall"], "recallS": pct(r["recall"])}
                   for r in TS["rows"]],
        "verdict": TS["verdict"],
        "shown": TS["shown"],
        # The precision pair that used to open this note is B07's whole subject
        # (91.0% -> 89.1%, -2.0 points), so on B04 it was a duplicate paying for
        # itself in words. GATE T §8.5 caps a card's prose at 12 words; what only
        # lives here is the population caveat, so that is all this note now carries.
        "note": (
            f"{TS['td_label']}: {T_V2['td']} of {TS['td_of']} — {TS['td_note']}."
        ),
        "source": "SOURCE: AI Debt Tracker docs/v2_test.md · adt-w9-test.svg · figdata.json",
    }, "diverge", [
        {"at": "on 'up from seventy-four'", "event": "The gain interval draws, entirely to the right of the zero line."},
        {"at": "on 'It does not touch zero'", "event": "The zero rule holds clear of both end caps."},
        {"at": "on 'Better — and still not the best'", "event": "The floor interval opens on the opposite side and the two verdicts land together."},
    ], intent="SHOW-DON'T-TELL, and the frame the reel turns on. TWO RANGES ON ONE SIGNED SCALE, pointing in opposite directions and neither one touching zero: the gain on the right, the gap to the floor on the left. These are RANGES, not bars from an origin — the point estimate is a tick inside its range, because a filled bar would read as a magnitude. The four-rung ladder sits beneath so the ordering v1 < v2 < B0 < B1 is a length as well as a set of numbers."),
))

# ── B05 · THE TWO GROUPS ──────────────────────────────────────────────────────
beats.append(beat(
    "B05", "WHERE IT HOLDS", "BODY",
    "It is not the same story everywhere. On the twenty-five A I companies it was built on, "
    "ninety-three percent against eighty-nine — and that interval crosses zero, so it is "
    "level with copying forward, not ahead of it. On the seventy-five companies it had "
    "never read, seventy-six against ninety-two. Sixteen points behind, and that one does "
    "not cross zero.",
    23,
    remotion("W9Groups", LOCAL, {
        "sparkLine": "Level is not ahead.",
        "eyebrow": "AI DEBT TRACKER · THE TWO HALVES OF THE SPLIT",
        "title": "Where it caught up, and where it did not",
        "subtitle": GR["metric"],
        "groups": [{
            "label": r["label"], "note": r["note"],
            "v2": r["v2"], "v2S": pct(r["v2"]),
            "b0": r["b0"], "b0S": pct(r["b0"]),
            "v1": r["v1"], "v1S": pct(r["v1"]),
            "pointS": pts(r["point"]),
            "rangeS": f"{pts(r['lo'])} to {pts(r['hi'])}",
            "crosses": r["crosses"], "verdict": r["verdict"],
        } for r in GR["rows"]],
        "v2Label": "v2",
        "b0Label": "B0 carry forward",
        "v1Label": "v1, last week",
        "crossesNote": GR["crosses_note"],
        "wasNote": GR["was"],
        "note": READING,
        "source": "SOURCE: AI Debt Tracker docs/v2_test.md · adt-w9-test.svg · figdata.json",
    }, "stagger", [
        {"at": "on 'ninety-three percent against eighty-nine'", "event": "The AI-25 pair draws, close together, its interval marked as crossing zero."},
        {"at": "on 'seventy-six against ninety-two'", "event": "The second pair opens a visible gap the other way."},
        {"at": "on 'does not cross zero'", "event": "The two verdict chips land, one per group — and they say different things."},
    ], intent="Two pairs of bars, each carrying its own paired interval and its own verdict chip, with last week's v1 figure ghosted behind so the movement is visible. The two verdicts DIFFER and that is the beat. The AI-25 point estimate is ABOVE the baseline while its interval crosses zero, which makes 'better' the single most tempting wrong word in the reel; the chip must read LEVEL and never ahead."),
))

# ── B06 · WHERE THE GAIN CAME FROM ────────────────────────────────────────────
beats.append(beat(
    "B06", "WHERE THE GAIN CAME FROM", "BODY",
    "Where did the gain come from? Seven companies, and none of them got worse. Gilead, "
    "seventy-four more bonds matched. Carnival, forty-three — those two from the reading "
    "fixes. Oracle, thirty-six, and Intel, thirty-three, from the annual-report look-back. "
    "Those four are nearly all of it. Nothing else moved by more than six.",
    21,
    remotion("W9Gains", LOCAL, {
        "sparkLine": "Seven companies. None got worse.",
        "eyebrow": "AI DEBT TRACKER · THE SOURCE OF THE CHANGE",  # 8.9: no trailing "FROM"
        "title": f"{GN['companies']} companies gained bonds. None lost any.",
        "subtitle": GN["metric"],
        "rows": [{"label": r["label"], "n": r["n"], "why": r["why"], "hot": r["hot"],
                  "nS": cnt(r["n"])} for r in GN["rows"]],
        "headline": (
            f"{', '.join(r['label'] for r in GN['rows'][:4])} are "
            f"{sum(r['n'] for r in GN['rows'][:4])} of the "
            f"{sum(r['n'] for r in GN['rows'])} bonds gained."
        ),
        "lookbackLabel": f"{hotfix[0]['id']} — the annual-report look-back",
        "lookbackS": (
            f"{GN['rows'][2]['label']} {cnt(GN['rows'][2]['n'])} and "
            f"{GN['rows'][3]['label']} {cnt(GN['rows'][3]['n'])}"
        ),
        "readingLabel": "the reading fixes",
        "readingS": (
            f"{GN['rows'][0]['label']} {cnt(GN['rows'][0]['n'])} and "
            f"{GN['rows'][1]['label']} {cnt(GN['rows'][1]['n'])}"
        ),
        "restS": (
            f"The other {len(GN['rows']) - 4} companies add "
            f"{cnt(sum(r['n'] for r in GN['rows'][4:]))} between them."
        ),
        "note": "",
        "source": "SOURCE: AI Debt Tracker docs/v2_test.md “Where the change came from” · adt-w9-gains.svg · figdata.json",
    }, "grow", [
        {"at": "on 'Seven companies, and none of them got worse'", "event": "Seven bars grow from a shared zero, all of them to the same side."},
        {"at": "on 'those two are the annual-report look-back'", "event": "Oracle and Intel are bracketed to the look-back; Gilead and Carnival to the reading fixes."},
        {"at": "on 'Nothing else moved by more than six'", "event": "The remaining three are summed at the foot."},
    ], intent="A ranked ledger of seven signed values that all point the same way — the frame's own shape is the claim 'none got worse', so a zero rule is drawn and nothing crosses it. The two causes are bracketed onto the bars rather than listed separately, so the viewer reads WHICH FIX produced WHICH gain without being asked to hold a key in their head."),
))

# ── B07 · WHAT IT COST ────────────────────────────────────────────────────────
beats.append(beat(
    "B07", "WHAT IT COST", "BODY",
    "The gain was not free. Precision fell two points, and that interval does not cross "
    "zero either. Most of it is one company. From Hertz's annual report the tracker took "
    "the notes that finance its rental cars — fifty-nine bonds the answer key does not "
    "hold. They are real debt, but not what this tracker is graded on. I decided they are "
    "out of scope, and logged it to fix next.",
    25,
    remotion("W9Scope", LOCAL, {
        "sparkLine": "Scope is decided by a person.",
        "eyebrow": "AI DEBT TRACKER · WHAT THE FIX COST",
        "title": "The look-back took more than the answer key holds",
        "subtitle": COST["name"],
        "costLabel": "precision, v1 → v2",
        "costFromS": pct(T_V1["precision"]),
        "costToS": pct(T_V2["precision"]),
        "costPointS": f"{pts(COST['point'])} points",
        "costRangeS": f"{pts(COST['lo'])} to {pts(COST['hi'])}",
        "costRead": COST["read"],
        "whoLabel": GN["cost"]["who"],
        "matchedS": f"{cnt(HERTZ['n'])} bonds matched",
        "extraS": f"{cnt(GN['cost']['n'])} {GN['cost']['label']}",
        "what": GN["cost"]["what"],
        "othersS": f"{GN['cost']['others']['who']} add {GN['cost']['others']['n']} more.",
        "keyLine": GN["cost"]["key"],
        "realLine": GN["cost"]["real"],
        "decisionLabel": f"my decision, {SC['when']}",
        "decision": SC["decision"],
        "loggedS": f"Logged as {SC['logged']} for the next version. {SC['stands']}",
        "lesson": SC["lesson"],
        "note": f"{SCOPE_CALL} Recorded in {GT['where']}.",
        "source": "SOURCE: AI Debt Tracker docs/v2_test.md · FRICTIONAL.md · DESIGN.md P75 · figdata.json",
    }, "split", [
        {"at": "on 'Precision fell two points'", "event": "The precision drop draws as a signed interval, clear of zero on the low side."},
        {"at": "on 'fifty-nine bonds the answer key does not hold'", "event": "Hertz's two numbers set beside each other — 2 matched, 59 the key does not hold."},
        {"at": "on 'I decided they are out of scope'", "event": "The decision lands as a dated, first-person record, not as a result."},
    ], intent="The honest half of the week. The precision drop is drawn with the SAME interval grammar as the recall gain on B04, because reporting one as shown and the other as noise would be choosing which interval to believe by whether it flattered the result. Hertz's +2 matched against +59 unmatched is the whole shape of the scope problem on one line, and the decision below it is explicitly the author's judgment, dated, and NOT a measurement."),
))

# ── B08 · LIMITS ──────────────────────────────────────────────────────────────
beats.append(beat(
    "B08", "LIMITS", "BODY",
    "What this week does not show. One test pass, so nothing here can be tuned on. Practice "
    "data promised ten points and the test gave five — that is what practice data does. The "
    "biggest gap left is still the starting record on companies outside A I: six hundred "
    "and twenty-six bonds. I reviewed every result and cleared the week's check.",
    22,
    remotion("W9Limits", LOCAL, {
        "sparkLine": "What the week does not show.",
        "eyebrow": "AI DEBT TRACKER · THE LIMITS",
        "title": "Every claim above, and the limit that narrows it",
        "subtitle": "",
        "pairs": [
            {"claim": f"bonds found {pct(T_V2['recall'])}", "limit": LM["one_pass"], "hot": True},
            {"claim": f"the gain, {pts(GAIN['point'])} points", "limit": LM["dev_promised"], "hot": False},
            {"claim": f"precision {pct(T_V2['precision'])}", "limit": LM["precision"], "hot": False},
            {"claim": "level on the AI-25", "limit": GR["crosses_note"], "hot": False},
            {"claim": f"{RM['n']} bonds still missing", "limit": LM["remaining"], "hot": False},
            {"claim": f"out of scope ({SC['logged']})", "limit": f"{SCOPE_CALL} {LM['p75']}", "hot": False},
            {"claim": "the ablations", "limit": LM["ablations"], "hot": False},
            {"claim": "the ledger values", "limit": JUDGMENTS["note"], "hot": False},
        ],
        "gateLabel": "the week's gate record",
        # The state slot holds ONE token, set large in the mono display face. A whole
        # sentence there wraps past the box and swamps its label — who cleared the gate,
        # and when, belong in the note below it. Weeks 5-8 carry the same rule.
        "gateState": GATE_RECORD["state"],
        # The note's own first sentence is already in the first person and already says
        # who cleared the gate, so GATE_RECORD['by'] is NOT repeated here — it would read
        # as a second, third-person clearance. The citation is bracketed once: figdata's
        # `where` must therefore stay free of its own parentheses.
        "gateNote": f"{GATE_RECORD['note']} {TAG_NOT_MADE} "
                    f"({NOT_IN_FIGDATA} — recorded in {GATE_RECORD['where']}.)",
        "openLabel": "still open",
        "openS": LM["open"],
        "nextLabel": "next",
        "next": [NX["what"], NX["detail"], NX["then"]],
        "note": "",
        "source": "SOURCE: narration_script.md notes · FRICTIONAL.md · report.md §9 · manifests/week9_gate.json · figdata.json",
    }, "stagger", [
        {"at": "on 'One test pass'", "event": "The claim/limit pairs stagger in, the one-pass limit in the accent."},
        {"at": "on 'that is what practice data does'", "event": "The dev-against-test line lands."},
        {"at": "on 'cleared the week's check'", "event": "The gate record is drawn as the largest object on the frame."},
    ], intent="Eight claim/limit pairs, a boxed gate record and the next steps. The one-pass limit takes the ACCENT because it binds every number in the reel. OUTRO-adjacent — the reel ends on its own limits, as every episode in this series does."),
))

# ── B09 · VERDICT ARTIFACT ────────────────────────────────────────────────────
beats.append(beat(
    "B09", "VERDICT", "BOOKEND",
    "So: five fixes, made on practice data only. Frozen, then four hundred quarters opened "
    "once, with zero crashes. Bonds found rose from seventy-four percent to seventy-nine — "
    "a gain of five points that does not cross zero. Precision fell two. On the twenty-five "
    "A I companies it is now level with copying last quarter forward. On the other "
    "seventy-five it is still sixteen points behind.",
    27,
    remotion("ClaudeVerdictArtifact", "proven-core/ClaudeVerdictArtifact", {
        "artifactTitle": SEGMENT,
        "artifactHeading": "What week 9 measured, and what it is allowed to claim",
        # The card has NO fixed height: it grows with its content and is centred, so a
        # long finding pushes it past the title-safe top edge. Six findings overflowed it
        # outright; five long ones still bled. These are the five, written tight.
        "artifactLines": [
            f"THE FIXES. {FX['n']} causes, on the {DV['quarters']} practice quarters "
            f"only. The plan's four (P68, P69, P70, P72) left dev recall at "
            f"{pct(D_V1['recall'])}; sorting by cause found {hotfix[0]['id']}, the "
            f"annual-report look-back, holding {FX['concentration']['bonds']} of the "
            f"{FX['concentration']['of']} missed bonds. Dev recall rose to "
            f"{pct(D_V2['recall'])}.",
            f"THE FREEZE. {FZ['files']} files hashed, {FZ['model_note']}, one run "
            f"approved {FZ['approved']}. {FZ['quarters']} of {FZ['of']} quarters, "
            f"{FZ['crashes']} crashes, {FZ['minutes']} minutes, run once. The output "
            f"check refused {FZ['contract']['refused']} (v1: "
            f"{FZ['contract']['v1_refused']}).",
            f"BOTH HALVES ARE SHOWN. Bonds found {pct(T_V1['recall'])} → "
            f"{pct(T_V2['recall'])}, paired {pts(GAIN['point'])} ({pts(GAIN['lo'])} to "
            f"{pts(GAIN['hi'])}) — clear of zero. And v2 − B0 is {pts(FLOOR['point'])} "
            f"({pts(FLOOR['lo'])} to {pts(FLOOR['hi'])}) — also clear of zero. "
            f"{TS['verdict']}",
            f"THE COST. Precision {pct(T_V1['precision'])} → {pct(T_V2['precision'])}, "
            f"paired {pts(COST['point'])} ({pts(COST['lo'])} to {pts(COST['hi'])}) — "
            f"clear of zero. Mostly {GN['cost']['who']}: {cnt(HERTZ['n'])} matched "
            f"against {cnt(GN['cost']['n'])} the answer key does not hold. Out of scope "
            f"by my decision, logged {SC['logged']}; the result stands as it ran.",
            f"WHERE NO GAIN IS SHOWN. AI-25: {pct(G_AI['v2'])} vs {pct(G_AI['b0'])}, "
            f"{pts(G_AI['point'])} ({pts(G_AI['lo'])} to {pts(G_AI['hi'])}) — crosses "
            f"zero, {G_AI['verdict']}. The other 75: {pct(G_OTHER['v2'])} vs "
            f"{pct(G_OTHER['b0'])}, {pts(G_OTHER['point'])} — clear of zero. One test "
            f"pass; nothing here can be tuned on.",
        ],
    }, "stagger", [
        {"at": "on each spoken clause", "event": "One finding staggers in per clause."},
    ], intent="Judgment beat — the artifact page IS the point (ILLUSTRATE LAW carve-out). FIVE findings, in the order the reel argued them: the fixes, the freeze, the two halves of the framing together, what it cost, and the subgroup where no gain is shown. Six findings overflowed the card and the last one was cut off mid-sentence; the gain and the floor belong in one finding anyway, because neither is honest without the other."),
))

# ── B10 · HANDOFF ─────────────────────────────────────────────────────────────
beats.append(beat(
    "B10", "HANDOFF", "BOOKEND",
    "Your turn. If you are about to fix what your system got wrong, sort every failure by "
    "cause before you fix anything — the cause that matters is usually not the one you "
    "planned for. Make the fixes on practice data only. Freeze. Run the real test once. And "
    "measure what the fix cost you, not only what it won.",
    20,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": "Your turn.",
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Before I fix anything: classify every failure my system still makes by its "
            "cause, by code, and show me the counts. Then let me fix only the top causes, "
            "on development data. Freeze it, run my held-back test set once, and report "
            "what the fix COST as well as what it won — both with intervals."
        ),
        "runningText": "paste this into Claude…",
        "folderLabel": HANDLE,
        "modelLabel": "Opus 5",
        "effortLabel": "High",
        "output": [],
    }, "type-on", [
        {"at": "on 'sort every failure by cause before you fix anything'", "event": "The handoff prompt types in."},
        {"at": "on 'not only what it won'", "event": "It rests, unanswered — the viewer runs it."},
    ], intent="HANDOFF LAW. Typing is the motion and is legal here (one of exactly two typing beats). The prompt asks for what this week actually taught: classify before you fix, and measure the cost beside the gain."),
))

# ── B11 · OUTRO ───────────────────────────────────────────────────────────────
beats.append(beat(
    "B11", "OUTRO", "BOOKEND",
    "Fixing the agent's mistakes and testing it again. Week nine of the A I Debt Tracker.",
    9,
    remotion("ClaudeTitleOutro", "proven-core/ClaudeTitleOutro", {
        "title": SEGMENT,
        "handle": HANDLE,
        "subline": f"week {WK['n']} · the AI Debt Tracker",
    }, "fade", [
        {"at": "on the title", "event": "Title restate, poster-style."},
    ], intent="OUTRO LAW: title restate, handle, nothing that moves."),
))

META = {
    "title": SEGMENT,
    "slug": SLUG,
    "topic": KICKER,
    "topic_note": "Slot-1 kicker is the FIXED claude-hai series name (runtime/qc/brand_labels.json, GATE L rule 7) — never a per-video guess.",
    "register": "Pragmatist",
    "audience": "Humanitarians AI",
    "brand": "claude-hai",
    "engine": "kokoro",
    "voice_kokoro": "am_onyx",
    "voice_policy": "persistent",
    "voice_policy_note": (
        "The fellow's persistent Kokoro narrator for the whole series — am_onyx, unchanged "
        "since week 0 and pinned above by voice_kokoro. The value is 'persistent' rather "
        "than 'persistent-fellow-selected' because the latter is the marker for a FELLOW'S "
        "VIDEO REPORT: a reel whose B04 is the fellow's own recorded footage and whose "
        "B05/B06 carry Professor Bear's notes. This reel is an ai-explainer and has "
        "neither — B04, B05 and B06 are ordinary generated body beats — so that marker "
        "would describe a shape this reel does not have. The narrator is still gated: see "
        "approvals.voice below."
    ),
    "voice_approval": "APPROVED",
    "approvals": {
        "voice": {
            "status": "approved",
            "reviewer_type": "human",
            "reviewed_by": "Om Mali",
            "reviewed_at": "2026-12-11T09:00:00-05:00",
            "subject_sha256": "9fbee75cc6f2e9898f416028987763bde5975fea9179425289a870171991c85e",
            "subject_note": (
                "sha256 of {'engine': 'kokoro', 'voice': 'am_onyx'} — the persistent "
                "narrator of every week of this series. Recorded on the author's explicit "
                "instruction of 2026-12-11."
            ),
        },
    },
    "palette": "claude",
    "style_preset": "claude",
    "ground": "#FAF9F5",
    "greeting": GREETING,
    "greeting_note": "hello lexicon: Turkish. HAI persona takes only the shortest cues (Hi · Ola · Hej · Ciao · Hallo · Salut · Ahoj · Szia · Tere · Moi · Hoi · Labas · Salve · Sveiki · Zdravo · Merhaba · Jambo · Bula · Kia ora). Rotate; never repeat a language. Week 8 used Labas (Lithuanian); Merhaba is Turkish and unused.",
    "aspect_ratio": "16:9",
    "fps": 24,
    "lead_silence_s": 0.4,
    "note": (
        "ai-explainer / claude-hai. AI Debt Tracker WEEK 9. ILLUSTRATE LAW: the Claude UI "
        "appears at B00 (cold open, answered), B09 (verdict artifact), B10 (handoff) and "
        "B11 (outro) only — every body beat illustrates its concept as a native animated "
        "Remotion scene (REBUILD LAW). The four source PNGs and their SVG sources are "
        "REFERENCE in this folder, never slotted as media. The script's five body sections "
        "become eight body beats: 0:15 is B01; 0:42 is B02; the first sentence of 1:04 "
        "becomes its own beat (B03), because the freeze is what makes every number after "
        "it admissible and it would be lost as a subordinate clause; the rest of 1:04 "
        "splits into the paired result (B04) and the two company groups (B05); 1:34 splits "
        "into where the gain came from (B06) and what it cost (B07), because the gains "
        "ledger and the scope decision are different claims with different warrants; and "
        "the closing on-camera section becomes a limits beat. SIX THINGS NOT TO GET WRONG: "
        "the gain interval is clear of zero so the reel IS entitled to say the fixes "
        "worked; the floor interval is ALSO clear of zero so it must say in the same "
        "breath that the tracker still loses; on the 25 AI companies the interval CROSSES "
        "zero, so the word is 'level with', never 'better than'; precision FELL by an "
        "equally clear interval and that is reported as a shown cost, not as noise; "
        "practice data promised +10.5 and the test gave +5.3, and B02 says so on the frame "
        "that shows the practice number; and Hertz's 59 extra bonds are out of scope BY "
        "THE AUTHOR'S DATED DECISION, not by a measurement."
    ),
}

sheet = {"metadata": META, "beats": beats}

body = [b for b in beats if b["beat_id"] not in ("B00", "B09", "B10", "B11")]
words = {b["beat_id"]: len(b["narration_text"].split()) for b in beats}
lo = min(words[b["beat_id"]] for b in body)
hi = max(words[b["beat_id"]] for b in body)
# 45-72, the band weeks 2-8 settled on. The author's script sets a 318-word target for six
# sections, which twelve beats cannot carry; the reel keeps the series structure and spends
# as few words per beat as the evidence allows. See BUILD-LOG.md.
assert 45 <= lo and hi <= 72, f"body beat word budget 45-72 violated: {lo}-{hi}"
assert len(body) == 8 and len(beats) == 12

# The two typing beats are B00 and B10 and no others (ILLUSTRATE LAW).
typing = [b["beat_id"] for b in beats if b["shot"]["motion"] == "type-on"]
assert typing == ["B00", "B10"], f"typing beats must be exactly B00 and B10, got {typing}"

# Every body beat is a reel-local scene; no body beat borrows the Claude UI.
assert all(b["shot"]["remotion"]["provenance"] == LOCAL for b in body), (
    "ILLUSTRATE LAW: every body beat is a native scene, not a Claude-UI frame"
)

# Every reel-local pattern is distinct — a repeated id would mean two beats rendering the
# same composition with different props and one of them being mistaken for the other.
pats = [b["shot"]["remotion"]["pattern"] for b in body]
assert len(set(pats)) == len(pats), f"duplicate reel-local pattern: {pats}"

blob = json.dumps(sheet, ensure_ascii=False)
# The subgroup verdict must survive into the sheet, and the overclaim must never enter it.
assert "no difference shown" in blob, "the AI-25 subgroup's verdict must reach the sheet"
assert "level with" in blob, "'level with' is the only sentence the AI-25 interval allows"
# These are the sentences this week may NOT make. v2 - B0 is clear of zero on the high
# side overall and on the other-75, and crosses zero on the AI-25. The tracker beats the
# floor nowhere.
for forbidden in ("better than copying", "beats the baseline", "beat the baseline",
                  "ahead of copying", "outperforms", "beats carry forward"):
    assert forbidden not in blob.lower(), (
        f"FORBIDDEN CLAIM {forbidden!r}: v2 − B0 is {FLOOR['point']} points, clear of "
        f"zero on the high side. The tracker does not beat the floor anywhere."
    )

if "--check" in sys.argv:
    print("[adt-w9] all assertions pass")
    sys.exit(0)

out = HERE / "beat_sheet.json"
out.write_text(json.dumps(sheet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"[adt-w9] wrote {out}  — {len(beats)} beats")
print("[adt-w9] narration words: " + " ".join(f"{k}={v}" for k, v in words.items()))
print(f"[adt-w9] body beats {lo}-{hi}w (band 45-72), total {sum(words.values())}w")
print(f"[adt-w9] derived: {FX['n']} fixes, accent {hotfix[0]['id']} · dev "
      f"v1 {pct(D_V1['recall'])} -> v2 {pct(D_V2['recall'])} "
      f"({pts(DV['vs_v1']['point'])}) vs B0 {pct(D_B0['recall'])} "
      f"({pts(DV['vs_b0']['point'])}, {pts(DV['vs_b0']['lo'])} to {pts(DV['vs_b0']['hi'])}) · "
      f"freeze {FZ['files']} files, {FZ['quarters']}/{FZ['of']}, {FZ['crashes']} crashes, "
      f"{FZ['minutes']}min, refused {FZ['contract']['refused']} (v1 "
      f"{FZ['contract']['v1_refused']}) · test v1 {pct(T_V1['recall'])} -> v2 "
      f"{pct(T_V2['recall'])}; GAIN {pts(GAIN['point'])} ({pts(GAIN['lo'])} to "
      f"{pts(GAIN['hi'])}) CLEAR OF ZERO = shown · FLOOR v2-B0 {pts(FLOOR['point'])} "
      f"({pts(FLOOR['lo'])} to {pts(FLOOR['hi'])}) CLEAR OF ZERO = still not the best · "
      f"precision {pct(T_V1['precision'])} -> {pct(T_V2['precision'])} "
      f"({pts(COST['point'])}, {pts(COST['lo'])} to {pts(COST['hi'])}) COST SHOWN · "
      f"AI-25 {pts(G_AI['point'])} ({pts(G_AI['lo'])} to {pts(G_AI['hi'])}) CROSSES ZERO "
      f"= {G_AI['verdict']} · other-75 {pts(G_OTHER['point'])} clear of zero · gains "
      f"{'+'.join(str(r['n']) for r in GN['rows'])} across {GN['companies']}, "
      f"{GN['worse']} worse · {GN['cost']['who']} {cnt(GN['cost']['n'])} off-key -> "
      f"{SC['logged']} · gate {GATE_RECORD['state']}")
