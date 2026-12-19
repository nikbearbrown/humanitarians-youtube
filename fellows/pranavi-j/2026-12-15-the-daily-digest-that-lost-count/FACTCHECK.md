# FACTCHECK — The Daily Digest That Lost Count

Status: **RESOLVED — self-reviewed 2026-12-15 (fellow's own planning pass, same one-person-pipeline
convention as every prior episode in this series). Gate P (narration lock) cleared on the
script/claims; narration generated and the voice approved by the fellow 2026-12-16; both final
masters built and GATE V-clean on both aspects. See BEAT-SHEET.md "Production status" and
BUILD-LOG.md.**

| # | Beat | Claim (as spoken/shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B02 | H1 (2026-12-02, commit `ea887d4`) changed `High Priority Filter` to gate alerting on `impact_level IN ('Critical','High')` instead of `urgency_score > 6`; I1 (2026-12-07, commit `57f260c`) caught the `Layer 2 - LLM Re-Score` node still using the old gate and fixed it | PASS — confirmed this session via `git log --oneline` on `feature/regulatory-intelligence-hardening` (shows `4bd9a74` directly above `57f260c` directly above `ea887d4`) and the prior weeks' own `H1-VERIFICATION.md`/`I1-VERIFICATION.md` write-ups | `scripts/regulatory-intel/H1-VERIFICATION.md`, `I1-VERIFICATION.md`; `git log --oneline -5` on `feature/regulatory-intelligence-hardening`, this session | — |
| 2 | B02/B03 | `Generate HTML Report` (the node that builds the daily `mycroft-report-<date>.html` digest) still gated its own `highPriority` filter on `urgency_score > 6` as of this morning — a third, independent place with the same stale condition | PASS — confirmed this session via `git show 57f260c:scripts/regulatory-intel/workflow.dev.json` (grep `Generate HTML Report` -> `jsCode` contains `const highPriority = items.filter(i => i.json.urgency_score > 6);`), and via the current, post-fix file showing the corrected line | `scripts/regulatory-intel/workflow.dev.json` at commit `57f260c` (pre-fix) and current (`4bd9a74`, post-fix), both read this session; `J1-VERIFICATION.md` "The bug" | — |
| 3 | B03 | `highPriority` feeds four places downstream in this one node: the "High Priority" stat card number, the "🔥 High Priority Items" section header count, that section's item list (first 10), and the `high_priority` field in the JSON summary | PASS — direct reading of the real `jsCode` this session: `${highPriority.length}` appears in the stat card and the `<span class="section-count">`; `${highPriority.slice(0, 10).map(...)}` renders the item list; `high_priority: highPriority.length` is in the returned JSON object. Exactly four usages, all reading the same `highPriority` array | `scripts/regulatory-intel/workflow.dev.json` (`Generate HTML Report` jsCode), read this session | — |
| 4 | B04 | The fix: `Generate HTML Report`'s `jsCode` — replace `const highPriority = items.filter(i => i.json.urgency_score > 6);` with `const highPriority = items.filter(i => i.json.impact_level === 'Critical' \|\| i.json.impact_level === 'High');`; everything else in the node (HTML/CSS templating, `critical`, `enforcement`, `crypto`, `withDeadlines`, `categoryCount`/`topCategories`, `sourceStats`) untouched | PASS — confirmed verbatim against the CURRENT `workflow.dev.json` on disk this session (commit `4bd9a74`): `git diff 57f260c 4bd9a74 -- scripts/regulatory-intel/workflow.dev.json` touches exactly this one line inside `Generate HTML Report`'s `jsCode`; `git show 4bd9a74 --stat` confirms the only other file changed is the new `J1-VERIFICATION.md` doc itself | `scripts/regulatory-intel/workflow.dev.json` (current, `4bd9a74`), read this session; `git diff 57f260c 4bd9a74`, this session; `git show 4bd9a74 --stat`, this session; `J1-VERIFICATION.md` "The fix" | — |
| 5 | B06 | `High Priority Filter` (H1), `Layer 2 - LLM Re-Score` (I1), and `Regulatory_QA/backend/app/crud.py`'s `get_stats()` (D1, 2026-11-03) are untouched by this commit; D1 is a different, unrelated fix to a different file/component (the web dashboard API), not conflated with J1 | PASS — `git diff 57f260c 4bd9a74 --stat` shows only `workflow.dev.json` and the new `J1-VERIFICATION.md` file changed; `Regulatory_QA/backend/app/crud.py` does not appear in the diff at all. `J1-VERIFICATION.md`'s own "What's NOT touched" section explicitly separates D1 as a different file/component | `git diff 57f260c 4bd9a74 --stat`, this session; `scripts/regulatory-intel/J1-VERIFICATION.md` | — |
| 6 | B05 | Live, on the real `mycroft_intelligence` DB (411 rows): old gate (`urgency_score > 6`) selects 119 rows; new gate (`impact_level IN ('Critical','High')`) selects 131 rows; 12 newly covered, 0 regressions | PASS — **independently re-run this session**, not just copied from `J1-VERIFICATION.md`: `psql -h localhost -p 5431 -U pranavijs -d mycroft_intelligence` against the live `regulatory_feeds` table. This session's own query returned: total 411, old gate 119, new gate 131, newly included 12, newly excluded 0 — exact match to `J1-VERIFICATION.md` | This session's own live `psql` query, `localhost:5431/mycroft_intelligence`, 2026-12-15 (see `verification/j1_gate_comparison_output.txt`); `scripts/regulatory-intel/J1-VERIFICATION.md` "Verification" | — |
| 7 | B05 | The 12 newly-covered rows (112, 115, 153, 322, 326, 338, 347, 356, 364, 483, 555, 1008) are identical to H1's and I1's own previously reported 12 rows | PASS — this session's own query (`SELECT id, impact_level, urgency_score FROM regulatory_feeds WHERE impact_level IN ('Critical','High') AND NOT (urgency_score > 6) ORDER BY id`) returned exactly these 12 ids | This session's own live query output (see `verification/j1_gate_comparison_output.txt`) | — |
| 8 | README/B04 | Commit `4bd9a74` ("J1: match daily HTML digest's High Priority stat to H1's impact_level gate") sits directly on top of I1's `57f260c` on `feature/regulatory-intelligence-hardening`, and IS committed AND pushed to the fork remote (`github.com/SaiPranaviJeedigunta/mycroft`) | PASS — confirmed this session via `git log fork/feature/regulatory-intelligence-hardening --oneline -3` (shows `4bd9a74` as the tip, directly above `57f260c` above `ea887d4`) after `git fetch fork feature/regulatory-intelligence-hardening`. This session did not push; the commit was already pushed before this video build started | This session's own `git fetch fork` / `git log fork/...`, 2026-12-15 | — |
| 9 | B06 | No claim that an operator was observed to actually miss a real alert, or make a wrong decision, because of the digest's undercount | PASS — this video only claims a confirmed, reproducible structural undercount in a report, verified via live-DB gate-comparison replication, not an observed incident; no such incident is asserted anywhere in this video or its paperwork | Editorial framing, consistent with `J1-VERIFICATION.md`'s own framing | — |
| 10 | B07 | Takeaway: a rule redefined in one place doesn't travel on its own — this is the third place the same stale threshold was found this month | PASS — editorial framing of the mechanism established in B02-B05 and the real commit history (H1 `ea887d4`, I1 `57f260c`, J1 `4bd9a74`), not a new factual claim requiring separate citation | — | — |

## Dramatization check

No beat claims this undercount was observed to cause a real missed alert reaching a real operator —
B05's numbers are this session's own independently re-run live-DB comparison query (not merely
copied from `J1-VERIFICATION.md`), matching that write-up's own reported counts and row ids exactly.
B04/README state, at full weight, that the fix IS committed AND pushed to the fork remote — confirmed
via `git fetch` against the real remote this session, not asserted from memory. No real third-party
individual is named or implicated; no row titles are shown in this video (B05 shows only aggregate
counts and ids, already covered in H1's companion video for the same 12 rows). D1 is named only as
an unrelated fourth occurrence of the same pattern, never described as touched or re-fixed here.

## Resolved 2026-12-15

1. Confirmed the pre-fix `Generate HTML Report` node's filter (`urgency_score > 6`) by reading
   `J1-VERIFICATION.md`'s own quoted `jsCode` and cross-checking it against
   `git show 57f260c:scripts/regulatory-intel/workflow.dev.json`.
2. Confirmed the post-fix condition (`impact_level === 'Critical' || impact_level === 'High'`) by
   reading the CURRENT `workflow.dev.json` on disk directly.
3. Confirmed via `git diff 57f260c 4bd9a74 -- scripts/regulatory-intel/workflow.dev.json` that the
   commit touches exactly this one filter line inside `Generate HTML Report`'s `jsCode`, and via
   `git show 4bd9a74 --stat` that the only other file touched is the new `J1-VERIFICATION.md` doc.
4. Independently re-ran the 119-vs-131 live-DB comparison this session via a direct `psql` query
   against `localhost:5431/mycroft_intelligence` — got 411 / 119 / 131 / 12 / 0, an exact match, and
   the same 12 row ids (112, 115, 153, 322, 326, 338, 347, 356, 364, 483, 555, 1008).
5. Confirmed via `git -C /Users/pranavijs/mycroft log fork/feature/regulatory-intelligence-hardening
   --oneline -3` (after `git fetch fork feature/regulatory-intelligence-hardening`) that `4bd9a74`
   is already live on the fork remote, directly on top of `57f260c` and `ea887d4`.
6. Confirmed via `git -C /Users/pranavijs/mycroft status --short` that this session made no changes
   to the `mycroft` repo and ran no `git add`/`commit`/`push` there: only the same two pre-existing,
   unrelated `package-lock.json` diffs (`Goal_Setting_System`, `Insider_Trading_System`) prior
   episodes also found untouched.

Gate P (narration review) on the SCRIPT/claims passed, and the full build (narration, both Manim
scene files, both final masters, GATE V on both aspects) completed 2026-12-16 — see
`BEAT-SHEET.md`/`BUILD-LOG.md`.
