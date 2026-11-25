# PROMPTS — runway-risk-scorer-week-4

Beat-prefixed prompts for open slots.

**No open slots.** All 9 beats are filled by reel-local Remotion
compositions rendered via `runtime/scripts/remotion_scenes.py`; none require a
generated still, an AI video beat, or a pantry asset. Nothing was sourced from
Higgsfield or Smithsonian. Recorded below is the pattern + prop contract each
beat was rendered from, so a re-render is reproducible.

## B00 — ClaudeComposerAsk (cold open)

```json
{
  "topic": "RUNWAY-RISK SCORER · WEEK 4 · RIGOR & AUDIT",
  "segment": "The Week I Tried to Break My Own Tool",
  "greeting": "Hello Amruta",
  "command": "python scripts/test_break.py",
  "runningText": "deliberately feeding bad data — does it fail safely?",
  "output": [
    "Week 4: make the tool trustworthy, not just working",
    "Added: 2 time-aware metrics (activity + velocity)",
    "Proved: pre-registered predictions + break tests",
    "Result: tests caught a real crash bug — now fixed"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Hello Amruta. Last week I built a runway-risk scorer that refuses to give a verdict. This week I did something that sounds backwards: I spent most of my time trying to break it. On purpose. Feeding it garbage, predicting its answers before running it. Because 'it runs on my machine' is not the same as 'I can trust it.' This is week four: rigor.

## B01 — ClaudeComposerAsk (problem)

```json
{
  "topic": "THE PROBLEM · GRADING YOURSELF",
  "segment": "Why 'it looks right' is a trap",
  "greeting": "The trap",
  "command": "# run tool -> see output -> 'looks right' -> ship",
  "runningText": "you shaped 'correct' to match whatever came out",
  "output": [
    "Trap: judging the answer AFTER you've seen it",
    "You can't catch a bug by grading against itself",
    "Confidence ≠ evidence",
    "Fix: commit predictions BEFORE running"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Here's the problem with testing your own tool. You run it, you see the output, and your brain quietly says 'yeah, that looks about right.' But you just graded the answer against itself. You can't catch a bug that way, because you decided what 'correct' meant after you already saw the result. Confidence is not evidence. So this week was about building evidence I couldn't fake.

## B02 — ClaudeComposerAsk (ask)

```json
{
  "topic": "THE ASK · TWO TIME-AWARE METRICS",
  "segment": "Momentum, not just a snapshot",
  "greeting": "The add",
  "command": "claude \"add trailing-window activity + signal-velocity delta. still emit numbers, never a verdict.\"",
  "runningText": "recent window vs prior window — is it picking up or going quiet?",
  "output": [
    "trailing-window: signals in last 365d vs prior 365d",
    "signal-velocity delta: recent minus prior",
    "positive = picking up  ·  zero/negative = going quiet",
    "still mechanical — the human judges what it means"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ First, two new metrics — because a single snapshot doesn't show momentum. A trailing-window count: how much has happened lately versus before. And a signal-velocity delta: is the company speeding up or going quiet? Quiet is often the first warning sign, before a layoff or a missed raise. And the rule holds: these still emit numbers. Whether a quiet company is in trouble stays the human's call.

## B03 — ClaudeCodeBeat (code)

```json
{
  "title": "PRE_REGISTRATION.md — committed BEFORE the run",
  "code": "# Pre-registration — predictions written before running (P8)\n\n| company      | predicted velocity | reasoning                    |\n|--------------|--------------------|------------------------------|\n| harbor-ai    | positive           | has a 2026 layoff signal     |\n| lumen-labs   | 0 (quiet)          | newest signal is 2022        |\n| vela-systems | positive           | Series C + launch in 2026    |\n| orphan-co    | 0                  | only signal is unvalidated   |\n\n# What would FALSIFY the metric:\n#  - a company with only old signals showing as 'active'\n#  - any bad input causing a crash instead of UNKNOWN\n#  - the tool ever emitting a verdict instead of a number\n\n# commit this file, THEN run. results can't be reshaped after."
}
```
_narration (am_onyx):_ This is the pre-registration note. Before running anything, I wrote down what each company should show and committed it to git with a timestamp. Lumen-labs: predicted quiet, its newest signal is from 2022. Vela-systems: predicted active, it raised this year. Now the run is an honest test. If lumen came back active, I'd know the logic was broken — and I couldn't explain it away, because the prediction was already on record.

## B04 — ClaudeCodeBeat (output)

```json
{
  "title": "python scripts/test_break.py — the tests caught a real bug",
  "code": "BREAK TESTS — runway-risk-scorer\n====================================================\n  PASS  broken money string -> total UNKNOWN\n  PASS  future date -> no crash\n  PASS  empty company -> total UNKNOWN\n  PASS  empty company -> freshness UNKNOWN\n  PASS  missing source_url -> dropped as malformed\n  PASS  unvalidated signal -> dropped (P2)\n  PASS  malformed date -> scoring does not crash  # <- was FAIL\n----------------------------------------------------\nPASSED 7   FAILED 0\n\n# the malformed-date test CRASHED the scorer on first run.\n# fix: safe_date() returns None instead of throwing.\n# a tool that only works on perfect data is dangerous."
}
```
_narration (am_onyx):_ Then the break tests. Seven of them, each feeding the tool something broken: a garbage money string, a date in the year 2099, an empty company, a missing source link. Every one should fail safely — report unknown, or drop the signal, never crash. I ran them, and one failed. A malformed date crashed the scorer. A real bug, sitting in code I thought was fine. I fixed it, and now it's seven out of seven.

## B05 — ClaudeCodeBeat (change)

```json
{
  "title": "the fix + the audit — fail safely, flag stale data",
  "code": "def safe_date(value):\n    \"\"\"Parse an ISO date; return None on anything malformed.\"\"\"\n    if not value:\n        return None\n    try:\n        return datetime.fromisoformat(value).date()\n    except (ValueError, TypeError):\n        return None      # <- no crash. bad date just drops out.\n\n# audit_freshness.py output on the sample set:\n#   Stale (older than 365d): 5 signals flagged\n#   Unvalidated (excluded):  1\n#   Hard problems:           0\n# the audit reports facts. the human decides if data is fit to use."
}
```
_narration (am_onyx):_ Here's the actual fix. The old code parsed dates directly, so one bad string took the whole run down. The new version routes every date through a safe parser that returns nothing on garbage instead of throwing. And a separate audit now scans every signal for dead links, future dates, and stale data — so the human at the gate knows which numbers to trust. On my sample set it flagged five signals over a year old. Failing safely is a feature, not an accident.

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "The Week I Tried to Break My Own Tool",
  "artifactHeading": "Rigor is a set of moves, not a vibe",
  "artifactLines": [
    "Pre-register: write predictions before running, so you can't fool yourself.",
    "Attack your own tool: bad input must fail safely, not crash.",
    "Let the tests find the bug — mine caught a real crash I'd have shipped.",
    "Earn the status: RUNNABLE-SAMPLE because the evidence says so, not because I said so."
  ]
}
```
_narration (am_onyx):_ So what did week four actually teach? That rigor isn't a vibe — it's a set of moves. Predict before you run, so you can't fool yourself. Attack your own tool, so real data can't surprise you. And earn the status label with evidence, not confidence. The recipe is now runnable-sample: not because I decided it was ready, but because the tests, the audit, and the logged run say so.

## BHTF — ClaudeComposerAsk (handoff)

```json
{
  "topic": "YOUR TURN",
  "segment": "Predict, then try to break it",
  "greeting": "Your turn.",
  "command": "# before your next run: write down what you expect",
  "runningText": "then feed it the worst input you can invent",
  "output": [
    "1. Write your prediction BEFORE running (commit it)",
    "2. Feed it broken input — empty, malformed, impossible",
    "3. A crash = a real bug you'd have shipped",
    "4. A wrong prediction = something you couldn't have seen"
  ],
  "folderLabel": "@HumanitariansAI"
}
```
_narration (am_onyx):_ Your turn. Take any tool you've built and trust. Before you run it next time, write down what you expect it to output. Then try to break it — feed it the messiest, most broken input you can think of. If it crashes, you just found something real. If your prediction was wrong, you learned something you couldn't have seen otherwise. Testing isn't proving you're right. It's giving yourself a way to be wrong.

## BOUT — ClaudeTitleOutro (outro)

```json
{
  "title": "The Week I Tried to Break My Own Tool",
  "handle": "@HumanitariansAI",
  "subline": "Weekly progress — runway-risk scorer, week 4: rigor & audit."
}
```
_narration (am_onyx):_ The week I tried to break my own tool — and it was better for it. Next week: the honest write-up, and shipping it. Hello Amruta.
