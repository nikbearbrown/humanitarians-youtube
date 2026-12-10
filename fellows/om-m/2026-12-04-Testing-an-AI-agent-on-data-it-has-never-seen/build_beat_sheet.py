#!/usr/bin/env python3
"""
build_beat_sheet.py — AI Debt Tracker, WEEK 8: testing an AI agent on data it has never
seen.

Writes beat_sheet.json with EVERY on-screen figure injected from figdata.json. No number
is typed into a scene or into a beat sheet by hand.

THE FRAMING ASSERTION of this reel is the MIRROR IMAGE of week 7's, and that is the one
thing most likely to be got wrong by copying last week's chassis.

Week 7's intervals all CROSSED ZERO, so the only honest sentence was "no difference
shown", and the build asserted every interval straddled zero. Week 8's headline interval
DOES NOT. v1 − B0 on recall is −17.8 points with a range of −22.8 to −13.2, clear of zero
on the low side. The reel is therefore ENTITLED to say v1 lost, and it says so plainly.
The build asserts `hi < 0` — if that interval ever started touching zero, B03 would be
claiming something this run cannot support and the build must fail.

The SECOND half of the framing is that the entitlement is not universal. On the 25 AI
companies the paired difference is −6.3 (−18.5 to +5.2), which DOES contain zero. On that
subgroup the sentence goes back to "no difference shown", and B06 says it in those words.
The build asserts both: the overall interval clear of zero, the AI-25 interval straddling
it. A reel that said "it fails everywhere" would be overclaiming by exactly one subgroup.

A THIRD assertion holds the diagnosis. A4 — the same run given the answer key's starting
ledger — finds 95.7%, and A4 − v1 is +21.9 (+17.4 to +26.8), also clear of zero. So the
loss is located: not in how v1 reads the quarter's filings, but in how it builds the
ledger it starts from. A4 IS NOT A SYSTEM ANYONE COULD RUN, and every frame carrying it
says so on the frame, because an oracle start borrowed from the answer key presented as a
result would be the single most misleading thing this reel could do.

A FOURTH holds the mechanism, which is the sharpest thing the week teaches. The grader
pairs a bond to the answer key on its ISSUER and its DUE YEAR. A bond read without a year
can never be paired, so it counts as a MISS and never as an EXTRA. Recall collapses;
precision does not move. The build asserts recall fell far while precision held, because
B05 exists to explain exactly that shape and would be explaining nothing otherwise.

A FIFTH holds the causes. The five classes must sum to 801, and the yearless class must be
larger than the other four together — otherwise "most of that is one thing" is false.

A SIXTH keeps the two ablations honest. The investigators (+0.1) and the exhibits (+0.4)
are asserted to be an order of magnitude smaller than the 17.8-point deficit, which is the
whole reason B07 draws them on the deficit's own scale rather than on one of their own.

THREE DENOMINATORS RUN THROUGH THIS WEEK and they are not interchangeable: 400 quarters
run, 329 graded bond by bond, 358 gradable on total debt. The build asserts all three
differ and that the total-debt column carries its own denominator on the frame.

FOUR CLAIMS ARE NOT MEASURED in figdata.json. They come from narration_script.md,
FRICTIONAL.md and the project manifests, are passed as named constants below, and every
screen that uses one says where it came from:
  · GATE_RECORD  — the week is recorded CLEARED by Om Mali after manual review (2026-12-05)
  · JUDGMENTS    — which rows are instruments is qwen3:4b's judgment, not a person's
  · READING      — why the years go missing is the author's reading, not a measurement
  · TAG_NOT_MADE — the v1 git tag is the author's to make, and is not made yet

NO DEFECT ID IS INVENTED. The week gives P68, P69, P70, P71. Nothing else.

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

RUN = FIG["run"]
TB = FIG["table"]
FL = FIG["floor"]
CA = FIG["causes"]
PA = FIG["pairing"]
GR = FIG["groups"]
NH = FIG["nohelp"]
RFU = FIG["refused"]
LM = FIG["limits"]
GT = FIG["gate"]
JG = FIG["judgments"]
NX = FIG["next"]

ROW = {r["key"]: r for r in TB["rows"]}
V1, B0, B1, A4 = ROW["v1"], ROW["b0"], ROW["b1"], ROW["a4"]
FL_LOSS = FL["bands"][0]
FL_FIX = FL["bands"][1]
G_AI, G_OTHER = GR["rows"][0], GR["rows"][1]


def pct(x):
    return f"{x * 100:.1f}%"


def pts(x):
    # A signed quantity that will be DRAWN, never spoken. Python's format gives an ASCII
    # hyphen-minus; this reel puts signed figures on five different frames and B09 puts
    # several on one. One operator, one character. No caller of this feeds narration_text,
    # so the Kokoro audio is untouched by it. (Week 7, defect 12.)
    return f"{x:+.1f}".replace("-", "−")


# ── ASSERTIONS ────────────────────────────────────────────────────────────────
# FIRST — the run itself. 400 of 400, no crashes, and the contract refused two.
assert RUN["rows"][0]["got"] == RUN["rows"][0]["of"] == 400, "400 of 400 episodes is the headline"
assert RUN["crashes"] == 0, "0 crashes is the headline"
assert RUN["rows"][1]["got"] < RUN["rows"][1]["of"], (
    "the signal contract refused two records; if company records ever validated 400 of 400 "
    "the refusal line and B08's limit would be announcing something that did not happen"
)
assert RUN["rows"][1]["of"] - RUN["rows"][1]["got"] == RFU["n"], "398 of 400 means 2 refused"
assert RUN["rows"][2]["got"] == RUN["rows"][2]["of"], "sector records passed, 12 of 12"
assert abs(sum(RUN["sessions"]) - RUN["minutes"]) <= 2, (
    "the three session lengths are rounded to the minute and do NOT add to 276 exactly "
    "(47+43+185=275). They may never be drawn as an addition that resolves; the frame "
    "shows them as three lengths and states the total separately. Week 7's defect 3 was "
    "an '=' asserting arithmetic the source does not support."
)
assert len(RUN["sessions"]) == RUN["stops"] + 1, "two memory stops means three sessions"
assert RUN["split"]["ai_quarters"] + RUN["split"]["other_quarters"] == RUN["rows"][0]["of"], (
    "100 AI-25 quarters + 300 other quarters = the 400 test quarters"
)

# SECOND — FRAMING, half one: v1 is below the floor AND THE INTERVAL PROVES IT.
assert V1["recall"] < B0["recall"], "v1's recall is below carry-forward's on the day"
assert FL_LOSS["hi"] < 0, (
    "FRAMING half one. Unlike every week before it, THIS interval does not touch zero: "
    "−22.8 to −13.2. That is what entitles B03 to say the loss is real rather than "
    "'no difference shown'. If the upper end ever reached zero, B03 would be overclaiming."
)
assert FL_LOSS["lo"] < FL_LOSS["point"] < FL_LOSS["hi"], "point estimate inside its own interval"

# THIRD — FRAMING, half two: and on the AI-25 it is NOT entitled to that sentence.
assert G_AI["lo"] < 0 < G_AI["hi"], (
    "FRAMING half two. The AI-25 paired difference STRADDLES ZERO (−18.5 to +5.2), so on "
    "those 25 companies the honest sentence is 'no difference shown'. A reel that said the "
    "tracker fails everywhere would be overclaiming by exactly this subgroup."
)
assert G_AI["crosses"] is True and G_OTHER["crosses"] is False
assert G_OTHER["hi"] < 0, "the other 75 companies ARE clear of zero"
assert G_AI["v1"] < G_AI["b0"] and G_OTHER["v1"] < G_OTHER["b0"]
assert G_OTHER["v1"] < G_AI["v1"], "v1 does worse on the companies it never saw"

# FOURTH — the diagnosis. The oracle start recovers it, and it is never a runnable system.
assert A4["recall"] > V1["recall"], "the oracle start finds more than v1 does"
assert FL_FIX["lo"] > 0, (
    "A4 − v1 must be clear of zero on the high side, or 'the starting ledger is the "
    "problem' is a guess rather than a measurement"
)
assert "answer key" in A4["note"], (
    "A4 IS NOT A RUNNABLE SYSTEM. Its starting ledger is borrowed from the answer key, and "
    "every frame that shows it must say so in its own note. An oracle start presented as a "
    "result is the most misleading thing this reel could put on a frame."
)
assert abs(A4["recall"] - B1["recall"]) < 1e-9, (
    "A4 and B1 land on the SAME recall to one decimal (95.7%). They are different things "
    "and must never be merged into one row."
)

# FIFTH — the mechanism. Recall collapses; precision does not move.
assert B0["recall"] - V1["recall"] > 0.15, "recall falls by more than 15 points"
assert abs(B0["precision"] - V1["precision"]) < 0.03, (
    "precision holds within 3 points. B05 exists to explain THIS SHAPE — a yearless bond "
    "is a miss, never an extra — and would be explaining nothing if precision had moved "
    "with recall."
)
assert PA["miss"]["value"] == pct(V1["recall"]) and PA["extra"]["value"] == pct(V1["precision"]), (
    "the two figures on B05 must be v1's own recall and precision, not retyped numbers"
)
assert sum(1 for r in PA["read"] if not r["got"]) == 1, "exactly one field is missing: the year"

# SIXTH — the causes close, and one of them really is most of it.
assert sum(r["n"] for r in CA["rows"]) == CA["total"], "the five causes must sum to 801"
hot = [r for r in CA["rows"] if r["hot"]]
assert len(hot) == 1 and hot[0]["n"] > sum(r["n"] for r in CA["rows"] if not r["hot"]), (
    "'most of that is one thing' — the yearless class (483) must be larger than the other "
    "four together (318), or the sentence is false"
)
assert CA["ledgers"]["noyear"] < CA["ledgers"]["bonds"]
assert CA["example"]["got"] == CA["example"]["of"], (
    "Mastercard's point is that ALL 24 bonds were found. A partial find would make it an "
    "ordinary miss instead of the week's clearest illustration."
)

# SEVENTH — the ablations are not merely small, they are invisible at this scale.
for r in NH["rows"]:
    assert r["points"] * 10 < NH["deficit"], (
        f"{r['id']} must be an order of magnitude below the 17.8-point deficit; that is why "
        f"B07 draws it on the deficit's scale rather than on one of its own"
    )
assert NH["speed"]["slow"] / NH["speed"]["fast"] - NH["speed"]["times"] < 0.01, (
    "1.11x must be the ratio of the two measured times, not a number typed beside them"
)

# EIGHTH — three denominators, none of them interchangeable.
assert len({RUN["rows"][0]["of"], TB["graded_n"], TB["td_of"]}) == 3, (
    "400 run, 329 graded bond by bond, 358 gradable on total debt. Three populations. A "
    "shared denominator would mean one of the three columns is mislabelled."
)
assert str(TB["td_of"]) in TB["td_note"], "the total-debt column must carry its own denominator"

# NINTH — no invented defect ids.
IDS = {"P68", "P69", "P70", "P71"}
seen = {w.strip(".,;:()") for w in json.dumps(FIG).replace('"', " ").split()
        if len(w.strip(".,;:()")) == 3 and w.strip(".,;:()").startswith("P")
        and w.strip(".,;:()")[1:].isdigit()}
assert seen <= IDS, f"invented defect id(s): {sorted(seen - IDS)}"

# ── NAMED CONSTANTS — not measured, and every frame that uses one says so ─────
GATE_RECORD = {"state": GT["state"], "by": GT["by"], "where": GT["where"], "note": GT["note"]}
JUDGMENTS = {"note": JG["note"]}
READING = CA["classes"]
TAG_NOT_MADE = LM["tag"]
NOT_IN_FIGDATA = "Not measured in figdata.json"

HANDLE = "@HumanitariansAI"
SEGMENT = "Testing an AI Agent on Data It Has Never Seen"
SLUG = "testing-an-ai-agent-on-data-it-has-never-seen"
KICKER = "Irreducibly Human"     # GATE L rule 7 — the FIXED claude-hai series name
GREETING = "Labas, HAI"          # Lithuanian. Never repeats a language; see metadata note.


def sentence_case(text: str) -> str:
    """Uppercase the first letter ONLY.

    str.capitalize() also lowercases everything after it, which turns proper nouns like
    B0 and Mastercard into b0 and mastercard on the frame. GATE V passes a case-folded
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


LOCAL = "reel-local/TestingOnUnseenData"
beats = []

# ── B00 · COLD OPEN ───────────────────────────────────────────────────────────
beats.append(beat(
    "B00", "COLD OPEN", "BOOKEND",
    "Hi, I'm Om Mali. This video is about running my A I debt tracker on the test split — "
    "four hundred company-quarters it had never seen, opened once, for the one run that "
    "counts. This is week eight of the A I Debt Tracker. It finished all four hundred "
    "without crashing. And it lost to copying last quarter's report forward.",
    21,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": GREETING,
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Run version one, exactly as frozen, on the test split I have never opened. "
            "All four hundred quarters, once. Grade it against the baselines with paired "
            "intervals, and tell me where it loses."
        ),
        "runningText": "test_run.py — 400 quarters, one pass…",
        "folderLabel": HANDLE,
        "modelLabel": "Opus 5",
        "effortLabel": "High",
        "output": [
            f"{RUN['rows'][0]['got']} of {RUN['rows'][0]['of']} quarters finished, "
            f"{RUN['crashes']} crashes, {RUN['minutes']} minutes, every quarter run once",
            f"and it lost to the floor: bonds found {pct(V1['recall'])} against "
            f"{pct(B0['recall'])} for carrying last quarter forward — paired "
            f"{pts(FL_LOSS['point'])} points, interval {pts(FL_LOSS['lo'])} to "
            f"{pts(FL_LOSS['hi'])}, which does NOT cross zero",
            f"the cause is one step: given the answer key's starting ledger the same run "
            f"finds {pct(A4['recall'])}, and {CA['rows'][0]['n']} of the "
            f"{CA['total']} bonds it loses were read without a due year ({CA['rows'][0]['id']})",
        ],
    }, "type-on", [
        {"at": "on 'four hundred company-quarters it had never seen'",
         "event": "The ask types into the Claude composer."},
        {"at": "on 'it lost to copying last quarter's report forward'",
         "event": "The result lands ANSWERED with three output lines — the clean run, the loss with its interval, and where the loss comes from."},
    ], intent="COLD OPEN LAW: the ask is the week itself and it lands ANSWERED. The second output line is the retraction — the run was flawless and the result is a defeat. Nothing is held for a reveal, including the diagnosis."),
))

# ── B01 · THE RUN ─────────────────────────────────────────────────────────────
beats.append(beat(
    "B01", "OPENED ONCE", "BODY",
    "The test split is four hundred company-quarters, held back since week one. Version "
    "one ran all of them, zero crashes, two hundred and seventy-six minutes. My laptop ran "
    "out of memory twice, so it ran in three sittings — but each resume carried on from "
    "checkpoints, so every quarter ran exactly once. That is the only rule that matters here.",
    22,
    remotion("W8Once", LOCAL, {
        "sparkLine": "A test split is spent, not used.",
        "eyebrow": "AI DEBT TRACKER · THE TEST SPLIT",
        "title": "Four hundred quarters, opened once",
        "subtitle": f"{RUN['how']} · {RUN['when']}",
        "rows": [{"label": r["label"], "got": r["got"], "of": r["of"], "hot": r["hot"],
                  "note": r["note"]} for r in RUN["rows"]],
        "headline": RUN["headline"],
        "sessionsLabel": "the run, broken by two memory stops",
        "sessions": [{"minutes": m, "label": f"{m} min"} for m in RUN["sessions"]],
        "stopLabel": f"{RUN['stops']} × out of memory",
        "resume": RUN["resume"],
        "frozen": RUN["frozen"],
        "note": RUN["sessions_note"],
        "source": "SOURCE: AI Debt Tracker docs/test_results.md · pantry/adt-w8-once.svg · figdata.json",
    }, "fill", [
        {"at": "on 'ran all of them, zero crashes'", "event": "The three count tracks fill."},
        {"at": "on 'it ran in three sittings'", "event": "The run splits into three session blocks with the two memory stops between them."},
        {"at": "on 'every quarter ran exactly once'", "event": "The resume line lands beneath."},
    ], intent="Three count tracks, then the run drawn AS A LENGTH OF TIME divided into three sessions by two stops. The sessions are drawn proportionally and the total is stated separately, because the three rounded lengths do not add to 276 exactly and an addition that does not resolve is worse than no addition."),
))

# ── B02 · THE RESULTS TABLE ───────────────────────────────────────────────────
beats.append(beat(
    "B02", "THE RESULTS TABLE", "BODY",
    "Here is the whole table — the week's check. Graded bond by bond, version one found "
    "seventy-four percent of the bonds. Carrying last quarter forward found ninety-two. A "
    "few regular expressions found ninety-six. Precision barely moves; all three sit within "
    "two points. Version one is last on every column it is graded on.",
    22,
    remotion("W8Table", LOCAL, {
        "sparkLine": "The dumbest baseline wins.",
        "eyebrow": "AI DEBT TRACKER · THE WEEK 8 CHECK",
        "title": "v1 against two baselines and the oracle start",
        "subtitle": f"{TB['graded']} · {TB['intervals']}",
        "columns": [
            {"key": "recall", "name": "Bonds found", "note": f"recall, of {TB['graded_n']}"},
            {"key": "precision", "name": "Precision", "note": f"of {TB['graded_n']}"},
            {"key": "td", "name": TB["td_label"], "note": TB["td_note"]},
        ],
        "rows": [{
            "label": r["label"], "note": r["note"], "hot": r["hot"],
            "recall": r["recall"], "recallS": pct(r["recall"]),
            "precisionS": pct(r["precision"]),
            "tdS": f"{r['td']} of {TB['td_of']}",
        } for r in TB["rows"]],
        "denomNote": (
            f"Bonds found and precision are measured on {TB['graded_n']} quarters; "
            f"total debt within 2% on {TB['td_of']}. Different populations."
        ),
        "b2Line": (
            f"{TB['b2']['label']}: {pct(TB['b2']['recall'])} — {TB['b2']['where']}."
        ),
        "verdict": TB["verdict"],
        "note": "",
        "source": "SOURCE: AI Debt Tracker docs/test_results.md · pantry/adt-w8-results.svg · figdata.json",
    }, "stagger", [
        {"at": "on 'Here is the whole table'", "event": "The column heads set, each with its own denominator."},
        {"at": "on 'version one found seventy-four percent'", "event": "The v1 row lands last and in the accent, its recall bar visibly the shortest."},
        {"at": "on 'last on every column'", "event": "The verdict closes the frame."},
    ], intent="A TABLE, not bars — the week's check is literally 'the complete results table', so the frame is that object. The recall column carries a bar inside each cell so the ordering is a length as well as a number. Each column head carries its OWN denominator, because 329 and 358 are different populations. A4's note says on the frame that its start is borrowed from the answer key."),
))

# ── B03 · BELOW THE FLOOR ─────────────────────────────────────────────────────
beats.append(beat(
    "B03", "BELOW THE FLOOR", "BODY",
    "Paired on the same quarters, version one is seventeen point eight points below the "
    "floor, and the range runs from minus twenty-three to minus thirteen. It does not touch "
    "zero. Last week every interval crossed zero and I said no difference shown. This week "
    "I cannot say that. This is a real loss.",
    21,
    remotion("W8Floor", LOCAL, {
        "sparkLine": "Last week, this crossed zero.",
        "eyebrow": "AI DEBT TRACKER · WHAT IS ACTUALLY SHOWN",
        "title": "A difference the run can actually support",
        "subtitle": f"Paired differences in recall points, on {TB['graded_n']} quarters · {TB['intervals']}",
        "scaleMin": FL["scale"]["min"],
        "scaleMax": FL["scale"]["max"],
        "zeroLabel": FL["zero_label"],
        "bands": [{"name": b["name"], "point": b["point"], "lo": b["lo"], "hi": b["hi"],
                   "hot": b["hot"], "read": b["read"],
                   "pointS": pts(b["point"]),
                   "rangeS": f"{pts(b['lo'])} to {pts(b['hi'])}"} for b in FL["bands"]],
        "verdict": FL["verdict"],
        "shown": FL["shown"],
        "note": FL["cause"],
        "source": "SOURCE: AI Debt Tracker docs/test_results.md · figdata.json",
    }, "diverge", [
        {"at": "on 'seventeen point eight points below the floor'", "event": "The first interval draws, entirely to the left of the zero line."},
        {"at": "on 'It does not touch zero'", "event": "The zero line holds clear of both end caps."},
        {"at": "on 'This is a real loss'", "event": "The second interval opens on the far side — the oracle start's gain — and the verdict lands."},
    ], intent="SHOW-DON'T-TELL, and the frame the reel turns on. Two ranges on one signed scale, zero drawn between them and touched by neither: the loss on the left, what recovers it on the right. These are RANGES, not bars from an origin — the point estimate is a tick inside its range, never a filled bar, because a bar would read as a magnitude. The scale is symmetric about zero so neither side is given more room than the other."),
))

# ── B04 · WHERE THE BONDS GO ──────────────────────────────────────────────────
beats.append(beat(
    "B04", "WHERE THE BONDS GO", "BODY",
    "So where do the bonds go? Eight hundred and one of them, sorted by cause. Four hundred "
    "and eighty-three were read correctly but without a due year. Mastercard is the clearest "
    "case: twenty-four of twenty-four bonds found, with their coupons and their amounts, and "
    "not one year. Across every opening ledger, a third of the bonds had no year.",
    23,
    remotion("W8Causes", LOCAL, {
        "sparkLine": "Most of it is one thing.",
        "eyebrow": "AI DEBT TRACKER · WHERE THE BONDS GO",
        "title": f"{CA['total']} bonds, by cause",
        "subtitle": f"{CA['what']} · the {CA['rows'][0]['n']} are in 81 episodes where half or more of the opening bonds have no year",
        "rows": [{"label": r["label"], "n": r["n"], "hot": r["hot"], "id": r["id"]}
                 for r in CA["rows"]],
        "total": CA["total"],
        "exampleLabel": CA["example"]["who"],
        "example": f"{CA['example']['got']} of {CA['example']['of']} {CA['example']['what']}",
        "ledgerLine": (
            f"{CA['ledgers']['noyear']:,} of {CA['ledgers']['bonds']:,} bonds "
            f"{CA['ledgers']['what']}."
        ),
        "note": READING,
        "source": "SOURCE: AI Debt Tracker docs/test_results.md · DESIGN.md P69 · pantry/adt-w8-where.svg · figdata.json",
    }, "grow", [
        {"at": "on 'Eight hundred and one of them'", "event": "The five cause bars grow on one scale."},
        {"at": "on 'without a due year'", "event": "The first bar runs the full track in the accent; the other four are visibly short."},
        {"at": "on 'not one year'", "event": "The Mastercard line lands beneath."},
    ], intent="Five bars on ONE scale, set by the largest cause, so that 483 against 159 is a length and not a comparison the viewer has to do. The accent is on the one cause that is most of the total. The Mastercard line is the example that makes the class concrete: every bond found, every bond unusable."),
))

# ── B05 · WHY A YEARLESS BOND IS A MISS ───────────────────────────────────────
beats.append(beat(
    "B05", "A MISS, NEVER AN EXTRA", "BODY",
    "Here is why that costs so much. The grader pairs a bond to the answer key on its issuer "
    "and its due year. A bond with no year can never be paired, so it counts as a miss — and "
    "it never counts as an extra. Recall collapses to seventy-four percent. Precision does "
    "not move at all.",
    21,
    remotion("W8Pairing", LOCAL, {
        "sparkLine": "A miss, never an extra.",
        "eyebrow": "AI DEBT TRACKER · HOW THE GRADER PAIRS",
        "title": "Why a bond with no year is invisible",
        "subtitle": PA["key"],
        "cardLabel": PA["card"],
        "fields": [{"field": r["field"], "value": r["value"], "got": r["got"]}
                   for r in PA["read"]],
        "outcomes": [
            {"label": PA["miss"]["label"], "what": PA["miss"]["what"],
             "metric": PA["miss"]["metric"], "value": PA["miss"]["value"], "hot": True},
            {"label": PA["extra"]["label"], "what": PA["extra"]["what"],
             "metric": PA["extra"]["metric"], "value": PA["extra"]["value"], "hot": False},
        ],
        "lesson": PA["lesson"],
        "note": PA["sanity"],
        "source": "SOURCE: AI Debt Tracker docs/test_results.md · narration_script.md notes · figdata.json",
    }, "split", [
        {"at": "on 'pairs a bond to the answer key'", "event": "The bond card sets out four fields; three are read, the due year is empty."},
        {"at": "on 'it counts as a miss'", "event": "The first outcome lands in the accent, carrying recall."},
        {"at": "on 'Precision does not move at all'", "event": "The second outcome lands beside it, carrying precision — unchanged."},
    ], intent="SHOW-DON'T-TELL: no bars at all. One record with one empty field, and the two different fates that one empty field produces. This is the frame that explains the SHAPE of the whole week — a recall collapse under an untouched precision — and the shape is unreadable from the table alone."),
))

# ── B06 · WHERE IT HOLDS ──────────────────────────────────────────────────────
beats.append(beat(
    "B06", "WHERE IT HOLDS", "BODY",
    "It does not fail everywhere. On the twenty-five A I companies it was built on, "
    "eighty-three percent against eighty-nine — and that interval crosses zero, so no "
    "difference is shown there. On the seventy-five companies it had never read, seventy-two "
    "against ninety-two. Twenty points behind, and that one does not cross zero.",
    22,
    remotion("W8Groups", LOCAL, {
        "sparkLine": "Level on the ones it was built on.",
        "eyebrow": "AI DEBT TRACKER · THE TWO HALVES OF THE SPLIT",
        "title": "Where it holds, and where it does not",
        "subtitle": GR["metric"],
        "groups": [{
            "label": r["label"], "note": r["note"],
            "v1": r["v1"], "v1S": pct(r["v1"]),
            "b0": r["b0"], "b0S": pct(r["b0"]),
            "pointS": pts(r["point"]),
            "rangeS": f"{pts(r['lo'])} to {pts(r['hi'])}",
            "crosses": r["crosses"], "verdict": r["verdict"],
        } for r in GR["rows"]],
        "v1Label": "v1",
        "b0Label": "B0 carry forward",
        "crossesNote": GR["crosses_note"],
        "note": GR["reading"],
        "source": "SOURCE: AI Debt Tracker docs/test_results.md · pantry/adt-w8-groups.svg · figdata.json",
    }, "stagger", [
        {"at": "on 'eighty-three percent against eighty-nine'", "event": "The AI-25 pair draws, close together, with its interval marked as crossing zero."},
        {"at": "on 'seventy-two against ninety-two'", "event": "The second pair opens a visible gap."},
        {"at": "on 'does not cross zero'", "event": "The two verdicts land, one per group — and they are different verdicts."},
    ], intent="Four bars in two pairs, each pair carrying its own paired interval and its own verdict. The two verdicts DIFFER, and that is the beat: on the companies the reader was tuned on, nothing is shown; on the companies it never saw, a great deal is. Drawing one verdict for both would be the overclaim this frame exists to prevent."),
))

# ── B07 · WHAT DOES NOT HELP ──────────────────────────────────────────────────
beats.append(beat(
    "B07", "WHAT DOES NOT HELP", "BODY",
    "Two parts I built add nothing I can measure. The investigators, a tenth of a point. "
    "Reading the exhibits, four tenths. Against a gap of seventeen points, neither is "
    "visible. And running four companies at once is only eleven percent faster than one, "
    "because the model serves one request at a time.",
    21,
    remotion("W8NoHelp", LOCAL, {
        "sparkLine": "Built over three weeks. Not measurable.",
        "eyebrow": "AI DEBT TRACKER · THE ABLATIONS",
        "title": "What turns out not to help",
        "subtitle": NH["scale_label"],
        "deficit": NH["deficit"],
        "deficitLabel": "the gap v1 has to close",
        "rows": [{"label": r["label"], "id": r["id"], "where": r["where"],
                  "points": r["points"], "pointsS": f"{pts(r['points'])} points"}
                 for r in NH["rows"]],
        "speedLabel": f"{NH['speed']['id']} · {NH['speed']['label']}",
        "speedS": f"{NH['speed']['times']}× faster",
        "speedNote": (
            f"{NH['speed']['slow']} minutes against {NH['speed']['fast']}, on "
            f"{NH['speed']['n']} quarters — {NH['speed']['why']}."
        ),
        "a5": NH["a5"],
        "p71": f"{NH['p71']['id']} — {NH['p71']['what']}",
        "verdict": NH["verdict"],
        "note": "",
        "source": "SOURCE: AI Debt Tracker docs/test_results.md · DESIGN.md P71 · pantry/adt-w8-groups.svg · figdata.json",
    }, "shrink", [
        {"at": "on 'The investigators, a tenth of a point'", "event": "The deficit bar is drawn first, full width, as the scale."},
        {"at": "on 'neither is visible'", "event": "The two gains draw on that same scale — slivers against it."},
        {"at": "on 'the model serves one request at a time'", "event": "The speed line lands at the foot."},
    ], intent="SHOW-DON'T-TELL. '+0.1 points' means nothing on its own, so the two gains are drawn ON THE DEFICIT'S OWN SCALE: the thing to be closed runs the full width and the two improvements are slivers beside it. A chart that gave them their own axis would make 0.1 and 0.4 look like a result."),
))

# ── B08 · LIMITS ──────────────────────────────────────────────────────────────
beats.append(beat(
    "B08", "LIMITS", "BODY",
    "What this week does not show. One test pass, so nothing here can be tuned on. Two of "
    "the runs covered the A I companies only. The five causes are counted by code, but why "
    "the years go missing is my reading of the ledgers. And I reviewed the week's work and "
    "cleared the gate.",
    21,
    remotion("W8Limits", LOCAL, {
        "sparkLine": "What the week does not show.",
        "eyebrow": "AI DEBT TRACKER · THE LIMITS",
        "title": "Every claim above, and the limit that narrows it",
        "subtitle": "",
        "pairs": [
            {"claim": f"recall {pct(V1['recall'])}", "limit": LM["one_pass"], "hot": True},
            {"claim": f"{pts(FL_LOSS['point'])} points below the floor",
             "limit": f"Measured on {TB['graded_n']} of the {RUN['rows'][0]['of']} quarters; "
                      f"total debt is graded on {TB['td_of']}. Different populations.",
             "hot": False},
            {"claim": f"{CA['rows'][0]['n']} bonds without a year", "limit": LM["upper"], "hot": False},
            {"claim": "the five causes", "limit": LM["reading"] + " " + LM["unknown"], "hot": False},
            {"claim": f"the oracle start, {pct(A4['recall'])}", "limit": A4["note"][0].upper() + A4["note"][1:] + ".", "hot": False},
            {"claim": "the ablations", "limit": LM["reduced"], "hot": False},
            {"claim": "the ledger values", "limit": JUDGMENTS["note"], "hot": False},
        ],
        "gateLabel": "the week's gate record",
        # The state slot holds ONE token, set large in the mono display face. A whole
        # sentence there wraps past the box and swamps its label — who cleared the gate,
        # and when, belong in the note below it. Weeks 5, 6 and 7 carry the same rule.
        "gateState": GATE_RECORD["state"],
        # The note's own first sentence is already in the first person and already says
        # who cleared the gate, so GATE_RECORD['by'] is NOT repeated here — it would read
        # as a second, third-person clearance. The citation is bracketed once: figdata's
        # `where` must therefore stay free of its own parentheses.
        "gateNote": f"{GATE_RECORD['note']} {TAG_NOT_MADE} "
                    f"({NOT_IN_FIGDATA} — recorded in {GATE_RECORD['where']}.)",
        "nextLabel": "next",
        "next": [NX["what"], NX["detail"], NX["then"]],
        "note": "",
        "source": "SOURCE: narration_script.md notes · FRICTIONAL.md · docs/test_results.md · figdata.json",
    }, "stagger", [
        {"at": "on 'One test pass'", "event": "The claim/limit pairs stagger in, the one-pass limit in the accent."},
        {"at": "on 'why the years go missing is my reading'", "event": "The reading/measurement line lands."},
        {"at": "on 'cleared the gate'", "event": "The gate record is drawn as the largest object on the frame."},
    ], intent="Seven claim/limit pairs, a boxed gate record and the next steps. The one-pass limit takes the ACCENT because it is the limit that binds every number in the reel: these results can never be tuned on. OUTRO-adjacent — the reel ends on its own limits, as every episode in this series does."),
))

# ── B09 · VERDICT ARTIFACT ────────────────────────────────────────────────────
beats.append(beat(
    "B09", "VERDICT", "BOOKEND",
    "So: four hundred of four hundred quarters, zero crashes, run once. Version one found "
    "seventy-four percent of the bonds against ninety-two for carrying last quarter forward "
    "— eighteen points below the floor, and the interval does not cross zero. Given the "
    "answer key's starting ledger, the same run finds ninety-six. Four hundred and "
    "eighty-three of the eight hundred and one bonds it loses were read without a due year.",
    28,
    remotion("ClaudeVerdictArtifact", "proven-core/ClaudeVerdictArtifact", {
        "artifactTitle": SEGMENT,
        "artifactHeading": "What week 8 measured, and what it is allowed to claim",
        "artifactLines": [
            f"THE RUN. {RUN['rows'][0]['got']} of {RUN['rows'][0]['of']} test quarters, "
            f"{RUN['crashes']} crashes, {RUN['minutes']} minutes over "
            f"{len(RUN['sessions'])} sessions. The laptop ran out of memory twice; each "
            f"resume continued from checkpoints, so every quarter ran once. Before every "
            f"run the frozen tree was checked: {RUN['frozen'][len('Before every run: '):]}",
            f"v1 IS BELOW THE FLOOR. Bonds found: v1 {pct(V1['recall'])}, "
            f"B0 carry forward {pct(B0['recall'])}, B1 regex {pct(B1['recall'])}. Paired "
            f"v1 − B0 {pts(FL_LOSS['point'])} points ({pts(FL_LOSS['lo'])} to "
            f"{pts(FL_LOSS['hi'])}) — this interval does NOT contain zero, so the loss is "
            f"shown. Total debt within 2%: {V1['td']} of {TB['td_of']}, last of four.",
            f"THE CAUSE IS THE STARTING LEDGER. Given the answer key's start, the same "
            f"readings find {pct(A4['recall'])}: {pts(FL_FIX['point'])} points "
            f"({pts(FL_FIX['lo'])} to {pts(FL_FIX['hi'])}). That start is borrowed from the "
            f"answer key and is not a system anyone could run. Of the {CA['total']} bonds "
            f"v1 loses, {CA['rows'][0]['n']} were read without a due year "
            f"({CA['rows'][0]['id']}) — {CA['example']['who']}: {CA['example']['got']} of "
            f"{CA['example']['of']} bonds found, none with a year. The grader pairs on the "
            f"year, so recall falls while precision holds at {pct(V1['precision'])}.",
            f"WHERE IT IS NOT SHOWN TO LOSE. AI-25: {pct(G_AI['v1'])} against "
            f"{pct(G_AI['b0'])}, paired {pts(G_AI['point'])} ({pts(G_AI['lo'])} to "
            f"{pts(G_AI['hi'])}) — crosses zero, no difference shown. The other 75: "
            f"{pct(G_OTHER['v1'])} against {pct(G_OTHER['b0'])}, {pts(G_OTHER['point'])} "
            f"({pts(G_OTHER['lo'])} to {pts(G_OTHER['hi'])}) — clear of zero.",
            f"WHAT DOES NOT HELP, AND WHAT IS NOT SETTLED. Investigators "
            f"{pts(NH['rows'][0]['points'])}, exhibits {pts(NH['rows'][1]['points'])}, "
            f"four at a time {NH['speed']['times']}×. {LM['one_pass']} {LM['reading']} "
            f"{TAG_NOT_MADE} I reviewed the week manually and cleared the gate.",
        ],
    }, "stagger", [
        {"at": "on each spoken clause", "event": "One finding staggers in per clause."},
    ], intent="Judgment beat — the artifact page IS the point (ILLUSTRATE LAW carve-out). Five findings, in the order the reel argued them: the run, the loss, the cause, the subgroup where nothing is shown, and what is not settled."),
))

# ── B10 · HANDOFF ─────────────────────────────────────────────────────────────
beats.append(beat(
    "B10", "HANDOFF", "BOOKEND",
    "Your turn. If you are about to test a system on data it has never seen, write down the "
    "dumbest baseline you can think of first, and grade it the same way. Then run both once. "
    "If your system does not beat the dumb one, the interesting question is not how to tune "
    "it — it is which single step is losing it.",
    20,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": "Your turn.",
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Before I open my held-back test set: write me the dumbest baseline that could "
            "pass for my system's job, and grade it exactly the way you grade mine. Then "
            "run both once. If mine loses, do not tune it — find the one step that is "
            "losing it, and show me the measurement that locates it."
        ),
        "runningText": "paste this into Claude…",
        "folderLabel": HANDLE,
        "modelLabel": "Opus 5",
        "effortLabel": "High",
        "output": [],
    }, "type-on", [
        {"at": "on 'the dumbest baseline you can think of'", "event": "The handoff prompt types in."},
        {"at": "on 'which single step is losing it'", "event": "It rests, unanswered — the viewer runs it."},
    ], intent="HANDOFF LAW. Typing is the motion and is legal here (one of exactly two typing beats). The prompt asks for the thing this week actually taught: a baseline you did not want to build, and a diagnosis instead of a tuning pass."),
))

# ── B11 · OUTRO ───────────────────────────────────────────────────────────────
beats.append(beat(
    "B11", "OUTRO", "BOOKEND",
    "Testing an A I agent on data it has never seen. Week eight of the A I Debt Tracker.",
    9,
    remotion("ClaudeTitleOutro", "proven-core/ClaudeTitleOutro", {
        "title": SEGMENT,
        "handle": HANDLE,
        "subline": "week 8 · the AI Debt Tracker",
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
    "greeting_note": "hello lexicon: Lithuanian. HAI persona takes only the shortest cues (Hi · Ola · Hej · Ciao · Hallo · Salut · Ahoj · Szia · Tere · Moi · Hoi · Labas · Salve · Sveiki · Zdravo · Merhaba · Jambo · Bula · Kia ora). Rotate; never repeat a language. Weeks 0-7 used every other entry; Labas is what is left.",
    "aspect_ratio": "16:9",
    "fps": 24,
    "lead_silence_s": 0.4,
    "note": (
        "ai-explainer / claude-hai. AI Debt Tracker WEEK 8. ILLUSTRATE LAW: the Claude UI "
        "appears at B00 (cold open, answered), B09 (verdict artifact), B10 (handoff) and "
        "B11 (outro) only — every body beat illustrates its concept as a native animated "
        "Remotion scene (REBUILD LAW). The four source PNGs and their SVG sources are "
        "REFERENCE in pantry/, never slotted as media. The script's five body sections "
        "become eight body beats: 0:15 is B01; 0:40 splits into the results table (B02) "
        "and the paired interval that makes the loss real (B03), because the table is the "
        "week's stated check and the interval is what entitles the reel to call it a loss; "
        "1:10 splits into the causes (B04) and the grader mechanism that makes a yearless "
        "bond a miss and never an extra (B05), because that mechanism explains the SHAPE "
        "of every number above it; 1:35 splits into the two company groups (B06) and the "
        "ablations (B07); and the closing on-camera section becomes a limits beat. FIVE "
        "THINGS NOT TO GET WRONG: this week's headline interval does NOT cross zero, so "
        "unlike every week before it the reel IS entitled to say v1 lost — but the AI-25 "
        "interval DOES cross zero, so on that subgroup the sentence is still 'no "
        "difference shown'; A4's oracle start is borrowed from the answer key and is not a "
        "runnable system, and every frame that shows it says so; the three session lengths "
        "are rounded and do not add to 276 exactly, so they are never drawn as an "
        "addition; 400, 329 and 358 are three different populations; and why the years go "
        "missing is the author's reading, while the five cause classes are code."
    ),
}

sheet = {"metadata": META, "beats": beats}

body = [b for b in beats if b["beat_id"] not in ("B00", "B09", "B10", "B11")]
words = {b["beat_id"]: len(b["narration_text"].split()) for b in beats}
lo = min(words[b["beat_id"]] for b in body)
hi = max(words[b["beat_id"]] for b in body)
# 45-72, the band weeks 2-7 settled on. This reel is deliberately written at the BOTTOM of
# that band: the author's script sets a 312-word target, which twelve beats cannot carry,
# so the reel keeps the series structure and spends as few words per beat as the evidence
# allows. See BUILD-LOG.md, "The script's word target".
assert 45 <= lo and hi <= 72, f"body beat word budget 45-72 violated: {lo}-{hi}"
assert len(body) == 8 and len(beats) == 12

# The two typing beats are B00 and B10 and no others (ILLUSTRATE LAW).
typing = [b["beat_id"] for b in beats if b["shot"]["motion"] == "type-on"]
assert typing == ["B00", "B10"], f"typing beats must be exactly B00 and B10, got {typing}"

# Every body beat is a reel-local scene; no body beat borrows the Claude UI.
assert all(b["shot"]["remotion"]["provenance"] == LOCAL for b in body), (
    "ILLUSTRATE LAW: every body beat is a native scene, not a Claude-UI frame"
)

# "worse" is a word this reel IS entitled to, but only about the overall comparison.
# It must never attach to the AI-25 subgroup, whose interval crosses zero.
blob = json.dumps(sheet, ensure_ascii=False)
assert "no difference" in blob, "the AI-25 subgroup's verdict must survive into the sheet"

if "--check" in sys.argv:
    print("[adt-w8] all assertions pass")
    sys.exit(0)

out = HERE / "beat_sheet.json"
out.write_text(json.dumps(sheet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"[adt-w8] wrote {out}  — {len(beats)} beats")
print("[adt-w8] narration words: " + " ".join(f"{k}={v}" for k, v in words.items()))
print(f"[adt-w8] body beats {lo}-{hi}w (band 45-72), total {sum(words.values())}w")
print(f"[adt-w8] derived: run {RUN['rows'][0]['got']}/{RUN['rows'][0]['of']}, "
      f"{RUN['crashes']} crashes, {RUN['minutes']}min in {len(RUN['sessions'])} sessions · "
      f"contract {RUN['rows'][1]['got']}/{RUN['rows'][1]['of']} ({RFU['n']} refused, "
      f"{'+'.join(RFU['ids'])}) · recall v1 {pct(V1['recall'])} < B0 {pct(B0['recall'])} "
      f"< B1 {pct(B1['recall'])}; paired {pts(FL_LOSS['point'])} "
      f"({pts(FL_LOSS['lo'])} to {pts(FL_LOSS['hi'])}) CLEAR OF ZERO = a real loss · "
      f"oracle start {pct(A4['recall'])} ({pts(FL_FIX['point'])}) = the cause is the "
      f"starting ledger · precision {pct(V1['precision'])} vs {pct(B0['precision'])} HOLDS "
      f"· causes {'+'.join(str(r['n']) for r in CA['rows'])} = {CA['total']} · "
      f"AI-25 {pts(G_AI['point'])} ({pts(G_AI['lo'])} to {pts(G_AI['hi'])}) CROSSES ZERO = "
      f"no difference shown · other-75 {pts(G_OTHER['point'])} clear of zero · "
      f"gate {GATE_RECORD['state']}")
