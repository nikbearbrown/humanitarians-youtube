# FACTCHECK — work video, "Predict the Ripple" (Week 33)

Method: copied the merged Mycroft repo (HEAD `519b26c`, merged to main as `ec0744c` via PR #97) to a scratch folder and ran `scripts/tools/portfolio-price-fetcher-run-audit-self-test.py --no-write` there: **36 of 36 checks behaved as expected**, including that the committed audits equal a fresh run. The repo working tree was untouched (`git status` clean). The per-change row counts below are read from the committed `logs/portfolio-price-fetcher/run-audit-self-test-results.json` (the 18 single-change break tests, excluding the three exit-code tests, the unknown set and the removed-script check).

Definition used in B08: a row "moved" when its finding changed from the committed run's finding for that set (agrees→differs, differs→agrees, or →not available).

| Claim in the narration | Source / result | Verdict |
|---|---|---|
| Recipe has six steps; each step audits itself | recipe step table; `ingest-audit`, `validate-audit`, `quality-audit` | confirmed |
| Steps built in order 1,3,5 then 4,6 then 2 over three weeks; PRs #64, #90, #94 | Weeks 26, 31, 32 records | confirmed |
| One script, read-only, 28 comparisons per set, six sets | self-test baseline: `compared per set [28 ×6]`; read-only check | confirmed |
| Three findings: agrees / differs / not available; never says pass | `run-audit.md`; self-test "no verdict" | confirmed |
| 19 files added, none already there changed; merged this week | `git diff --stat`, guard 0 modified; PR #97 merged as ec0744c | confirmed |
| 13 audits | `<set>/run-audit.{md,json}` ×6 + summary = 13 | confirmed |
| 168 comparisons: 105 agree, 3 differ, 60 not available | six sets summed (26+10+21+16+16+16, 2+0+1, 0+18+6+12+12+12) | confirmed |
| Every number-involving row agrees incl. total rebuilt to the cent | clean S4, S5 agree; total 65098.13 not voiced (W32 figure) | confirmed |
| Three differences in step 6's log and report (clean L3, L6; quality-duplicate L3) | baseline rows | confirmed |
| Remove one clean fixture (AMD.json): moved rows C1, I1, I2, L4, V1 | self-test results "a removed fixture" | confirmed |
| My first list for it: four rows (C1, I1, V1, V3) — three right, V3 wrong, I2 and L4 missed | first-list table below, row 2 | confirmed (the list is the author's first run, given below; it is not a committed file) |
| V3 compares two output files, not the folder | audit row text: "step 2's ingested + rejected against step 3's records seen" | confirmed |
| Step six's log names fourteen paths | clean L4: `named: 14` | confirmed |
| Clean folder holds five files | `ls sample/clean` = 5; audit row C1 lists AMD, GOOGL, META, MSFT, NVDA | confirmed (see note) |
| Delete one PRICE_FELL_BACK flag: moved Q6, L2, L5; my list Q6, L2 | self-test results; first-list table below, row 8 | confirmed |
| L5 quotes the flag count (`flags: 2`) | clean L5 left/right values | confirmed |
| 18 single changes: 3 moved exactly one row, 15 more than one | computed from results JSON (rows 4, 9, 13 single) | confirmed |
| 11 reached a step other than the one changed | computed (rows 1,2,3,5,6,7,8,15,16,17,18) | confirmed |
| Largest: deleting step 2's output moved nine | computed: I1, I2, I3, L3, L6, Q4, V3, V4, V5 | confirmed |
| My list exactly right 7 of 18 | first-list table below | confirmed (author's first run) |
| Step 6 lists five of six steps completed; report says step 2 has no script yet; script exists | clean L3, L6 | confirmed |
| Running step 6 again in a scratch copy gives the same differences | earlier scratch worktree rerun (this session); not committed | confirmed earlier, stated as scratch |
| Step 6 takes statuses from the recipe text; recipe still marks 2, 4, 6 `[TODO: DEV]` | audit "recipe against scripts" table | confirmed |
| What a recipe edit would move is untested | PR draft: "not tested" | stated |
| No live call; no gate cleared; invented prices | self-test "Did not test"; run envelope | confirmed |

Note on "folder of five": the clean sample folder holds exactly five price files (AMD, GOOGL, META, MSFT, NVDA); the manifest sits at the sample root, outside it.

## The first list (the author's record, before the self-test's first run)

For each change made to a scratch copy, the rows the author expected to differ beyond the two that already differ on the committed outputs (L3, L6), written into the test before it was run, beside the rows that did. Rows: C corpus, I step 2, V step 3, Q step 4, S step 5, L step 6.

| # | Change made | Expected (written first) | Differed (observed) | Match |
|---|---|---|---|---|
| 1 | a changed byte in a fixture | C2, I2 | C2, I2 | yes |
| 2 | a removed fixture | C1, I1, V1, V3 | C1, I1, I2, L4, V1 | no: missed I2 and L4, wrongly expected V3 |
| 3 | a stray fixture | C1, I1, V1, V3 | C1, I1, V1 | no: wrongly expected V3 |
| 4 | a changed ingest hash | I2 | I2 | yes |
| 5 | step 3 counts moved | V2, Q1 | V2, Q1 | yes |
| 6 | a price changed in step 3 | V5, Q5 | V5, Q5 | yes |
| 7 | step 4 counts moved | Q2 | Q2, L5 | no: missed L5 (the report's own counting sentence) |
| 8 | a flag removed in step 4 | Q6, L2 | Q6, L2, L5 | no: missed L5 |
| 9 | a total changed in step 5 | S5 | S5 | yes |
| 10 | shares changed in step 5 | S3, S4 | S3, S4, S5 | no: missed S5 (the totals) |
| 11 | a stray holding in step 5 | S1, S2, S3 | S1, S2, S3, S5 | no: missed S5 |
| 12 | step 6 log count moved | L1, L5 | L1, L5 | yes |
| 13 | a report sentence changed | L5 | L5 | yes |
| 14 | a report removed | L4 (L5, L6 cannot be compared) | L4; L5, L6 cannot be compared, and L6 stops differing | no: missed that L6 stops differing |
| 15 | a path named in the log is gone (a fixture) | C1, I1, V1, V3, L4 | C1, I1, I2, L4, V1 | no: missed I2, wrongly expected V3 |
| 16 | step 3's output removed | none differ (7 cannot be compared) | L4 differs (the log names the deleted file); 7 cannot be compared | no: missed L4 |
| 17 | step 2's output removed | none beyond the baseline (7 cannot be compared) | none: L3 and L6 stop differing; 7 cannot be compared | no: missed that L3 and L6 stop differing |
| 18 | a duplicate's rejects emptied | Q2 | Q2, L2, L5 | no: missed L2 and L5 |


**7 of 18 expectations were exactly right; 11 were not.** In every miss the audit was right and the expectation was wrong; nothing in the audit changed to make a test pass, and the committed self-test results show the corrected expectations. Three further tests (truncated JSON, no run envelope, no workflow) and an unknown set are exit-code checks, not ripple predictions.

## Audio and caption wording
The signed text is the narration of record. Two words were changed after the first sign-off ("the pull request" to "the change" in B03; "plain" to "clear" in B11) because two speech models disagreed on how the same take sounded; the figures were unaffected.
