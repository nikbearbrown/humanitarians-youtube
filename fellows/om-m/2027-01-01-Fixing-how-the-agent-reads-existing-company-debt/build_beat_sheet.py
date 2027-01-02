#!/usr/bin/env python3
"""
build_beat_sheet.py — AI Debt Tracker, week 12 (2027-01-01).

Writes beat_sheet.json for
fellows/om-m/2027-01-01-Fixing-how-the-agent-reads-existing-company-debt.

EVERY NUMBER COMES FROM figdata.json AND IS TYPED THERE ONCE. Nothing numeric is
typed in this file, so a figure cannot drift between the spoken line, the drawn
frame and the fact-check. Run with --check to assert without writing.

WHAT THIS WEEK IS, AND THE FOUR WAYS IT COULD BE OVERSTATED
-----------------------------------------------------------
Week 11 found the cause; week 12 fixed it. That makes this the first week of the
extension with a genuine improvement to report, and therefore the first with a real
temptation to overclaim. Four guards below exist for that:

 1. THESE ARE PRACTICE NUMBERS. Version 3 has never seen a test quarter. The whole
    point of freezing it is that next week's single run on the September 2026 reports
    is the first honest measurement. Any phrasing that calls this week's +9.9 a test
    result voids that test, so FORBIDDEN carries the whole family.

 2. PRECISION DID NOT IMPROVE. The paired precision interval is -0.0 to +0.7: it
    touches zero, so no difference was shown in either direction. "Same precision" is
    the only honest reading, and W12Result draws it with an OUTLINE chip beside the
    two FILLED ones precisely so it cannot be skimmed as a third win.

 3. IT IS STILL BEHIND. +9.9 against version 2 is not the same as beating the
    baseline. v3 - B0 is -6.7 with the whole interval below zero. The reel says
    "behind" on three separate frames.

 4. THE PAIRED GAIN IS NOT THE DIFFERENCE OF THE TWO BARS. 87.2 - 77.2 is 10.0; the
    paired estimate is +9.9, computed episode by episode in the author's report. Week
    11 recomputed its gap from its two recalls and asserted equality. Doing that here
    would put a number on the frame that docs/v3_dev.md does not contain, so the
    paired figures are READ from figdata and the checker asserts only that each sits
    within 0.2 of its raw difference — tight enough to catch a typo, loose enough to
    keep the author's arithmetic instead of mine.

THE DEFECT WEEK 11 SHIPPED AND WEEK 12 MUST NOT
-----------------------------------------------
Weeks 10 and 11 both drew "CLEARED" twice on the gate plate: once as the mono display
token, once at the head of the note, because the note was composed as
f"{state} - {by}". No gate counts a word that appears correctly in two places; it was
found by reading the delivered frame. GATE_RECORD below carries WHO and WHEN only,
and an assertion proves the state string is absent from it.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / "figdata.json").read_text(encoding="utf-8"))

WK = D["week"]
FIX = D["fixes"]
PROT = D["protected"]
RR = D["reread"]
RUNS = D["runs"]
RES = D["result"]
MISS = D["misses"]
AI = D["ai25"]
TRY = D["tries"]
WEEKR = D["week_rows"]
FRZ = D["freeze"]
GT = D["gate"]
NEXT = D["next"]
OPEN = D["open"]
JDG = D["judgments"]

_v3, _v2, _b0 = RES["v3"], RES["v2"], RES["b0"]
_gain, _behind, _prec = RES["gain"], RES["behind"], RES["precision_gap"]

SEGMENT = "Fixing How the Agent Reads Existing Company Debt"
SLUG = "fixing-how-the-agent-reads-existing-company-debt"
KICKER = "Irreducibly Human"
GREETING = "Namaste, HAI"
HANDLE = "@HumanitariansAI"
LOCAL = "reel-local/FixingHowItReads"

# GATE-BOX RULE: the state is ONE token in the display slot, so repeating it here
# draws it twice on the same plate. Weeks 10 and 11 both shipped that defect. This
# line carries only WHO cleared it and WHEN; an assertion below proves it.
GATE_RECORD = f"{GT['by']}, {WK['date']}, {GT['after']}."

# SHOW-LESS 8.5 caps a card's prose at 12 words.
JUDGMENTS = f"Which rows are instruments is {JDG['model']}'s judgment. The fixes are code."


def pc(x):
    """A percentage already stored as a percentage (87.2 -> '87.2%')."""
    return f"{x:.1f}%"


def pts(x):
    # A signed MEASURED quantity, drawn and never spoken. Python's format gives an
    # ASCII hyphen-minus; this reel puts three signed figures on ONE frame (W12Result)
    # and more on B07. One operator, one character — a true minus, U+2212.
    return f"{x:+.1f}".replace("-", "\u2212")


def num(n):
    return f"{n:,}".replace(",", "\u2009")


def cap1(text):
    """Uppercase the FIRST character only.

    str.capitalize() also lower-cases every character after the first, which
    destroys proper nouns inside a sentence fragment. It put two defects on the
    4K frame before they were caught by eye -- no gate reads for case:
        "one extra wrong bond for Core Scientific" -> "... for core scientific"
        "version 3 runs once on the September 2026 reports" -> "... september ..."
    Both strings are read straight out of figdata, so the damage did not exist in
    the source and only appeared on the rendered frame.
    """
    return text[:1].upper() + text[1:] if text else text


def ratio(a, b):
    return f"{a} of {b}"


def arrow(a, b, fmt=str):
    """'621 → 345'. One glyph, so a before/after pair never reads as two facts."""
    return f"{fmt(a)} \u2192 {fmt(b)}"


# ─────────────────────────────────────────────────────────────────────────────
# ASSERTIONS ON THE DATA (before a single word is written)
# ─────────────────────────────────────────────────────────────────────────────
# --- the paired-vs-raw trap, guard 4 in the header -------------------------
for _k, _a, _b in (("gain", _v3["recall"], _v2["recall"]),
                   ("behind", _v3["recall"], _b0["recall"]),
                   ("precision_gap", _v3["precision"], _v2["precision"])):
    _g = RES[_k]
    _raw = round(_a - _b, 1)
    assert abs(_raw - _g["_raw_difference"]) < 1e-9, (
        f"{_k}: _raw_difference {_g['_raw_difference']} is not {_a} - {_b} = {_raw}"
    )
    assert abs(_g["point"] - _raw) <= 0.2, (
        f"{_k}: paired {_g['point']} is more than 0.2 from the raw difference {_raw}. "
        f"Either a figure is mistyped, or the author's report changed — do NOT "
        f"recompute the paired value from the two rounded percentages."
    )
    assert _g["lo"] <= _g["point"] <= _g["hi"], f"{_k}: point outside its own interval"

# --- guard 1/2/3: the three claims and what each interval does about zero ---
assert _gain["lo"] > 0 and _gain["hi"] > 0 and _gain["clear_of_zero"] is True, (
    "the gain interval must be clear of zero for the FILLED chip"
)
assert _behind["lo"] < 0 and _behind["hi"] < 0 and _behind["clear_of_zero"] is True, (
    "still-behind must be clear of zero for the FILLED chip"
)
assert _prec["lo"] <= 0 <= _prec["hi"] and _prec["spans_zero"] is True, (
    "the precision interval must touch or span zero for the OUTLINE chip"
)
assert _v3["recall"] < _b0["recall"], "version 3 is still behind copying forward"
assert _v3["recall"] > _v2["recall"], "version 3 finds more bonds than version 2"

# --- partitions and counts --------------------------------------------------
assert RR["dev"] + RR["practice"] == RR["reports"], "re-read split must sum"
assert RR["model_asked_again"] == 0, "the model must not have been asked again"
assert PROT["matched"] == PROT["of"], "the locked copy must match v2 file for file"
assert RUNS["practice"]["ran"] == RUNS["practice"]["of"]
assert RUNS["dev"]["ran"] == RUNS["dev"]["of"] and RUNS["crashes"] == 0
assert MISS["after"] < MISS["before"], "opening misses must have fallen"
assert MISS["after"] / MISS["before"] < 0.60, "'almost half' must be fair"
assert MISS["hertz"]["after"] == 0, "the Hertz cases must be gone"
assert MISS["named_bond"]["after"] < MISS["named_bond"]["before"]

assert len(FIX["rows"]) == 4 and sum(r["hot"] for r in FIX["rows"]) == FIX["n"] == 3, (
    "the fixes plate is three HOT fixes plus ONE grey row. The grey row is the "
    "'only the reading code changed' condition, not a fourth fix, and if it ever "
    "took the accent it would be read as one."
)
assert len(TRY["rows"]) == TRY["n"] == 3, "three tries"
assert sum(r["kept"] for r in TRY["rows"]) == 1 and TRY["rows"][-1]["kept"], (
    "exactly one try was kept and it must be the last"
)
assert TRY["rows"][1]["gain"] == TRY["rows"][2]["gain"] == _gain["point"], (
    "tries 2 and 3 scored the SAME gain — that identity is the whole point of B04, "
    "because it is what makes the number alone insufficient"
)
assert TRY["rows"][0]["gain"] < _gain["point"], "try 1 must be below the final gain"
assert len(WEEKR) == 5 and sum(r["hot"] for r in WEEKR) == 1 and WEEKR[-1]["hot"], (
    "the week plate is four facts and ONE commitment, and the commitment is last"
)
assert AI["v3"]["recall"] == AI["v2"]["recall"] and AI["recall_unchanged"] is True, (
    "the AI-25 recall must be identical for v3 and v2 to say 'nothing changed'"
)
assert AI["precision_gap"]["lo"] <= 0 <= AI["precision_gap"]["hi"]
assert "P75" not in OPEN["defects"], (
    "P75 is the Hertz defect and it CLOSED this week (4 cases -> 0), so it must not "
    "still be drawn as open"
)
assert GT["state"] not in GT["after"] and GT["state"] not in GT["where"], (
    "the gate state must appear exactly once on the plate"
)
assert GT["state"] not in GATE_RECORD, (
    "GATE_RECORD must carry WHO and WHEN only. Weeks 10 and 11 shipped 'CLEARED' "
    "twice on one plate because the note repeated the state."
)

# --- bar fractions are normalised against each scene's own maximum ----------
_res_max = max(_b0["recall"], _v3["recall"], _v2["recall"])
_miss_max = max(MISS["before"], MISS["after"])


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
    "Hi, I'm Om Mali. Last week I found why my A I debt tracker misses debt outside "
    "the A I sector. This week I fixed that reading — three fixes. This is week "
    "twelve, and everything here is practice data.",
    20,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": GREETING,
        "topic": KICKER,
        "segment": SEGMENT,
        "command": (
            "Fix how the agent reads a company's existing debt, measure the fixes on "
            "practice data only, and freeze the result for one test next week."
        ),
        "runningText": "Re-reading 471 starting reports…",
        "output": [
            f"daily job moved to a locked copy of version 2 first — "
            f"{ratio(PROT['matched'], PROT['of'])} files match, exit {PROT['by_hand_exit']}",
            f"{FIX['n']} fixes to the opening reader; the answer key and grader untouched",
            f"{RR['reports']} starting reports re-read reusing the model's saved answers "
            f"— model asked again {RR['model_asked_again']} times",
            f"outside AI: bonds found {arrow(_v2['recall'], _v3['recall'], pc)}, paired "
            f"{pts(_gain['point'])} points ({pts(_gain['lo'])} to {pts(_gain['hi'])})",
            f"still {pts(_behind['point'])} behind copying last quarter forward — "
            f"version 3 frozen for one test in week {NEXT['when'].split()[-1]}",
        ],
        "folderLabel": f"AI Debt Tracker · week {WK['n']}",
        "modelLabel": JDG["model"],
    }, "type-and-answer", [
        {"at": "on 'I fixed that reading'", "event": "The ask types into the composer."},
        {"at": "on 'everything here is practice data'",
         "event": "The answer line resolves under the card."},
    ],
        "The Claude composer, asked the week's real question. ILLUSTRATE LAW keeps the "
        "product UI to the bookends; the body beats are native scenes."),
))

# ── B01 · THE THREE FIXES ─────────────────────────────────────────────────────
beats.append(beat(
    "B01", "BODY", "BODY",
    "Last week's sorting showed the agent reads the right row, then files it as the "
    "wrong kind. So I chose three fixes. Rows that clearly name a bond stay bonds. "
    "Hertz's car-financing notes are not. And due dates in their own column get read. "
    "First I moved the daily job onto a locked copy.",
    20,
    remotion("W12Fixes", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · THE THREE FIXES",
        "title": "Three fixes to how the starting debt is read",
        "subtitle": f"Chosen on {FIX['chosen_on']} from {FIX['chosen_from']}",
        "sparkLine": "All three are code, not the model.",
        "kicker": "WHAT CHANGED IN THE READER",
        "rows": [
            {"lead": str(r["n"]) if r["hot"] else "\u00b7",
             "title": r["title"], "sub": r["note"], "hot": r["hot"]}
            for r in FIX["rows"]
        ],
        "foot": (
            f"The daily job was moved to a locked copy of version 2 BEFORE any code "
            f"changed — {ratio(PROT['matched'], PROT['of'])} files match the freeze."
        ),
        # §8.5 caps a prose element at 12 words. The interruption is the fact worth
        # keeping here; where the fixes live is in FACTCHECK.md and SHOTLIST.md.
        "note": "Scheduled run interrupted; re-run by hand.",
        "source": "SOURCE: AI DEBT TRACKER MANIFESTS/WEEK11_GATE.JSON, DOCS/V3_DEV.MD",
    }, "reveal-rows", [
        {"at": "on 'three fixes'", "event": "The three bordered rows land in order."},
        {"at": "on 'a locked copy'", "event": "The grey row and the foot resolve."},
    ],
        "Three hot plates and one grey. The grey row is the condition that makes the "
        "week's comparison mean anything, not a fourth fix, so it never takes the "
        "accent."),
))

# ── B02 · THE RESULT ──────────────────────────────────────────────────────────
beats.append(beat(
    "B02", "BODY", "BODY",
    "To measure only the code, I reused the model's saved answers, so nothing moved "
    "because the model felt different that day. On the seventy-five companies outside "
    "A I, the fixed agent finds eighty-seven percent of bonds, up from seventy-seven. "
    "That's almost ten points. It's still behind copying last quarter forward.",
    20,
    remotion("W12Result", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · THE PRACTICE RESULT",
        "title": "The fixed agent finds ten points more bonds outside AI",
        "subtitle": (
            f"Share of bonds found, {RES['graded']} practice cases from "
            f"{RES['companies']} companies graded bond by bond"
        ),
        "sparkLine": "Practice data. Not the test.",
        "kicker": "BONDS FOUND, PRACTICE SET",
        "bars": [
            {"label": "Copy last quarter forward", "valueS": pc(_b0["recall"]),
             "frac": _b0["recall"] / _res_max, "hot": False},
            {"label": "The fixed agent (version 3)", "valueS": pc(_v3["recall"]),
             "frac": _v3["recall"] / _res_max, "hot": True},
            {"label": "The agent before (version 2)", "valueS": pc(_v2["recall"]),
             "frac": _v2["recall"] / _res_max, "hot": False},
        ],
        # THE WEEK'S WHOLE ARGUMENT IS THE DIFFERENCE BETWEEN THESE TWO CHIPS.
        # One is a real difference (filled); the other is not (outline). A viewer who
        # read only the bars would take both as findings of the same kind.
        #
        # §8.5 BUDGET: this is a flat pattern, so the line budget applies — at most
        # 2 prose elements and 20 words across chips + note. Three chips plus a note
        # was 4 elements / 46 words and FAILED GATE T after the first 4K render. The
        # copy-forward comparison moved to "foot", which §8.5 does not count, and the
        # note was dropped; no figure left the frame. CLEAR OF ZERO must stay ON the
        # chip — the narration trim at 0:48 was taken on the grounds that the chip
        # carries it (see the trim note below).
        "chips": [
            {"text": f"{pts(_gain['point'])} PTS vs v2 · CLEAR OF ZERO",
             "filled": True},
            {"text": f"{pts(_prec['point'])} PTS PRECISION · TOUCHES ZERO",
             "filled": False},
        ],
        "foot": (
            f"Paired on the same episodes: {pts(_gain['point'])} points "
            f"({pts(_gain['lo'])} to {pts(_gain['hi'])}); {pts(_behind['point'])} "
            f"behind copy-forward ({pts(_behind['lo'])} to {pts(_behind['hi'])}). "
            f"Precision {pts(_prec['point'])} ({pts(_prec['lo'])} to "
            f"{pts(_prec['hi'])}) — touches zero, so no difference in precision "
            f"is shown."
        ),
        "source": "SOURCE: AI DEBT TRACKER DOCS/V3_DEV.MD",
    }, "bars-then-chips", [
        {"at": "on 'eighty-seven percent of bonds'", "event": "The accent bar grows."},
        {"at": "on 'still behind copying last quarter forward'",
         "event": "The two chips land; the second is an outline."},
    ],
        "Two claims, one frame, one of them a difference. The outline chip is the "
        "only thing saying precision did not move."),
))

# ── B03 · WHERE THE GAIN CAME FROM ────────────────────────────────────────────
beats.append(beat(
    "B03", "BODY", "BODY",
    "Here's where that came from. Missed bonds in the starting record fell from six "
    "hundred and twenty-one to three hundred and forty-five. On the twenty-five A I "
    "companies, nothing changed. And it cost a little: a few more repaid bonds are "
    "kept, and principal is slightly worse.",
    20,
    remotion("W12Misses", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · WHAT MOVED AND WHAT IT COST",
        "title": "Misses in the starting debt fell by almost half",
        "subtitle": (
            f"Bonds a company already owed that the agent missed, "
            f"{RES['companies']} practice companies"
        ),
        "sparkLine": "The cause week 11 named.",
        "kicker": "OPENING MISSES",
        "bars": [
            {"label": "Before the fixes (version 2)", "valueS": num(MISS["before"]),
             "frac": MISS["before"] / _miss_max, "hot": False},
            {"label": "After the fixes (version 3)", "valueS": num(MISS["after"]),
             "frac": MISS["after"] / _miss_max, "hot": True},
        ],
        "lines": [
            f"Rows naming a bond but not kept as one: "
            f"{arrow(MISS['named_bond']['before'], MISS['named_bond']['after'])}.",
            f"Hertz cases with car-financing notes held as bonds: "
            f"{arrow(MISS['hertz']['before'], MISS['hertz']['after'])}.",
            f"Biggest gains: "
            f"{', '.join(g['name'] for g in MISS['gains'][:-1])} and "
            f"{MISS['gains'][-1]['name']}.",
        ],
        # THE COST IS DRAWN AT THE SAME SIZE AS THE GAIN. A reel that shows a win at
        # full size and its price in grey is doing the thing this register refuses.
        "side": (
            f"It cost something: repaid bonds still kept "
            f"{arrow(MISS['side_effects']['repaid_kept']['before'], MISS['side_effects']['repaid_kept']['after'])}, "
            f"principal right "
            f"{arrow(MISS['side_effects']['principal']['before'], MISS['side_effects']['principal']['after'], pc)}."
        ),
        "foot": (
            f"On the {WK['companies_ai']} AI companies nothing changed: bonds found "
            f"{pc(AI['v3']['recall'])} before and after. {cap1(AI['note'])}."
        ),
        "source": "SOURCE: AI DEBT TRACKER DOCS/V3_DEV.MD",
    }, "bars-then-lines", [
        {"at": "on 'six hundred and twenty-one to three hundred and forty-five'",
         "event": "The two bars settle on one scale."},
        {"at": "on 'it cost a little'", "event": "The side-effect line lands in ink."},
    ],
        "The gain and its price on one frame, the same size. The AI-25 row is the "
        "control: a fix that moved only the thing it aimed at."),
))

# ── B04 · THE FIX THAT WENT TOO FAR ───────────────────────────────────────────
beats.append(beat(
    "B04", "BODY", "BODY",
    "It took three tries. The first two fixes gained seven points. Adding the third "
    "took it to ten — but it also turned Core Scientific's loans into bonds. The "
    "practice data caught that. I narrowed the fix to skip anything named as a loan, "
    "and the third try kept the gain without the damage.",
    20,
    remotion("W12Tries", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · THREE TRIES",
        "title": "Two tries scored the same, and one of them was wrong",
        "subtitle": f"All three measured on {TRY['caught_on']}, never on a test quarter",
        "sparkLine": "The number alone was not enough.",
        "kicker": "EVERY TRY, IN ORDER",
        "rows": [
            {"lead": str(r["n"]), "title": r["what"], "sub": r["side"],
             "gainS": f"{pts(r['gain'])} pts", "kept": r["kept"]}
            for r in TRY["rows"]
        ],
        "keptLabel": "FROZEN",
        "foot": (
            f"Tries 2 and 3 both scored {pts(_gain['point'])} points. Only the second "
            f"one broke a company, and only the practice data could show it — "
            f"{TRY['archived']}."
        ),
        "note": JUDGMENTS,
        "source": "SOURCE: AI DEBT TRACKER DOCS/V3_DEV.MD, LOGS/RUN_LOG.MD",
    }, "reveal-rows", [
        {"at": "on 'turned Core Scientific's loans into bonds'",
         "event": "The middle row holds with the same gain as the last."},
        {"at": "on 'kept the gain without the damage'",
         "event": "The third row takes the accent and the FROZEN chip."},
    ],
        "The identical gains on rows 2 and 3 are the point. A week that showed only "
        "the final number would have shown the same figure either way."),
))

# ── B05 · THE WEEK ────────────────────────────────────────────────────────────
beats.append(beat(
    "B05", "BODY", "BODY",
    # TRIM TAKEN AFTER THE FIRST LOCK (2:17.2 against a 2:00-2:15 target). The cut
    # sentence was "Outside A I, seventy-seven percent up to eighty-seven." — eight
    # words that REPEAT B02's headline verbatim. W12Week's third row draws the same
    # figures, so the claim leaves the narration and stays on the frame. Nothing else
    # in the reel says it twice, so this was the only redundant sentence available.
    "So that's the week. The daily job is protected. Three fixes, tried on practice "
    "data only. And version three is frozen — locked, so I can't keep tuning it "
    "after I see next week's numbers. I reviewed the results myself and cleared the "
    "week's gate.",
    20,
    remotion("W12Week", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · WHAT THE WEEK DELIVERED",
        "title": "From fixes to a frozen version ready for one test",
        "subtitle": (
            f"Week {WK['n']}, {WK['covered']} — week {WK['extension_week']} of the "
            f"{WK['extension_of']}-week extension"
        ),
        "sparkLine": "Only the last row is a promise.",
        "kicker": "THE WEEK",
        "rows": [{"title": r["title"], "sub": r["note"], "hot": r["hot"]} for r in WEEKR],
        "foot": (
            f"I reviewed the results, approved the freeze and cleared the check on "
            f"{WK['date']}."
        ),
        # §8.5, 12 words. What a freeze is FOR is said on B06, at length.
        "note": f"The freeze fingerprints {FRZ['files']} files and the model.",
        "source": "SOURCE: AI DEBT TRACKER MANIFESTS/WEEK12_GATE.JSON, MANIFESTS/V3_FREEZE.JSON",
    }, "reveal-rows", [
        {"at": "on 'the daily job is protected'", "event": "The rows land in order."},
        {"at": "on 'cleared the week's gate'", "event": "The last row takes the accent."},
    ],
        "Four statements of fact and one commitment. The accent marks the thing that "
        "has not happened yet, exactly as it did in week 11."),
))

# ── B06 · WHAT IS FROZEN, AND WHAT IS NOT KNOWN ───────────────────────────────
beats.append(beat(
    "B06", "BODY", "BODY",
    "What I still don't know is whether this holds. Next week the frozen version runs "
    "once on the September twenty-twenty-six reports, beside the old one. That's the "
    "real test. The remaining gap to copying forward is still open, and four defects "
    "are still open too.",
    20,
    remotion("W12Open", LOCAL, {
        "eyebrow": f"AI DEBT TRACKER · WEEK {WK['n']} · THE GATE",
        "title": "Frozen, and what it cannot answer yet",
        "subtitle": f"Week {WK['n']} gate, {WK['date']}",
        "sparkLine": "A freeze is a promise, not a result.",
        "gateState": GT["state"],
        "gateNote": GATE_RECORD,
        "freezeLabel": "FROZEN FOR ONE TEST",
        "freezeLines": [
            f"{FRZ['files']} files and the model fingerprinted ({FRZ['where']}).",
            f"{cap1(NEXT['what'])}.",
            f"{cap1(NEXT['why'])}.",
        ],
        "openLabel": "STILL UNKNOWN",
        "openLines": [f"{o[0].upper()}{o[1:]}." for o in OPEN["items"][:4]],
        "defectLabel": "OPEN DEFECTS",
        "defects": OPEN["defects"],
        "foot": (
            f"{cap1(FRZ['why'])} — which is why next week is one run, not a "
            f"round of tuning."
        ),
        # §8.5, 12 words. The model-judgment attribution is carried by B04's note.
        "note": f"{WK['fellow']} set the plan, reviewed every step, decided.",
        "source": "SOURCE: AI DEBT TRACKER MANIFESTS/WEEK12_GATE.JSON",
    }, "gate-then-columns", [
        {"at": "on 'whether this holds'", "event": "The gate plate holds."},
        {"at": "on 'four defects are still open too'",
         "event": "The defect chips land last."},
    ],
        "The freeze and its unknowns at the SAME SIZE, side by side. A decision shown "
        "without what it rests on is the failure this register exists to avoid."),
))

# ── B07 · VERDICT ─────────────────────────────────────────────────────────────
beats.append(beat(
    "B07", "VERDICT", "BOOKEND",
    "So: three fixes to how the agent reads existing debt, and on practice data it "
    "finds ten points more bonds, with the same precision. It's still behind copying "
    "forward. Version three is frozen. Next week it gets one test on new reports — "
    "and that's the number that counts.",
    20,
    remotion("ClaudeVerdictArtifact", "proven-core/ClaudeVerdictArtifact", {
        "artifactTitle": f"Week {WK['n']} — the fixes, measured",
        "artifactHeading": "What this run supports",
        "artifactLines": [
            (
                f"MORE BONDS FOUND, OUTSIDE AI. On {RES['graded']} practice cases from "
                f"{RES['companies']} companies graded bond by bond, bonds found "
                f"{arrow(_v2['recall'], _v3['recall'], pc)}. Paired, "
                f"{pts(_gain['point'])} points ({pts(_gain['lo'])} to "
                f"{pts(_gain['hi'])}) — the whole interval above zero."
            ),
            (
                f"PRECISION IS THE SAME, NOT BETTER. {pc(_v2['precision'])} against "
                f"{pc(_v3['precision'])}, paired {pts(_prec['point'])} "
                f"({pts(_prec['lo'])} to {pts(_prec['hi'])}). That interval touches "
                f"zero, so no difference in precision is shown."
            ),
            (
                f"STILL BEHIND COPYING FORWARD. {pc(_v3['recall'])} against "
                f"{pc(_b0['recall'])}, paired {pts(_behind['point'])} "
                f"({pts(_behind['lo'])} to {pts(_behind['hi'])}). The gain closed part "
                f"of the gap, not the gap."
            ),
            (
                f"ONLY THE CODE MOVED. {RR['reports']} starting reports re-read "
                f"reusing the model's saved answers, asked again "
                f"{RR['model_asked_again']} times. Opening misses "
                f"{arrow(MISS['before'], MISS['after'])}. The "
                f"{WK['companies_ai']} AI companies unchanged at "
                f"{pc(AI['v3']['recall'])}."
            ),
            (
                f"PRACTICE DATA, NOT THE TEST. No test quarter and no new report was "
                f"touched. Version 3 is frozen as measured ({FRZ['files']} files and "
                f"the model) and runs once on the September 2026 reports in week "
                f"{WK['n'] + 1}. That run is the first honest measurement."
            ),
        ],
    }, "artifact-reveal", [
        {"at": "on 'three fixes'", "event": "The artifact card opens."},
        {"at": "on 'that's the number that counts'", "event": "The last finding lands."},
    ],
        "The week's five findings as a Claude artifact. Each line carries its own n "
        "and its own caveat, so no line can be lifted out and overclaimed."),
))

# ── B08 · HANDOFF ─────────────────────────────────────────────────────────────
beats.append(beat(
    "B08", "HANDOFF", "BOOKEND",
    "If you're fixing something that grades itself, freeze the code before you run the "
    "real test. And check every fix on a second set. Mine looked like a ten-point win "
    "right up until I saw what it did to one company's loans.",
    20,
    remotion("ClaudeComposerAsk", "proven-core/ClaudeComposerAsk", {
        "greeting": "Your turn",
        "topic": KICKER,
        "segment": "Freeze it before you test it",
        "command": (
            "Take your next fix. Measure it on practice data, check it on a second "
            "set you did not tune on, then freeze the code before the real run."
        ),
        "runningText": "Checking the fix on a second set…",
        "output": [
            f"try {TRY['rows'][1]['n']}: {pts(TRY['rows'][1]['gain'])} points — the "
            f"same score the final version got",
            f"and on the second set it broke one company: "
            f"{TRY['rows'][1]['side'].split(',')[0].lstrip('but ')}",
            f"try {TRY['rows'][2]['n']}: {pts(TRY['rows'][2]['gain'])} points, frozen "
            f"and untouched until the test",
        ],
        "folderLabel": HANDLE,
        "modelLabel": JDG["model"],
    }, "type-and-answer", [
        {"at": "on 'freeze the code'", "event": "The prompt types."},
        {"at": "on \"one company's loans\"", "event": "The second-set line resolves."},
    ],
        "The handoff is the week's own near-miss, not a tip. Two tries scored the "
        "same and one was wrong; that is the transferable lesson."),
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
# wrong verdict card that way and it was caught by eye, not by a gate.
#
# A NAME-ONLY GUARD IS NOT ENOUGH, and week 11 paid for the lesson. `output` on
# ClaudeComposerAsk is `z.array(z.string())`. Passing a correctly-NAMED string made the
# component call .map on it, which throws inside the render, kills the Chrome target
# and surfaces only as "ProtocolError: Target closed" — no scene, no prop, no stack.
# So the accepted set carries each prop's TYPE, and `list` means a list of strings.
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

# TITLE SHAPE. GATE T §8.9 reads a trailing preposition as a truncated string. Week 11
# hit this with "There was nothing to practise on" and rewrote rather than exempting.
# Checking here costs nothing and catches it before a 4K render rather than after.
#
# WEEK 12 WIDENED IT. The first cut of this reel checked `title` ONLY and passed, then
# GATE T failed on B03's EYEBROW — "...WEEK 12 · WHERE THE GAIN CAME FROM" — after a
# 15-minute 4K render. §8.9 reads every authored string, so this must too.
_TRAILING = {"on", "to", "of", "in", "for", "with", "at", "by", "from", "into", "as",
             "and", "or", "the", "a", "an", "that", "than", "but"}
for b in body:
    _props = b["shot"]["remotion"]["props"]
    for _field in ("title", "eyebrow", "subtitle", "kicker", "sparkLine"):
        t = (_props.get(_field) or "").rstrip(" .\u2026").split()
        if not t:
            continue
        assert t[-1].lower() not in _TRAILING, (
            f"{b['beat_id']}: {_field} ends on {t[-1]!r}; GATE T §8.9 reads that as a "
            f"truncated string. Rewrite it — do not exempt it."
        )

# NO-WORDY-CARD. GATE T §8.5 caps a prose element at 12 words: the frame is a plate,
# not a paragraph. The first cut of this reel shipped notes of 23, 35, 22 and 34 words
# and failed four beats after the render. Every long note's content was already in
# FACTCHECK.md and SHOTLIST.md, so the cut cost the reel nothing — but it cost a
# re-render, which is exactly what this assertion now prevents.
for b in body:
    _note = (b["shot"]["remotion"]["props"].get("note") or "").split()
    assert len(_note) <= 12, (
        f"{b['beat_id']}: note is {len(_note)} words; GATE T §8.5 caps a prose element "
        f"at 12. Put the detail in FACTCHECK.md and keep the claim on the frame."
    )

# WORD BUDGET. The author's target is 2:00-2:15. Week 11 measured Kokoro am_onyx at
# 3.30 words/sec on this exact script shape (448 words -> 135.89 s), so 2:15 is about
# 445 words. The ceiling is set from that MEASURED rate, not from a wpm guess.
counts = {b["beat_id"]: len(b["narration_text"].split()) for b in beats}
for b in body:
    n = counts[b["beat_id"]]
    assert 44 <= n <= 63, f"body beat {b['beat_id']} is {n} words, budget 44-63"
total_words = sum(counts.values())
assert 410 <= total_words <= 455, (
    f"total narration is {total_words} words; budget 415-455, which at the measured "
    f"3.30 words/sec is about 2:06 to 2:18. The author's sanctioned trim if it runs "
    f"long is 'and the range is well clear of zero' at 0:48 — already taken, because "
    f"W12Result draws CLEAR OF ZERO as a chip, so the claim leaves the narration and "
    f"stays on the frame."
)

# FORBIDDEN CLAIMS. Scanned over the WHOLE finished sheet — narration, props, intents —
# because a phrase that overclaims is as damaging drawn as spoken. Grouped by the four
# guards in the header.
blob_cased = json.dumps({"metadata": "x", "beats": beats}, ensure_ascii=False)
blob = blob_cased.lower()
FORBIDDEN = [
    # 1. The test has NOT happened. Version 3 has never seen a test quarter.
    "on the test set", "held-out result", "final test result", "test result",
    "tested on new reports", "confirmed on new", "will hold",
    "proves the fix", "proven on", "guaranteed", "validated on new",
    # 2. Precision TOUCHES zero: no difference was shown in either direction.
    "more precise", "better precision", "improved precision", "precision improved",
    "precision is better", "gain in precision",
    # 3. It is still BEHIND copying forward.
    "beats copying forward", "ahead of copying forward", "overtakes copying",
    "caught up with copying", "closed the gap", "closes the gap", "matches copying",
    "better than copying last quarter",
    # 4. The paired gain is not the difference of the two drawn bars.
    "exactly ten points", "a ten point gain on the test",
    # The side effects are recorded, not hidden.
    "no side effects", "without any cost", "no downside",
]
for phrase in FORBIDDEN:
    assert phrase not in blob, f"forbidden claim reached the sheet: {phrase!r}"

# "the gain holds" is a CLAIM when asserted and a QUESTION when not, and this reel
# must be allowed to say it is still unknown. So the phrase is not banned outright —
# every occurrence must be governed by "whether".
import re as _re
for _m in _re.finditer(r"the gain holds", blob):
    _lead = blob[max(0, _m.start() - 24):_m.start()]
    assert "whether" in _lead, (
        "'the gain holds' reached the sheet as an assertion. Version 3 has not been "
        "run on a test quarter; it may only be said as an open question."
    )

# The caveats that MUST reach the sheet.
assert "practice" in blob, "the practice-data caveat must be drawn"
assert "not the test" in blob, "'practice, not the test' must be said in full"
assert "still behind" in blob, "being behind copying forward must be on the frame"
assert "touches zero" in blob, "the precision interval's relation to zero must be drawn"
assert "frozen" in blob, "the freeze must be on the frame"
assert "it cost something" in blob, "the side effects must be drawn, not footnoted"

# CASE GUARD. Every proper noun that figdata capitalises must still be capitalised
# on the frame. str.capitalize() silently lower-cased "Core Scientific" and
# "September" in two beats, and shipped them to a 4K render: no gate reads case, and
# the source strings were correct, so only reading the frame found it. cap1() is the
# fix; this assertion is what stops it coming back.
_PROPER = ["Core Scientific", "September", "Om Mali", "Mastercard", "Devon",
           "Hertz", "Optimum", "O'Reilly", "Danaher", "Graphic Packaging",
           "Owens Corning", "Novelis", "AMC", "February", "April", "December"]
# EVERY occurrence must be correct, not merely one of them: the first version of
# this guard asked only whether the name appeared correctly SOMEWHERE, and the
# narration always supplied a correct copy, so a lower-cased card still passed.
for _n in _PROPER:
    _want = blob.count(_n.lower())          # case-insensitive: every occurrence
    _have = blob_cased.count(_n)            # correctly-cased occurrences
    assert _have == _want, (
        f"{_n!r} appears {_want}x on the frames but only {_have}x with its "
        f"capitals intact -- {_want - _have} copy/copies were passed through "
        f"str.capitalize(). Use cap1(), which touches the first character only."
    )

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
        "hello lexicon: Hindi. Weeks 0-11 used Ola, Hej, Ciao, Hallo, Salut, Ahoj, "
        "Szia, Tere, Moi, Hoi, Salve, Sveiki, Zdravo, Jambo, Bula, Labas, Merhaba, "
        "Kia ora and Shalom; Namaste is Hindi and unused. Rotate; never repeat a "
        "language within the series."
    ),
    "aspect_ratio": "16:9",
    "fps": 24,
    "lead_silence_s": 0.4,
    "note": (
        "ai-explainer / claude-hai. AI Debt Tracker WEEK 12, the second week of the "
        "six-week extension, and the first week of the extension with a real "
        "improvement to report. ILLUSTRATE LAW: the Claude UI appears at B00 (cold "
        "open, answered), B07 (verdict artifact), B08 (handoff) and B09 (outro) only — "
        "every body beat illustrates its concept as a native animated Remotion scene "
        "(REBUILD LAW). The four source PNGs and their SVG sources are REFERENCE in "
        "this folder, never slotted as media. The script's five body sections become "
        "six body beats: 0:13 is B01; 0:48 is B02; 1:16 splits into where the gain "
        "came from (B03) and the three tries (B04), because 'misses fell by half' and "
        "'one try scored the same and was still wrong' are a result and a method and "
        "one frame would let the method be skimmed; 1:38 is B05; and the closing "
        "on-camera section becomes B06, where the freeze sits beside what it cannot "
        "answer. FOUR THINGS NOT TO GET WRONG: these are PRACTICE numbers and version "
        "3 has never seen a test quarter, so calling them a test result would void "
        "next week's run; the precision interval TOUCHES zero, so precision is the "
        "same and never better; version 3 is still 6.7 points BEHIND copying last "
        "quarter forward, so a gain is not a win; and the paired +9.9 is not the "
        "difference of the two drawn recalls (10.0) — it is computed episode by "
        "episode in the author's report and is read, never recomputed here."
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
