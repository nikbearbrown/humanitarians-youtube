# PEDAGOGY — The Prompt Fix That Didn't Ship (hai cli-explainer, patent agent progress video 13)

A progress-recap video on Phase 4 of the Claims Agent's scope classifier: one prompt change aimed at the bias Video 12 measured (functional claim wording read as broad). The fifty labelled claims were split by patent into a 30-claim tuning set and a 20-claim held-out set before any run. The rule fixed most of the functional-wording errors it targeted, and accuracy rose on both sets, but Cohen's kappa fell and the classifier still did not beat the always-narrow baseline on the held-out claims. The production prompt was left unchanged, and the experiment was committed as a record. The lesson is the protocol: freeze the prompt, score the held-out set once, and report that number even when it is worse.

## Act structure

- B00A presenter intro ✓
- B00 cold open — held-out accuracy rose, the change was still not shipped, because the agreed measure got worse ✓
- B01 — the fix: one functional-language rule, stated as a project convention; the 30/20 split by patent, two broad labels in each ✓
- B02 — tuning: 0.67 → 0.90, with the gain broken into the rule, run variance and one broken claim; kappa −0.05; the v3 sentence changed nothing and was dropped ✓
- B03 — the held-out result, run once: accuracy 0.65 → 0.75, kappa 0.08 → −0.14, always-narrow 0.90; functional errors 6 → 3; 0 of 4 broad claims found ✓
- B04 — the decision: production prompt unchanged; experiment committed; the test set (four broad labels) is the real limit; next work is more broad and offensive labels ✓
- B05 — HANDOFF, a concrete practice: hold out a slice of test cases until the prompt is frozen, and report that number ✓
- B06 — OUTRO ✓

## Evidence discipline

| Claim | Source | Verdict |
|---|---|---|
| Last video, the classifier called ten narrow claims broad, mostly over functional wording like "configured to" | Video 12 / `eval/runs/baseline_report.md`: 11 broad/offensive predictions, 10 labelled narrow; model reasoning cites functional wording | OK — "mostly" matches the reasoning text; not every one of the ten cites functional wording |
| One rule added: a functional limitation narrows a claim, the same as a structural one | `eval/prompt_v2.txt` (one paragraph added after the BREADTH definition; diff against `CLASSIFICATION_PROMPT`) | OK — directly verified |
| The rule is a labelling convention, not patent law, and the prompt says so | `prompt_v2.txt` text: "in this project, a functional limitation … counts as a limitation that narrows the claim" | OK — the prompt scopes it to "this project"; functional claiming is often treated as broad in practice |
| 50 claims split by patent: 30 tuning, 20 held-out; 2 of the 4 broad labels in each | `eval/split_tune.csv` (30 claims, 10 patents, 2 broad), `eval/split_holdout.csv` (20 claims, 6 patents, 2 broad) | OK — directly counted |
| Splitting by patent keeps near-duplicate claims on one side | `label_notes` in `labeled_claims.csv` mark near-duplicates within patents ("same constraint set as claim 1, near-duplicate", "near-duplicate claims…") | OK — the reason is documented in the labels |
| Tuning: breadth accuracy 0.67 → 0.90, kappa 0.08 → −0.05 (majority 0.93) | Baseline scored on `split_tune.csv` from the cached run (0 API calls); `eval/runs/v2-tune_report.md` | OK — directly from the reports |
| The grinding patent answered this time, adding three correct claims unrelated to the rule | `baseline.jsonl`: US-11766760-B2 #1/#5/#7 "unclear" (refusal); `v2-tune.jsonl`: all three "narrow" | OK — directly compared; attributed to run-to-run variation, not explained further |
| The rule fixed five functional-wording errors and broke one | Per-claim comparison baseline → v2 on the tuning set: US-11481487-B2#1, US-11083299-B2#1, US-11725734-B2#1/#15, US-11776821-B2#1 fixed; US-11674378-B2#14 (gold broad) broken | OK — directly counted |
| The classifier found neither broad claim on the tuning set | `v2-tune_report.md` breadth confusion: broad recall 0.00 (0 of 2) | OK — directly from the report |
| One more sentence (v3) gave identical breadth on all thirty, so it was dropped | `eval/prompt_v3.txt`; per-claim comparison `v2-tune.jsonl` vs `v3-tune.jsonl`: breadth identical on 30/30 | OK — directly compared |
| The first version was frozen and run once on the 20 held-out claims | `prompt_v2.txt` sha 88a56f594a30 used for both v2 runs; `v2-holdout.jsonl` one run, 20 scored, 0 errors | OK — directly verified |
| Held-out: accuracy 0.65 → 0.75, kappa 0.08 → −0.14, always-narrow 0.90 | `eval/runs/v2-holdout_report.md`; `--compare baseline v2-holdout` on `split_holdout.csv` | OK — directly from the reports |
| Held-out functional-wording errors 6 → 3 | Per-claim comparison: narrow claims predicted broad, baseline 6 (US-11229793-B2#27/#30, US-11545757-B2#1, US-11230805-B2#1/#9/#10) → v2 3 (US-11230805-B2#1/#9/#10) | OK — directly counted; "functional-wording errors" means narrow-called-broad errors, the error type the rule targeted |
| Across both sets the classifier found 0 of 4 broad claims | Breadth confusion in `v2-tune_report.md` (0 of 2) and `v2-holdout_report.md` (0 of 2) | OK — directly from the reports |
| The production prompt stays the same; the experiment is committed as a record of all three runs | `claim_classifier.py` unchanged; commit 43aa5cc on nikbearbrown/mycroft (split files, prompt_v2/v3, three run reports) | OK — directly verified |
| Four broad labels can't tell a good prompt from a bad one | Held-out set has 2 broad labels; one claim moves accuracy by 0.05 and kappa sharply | OK — framed as a limit of the test set, not a measured finding |

## Friction protected

- Kept: the tuning-set gain is broken down. Three of the seven extra correct claims came from the grinding patent answering instead of refusing, which has nothing to do with the rule. Leaving that out would overstate the fix.
- Kept: the held-out number is reported even though it is worse on kappa, and it is the number the decision rests on. The tuning-set 0.90 is not used as a headline.
- Kept: accuracy is never shown without the always-narrow baseline beside it.
- Kept: the rule is presented as one person's labelling convention, not a statement of patent law. The video does not say the classifier was "wrong" to read functional wording as broad.
- Kept: the v3 attempt is shown as a null result, not hidden.
- Kept: posture is left out. Every label is defensive, and posture predictions shifted between v2 and v3 even where breadth was identical, so no posture claim is made.
- Kept: the cost is not stated in the narration. The harness records only an upper-bound estimate, and actual usage was not recorded.
- Kept: the next step (more broad and offensive labels) is stated as planned work, not as started.

VERDICT: PASS
