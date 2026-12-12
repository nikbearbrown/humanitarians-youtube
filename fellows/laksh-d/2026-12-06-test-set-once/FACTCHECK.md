# FACTCHECK: Look at the Test Set Only Once

Source of truth: rl-autoscaler @ c1b4565 (c1b45654bff7abe2c562bbf3e1ca71a541072e01, clean checkout, 2026-12-06,
"Calibrated servers, rebuilt data with a validation group, Huawei 2025"); `evidence/evidence.json` keeps the SHA-256 of
all 62 input files. Against the earlier run on the uncommitted working tree, 61 are unchanged and README.md changed;
the four README lines the video quotes are still there verbatim (asserted), and every number is the same. The
selection rule before the fix is read from its parent, 67df2c1. `evidence/make_evidence.py` reads the README, the prepare
scripts (c1b4565 and `git show 67df2c1:`), the data metadata, `scripts/evaluate.py`,
`scripts/modal_train.py` and the validation results, recomputes every number below, and stops on any difference from
the values the narration was written for. Keys refer to `evidence/evidence.json`. Checked 2026-12-06.
`pytest -q`: 29 passed (`evidence/pytest_stdout.txt`). No test set was opened or scored: no `evaluate.py --test` run,
no `*.test.json` read (none exist), `results/test-log.tsv` checked for existence only (it does not exist).

| Claim (beat) | Verdict | Evidence key / derivation |
|---|---|---|
| Narration is an AI voice; the project is Laksh D.'s, built with help from Claude Code (B00) | ✓ | Kokoro af_bella; metadata.ai_disclosure |
| Composer results: app picking read the test days; now judged on training days only; test sets locked, no looks yet (B00) | ✓ | `leak.code`, `leak.selection_old` / `selection_new`; `guard.log_exists` false, `guard.looks` 0 |
| Training data fits the model; validation data makes every choice; each extra look at the test set turns it into validation data and makes its score optimistic (B01) | ✓ general | scikit-learn user guide, Cross-validation (knowledge of the test set can leak into the model) and Common pitfalls (data leakage gives overly optimistic scores); Cawley and Talbot, JMLR 2010 (selection bias in performance evaluation). See SOURCES.md |
| An RL agent sets HPA's target each minute (B02) | ✓ | `src/rl_autoscaler/train.py` Headroom wrapper; one step per minute |
| Azure: 35 training apps, 12 validation apps, 20 held-out test apps; training days 1-10, unseen days 11-14 (B02) | ✓ | `splits.azure` (67 apps, from `data/azure2019_http_apps.json` metadata); `prepare_azure.py` TRAIN_DAYS = 10 |
| Map colours: validation apps' days 11-14 are grey (not used) (B02) | ✓ | validation is scored on training days only (README, "Validation and test") |
| Previously the rule that picked the apps read every day, test days included (B03) | ✓ | HEAD: `x = series.to_numpy()` (Azure, all 14 days), `days = x.shape[1] // 1440` (Huawei, all days); old metadata "HTTP traffic on all 14 days", "traffic on all 26 days" (`leak.code`, `leak.selection_old`) |
| Huawei steadiness check: every day's 99th percentile within 0.05x to 5x of the function's median day (B03) | ✓ | `leak.steadiness`, quoted from the data metadata selection string |
| It dropped one function only for a spike on the test days (B03) | ✓ quoted, not recomputed | `leak.readme_limit`, the README Limits line verbatim ("dropped one function only for a spike on those days"). Recomputing it would mean reading the unseen days, so the count is taken from the README |
| Strip: the last 7 days of each Huawei trace are the unseen days (B03) | ✓ | `splits.huawei.unseen_days` = `prepare_huawei.py` TEST_DAYS = 7. The strip is a schematic of days, not data |
| The fix: both scripts judge each app on the training days only (B04) | ✓ | working tree: `x = series.to_numpy()[:, :TRAIN_DAYS * 1440]`; `days = x.shape[1] // 1440 - TEST_DAYS`, `x = x[:, :days * 1440]`; new metadata "measured on the training days only" (`leak.code`, `leak.selection_new`) |
| Standard rule: split first, then fit every step, even picking the data, on training data alone (B04) | ✓ general | scikit-learn Common pitfalls 12.2 ("split the data into train and test subsets first", "never call fit on the test data"); Kaufman et al., ACM TKDD 2012 |
| Every design choice (late penalty, tuning, algorithm) is made on the validation groups (B05) | ✓ | README "Validation and test" (`guard`, asserted string) |
| Test sets scored once at the end: `modal_train.py --final`, then `evaluate.py --test`; every look logged in `results/test-log.tsv` (B05) | ✓ | README; `modal_train.py` writes the log on `--final` (`guard.final`, `guard.test`, `guard.log`) |
| So far, the log is empty; looks so far: 0 (B05) | ✓ with note | `guard.log_exists` false: the log file does not exist yet, so no look is logged (shown on screen as "the log file does not exist yet"); `guard.test_json_files` 0 |
| Resample the apps a thousand times (B06) | ✓ | `evaluate.py` SAMPLES = 1000 (`ranges.samples`); each draw picks the apps again with replacement |
| The first three draws shown (B06) | ✓ | `ranges.first_draws_azure`: the first three `np.bincount(rng.integers(12, size=12))` from `default_rng(0)`, the order `evaluate.py` uses (asserted that the first compare call is Azure validation, boot 0) |
| Interquartile mean: the mean of the middle half of the runs (B06) | ✓ with note | `evaluate.iqm`: sorts the 9 runs and drops the lowest and highest 2 (9 // 4), so the middle 5 of 9; Agarwal et al., NeurIPS 2021 |
| 9 runs: 3 late penalties x 3 seeds (B06) | ✓ | `ranges.runs`, `ranges.penalties` [0.03, 0.1, 0.3], results/ppo-rebuild-all filtered to the penalties of results/rppo-rebuild-all |
| Huawei validation: IQM -12.7%, range -20.4% to -7.5%, below zero; Azure: IQM -0.3%, range -1.7% to +10.4%, crosses zero (B06) | ✓ | `ranges.huawei`, `ranges.azure`: late requests vs HPA with one target for every app, at the same cost, boot delay 0; middle 95% (2.5th to 97.5th percentile) of the 1,000 draws. The recomputation equals `results/evaluate-val.json` exactly (asserted). Against HPA tuned per app (`ranges.per_app_same_panels`, evidence only) both ranges cross zero (Huawei -14.7% to +13.9%, Azure -8.0% to +13.0%); the screen names the one-target reference |
| Recap lines (B07) | ✓ | the keys above |

No week numbers, no anecdotes, no em dashes in narration or on-screen text (checked by `grep` over beat_sheet.json and
scenes.py). "Previously" refers to the earlier app selection, never to a week. HPA is the only baseline. Only the
Azure and Huawei traces appear.
