# FACTCHECK — runway-risk-scorer-week-4

Status: **GATE F OPEN — pending author sign-off (2026-09-15).**

Verified by Claude against `beat_sheet.json` (verbatim props + narration), not
against the underlying repository. Read the verdict key before trusting a row.

**Company names in this reel are synthetic fixtures.** `harbor-ai`, `lumen-labs`,
`vela-systems` and `orphan-co` are the author's own test data, not real companies
— `harbor-ai` carries over from week 2's fixture set. Nothing on screen asserts a
fact about a real company, and the funding events attached to them
("2026 layoff signal", "Series C + launch in 2026") are fixture values. **They
read as plausible real startups, so this is worth stating in the description.**

Unlike weeks 2 and 3, this reel does make **one external-world claim** — B02's
"quiet is often the first warning sign, before a layoff or a missed raise"
(row 11). Everything else is either a first-person account of the author's own
week, or an on-screen consistency claim checkable mechanically.

## Verdict key

| Label | Meaning |
|---|---|
| ✅ VERIFIED | Checked mechanically against the beat sheet (or against a sibling reel's sheet in the same library, where noted). Claim holds. |
| ⚠️ AUTHOR-ATTESTED | First-person claim about the author's own code/process/repo. **Outside Claude's verification** — only the author can confirm. Not independently checked. |
| 📝 NOTE | Holds, but with a caveat worth the author's attention. |

## Rows

| # | Beat | Claim (as spoken / shown) | Verdict | Basis |
|---|------|---------------------------|---------|-------|
| 1 | B00 | "This is week four: rigor" | ✅ VERIFIED | `metadata.slug` = `runway-risk-scorer-week-4`; `series` = "Weekly Progress"; B00 `topic` "WEEK 4 · RIGOR & AUDIT" — internally consistent |
| 2 | B00 | Greeting "Hello Amruta" | ✅ VERIFIED | `metadata.hello` = "Hello Amruta"; B00 prop `greeting` matches; spoken line matches; BOUT closes on the same phrase |
| 3 | B00 | "Last week I built a runway-risk scorer that refuses to give a verdict" | 📝 NOTE | **Worth a re-record or a reworded line.** The immediately preceding numbered episode — week 3, `date` 2026-08-21 — is the overlap-check-and-spec week, and its own B00 says "This week I wrote almost no new scoring code." The verdict-refusing scorer with the human gate is the subject of (a) week 2's B04 (`"gate": "HALT-AWAITING-HUMAN"`) and (b) the separate unnumbered reel `runway-risk-scorer` — "The Scorer That Won't Score You", `date` 2026-08-22, which *is* within the week before this one. So the claim is defensible by date, but a viewer following the numbered series will map "last week" to week 3 and hit a contradiction. "Over the last few weeks I built…" would close it |
| 4 | B00 | "Added: 2 time-aware metrics (activity + velocity)" | ✅ VERIFIED | B02 names exactly two: trailing-window activity and signal-velocity delta. Count and names match |
| 5 | B00 / B02 | **Series continuity (positive):** the two metrics added this week are the two that were open TODOs last week | ✅ VERIFIED | Week 3's B04 spec header listed `TODO(DEV): trailing-window backfill` and `TODO(DEV): signal-velocity delta`. This week implements both, and week 3's `TODO(TEST): break tests` becomes this week's B04. Three of week 3's five open todos are closed on screen. **The series tracks its own backlog accurately** |
| 6 | B00 / B04 | The break-test script is `scripts/test_break.py` | ✅ VERIFIED | B00 `command` = `python scripts/test_break.py`; B04 `title` = `python scripts/test_break.py — the tests caught a real bug`. Same path in both |
| 7 | B00 | "tests caught a real crash bug — now fixed" | ⚠️ AUTHOR-ATTESTED | Internally consistent on screen (B04 `# <- was FAIL`, B05 the `safe_date()` fix), so nothing contradicts. Whether the crash actually occurred in the author's repo cannot be checked from here — see row 20 |
| 8 | B01 | "You can't catch a bug by grading against itself" / "Confidence ≠ evidence" | ✅ VERIFIED | Reasoning claim, asserts no external fact. Spoken line and B01 props output line 3 match |
| 9 | B02 | "trailing-window: signals in last 365d vs prior 365d" | ✅ VERIFIED | B02 props output line 1 verbatim. Narration's "how much has happened lately versus before" is a faithful gloss |
| 10 | B02 | "signal-velocity delta: recent minus prior"; positive = picking up, zero/negative = going quiet | ✅ VERIFIED | B02 props output lines 2–3 verbatim. Definition is arithmetic and self-contained |
| 11 | B02 | "Quiet is often the first warning sign, before a layoff or a missed raise" | 📝 NOTE | **The only external-world claim in the reel.** An unsourced empirical generalisation about how companies behave. Plausible and stated with a hedge ("often"), but weeks 2 and 3 asserted no external facts at all, so this is the one line that would need a citation if anyone asked. Consider attributing it or softening to "a signal worth looking at" |
| 12 | B02 | The new metrics "still emit numbers" — whether quiet means trouble stays the human's call | ✅ VERIFIED | B02 props output line 4 "still mechanical — the human judges what it means"; B02 `command` "still emit numbers, never a verdict". Consistent with week 2's human-gate doctrine and B03's falsification list |
| 13 | B02 / B03 | 📝 "Positive velocity" does not mean "healthy" | 📝 NOTE | Consistency check worth the author's eye. Per row 10, positive = *more recent activity*. B03's table therefore predicts `harbor-ai` → `positive` because it "has a 2026 layoff signal" — a layoff counts as activity. That is correct by the metric's definition, but it sits one beat after narration framing quiet as the warning sign, so a viewer can read "positive" as good news about a company that is laying people off. One clause ("positive means busy, not healthy") would remove the ambiguity |
| 14 | B03 | Pre-registration was committed to git, with a timestamp, before the run | ⚠️ AUTHOR-ATTESTED | B03 code states the rule (`# commit this file, THEN run. results can't be reshaped after.`), so the *intent* is on screen. The commit itself — and its ordering relative to the run — is exactly the thing the beat asks to be trusted on, and no git log appears in the reel. See sign-off |
| 15 | B03 | "Lumen-labs: predicted quiet, its newest signal is from 2022" | ✅ VERIFIED | B03 table row verbatim: `lumen-labs \| 0 (quiet) \| newest signal is 2022`. Spoken and shown match exactly |
| 16 | B03 | "Vela-systems: predicted active, it raised this year" | ✅ VERIFIED | B03 table row: `vela-systems \| positive \| Series C + launch in 2026`. "This year" = 2026 per `metadata.date` = 2026-08-28. Consistent |
| 17 | B03 | The falsification list: old-signals-showing-active, any crash instead of UNKNOWN, any verdict instead of a number | ✅ VERIFIED | B03 code verbatim, three items. Item 3 ties back to week 2's gate doctrine; item 2 is what B04 then actually catches. The beat pre-commits to the failure it later reports |
| 18 | B04 | "Seven of them" break tests | ✅ VERIFIED | B04 code lists exactly 7 test lines and footers `PASSED 7   FAILED 0`. Counted: money string, future date, empty company→total, empty company→freshness, missing source_url, unvalidated signal, malformed date = 7 |
| 19 | B04 | The examples named in narration — garbage money string, a date in 2099, empty company, missing source link | ✅ VERIFIED | All four appear on screen as `broken money string`, `future date`, `empty company`, `missing source_url`. The specific year "2099" is spoken only; the pane says `future date`. Faithful, not contradictory |
| 20 | B04 | "I ran them, and one failed. A malformed date crashed the scorer… now it's seven out of seven" | 📝 NOTE | The count claim is verified (`PASSED 7 FAILED 0`, and `# <- was FAIL` on the malformed-date row). But the pane shows only the **post-fix** board: the evidence that a test ever failed is a *comment*, not a captured failing run. For a reel whose thesis is "evidence, not confidence", the failing output — or the fixing commit — is the strongest asset available and it is the one thing not shown. Consider a two-pane before/after |
| 21 | B04 | "unvalidated signal -> dropped (P2)" | ✅ VERIFIED | Matches week 2's B03 verbatim behaviour (`elif not is_validated(s): unvalidated.append(s)  # dropped, not flagged`). Cross-reel continuity holds, and the `P2` principle tag is used consistently |
| 22 | B05 | The old code parsed dates directly; the new one routes them through a safe parser returning nothing on garbage | ✅ VERIFIED | B05 code verbatim: `safe_date()` returns `None` for empty input and on `(ValueError, TypeError)`, commented `# <- no crash. bad date just drops out.` The fix shown matches the fix described |
| 23 | B05 | "it flagged five signals over a year old" | ✅ VERIFIED | B05 audit output verbatim: `Stale (older than 365d): 5 signals flagged`. Exact match, and the 365d threshold matches B02's trailing window |
| 24 | B05 | The audit scans for "dead links, future dates, and stale data" | 📝 NOTE | The three spoken categories do not line up with the three reported lines. The pane reports `Stale (older than 365d): 5`, `Unvalidated (excluded): 1`, `Hard problems: 0`. "Stale" matches; dead links and future dates are presumably inside `Hard problems: 0`, but are never named; and `Unvalidated` is reported but was not in the spoken list. Nothing is false — a zero is a zero — but the spoken taxonomy and the shown taxonomy are different. Label the pane's categories, or rename them to match the VO |
| 25 | BVDT | "The recipe is now runnable-sample" | 📝 NOTE | **The load-bearing row — the reel's own doctrine applied to the reel.** BVDT line 4 claims `RUNNABLE-SAMPLE` "because the evidence says so". But: week 3's own ladder (B05) is DRAFT → *TODOs closed* → SPECIFIED → *full sample run logged* → RUNNABLE-SAMPLE, and week 3 ended at `status: DRAFT` with `todos_open: 5`. This week closes 3 of those 5 on screen (row 5) and shows **no status header at all** — no `status:` line, no `last_gate`, no updated `todos_open`. So the reel asserts a two-rung jump, skipping SPECIFIED, in the episode whose thesis is "earn the status label with evidence, not confidence." Weeks 2–4 now read DRAFT→SPECIFIED→DRAFT→RUNNABLE-SAMPLE. **The cheapest fix is a beat showing the updated spec header**, the same way week 3's B04 showed it |
| 26 | BVDT | "the tests, the audit, and the logged run say so" | ⚠️ AUTHOR-ATTESTED | Two of the three are shown: the tests (B04) and the audit (B05). The **logged run** is not — the same `RUN_LOG.md` gap flagged in week 2's factcheck (row 17) and week 3's (row 19), now carried a third week and load-bearing for row 25 |
| 27 | BVDT | The other three artifact lines restate claims made earlier in the reel | ✅ VERIFIED | Line 1 ↔ B03; line 2 ↔ B04/B05; line 3 ↔ B04. No new claim in those three (line 4 is row 25) |
| 28 | BHTF | Handoff asks the viewer to write a prediction, then feed the tool broken input | ✅ VERIFIED | Generic, actionable, mirrors B03 + B04. Asserts no fact. "Testing isn't proving you're right — it's giving yourself a way to be wrong" is editorial and consistent with B01 |
| 29 | BOUT | "Next week: the honest write-up, and shipping it" | ✅ VERIFIED | Checkable: the sibling reel `runway-risk-scorer-week-5` exists in this library, `title` = "The Honest Handoff", `date` = 2026-09-11, and its description is an attestation record delivered by pull request. The promise is kept |
| 30 | BOUT | Title / handle / subline | ✅ VERIFIED | `title` "The Week I Tried to Break My Own Tool" = `metadata.title` and = B00's `segment`; `handle` `@HumanitariansAI` = `metadata.channel`; `subline` "week 4: rigor & audit" matches B00's `topic` |
| 31 | meta | `metadata.date` = 2026-08-28 | ✅ VERIFIED | Exactly one week after week 3's `2026-08-21`. The source report in this folder is `Mycroft_Amruta_Naik_09-04-2026.mp4` (09-04), one week later than the week covered — the same filing offset weeks 2 and 3 carry, so it reads as "filed the following week" rather than an error |

## Author sign-off required

Rows **7, 14 and 26** are the author's own account of a repository that is not
part of this reel and were not independently verified.

Row **25 is the load-bearing one.** The reel's thesis is that a status label must
be earned by evidence, and the reel awards itself `RUNNABLE-SAMPLE` without
showing a status header, skipping the `SPECIFIED` rung its own week-3 ladder
defines. Either show the updated spec header on screen, or soften the line. Row
**26** is why row 25 matters: the "logged run" doing the load-bearing work is the
one piece of evidence never shown, and it has now been promised in three
consecutive episodes.

Row **3** is the one a returning viewer is most likely to trip on ("last week"
points at the wrong episode in the numbered series).

Rows **11, 13, 20 and 24** are presentation and precision notes, not errors.
Row **11** is the only line in the reel that asserts anything about the world
outside the author's own repo.

To close this gate, replace the Status line above with
`**GATE F CLOSED — <date>.**` once those rows are confirmed.
