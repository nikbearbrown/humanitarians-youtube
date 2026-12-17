# Friction Log — 2026-11-13

> **Backfill:** Covers work completed during **November 10–13, 2026**.

- **Project:** Madison — SignalGuard / VeriScope
- **Fellow:** Karishma Suresh Kumar

## Focus of the week

Documented and communicated the separation between account-level model risk and post-level engagement evidence.

## What was tried and expected

- Reviewed the distinction between account risk and engagement evidence in the prototype.
- Prepared an explainer on data leakage and why target-derived information must not enter model features.
- Prepared weekly project-update and data-leakage videos.

## Point of resistance

Risk scores and engagement anomalies could be conflated, and target leakage could create misleadingly strong evaluation results.

## Response

Kept the evidence types separate and documented leakage as a validation risk rather than a model improvement.

## Evidence and verification

- [Underlying engagement-evidence implementation](https://github.com/SKKarishma20/instagram-authenticity-tool/commit/da03f78)
- [Dashboard file](https://github.com/SKKarishma20/instagram-authenticity-tool/blob/main/dashboard/app.py)

## AI contribution

AI-assisted tools were used for planning, drafting, coding support, and/or video production where applicable. Claims in this report are bounded by the linked commits and the explicitly identified local artifacts. Human review remained responsible for scope, accuracy, and approval.

## What remained unresolved

No new engineering commit was recorded during November 10–13; this backfill documents review, explanation, and presentation work based on the November 9 implementation.

## Next step

Add batch review and an API so the prototype can support repeatable workflows beyond a single manual form.
