#!/usr/bin/env python3
"""
build_beat_sheet.py — AI Debt Tracker, WEEK 7: Freezing v1 and running the dev window
unattended.

Writes beat_sheet.json with EVERY on-screen figure injected from figdata.json. No number is
typed into a scene or into a beat sheet by hand.

THE FRAMING ASSERTION of this reel is that A CLEAN RUN IS NOT A CORRECT RUN. The engineering
worked: 95 of 95 quarters finished, 0 crashes, 70 minutes, nobody watching. Two things sit
underneath that, and the reel refuses to let the headline cover either.

FIRST, the contract refused one record. TeraWulf's September 2024 total debt came out at
MINUS $111.16 m, because three loan repayments were subtracted past what was owed. The build
asserts the refused count is strictly less than the total AND that the refused figure is
NEGATIVE. A negative debt is the kind of wrong a contract can see; the author counts that
half of the check as NOT MET, and so does the reel. If company records ever validated 95 of
95, B03 and B04 would both be announcing something that did not happen.

SECOND, and this is the one most likely to be reported wrongly: v1's recall is LOWER than
week 6's — 85.8% against 90.1% — and the paired interval runs from -20.6 to +10.0. It
CONTAINS ZERO. The honest sentence is "no difference shown", not "worse" and not "better".
The build asserts BOTH halves: the point estimate must be below week 6's, AND the interval
must straddle zero. If the interval ever stopped containing zero, B05 and B06 would have to
be rewritten, because the reel would then be entitled to a claim it currently is not.

A THIRD holds the opening reader's result, which is the week's one unambiguous gain: recall
89.7% -> 96.8% and total debt within 2% 37 -> 52 of 76, all three fixes code, no prompt
changed. It is asserted to be a rise, and the frame carries the caveat that it was tuned on
the same data it is measured on.

A FOURTH keeps total debt honest. v1 lands 32 of 79 against week 6's 26 — better — and
against B0's 40 — still behind. Both comparisons are asserted so the frame can never show
the rise without the shortfall.

A FIFTH holds the arithmetic of the refused record: opening minus repayments must reproduce
the reported figure to within rounding, or B04's derivation is not an explanation.

FOUR CLAIMS ARE NOT MEASURED in figdata.json. They come from narration_script.md,
FRICTIONAL.md and the project manifests, are passed as named constants below, and every
screen that uses one says where it came from:
  · GATE_RECORD  — the week is CLEARED by Om Mali after manual review (recorded 2026-12-05)
  · JUDGMENTS    — which rows are instruments is qwen3:4b's judgment, reviewed by Om
  · V1_IS        — what the freeze actually contains, read from manifests/v1_freeze.json
  · TAG_NOT_MADE — the v1 git tag is the author's to make, and is not made yet

ORACLE START IS DELIBERATELY ON NO FIGURE. narration_script.md says so in as many words.
B05 shows v1, week 6 agent start and B0 only. Do not add a fourth row.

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

RD = FIG["reader"]
FZ = FIG["freeze"]
UN = FIG["unattended"]
RF = FIG["refused"]
CM = FIG["compare"]
IV = FIG["interval"]
QS = FIG["questions"]
LM = FIG["limits"]
GT = FIG["gate"]
JG = FIG["judgments"]
NX = FIG["next"]

R_REC = RD["recall"]
R_PRE = RD["precision"]
R_TD = RD["totaldebt"]
C_REC = CM["recall"]
C_PRE = CM["precision"]
C_TD = CM["totaldebt"]
IV_REC = IV["bands"][0]
IV_PRE = IV["bands"][1]
IV_B0 = IV["bands"][2]


def pct(x):
    return f"{x * 100:.1f}%"


def pts(x):
    # A signed quantity that will be DRAWN, never spoken. Python's format gives an ASCII
    # hyphen-minus; B04's display figure already carries a true minus (U+2212), and B09
    # puts both on one frame. One operator, one character. No caller of this feeds
    # narration_text, so the Kokoro audio is untouched by this.
    return f"{x:+.1f}".replace("-", "−")


# ── ASSERTIONS ────────────────────────────────────────────────────────────────
# FIRST — the unattended run finished clean, and the contract did NOT.
assert UN["rows"][0]["got"] == UN["rows"][0]["of"] == 95, "95 of 95 episodes is the headline"
assert UN["crashes"] == 0, "0 crashes is the headline"
assert UN["rows"][1]["got"] < UN["rows"][1]["of"], (
    "THE REFUSAL MUST EXIST. If company records ever validate 95 of 95 there is no refused "
    "record, and B03's 'that half is not met' and the whole of B04 are announcing something "
    "that did not happen."
)
assert UN["rows"][2]["got"] == UN["rows"][2]["of"], "sector records passed, 12 of 12"

# SECOND — the refused number is IMPOSSIBLE, not merely wrong, and the arithmetic explains it.
assert RF["reported"] < 0, (
    "B04's entire point is that a contract can catch a number that cannot be true. A debt "
    "that is not negative is not that kind of number."
)
assert abs((RF["opening"] - RF["repaid"]) - RF["reported"]) < 0.1, (
    "opening minus repayments must reproduce the reported figure to within rounding, or "
    "B04's three lines are not a derivation of it"
)
assert RF["repaid"] > RF["opening"], "subtracted PAST what was owed — that is the bug"

# THIRD — FRAMING, half one: v1's recall point estimate really is lower.
assert C_REC["v1"] < C_REC["w6"], (
    "FRAMING half one: v1's recall is lower than week 6's on the day. If it ever rose, B05 "
    "and B06 would be describing a fall that did not happen."
)
# FRAMING, half two: and the interval CONTAINS ZERO, so nothing is shown.
for band in IV["bands"]:
    assert band["lo"] < 0 < band["hi"], (
        f"FRAMING half two: {band['name']} must straddle zero. The reel says 'no difference "
        f"shown'. An interval clear of zero would entitle it to a claim it does not make."
    )
    assert band["lo"] < band["point"] < band["hi"], f"{band['name']}: point outside interval"
assert IV_REC["point"] < 0 and IV_PRE["point"] < 0, "both point estimates are below week 6"

# FOURTH — the opening reader is the week's one clean gain.
assert R_REC["after"] > R_REC["before"], "the opening reader's recall rose"
assert R_PRE["after"] > R_PRE["before"], "and so did its precision"
assert R_TD["after"] > R_TD["before"], "and total debt within 2% rose"
assert R_TD["after"] <= R_TD["of"] and R_TD["before"] <= R_TD["of"]
assert len(RD["fixes"]) == 3, "three fixes, all code"

# FIFTH — total debt is better than last week AND still behind the baseline. Both, always.
assert C_TD["v1"] > C_TD["w6"], "total debt improved on week 6"
assert C_TD["v1"] < C_TD["b0"], (
    "and is STILL BEHIND carrying forward. A frame that showed the rise without the "
    "shortfall would be claiming v1 had caught the baseline."
)

# FIFTH-B — the two "total debt within 2%" measures must never be relabelled as each other.
# B01 is the opening reader against the report in front of it (76 gradable opening reports);
# B05 is the tracker at the end of the quarter (79 quarters). Same words, different measure.
assert R_TD["of"] != C_TD["of"], "76 and 79 are different populations; a shared denominator would mean one of them is mislabelled"
assert R_TD["label"] != C_TD["name"], "the two total-debt measures must not carry the same label"

# SIXTH — the question arithmetic has to close, or the counts are decorative.
assert QS["settled"] + QS["open"] == QS["questions"], "43 + 31 = 74"
assert QS["found"] + QS["still_open"] == QS["exits"], "5 + 13 = 18"
assert QS["flagged"] < QS["wrong"] - QS["flagged"], (
    "most wrong episodes are NOT flagged — 15 of 47. The beat is about what gets through."
)

# SEVENTH — oracle start is on no figure, by the author's own instruction.
assert "oracle" not in json.dumps(CM["rows"]).lower(), (
    "narration_script.md: 'oracle start is on no figure.' B05 shows v1, week 6 and B0 only."
)

# ── NAMED CONSTANTS — not measured, and every frame that uses one says so ─────
GATE_RECORD = {
    "state": GT["state"],
    "by": GT["by"],
    "where": GT["where"],
    "note": GT["note"],
}
JUDGMENTS = {"note": JG["note"]}
V1_IS = {"manifest": FZ["manifest"], "files": FZ["files"], "parts": FZ["parts"]}
TAG_NOT_MADE = FZ["tag"]
NOT_IN_FIGDATA = "Not measured in figdata.json"

HANDLE = "@HumanitariansAI"
SEGMENT = "Freezing v1 and Running the Dev Window Unattended"
SLUG = "freezing-v1-and-running-the-dev-window-unattended"
KICKER = "Irreducibly Human"     # GATE L rule 7 — the FIXED claude-hai series name
GREETING = "Kia ora, HAI"        # Maori. Never repeats a language; see metadata note.


def sentence_case(text: str) -> str:
    """Uppercase the first letter ONLY.

    str.capitalize() also lowercases everything after it, which turns proper nouns like
    B0 and TeraWulf into b0 and terawulf on the frame. GATE V passes a case-folded
    proper noun. (Week 6, B01.)
    """
    return text[:1].upper() + text[1:]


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


LOCAL = "reel-local/FreezingV1"
beats = []

# ── B00 · COLD OPEN ───────────────────────────────────────────────────────────
beats.append(beat(
    "B00", "COLD OPEN", "BOOKEND",
    "Hi, I'm Om Mali. This video is about freezing my A I debt tracker as version one and "
    "leaving it to run every development quarter on its own, overnight, with nobody "
    "watching. This is week seven of the A I Debt Tracker. It did not crash. The new safety "
    "check caught one impossible number — and that matters more than the clean run does.",
    21,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": GREETING,
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Freeze the tracker as version one. Run every development quarter unattended, "
            "four companies at a time. Compute the debt signals, write a contract they have "
            "to pass, and tell me what the contract refuses."
        ),
        "runningText": "v1_run.py — 95 quarters, unattended…",
        "folderLabel": HANDLE,
        "modelLabel": "Opus 5",
        "effortLabel": "High",
        "output": [
            f"{UN['rows'][0]['got']} of {UN['rows'][0]['of']} quarters finished, "
            f"{UN['crashes']} crashes, {UN['minutes']} minutes, nobody watching",
            f"the signal contract refused {UN['rows'][1]['of'] - UN['rows'][1]['got']} of "
            f"{UN['rows'][1]['of']} records: {RF['who']} owed {RF['reported_s']}, which "
            f"cannot be true — a real bug ({RF['id']}), so that half of the check is NOT MET",
            f"and v1 is not shown to be better than last week: recall {pct(C_REC['v1'])} "
            f"against {pct(C_REC['w6'])}, paired {pts(IV_REC['point'])} points, interval "
            f"{pts(IV_REC['lo'])} to {pts(IV_REC['hi'])} — it crosses zero",
        ],
    }, "type-on", [
        {"at": "on 'leaving it to run every development quarter on its own'",
         "event": "The ask types into the Claude composer."},
        {"at": "on 'that matters more than the clean run does'",
         "event": "The result lands ANSWERED with three output lines — the clean run, the refused record, and the claim the week does NOT get to make."},
    ], intent="COLD OPEN LAW: the ask is the week itself and it lands ANSWERED. The third output line is the retraction — a clean run is not a correct run, and the accuracy question comes back 'no difference shown'. Nothing is held for a reveal."),
))

# ── B01 · THE OPENING READER'S MISSES ─────────────────────────────────────────
beats.append(beat(
    "B01", "THE READER, FIXED", "BODY",
    "First, last week's weak spot. The reader that builds the starting ledger was missing "
    "bonds three ways: tables that carry on to the next page, convertible notes in an odd "
    "table, and total debt taken from whatever row the model named. Fixing those took bonds "
    "found from ninety to ninety-seven percent, and total debt within two percent from "
    "thirty-seven reports to fifty-two, out of seventy-six. All three fixes are code.",
    23,
    remotion("W7Reader", LOCAL, {
        "sparkLine": "Three misses, three code fixes.",
        "eyebrow": "AI DEBT TRACKER · THE OPENING READER",
        "title": "Last week's weak spot, closed",
        "subtitle": f"{RD['reports']} {RD['reports_what']} · {RD['reused']}",
        "pairs": [
            {"label": R_REC["label"], "note": R_REC["note"],
             "beforeS": pct(R_REC["before"]), "afterS": pct(R_REC["after"]),
             "before": R_REC["before"], "after": R_REC["after"], "max": 1.0,
             "gapS": f"{pts((R_REC['after'] - R_REC['before']) * 100)} points"},
            {"label": R_TD["label"], "note": R_TD["note"],
             "beforeS": f"{R_TD['before']} of {R_TD['of']}",
             "afterS": f"{R_TD['after']} of {R_TD['of']}",
             "before": R_TD["before"] / R_TD["of"], "after": R_TD["after"] / R_TD["of"],
             "max": 1.0,
             "gapS": f"+{R_TD['after'] - R_TD['before']} reports"},
        ],
        "beforeLabel": "Week 6",
        "afterLabel": "Week 7",
        "fixesLabel": f"{RD['all_code']}",
        "fixes": [{"id": f["id"], "what": f["what"]} for f in RD["fixes"]],
        "note": RD["caveat"],
        "source": "SOURCE: AI Debt Tracker docs/v1_run.md · pantry/adt-w7-opening.svg · figdata.json",
    }, "grow", [
        {"at": "on 'missing bonds three ways'", "event": "The two Week 6 bars stand alone."},
        {"at": "on 'ninety to ninety-seven percent'", "event": "The Week 7 bar grows past it in the accent."},
        {"at": "on 'All three fixes are code'", "event": "P62, P63 and P64 land beneath."},
    ], intent="Two before/after PAIRS on their own scales, so the gain is read as a length rather than as a pair of numbers. The three fixes carry their defect ids. The caveat that they were tuned on the data they are measured on sits on the same frame as the gain, because a gain without it is an overclaim."),
))

# ── B02 · THE FREEZE ──────────────────────────────────────────────────────────
beats.append(beat(
    "B02", "THE FREEZE", "BODY",
    "Then I froze it. Version one is forty-eight files hashed, the model digest, and every "
    "setting the run may use. One frozen file, the grader, was narrowed ten minutes after "
    "the run started. The run never imports it, so its results stand — but the hash no "
    "longer matches, so the manifest records an amendment instead of hiding it. The version "
    "tag is mine to make, and I have not made it.",
    24,
    remotion("W7Freeze", LOCAL, {
        "sparkLine": "A version is a promise about what ran.",
        "eyebrow": "AI DEBT TRACKER · VERSION ONE",
        "title": "What the freeze actually contains",
        "subtitle": f"{NOT_IN_FIGDATA} — read from {V1_IS['manifest']}",
        "parts": [{"what": p["what"], "detail": p["detail"]} for p in V1_IS["parts"]],
        "amendLabel": FZ["amendment_label"],
        "amend": FZ["amendment"],
        "tag": TAG_NOT_MADE,
        "note": "",
        "source": f"SOURCE: AI Debt Tracker {V1_IS['manifest']} · FRICTIONAL.md · figdata.json",
    }, "stagger", [
        {"at": "on 'forty-eight files hashed'", "event": "The three parts of the freeze stack up."},
        {"at": "on 'records that as an amendment'", "event": "The amendment strip lands under them, accented."},
        {"at": "on 'I have not made it'", "event": "The untagged line closes the frame."},
    ], intent="No bars — three manifest cards and an amendment strip. A freeze is a claim about what ran, so the frame shows what is inside it AND the one thing that broke the seal. The amendment is drawn as prominently as the parts, because a freeze that quietly stopped matching would be worth less than no freeze."),
))

# ── B03 · LEFT ALONE ──────────────────────────────────────────────────────────
beats.append(beat(
    "B03", "LEFT ALONE", "BODY",
    "Then I ran all ninety-five quarters with nobody watching, four companies at a time on "
    "one model slot. Ninety-five of ninety-five finished. Zero crashes, seventy minutes. "
    "Every quarter now also produces signals — total debt, the maturity wall, average "
    "coupon — checked against a contract. Ninety-four of ninety-five company records passed. "
    "Twelve of twelve sector records passed. The scheduler's crash handling never ran.",
    24,
    remotion("W7Unattended", LOCAL, {
        "sparkLine": "It ran. Nobody was watching.",
        "eyebrow": "AI DEBT TRACKER · THE WEEK 7 CHECK",
        "title": "The whole development window, left alone",
        "subtitle": f"{UN['how']} · {UN['when']}",
        "rows": [{"label": r["label"], "got": r["got"], "of": r["of"], "hot": r["hot"],
                  "note": r["note"]} for r in UN["rows"]],
        "headline": UN["headline"],
        "signals": UN["signals"],
        "note": UN["never_used"],
        "source": "SOURCE: AI Debt Tracker docs/v1_run.md · pantry/adt-w7-unattended.svg · figdata.json",
    }, "fill", [
        {"at": "on 'Ninety-five of ninety-five finished'", "event": "The first track fills completely."},
        {"at": "on 'Zero crashes, seventy minutes'", "event": "The headline lands."},
        {"at": "on 'Ninety-four of ninety-five'", "event": "The second track stops just short, in the accent — the one record that did not pass."},
    ], intent="Three COUNT tracks that all but fill. The point is how nearly complete they are, and that the second one is visibly NOT complete: the gap at the end of the company-records bar is the whole of B04. The accent marks the incomplete bar, not the perfect ones."),
))

# ── B04 · THE REFUSED RECORD ──────────────────────────────────────────────────
beats.append(beat(
    "B04", "THE REFUSED RECORD", "BODY",
    "Here is the one that failed. The contract says TeraWulf owed minus a hundred and "
    "eleven million dollars in September twenty twenty-four. Its opening report showed "
    "seventy-two million owed. Three separate filings each reported a loan repayment, a "
    "hundred and eighty-three million in all, and the engine subtracted every one. A "
    "company cannot owe less than nothing. That is a real bug, and version one is frozen, "
    "so it stays open.",
    25,
    remotion("W7Refused", LOCAL, {
        "sparkLine": "A number that cannot be true.",
        "eyebrow": "AI DEBT TRACKER · WHAT THE CONTRACT REFUSED",
        "title": "One record in ninety-five",
        "subtitle": f"{RF['who']}, {RF['quarter']}",
        "figureS": RF["reported_s"],
        "figureLabel": "total debt, as computed",
        "impossible": RF["impossible"],
        "steps": [
            {"label": "opening report", "value": RF["opening_s"], "sign": "", "hot": False},
            {"label": f"{RF['repayments']} loan repayments, each subtracted",
             "value": RF["repaid_s"], "sign": "−", "hot": True},
            {"label": "recorded by the engine", "value": RF["reported_s"], "sign": "→", "hot": True},
        ],
        "defect": RF["id"],
        "openBecause": RF["open_because"],
        "verdict": RF["verdict"],
        "note": RF["sector"],
        "source": "SOURCE: AI Debt Tracker docs/v1_run.md · DESIGN.md P68 · figdata.json",
    }, "fall", [
        {"at": "on 'minus a hundred and eleven million dollars'", "event": "The negative figure lands at display size."},
        {"at": "on 'subtracted every one'", "event": "The three lines of the derivation stack beneath it."},
        {"at": "on 'it stays open'", "event": "P68 and the NOT MET verdict close the frame."},
    ], intent="One display-size NEGATIVE figure, then the three lines that produce it. No bars anywhere — a negative quantity has no honest bar. The derivation is drawn as a stack rather than an equation, because the components are rounded to 0.1 and an equals sign would claim an exactness the source does not have."),
))

# ── B05 · IS v1 BETTER? ───────────────────────────────────────────────────────
beats.append(beat(
    "B05", "IS v1 BETTER?", "BODY",
    "So is version one better than last week? Recall is eighty-six percent against ninety. "
    "Precision is ninety-four against ninety-six. Total debt is the one that moved the right "
    "way: thirty-two quarters within two percent, up from twenty-six — but carrying last "
    "quarter forward still gets forty, and it borrows its starting ledger from the answer "
    "key. On the numbers alone, version one is behind on two of three.",
    25,
    remotion("W7Compare", LOCAL, {
        "sparkLine": "Lower on two. Closer on the third.",
        "eyebrow": "AI DEBT TRACKER · v1 AGAINST LAST WEEK",
        "title": "Three ways of starting, measured the same way",
        "subtitle": f"{CM['graded']} · {CM['regraded']}",
        "metrics": [
            {"name": C_REC["name"], "key": "recall", "unit": "percent",
             "rows": [{"label": r["label"], "note": r["note"], "hot": r["hot"],
                       "value": C_REC[r["key"]], "valueS": pct(C_REC[r["key"]])}
                      for r in CM["rows"]]},
            {"name": C_TD["name"], "key": "totaldebt", "unit": "count",
             "rows": [{"label": r["label"], "note": r["note"], "hot": r["hot"],
                       "value": C_TD[r["key"]] / C_TD["of"],
                       "valueS": f"{C_TD[r['key']]} of {C_TD['of']}"}
                      for r in CM["rows"]]},
        ],
        "precisionLine": (
            f"Precision: v1 {pct(C_PRE['v1'])}, Week 6 {pct(C_PRE['w6'])}, "
            f"B0 {pct(C_PRE['b0'])}."
        ),
        "verdict": CM["td_verdict"],
        "note": "",
        "source": "SOURCE: AI Debt Tracker docs/v1_run.md · pantry/adt-w7-accuracy.svg · figdata.json",
    }, "stagger", [
        {"at": "on 'eighty-six percent against ninety'", "event": "The v1 recall bar lands SHORT of Week 6's, in the accent."},
        {"at": "on 'up from twenty-six'", "event": "The total-debt group draws, and v1's bar is the longer of the two."},
        {"at": "on 'still gets forty'", "event": "B0's bar runs past both."},
    ], intent="Six bars, three rows by two metrics, one scale per metric. The accent is on v1 in BOTH groups, so the viewer sees the same system losing on one and gaining on the other. B0 is drawn with its note 'borrows the answer key's start', because a baseline that cheats is the thing v1 is still behind."),
))

# ── B06 · THE INTERVAL ────────────────────────────────────────────────────────
beats.append(beat(
    "B06", "WHAT THE NUMBERS SHOW", "BODY",
    "But look at the interval. Recall is down four point three points, and the range runs "
    "from minus twenty-one to plus ten. It crosses zero. Precision crosses zero. Against "
    "the simple baseline, recall crosses zero too. Lower on the day is not the same as "
    "worse. With forty-five quarters, this run cannot tell a real fall from noise, and I "
    "am not going to say it can.",
    24,
    remotion("W7Interval", LOCAL, {
        "sparkLine": "It crosses zero. Nothing is shown.",
        "eyebrow": "AI DEBT TRACKER · WHAT IS ACTUALLY SHOWN",
        "title": "What this run is entitled to say",
        "subtitle": f"Paired differences in points, on {CM['graded'].split(';')[0]}",
        "scaleMin": IV["scale"]["min"],
        "scaleMax": IV["scale"]["max"],
        "zeroLabel": IV["zero_label"],
        "bands": [{"name": b["name"], "point": b["point"], "lo": b["lo"], "hi": b["hi"],
                   "hot": b["hot"],
                   "pointS": pts(b["point"]),
                   "rangeS": f"{pts(b['lo'])} to {pts(b['hi'])}"} for b in IV["bands"]],
        "verdict": IV["verdict"],
        "notWorse": IV["not_worse"],
        "note": IV["confound"],
        "source": "SOURCE: AI Debt Tracker docs/v1_run.md · figdata.json",
    }, "diverge", [
        {"at": "on 'the range runs from minus twenty-one to plus ten'", "event": "The first interval draws across the zero line."},
        {"at": "on 'Precision crosses zero'", "event": "The second and third land beneath it, each crossing the same line."},
        {"at": "on 'I am not going to say it can'", "event": "The verdict lands: no difference shown, either way."},
    ], intent="SHOW-DON'T-TELL, and the most important frame in the reel. 'No difference shown' is an abstraction until you draw the zero line and watch all three intervals lie across it. There are no bars from an origin here — these are ranges on a signed scale, which is a different object from every other beat. The point estimate is a tick inside its own range, never a bar, because a bar would read as a magnitude."),
))

# ── B07 · THE QUESTIONS ───────────────────────────────────────────────────────
beats.append(beat(
    "B07", "THE QUESTIONS", "BODY",
    "The investigators now search twelve years of older filings — a hundred and thirty-five "
    "of them this run. They found five repaid bonds the opening ledger never held, out of "
    "eighteen. Forty-three of seventy-four questions are settled; thirty-one stay open. And "
    "the engine no longer asks about a two-thousand-dollar minimum denomination as though "
    "it were a bond. Sixteen of those stopped being questions at all.",
    24,
    remotion("W7Questions", LOCAL, {
        "sparkLine": "Forty-three answered. Thirty-one still open.",
        "eyebrow": "AI DEBT TRACKER · THE OPEN QUESTIONS",
        "title": "What the investigators could close",
        "subtitle": f"{QS['filings']} {QS['filings_what']}",
        "splitLabel": "Questions",
        "splitTotal": QS["questions"],
        "splitGot": QS["settled"],
        "splitGotLabel": "settled",
        "splitRestLabel": "still open",
        "splitNote": QS["settled_what"],
        "stats": [
            {"label": "Repaid bonds found", "got": QS["found"], "of": QS["exits"],
             "note": "that the opening ledger never held", "hot": True},
            {"label": "Wrong episodes flagged by the self-checks", "got": QS["flagged"],
             "of": QS["wrong"], "note": f"{QS['flagged_pct']} flagged — most are not caught", "hot": False},
        ],
        "exampleLabel": "how they were found",
        "example": QS["example"],
        "p65": f"{QS['p65']['id']} — {QS['p65']['what']} {QS['p65']['denominations']} "
               f"denominations and {QS['p65']['deals']} deal totals this run.",
        "note": "",
        "source": "SOURCE: AI Debt Tracker docs/v1_run.md · pantry/adt-w7-questions.svg · figdata.json",
    }, "shrink", [
        {"at": "on 'a hundred and thirty-five of them'", "event": "The filings figure leads."},
        {"at": "on 'Forty-three of seventy-four questions are settled'", "event": "The split bar divides — settled against still open, in one track."},
        {"at": "on 'Sixteen of those stopped being questions at all'", "event": "P65 lands at the foot."},
    ], intent="ONE split track, not three bars: the 74 questions are a single population divided into settled and open, and drawing them as one bar is the difference between 'we answered 43' and 'we answered 43 of what we had'. Two stat rows and the P65 line sit beneath it, so the beat cannot be confused with B03's three count tracks."),
))

# ── B08 · LIMITS ──────────────────────────────────────────────────────────────
beats.append(beat(
    "B08", "LIMITS", "BODY",
    "What this week does not show. Every number is on development quarters; the test split "
    "is still untouched. The reader fixes were made on the same data they are measured on. "
    "A contract only catches impossible numbers — a total debt that is merely wrong passes "
    "it. I reviewed the week's work and cleared the gate, with the TeraWulf bug still open. And the "
    "version one tag is still mine to make.",
    24,
    remotion("W7Limits", LOCAL, {
        "sparkLine": "What the week does not show.",
        "eyebrow": "AI DEBT TRACKER · THE LIMITS",
        "title": "Every claim above, and the limit that narrows it",
        "subtitle": "",
        "pairs": [
            {"claim": f"{pct(R_REC['after'])} bonds found", "limit": LM["tuned"], "hot": False},
            {"claim": f"{UN['rows'][1]['got']} of {UN['rows'][1]['of']} records valid",
             "limit": LM["contract_limit"], "hot": True},
            {"claim": f"recall {pct(C_REC['v1'])}", "limit": LM["dev_only"], "hot": False},
            {"claim": f"hand-check {LM['handcheck']['got']} of {LM['handcheck']['of']}",
             "limit": LM["handcheck"]["weaker"] + " " + LM["calibration"]["why"], "hot": False},
            {"claim": "the freeze", "limit": LM["amendment"] + " " + LM["tag"], "hot": False},
            {"claim": "the judgments", "limit": JUDGMENTS["note"], "hot": False},
        ],
        "gateLabel": "the week's gate record",
        # The state slot holds ONE token, set large in the mono display face. A whole
        # sentence there wraps past the box and swamps its label — who cleared the gate
        # and when belong in the note below it.
        "gateState": GATE_RECORD["state"],
        "gateNote": f"{GATE_RECORD['note']} ({NOT_IN_FIGDATA} — recorded in {GATE_RECORD['where']}.)",
        "nextLabel": "next",
        "next": [NX["what"], NX["detail"], f"{LM['tests']} offline tests pass today"],
        "note": "",
        "source": "SOURCE: narration_script.md notes · FRICTIONAL.md · docs/v1_run.md · figdata.json",
    }, "stagger", [
        {"at": "on 'the test split is still untouched'", "event": "The claim/limit pairs stagger in."},
        {"at": "on 'a total debt that is merely wrong passes it'", "event": "The contract's own limit takes the accent."},
        {"at": "on 'cleared the gate, with the TeraWulf bug still open'", "event": "The gate record is drawn as the largest object on the frame."},
    ], intent="Six claim/limit pairs, a boxed gate record and the next steps. The contract's limit takes the accent because this is the week that introduced the contract, and the honest thing to say about it is what it cannot see. OUTRO-adjacent: the reel ends on its own limits, as every episode in this series does."),
))

# ── B09 · VERDICT ARTIFACT ────────────────────────────────────────────────────
beats.append(beat(
    "B09", "VERDICT", "BOOKEND",
    "So: the opening reader went from ninety to ninety-seven percent of bonds found, all "
    "three fixes code. Version one is forty-eight files and a model digest. Ninety-five of "
    "ninety-five quarters ran unattended with zero crashes in seventy minutes. The contract "
    "refused one record, TeraWulf at minus a hundred and eleven million, which is a real "
    "bug, so that half of the check is not met. And against last week, every interval "
    "crosses zero: no difference shown, either way.",
    28,
    remotion("ClaudeVerdictArtifact", "proven-core/ClaudeVerdictArtifact", {
        "artifactTitle": SEGMENT,
        "artifactHeading": "What week 7 built, and what it is allowed to claim",
        "artifactLines": [
            f"THE OPENING READER, FIXED. On the same {RD['reports']} reports, bonds found "
            f"rose {pct(R_REC['before'])} → {pct(R_REC['after'])} and total debt within 2% "
            f"{R_TD['before']} → {R_TD['after']} of {R_TD['of']}. "
            f"{RD['fixes'][0]['id']} a table continued on the next page, "
            f"{RD['fixes'][1]['id']} a convertible notes table scored off-topic, "
            f"{RD['fixes'][2]['id']} total debt from the wrong row. All code. Tuned on the "
            f"data it is measured on.",
            f"VERSION ONE. {V1_IS['files']} files hashed, the model digest and the settings, "
            f"in {V1_IS['manifest']}. The grader was narrowed 10 minutes after the run "
            f"started; the run never imports it, and the manifest records an amendment "
            f"rather than hiding it. {TAG_NOT_MADE}",
            f"LEFT ALONE. {UN['rows'][0]['got']} of {UN['rows'][0]['of']} quarters, "
            f"{UN['crashes']} crashes, {UN['minutes']} minutes, 4 companies at a time on one "
            f"model slot. Sector records {UN['rows'][2]['got']} of {UN['rows'][2]['of']}. "
            f"The scheduler's crash handling never ran.",
            f"THE CONTRACT REFUSED ONE. Company records {UN['rows'][1]['got']} of "
            f"{UN['rows'][1]['of']}. {RF['who']}, {RF['quarter']}: total debt "
            f"{RF['reported_s']} — opening {RF['opening_s']}, {RF['repayments']} loan "
            f"repayments of {RF['repaid_s']} all subtracted ({RF['id']}, "
            f"{RF['open_because']}). A company cannot owe less than nothing, so that half of "
            f"the check is NOT MET.",
            f"IS v1 BETTER? Recall {pct(C_REC['v1'])} against {pct(C_REC['w6'])}, paired "
            f"{pts(IV_REC['point'])} ({pts(IV_REC['lo'])} to {pts(IV_REC['hi'])}). Precision "
            f"{pct(C_PRE['v1'])} against {pct(C_PRE['w6'])}, paired {pts(IV_PRE['point'])} "
            f"({pts(IV_PRE['lo'])} to {pts(IV_PRE['hi'])}). Every interval crosses zero: NO "
            f"DIFFERENCE SHOWN. Total debt {C_TD['v1']} of {C_TD['of']}, up from "
            f"{C_TD['w6']}, still behind B0's {C_TD['b0']}. Questions {QS['settled']} of "
            f"{QS['questions']} settled. The gate records the week "
            f"{GATE_RECORD['state']}, by {GATE_RECORD['by']}.",
        ],
    }, "stagger", [
        {"at": "on each spoken clause", "event": "One finding staggers in per clause."},
    ], intent="Judgment beat — the artifact page IS the point (ILLUSTRATE LAW carve-out). Five findings, one per spoken clause, in the order the reel argued them."),
))

# ── B10 · HANDOFF ─────────────────────────────────────────────────────────────
beats.append(beat(
    "B10", "HANDOFF", "BOOKEND",
    "Your turn. If you have a system you are about to call version one, freeze it properly "
    "— hash the files, pin the model, write down the settings. Then write a contract for "
    "the output: the things that cannot be true. Run it with nobody watching and see what "
    "the contract refuses. The refusals are the only part you did not already believe.",
    20,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": "Your turn.",
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Freeze my system as a version: hash every file it runs, pin the model digest, "
            "record the settings. Then write a contract for its output — the things that "
            "cannot be true, not the things I hope are true. Run the whole set unattended "
            "and show me only what the contract refused."
        ),
        "runningText": "paste this into Claude…",
        "folderLabel": HANDLE,
        "modelLabel": "Opus 5",
        "effortLabel": "High",
        "output": [],
    }, "type-on", [
        {"at": "on 'freeze it properly'", "event": "The handoff prompt types in."},
        {"at": "on 'the only part you did not already believe'", "event": "It rests, unanswered — the viewer runs it."},
    ], intent="HANDOFF LAW. Typing is the motion and is legal here (one of exactly two typing beats). The prompt is read aloud, then discussed. It asks for the thing this week actually taught: a contract is only useful if it can refuse."),
))

# ── B11 · OUTRO ───────────────────────────────────────────────────────────────
beats.append(beat(
    "B11", "OUTRO", "BOOKEND",
    "Freezing version one, and running the development window unattended. Week seven of the "
    "A I Debt Tracker.",
    9,
    remotion("ClaudeTitleOutro", "proven-core/ClaudeTitleOutro", {
        "title": SEGMENT,
        "handle": HANDLE,
        "subline": "week 7 · the AI Debt Tracker",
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
    "voice_policy": "persistent-fellow-selected",
    "voice_approval": "APPROVED",
    "palette": "claude",
    "style_preset": "claude",
    "ground": "#FAF9F5",
    "greeting": GREETING,
    "greeting_note": "hello lexicon: Maori. HAI persona takes only the shortest cues (Hi · Ola · Hej · Ciao · Hallo · Salut · Ahoj · Szia · Tere · Moi · Hoi · Labas · Salve · Sveiki · Zdravo · Merhaba · Jambo · Bula · Kia ora). Rotate; never repeat a language.",
    "aspect_ratio": "16:9",
    "fps": 24,
    "lead_silence_s": 0.4,
    "note": (
        "ai-explainer / claude-hai. AI Debt Tracker WEEK 7. ILLUSTRATE LAW: the Claude UI "
        "appears at B00 (cold open, answered), B09 (verdict artifact), B10 (handoff) and "
        "B11 (outro) only — every body beat illustrates its concept as a native animated "
        "Remotion scene (REBUILD LAW). The four source PNGs and their SVG sources are "
        "REFERENCE in pantry/, never slotted as media. The script's five body sections "
        "become eight body beats: 0:15 is B01; 0:45 splits into the freeze itself (B02), "
        "the unattended run (B03) and the one record the contract refused (B04), because "
        "the refusal is the week's real finding and a clause cannot carry it; 1:25 splits "
        "into the three-way comparison (B05) and the intervals that make it 'no difference "
        "shown' (B06); 1:50 becomes B07; and the closing on-camera section becomes a limits "
        "beat. FIVE THINGS NOT TO GET WRONG: a clean run is not a correct run; the contract "
        "refusing one record means that half of the check is NOT MET, which is the author's "
        "own wording; v1's recall is LOWER than week 6's and the interval CROSSES ZERO, so "
        "the sentence is 'no difference shown' and never 'worse'; total debt rose on week 6 "
        "AND is still behind B0, and both halves belong on the frame; and week 6's ORACLE "
        "START is deliberately on no figure, by the author's instruction."
    ),
}

sheet = {"metadata": META, "beats": beats}

body = [b for b in beats if b["beat_id"] not in ("B00", "B09", "B10", "B11")]
words = {b["beat_id"]: len(b["narration_text"].split()) for b in beats}
lo = min(words[b["beat_id"]] for b in body)
hi = max(words[b["beat_id"]] for b in body)
# 45-72, the band weeks 2-6 settled on. This script spells its numbers aloud
# ("minus a hundred and eleven million", "forty-three of seventy-four"), and one figure can
# cost six words; tightening the band would mean cutting evidence to pay for pronunciation.
assert 45 <= lo and hi <= 72, f"body beat word budget 45-72 violated: {lo}-{hi}"
assert len(body) == 8 and len(beats) == 12

if "--check" in sys.argv:
    print("[adt-w7] all assertions pass")
    sys.exit(0)

out = HERE / "beat_sheet.json"
out.write_text(json.dumps(sheet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"[adt-w7] wrote {out}  — {len(beats)} beats")
print("[adt-w7] narration words: " + " ".join(f"{k}={v}" for k, v in words.items()))
print(f"[adt-w7] body beats {lo}-{hi}w (band 45-72), total {sum(words.values())}w")
print(f"[adt-w7] derived: reader {pct(R_REC['before'])}->{pct(R_REC['after'])}, total debt "
      f"{R_TD['before']}->{R_TD['after']} of {R_TD['of']} · freeze {V1_IS['files']} files, "
      f"tag NOT made · unattended {UN['rows'][0]['got']}/{UN['rows'][0]['of']}, "
      f"{UN['crashes']} crashes, {UN['minutes']}min · contract {UN['rows'][1]['got']}/"
      f"{UN['rows'][1]['of']} = NOT MET ({RF['who']} {RF['reported_s']}, {RF['id']}) · "
      f"v1 recall {pct(C_REC['v1'])} vs W6 {pct(C_REC['w6'])} paired {pts(IV_REC['point'])} "
      f"({pts(IV_REC['lo'])} to {pts(IV_REC['hi'])}) CROSSES ZERO = no difference shown · "
      f"total debt {C_TD['v1']}/{C_TD['of']} > W6 {C_TD['w6']} but < B0 {C_TD['b0']} · "
      f"questions {QS['settled']}/{QS['questions']} settled, {QS['open']} open · "
      f"gate {GATE_RECORD['state']}")
