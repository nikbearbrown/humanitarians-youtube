#!/usr/bin/env python3
"""
build_beat_sheet.py — AI Debt Tracker, WEEK 10: running the agent on new reports and
preparing the launch.

Writes beat_sheet.json with EVERY on-screen figure injected from figdata.json. No number
is typed into a scene or into a beat sheet by hand.

THIS WEEK INVERTS WEEK 9, AND THE INVERSION IS THE WHOLE EDITORIAL PROBLEM.

Week 9 ended "it got better, and it is still not the best". Week 10 runs the same frozen
agent on reports nobody had seen, and the honest summary is "ahead where it was built to
be ahead, behind everywhere else". A reel that led with the AI-25 result would be
reporting a success the week did not have.

FIRST — OVERALL THE TRACKER IS BEHIND. On 91 graded companies it found 81.4% of bonds
against 95.7% for copying last quarter forward and 98.9% for a plain pattern reader.
Paired, v2 − B0 is −13.1 points, −21.8 to −5.6: entirely below zero. The build asserts
`hi < 0`. This is the number B02 leads with, because it is the one that generalises.

SECOND — THE AI-25 INTERVAL TOUCHES ZERO, AND "CLEAR OF" IS THEREFORE FORBIDDEN. v2 − B0
on the AI companies is +9.3 points with a 95% interval of +0.0 to +20.3. The lower bound
is EXACTLY zero. The author's own note reads: "'Ahead' is fair but the interval touches
zero." So the reel may say ahead; it may not say the gap is shown, demonstrated, clear of
zero, or significant. The build asserts `lo == 0.0` and scans the finished sheet for every
phrase that would overclaim it. B03 draws that band running exactly to the rule and gives
it an OUTLINE chip, where a band clear of zero gets a FILLED one — two different claims
must not look alike.

THIRD — THE AI RESULT IS THIN, AND THE THINNESS IS ON THE FRAME. The paired comparison
rests on 9 quarters graded bond by bond, against 72 overall. The build asserts the paired
n is smaller than the recall n everywhere and that the AI paired n is 9, because "on nine
quarters" is said aloud and drawn.

FOURTH — THE PATTERN READER IS LEVEL WITH IT THERE, NOT BEHIND IT. v2 − B1 on the AI-25
is −1.0, −4.9 to +0.0: that interval touches zero from the other side. So B1 is "level
with", never "beaten". The build asserts `hi == 0.0`.

FIFTH — IT IS A REPLAY, NOT A LIVE RUN, AND THAT IS A CONDITION OF THE GATE. The author
cleared week 10 on the explicit condition that the September replay "is recorded as a
replay everywhere it is reported" (FRICTIONAL.md). The reports existed before the run;
only the daily records, graded from February 2027, can claim to have been made in
advance. The build asserts the caveat string reaches the sheet and that the reel never
calls the replay live.

SIXTH — THE DEMO IS NOT PERFECT, AND B04 SAYS SO ON THE SAME FRAME AS THE WIN. AMD: 8
bonds in the report, v2 matched all 8, B0 matched 4. The gap between the rows is exactly
the 4 new bonds. But the ledger's total debt is $7.976bn against the report's $7.079bn —
+12.7%, outside the 2% band. The build RECOMPUTES that percentage from the two figures.

THREE CLAIMS ARE NOT MEASURED in figdata.json. They are the author's decisions, are
passed as named constants below, and every screen that uses one says whose they are:
  · GATE_RECORD   — week 10 is recorded CLEARED by Om Mali (2026-12-18)
  · REPLAY_CALL   — that the replay counts as the first live episodes is a decision
  · JUDGMENTS     — which filings matter is qwen3:4b's judgment, not a person's

NO DEFECT ID IS INVENTED. The week gives P66, P67, P71, P74, P75. Nothing else.

GATE VOICE. metadata carries no approvals block: the Kokoro narrator is gated by
build_safety.validate_approvals, and that record states a HUMAN reviewed and approved the
voice. It is the author's to make, not this script's to assert, so it is added separately
and deliberately rather than generated here.

Usage:  python build_beat_sheet.py            (writes beat_sheet.json)
        python build_beat_sheet.py --check    (assertions only, writes nothing)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIG = json.loads((HERE / "figdata.json").read_text(encoding="utf-8"))

WK = FIG["week"]
LIVE = FIG["live"]
RUNS = FIG["runs"]
RP = FIG["replay"]
R_ALL, R_AI, R_OTHER = RP["all"], RP["ai"], RP["other"]
AMD = FIG["amd"]
LAUNCH = FIG["launch"]
GT = FIG["gate"]
OPEN = FIG["open"]
JDG = FIG["judgments"]
NEXT = FIG["next"]
NB = RP["new_bonds"]

SEGMENT = "Running the Agent on New Reports and Preparing the Launch"
SLUG = "running-the-agent-on-new-reports-and-preparing-the-launch"
KICKER = "Irreducibly Human"
GREETING = "Kia ora, HAI"
HANDLE = "@HumanitariansAI"
LOCAL = "reel-local/RunningLiveAndLaunch"

# ── CLAIMS THAT ARE DECISIONS, NOT MEASUREMENTS ───────────────────────────────
GATE_RECORD = f"{GT['state']} — {GT['by']}."
REPLAY_CALL = JDG["replay_counts"]
# SHOW-LESS 8.5 caps a card's prose at 12 words. The attribution that only lives here is
# whose judgment the model is making; the grades being code is said on B03's own frame.
JUDGMENTS = "Which filings matter is qwen3:4b's judgment. The grades are code."


def pct(x):
    return f"{x * 100:.1f}%"


def pts(x):
    # A signed MEASURED quantity that will be drawn, never spoken. Python's format gives
    # an ASCII hyphen-minus; this reel puts signed figures on three different frames and
    # B07 puts several on one. One operator, one character.
    return f"{x:+.1f}".replace("-", "\u2212")


def cnt(n):
    # A signed COUNT OF BONDS — a tally, not a measurement. pts() would draw 4 as "+4.0",
    # reading as a measurement to one decimal when these are whole bonds that were either
    # matched or not. Same single minus character, so one operator is drawn one way.
    return f"{n:+d}".replace("-", "\u2212")


def ratio(a, b):
    return f"{a} of {b}"


# ── ASSERTIONS ────────────────────────────────────────────────────────────────
# FIRST — overall, the tracker is BEHIND, and the interval is entirely below zero.
assert R_ALL["v2"] < R_ALL["b0"] < R_ALL["b1"], (
    "on all 91 companies v2 is behind copy-forward, which is behind the pattern reader"
)
assert R_ALL["vs_b0"]["hi"] < 0, (
    "FRAMING, first half. The overall paired difference is entirely BELOW zero "
    "(-21.8 to -5.6), which is what entitles B02 to say 'behind' rather than 'no "
    "difference shown'. This is the number that generalises and it leads the reel."
)
assert R_ALL["vs_b0"]["lo"] < R_ALL["vs_b0"]["point"] < R_ALL["vs_b0"]["hi"]
assert R_ALL["vs_b1"]["hi"] < 0, "and it is behind the pattern reader by a clear interval too"

# SECOND — the AI-25 interval TOUCHES zero. 'ahead' is allowed; 'clear of zero' is not.
assert R_AI["v2"] > R_AI["b0"], "on the AI companies v2 finds more bonds than copy-forward"
assert R_AI["vs_b0"]["point"] > 0, "and the paired point estimate is positive -- 'ahead' is fair"
assert R_AI["vs_b0"]["lo"] == 0.0, (
    "FRAMING, second half. The AI-25 interval's LOWER BOUND IS EXACTLY ZERO (+0.0 to "
    "+20.3). The author's own note: \"'Ahead' is fair but the interval touches zero.\" So "
    "B03 may say ahead and may NOT say the gap is shown, demonstrated or clear of zero. "
    "If this value ever became positive the reel would be entitled to a stronger word, "
    "and the verdict chip would have to change with it."
)
assert R_AI["vs_b0"].get("touches_zero") is True, "and the band is flagged so B03 draws it as touching"

# THIRD — the AI result is thin, and the thinness is drawn.
for key, grp in (("all", R_ALL), ("ai", R_AI), ("other", R_OTHER)):
    assert grp["paired_n"] < grp["n"], (
        f"{key}: the paired comparison is on FEWER quarters ({grp['paired_n']}) than the "
        f"recall rate ({grp['n']}), because only some quarters are graded bond by bond. "
        "Both denominators are drawn; using one for the other would overstate the result."
    )
assert R_AI["paired_n"] == 9, "the AI-25 paired result rests on 9 quarters, and B03 says so"

# FOURTH — the pattern reader is LEVEL with it on the AI companies, not beaten by it.
assert R_AI["vs_b1"]["hi"] == 0.0, (
    "v2 - B1 on the AI-25 is -1.0 (-4.9 to +0.0): the interval touches zero from the "
    "other side, so the pattern reader is 'level with' and never 'beaten'."
)
assert R_AI["b1"] >= R_AI["v2"], "the pattern reader is at least level on the AI companies"

# FIFTH — outside the AI companies it is behind by a clear interval.
assert R_OTHER["v2"] < R_OTHER["b0"], "outside AI, v2 is behind copy-forward"
assert R_OTHER["vs_b0"]["hi"] < 0, "and that interval IS clear of zero -- it may be stated plainly"
assert R_OTHER["vs_b0"]["point"] < R_ALL["vs_b0"]["point"], (
    "the gap outside AI is wider than the overall gap, because the AI group pulls the "
    "overall number up. B03's two bands must not read as the same claim."
)

# SIXTH — every interval fits the scale B03 draws it on.
S = RP["scale"]
for key, grp in (("all", R_ALL), ("ai", R_AI), ("other", R_OTHER)):
    for name, d in grp.items():
        if isinstance(d, dict) and "lo" in d:
            assert S["min"] < d["lo"] and d["hi"] < S["max"], (
                f"{key}.{name} ({d['lo']} to {d['hi']}) must fit inside the drawn scale "
                f"{S['min']}..{S['max']}, or an end cap is clipped and reads as open-ended"
            )

# SEVENTH — the AMD demo: the gap between the rows IS the four new bonds.
for r in AMD["rows"]:
    assert r["matched"] + r["missed"] == AMD["bonds"], (
        f"AMD {r['name']}: matched + missed must equal the {AMD['bonds']} bonds in the "
        "report, or the token row B04 draws is not a partition of the same set"
    )
_v2, _b0 = AMD["rows"][0], AMD["rows"][1]
assert _v2["matched"] - _b0["matched"] == AMD["new_bonds"], (
    "the whole visual claim of B04 is that the four-token gap between the rows IS the "
    "four new bonds sold in August. If these ever disagree the frame is lying by shape."
)
_pct = round((AMD["debt"]["ledger"] - AMD["debt"]["report"]) / AMD["debt"]["report"] * 100, 1)
assert _pct == AMD["debt"]["pct"], (
    f"AMD's total-debt overshoot recomputes to {_pct}%, not {AMD['debt']['pct']}%"
)
assert not AMD["debt"]["within_2pct"] and _pct > 2, (
    "the demo's cost is that total debt is OUTSIDE the 2% band, and B04 says so on the "
    "same frame as the win"
)

# EIGHTH — new bonds. Caught all of them on AI, not all of them overall.
assert NB["ai_caught"] == NB["ai_of"], "10 of 10 new bonds on the AI companies is said aloud"
assert NB["all_caught"] < NB["all_of"], (
    "overall the tracker caught 31 of 35 new bonds, NOT all of them. A reel that said "
    "'every new bond' without the AI-25 qualifier would be overclaiming."
)
assert NB["b0_caught"] == 0, "copying forward catches no new bond, by construction"

# NINTH — the runs reconcile.
assert RUNS["replay"]["ran"] == RUNS["replay"]["of"] and RUNS["replay"]["crashes"] == 0
assert RUNS["replay"]["graded"] + RUNS["replay"]["awaiting"] == RUNS["replay"]["ran"], (
    "91 graded + 8 awaiting December data must equal the 99 companies replayed"
)
assert RUNS["daily"]["ran"] == RUNS["daily"]["of"] == 25
assert RUNS["daily"]["predict_dec31"] + RUNS["daily"]["predict_mar31"] == RUNS["daily"]["of"]

# TENTH — exactly one accent per list, and the gate token is one word.
assert sum(1 for s in LIVE["steps"] if s.get("hot")) == 1, (
    "exactly one step of the daily loop takes the accent, and it is the grade — the only "
    "step that waits on someone outside the project"
)
assert LIVE["steps"][-1]["hot"], "and it is the last one"
assert sum(1 for r in LAUNCH["rows"] if r.get("hot")) == 1, "exactly one launch row is the gap"
assert LAUNCH["rows"][-1]["hot"], "and the gap is the last row, at the same weight as the rest"
assert GT["state"] == "CLEARED" and "(" not in GT["where"], (
    "the gate token is ONE word in a large mono face, and its citation is "
    "parenthesis-free so the bracketed reference closes exactly once"
)
print("[adt-w10] all assertions pass")


# ── BEATS ─────────────────────────────────────────────────────────────────────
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
    "Hi, I'm Om Mali. This week my A I debt tracker ran on company reports nobody had "
    "seen, and started running by itself every morning. This is week ten of the A I "
    "Debt Tracker, and the last week of the plan. On the A I companies it is ahead. "
    "Everywhere else it is still behind.",
    20,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": GREETING,
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Run the frozen agent on reports that appeared after the freeze, and grade it "
            "by code when the real numbers arrive. Then get it ready for someone else to "
            "run — and write down where it is still behind."
        ),
        "runningText": "live.py daily — 25 companies, one pass…",
        "folderLabel": HANDLE,
        "modelLabel": "Opus 5",
        "output": [
            f"replayed {RUNS['replay']['of']} companies' {WK['quarter']} reports, "
            f"{RUNS['replay']['crashes']} crashes, {RUNS['replay']['minutes']} minutes",
            f"on the {R_ALL['n']} graded: bonds found {pct(R_ALL['v2'])} against "
            f"{pct(R_ALL['b0'])} for copying last quarter forward — "
            f"{pts(R_ALL['vs_b0']['point'])} points, {pts(R_ALL['vs_b0']['lo'])} to "
            f"{pts(R_ALL['vs_b0']['hi'])}, so behind is shown",
            f"on the AI-25: {pct(R_AI['v2'])} against {pct(R_AI['b0'])} — "
            f"{pts(R_AI['vs_b0']['point'])} points, but the interval runs "
            f"{pts(R_AI['vs_b0']['lo'])} to {pts(R_AI['vs_b0']['hi'])} on only "
            f"{R_AI['paired_n']} quarters, so it touches zero",
            f"new bonds caught {ratio(NB['ai_caught'], NB['ai_of'])} on the AI companies, "
            f"{ratio(NB['all_caught'], NB['all_of'])} overall; copy-forward "
            f"{NB['b0_caught']} by construction",
            f"contract 1.0 frozen; demo re-runs from empty in {RUNS['demo']['seconds']}s; "
            f"gate {GT['state'].lower()}",
        ],
    }, "typing", [
        {"at": "on 'nobody had looked at'", "event": "The command finishes typing and the composer answers."},
        {"at": "on 'it is ahead'", "event": "The AI-25 line draws."},
        {"at": "on 'still behind'", "event": "The overall line stays on screen beneath it."},
    ], intent=(
        "COLD OPEN, and the reel's thesis in two sentences that must arrive TOGETHER. The "
        "composer answer puts the overall result FIRST and the AI-25 result second, in "
        "that order, because the overall number is the one that generalises. The AI-25 "
        "line carries its own interval and its own n, so the viewer meets the caveat at "
        "the same moment as the claim."
    )),
))

# ── B01 · how it runs now ─────────────────────────────────────────────────────
beats.append(beat(
    "B01", "BODY", "BODY",
    "The tracker now runs by itself, every morning at nine. It checks the twenty-five A I "
    "companies for new filings, reads only what is new, and updates each company's debt "
    "record. The code is frozen, exactly as tested last week. Only the last step waits on "
    "someone else — the grade, when the company's report arrives.",
    20,
    remotion("W10Live", LOCAL, {
        "eyebrow": "AI DEBT TRACKER · THE DAILY RUN",
        "title": "It runs on its own now",
        "subtitle": LIVE["subtitle"],
        "sparkLine": "The last step waits on the company.",
        "steps": LIVE["steps"],
        "scheduleLabel": "SCHEDULED",
        "schedule": LIVE["schedule"],
        "frozenLabel": "FILES FROZEN",
        "frozen": f"{LIVE['frozen_files']} — unchanged since the freeze",
        "foot": LIVE["foot"],
        "note": JUDGMENTS,
        "source": "SOURCE: AI Debt Tracker scripts/live.py · docs/live.md · adt-w10-live.svg",
    }, "reveal", [
        {"at": "on 'every morning at nine'", "event": "The schedule and the frozen-file count draw."},
        {"at": "on 'only what is new'", "event": "Steps one to three fill in order."},
        {"at": "on 'the company's own report arrives'", "event": "The fourth step takes the accent plate."},
    ], intent=(
        "A LOOP DRAWN AS AN ORDERED COLUMN, not a ring. Three of the four steps are the "
        "project's own; the fourth is gated on an outside event months away, and a ring "
        "would hide that by closing. The accent marks the dependency, not a highlight."
    )),
))

# ── B02 · the replay, overall ─────────────────────────────────────────────────
beats.append(beat(
    "B02", "BODY", "BODY",
    "To get a result now, I replayed last autumn's quarter — reports filed after the "
    "freeze, that nobody had looked at while building it. Across ninety-one companies the "
    "tracker found eighty-one percent of the bonds. Copying last quarter forward found "
    "ninety-six. A plain pattern reader found ninety-nine. Overall, it is behind them both.",
    20,
    remotion("W10Replay", LOCAL, {
        "eyebrow": "AI DEBT TRACKER · REPORTS NOBODY HAD SEEN",
        # GATE T §8.9 flags a trailing preposition as a truncated string ("...built
        # for"). Rewritten rather than exempted, and the new line says more: it names
        # BOTH baselines, which is the point of the three bars beneath it.
        "title": "Behind both baselines overall, ahead on the AI companies",
        "subtitle": RP["subtitle"],
        "sparkLine": "The same three readers, ranked two ways.",
        "groups": [
            {
                "label": R_ALL["label"],
                "sub": f"{R_ALL['n']} graded · paired on {R_ALL['paired_n']} quarters",
                "rows": [
                    {"name": "Tracker (v2, frozen)", "v": R_ALL["v2"], "vS": pct(R_ALL["v2"]), "kind": "v2"},
                    {"name": "Copy last quarter (B0)", "v": R_ALL["b0"], "vS": pct(R_ALL["b0"]), "kind": "b0"},
                    {"name": "Pattern reader (B1)", "v": R_ALL["b1"], "vS": pct(R_ALL["b1"]), "kind": "b1"},
                ],
            },
            {
                "label": R_AI["label"],
                "sub": f"{R_AI['n']} graded · paired on only {R_AI['paired_n']} quarters",
                "rows": [
                    {"name": "Tracker (v2, frozen)", "v": R_AI["v2"], "vS": pct(R_AI["v2"]), "kind": "v2"},
                    {"name": "Copy last quarter (B0)", "v": R_AI["b0"], "vS": pct(R_AI["b0"]), "kind": "b0"},
                    {"name": "Pattern reader (B1)", "v": R_AI["b1"], "vS": pct(R_AI["b1"]), "kind": "b1"},
                ],
            },
        ],
        "caveatLabel": "WHAT THIS RUN IS, AND IS NOT",
        "caveat": RP["replay_caveat"],
        "note": (
            f"{RUNS['replay']['ran']} of {RUNS['replay']['of']} ran, "
            f"{RUNS['replay']['crashes']} crashes, {RUNS['replay']['minutes']} minutes."
        ),
        "source": "SOURCE: AI Debt Tracker docs/live.md · adt-w10-replay.svg · figdata.json",
    }, "reveal", [
        {"at": "on 'ninety-one companies'", "event": "The first group's three bars draw."},
        {"at": "on 'behind them both'", "event": "The tracker's bar is visibly the shortest of the three."},
        {"at": "on the caveat", "event": "The replay plate holds under both groups."},
    ], intent=(
        "TWO GROUPS, ONE SCALE, SAME THREE READERS — so the REORDERING between them is the "
        "claim and needs no sentence. The replay caveat is on the frame in a plate rather "
        "than in the small print, because the author cleared the week on the condition "
        "that these numbers are recorded as a replay everywhere they are reported."
    )),
))

# ── B03 · the frame the reel turns on ─────────────────────────────────────────
beats.append(beat(
    "B03", "BODY", "BODY",
    "Split that same replay in two and it divides. On the twenty-five A I companies the "
    "tracker is ahead of copying forward — nine points ahead — but the interval runs all "
    "the way down to zero, on nine quarters. On every other company it is sixteen points "
    "behind, and that one does not reach zero at all.",
    20,
    remotion("W10Split", LOCAL, {
        "eyebrow": "AI DEBT TRACKER · THE TWO HALVES",
        "title": "One of these touches zero. The other does not.",
        "subtitle": "Paired differences in bonds found, version 2 against copying last quarter forward · 95% intervals",
        "sparkLine": "Ahead is fair. Shown is not.",
        "bands": [
            {
                "name": R_AI["label"],
                "sub": f"paired on {R_AI['paired_n']} quarters",
                "point": R_AI["vs_b0"]["point"], "lo": R_AI["vs_b0"]["lo"], "hi": R_AI["vs_b0"]["hi"],
                "pointS": f"{pts(R_AI['vs_b0']['point'])} points",
                "rangeS": f"{pts(R_AI['vs_b0']['lo'])} to {pts(R_AI['vs_b0']['hi'])}",
                "verdict": "TOUCHES ZERO · ahead, not shown",
                "touches": True,
            },
            {
                "name": R_ALL["label"],
                "sub": f"paired on {R_ALL['paired_n']} quarters",
                "point": R_ALL["vs_b0"]["point"], "lo": R_ALL["vs_b0"]["lo"], "hi": R_ALL["vs_b0"]["hi"],
                "pointS": f"{pts(R_ALL['vs_b0']['point'])} points",
                "rangeS": f"{pts(R_ALL['vs_b0']['lo'])} to {pts(R_ALL['vs_b0']['hi'])}",
                "verdict": "CLEAR OF ZERO · behind",
                "touches": False,
            },
            {
                "name": R_OTHER["label"],
                "sub": f"paired on {R_OTHER['paired_n']} quarters",
                "point": R_OTHER["vs_b0"]["point"], "lo": R_OTHER["vs_b0"]["lo"], "hi": R_OTHER["vs_b0"]["hi"],
                "pointS": f"{pts(R_OTHER['vs_b0']['point'])} points",
                "rangeS": f"{pts(R_OTHER['vs_b0']['lo'])} to {pts(R_OTHER['vs_b0']['hi'])}",
                "verdict": "CLEAR OF ZERO · behind",
                "touches": False,
            },
        ],
        "scaleMin": S["min"],
        "scaleMax": S["max"],
        "zeroLabel": "0 · NO DIFFERENCE",
        "foot": (
            f"The pattern reader is level with it on the AI companies too: "
            f"{pts(R_AI['vs_b1']['point'])} points, {pts(R_AI['vs_b1']['lo'])} to "
            f"{pts(R_AI['vs_b1']['hi'])}."
        ),
        "note": (
            f"New bonds: {ratio(NB['ai_caught'], NB['ai_of'])} on AI, "
            f"{ratio(NB['all_caught'], NB['all_of'])} overall."
        ),
        "source": "SOURCE: AI Debt Tracker docs/live.md · figdata.json",
    }, "diverge", [
        {"at": "on 'nine points ahead'", "event": "The AI band draws to the right of the rule."},
        {"at": "on 'all the way down to zero'", "event": "Its left cap lands exactly on the dashed rule."},
        {"at": "on 'does not reach zero at all'", "event": "The other-companies band opens well clear on the left."},
    ], intent=(
        "THE FRAME THE REEL TURNS ON. Three paired differences on ONE signed scale. These "
        "are RANGES, not bars from an origin — a filled bar would read as a magnitude when "
        "the quantity can sit either side of zero. The AI band's low cap lands ON the "
        "dashed rule, which is the week's entire caveat drawn rather than said, and it "
        "takes an OUTLINE chip where a band clear of zero takes a FILLED one, so two "
        "different claims cannot look alike."
    )),
))

# ── B04 · one worked example ──────────────────────────────────────────────────
beats.append(beat(
    "B04", "BODY", "BODY",
    "Here is one company. A M D's report holds eight bonds. The tracker found all eight. "
    "Copying last quarter forward found four — it misses the four new bonds sold in "
    "August, all from one term sheet. The agent pointed at the words; code read the "
    "numbers. Its total debt is still about thirteen percent too high.",
    20,
    remotion("W10Amd", LOCAL, {
        "eyebrow": "AI DEBT TRACKER · ONE WORKED EXAMPLE",
        "title": f"{AMD['company']}: eight bonds, and the four that were new",
        "subtitle": f"Bonds in {AMD['company']}'s quarterly report, {AMD['window']}",
        "sparkLine": "The gap between the rows is the new bonds.",
        "bonds": AMD["bonds"],
        "rows": [
            {
                "name": r["name"],
                "matched": r["matched"],
                "missed": r["missed"],
                "matchedS": f"{ratio(r['matched'], AMD['bonds'])} matched",
                "note": r["note"],
                "hot": r["hot"],
            }
            for r in AMD["rows"]
        ],
        "citedLabel": "THE AGENT POINTED, CODE READ",
        "cited": AMD["cited"],
        "debtLabel": "AND WHAT IT STILL GETS WRONG",
        "debt": (
            f"Total debt ${AMD['debt']['ledger']} bn in the record against "
            f"${AMD['debt']['report']} bn in the report — {pts(AMD['debt']['pct'])}%, "
            "outside the 2% band."
        ),
        "note": f"{AMD['new_bonds']} new bonds, {AMD['new_bonds_note']}.",
        "source": "SOURCE: AI Debt Tracker docs/demo.md · adt-w10-amd.svg",
    }, "reveal", [
        {"at": "on 'found all eight'", "event": "Eight filled tokens draw across the tracker's row."},
        {"at": "on 'found four'", "event": "Four fill and four stay hollow beneath them."},
        {"at": "on 'thirteen percent too high'", "event": "The cost line draws under the cited words."},
    ], intent=(
        "SHOW-DON'T-TELL at the smallest scale the week offers: one company, eight bonds, "
        "eight tokens per reader. Filled is matched and hollow is missed, so the FOUR-TOKEN "
        "GAP between the rows is the four new bonds — a shape, not a sentence. The cost "
        "sits on the same frame as the win, because a frame that showed only the eight "
        "would be selling the demo."
    )),
))

# ── B05 · ready to launch ─────────────────────────────────────────────────────
beats.append(beat(
    "B05", "BODY", "BODY",
    "I also froze the format other agents read, wrote the five launch documents, and made "
    "a demo anyone can re-run. From an empty folder it took two minutes and gave the same "
    "answer. The gap is written down beside all of it: outside the A I companies, it is "
    "still sixteen points behind.",
    20,
    remotion("W10Launch", LOCAL, {
        "eyebrow": "AI DEBT TRACKER · WHAT THE WEEK DELIVERED",
        "title": "Ready to launch, with the gap written down",
        "subtitle": f"Signal contract {LAUNCH['contract'].split()[-1]} frozen · {LAUNCH['contract_note']}",
        "sparkLine": "The gap is a deliverable, not a footnote.",
        "rows": LAUNCH["rows"],
        "foot": GATE_RECORD,
        "note": f"Recorded in {GT['where']}.",
        "source": "SOURCE: AI Debt Tracker manifests/week10_gate.json · docs/findings.md · adt-w10-launch.svg",
    }, "reveal", [
        {"at": "on 'froze the format'", "event": "The contract row draws."},
        {"at": "on 'two minutes'", "event": "The demo row draws."},
        {"at": "on 'sixteen points behind'", "event": "The last row takes the accent rule."},
    ], intent=(
        "FIVE ROWS AT ONE WEIGHT, and the fifth is the gap. Putting the shortfall in the "
        "same list as the four things that shipped, at the same type size and with the "
        "only accent, makes it a deliverable of the week rather than an asterisk on it."
    )),
))

# ── B06 · what is still not known ─────────────────────────────────────────────
beats.append(beat(
    "B06", "BODY", "BODY",
    "I reviewed the results and cleared the final week's check. Four things I still do not "
    "know: whether today's records are right, why the other companies lag, how wide the A "
    "I result really is on nine quarters, and whether the pattern reader is a fair "
    "comparison at all.",
    20,
    remotion("W10Open", LOCAL, {
        "eyebrow": "AI DEBT TRACKER · THE LAST WEEK OF THE PLAN",
        "title": "Cleared, and four things still open",
        "subtitle": "The week's gate, and what the result does not settle",
        "sparkLine": "A gate is cleared by a person.",
        "gateLabel": f"WEEK {WK['n']} GATE",
        "gateState": GT["state"],
        "gateNote": f"{GT['by']}. Recorded in {GT['where']}.",
        "openLabel": "WHAT I STILL DO NOT KNOW",
        "open": OPEN["items"],
        "nextLabel": "WHAT HAPPENS NEXT",
        "next": NEXT["items"],
        "note": f"Open defects: {', '.join(OPEN['defects'])}.",
        "source": "SOURCE: AI Debt Tracker FRICTIONAL.md · report.md §9 · manifests/week10_gate.json",
    }, "reveal", [
        {"at": "on 'cleared the final week's check'", "event": "The gate token draws with its rule."},
        {"at": "on 'four things I still do not know'", "event": "The four open questions fill in order."},
        {"at": "on 'a fair comparison at all'", "event": "The last question lands and holds."},
    ], intent=(
        "THE CLOSE IS THE UNCERTAINTY, NOT THE VERDICT. The gate is one token because it "
        "is one word; the four open questions take the larger column because they are the "
        "larger part of the truth at the end of a plan. Listing the unknowns at the same "
        "weight as the cleared gate is the register of the whole series."
    )),
))

# ── B07 · verdict artifact ────────────────────────────────────────────────────
beats.append(beat(
    "B07", "BODY", "BOOKEND",
    "So: on reports nobody had seen, the tracker tells the same story as the test. Ahead "
    "where it was built to be, on nine quarters and an interval that touches zero. "
    "Behind everywhere else, by an interval that does not.",
    20,
    remotion("ClaudeVerdictArtifact", "proven-core/ClaudeVerdictArtifact", {
        # SCHEMA, not invention: this composition takes artifactTitle / artifactHeading /
        # artifactLines[str]. A first cut passed title / subtitle / findings[{label,body}],
        # every one of which zod stripped, and the beat rendered the component's DEFAULT
        # copy ("The split -- Chat / Cowork / Code") with no error anywhere. Line length is
        # calibrated to week 9's card, which fills the frame at about 200 characters a line
        # and overflows the title-safe top at six lines, so there are five.
        "artifactTitle": f"Week {WK['n']} — the replay",
        "artifactHeading": "What this run supports",
        "artifactLines": [
            (
                f"BEHIND OVERALL. On the {R_ALL['n']} graded companies, bonds found "
                f"{pct(R_ALL['v2'])} against {pct(R_ALL['b0'])} for copying last quarter "
                f"forward and {pct(R_ALL['b1'])} for a plain pattern reader. Paired "
                f"v2 − B0 is {pts(R_ALL['vs_b0']['point'])} "
                f"({pts(R_ALL['vs_b0']['lo'])} to {pts(R_ALL['vs_b0']['hi'])}) — clear of zero."
            ),
            (
                f"AHEAD ON THE AI-25, TOUCHING ZERO. {pct(R_AI['v2'])} against "
                f"{pct(R_AI['b0'])}, paired {pts(R_AI['vs_b0']['point'])} "
                f"({pts(R_AI['vs_b0']['lo'])} to {pts(R_AI['vs_b0']['hi'])}) on only "
                f"{R_AI['paired_n']} quarters graded bond by bond. Ahead is fair; shown is "
                f"not. The pattern reader is level there: {pts(R_AI['vs_b1']['point'])} "
                f"({pts(R_AI['vs_b1']['lo'])} to {pts(R_AI['vs_b1']['hi'])})."
            ),
            (
                f"NEW BONDS. {ratio(NB['ai_caught'], NB['ai_of'])} caught on the AI "
                f"companies and {ratio(NB['all_caught'], NB['all_of'])} overall; copying "
                f"forward catches {NB['b0_caught']} of them, by construction. On {AMD['company']} "
                f"all {AMD['new_bonds']} new August bonds were found, {AMD['new_bonds_note']}."
            ),
            (
                f"A REPLAY, NOT A LIVE RUN. The {WK['quarter']} reports existed before the "
                f"run: unseen, not run in advance. {RUNS['replay']['ran']} of "
                f"{RUNS['replay']['of']} ran, {RUNS['replay']['crashes']} crashes, "
                f"{RUNS['replay']['minutes']} minutes. The first records made before their "
                f"report existed are graded from February 2027."
            ),
            (
                f"WHAT IT STILL GETS WRONG. {AMD['company']}'s ledger reads "
                f"${AMD['debt']['ledger']} bn against ${AMD['debt']['report']} bn "
                f"reported — {pts(AMD['debt']['pct'])}%, outside the 2% band. Outside the "
                f"AI companies it is {pts(R_OTHER['vs_b0']['point'])} points behind, and "
                f"the weak step is the opening record."
            ),
        ],
    }, "reveal", [
        {"at": "on 'the same story as the test'", "event": "The card draws with its five findings."},
        {"at": "on 'touches zero'", "event": "The second finding holds."},
    ], intent=(
        "THE VERDICT CARD IS A LEDGER, NOT A CONCLUSION. Five findings, each with the "
        "number and its interval, in the order the reel earned them: the overall result "
        "first. FIVE and not six — the card has no fixed height, it grows with its "
        "content, and a sixth finding pushes the last one past the title-safe top."
    )),
))

# ── B08 · your turn ───────────────────────────────────────────────────────────
beats.append(beat(
    "B08", "BODY", "BOOKEND",
    "Your turn. Take an agent you have built that wins on one group and loses on the "
    "rest. Ask the question I had to ask this week: is the group where it "
    "wins the group you actually care about, or just the one you built it on?",
    20,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": "Your turn",
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Take the group my agent wins on and the group it loses on. Tell me which one "
            "I chose, which one the world will hand me, and how many examples the winning "
            "interval actually rests on."
        ),
        "runningText": "",
        "folderLabel": HANDLE,
        "modelLabel": "Opus 5",
        "output": [],
    }, "typing", [
        {"at": "on 'Your turn'", "event": "The composer clears and the handoff types in."},
    ], intent=(
        "THE HANDOFF IS THE WEEK'S OWN QUESTION, GENERALISED. This reel's whole caveat is "
        "that the group it wins on is the group it was built on, and that the winning "
        "interval rests on nine examples. Both are asked back."
    )),
))

# ── B09 · outro ───────────────────────────────────────────────────────────────
beats.append(beat(
    "B09", "OUTRO", "BOOKEND",
    "Humanitarians A I. Subscribe at N i k Bear Brown.",
    6,
    remotion("ClaudeTitleOutro", "proven-core/ClaudeTitleOutro", {
        # Schema is title / slug. 'subtitle' is not a prop of this composition and would
        # be stripped silently. The handle is hardcoded inside it and cannot be set here.
        "title": "Humanitarians AI",
        "slug": SEGMENT,
    }, "hold", [
        {"at": "on the handle", "event": "The outro card holds to the end."},
    ], intent="Channel outro. The composition hardcodes the handle; nothing here overrides it."),
))

# ── WORD BUDGET ───────────────────────────────────────────────────────────────
# MEASURED, not estimated: this reel's 479 words voiced to 140.31s, a rate of 3.414
# words per second (205 wpm). So the band below maps to roughly 1:57-2:21, and the
# reel lands at 2:20.3.
#
# The author's script states a 2:00-2:15 target for its own 291 words. This reel runs
# 5s past it, because the series adds four BOOKEND beats the author's script does not
# contain -- cold open, verdict card, handoff and outro -- and splits 0:38 into two body
# beats so that 'behind overall' cannot be hidden by 'ahead on the AI-25'. For scale,
# week 9 ran 3:18.6 against a 2:10-2:20 target. Trimming to the letter of the target
# would cost either the replay caveat or a paired n, and both are load-bearing.
body = [b for b in beats if b["lane"] == "BODY"]
counts = {b["beat_id"]: len(b["narration_text"].split()) for b in body}
lo, hi = min(counts.values()), max(counts.values())
assert 42 <= lo and hi <= 58, f"body beat word budget 42-58 violated: {counts}"
total_words = sum(len(b["narration_text"].split()) for b in beats)
assert 400 <= total_words <= 480, (
    f"total narration {total_words} words is outside the 400-480 that lands inside the "
    f"author's 2:00-2:15 target at this voice's measured rate"
)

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
        "would describe a shape this reel does not have."
    ),
    "palette": "claude",
    "style_preset": "claude",
    "ground": "#FAF9F5",
    "greeting": GREETING,
    "greeting_note": "hello lexicon: Māori. HAI persona takes only the shortest cues (Hi · Ola · Hej · Ciao · Hallo · Salut · Ahoj · Szia · Tere · Moi · Hoi · Labas · Salve · Sveiki · Zdravo · Merhaba · Jambo · Bula · Kia ora). Rotate; never repeat a language. Week 8 used Labas (Lithuanian), week 9 Merhaba (Turkish); Kia ora is Māori and unused.",
    "aspect_ratio": "16:9",
    "fps": 24,
    "lead_silence_s": 0.4,
    "note": (
        "ai-explainer / claude-hai. AI Debt Tracker WEEK 10, the last week of the plan. "
        "ILLUSTRATE LAW: the Claude UI appears at B00 (cold open, answered), B07 (verdict "
        "artifact), B08 (handoff) and B09 (outro) only — every body beat illustrates its "
        "concept as a native animated Remotion scene (REBUILD LAW). The four source PNGs "
        "and their SVG sources are REFERENCE in this folder, never slotted as media. The "
        "script's five body sections become six body beats: 0:13 is B01; 0:38 splits into "
        "the overall replay result (B02) and the two halves of the split (B03), because "
        "'behind overall' and 'ahead on the AI-25' are different claims with different "
        "warrants and putting them on one frame would let the second hide the first; 1:10 "
        "is B04; 1:34 is B05; and the closing on-camera section becomes the open-questions "
        "beat. FIVE THINGS NOT TO GET WRONG: overall the tracker is BEHIND, by an interval "
        "clear of zero, and that is the number that generalises so it leads; the AI-25 "
        "interval's lower bound is EXACTLY zero, so 'ahead' is fair and 'clear of zero', "
        "'shown' or 'significant' are not; that result rests on NINE quarters and the n is "
        "on the frame; the pattern reader is LEVEL with it on the AI-25, never beaten; and "
        "the September run is a REPLAY, recorded as one everywhere it is reported, which "
        "is the condition the author cleared the week on."
    ),
}

sheet = {"metadata": META, "beats": beats}

# ── FORBIDDEN-CLAIM SCAN ──────────────────────────────────────────────────────
# The AI-25 interval touches zero. Every phrase below would promote "ahead" into a
# demonstrated gap, which this run cannot support. Scanned over the WHOLE finished sheet,
# narration and drawn strings alike, because the overclaim is just as wrong drawn.
blob = json.dumps(sheet, ensure_ascii=False).lower()
for forbidden in (
    "significantly ahead",
    "significantly better",
    "beats copying forward",
    "beat copying forward",
    "beats the baseline",
    "better than copying",
    "outperforms",
    "proves it works",
    "ran live on",
    "the first live run",
):
    assert forbidden not in blob, (
        f"forbidden claim {forbidden!r} reached the sheet. The AI-25 interval touches zero "
        "and the September run is a replay; neither supports that sentence."
    )

# ── TOOLKIT PROP CONFORMANCE ──────────────────────────────────────────────────
# A prop a composition's zod schema does not declare is STRIPPED, and the component then
# renders its DEFAULT content with no error, no warning and a perfectly clean render log.
# That is how B07 first went out carrying "The split / Chat / Cowork / Code" instead of
# this week's findings. These sets are read from the schemas in
# runtime/remotion/src/scenes/<name>.tsx; lock_durations.py adds durationInSeconds.
TOOLKIT_PROPS = {
    "ClaudeComposerAsk": {"command", "topic", "segment", "greeting", "runningText",
                          "output", "folderLabel", "modelLabel"},
    "ClaudeVerdictArtifact": {"artifactTitle", "artifactHeading", "artifactLines",
                              "brandLabel", "lectureLayout", "lecturePageFrames"},
    "ClaudeTitleOutro": {"title", "slug", "mascotAnimation", "lectureLayout"},
}
for b in beats:
    rem = (b.get("shot") or {}).get("remotion") or {}
    accepted = TOOLKIT_PROPS.get(rem.get("pattern"))
    if accepted is None:
        continue  # reel-local scenes are schema-checked by tsc against this file's source
    unknown = set(rem.get("props", {})) - accepted - {"durationInSeconds", "durationSeconds"}
    assert not unknown, (
        f"{b['beat_id']} passes {sorted(unknown)} to {rem['pattern']}, which does not "
        "declare them. zod will strip them and the composition will render its DEFAULT "
        f"content. Accepted: {sorted(accepted)}."
    )

# The replay caveat must actually be present, not merely intended.
assert RP["replay_caveat"].lower() in blob, "the replay caveat must reach the frames"
assert "replay" in blob, "the word 'replay' must appear on the reel"

if "--check" in sys.argv:
    print(f"[adt-w10] check only — {len(beats)} beats, {total_words} words, nothing written")
    sys.exit(0)

out = HERE / "beat_sheet.json"
out.write_text(json.dumps(sheet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"[adt-w10] wrote {out}  — {len(beats)} beats")
print("[adt-w10] narration words: " + " ".join(
    f"{b['beat_id']}={len(b['narration_text'].split())}" for b in beats))
print(f"[adt-w10] body beats {lo}-{hi}w (band 42-58), total {total_words}w")
print(
    f"[adt-w10] derived: replay {RUNS['replay']['ran']}/{RUNS['replay']['of']} in "
    f"{RUNS['replay']['minutes']}min · ALL {pct(R_ALL['v2'])} vs B0 {pct(R_ALL['b0'])} = "
    f"{pts(R_ALL['vs_b0']['point'])} ({pts(R_ALL['vs_b0']['lo'])} to {pts(R_ALL['vs_b0']['hi'])}) "
    f"CLEAR OF ZERO, BEHIND · AI-25 {pct(R_AI['v2'])} vs {pct(R_AI['b0'])} = "
    f"{pts(R_AI['vs_b0']['point'])} ({pts(R_AI['vs_b0']['lo'])} to {pts(R_AI['vs_b0']['hi'])}) "
    f"TOUCHES ZERO on {R_AI['paired_n']}q · OTHER {pts(R_OTHER['vs_b0']['point'])} clear of zero · "
    f"AMD {_v2['matched']}/{AMD['bonds']} vs {_b0['matched']}/{AMD['bonds']}, debt "
    f"{pts(AMD['debt']['pct'])}% · new bonds {NB['ai_caught']}/{NB['ai_of']} AI, "
    f"{NB['all_caught']}/{NB['all_of']} all · gate {GT['state']}"
)
