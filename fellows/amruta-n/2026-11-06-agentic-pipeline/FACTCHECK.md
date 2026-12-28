# FACTCHECK — agentic-pipeline-week-8

Status: **GATE F OPEN — pending author sign-off (2026-11-17).**

Checked by Claude against `beat_sheet.json` (narration and on-screen props) and against the
repository `githubbss/runway-risk-scorer-Agentic-Pipeline` at HEAD `5503643` (2026-11-16),
specifically `ATTESTATION.md`, `tests/test_break_agentic.py` and `data/deduped/signals.json`.

**What was run.** `data/deduped/signals.json` was read: 3 signals, 0 with `validated_by`.
`python -m tests.test_break_agentic` was run, but it could not import `schema.signal` or
`storage.store_runs`. This checkout has no source for those modules, only
`schema/__pycache__/signal.cpython-311.pyc` and `storage/__pycache__/store_runs.cpython-311.pyc`,
and git tracks only 8 files. As a result 1/3 checks passed here: the 2 schema and confidence
groups failed to import. They did not fail on behavior. The break-test claims below are therefore
checked against the test source, not against a passing run.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Matches the beat sheet, the repo source or a local run. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own run or process. |
| 📝 NOTE | Holds, with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim | Verdict | Basis |
|---|------|-------|---------|-------|
| 1 | B00 | "Hello, this is Amruta"; eight weeks; sprint 8 | ✅ VERIFIED | `metadata.hello`; ATTESTATION.md covers Sprints 1–8 |
| 2 | B00 | Pipeline gathers, structures, scores, halts for a human | ✅ VERIFIED | ATTESTATION.md "Tested", "human gate holds everywhere" |
| 3 | B01 | The temptation to polish (framing) | ✅ VERIFIED | Opinion/framing, no factual claim |
| 4 | B02 | Ask: break tests + an attestation (tested / not tested / AI vs. human) | ✅ VERIFIED | ATTESTATION.md has exactly those three sections |
| 5 | B02 | Command `python -m tests.test_break_agentic` | ✅ VERIFIED | Docstring of `tests/test_break_agentic.py` |
| 6 | B03 | Schema rejects bad type, future date, broken URL | ✅ VERIFIED (source) | `test_schema_rejects_bad` cases 0–2 |
| 7 | B03 | "a score of nine hundred" / card "score=900" | 📝 NOTE | The test uses **999**, not 900. Both are out of range, so the claim holds, but the number differs. Change to "nine ninety-nine" or leave as-is: your call |
| 8 | B03 | Confidence of an empty list returns 0, no crash | ✅ VERIFIED (source) | `test_confidence_handles_empty` |
| 9 | B03 | Unvalidated signal is held, never scored | 📝 NOTE | The test only checks `bool(validated_by) is False` on a literal dict. It does not call the scorer. True of the data, but a weak test |
| 10 | B03 | All break tests pass | ⚠️ AUTHOR-ATTESTED | Could not be reproduced in this checkout (source modules missing, see above) |
| 11 | B04 | Not tested at production scale | ✅ VERIFIED | ATTESTATION.md "Did NOT test" #1 |
| 12 | B04 | No independent review; cleared solo | ✅ VERIFIED | "Attested by: … acting reviewer, SOLO" |
| 13 | B04 | Scheduler (Airflow) not built | ✅ VERIFIED | "Did NOT test" #3 |
| 14 | B04 | Not one signal human-validated; scorer scored nothing | ✅ VERIFIED | signals.json: 0/3 with `validated_by`; ATTESTATION.md |
| 15 | B05 | Sprint list: agent, extraction, local model, dedup, storage, dashboard | ✅ VERIFIED | ATTESTATION.md Sprints 2–7 |
| 16 | B05 | Ends at HALT-AWAITING-HUMAN | ✅ VERIFIED | ATTESTATION.md "Every path ends at HALT-AWAITING-HUMAN" |
| 17 | BVDT | Four verdict lines | ✅ VERIFIED | Restate rows 6–16 |
| 18 | BHTF / BOUT | Handoff and outro | ✅ VERIFIED | No new factual claims; handle `@HumanitariansAI` = `metadata.channel` |

## 2026-11-23 — on-screen content change for the final (narration unchanged)

B03, B04 and B05 code panes were replaced with verbatim excerpts from the repo (`runway-risk-scorer-Agentic-Pipeline`) so the final passes GATE T (min text size, prose-in-code) and GATE V (contrast):

- **B03** `tests/test_break_agentic.py` — lines 28, 45–50, 54, 57, 64, 68 (excerpt; omitted lines skipped, trailing comments dropped).
- **B04** `ATTESTATION.md` — lines 35, 37, 39, 41, 43, 46, 52–53 (bullets cut to their bold lead; last bullet re-wrapped).
- **B05** `ATTESTATION.md` — lines 32–33, 46, 48–51, 73 (re-wrapped to fit; the file's literal `—` escapes shown as an em dash).

Open: B03 narration says "a score of nine hundred"; the test's out-of-range case is `score: 999`. Narration not changed.
